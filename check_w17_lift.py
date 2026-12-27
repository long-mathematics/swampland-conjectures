"""Exact and numerical diagnostics for the W17 change-of-lift notes.

Run with Python 3 and SciPy. No microscopic completion is assumed by these
checks. In particular, a relative period on an exit disk and a smooth
Bianchi primitive on that entire disk cannot be prescribed independently.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isclose, isqrt, lcm, pi, prod, sqrt

from scipy.integrate import quad
from scipy.special import beta


def close(a, b, tol=2e-10):
    assert isclose(float(a), float(b), rel_tol=tol, abs_tol=tol), (a, b)


def lifts():
    # The two-block diagonal quotient, and its colour extension.
    z = range(3)
    for k9, k7 in product(z, repeat=2):
        assert ((k9-k7) % 3 == 0) == ((k9, k7) in {(i, i) for i in z})
        lifts3 = [c for c in z if (c, k9, k7) in {(-i % 3, i, i) for i in z}]
        assert lifts3 == ([-k9 % 3] if k9 == k7 else [])
    s0 = [1, -1, 0, 0, 0, 0, 0, 0]
    s1 = [0, 0, 1, 1, 2, 0, 0, 0]
    m = [0, 0, 1, 0, 0, 1, 0, 0]
    assert sum(x*x for x in m) == 2 and sum(m) % 2 == 0
    marks = [sum((x+i*y)*u for x, y, u in zip(s0, s1, m)) % 3
             for i, _ in product(z, repeat=2)]
    assert marks == [0]*3+[1]*3+[2]*3
    # Shortest traceless logarithms of exp(-2*pi*i/3).
    for n in (3, 9):
        # Convex balancing forces the integer shifts to differ by at most one.
        v = [2]*(n//3)+[-1]*(2*n//3)
        assert sum(v) == 0 and Q(sum(t*t for t in v), 9) == Q(2*n, 9)
    for p in (1, 1.5, 2, 3):
        eps, R = .02, .7
        D = 2*pi*sqrt(2/3)
        direct = quad(lambda b: 4*pi*b*b*(sqrt(2/3)/(2*b*b))**p, eps, R)[0]
        close(direct, D**p*(4*pi)**(1-p)*quad(lambda b: b**(2-2*p), eps, R)[0])
        if p == 2:
            close(direct, 2*pi/3*(1/eps-1/R))
    print("centre, signs, event flux and sharp sphere constants passed")


def cone_bundle():
    exps = ((2, 0, 0), (0, 1, 1), (0, 3, 0), (0, 0, 3))
    assert all((i-j) % 3 == 0 for _, i, j in exps)
    assert all(any(v[i] == sum(v) for v in exps) for i in range(3))
    mons = [tuple(a+b for a, b in zip(v, w))
            for v in exps for w in product(range(2), repeat=3)
            if sum(w) == 3-sum(v)]
    assert len(mons) == len(set(mons)) == 8
    d = [sum(v) for v in exps]
    # Independent stability check via the strict monomial gcd test.
    margins = []
    for size in (2, 3):
        for subset in combinations(exps, size):
            e = sum(map(min, zip(*subset)))
            margins.append(3*(sum(map(sum, subset))-e)-(size-1)*sum(d))
    assert min(margins) > 0
    c1 = -sum(d)
    c2 = sum(x*y for x, y in combinations(d, 2))
    assert (c1, c2) == (-10, 37)
    c1, c2 = c1+9, c2+6*c1+27
    assert (c1, c2) == (-1, 4)
    D = 3*(c2-Q(c1*c1, 3))
    assert D == 11
    close((2*pi*D)**2/(8*pi**3), 121/(2*pi))
    print("equivariant monomials, stability margins, Chern and Hopf factors passed")


def rank_lists(budget, start=2):
    yield ()
    for n in range(start, budget+2):
        for tail in rank_lists(budget-n+1, n):
            yield (n,)+tail


def commuting_cones():
    # Overenumerate the possible regular subgroups by positive roots' rank,
    # full-rank lattice determinant, and evenness of every gluing vector.
    seen = set()
    tested = 0
    for ranks in rank_lists(8):
        det = prod(ranks)
        if sum(n-1 for n in ranks) == 8 and isqrt(det)**2 != det:
            continue
        for w in product(*(range(n) for n in ranks)):
            order = lcm(*(n//gcd(m, n) for n, m in zip(ranks, w)))
            if order % 3:
                continue
            frac = [Q(m*(n-m), 2*n) for n, m in zip(ranks, w)]
            if sum(frac) % 1:
                continue
            # (n-1)*m^2/(2n) differs from the half-weight norm by an integer.
            assert all((f-Q((n-1)*m*m, 2*n)) % 1 == 0
                       for f, n, m in zip(frac, ranks, w))
            seen.add(ranks)
            for signs in product((-1, 1), repeat=len(ranks)):
                tested += 1
                if min(signs.count(1), signs.count(-1)) < 2:
                    continue
                assert sum(s*f for s, f in zip(signs, frac)) % 1 != 0
    assert (3, 3, 3) in seen and (3, 3, 3, 3) in seen and (9,) in seen
    assert max(map(len, seen)) == 4
    print(f"tested {tested} central transport and orientation cases, no cancellation")
    print("rank lists surviving necessary lattice tests", sorted(seen))


def critical_cost():
    # At beta=3 substitute q=log(1+s)/L in the derivative integral.
    # A polynomial transition tests the Jacobian without exponentiating
    # doubly exponential numbers.
    I = quad(lambda q: (30*q*q*(1-q)**2)**4, 0, 1)[0]
    for N in (2, 19, 103):
        end = 4.
        direct = quad(lambda r: I/(r**3*(N+1/r)**3), 0, end,
                      epsabs=1e-12, epsrel=1e-12)[0]
        close(direct, I*(1-(1+N*end)**(-2))/(2*N))
        assert direct < I/(2*N)
    # Check sphere cutoff exponent by radial integration.
    for b in (.01, .125, .5):
        close(quad(lambda r: r**5*(r**-2)**4, b, 2*b)[0], 3/(8*b*b))
    print("critical logarithmic transition and shell rescaling passed")


def exits():
    for R in (.03, .8, 5.):
        radial = quad(lambda b: 1/(2*pi**2*b**3), R, 2*R)[0]
        close(radial, 3/(16*pi**2*R**2))
    for s in (Q(1, 100), Q(1, 4), Q(1, 2), Q(1), Q(17)):
        c = s if s <= Q(1, 2) else 1-1/(4*s)
        for n in range(1, 15):
            a = max(0, n-1/(2*s))
            cost = a+s*(n-a)**2
            assert cost >= n*c
            if n == 1:
                assert cost == c
            for j in range(2*n*10+1):
                u = Q(j, 10)
                assert u+s*max(n-u, 0)**2 >= cost
    # Independent numerical integration of the slice perimeter bound at L2=1.
    h = 1/(2*sqrt(3))
    for x in (.001, .3, .99, 4/3, 2., 10.):
        area = 3*quad(lambda a: min(8*a/sqrt(3), x), 0, h,
                      points=[min(h, x*sqrt(3)/8)])[0]
        close(area, (1-max(0, 1-3*x/4)**2)/sqrt(3))
    # Basic unit BPST charge using its normalized four-dimensional density.
    for rho in (.02, .4, 3.):
        close(quad(lambda b: 12*rho**4*b**3/(rho**2+b**2)**4, 0, float("inf"))[0], 1)
    print("relative integer-period optimization, coarea constant and BPST units passed")


def spreading():
    # Radial C^1 test profile, continued by zero. The proof uses any smooth
    # compact profile. The disk flux and the two squared moments are exact.
    def f(r):
        return 3/pi*(1-r*r)**2

    close(quad(lambda r: 2*pi*r*f(r), 0, 1)[0], 1)
    for j, ans in ((1, 9/(5*pi)), (3, 3/(10*pi))):
        close(quad(lambda r: 2*pi*r**j*f(r)**2, 0, 1)[0], ans)
    for width, slope in ((.12, -.3), (1.2, 0), (18., .9)):
        # Pullback components in the orthonormal polar frame are
        # f(r/l)/l^2 times (1, -l' r/l).
        def radial_density(r):
            return 2*pi*r*(f(r/width)/width**2)**2*(1+(slope*r/width)**2)

        direct = quad(radial_density, 0, width)[0]
        close(direct, 9/(5*pi*width**2)+3/(10*pi)*(slope/width)**2)
    close(quad(lambda t: (1+t)**(-1.5), 0, float("inf"))[0], 2)
    close(quad(lambda t: (.75/(1+t))**2, 0, float("inf"))[0], 9/16)
    print("unit disk, mixed curvature, width derivative and widening tails passed")


def caps():
    # At the two columns, vary the integer lifts and the second E8 number.
    # A whole three-unit correction cannot cancel the prescribed residues.
    for sign, i, k, j in product((-1, 1), (-1, 1), range(-8, 9), range(-8, 9)):
        n1, n2 = sign*i+3*k, 3*j
        assert n1+n2 != 0
        assert (n1+n2-sign*i) % 3 == 0
    # Chern degree from a radial interpolation of the angular pure gauge.
    # Two opposite orientations and a degree-three descended clutching.
    for q in (2, 4, 10):
        for deg in (-3, -1, 1, 3):
            val = quad(lambda t: 6*deg*(t**q)*(1-t**q)*q*t**(q-1), 0, 1)[0]
            close(val, deg)
    # Jensen model r^a Phi(1/r^a). The change of variable s=r^(-a)
    # gives power -(2+1/a). At the borderline the divergence is logarithmic.
    for a in (2, 4):
        pc = 1+Q(1, a)
        assert a*(1-pc) == -1
        assert pc+1 == {2: Q(5, 2), 4: Q(9, 4)}[a]
        # Rationalize before integrating to avoid cancellation.
        def density(r):
            return 1/(sqrt(1+r**(2*a))+r**a)

        integral = quad(density, 0, float("inf"), epsabs=1e-12, epsrel=1e-12)[0]
        # Differentiate the scaled integral in the parameter under the root.
        close(integral, beta(.5/a, .5-.5/a)/(2*(a+1)))
        for b, c in ((.2, 1.), (1., 6.)):
            direct = quad(density, b, c)[0]
            after = quad(lambda x: x**(-1/a)/(a*(sqrt(1+x*x)+1)),
                         c**(-a), b**(-a), epsabs=1e-12, epsrel=1e-12)[0]
            close(direct, after)
    print("four-sphere residues, opposite clutching signs and nonlinear cap tests passed")


if __name__ == "__main__":
    lifts()
    cone_bundle()
    commuting_cones()
    critical_cost()
    exits()
    spreading()
    caps()
    print("W17 wall lift checks passed")

"""Exact checks for W17-BOUNDARY.md. Requires Python 3, NumPy and SymPy.
The integer tests concern the magnetic-quiver model and continuous anomalies.
No simulation or inference of the physical compact boundary is made.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod
import numpy as np
import sympy as sp


def transfer():
    # Test the triangular eigenvector and one-flavour step over Q.
    q = Fraction(1, 25)
    for x in (Fraction(3, 5), Fraction(11, 17), Fraction(-7, 5)):
        def poch(a, n):
            return prod(1 - a*q**i for i in range(n))

        def left(y, n):
            return y**n*q**(n*(n-1))/(poch(q, n)*poch(y, n))

        for n in range(1, 10):
            assert (x**n*q**(n*(n-1)) *
                    sum(left(x, j)/poch(q, n-j) for j in range(n+1)) == left(x, n))
            assert (left(x, n) == left(x/q, n)
                    - x/((x-1)*(x-q))*left(x*q, n-1))
    x, q, z, t = sp.symbols('x q z t')
    w = lambda v: -v/((v-1)*(v-q))
    assert sp.cancel(w(q*q/x)-w(x/q)) == 0
    assert sp.cancel(w(t*z).subs(q, t*t) - 1/((1-t*z)*(1-t/z))) == 0
    print("Transfer identities and complementary fugacities OK")


def bare_tests():
    # Independently expand (5) for small ranks with signs and repeated entries.
    # At every threshold beyond the neighbour range a nontrivial layer
    # costs at least one. Inside, the single-node layer cost is nonnegative
    # (linear in l, nonnegative for l=0,m). Thus the cutoff is sufficient.
    from itertools import combinations_with_replacement

    def raw(rank, n, limit):
        out = Counter()
        for k in combinations_with_replacement(range(min(n)-limit, max(n)+limit+1), rank):
            d = sum(abs(x-y) for x in k for y in n)-2*sum(y-x for x, y in combinations(k, 2))
            if d > limit:
                continue
            assert d >= 0
            dress = [1]+[0]*(limit-d)
            for size in Counter(k).values():
                for a in range(1, size+1):
                    for j in range(2*a, len(dress)):
                        dress[j] += dress[j-2*a]
            for j, v in enumerate(dress):
                if v:
                    out[d+j, sum(k)] += v
        return out

    for n in ([2], [-1, 0, 2], [0, 0, 1, 1, 2], [-1, 0, 0, 0, 1, 1, 1]):
        r = (len(n)+1)//2
        limit = 9
        left, right = raw(r, n, limit), Counter()
        for (d, s), v in raw(r-1, n, limit).items():
            for a in range(limit-d+1):
                for b in range(limit-d-a+1):
                    right[d+a+b, sum(n)-s+a-b] += v
        assert left == right and left
    # Check (3) by ordinary derivatives at a regular point and at infinity.
    z = sp.Symbol('z')
    roots = [0, 1, -2, 5]
    Q = prod(z-u for u in roots)
    P = prod(z-u for u in range(6, 15))
    residue = sum(sp.diff(P/prod((z-w)**2 for w in roots if w != v), z).subs(z, v)
                  for v in roots)
    coeff = sp.div(P, Q**2, z)[1].expand().coeff(z, 7)
    assert residue == coeff and residue != 0
    print("Direct background sums through degree 9 and nonzero leaf residue OK")


EDGES = [(i, i+1) for i in range(9)] + [(7, 10)]
INITIAL = [2, 3, 4, 5, 6, 7, 8, 9, 6, 3, 4]
FINAL = [1, 2, 3, 4, 5, 6, 7, 8, 5, 2, 4]


def excess(r):
    b = [-2*v for v in r]
    for i, j in EDGES:
        b[i] += r[j]
        b[j] += r[i]
    return b


def reflect(diag):
    # diag denotes entries 1..12 on the SL(12) torus with first two equal.
    assert sum(diag) == 0 and diag[0] == diag[1]
    r = INITIAL.copy()
    c = [diag[i]-diag[i+1] for i in range(1, 11)] + [-sum(diag[:9])]
    for i in range(10):
        assert excess(r)[i] == -1 and sum(a*b for a, b in zip(r, c)) == 0
        assert c[i] == diag[1]-diag[i+2]
        for j, k in EDGES:
            if i in (j, k):
                c[j+k-i] += c[i]
        c[i] *= -1
        r[i] -= 1
    assert r == FINAL and sum(a*b for a, b in zip(r, c)) == 0
    return c


def layers():
    # One finite binary layer, including all possible heights at every node.
    # The only crossing edge between the two halves is (4,5).
    r = np.array(FINAL, dtype=np.int32)
    b = np.array(excess(FINAL), dtype=np.int32)
    a = np.indices(r[:5]+1, dtype=np.int32).reshape(5, -1)
    c = np.indices(r[5:]+1, dtype=np.int32).reshape(6, -1)

    def partial(A, h):
        d = 2*(A*A).sum(axis=0, dtype=np.int32)+b[h:h+len(A)]@A
        for i, j in EDGES:
            if h <= i and j < h+len(A):
                d -= 2*A[i-h]*A[j-h]
        return d

    x, y = partial(a, 0), partial(c, 5)
    visited = 0
    for t in range(0, len(x), 40):
        u = a[:, t:t+40]
        d = x[t:t+40, None]+y[None, :]-2*u[-1, :, None]*c[0, None, :]
        ell = 2*u[0, :, None]+3*c[-2, None, :]-2*c[-1, None, :]
        visited += d.size
        assert (5*d-3*np.abs(ell)).min() >= 0
        ii, jj = np.where((d <= 3) | (5*d == 3*ell))
        for j, k in zip(ii, jj):
            yield tuple(int(v) for v in np.r_[u[:, j], c[:, k]]), int(d[j, k]), int(ell[j, k])
    assert visited == prod(i+1 for i in FINAL) == 32659200


def charges():
    assert sum(INITIAL) == 57 and sum(FINAL)-1 == 46
    assert reflect([-8, -8, 7]+[1]*9) == [6]+[0]*8+[9, -6]
    h = reflect([-5, -5]+[1]*10)
    assert h == [0]*9+[6, -3]
    coroots = [reflect([0]*i + [1, -1] + [0]*(10-i)) for i in range(2, 11)]

    def evaluate(n):
        return tuple(sum(v*w for v, w in zip(z, n)) for z in coroots+[h])

    def weight(v, charge):
        return tuple(a-b for a, b in zip(v, v[1:])) + (charge,)

    # Character check, independently from the inequality on ell.
    records = list(layers())
    assert {n for n, d, ell in records if d < 2} == {(0,)*11, tuple(FINAL)}
    assert [(n, d) for n, d, ell in records if d and 5*d == 3*ell] == [((1,)*10+(0,), 3)]
    actual = Counter((d, evaluate(n)) for n, d, ell in records if d in (2, 3))
    expected = Counter()
    for i in range(10):
        for j in range(10):
            if i != j:
                expected[2, weight([int(i == k)-int(j == k) for k in range(10)], 0)] += 1
    for i, j in combinations(range(10), 2):
        for sign in (-1, 1):
            expected[2, weight([sign*int(k in (i, j)) for k in range(10)], -3*sign)] += 1
    for j in range(1, 11, 2):
        for subset in combinations(range(10), j):
            expected[3, weight([int(k in subset) for k in range(10)], 3*(5-j)//2)] += 1
    assert actual == expected
    print("32,659,200 layers OK. Unique nonconstant extremal layer.")
    print("Characters OK. Raw layer counts (add 10 degree-two Cartan dressings)")
    print(sorted(Counter((d, ell) for n, d, ell in records if d).items()))


def anomaly():
    # Formal power sums in SU(9), colour SU(3), U(1) and diagonal R.
    g, g3, g4, f, u, r, p, p2 = sp.symbols('g g3 g4 f u r p p2')
    grav = (7*p**2 - 4*p2)/sp.Integer(5760)
    tensor = (23*p**2-116*p2)/sp.Integer(5760)
    def hyper(n, s2, s4):
        return n*grav-p*s2/48+s4/24

    def shifted(n, a, b, c, v):
        return n, a+n*v*v, c+4*v*b+6*v*v*a+n*v**4

    def direct(*reps):
        return tuple(map(sum, zip(*reps)))

    def times(A, B):  # both have zero first trace, or odd first traces on one side vanish
        n, a, b = A
        m, c, d = B
        return n*m, m*a+n*c, m*b+n*d+6*a*c

    nine = shifted(9, g, g3, g4, -u)
    three = shifted(3, 8*r**2, 0, 32*r**4, 3*u)
    flavor = direct(nine, three)
    matter = times((3, f, f**2/2), flavor)
    cosh = (1, r**2, r**4)
    vector = times((8, 6*f, 9*f**2), cosh)
    gs = (f-flavor[1]+p/2+6*r**2)**2/8
    uv = (hyper(*matter)-hyper(*vector)+tensor+hyper(*cosh)-grav+gs)

    # Exterior-square traces from the unordered-pair weight sum.
    e = [9, 0, g, g3, g4]
    exterior = [sp.expand((sum(sp.binomial(k, i)*e[i]*e[k-i] for i in range(k+1))
                           -2**k*e[k])/2) for k in range(5)]
    assert exterior == [36, 0, 7*g, 5*g3, g4+3*g**2]
    rem = direct(shifted(36, *exterior[2:], u),
                 times((2, 2*r**2, 2*r**4), shifted(9, g, g3, g4, -4*u)))
    orbit = (3, 11*r**2, 83*r**4)
    assert sp.expand(uv-hyper(*rem)-hyper(*orbit)) == 0
    assert sp.expand(uv-hyper(*rem)) != 0
    print("SU(9), U(1), diagonal R, colour and gravity polynomial OK")


def inflow():
    # MOTZ (3.7)-(3.21) on external backgrounds with E8 fields set to zero.
    # At the empty E8 end this tests polynomial continuation only.
    from itertools import product
    w = (1, -1, 1, 1, 2, 0, 0, 0)
    vals = [a*w[i]+b*w[j] for i, j in combinations(range(8), 2)
            for a, b in product((-1, 1), repeat=2)]
    vals += [sum(x*y for x, y in zip(w, R))//2
             for R in product((-1, 1), repeat=8) if sum(R) % 4 == 0]
    pos = [x for x in vals if x > 0]
    assert len(vals) == 240 and Counter(pos) == {1: 56, 2: 28, 3: 8}
    k = sp.Integer(3)
    r, p, v, h = sp.symbols('r p1 p2 h')
    c = -r**2
    A = (7*p**2-4*v)/5760
    vec = -A-r**4/24+p*r**2/48
    I4 = (p-2*c)/4
    J4 = (k-1/k)*(4*c+p)/48-h/2
    I8 = (c**2+v-(-2*c-p)**2/4)/48
    V = 8*vec-9*h**2/24+p*6*h/48-6*h*r**2/4

    def end(Q, norm, roots):
        rho = sum(roots)/sp.Integer(2)
        P0 = (-88*c*c+32*c*p-5*p*p+4*v)/384
        P2 = (k*k*(2512*c*c-760*c*p+157*p*p-124*v)/11520
              +(15*norm-k*rho)*(112*c*c-40*c*p+7*p*p-4*v)/5760)
        P4 = (-(9*norm**2+15*k*k*norm-2*k**4-k*sum(x**3 for x in roots))
              *(4*c*c-c*p)/288)
        P6 = (5*norm**3+15*k*k*norm**2-5*k**4*norm+k**6-k*sum(x**5 for x in roots))*c*c/240
        return (Q**3*k**2*c*c/6-Q**2*k*c*I4/2+Q*(I4**2/2-I8)
                +(I4-Q*k*c)*J4-V/2+(P0+P2+P4+P6)/k+vec/2)

    occupied = end(4/k, sum(x*x for x in w), pos)
    empty = end(-4/k, 0, [])
    scft = (57*A+3*h*h/16-3*p*h/16-3*r*r*h/2+7*p*r*r/48-7*r**4/24
            +(6*r*r+p/2)**2/8-p*p/32)
    assert sp.expand(occupied-scft) == 0
    expected = 5*A+3*h*h/16-3*h*p/16+5*h*r*r/2+9*p*r*r/16+7*r**4/8
    assert sp.expand(empty-expected) == 0

    def half_character(dims):
        weights = [v for d in dims for v in range(1, d, 2)]
        return len(weights)*A-p*r*r*sum(v*v for v in weights)/48+r**4*sum(v**4 for v in weights)/24

    pole = half_character([4, 6])
    orbit = half_character([2, 4])
    assert sp.expand(empty.subs(h, 8*r*r)-pole) == 0
    assert sp.expand(V.subs(h, 8*r*r)+pole+orbit) == 0
    assert sp.expand((empty+occupied+V).subs(h, 8*r*r)-54*A+18*p*r*r/48-18*r**4/24) == 0
    print("Both formal inflow polynomials, pole modes, and interval sum OK")


def fields():
    z, a, b = sp.symbols('z a b', real=True)
    N = sp.sqrt(2)*sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    R = sp.diag(a, b, -a-b)
    Y = N+2*z*R-z*z*N.T
    assert sp.expand(sp.trace(Y**2)-4*z*z*(sp.trace(R**2)-2)) == 0
    assert sp.expand(sp.trace(Y**3)-12*z**3*b*(2*a*(-a-b)-1)) == 0
    J = [(N+N.T)/2, (N-N.T)/(2*sp.I), sp.diag(1, 0, -1)]
    for i in range(3):
        A, B = J[i-2], J[i-1]
        assert sp.I*(A*B-B*A) == -J[i]
    for weights in [(2, -1, -1), (1, 1, -2)]:
        P = sp.diag(*weights)/3
        assert sp.trace(P*J[2]) == 1
        assert sum(weights) == 0 and len({v % 3 for v in weights}) == 1
        D = sp.diag(*(z**(v//3) for v in weights))
        U = (D*N*D.inv()).applyfunc(sp.cancel)
        assert U.subs(z, 0).rank() == 1 and U**2 == z*N**2
    print("Rotated traces, Nahm sign and both minuscule disks OK")


if __name__ == '__main__':
    transfer()
    bare_tests()
    charges()
    anomaly()
    inflow()
    fields()

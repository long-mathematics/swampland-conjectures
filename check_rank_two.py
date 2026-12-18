"""Finite checks for the rank-two attractor paper. Standard Python 3, no inputs.

1. The bivector identity q(e^f)=Q(e,f)^2 and the type criterion of Lemma 5.
2. Hodge covolume of a charge plane equals the Pfaffian (Lemma 5(c)).
3. The symmetric-cube example of Proposition 4: rational planes at quadratic
   tau, the Pluecker content, d=3|D|/gcd(3,D) by an independent saturation,
   and the order of growth X^{3/2}.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from random import Random
import cmath

rng = Random(1218)

# ---------------------------------------------------------------- 1. bivectors
def wedge(a, b):
    n = len(a)
    return {(i, j): a[i]*b[j]-a[j]*b[i] for i, j in combinations(range(n), 2)}

def Q2(P, R, J):
    """Induced form on bivectors: Q(a,c)Q(b,d)-Q(a,d)Q(b,c), in Pluecker terms."""
    s = 0
    for (i, j), x in P.items():
        for (k, l), y in R.items():
            s += x*y*(J[i][k]*J[j][l]-J[i][l]*J[j][k])
    return s

def Qform(J, x, y):
    return sum(x[i]*J[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))

def check_bivector():
    for n in (2, 3, 4):
        N = 2*n
        J = [[0]*N for _ in range(N)]
        for i in range(n):
            J[i][n+i], J[n+i][i] = 1, -1
        for _ in range(300):
            e = [rng.randint(-9, 9) for _ in range(N)]
            f = [rng.randint(-9, 9) for _ in range(N)]
            P = wedge(e, f)
            assert abs(Q2(P, P, J)) == Qform(J, e, f)**2
    print('900 bivector squares q(e^f)=Q(e,f)^2 passed')

def check_type_criterion():
    """V = L + M with L, M of dim 2 and 2n; a^b with no L(x)M component and
    independent L-parts forces a,b in L (Lemma 5(b)), tested on random data."""
    for _ in range(2000):
        aL = [rng.randint(-5, 5) for _ in range(2)]
        bL = [rng.randint(-5, 5) for _ in range(2)]
        if aL[0]*bL[1]-aL[1]*bL[0] == 0:
            continue
        aM = [rng.randint(-5, 5) for _ in range(4)]
        bM = [rng.randint(-5, 5) for _ in range(4)]
        # L(x)M component of a^b is aL(x)bM - bL(x)aM
        mixed = [[aL[i]*bM[k]-bL[i]*aM[k] for k in range(4)] for i in range(2)]
        if all(x == 0 for row in mixed for x in row):
            assert all(x == 0 for x in aM+bM)
    print('type criterion: vanishing mixed part forces the plane into L')

# ------------------------------------------------------- 2. Hodge covolume
def check_covolume():
    for _ in range(500):
        # a real 2-plane with alternating form delta and a compatible complex
        # structure C (C^2=-1, Q(Cx,Cy)=Q(x,y), Q(Cx,x)>0)
        delta = rng.choice([-1, 1])*rng.randint(1, 50)
        t = complex(rng.uniform(-3, 3), rng.uniform(0.1, 4))
        # omega = e - t f; C acts by -i on omega, +i on conj(omega)
        def coords(z):  # z*omega + conj(z omega) in basis e,f
            return ((z+z.conjugate()).real, (-(z*t)-(z*t).conjugate()).real)
        def solve(x):
            # find z with coords(z)=x
            a, b = x
            # z*omega + c.c. : e-coeff 2Re z, f-coeff -2Re(z t)
            re = a/2
            # -2(re*t.real - im*t.imag) = b
            im = (b/2 + re*t.real)/t.imag
            return complex(re, im)
        def C(x):
            z = solve(x)
            return coords(-1j*z)
        def Q(x, y):
            return delta*(x[0]*y[1]-x[1]*y[0])
        e, f = (1.0, 0.0), (0.0, 1.0)
        s = 1 if Q(C(e), e) > 0 else -1
        h = lambda x, y: s*Q(C(x), y)
        G = h(e, e)*h(f, f)-h(e, f)*h(f, e)
        assert abs(h(e, f)-h(f, e)) < 1e-8*abs(delta)
        assert h(e, e) > 0 and abs(G-delta**2) < 1e-7*delta**2
    print('500 Hodge covolumes equal the Pfaffian |Q(e,f)|')

# ------------------------------------------------- 3. the symmetric cube
G3 = [[0, 0, 0, 3], [0, 0, -1, 0], [0, 1, 0, 0], [-3, 0, 0, 0]]

def induced_form():
    """Q^{(x)3} on fully symmetrized monomials, divided by 12."""
    from itertools import permutations
    Q1 = [[0, 1], [-1, 0]]
    mons = [(3, 0), (2, 1), (1, 2), (0, 3)]
    def word(m): return [0]*m[0]+[1]*m[1]
    G = []
    for m in mons:
        row = []
        for n in mons:
            s = 0
            for p in permutations(word(m)):
                for q in permutations(word(n)):
                    t = 1
                    for i in range(3):
                        t *= Q1[p[i]][q[i]]
                    s += t
            assert s % 12 == 0
            row.append(s//12)
        G.append(row)
    return G

def Q3(x, y):
    return sum(x[i]*G3[i][j]*y[j] for i in range(4) for j in range(4))

def AB(a, b, c):
    return (a*a, 0, -3*a*c, b*c), (0, 3*a*a, -3*a*b, b*b-a*c)

def saturated_pfaffian(A, B):
    """Pfaffian of the saturation of ZA+ZB in Z^4, by direct enumeration.
    If sA+tB is integral then (s,t) times each 2x2 coordinate minor matrix is
    integral, so the adjugate gives p_ij*(s,t) in Z^2 for every minor p_ij and
    hence m*(s,t) in Z^2 for their gcd m. Enumerating (s,t) in (1/m)Z^2 mod Z^2
    therefore finds the whole quotient group, whose order is the index."""
    m = 0
    for x in wedge(A, B).values():
        m = gcd(m, x)
    index = sum(1 for i in range(m) for j in range(m)
                if all((i*A[k]+j*B[k]) % m == 0 for k in range(4)))
    return abs(Q3(A, B))//index, index

def check_symmetric_cube():
    assert induced_form() == G3
    # quadratic tau: omega^3 = A + tau B (up to the scale a^2)
    for (a, b, c) in [(1, 0, 1), (2, 1, 3), (3, -2, 5), (5, 3, 7), (7, 6, 11)]:
        D = b*b-4*a*c
        tau = (-b+cmath.sqrt(D))/(2*a)
        w3 = [1, 3*tau, 3*tau**2, tau**3]
        A, B = AB(a, b, c)
        assert all(abs(a*a*w3[k]-(A[k]+tau*B[k])) < 1e-9*(1+abs(A[k])+abs(B[k])) for k in range(4))
    # Pluecker coordinates and Q(A,B)
    count = 0
    for a in range(1, 31):
        for b in range(-a, a+1):
            for c in range(a, 45):
                if gcd(gcd(a, b), c) != 1 or b*b-4*a*c >= 0:
                    continue
                D = b*b-4*a*c
                A, B = AB(a, b, c)
                P = wedge(A, B)
                assert [P[k] for k in sorted(P)] == [a*a*x for x in
                        (3*a*a, -3*a*b, b*b-a*c, 9*a*c, -3*b*c, 3*c*c)]
                assert Q3(A, B) == 3*a*a*D
                cont = 0
                for x in P.values(): cont = gcd(cont, x)
                assert cont == a*a*gcd(3, D)
                count += 1
                if a <= 6 and c <= 12:
                    d, idx = saturated_pfaffian(A, B)
                    assert idx == cont and d == 3*(-D)//gcd(3, D)
    print(f'{count} primitive CM forms: d = 3|D|/gcd(3,D), Pluecker content a^2 gcd(3,D)')
    # Pluecker test for rationality: tau+conj(tau) and tau*conj(tau)
    for _ in range(200):
        tau = complex(rng.uniform(-2, 2), rng.uniform(0.2, 3))
        w, wb = [1, 3*tau, 3*tau**2, tau**3], [1, 3*tau.conjugate(), 3*tau.conjugate()**2, tau.conjugate()**3]
        p = {k: w[k[0]]*wb[k[1]]-w[k[1]]*wb[k[0]] for k in combinations(range(4), 2)}
        assert abs(p[(0, 2)]/p[(0, 1)]-2*tau.real) < 1e-9
        assert abs(p[(1, 2)]/p[(0, 1)]-3*abs(tau)**2) < 1e-8
    print('Pluecker ratios recover tau+conj(tau) and 3|tau|^2')

def reduced_forms(maxD):
    """Primitive reduced positive forms (a,b,c): |b|<=a<=c, b>=0 if |b|=a or a=c."""
    out = []
    for a in range(1, isqrt(maxD//3)+2):
        for b in range(-a+1, a+1):
            for c in range(a, (maxD+b*b)//(4*a)+1):
                D = b*b-4*a*c
                if -D > maxD or D >= 0:
                    continue
                if a == c and b < 0:
                    continue
                if gcd(gcd(a, b), c) != 1:
                    continue
                out.append((a, b, c, D))
    return out

def check_growth():
    X = 6000
    forms = reduced_forms(X)
    ds = sorted(3*(-D)//gcd(3, D) for (a, b, c, D) in forms)
    rows = []
    for x in (750, 1500, 3000, 6000):
        n = sum(1 for d in ds if d <= x)
        rows.append((x, n, n/x**1.5))
    # ratios stay in a fixed window, consistent with #{d<=X} of order X^{3/2}
    rat = [r[2] for r in rows]
    assert max(rat)/min(rat) < 1.25, rows
    # the explicit lower-bound family of Proposition 4
    T = 40
    fam = [(a, b, c) for a in range(T, 2*T+1) for b in range(1, T//4+1)
           for c in range(3*T, 4*T+1) if gcd(a, b) == 1]
    assert all(abs(b) <= a <= c and 3*(4*a*c-b*b)//gcd(3, b*b-4*a*c) <= 96*T*T for a, b, c in fam)
    assert len(set(fam)) == len(fam) and len(fam) >= T**3//10
    print('counts of CM points with d<=X:', ', '.join(f'X={x}: {n}' for x, n, _ in rows))
    print(f'lower-bound family at T={T}: {len(fam)} reduced primitive forms with d<=96T^2')

if __name__ == '__main__':
    check_bivector()
    check_type_criterion()
    check_covolume()
    check_symmetric_cube()
    check_growth()
    print('All rank-two checks passed')

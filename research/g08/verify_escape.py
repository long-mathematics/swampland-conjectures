#!/usr/bin/env python3
"""Local checks for Proposition 4. Use Python 3, SymPy and mpmath without -O.
Read just the data literal in verify_g08.py, without executing its searches.
"""
from ast import parse, Assign, literal_eval
from itertools import combinations
from pathlib import Path
import sympy as s
from mpmath import mp

tree = parse(Path(__file__).with_name("verify_g08.py").read_text())
cases, = (literal_eval(t.value) for t in tree.body
          if isinstance(t, Assign) and getattr(t.targets[0], "id", "") == "CASES")
assert len(cases) == 14
I = s.eye(4)
J = I.extract([2, 3, 0, 1], range(4))
J[2:, :] = -J[2:, :]
v = I[:, 1]
T = I + v*v.T*J
X, r = s.symbols("X r")
for ex, (d, h), name, _ in cases:
    alphas = list(map(s.Rational, ex.split()))
    assert sum(alphas) == 2
    U = s.Matrix([[1,1,0,0],[0,1,0,0],[d,d,1,0],[0,-h,-1,1]])
    R = T*U
    assert T.T*J*T == U.T*J*U == J
    assert (T-I).rank() == 1 and (T-I)**2 == s.zeros(4)
    # Check all roots with multiplicities using complete cyclotomic orbits.
    multiset = list(alphas)
    cp = 1
    while multiset:
        q = int(multiset[0].q)
        for i in range(1,q):
            if s.gcd(i,q) == 1:
                multiset.remove(s.Rational(i,q))
        cp *= s.cyclotomic_poly(q, X)
    assert s.expand(cp) == R.charpoly(X).as_expr()
    V = s.Matrix.hstack(*(U**i*v for i in range(4)))
    assert V.det() == d**2
    assert list((v.T*J*V)[0,:]) == [0,-h,-d-2*h,-4*d-3*h]
    N = [u*u.T*J for u in V.columnspace()]
    basis = N + [a*b-b*a for a,b in combinations(N,2)]
    assert s.Matrix.hstack(*(a.reshape(16,1) for a in basis)).rank() == 10
    # Apply the actual hypergeometric operator to x^r, divided by x^r.
    # theta = -(1-x) d/dx. Dictionary keys are Laurent powers of x.
    def apply(factors):
        a = {0:s.Integer(1)}
        for c in factors:
            b = {}
            for i,w in a.items():
                b[i] = b.get(i,0) + (r+i+c)*w
                b[i-1] = b.get(i-1,0) - (r+i)*w
            a = b
        return a
    a,b = apply([0]*4),apply(alphas)
    assert s.expand(a[-4]-b[-4]) == 0
    P = s.factor(a[-3]-b[-3]+b[-4])
    assert P == r*(r-1)**2*(r-2)
    assert [j for j in range(3) if s.diff(P,r).subs(r,j)==0] == [1]
    print(name, "cyclotomic OK, Lie rank 10, logarithmic order 1")
for sign in (1,-1):
    Q = s.zeros(4)
    Q[0,3], Q[3,0], Q[1,2], Q[2,1] = 1,-1,sign,-sign
    G = s.Matrix([[1,0,0,0],[1,1,0,0],[1,0,1,0],[0,sign,-sign,1]])
    assert G.T*Q*G == Q
    assert (G[:,:2].T*s.diag(1,-1,1,-1)*G[:,:2]).det() == -3
    D = G-I
    odd = D-D**2/2+D**3/3
    odd[2,0] = odd[3,1] = 0
    assert (I+odd+odd**2/2+odd**3/6)[:,0] == s.Matrix([1,1,0,0])
print("Projection example verified over the rationals for both signs")

# Exact formal test for the 1/m^2 coefficient in (3).
A,C,d,H1,b1,sg,L,M,t = s.symbols("A C d H1 b1 sigma LogLambda logm t", nonzero=True)
lam = -A/(sg*C*d)
z2 = lam*(M-L)/(2*s.pi*s.I*sg)-(H1*lam+sg*C*b1*lam**2)/(sg*C*d)
y = lam+t*z2
res = A+H1*t*y+C*y*(d+b1*t*y)*(sg+t*(L-M)/(2*s.pi*s.I))
assert all(s.simplify(s.expand(res).coeff(t,i))==0 for i in (0,1))
print("Second coefficient cancels the rescaled first-order residual symbolically")

# Stress test only, no claim that these germs underlie a VHS.
mp.dps = 75
A,C,d = mp.mpc(1,2),mp.mpc(1,-1),mp.mpc(2,1)
H1,b1 = mp.mpc(2,-1),mp.mpc(-1,1)
tau = 2*mp.pi*mp.j
count = 0
for k in (1,2,3,5):
    for sg in (-1,1):
        for m in (10**6,10**9,10**12):
            t = mp.mpf(m)**(-mp.mpf(1)/k)
            roots = []
            for j in range(k):
                lam = mp.exp((mp.log(-A/(sg*C*d))+tau*j)/k)
                def F(x):
                    return A+H1*x+C*x**k*(d+b1*x)*(sg*m+mp.log(x)/tau)
                x = mp.findroot(F, t*lam, solver='newton')
                assert abs(F(x)) < mp.mpf('1e-55')
                assert abs(x/t-lam) < 10*(t+mp.log(m)/m)
                assert abs(t*mp.diff(F,x)-sg*k*C*d*lam**(k-1)) < 100*(t+mp.log(m)/m)
                if k == 1:
                    z2 = lam*(mp.log(m)-mp.log(lam))/(tau*sg)-(H1*lam+sg*C*b1*lam**2)/(sg*C*d)
                    assert abs(x-lam/m-z2/m**2) < 20*mp.log(m)**2/m**3
                assert all(abs(x-u)>t/2 for u in roots)
                roots.append(x)
                count += 1
print(count, "numerical roots tested on model germs, k = 1, 2, 3, 5 and both signs")

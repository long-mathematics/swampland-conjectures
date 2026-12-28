"""Shell norm, barrier margins and end characters in covering coordinates."""
from math import gcd

import sympy as sp

r, a, delta, Y, S, U, V, R = sp.symbols("r a Delta Y S U V R", positive=True)
P = r**2-a**2
sigma = P+a**2*S
eta = sp.Matrix([Y, a*S])
chi = sp.Matrix([-a*Y, P])
g = U**2*sp.diag(sigma/delta, (delta*eta*eta.T+S*chi*chi.T)/sigma)
gi = g.inv().applyfunc(sp.factor)
drdy = gi[0, 0]*gi[1, 1]-gi[0, 1]**2
assert sp.factor(drdy-(P**2+a**2*S*delta)/(U**4*sigma**2*Y**2)) == 0
# In fact the bound 2 can be improved to 1, since Delta <= P.
assert sp.expand(r**2*sigma-P**2-a**2*S*delta
                 -a**2*(P+S*(r**2-delta))) == 0
d, b, eps, L = sp.symbols("d b epsilon L", positive=True)
u = r-R
D = u*(u+2*d)
assert sp.factor(D-u**2-2*u*d) == 0
assert all(z > 0 for z in sp.expand((16*D-9*r**2).subs(r, 4*R+L)).as_poly(R, L, d).coeffs())
bound = 1/(2*u)-6*b/u**2-6*eps/r
# With u >= 24 b and epsilon <= 1/100 the bracket is at least 19/(100 u).
assert sp.factor(bound-19/(100*u)-(u-24*b)/(4*u**2)
                 -6*(sp.Rational(1, 100)-eps)/r-6*R/(100*u*r)) == 0
print("angular inverse, form energy and shell level margin passed")

hyper = sp.Matrix([[0, 1], [1, 0]])
for p in (5, 7):
    gram = (-sp.diag(hyper, 5*hyper, 5*hyper) if p == 5
            else -sp.diag(7*hyper, sp.Matrix([[4, 1], [1, 2]])))
    n = gram.rows
    x = sp.Matrix(sp.symbols("x:"+str(n)))
    kk, k = sp.symbols("n k")
    tests = [sp.zeros(n, 1), *sp.eye(n).columnspace()]
    pair = 2 if p == 5 else 0
    tests.append(tests[pair+1]+tests[pair+2])
    vec = gram.inv()*x
    rows = []
    labels = list(x)+[kk, k]
    for z in tests:
        lam = p*gram.inv()*z
        assert all(t.is_Integer for t in lam)
        qxx = (lam.T*gram*lam)[0]
        transformed = kk-(vec.T*gram*lam)[0]-k*qxx/(2*p)
        reread = (vec+k*lam/p)
        assert sp.expand((reread.T*gram*reread)[0]/2+transformed*k/p
                         -(vec.T*gram*vec)[0]/2-kk*k/p) == 0
        row = [sp.expand(transformed).coeff(label) for label in labels]
        rows.append(row)
    N = sp.Matrix(rows)
    assert all(z.is_Integer for z in N)
    assert abs(N.det()) == p**n/abs(gram.det())
    for J in range(3, 510, 2):
        if J % p:
            assert gcd(abs(int(N.det())), J) == 1
    print("p", p, "numerator determinant", N.det(), "and label norm passed")

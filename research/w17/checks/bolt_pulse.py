"""Symbolic checks of the shear pulse and the exact Schwarzschild comparison."""
import sympy as sp

u, U, v, p, dp, alpha, beta, t, v0, Delta, K, m = sp.symbols(
    'u U v p dp alpha beta t v0 Delta K m', positive=True)
f = sp.Function('f')(v)
q = sp.diag(v**2, v**2, 1, sp.exp(2*f), sp.exp(-2*f))
B = (q.inv()*q.diff(v)/2).applyfunc(sp.simplify)
theta = B.trace()
assert theta == 2/v
assert sp.simplify((theta.diff(v)+(B*B).trace())/theta-v*f.diff(v)**2) == 0
# Test the integral normalization on three polynomial profiles.
for j in [2, 3, 5]:
    F = (t*(1-t))**j*(1+t)
    norm = sp.integrate((v0+Delta*t)*F.diff(t)**2, (t, 0, 1))
    a2 = K*Delta/norm
    assert sp.cancel(sp.integrate((v0+Delta*t)*a2*F.diff(t)**2/Delta,
                                  (t, 0, 1))-K) == 0
    assert sp.limit(a2, Delta, 0) == 0

# Change from (u,v,x) to (U,s,x), with p=ds/dv and dp=dp/dv.
jac = sp.Matrix([[p, dp*U/p, 0], [0, 1/p, 0], [0, 0, 1]])
g = sp.Matrix([[0, -1, 0], [-1, 2*u*alpha, u*beta], [0, u*beta, 1]])
pulled = jac.T*g.subs(u, p*U)*jac
expected = g.subs({u: U, alpha: (alpha-dp/p)/p})
assert (pulled-expected).applyfunc(sp.cancel).is_zero_matrix
for j in range(1, 9):
    jet = sum((i+2)*u**i for i in range(10))
    assert jet.subs(u, p*U).diff(U, j).subs(U, 0) == p**j*jet.diff(u, j).subs(u, 0)

# Eddington-Finkelstein reference. The affine transverse coordinate uses
# radial energy (1-2m/v)/2. Remove the removable pole from the w derivatives.
F0 = 1-2*m/v
r = v-u*F0/2
w_u = r/(v-u/2)
w_v = -m*u**2/(v**2*(v-u/2))
assert sp.cancel(w_u.diff(v)-w_v.diff(u)) == 0
jac2 = sp.Matrix([[w_u, w_v], [r.diff(u), r.diff(v)]])
ref = sp.Matrix([[2*m/r-1, -1], [-1, 0]])
g2 = (jac2.T*ref*jac2).applyfunc(sp.cancel)
assert g2[0, 0] == 0 and g2[0, 1] == -1
assert g2[1, 1].subs(u, 0) == g2[1, 1].diff(u).subs(u, 0) == 0
assert r.subs(v, 2*m) == 2*m
assert sp.cancel((r**2).diff(u).subs(u, 0)+v-2*m) == 0
assert all((r**2).diff(u, j).subs(v, 2*m).simplify() == 0 for j in range(1, 9))
print("vacuum pulse normalization, affine transport weights and horizon reference passed")

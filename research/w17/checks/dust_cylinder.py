"""Counter-rotating dust with a prescribed specific charge."""
import sympy as sy

n, a, b, k, m, v, B, j = sy.symbols("n a b k m v B j")
# m=8 pi rho, j=4 pi e rho v sqrt(1-v^2), k=C'/C
stress = [-m-B**2, B**2, m*v**2+B**2, -B**2]
tr = sum(stress[:3])+n*stress[3]
diag = [sy.factor(u-tr/(n+1)) for u in stress]
fa = (m*(n+v**2)+2*B**2)/(n+1)
fb = (-m*(1-v**2)+2*B**2)/(n+1)
fc = (m*(1+n*v**2)+2*n*B**2)/(n+1)
assert all(sy.factor(x) == 0 for x in [diag[0]+fa, diag[2]-fc, diag[3]+fb])
assert sy.simplify(fa+n*fb-m*v**2-2*B**2) == 0
s = a+n*b
H = s+k
derivatives = {a: fa-H*a, b: fb-H*b, k: -fc-H*k, B: -s*B-j}
err = s*k+(s*s-a*a-n*b*b)/2-B**2
d_err = sum(sy.diff(err, x)*dx for x, dx in derivatives.items())
assert sy.factor(d_err+2*H*err).expand() == (2*B*j-m*(a-k*v**2)).expand()

d, t, R, y, A, S, F, D, P = sy.symbols("d t R y A S F D P")
params = {m: 8*sy.pi*d**2*R, v: d*sy.sqrt(t)*y, B: d**3*F}
assert sy.simplify(fa.subs(params)/d**2 -
                   (8*sy.pi*R*(n+d**2*t*y**2)+2*d**4*F**2)/(n+1)) == 0
assert sy.simplify((fa+n*fb).subs(params)/d**4-8*sy.pi*R*t*y**2-2*d**2*F**2) == 0
assert sy.simplify(fc.subs(params)/d**2-
                   (8*sy.pi*R*(1+n*d**2*t*y**2)+2*n*d**4*F**2)/(n+1)) == 0
L = sy.symbols("L", positive=True)
for expr in derivatives.values():
    assert sy.factor(expr.subs({a:a/L, b:b/L, k:k/L, B:B/L, m:m/L**2, j:j/L**2})
                     -expr/L**2) == 0
# Exterior edge parametrized by the ratio of time to angular slopes.
# From the constraint, p_t^2+n p_z^2+p_phi^2=1 with p_z=(1-p_t-p_phi)/n.
for ndim in range(1, 11):
    pt = sy.Rational(1, 50)
    r = sy.Symbol("r")
    pp = max(sy.solve(pt**2+(1-pt-r)**2/ndim+r**2-1, r))
    pz = (1-pt-pp)/ndim
    assert 0 < pp < 1 and pz < 0 and pz+pp > 0
print("Trace reversal, radial propagation, weak exponents and scaling passed.")

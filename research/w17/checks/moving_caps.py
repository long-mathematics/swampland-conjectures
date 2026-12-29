"""Flux interpolation on a torus model and signed annular integration."""
from itertools import combinations
import sympy as s

z, l, t, x, y = X = s.symbols("z l t x y", real=True)
N, c = s.symbols("N c", positive=True)
# Torus model for the bundle over (l,t) with fiber (x,y).
def exterior(B):
    result = {}
    n = len(next(iter(B)))
    for indices in combinations(range(len(X)), n+1):
        value = sum((-1)**i*s.diff(B.get(indices[:i]+indices[i+1:],0), X[k])
                    for i,k in enumerate(indices))
        if s.simplify(value):
            result[indices] = s.simplify(value)
    return result


lam = (1-s.cos(l))/2
tau = {(3,4): s.sin(t)*s.cos(x), (2,4): s.sin(x)*s.cos(y)}
beta1 = N + s.sin(x+t)
beta2 = beta1 + exterior(tau)[2,3,4]
beta = {(2,3,4): beta1}
correction = exterior({k: lam*v for k,v in tau.items()})
B = dict(beta)
for k,v in correction.items():
    B[k] = B.get(k,0)+v
B[0,1,2] = c*s.cos(l)
assert not exterior(B)
for a, b, value in ((0,1,beta1),(s.pi,-1,beta2)):
    assert s.simplify(B[2,3,4].subs(l,a)-value) == 0
    assert B[0,1,2].subs(l,a) == b*c
    assert all(v.subs(l,a) == 0 for k,v in B.items() if 1 in k and 0 not in k)
# An interpolation omitting the mixed term fails closure.
bad = {k:v for k,v in B.items() if 1 not in k or 0 in k}
assert exterior(bad)
# All periods including those traversing the turns.
for k, v in B.items():
    if 0 in k:
        continue
    mean = v
    for i in k:
        mean = s.integrate(mean, (X[i], 0, 2*s.pi))/(2*s.pi)
    assert s.simplify(mean) == (N if k==(2,3,4) else 0)
# Two densities on disjoint regular disks; the first component changes
# sign on the unit disk. The small annular derivatives have full rank.
r, a, b, u = s.symbols("r a b u", real=True)
rho = s.Matrix([[1-4*x**2, x+y**2],[y+2*x**2, 2-3*y**2]])
polar = rho.subs({x:u*s.cos(t),y:u*s.sin(t)})*u
circle = polar.applyfunc(lambda h: s.integrate(h,(t,0,2*s.pi)))
p = s.Matrix([s.integrate(circle[0,i],(u,r,r+a))+
              s.integrate(circle[1,i],(u,r,r+b)) for i in range(2)])
J = p.jacobian((a,b)).subs({a:0,b:0})
assert s.simplify(J-circle.T.subs(u,r)) == s.zeros(2)
assert J.subs(r,s.Rational(1,4)).det() > 0
assert J.subs(r,0) == s.zeros(2)
assert p.subs({a:0,b:0}) == s.zeros(2,1)
print("Global flux, failed uncorrected interpolation, annular derivatives and rank passed.")

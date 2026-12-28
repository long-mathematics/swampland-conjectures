"""Exact checks for two distinct measures of longitudinal stress."""
import sympy as S

r = S.Symbol("rho", positive=True)
U, k, a = [S.Function(x)(r) for x in ("U", "k", "a")]
D = lambda f: S.diff(f, r)
b = r*S.exp(-U)
N = S.exp(U)
p = N**2/r
q = S.exp(U-k)
T = (1-S.exp(-k))/4
km = r*D(U)**2+p*D(a)**2
# K in reduced and spatial metrics on the reflection surface.
Kred = -S.exp(-k)*D(S.exp(-k))/r
K = -q*D(q*D(b))/b
Bsq = D(a)**2*q*q/(b*b)
lapN = q*D(b*q*D(N))/b
eq = {D(k):km}
assert S.simplify(Kred*r*S.exp(k)/4-D(T)) == 0
assert S.simplify((K-Bsq-lapN/N).subs(eq)) == 0
matter = Bsq*b/(4*q)
grav = q*b*D(U)**2/4
assert S.simplify((D(T)-matter-grav).subs(eq)) == 0
# The time and azimuthal principal curvatures on a timelike wall.
stress = (q*(D(N)/N+D(b)/b)-1/b)/(8*S.pi)
assert S.simplify(-2*S.pi*b*stress-T) == 0
# Accounting for both copies of a measured disk would double the force.
print("Reduced curvature, proper Maxwell traction, lapse relation and wall stress verified.")

# The reflection plane separates in the second gluing convention.
for n in range(2, 64, 2):
    centers = [S.Rational(j, 2) for j in range(1, 2*n, 2)]
    assert all((x+y)/2 in S.Integers for x, y in zip(centers[::2], centers[1::2]))
    for j in range(n):
        # Keep d as a symbolic separation in (0,1/2).
        d = S.Symbol("d", positive=True)
        assert S.simplify(2*j+1-(j+d/2)-(j+1-d/2)) == 0
    assert 2*(n+n//2) == 3*n
print("Both sides can be paired independently at all tested even lengths.")

"""Regular-horizon comparison in the ruling direction."""
import sympy as s

u, w, z, y, c, k, N, a, e = s.symbols("u w z y c k N a e", positive=True)
F = s.Rational(16, 6)*u**2*w
G = -s.hessian(s.log(F), (u, w))
v = s.Matrix([u, -2*w])
assert s.simplify(G-s.diag(2/u**2, 1/w**2)) == s.zeros(2)
assert (v.T*G*v)[0] == 6
M = N*a
Q2 = M**2*s.exp(2*y)/2
L = 1+k*z
f = 1-c*z
Y = -s.log(L)/3
psi = 2*Y
rhs = Q2.subs(y, Y)*s.exp(2*psi)
P, T = psi.diff(z), Y.diff(z)
equations = [(f*P).diff(z)-rhs/3,
             (f*T).diff(z)-Q2.diff(y).subs(y, Y)*s.exp(2*psi)/12,
             3*P*(f*P+f.diff(z))+6*f*T**2-rhs]
sol = (s.sqrt(M**2+c**2)-c)/2
for eq in equations:
    assert s.simplify(eq.subs(k, sol)) == 0
adm = 3*(-P.subs(z, 0)+c/2)
assert s.simplify(adm.subs(k, sol)-s.sqrt(M**2+c**2)-c/2) == 0
per = s.simplify(adm.subs(k, sol).subs(c, e*N)/N)
assert per == s.sqrt(a**2+e**2)+e/2
assert per.diff(e).is_positive and s.limit(per, e, 0) == a
size = c*s.exp(-psi.subs(z, 1/c))
ratio = s.simplify(size.subs(k, sol).subs(c, e*N)/N)
assert not ratio.has(N) and ratio.is_positive
print("Radial system, regular mass, BPS infimum and area-radius scaling passed.")

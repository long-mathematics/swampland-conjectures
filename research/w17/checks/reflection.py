"""The plus quartic of x_i -> x_(1-i), including its infinitesimal deformations."""
from itertools import combinations_with_replacement
import sympy as s

z = s.symbols("z0:4")
h = s.symbols("h0:4")
idx = (0, 0, 1, 2, 3, 3, 2, 1)
x = [z[i]+(-1 if k in (1, 5, 6, 7) else 1)*h[i] for k, i in enumerate(idx)]
assert all(x[(1-i) % 8] == x[i].xreplace({a: -a for a in h}) for i in range(8))
assert all((-1)**i == -(-1)**((1-i) % 8) for i in range(8))
u, v, w, t = s.symbols("u v w t")
F = s.Matrix([s.expand(u*(x[i]**2+x[i+4]**2)
              + v*(x[(i-1) % 8]*x[(i+1) % 8]+x[i+3]*x[(i+5) % 8])
              + w*x[(i-2) % 8]*x[i+2]) for i in range(4)])
assert all(F[i].xreplace({a: -a for a in h}) == F[(1-i) % 4] for i in range(4))
zero = {i: 0 for i in h}
q = F.subs(zero)[::2, :]
assert q[0] == u*z[0]**2+u*z[3]**2+v*z[0]*z[1]+v*z[2]*z[3]+w*z[1]*z[2]
assert q[1] == u*z[1]**2+u*z[2]**2+v*z[0]*z[2]+v*z[1]*z[3]+w*z[0]*z[3]
sample = {u: 3, v: -4, w: 10}
disc = s.Poly(s.hessian(q[0]+t*q[1], z).subs(sample).det(), t)
assert disc.degree() == 4 and disc.discriminant() != 0
assert s.expand(disc.as_expr()+16*(11*t*t+26*t+11)*(19*t*t-42*t+19)) == 0
print("Plus quartic has a square-free pencil at (1,2,3).")

# Normal directions are four linear forms constrained by the odd derivatives.
D = F[::2, :].jacobian(h).subs(zero)
mon = list(combinations_with_replacement(z, 2))


def coordinates(pair):
    return s.Matrix([s.Poly(f, z).coeff_monomial(i*j) for f in pair for i, j in mon])


C = s.Matrix.hstack(*[coordinates(D[:, i]*a) for i in range(4) for a in z],
                    *[coordinates(s.eye(2)[:, j]*b) for j in range(2) for b in q])
assert C.shape == (20, 20)
assert C.subs(sample).rank() == 19
assert C.det(method="domain-ge") == 0
print("The normal deformation space of the general quartic has dimension one.")

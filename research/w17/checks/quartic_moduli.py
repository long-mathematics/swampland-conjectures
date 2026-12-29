"""Normal matching in a simple flop and the elliptic cohomology calculation."""
from itertools import combinations
from math import comb
import sympy as s

x, y, z, r, a, t = s.symbols("x y z r a t")
D = s.Matrix([[x, y], [a*x, a*y]])
E = s.Matrix([[x, r*x], [z, r*z]])
assert D.det() == E.det() == 0
assert D.subs({y: r*x, a: z/x}) == E
# Simultaneous graph straightening. The lower row and second column may be
# shifted by multiples of the first, with coefficients depending on x.
f, g = s.Function("f")(x), s.Function("g")(x)
L = s.Matrix([[1, 0], [-f, 1]])
R = s.Matrix([[1, -g], [0, 1]])
assert (L*D*R-D.subs({a: a-f, y: y-g*x})).applyfunc(s.expand) == s.zeros(2)
assert (L*E*R-E.subs({z: z-f*x, r: r-g})).applyfunc(s.expand) == s.zeros(2)

# On the main branch the map is diag(x,1). On the tail the original two
# O(-1) coordinates at r=infinity are r*z and r*x, with t=1/r.
equations = s.Matrix([z, x*r])
assert equations.subs({z: a*x, r: y/x}).jacobian((a, y)) == s.diag(x, 1)
assert equations.jacobian((z, x)) == s.diag(1, r)
# A pole in the second old coordinate is allowed at r=0. The new
# coordinates (delta z, delta(rx)) are regular. Regularity at infinity
# kills all of the first and retains exactly a constant in the second.
for degree in range(15):
    for i in (0, 1):
        at_infty = (r**(degree+1-i)).subs(r, 1/t)
        assert (s.denom(at_infty) == 1) == (i == 1 and degree == 0)
# Matching to a constant in the second coordinate removes the pole in
# the first normal coordinate of the main branch.
for i in range(-1, 12):
    assert s.expand(x*x**i).subs(x, 0) == (1 if i == -1 else 0)
print("Both flop charts, row and column shifts and the pole matching agree.")

# Independent ranks of exterior powers and their Leray convolution.
betti = [sum(1 for _ in combinations(range(4), k)) for k in range(5)]
assert betti == [1, 4, 6, 4, 1] and sum(betti) == 16
table = [[comb(2, j)*comb(2, k) for j in range(3)] for k in range(3)]
assert [sum(table[i][j] for i in range(3) for j in range(3) if i+j == k)
        for k in range(5)] == betti
assert all(sum((-1)**(j+1)*v for j, v in enumerate(row)) == 0 for row in table)
print("The three perverse Euler characteristics vanish. Total dimension is 16.")

"""Local threshold order, charge marking and finite-shear controls."""
from math import comb
from sympy import Matrix, Rational, symbols, eye, zeros, log, simplify, diff

# Full dimension of the (1,4) system modulo the stabilizer of the
# full-rank (1,1) section in PGL(2) x PGL(5).
stabilizer = (2**2-1) + (5**2-1) - (2*5-1)
parameters = 2*comb(8, 4)-comb(7, 3)-1
assert parameters-stabilizer == 86
n, k = 16, 15
q = eye(k).row_join(-Matrix.ones(k, 1))
assert q.rank() == k and q*Matrix.ones(n, 1) == zeros(k, 1)
assert q*q.T == eye(k)+Matrix.ones(k)
assert (q*q.T).det() == 16

z, scale, a = symbols("z scale a", positive=True)
f = z**2*log(z/scale)
assert simplify(diff(f, z) - (2*log(z/scale)+1)*z) == 0
assert diff(f, scale) == -z**2/scale
assert diff(f, scale, z) == -2*z/scale
assert diff(f, scale, scale) == z**2/scale**2
assert simplify(diff(f, z, z)-2*log(z/scale)-3) == 0
assert diff(z*a*scale, z).subs(z, 0) == a*scale

g = k + 2
S = zeros(g).row_join(-eye(g)).col_join(eye(g).row_join(zeros(g)))
def shear(m):
    return eye(g).row_join(zeros(g)).col_join(m.row_join(eye(g)))

R = Matrix(k, 2, lambda i, j: Rational(i+1, j+3))
mixed = zeros(k).row_join(R).col_join(R.T.row_join(zeros(2)))
shift = shear(mixed)
assert shift.T*S*shift == S
for i in range(n):
    u = q[:, i].col_join(zeros(2, 1))
    mon = shear(u*u.T)
    assert shift*mon == mon*shift and mon.T*S*mon == S

# Surviving magnetic test sees the shift while electric tests do not.
p = eye(g)[:, 0]
change = -(mixed*p)[k:, :].col_join(zeros(2, 1))
assert change[0] == -Rational(1, 3)
# In (B,D) order the first block of the charge shift is zero.
delta = zeros(2, 1).col_join(change[:2, :])
ss = zeros(2).row_join(-eye(2)).col_join(eye(2).row_join(zeros(2)))
assert (ss*delta)[0] == Rational(1, 3) and (ss*delta)[2:, :] == zeros(2, 1)
# Imaginary mixing control at the common section.
for j in (-2, 0, 1, 2):
    lam = Rational(j, 3)
    y = eye(3)
    y[1, 2] = y[2, 1] = lam
    assert y.det() == 1-lam**2 > 0
    surviving = (0, 2)
    assert y.extract(surviving, surviving).inv()*y.extract(surviving, (1,)) == Matrix([0, lam])
print("Wilsonian matching: 86 directions, 16 thresholds, finite shear preserves local monodromies")

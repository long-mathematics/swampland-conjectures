"""Order-five induction edge, no-flux D6 representative and screening checks."""
from frame import (sy, product, A, C, L, P, S, Sm, Sp, R, H, M, tt, b, g, G,
                   x, w, rho, m, cx, cw, k, d, eta, Z, theta, odd, even, od, ev,
                   cliff, trans, affine, integral, smith_normal_form)


def factors(matrix):
    return [abs(i) for i in smith_normal_form(matrix, domain=sy.ZZ).diagonal()]


def shear(y):
    return trans(y)[8:, :8]


def orbit(seed, disp, order):
    h = affine(trans(seed), trans(theta)*disp.col_join(sy.zeros(8, 1)))
    out = sy.eye(17)
    for i in order:
        out *= g**i*h*g**(-i)
    assert out[:16, :16] == sy.eye(16)
    return out[:16, 16]


def one(v):
    return M[:, [0, 1, 2, 4]]*v


assert factors(sy.eye(8)-Sp) == factors(sy.eye(8)-Sm) == [1]*6+[5]*2
assert factors(sy.eye(16)-G) == [1]*12+[0]*4
assert integral((cw*Z + eta*tt.T*H/5)*M)
assert not integral(Z*k) and not integral(Z*d)
assert integral(5*Z) and integral(cw*tt/5)
for idx in [even, odd]:
    induced = 5*Z*cw[:, idx]
    assert integral(induced)
    assert sum(i % 5 != 0 for i in factors(induced)) == 1

# Establish the kernel on every twist-neutral integer residue.
n0 = n1 = 0
for v in product(range(5), repeat=4):
    y = sy.Matrix(v)
    if (rho.T*C*y)[0] % 5:
        continue
    jump = cliff(A*y)*k
    assert integral(Z*jump) == integral(P.inv()*y)
    assert integral(Z*(jump-d)) == integral(P.inv()*(y-m))
    n0 += int(integral(Z*jump))
    n1 += int(integral(Z*(jump-d)))
assert n0 == n1 == 25
print("zero and unit residues:", n0, n1)

beta = x[4:, 0]
seed = one(beta) + 2*k
p = cliff(sy.zeros(4, 1).col_join(beta))*k
assert list(od(seed)) == [-1, -1, 2, 0, -1, 0, 0, 0]
assert list(ev(p)) == [0, 0, -1, -1, 1, 1, -1, 0]
assert (beta+sy.Matrix([0, 0, 2, -2])).dot(m) == 0
assert cx*p == -seed and cx*seed == 2*p
assert (tt.T*H*seed)[0] == -1 and (p.T*H*eta)[0] == 1
assert integral(Z*(cw*p-k)) and integral(Z*(cw*seed-d))
assert integral(Z*(seed-b+M[:, 1]))
print("p witness:", list(od(Z*(cw*p-k))))
print("sheet witness:", list(ev(Z*(cw*seed-d))))
assert factors(shear(seed)*A) == [1, 1, 1, 4]
assert factors((sy.eye(8)-R).col_join(shear(seed))) == [1]*7+[4]
assert (shear(seed)*R-shear(S*seed)).det() == 256

for y in [seed, b]:
    undressed = orbit(y, sy.zeros(8, 1), range(5))
    assert undressed == sy.zeros(8, 1).col_join(ev(cw*Z*y).T)
    assert integral(undressed-trans(theta)*x.col_join(sy.zeros(8, 1)))
    screened = orbit(y, -w/5, range(5))
    assert integral(screened)
    print("seed", list(od(y)), "intersection", [(y.T*H*S**j*y)[0] for j in range(1,5)])
print("RR incidence and affine products passed")


# Compare direct products with the dressing formula and the adjacent swap.
swap = [1, 0, 2, 3, 4]
for z in list(sy.eye(8).columnspace()) + [-w/5]:
    forward = orbit(seed, z, range(5))
    switched = orbit(seed, z, swap)
    Y = sum((R**j*z for j in range(5)), sy.zeros(8, 1))
    extra = ev(cliff(w+Y)*Z*seed).T
    assert forward == trans(theta)*Y.col_join(extra)
    delta = ev(cliff(R*z)*seed - cliff(z)*S*seed).T
    assert forward-switched == sy.zeros(8, 1).col_join(delta)
print("ordered products and adjacent interchange passed")


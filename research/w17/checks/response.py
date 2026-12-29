"""Null-source susceptibility, positive Hamiltonians and angular controls."""
import sympy as sp

x, z, t, delta, rho, M = sp.symbols("x z t delta rho M", positive=True)
u = sp.symbols("u", real=True)
lam = sp.diag(1, sp.Rational(1, 2), sp.Rational(1, 37))
a = sp.Matrix([2, -1, 3])
B = (a.T*lam.inv()*a)[0]
for contact in [B, B+5]:
    H = sp.Matrix([[contact*u**2]]).row_join(u*a.T).col_join((u*a).row_join(lam))
    assert H.det().expand() == u*u*(contact-B)*lam.det()
    S = sp.eye(4)
    S[1:, 0] = u*lam.inv()*a
    assert (H-S.T*sp.diag((contact-B)*u**2, lam)*S).applyfunc(sp.expand).is_zero_matrix
    J = H.diff(u).subs(u, 0)[1:, 0]
    assert (J.T*lam.inv()*J)[0] <= H.diff(u, 2)[0, 0]/2
    if contact == B:
        vec = sp.Matrix([1]).col_join(-u*lam.inv()*a)
        assert H*vec == sp.zeros(4, 1)

p = [sp.Rational(i, 15) for i in range(1, 6)]
for c in [[-3, -1, 0, 1, 1], [-3, -3, 1, 1, 1], [1]*5]:
    m = sum(v*w for v, w in zip(p, c))
    variance = sum(v*(w-m)**2 for v, w in zip(p, c))
    excess = (m+3)*(1-m)-variance
    assert excess == sum(v*(w+3)*(1-w) for v, w in zip(p, c)) >= 0

assert sp.integrate(x*(1-x), (x, 0, sp.Rational(3, 4))) == sp.Rational(9, 64)
assert sp.integrate(x/x, (x, 0, 1)) == 1
assert sp.integrate(1/x, (x, 0, 1)) == sp.oo
# The order-j coefficient after dividing by C_j(1)^2.
for j in range(13):
    C = sp.gegenbauer(j, sp.Rational(3, 2), z)
    assert sp.expand(sp.diff(sp.legendre(j+1, z), z)-C) == 0
    I = sp.integrate(2*(1+z)*C, (z, -1, 1))
    norm = sp.integrate(sp.expand((1-z*z)*C**2), (z, -1, 1))
    assert I == 4 and I*C.subs(z, 1)/norm == 2*j+3
    assert (2*j+3)**2*norm/(8*C.subs(z, 1)**2) == sp.Rational(2*j+3, (j+1)*(j+2))
    assert sp.expand(sp.diff((3-rho)/(1-rho)**2, rho, j).subs(rho, 0)/sp.factorial(j)) == 2*j+3

# A soft excitation reproduces the pole normalization with exactly fixed ground energy.
G = (3-rho)/(1-rho)**2
h = M*sp.sqrt(delta*G/2)
H = sp.Matrix([[u**2*h**2/delta, u*h], [u*h, delta]])
assert sp.simplify(H.det()) == 0
assert sp.simplify(H.diff(u, 2)[0, 0]/M**2-G) == 0
assert sp.simplify(sp.pi*h**2/(M**2*delta)-sp.pi*G/2) == 0
print("Susceptibility, contact, exponent bound and 13 angular coefficients passed")

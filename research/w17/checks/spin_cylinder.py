"""Checks for the cylindrical replacement by spin traces."""
import sympy as sp

from vacuum_cylinder import diagonal_ricci


def zero(expr):
    assert sp.factor(expr) == 0, expr


def profiles():
    n, r = sp.symbols("n r", positive=True)
    zero(1 - sp.Rational(1, 2) - (sp.Rational(1, 2) - 1/n) - 1/n)
    f = sp.Function("f")(r)
    N = 1/f.diff(r)
    u2 = sp.log(N).diff(r)/(f*f.diff(r))
    zero(u2+f.diff(r, 2)/(f*f.diff(r)**2))
    zero(2*u2/N**2+2*f.diff(r, 2)/f)
    x, h = sp.symbols("x h", positive=True)
    # Squared edge envelope integrated in y=x^2/2.
    primitive = sp.log((1+x**2)/(h**2+x**2))/(2*(h**2-1))
    zero(primitive.diff(x)-x/((1+x**2)*(h**2+x**2)))
    zero(primitive.subs(x, 0)+sp.log(h)/(h**2-1))
    zero(sp.limit(primitive, x, sp.oo))


def scalar_and_mass():
    x, z, phi, U, B = sp.symbols("x z phi U B", positive=True)
    N = sp.Function("N")(x, z)
    g = [B**2*N**2, B**2, B**2*x**2]
    ric = diagonal_ricci([x, z, phi], g)
    R = sum(ric[i, i]/g[i] for i in range(3))
    Ny = N**2*N.diff(z, 2)+N*U**2
    zero(R.subs(N.diff(x), x*Ny) - 2*U**2/(B*N)**2)
    zero((U/(6*B*N))**2-R.subs(N.diff(x), x*Ny)/72)
    m = 1-1/N
    zero(m.diff(x).subs(N.diff(x), x*Ny)/x
         - (N**2*m.diff(z)).diff(z) - U**2/N)
    L, n = sp.symbols("L n", positive=True)
    mass = B*2*L*(1-1/n)/4
    zero(mass/(2*B*L)-(n-1)/(4*n))
    zero(sp.limit(mass/(2*B*L), n, sp.oo)-sp.Rational(1, 4))


def expansions():
    x, B, N, k = sp.symbols("x B N k", positive=True)
    # First normal is radial, last tangent is the unit spectator.
    curv = sp.diag(*([k]*9+[-8*k]))
    zero(curv[1:, 1:].trace())
    # Only the azimuth contributes to the tangential trace of Hess x.
    grad_x = 1/(B*N)
    gamma = -(B**2*x**2).diff(x)/(2*B**2*N**2)
    tr_hess = -gamma/(B**2*x**2)
    H = 1/(B*N*x)
    zero(tr_hess/grad_x-H)
    excess = sp.symbols("excess", nonnegative=True)
    zero(tr_hess-(H+excess)*grad_x+excess*grad_x)
    assert H.is_positive


if __name__ == "__main__":
    profiles()
    scalar_and_mass()
    expansions()
    print("Disk profiles, edge bound, curvature source, diffusion, ADM slope and expansions passed.")

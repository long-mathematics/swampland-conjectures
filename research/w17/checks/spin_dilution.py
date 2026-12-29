"""Local identities in the small-mass pair and the compactifying shell."""
from sympy import symbols, diff, exp, factor, simplify, Rational, Function, integrate, oo
from vacuum_cylinder import diagonal_ricci


def zero(expr):
    assert simplify(expr) == 0, factor(expr)


def warped_scalar():
    # Base three-metric and Ricci-flat six-fiber of radius exp(s).
    x, z, ph = symbols("x z ph", positive=True)
    N = Function("N")(x)
    s = Function("s")(x, z)
    coords = [x, ph, z]
    g = [exp(-12*s)*N**2, exp(-12*s)*x**2, 1]
    ric = diagonal_ricci(coords, g)
    R = sum(ric[i,i]/g[i] for i in range(3))
    density = exp(-12*s)*N*x
    lap = sum(diff(density*s.diff(c)/g[i], c)/density
              for i, c in enumerate(coords))
    sq = sum(s.diff(c)**2/g[i] for i, c in enumerate(coords))
    Rfull = R-12*lap-42*sq
    claimed = (exp(12*s)*(2*N.diff(x)/(x*N)-42*s.diff(x)**2)/N**2
               +12*s.diff(z, 2)-114*s.diff(z)**2)
    zero(Rfull-claimed)
    zero(density*exp(6*s)/(N*exp(-6*s))-x)
    # Transverse nine-space multiplied by Psi^(4/7).
    D = 9
    zero(Rational(4*(D-1),D-2)-Rational(32,7))
    zero(Rational(2*(D-1),D-2)-Rational(16,7))
    p, A = symbols("p A", positive=True)
    zero((D-1)*Rational(4,D-2)*A/4-Rational(8,7)*A)
    zero(p**Rational(4,7)*p**Rational(12,7)-p**Rational(16,7))


def comparisons():
    M, s, x = symbols("M s x", positive=True)
    # Inner scaling, exterior form, taper costs.
    zero(M**(-12)*M**14-M**2)
    zero(M**20/(M**7)**4-M**(-8))
    zero(integrate(x*M**8/x**4,(x,M**7,oo))-1/(2*M**6))
    # In the overlap where the cone is flattened, Delta(x^2+z^2)=6.
    # A smooth maximum F(x^2) has 2D Laplacian 4(F' + x^2 F'').
    t = symbols("t", positive=True)
    F = Function("F")(t)
    fx = F.subs(t, x**2)
    zero(fx.diff(x, 2)+fx.diff(x)/x
         -4*(F.diff(t)+t*F.diff(t, 2)).subs(t, x**2))
    # The 2-plane part of the four-form sees two inverse e^(-12s)
    # factors, the internal part two inverse e^(2s) factors.
    zero(exp(24*s-4*s)-exp(20*s))
    # A scalar-curvature source rho = 6*w^2 in the flat comparison region.
    w, eta, length, p = symbols("w eta length p", positive=True)
    scalar = Rational(32,7)*p**(-Rational(11,7))*6*eta*w**2/length**2
    zero(scalar/72-Rational(8,21)*eta*w**2/length**2/p**Rational(11,7))


if __name__=="__main__":
    warped_scalar()
    comparisons()
    print("Nine-dimensional warp, z taper, area, form, ADM and conformal-source identities passed.")

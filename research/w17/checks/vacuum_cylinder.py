"""Independent Ricci contraction, ADM vector, collar flux and tension checks."""
from sympy import Matrix, Function, symbols, exp, diff, factor, sqrt, diag


def zero(f):
    assert factor(f) == 0, f


def diagonal_ricci(coordinates, diagonal):
    """Return covariant components from the Christoffel formula."""
    d = range(len(coordinates))
    g = diag(*diagonal)
    C = [[[factor((diff(g[i, j], coordinates[k])+diff(g[i, k], coordinates[j])
                  -diff(g[j, k], coordinates[i]))/(2*g[i, i]))
           for k in d] for j in d] for i in d]
    return Matrix(len(d), len(d), lambda i, j: factor(sum(
        diff(C[k][i][j], coordinates[k])-diff(C[k][i][k], coordinates[j])
        + sum(C[k][i][j]*C[l][k][l]-C[k][i][l]*C[l][k][j] for l in d)
        for k in d)))


def main():
    x, z, theta, a = symbols("x z theta a", positive=True)
    V, N, A, p = (Function(name)(x, z) for name in ("V", "N", "A", "p"))
    coords = [x, z, theta]
    h = [N**2, exp(2*V), x*x*exp(-2*V)]
    ric = diagonal_ricci(coords, h)
    R = sum(ric[i, i]/h[i] for i in range(3))
    K = exp(-2*V)*(V.diff(z, 2)-2*V.diff(z)**2)
    lap = diff(exp(-2*V)*N.diff(z), z)
    zero(R/2-K-(V.diff(x)/x-V.diff(x)**2)/N**2-N.diff(x)/(x*N**3)+lap/N)
    S = V.diff(x)**2+p.diff(x)**2+exp(2*V-2*a*p)*A.diff(x)**2/x**2
    P = exp(-2*V)*p.diff(z)**2+exp(-2*a*p)*A.diff(z)**2/x**2
    Nt = N**2*lap+N*(-V.diff(x)/x+S)+N**3*(P-K)
    matter = sum((p.diff(coords[i])**2+exp(-2*a*p)*A.diff(coords[i])**2/h[2])
                 /h[i] for i in range(2))
    zero((R/2-matter).subs(N.diff(x), x*Nt))
    zero(diff(h[1]*h[2], x)/(2*N*h[1]*h[2])-1/(x*N))
    flow = Nt.subs({V: 0, p: 0}).doit()
    zero(flow/N**2-N.diff(z, 2)-A.diff(x)**2/(x*x*N)-N*A.diff(z)**2/(x*x))

    # Cartesian perturbation for the ADM computation.
    X, Y = symbols("X Y")
    r = sqrt(X*X+Y*Y)
    er = Matrix([X/r, Y/r, 0])
    ez = Matrix([0, 0, 1])
    f = Function("u")(r, z)
    perturbation = f*er*er.T
    c = [X, Y, z]
    vec = Matrix([sum(diff(perturbation[i, j], c[j])-diff(perturbation[j, j], c[i])
                      for j in range(3)) for i in range(3)])
    for t in vec-f*er/r+f.diff(z)*ez:
        zero(t)
    m = symbols("m")
    zero(1/(1-m)**2-1-2*m-m**2*(3-2*m)/(1-m)**2)

    # Flux shape and a radial stress primitive.
    L = symbols("L")
    angular = 1-Function("s")((z-L)/x)
    zero(x*angular.diff(x)+(z-L)*angular.diff(z))
    G = Function("G")(x)
    zero(diff(1-exp(-G), x)-exp(-G)*G.diff(x))
    print("Cylinder Ricci, radial lapse, divergence variable, ADM vector, rays and stress passed.")


if __name__ == "__main__":
    main()

"""Dilaton Melvin equations, normal stress, cone chord and scaling checks."""
from sympy import symbols, exp, diff, Function, log, Matrix, Rational, factor

from vacuum_cylinder import diagonal_ricci, zero


def main():
    t, x, z, theta, a, B = symbols("t x z theta a B", positive=True)
    C = (1+a*a)*B*B/4
    f = 1+C*x*x
    V0 = log(f)/(1+a*a)
    A = B*x*x/(2*f)
    V = Function("V")(x)
    g = [-exp(2*V), exp(2*V), exp(2*V), x*x*exp(-2*V)]
    ric = diagonal_ricci([t, x, z, theta], g)
    # Orthogonal mixed components of the trace-reversed Einstein equation,
    # multiplied by exp(2V), using phi=-a V and exp(2(1+a^2)V)=f^2.
    F2 = (A.diff(x)/x)**2
    EM = f**2*F2
    rhs = [-EM, EM+2*a*a*V.diff(x)**2, -EM, EM]
    for i in range(4):
        for j in range(4):
            q = factor(ric[i, j]*exp(2*V)/g[i])-(rhs[i] if i == j else 0)
            zero(q.subs(V, V0).doit())
    zero(diff(f*f*A.diff(x)/x, x))
    zero(-a*diff(x*V0.diff(x), x)/x+a*EM)
    zero(x*((1+a*a)*V0.diff(x)**2+EM)-2*V0.diff(x))
    zero(A-2/((1+a*a)*B)*(1-1/f))
    # Substitute Lambda for the radial variable in the stress integral.
    exponent = -4+2*a*a/(1+a*a)
    zero(B*B/(8*C)/(-exponent-1)-1/(2*(3+a*a)))

    # Coordinates on the plane unwrapping the cone.
    n, u, v, T = symbols("n u v T", positive=True)
    # u=sin(pi/(2n)), common source at (n,0).
    source = Matrix([n, 0])
    receiver = Matrix([n*(1-2*u*u), 2*n*u*(1-u*u)**Rational(1, 2)])
    q = (source+receiver)/2+(receiver-source)*T*v/(2*n*u)
    zero(q.dot(q)-n*n*(1-u*u)-v*v*T*T)
    zero(q.diff(T).dot(q.diff(T))-v*v)
    zero((q.dot(q)-T*T).subs(T, n*u/v)-n*n*(1-u*u/v**2))
    b = Rational(7, 4)
    assert 2*b-3 > 0 and b-2 < 0
    print("Four-dimensional magnetic field equations, lapse, tension and chord margins passed.")


if __name__ == "__main__":
    main()

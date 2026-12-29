"""Check local wave-map balance, clock bounds and the signed flux test."""
from sympy import Function, symbols, diff, exp, log, Rational
from vacuum_cylinder import zero


def wave_identities():
    t, x = symbols("t x", positive=True)
    u, w, o, X = (Function(n)(t, x) for n in ("u", "w", "o", "X"))
    def wave(f, sign=1):
        return f.diff(t, 2)-f.diff(x, 2)-sign*f.diff(x)/x
    def pair(a, b):
        return (u.diff(a)*u.diff(b)+w.diff(a)*w.diff(b)
                + exp(-2*u)*o.diff(a)*o.diff(b))
    rules = {
        u.diff(t, 2): u.diff(x, 2)+u.diff(x)/x+exp(-2*u)*(o.diff(x)**2-o.diff(t)**2),
        w.diff(t, 2): w.diff(x, 2)+w.diff(x)/x,
        o.diff(t, 2): o.diff(x, 2)+o.diff(x)/x
        + 2*(u.diff(t)*o.diff(t)-u.diff(x)*o.diff(x))}
    e, m = pair(t, t)+pair(x, x), 2*pair(t, x)
    zero((x*e.diff(t)-diff(x*m, x)).xreplace(rules))
    zero((x**2*m.diff(t)-diff(x**2*e, x)+2*x*pair(t, t)).xreplace(rules))
    # Conjugated Maxwell equation and the radial adjoint.
    Y = exp(u)*X
    potential = wave(u)+2*u.diff(x)/x+u.diff(t)**2-u.diff(x)**2
    source = diff(exp(2*u)*X.diff(t)/x, t)-diff(exp(2*u)*X.diff(x)/x, x)
    zero(wave(Y, -1)-Y*potential-x*exp(-u)*source)
    p = Function("p")(x)
    zero((p*wave(Y, -1)-Y*wave(p, -1))/x
         -diff(p*Y.diff(t)/x, t)-diff((Y*p.diff(x)-p*Y.diff(x))/x, x))
    zero(wave(x**2, -1))
    zero(wave(1+x*0, -1))


def estimates():
    R, T, E, x, g, f, k = symbols("R T E x g f k", positive=True)
    d = g/2+E*R/T
    # f <= 3d + sqrt(E*d*(f/2 + E*R/T)) + E*R/T
    # after applying 2 sqrt(AB) <= A+B and moving f/4 to the left.
    rhs = 3*d+(E*d+E*R/T)/2+E*R/T
    slack = Rational(3, 4)*(6+E)*(g+E*R/T)-rhs
    zero(slack-(3+E/2)*g-E**2*R/(4*T))
    s = symbols("s", positive=True)
    zero(diff(x*x*log(R/x)/2+x*x/4, x)-x*log(R/x))
    zero(diff(x*x/2, x)-x)
    zero(diff(-R*exp(-s), s)-R*exp(-s))
    zero(diff((R/T)**(1/(6+E)), R)*R-(R/T)**(1/(6+E))/(6+E))
    # The concentration counterexample with a scalar shift.
    b, h, c, r = symbols("b h c r", positive=True)
    H = 1+b*b*r*r
    X = exp(h)*b*r*r/H
    V = log(H)/c
    zero(diff(X, r)-2*exp(h)*b*r/H**2)
    # u = log(H)-h.  w is constant.  All shifts cancel in the energy.
    energy = diff(log(H)-h, r)**2+H**2*exp(-2*h)*X.diff(r)**2/r**2
    zero(r*energy-2*c*V.diff(r))
    zero(X.subs(b, exp(-h)*k)-k*r*r/(1+exp(-2*h)*k**2*r**2))


if __name__ == "__main__":
    wave_identities()
    estimates()
    print("Wave-map virial, Maxwell adjoint, power estimates and screened core passed.")

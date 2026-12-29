"""Time-dependent polarized EMD system, two target metrics and causal paths."""
from sympy import Function, Matrix, diff, exp, symbols
from vacuum_cylinder import diagonal_ricci, zero


def field_equations():
    t, x, z, h, a = symbols("t x z h a", positive=True)
    v, g, p, A = [Function(n)(t, x) for n in ("V", "g", "p", "A")]
    u = v-a*p
    w = a*v+p
    c = 1+a*a
    k = exp(2*v)*exp(-2*a*p)/x**2
    B = g-v
    coords = (t, x, z, h)
    metric = (-exp(2*B), exp(2*B), exp(2*v), x*x*exp(-2*v))
    R = diagonal_ricci(coords, metric)
    F = Matrix(4, 4, lambda i, j: (A.diff(coords[i]) if j == 3 else 0)
               -(A.diff(coords[j]) if i == 3 else 0))
    f2 = sum(F[i, j]**2/(metric[i]*metric[j])
             for i in range(4) for j in range(4))
    q = k*(A.diff(t)**2-A.diff(x)**2)
    gx = x*(v.diff(x)**2+v.diff(t)**2+p.diff(x)**2+p.diff(t)**2
            + k*(A.diff(x)**2+A.diff(t)**2))
    gt = 2*x*(v.diff(x)*v.diff(t)+p.diff(x)*p.diff(t)+k*A.diff(x)*A.diff(t))
    vx = lambda f: f.diff(x, 2)+f.diff(x)/x
    rules = {v.diff(t, 2): vx(v)+q, p.diff(t, 2): vx(p)-a*q,
             A.diff(t, 2): A.diff(x, 2)-A.diff(x)/x
             + 2*(u.diff(x)*A.diff(x)-u.diff(t)*A.diff(t))}
    zero((gx.diff(t)-gt.diff(x)).xreplace(rules))
    zero((u.diff(t, 2)-vx(u)-c*q).xreplace(rules))
    zero((w.diff(t, 2)-vx(w)).xreplace(rules))
    zero((diff(x*k*A.diff(t), t)-diff(x*k*A.diff(x), x)).xreplace(rules))
    vol = x*exp(2*B)
    lap = sum(diff(vol*p.diff(r)/metric[i], r) for i, r in enumerate(coords))/vol
    zero((lap+a*exp(-2*a*p)*f2/2).xreplace(rules))
    rules.update({g.diff(x): gx, g.diff(t): gt,
                  g.diff(t, 2): g.diff(x, 2)+(gt.diff(t)-gx.diff(x)).xreplace(rules)})
    for i in range(4):
        for j in range(i+1):
            T = sum(F[i, k0]*F[j, k0]/metric[k0] for k0 in range(4))
            if i == j:
                T -= metric[i]*f2/4
            residual = R[i, j]-2*p.diff(coords[i])*p.diff(coords[j])-2*exp(-2*a*p)*T
            zero(residual.xreplace(rules))


def target_metrics():
    x, X, Y, b, dX, dY, r = symbols("x X Y b dX dY r", positive=True)
    D = (1+b*X)**2+(b*Y)**2
    Z = (X+b*(X**2+Y**2))/D
    W = Y/D
    tangent = lambda F: F.diff(X)*dX+F.diff(Y)*dY
    zero((tangent(Z)**2+tangent(W)**2)/W**2-(dX**2+dY**2)/Y**2)
    zero((Z**2+W**2)-(X**2+Y**2)/D)
    zero((b*Z-1)**2+(b*W)**2-1/D)
    zero((Z-b*(Z**2+W**2))*D-X)
    # The x derivative differs from that of the target coordinate by 1/x.
    old = (1/x-dY/Y)**2+(dX/Y)**2
    new = (1/x-tangent(W)/W)**2+(tangent(Z)/W)**2
    zero(x*(new-old)-2*tangent(D)/D)
    zero((b*Z).subs({X: 0, Y: r})-b*b*r*r/(1+b*b*r*r))
    # Polar duality on a general seed.
    t = symbols("t", real=True)
    u, o = (Function(n)(t, x) for n in ("u", "o"))
    Xx = x*exp(-2*u)*o.diff(t)
    Xt = x*exp(-2*u)*o.diff(x)
    wave = o.diff(t, 2)-o.diff(x, 2)-o.diff(x)/x
    zero(Xx.diff(t)-Xt.diff(x)-x*exp(-2*u)*(wave-2*(
        u.diff(t)*o.diff(t)-u.diff(x)*o.diff(x))))
    zero(exp(2*u)*(Xt**2-Xx**2)/x**2-exp(-2*u)*(o.diff(x)**2-o.diff(t)**2))
    zero(exp(2*u)*(Xt**2+Xx**2)/x**2-exp(-2*u)*(o.diff(x)**2+o.diff(t)**2))


def trajectory():
    t, x, q, p, l, k, dx = symbols("t x q p l k dx", real=True)
    B, V, A = (Function(n)(t) for n in ("B", "V", "A"))
    dz = p*exp(-2*V)
    dh = (l-q*A)*exp(2*V)/x**2
    dt2 = dx**2+exp(-2*B)*(k+p*dz+(l-q*A)*dh)
    rhs = exp(2*B)*B.diff(t)*(dt2-dx**2)-exp(2*V)*V.diff(t)*dz**2
    rhs += x**2*exp(-2*V)*V.diff(t)*dh**2-q*A.diff(t)*dh
    G = B+V
    zero(rhs-B.diff(t)*k-(G-2*V).diff(t)*p*dz-G.diff(t)*(l-q*A)*dh
         + q*A.diff(t)*dh)


if __name__ == "__main__":
    field_equations()
    target_metrics()
    trajectory()
    print("All Ricci components, Maxwell, scalar, duality, Harrison and path identities passed.")

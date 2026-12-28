"""Symbolic checks for the magnetostatic periodic array, plus neutral balance examples."""
import sympy as S


def equations():
    t, r, z, angle = coords = S.symbols("t rho z phi", real=True, positive=True)
    u, k, a = (S.Function(name)(r, z) for name in ("U", "k", "a"))
    ur, uz, ar, az = (S.diff(f, x) for f in (u, a) for x in (r, z))
    p = S.exp(2*u)/r
    h = r*r*S.exp(-2*u)
    kr = r*(ur**2-uz**2)+p*(ar**2-az**2)
    kz = 2*(r*ur*uz+p*ar*az)
    replacements = {
        S.diff(k, r): kr, S.diff(k, z): kz,
        S.diff(k, r, r): S.diff(kr, r), S.diff(k, z, z): S.diff(kz, z),
        S.diff(k, r, z): S.diff(kr, z)
    }
    second = {
        S.diff(u, z, z): p*(ar**2+az**2)/r-ur/r-S.diff(u, r, r),
        S.diff(a, z, z): -(2*ur-1/r)*ar-2*uz*az-S.diff(a, r, r)
    }

    def zero(expr):
        result = S.simplify(S.expand(expr.xreplace(replacements).xreplace(second)))
        assert result == 0, result

    zero(S.diff(kz, r)-S.diff(kr, z))
    zero(S.diff(p*ar, r)+S.diff(p*az, z))
    zero(sum(S.diff(p*(h*S.diff(a, x)-a*S.diff(h, x)), x) for x in (r, z))
         -2*a*p*(ar**2+az**2))

    # Direct four-dimensional Ricci tensor and Maxwell stress.
    g = [-S.exp(2*u), S.exp(2*k-2*u), S.exp(2*k-2*u), h]
    I = range(4)
    gam = {}
    for i in I:
        for j in I:
            for l in I:
                val = (int(i == j)*S.diff(g[i], coords[l]) +
                       int(i == l)*S.diff(g[i], coords[j]) -
                       int(j == l)*S.diff(g[j], coords[i]))/(2*g[i])
                gam[i, j, l] = S.simplify(val)
    field = S.zeros(4)
    field[1, 3], field[2, 3] = ar, az
    field[3, 1], field[3, 2] = -ar, -az
    square = sum(field[i, j]**2/(g[i]*g[j]) for i in I for j in I)
    for i in I:
        for j in range(i, 4):
            ric = sum(S.diff(gam[l, i, j], coords[l])-S.diff(gam[l, i, l], coords[j])
                      +sum(gam[l, i, j]*gam[m, l, m]-gam[l, i, m]*gam[m, j, l]
                           for m in I) for l in I)
            rhs = 2*sum(field[i, l]*field[j, l]/g[l] for l in I)
            if i == j:
                rhs -= g[i]*square/2
            zero(ric-rhs)
    print("Einstein, Maxwell, closed quadrature and magnetic average verified.")


def corners():
    x, y = S.symbols("x y", positive=True)
    D = x*x+y*y
    u, v, w = (S.Function(name)(x, y) for name in ("u", "v", "w"))
    def dot(f, g):
        return S.diff(f, x)*S.diff(g, x)+S.diff(f, y)*S.diff(g, y)
    def lap(f):
        return S.diff(f, x, 2)+S.diff(f, y, 2)
    def dr(f):
        return (y*S.diff(f, x)+x*S.diff(f, y))/D
    def dz(f):
        return (x*S.diff(f, x)-y*S.diff(f, y))/D
    for f in (u, w):
        assert S.simplify(D*(dr(dr(f))+dz(dz(f)))-lap(f)) == 0
    assert S.simplify(D*dr(u)/(x*y)-S.diff(u, x)/x-S.diff(u, y)/y) == 0
    assert S.simplify(dot(S.log(x*y**3)-2*w, v) -
                      (S.diff(v, x)/x+3*S.diff(v, y)/y-2*dot(w, v))) == 0
    b = S.symbols("b")
    a = b+y**2*v
    assert S.expand(dot(a, a)/y**2-(y*S.diff(v, x))**2-(2*v+y*S.diff(v, y))**2) == 0
    for f in (S.log(x), u, a):
        fx, fy = S.diff(f, x), S.diff(f, y)
        p = dr(f)**2-dz(f)**2
        q = 2*dr(f)*dz(f)
        assert S.simplify((y*p+x*q)*D-y*(fx**2-fy**2)-2*x*fx*fy) == 0
        assert S.simplify((x*p-y*q)*D+x*(fx**2-fy**2)-2*y*fx*fy) == 0
        if f == S.log(x):
            k = S.log(x/S.sqrt(D))
            assert S.simplify(x*y*(y*p+x*q)-S.diff(k, x)) == 0
            assert S.simplify(x*y*(x*p-y*q)-S.diff(k, y)) == 0
    print("Corner coordinate and quadrature identities verified.")


def balance():
    import mpmath as m
    m.mp.dps = 45
    def P(x):
        return m.psi(1, x)-m.psi(1, 1-x)
    def part(x, r, s):
        return (m.loggamma(x+r-s)+m.loggamma(x-r+s)
                -m.loggamma(x+r+s)-m.loggamma(x-r-s))
    def jump(x, r, s):
        return part(x, r, s)-part(1-x, r, s)
    def F(d, tau, M):
        return jump(d, tau, tau)-jump((1-d)/2, tau, tau*M)
    for denom in (3, 5, 7, 13, 31):
        f = m.mpf(1)/denom
        M0 = P(f)/P((1-f)/2)
        tau = m.mpf('0.0001')/(1+M0)
        def d(M):
            return 2*tau+f*(1-2*tau*(2+M))
        M = m.findroot(lambda mu: F(d(mu), tau, mu), M0)
        assert M > 0 and 2*tau < d(M) < 1-2*tau*(1+M)
        assert abs(F(d(M), tau, M)) < m.mpf('1e-38')
        assert abs(m.diff(lambda mu: F(d(mu), tau, mu), M)) > tau**2
        # Direct, absolutely convergent rod interaction. Bound the tail using
        # |log(1-X)| <= 2X for 0<=X<1/2 and sum_{k>=N} k^-2 <= 1/(N-1).
        N = 250
        def direct(x, r, s):
            return sum(m.sign(x+j)*m.log1p(-4*r*s/((x+j)**2-(r-s)**2))
                       for j in range(-N, N+1))
        val = direct(d(M), tau, tau)-direct((1-d(M))/2, tau, M*tau)
        assert abs(val) < 32*tau**2*(1+M)/(N-1)
        print("Neutral seed at fraction 1/"+str(denom), "d", m.nstr(d(M), 9),
              "ratio", m.nstr(M, 9))


if __name__ == "__main__":
    equations()
    corners()
    balance()

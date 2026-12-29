"""Arbitrary regular spherical cuts. Normalization lambda=1 in the outer vacuum."""
import mpmath as mp
from sympy import symbols, factor

from dilaton_neck import critical, neck, time
from thermal_probe import close, vacuum, propagate


def algebra():
    H, c, s, r, g, w, A = symbols("H c s r g w A", positive=True)
    r2 = H*H+1-2*c*H
    assert factor((H+1/H-c)**2-r2-(1+(1/H-c)**2)) == 0
    # L H0'=(H-c)/s, L Hn'=((c*c-1)+c*(H-c))/s.
    inner = ((c*c-1)+c*(H-c))/s/H
    assert factor(inner-c/s+1/(s*H)) == 0
    direct = w+A*((H-c)/s-inner-r/s)
    assert factor(direct-w+A*c/s-A/s*(H+1/H-c-r)) == 0
    # Wrapping threshold, tan(t*)=b. The critical lower bound is attained
    # when cos(t)=1/mu.
    m, b, x, y = symbols("m b x y")
    assert factor((m-x)**2-(m*m-1)*(1-x*x)-(m*x-1)**2) == 0


def sc(x):
    if not x:
        return 1, 1
    if x < 0:
        v = mp.sqrt(-x)
        return mp.sin(v)/v, mp.cos(v)
    v = mp.sqrt(x)
    return mp.sinh(v)/v, mp.cosh(v)


def threshold(a):
    rho = mp.sqrt(a)/(1+mp.sqrt(a))
    return mp.sqrt(1+(mp.cot(mp.pi*rho)/rho)**2)


def invert(S, d, a, hc):
    hi = mp.mpf(2)
    while neck(hi, d, a)[2] < S:
        hi *= 2
    return vacuum(S, d, a, hc, hi)


def test_cut(d, a, hc, E, L, J):
    p = d-1
    xi = (E*E-1)*L*L
    Y = a*xi+(J*L)**2/(1-a)
    s, c = sc(xi)
    sy, cy = sc(Y)
    B = c+E*L*s
    assert xi > -mp.pi**2 and B > 0
    F = cy/sy/L  # p F0 at cut
    D = (E*E-1)*L*s+E*c
    close(D*D-(E*E-1)*B*B, 1)
    A = E+F/a-D/B
    Delta = a*(A-1)
    close(L*Delta, cy/sy-a*c/s+a/s*(B+1/B-c-L*s))
    assert L*Delta > 1-a
    S = (-d*mp.log(L*sy)+a*mp.log(B)+J*L)/p
    hv, I = invert(S, d, a, hc)
    assert A > I > 1
    # Check the sign test at the analytic maximizing mass with endpoint
    # candidates and, where present, the interior critical point.
    m = threshold(a)
    candidates = [m, E+(m-D)/B]
    if abs(E) < 1:
        omega = mp.acos(E)
        theta = omega+mp.sqrt(1-E*E)*L
        if omega < mp.acos(1/m) < theta:
            candidates.append(E+mp.sqrt((m*m-1)*(1-E*E)))
    assert min(candidates) < A


def sharp(a):
    s = mp.sqrt(a)
    m = threshold(a)
    e = mp.mpf("1e-6")
    omega = mp.mpf("1e-12")
    theta = (mp.pi+s*omega)/(1+s)
    L = (theta-omega)/mp.sin(omega)
    F = s*mp.sin(omega)*mp.cot(s*(theta-omega))
    A = mp.cos(omega)+F/a-mp.sin(omega)*mp.cot(theta)
    def probe(mass):
        assert omega < mp.acos(1/mass) < theta
        return mp.cos(omega)+mp.sin(omega)*mp.sqrt(mass*mass-1)
    assert probe(m) < A < probe(m+e)


def shells(d, a, hc):
    # h >= 1 gives a stationary extremal or light dust layer, including k=0.
    for h in [mp.mpf(1), mp.mpf("1.2"), mp.mpf(4)]:
        v = time(h, d, a)
        z0, E0, S0, A0 = neck(h, d, a)
        q = mp.mpf(".27")
        y = v*mp.mpf(".7")
        g, b = propagate(h, y, 1, h)
        b2 = mp.sqrt((1+q)**2+(h*h-1)*g*g)
        mu = (b2-b)/q
        if h == 1:
            close(mu, 1)
        else:
            assert 0 < mu < 1
        z, E = propagate(h, v-y, g, b2)
        assert 0 < z < z0
        p = d-1
        S = S0+(d-a)/p*mp.log(z/z0)-mp.mpf(d)/p*mp.log(1+q)
        A = (E+(d-a)/a*h*z)/(1+q)
        # Continue the exterior solution inward instead of removing the shell
        # with fixed interior data. It has the same outer boundary term.
        H, bcut = propagate(h, -v, z, E)
        assert H > 1 and bcut/H > h
        Sv = S+a/p*mp.log(H)
        Av = A-z*(bcut/H-h)/(1+q)
        _, I = invert(S, d, a, hc)
        _, Iv = invert(Sv, d, a, hc)
        assert A > Av > Iv > I > 1


if __name__ == "__main__":
    mp.mp.dps = 62
    algebra()
    n = 0
    for d, a in [(2, mp.mpf(".5")), (4, mp.mpf(".75")),
                 (8, mp.mpf(".875")), (3, mp.mpf(".11"))]:
        hc = critical(d, a)
        sharp(a)
        shells(d, a, hc)
        for E, L in [("-2", ".4"), ("-1", ".72"), ("-.9", ".91"),
                     ("0", ".4"), (".45", "2"), (".9", "5"),
                     ("1", "3"), ("1.45", "1.5"), ("3", ".16")]:
            for nu in ["0", "-.19", ".23"]:
                test_cut(d, a, hc, mp.mpf(E), mp.mpf(L), mp.mpf(nu)/mp.mpf(L))
                n += 1
    print(n, "regular cuts, four limiting probe tests and 12 light/extremal shells passed.")

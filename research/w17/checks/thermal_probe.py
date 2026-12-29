"""Charge conservation, shell force balance and fixed-volume action comparisons."""
import mpmath as mp
from sympy import symbols, factor, sqrt, diff

from dilaton_neck import cs, time, critical, neck


def symbolic():
    a, d, h, z, k, eps, mu, b, w, y = symbols(
        "a d h z K eps mu b w y", positive=True)
    p = d-1
    c = a*a+2*p/d
    alpha = 2*p/d/c
    # J=-U'+alpha X' on each side. Jumps in units of kappa*N*mass.
    du, ds = -p, a*d
    dx = du-a*ds/2
    assert factor(-du+alpha*dx) == 0
    assert factor(dx+p/alpha) == 0
    # kappa * Phi_e / (lambda/Q) = 2/(d*c).
    assert factor(-dx*2/d/c-1) == 0
    B = (1-(mu**2-1)*eps/2)/mu
    assert factor((B+mu*eps)**2-B**2-(1+eps)**2+1) == 0
    # Maximization and the minimum-cost shell in the trigonometric case.
    t = k*h/sqrt((1-h*h)*(1+(k*k-1)*h*h))
    assert factor((k*h)**2*(1-(1-h*h)*t*t)-(1-h*h)**2*t*t) == 0
    assert factor(((1-h*h)*t/(k*h)+k*h*t)**2-1-k*k*h*h/(1-h*h)) == 0
    # Envelope derivative at fixed area for a small shell.
    E, de, dz, A = symbols("E de dz alpha", positive=True)
    size = (d-A)/p
    delta = de+(d-A)/A*h*dz-p/A*h*z*size*dz/z
    assert factor(delta-de) == 0
    # E0-h*z is the whole electric drop. The inward segment is smaller.
    assert factor((E+mu*w-b*w)-(E-h*z)-(mu-b)*w-h*z) == 0
    # For h<1 the second term in the normalized excess is increasing in j.
    f = y/(1+sqrt(1-b*y*y))
    assert factor(diff(f, y)-1/(sqrt(1-b*y*y)*(1+sqrt(1-b*y*y)))) == 0


def close(a, b):
    assert abs(a-b) < mp.mpf("1e-42")*(1+abs(b)), (a, b)


def vacuum(s, d, alpha, lo, hi):
    """Invert the empty-volume formula independently by bisection, log volume s."""
    assert neck(hi, d, alpha)[2] > s
    for _ in range(190):
        mid = (lo+hi)/2
        if neck(mid, d, alpha)[2] < s:
            lo = mid
        else:
            hi = mid
    z, E, S, action = neck(hi, d, alpha)
    close(S, s)
    return hi, action


def propagate(h, y, g, b):
    c, s = cs(h, y)
    return c*g-s*b, c*b-(h*h-1)*s*g


def stack(h, d, alpha, shells, hc):
    # Specify the positions and charges, solve for the mass ratios.
    v = time(h, d, alpha)
    p = d-1
    z0, E0, S0, I0 = neck(h, d, alpha)
    y0, g, b, L = 0, 1, h, 1
    for fraction, q in shells:
        y = v*mp.mpf(fraction)
        q = mp.mpf(q)
        g, b = propagate(h, y-y0, g, b)
        assert g > 0 and y0 < y < v
        close(b*b+(1-h*h)*g*g, L*L)
        bnew = mp.sqrt((L+q)**2+(h*h-1)*g*g)
        mu = (bnew-b)/q
        assert mu > 1
        close(b/L, (1-(mu*mu-1)*q/(2*L))/mu)
        b, L, y0 = bnew, L+q, y
    z, E = propagate(h, v-y0, g, b)
    assert 0 < z < z0
    close(E*E+(1-h*h)*z*z, L*L)
    S = S0+(d-alpha)/p*mp.log(z/z0)-mp.mpf(d)/p*mp.log(L)
    I = (E+(d-alpha)/alpha*h*z)/L
    hv, Iv = vacuum(S, d, alpha, hc, h)
    assert hv < h and I > Iv > 1
    assert (I-1)*mp.exp((S0-S)*p/(d-alpha)) > I0-1
    return L, I-Iv


def stationary_pair(h, d, alpha, eps, mu):
    v = time(h, d, alpha)
    zu, Eu, Su, Iu = neck(h, d, alpha)
    B = (1-(mu*mu-1)*eps/2)/mu
    assert h < B < Eu
    w = mp.sqrt(1-h*h)
    ys = (mp.acos(h)-mp.acos(B))/w
    g, b = propagate(h, ys, 1, h)
    close(b, B)
    z, E = propagate(h, v-ys, g, b+mu*eps)
    assert z > 0
    S = Su+(d-alpha)/(d-1)*mp.log(z/zu)
    return S, E+(d-alpha)/alpha*h*z


def both_ensembles():
    d, alpha = 4, mp.mpf(".75")
    h, mu = mp.mpf(".06"), mp.mpf("1.02")
    z, E, S, I = neck(h, d, alpha)
    V = E+z*mp.sqrt((mu**2-1)*(1-h*h))
    Phi = (I+mu)/2
    assert V < I < Phi < mu
    for eps in [mp.mpf(".0001"), mp.mpf("1e-9"), mp.mpf("1e-24")]:
        h1 = mp.findroot(lambda t: stationary_pair(t, d, alpha, eps, mu)[0]-S, h, solver="newton")
        S1, I1 = stationary_pair(h1, d, alpha, eps, mu)
        close(S, S1)
        h2, I2 = vacuum(S-mp.mpf(d)/(d-1)*mp.log(1+eps),
                         d, alpha, critical(d, alpha), h)
        assert h2 < h < h1
        assert I1-I-eps*Phi < 0 < I1-(1+eps)*I2
        assert abs((I1-I)/eps-V) < 10*eps
    print("D=6, mass ratio 1.02, action, potential, shell derivative:",
          *(mp.nstr(x, 14) for x in [I, Phi, V]))


if __name__ == "__main__":
    mp.mp.dps = 60
    symbolic()
    both_ensembles()
    n = 0
    for d in [2, 3, 4, 8]:
        for alpha in [mp.mpf(d-1)/d, mp.mpf(".15")]:
            hc = critical(d, alpha)
            for u in [".1", ".48", ".99"]:
                h = hc+mp.mpf(u)*(1-hc)
                for layers in [[(".6", ".003")],
                               [(".83", ".04"), (".96", ".2"), (".999", "4")],
                               [(".99999", "199")]]:
                    L, gap = stack(h, d, alpha, layers, hc)
                    n += 1
    print(n, "fixed boundary charge comparisons passed. Largest total/central flux", L)

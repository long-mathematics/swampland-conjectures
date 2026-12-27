"""W17 checks. Run beside check_w17_conversion.py with NumPy, SciPy, SymPy.

These checks concern the specified constraint and Cartan models only.
They do not simulate the microscopic theory or certify the continuum proofs.
"""
from math import exp, log, pi, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_bvp
from scipy.linalg import solve
from check_w17_conversion import bessel


def check_identities():
    x = sp.symbols("x")
    b, r, q = sp.symbols("b r q")
    w, j, psi, phi = [sp.Function(s)(x) for s in ("w", "j", "psi", "phi")]
    V = b*r/(2*w**2) + 3*j**2/(4*w**4)
    replace = {w.diff(x, 2): -b*r/(2*w)-j**2/(4*w**3),
               j.diff(x): -b*q, psi.diff(x, 2): V*psi, phi.diff(x): psi*j/w**3}
    for sign in (1, -1):
        v = (w.diff(x)/w + sign*j/(2*w**2))
        assert sp.simplify((-v.diff(x)-v**2).subs(replace)
                           - b*(r+sign*q)/(2*w**2)) == 0
    p, y = w*psi, w**2*phi
    a, du = j/w**2, w.diff(x)/w
    assert sp.simplify((p*a+2*y*du-y.diff(x)).subs(replace)) == 0
    lin = 4*p*du+2*y*a-2*p.diff(x)
    assert sp.simplify(lin.diff(x).subs(replace)+2*b*(r*psi/w+q*phi)) == 0
    U = sp.Symbol("U", positive=True)
    frame = sp.diag(U**(-sp.S(1)/4), U**(sp.S(1)/4))
    sig = [sp.diag(1, -1), sp.eye(2)]
    boost = sp.Matrix(2, 2, lambda i, k:
                      sp.trace(sig[i]*frame*sig[k]*frame.T)/2)
    assert sp.simplify(sum(boost[:, 0])-1/sp.sqrt(U)) == 0
    mc = sp.simplify(boost.inv()*boost.diff(U))
    assert sp.simplify(mc[1, 0]**2-1/(4*U**2)) == 0
    # Convert proper densities in the constraint before inserting psi.
    # Check this also from the integrated volume and stationary lapse
    # in the isolated case W=sqrt(U), psi=1/sqrt(U).
    W = sp.sqrt(U)
    assert sp.simplify(W*U**(sp.S(2)/3)*U**(-sp.S(5)/3)-1/W) == 0
    area = U**(sp.S(1)/3)
    delta = U**(-sp.S(1)/3)
    assert sp.simplify(W*U**(sp.S(2)/3)*delta/area-W) == 0
    g10vol = U**(sp.S(5)/6)
    assert sp.simplify(g10vol*U**(-sp.S(1)/6)*delta/area-1) == 0
    assert sp.simplify(W*U**(sp.S(2)/3)*U**(-sp.S(8)/3)-1/W**3) == 0
    print("Constraint, calibration and localized boost identities passed")


def check_bulk():
    # One-dimensional free-side analogue with r_+- = 1 +- (x-1/2).
    # j = b (x - x^2 + c). Stationarity chooses c through integral(t*j)=0.
    # Here R=x-x^2 and Q'=x-x^2-1/6, so J is the constant 1/180.
    grid = np.linspace(0, 1, 105)
    def run(b):
        def system(x, y, c):
            w, dw, p, dp, phi, C, dC, D, dD = y
            j = b*(x-x*x+c[0])
            return np.array([dw, -b/w-j*j/(4*w**3), dp,
                             p*(b/w**2+3*j*j/(4*w**4)), p*j/w**3,
                             dC, -b*(0.5+x)/D, dD, -b*(1.5-x)/C])

        def bc(a, z, c):
            return np.r_[a[[0,2,4,5,7]]-[1,1,0,1,1],
                         z[[0,2,4,5,7]]-[1,1,0,1,1]]

        guess = np.zeros((9, grid.size))
        guess[[0,2,5,7]] = 1
        sol = solve_bvp(system, bc, grid, guess, p=[-1/6],
                        tol=2e-12, max_nodes=20000)
        assert sol.success, sol.message
        a, z = sol.sol(0), sol.sol(1)
        minimum = 2*(a[1]-z[1])/b
        prod = (a[6]+a[8]-z[6]-z[8])/b
        w, _, p, _, phi, *_ = sol.sol(grid)
        assert np.min(p/w-abs(phi)) > .8

        def certificate(x):
            w, dw, p, _, phi, C, dC, D, dD = sol.sol(x)
            dv = (dC/C+dD/D)/2 - dw/w
            A = dC/C-dD/D - b*(x-x*x+sol.p[0])/w**2
            v = log(sqrt(C*D)/w)
            return ((2*w*p*dv**2+w*p*A*A/2+2*w*w*phi*A*dv)/b
                    + (2*p/w+phi*(2*x-1))*(np.expm1(-2*v)+2*v))
        excess = quad(certificate, 0, 1, epsabs=1e-19, epsrel=1e-9)[0]
        assert abs(prod-minimum-excess) < 2e-12 and excess > 0
        return excess/(b**3/2/180**2)

    ratios = [run(b) for b in (.08, .04, .02, .01)]
    assert all(a < b for a, b in zip(ratios, ratios[1:]))
    assert abs(2*ratios[-1]-ratios[-2]-1) < .002
    print("Bulk energy improvement / cubic asymptote", np.round(ratios, 7))


def check_plane_minimum():
    # Dense independent equality-constrained KKT and Schur solutions.
    rng = np.random.default_rng(6621)
    n, m = 8, 24
    D = rng.normal(size=(n, m))
    rho = rng.normal(size=n)
    beta = .025*rng.normal(size=m)
    P = np.repeat(np.eye(n), 3, axis=0)
    T = np.diag(np.repeat(.8+.4*rng.random(n), 3))
    g = .95 + .1*rng.random(n)
    H = D @ D.T + np.diag(.02*rng.random(n))
    Z = np.diag(beta)@P
    w = g*rho
    L = np.block([[T, 2*T@Z, D.T],
                  [2*Z.T@T, H+2*Z.T@T@Z, np.zeros((n,n))],
                  [D, np.zeros((n,2*n))]])
    raw = solve(L, np.r_[np.zeros(m), w, rho], assume_a="sym")
    B, phi = raw[:m], raw[m:m+n]
    K = np.linalg.inv(D@np.linalg.inv(T)@D.T)
    C = D@(2*Z)
    A = H-2*Z.T@T@Z+C.T@K@C
    l = w-C.T@K@rho
    val = (B@T@B+4*B@T@Z@phi+2*phi@Z.T@T@Z@phi+phi@H@phi-2*w@phi)
    assert np.linalg.norm(D@B-rho) < 1e-11
    assert np.linalg.norm(phi-solve(A, l)) < 1e-11
    assert abs(val-(rho@K@rho-l@solve(A, l))) < 1e-11
    print("Cartan minimum equals direct constrained solution")


def check_wall():
    # Differentiate the torus heat kernel directly, then integrate over time.
    # Compare with massive-image sums in the earlier conversion script.
    i, j = np.mgrid[-10:11, -10:11]
    d2 = (i-j/2)**2+(np.sqrt(3)*j/2+1/np.sqrt(3))**2
    nu = 16*pi*pi*(i*i+i*j+j*j)/3
    phases = np.cos(2*pi*(i+2*j)/3)
    def direct(t):
        y = d2/(4*t)
        return np.sum((y-1)*np.exp(-y))/(4*pi*t*t)
    def reciprocal(t):
        return -2/np.sqrt(3)*np.sum(phases*nu*np.exp(-t*nu))
    for t in np.linspace(.045, .12, 32):
        assert abs(direct(t)-reciprocal(t)) < 2e-12
    z = 1/80
    assert 16*((1+z)/(1-z)**3-1) < 1
    assert exp(-4*pi*pi/9) < z
    def integrand(u, H):
        t = exp(u)
        kb = direct(t) if t < 1/12 else reciprocal(t)
        image = np.arange(-50, 51)*H
        kn = np.exp(-image**2/t).sum()/sqrt(pi*t)
        return kb*kn/(4*pi)
    for H in (.5, 1., 1.5):
        D = quad(integrand, -14, log(2), args=(H,), points=[log(1/12)],
                 epsabs=5e-13, epsrel=5e-13)[0]
        assert abs(D-sum(bessel(H)[:2])) < 2e-10
        print(f"H={H:.1f}, D*={D:.10f}, slopes before site weight "
              f"{-D/(8*pi):.10f}, {3*D/(8*pi):.10f}")

    # For constant D=1, the infinite disk mixed kernel has integral of
    # its square (H-a)/(4*pi). Test this using its interval eigenmodes.
    n = np.arange(180000)
    freq = (n+.5)*pi
    for a in (.005, .25, .5, .994):
        val = (2*np.cos(freq*a)**2/freq**2).sum()/(4*pi)
        assert abs(val-(1-a)/(4*pi)) < 1.1e-7
    print("Mixed Green wall slope and reciprocal tail passed")


def check_pair_subtraction():
    # A 3D radial unit ball test of (6), (7), (10) with sigma=+1,
    # R=1-r^2. The radial magnetic B is fixed by flux. The scalar response
    # has source -R*rho/2 + 2*r*B. Omit common 4*pi factors.
    def run(e):
        def row(r, i):
            B = r/e**3 if r <= e else 1/r**2
            P = (3-(r/e)**2)/(2*e)-1 if r <= e else 1/r-1
            # Potential of r^2 rho in the unit ball with Dirichlet boundary.
            Z = (3*(e**4-r**4)/(20*e**3)+3*e**2*(1/e-1)/5
                 if r <= e else 3*e**2*(1/r-1)/5)
            # Potential of 2*r*B, by integrating the enclosed source.
            a = max(r, e)
            T = 1-a-3*e**2*(1/a-1)/5
            if r < e:
                T += (e**4-r**4)/(10*e**3)
            dP = -(P-Z)/2 + T
            R, beta = 1-r*r, -r
            rho = 3/e**3 if r <= e else 0
            flat = (P*B)**2
            dJ = -R*flat+2*P*B*(dP*B+P*P*beta)
            dI = -R*B*B+R*rho*P+4*P*B*beta
            return r*r*[flat, dJ, dI, -3*P*P][i]
        def integ(i):
            knots = [0, e]
            while knots[-1] < 1:
                knots.append(min(1, 2*knots[-1]))
            return sum(quad(row, a, z, args=(i,), epsrel=1e-11)[0]
                       for a, z in zip(knots, knots[1:]))
        J, dJ, dI, alt = map(integ, range(4))
        assert abs(dI-alt) < 1e-9
        return dJ/J

    ratios = [run(e) for e in (.08, .04, .02, .01, .005, .0025, .00125, .000625, .0003125)]
    assert abs(ratios[-1]+2) < .002
    print("Subtracted contact derivative / flat coefficient", np.round(ratios, 7))

    # For a tangential longitudinal mode of frequency one, compute the
    # fraction of the squared force surviving the solenoidal projection.
    ratio = []
    for d in (.25, .125, .0625, .03125):
        n = np.arange(-int(7/d), int(7/d)+1)
        k2 = n[:,None]**2+n[None,:]**2
        g = np.exp(-d*d*k2)
        assert abs(d*d*g.sum()-pi) < 1e-10
        ratio.append((g*k2/(1+k2)).sum()/g.sum())
    assert all(u < v for u, v in zip(ratio, ratio[1:])) and ratio[-1] > .99
    print("Solenoidal fraction with a Gaussian regulator", np.round(ratio, 7))


def check_four_normals():
    # Check the full 7-dimensional closed-form projection at finite
    # tangential momentum by direct exterior-algebra linear algebra.
    from itertools import combinations
    rng = np.random.default_rng(8864)
    def wedge(a, degree):
        dom = list(combinations(range(len(a)), degree))
        target = list(combinations(range(len(a)), degree+1))
        M = np.zeros((len(target), len(dom)))
        for i, subset in enumerate(target):
            for j, u in enumerate(subset):
                M[i, dom.index(subset[:j]+subset[j+1:])] = (-1)**j*a[u]
        return M
    for U in (.25, 1., 2.5, 12.):
        scale = np.r_[np.ones(5), sqrt(U), sqrt(U)]
        for sign in (-1, 1):
            L = rng.normal(size=3)
            form = np.zeros(35)
            for i, indices in enumerate(combinations(range(7), 4)):
                if indices[1] < 3 and indices[2:] in [(3,4), (5,6)]:
                    k = 3-indices[0]-indices[1]
                    form[i] = L[k]*(-1)**k*(1 if indices[2] == 3 else sign)
            assert abs(form@form-2*(L@L)) < 1e-11
            xi = rng.normal(size=7)*scale
            for freq in (0, .3, 1.):
                a = xi.copy()
                a[:3] *= freq
                M = wedge(a, 3)
                projected = M@(M.T@form)/(a@a)
                assert np.linalg.norm(wedge(a, 4)@projected) < 1e-11
                assert np.linalg.norm(M.T@(form-projected)) < 1e-11
                if freq == 0:
                    assert abs(projected@projected-L@L) < 1e-11
    # Scaling of the three metric blocks, and the conformal linearization.
    U, V, S, G = sp.symbols("U V S G", positive=True)
    for i in range(3):
        norm = U**(-sp.S(2)*(4-i)/3+sp.S(i)/3)
        assert sp.simplify(U**(sp.S(2)/3)*norm - U**(i-2)) == 0
    R = G/2+S
    D = (R*V-G*V**(-sp.S.Half)/2-S*V**(sp.S(1)/4)).diff(V).subs(V, 1)
    assert sp.simplify(D-3*(G+S)/4) == 0
    print("Four normal directions, closed projection and conformal response passed")


if __name__ == "__main__":
    check_identities()
    check_bulk()
    check_plane_minimum()
    check_wall()
    check_pair_subtraction()
    check_four_normals()

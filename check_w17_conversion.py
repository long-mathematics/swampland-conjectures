"""Run with python3, NumPy, SciPy and SymPy. W17 constraint-energy checks.

The cross-checks cover identities and numerical kernels. They do not test
the unknown singular defect Hamiltonian or integrate the evolution equations.
"""
import math
from itertools import product
import numpy as np
import sympy as sy
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kv, polygamma

pi = math.pi


def check_metric():
    # Direct Christoffel computation for the spatial metric when U depends on
    # one normal coordinate. O(n) invariance then fixes both scalar coefficients.
    x = sy.Symbol("x")
    U = sy.Function("U")(x)
    for n, p, q in [(5, -sy.S(1)/3, sy.S(2)/3),
                    (4, -sy.S(1)/4, sy.S(3)/4)]:
        g = [U**p]*5 + [U**q]*n
        ix = range(len(g))
        dim = len(g)-1

        def dx(i, expr):
            return sy.diff(expr, x) if i == dim else 0

        def gamma(i, j, k):  # Gamma^i_jk
            val = dx(j, g[i]) if k == i else 0
            val += dx(k, g[i]) if j == i else 0
            val -= dx(i, g[j]) if k == j else 0
            return val/(2*g[i])

        R = 0
        for i, j in product(ix, repeat=2):
            rij = dx(j, gamma(j, i, i))-dx(i, gamma(j, i, j))
            for k in ix:
                rij += gamma(j, j, k)*gamma(k, i, i)-gamma(j, i, k)*gamma(k, i, j)
            R += rij/g[i]
        target = -sy.diff(U, x, 2)+sy.diff(U, x)**2/(2*U)
        if n == 4:
            # Subtract the Einstein-frame canonical dilaton energy.
            R -= sy.diff(sy.log(U)/2, x)**2/(2*U**q)
        assert sy.simplify(U**(1+q)*R - target) == 0
        assert (5*p+(n-1)*q)/2 == sy.S.Half
    # Product, divergence and boundary trace-reversal checks.
    C, D = sy.Function("C")(x), sy.Function("D")(x)
    U = C*D
    j = D*C.diff(x)-C*D.diff(x)
    scalar = -U.diff(x, 2)+(U.diff(x)**2-j*j)/(2*U)
    assert sy.simplify(scalar+D*C.diff(x, 2)+C*D.diff(x, 2)) == 0
    assert sy.simplify(-j.diff(x)+D*C.diff(x, 2)-C*D.diff(x, 2)) == 0
    y, b, h = sy.symbols("y b h")
    parallel, normal = -b*y/6, b*y/3+b*h/2
    trace = 6*parallel+4*b*y/3
    assert sy.expand(parallel-trace+b*y/2) == 0
    assert sy.expand(normal-trace-b*h/2) == 0
    print("10/11D curvature, dilaton, side energy and wall stress checked")


def check_algebra():
    t, r = sy.symbols("t r", positive=True)
    # Radial R^4 distribution of t=|X|^2 at unit size.
    for p, expected in [(0,1), (2,2), (3,15*sy.pi/8)]:
        val = 6*sy.gamma(2+sy.S(p)/2)*sy.gamma(2-sy.S(p)/2)/sy.gamma(4)
        assert sy.simplify(val-expected) == 0
    # Radial free boundary kernel. Full tangential and z-only Laplacians.
    F = (r*r+t*t)**(-sy.S(3)/2)
    S = r*r+t*t
    assert sy.simplify(F.diff(r, 2)+3*F.diff(r)/r + F.diff(t, 2)) == 0
    assert sy.simplify(-2*F.diff(r)/r-6*S**(-sy.S(5)/2)) == 0
    # Check the fourth moment factor and the harmonic reciprocal coefficient
    # on a trace-free diagonal quadratic with arbitrary eigenvalues.
    X = sy.symbols("x:4")
    a, b, c, v = sy.symbols("a b c v")
    eig = [a, b, c, -a-b-c]
    P = sum(k*x**2/2 for x,k in zip(X, eig))
    lap = lambda f: sum(sy.diff(f, x, 2) for x in X)
    assert sy.simplify(lap(P)) == 0
    fourth = lap(lap(1/v-P/v**2+P**2/v**3))
    assert sy.simplify(fourth-4*sum(k*k for k in eig)/v**3) == 0
    assert sy.S(12)*3/(24*4*6) == sy.S.One/16
    m = 2/(1+sy.sqrt(1+4*b*t))
    assert sy.simplify(m+b*t*m*m-1) == 0
    assert sy.simplify(m.diff(t)+b*m**3/(1+b*t*m*m)) == 0
    print("BPST moments, Green derivatives, fourth moment and point response checked")


def check_relaxation():
    # Vacuum algebra of the flux variation, explicitly using harmonic C and D.
    c, d = sy.symbols("c d", positive=True)
    p, r, u = sy.symbols("p r u")
    W = sy.sqrt(c*d)
    L = sy.log(c/d)/2
    # Along a normal direction p=dC and r=dD. After summation the omitted
    # factors Laplace(C), Laplace(D) vanish on the source-free open set.
    def derivative(expr):
        return p*sy.diff(expr, c)+r*sy.diff(expr, d)
    assert sy.simplify(derivative(derivative(W))+W*derivative(L)**2) == 0
    assert sy.simplify(derivative(W**2*derivative(L))) == 0
    for s in (-2, 2):
        psi = W*sy.exp(s*L)
        assert sy.simplify(derivative(derivative(psi))-3*psi*derivative(L)**2) == 0
    # Verify the divided difference for arbitrary positive W0,Wt.
    v = sy.symbols("v")
    potential = u/(2*c*d)+v*(c*c+c*d+d*d)/(4*c**3*d**3)
    rhs = lambda t: u/(2*t)+v/(4*t**3)
    assert sy.simplify(rhs(c)-rhs(d)+(c-d)*potential) == 0
    print("Adjoint equation, two exterior solutions and divided difference checked")


def bessel(H):
    # Image sums of massive four-dimensional propagators, plus exact zero mode.
    alpha = (4/(9*H))*(polygamma(1, 1/3)-polygamma(1, 2/3))
    L, gap = 0., 0.
    for n in range(1, math.ceil(62*H*math.sqrt(3)/pi)+1):
        mu = n*pi/H
        cut = math.ceil(2*62/mu)+3
        i, j = np.mgrid[-cut:cut+1, -cut:cut+1]
        r = np.hypot(i-j/2, np.sqrt(3)*j/2 + 1/np.sqrt(3))
        G = (2/H)*mu*np.sum(kv(1, mu*r)/r)/(4*pi**2)
        L += mu*mu*G
        alpha += (2/H)*2*mu**2*np.sum(kv(2, mu*r)/r**2)/(4*pi**2)
        if n % 2:
            gap += G
    return np.array([L, alpha, gap])


def heat(H):
    # Separate calculation using theta kernels, switching to the reciprocal
    # lattice at large t. No Bessel functions or analytic zeta values.
    i, j = np.mgrid[-9:10, -9:10]
    rsq = (i-j/2)**2+(np.sqrt(3)*j/2+1/np.sqrt(3))**2
    freq = 16*pi*pi*(i*i+i*j+j*j)/3
    phases = np.cos(2*pi*(i+2*j)/3)
    a = np.arange(-9,10,dtype=float)
    side = H*H/pi

    def kernel(u, comp):
        t = math.exp(u)
        if t < .06:
            kb = np.sum(np.exp(-rsq/(4*t)))/(4*pi*t)
        else:
            kb = np.sum(phases*np.exp(-t*freq))/(np.sqrt(3)/2)
        if t < side:
            y = a*a*H*H/t
            diagonal = np.sum(np.exp(-y))/np.sqrt(pi*t)
            opposite = np.sum(np.exp(-(a-.5)**2*H*H/t))/np.sqrt(pi*t)
            neg_der = np.sum((.5-y)*np.exp(-y))/(t*np.sqrt(pi*t))
        else:
            y = (a*pi/H)**2
            diagonal = np.sum(np.exp(-t*y))/H
            opposite = np.sum((-1.)**a*np.exp(-t*y))/H
            neg_der = np.sum(y*np.exp(-t*y))/H
        return kb/(4*pi)*[neg_der, diagonal/t, (diagonal-opposite)/2][comp]

    top = max(100., 25*H*H)
    points = sorted([math.log(.06), math.log(side)])
    out = [quad(kernel, -15, math.log(top), args=(j0,), points=points,
                epsabs=2e-12, epsrel=2e-12, limit=180)[0] for j0 in range(3)]
    # Omitted modes in this analytic tail are exponentially small.
    out[1] += 1/(4*pi*(np.sqrt(3)/2)*H*top)
    return np.array(out)


def compare_kernels():
    print("H            L            alpha          fraction        gap     max difference")
    for H in (.125, .25, .5, 1., 2., 4.):
        v = bessel(H)
        L, alpha, gap = v
        err = np.max(np.abs(v-heat(H)))
        assert err < 1e-9
        assert 0 < 2*L < alpha and gap > 0
        print(f"{H:5.3f} {L:14.10f} {alpha:14.10f} {L/(L+alpha):14.10f} "
              f"{gap:12.9f} {err:.2e}")


def check_discrete_response():
    # Positive separated cross kernel from three equal-distance images.
    # The two centred 8-point measures are varied independently. Solve the
    # full nonlinear system without a symmetry reduction, including depth.
    b = 0.23
    images = np.zeros((3, 4))
    images[:, 2:] = np.array([[1,0], [-.5,np.sqrt(3)/2], [-.5,-np.sqrt(3)/2]])
    images /= np.sqrt(3)
    d = 1/np.sqrt(3)
    g = 3/(4*pi*pi*d**3)
    L = 9/(4*pi*pi*d**5)
    alpha = 2*L
    m = 2/(1+np.sqrt(1+4*b*g))
    K = b*m**3/(1+b*g*m*m)
    atoms = np.vstack((np.eye(4), -np.eye(4)))*np.sqrt(2)

    def mass(rho, f, scale, h1, h2):
        x = atoms*rho
        x[:, 2:] *= np.sqrt(1-f)
        y = x*scale
        r2 = np.sum((images[:,None,None,:]+x[None,:,None,:]-y[None,None,:,:])**2, axis=3)
        G = sum(np.sum((r2+rho**2*k*k)**-1.5, axis=0)
                for k in (h1+h2, h1-h2))/(8*pi*pi)
        u = v = np.ones(8)/8
        for _ in range(50):
            v = .125/(1+b*(G.T@u))
            u = .125/(1+b*(G@v))
        assert abs(u.sum()-v.sum()) < 1e-13
        return u.sum()+v.sum()

    for f, scale, h1, h2 in [(0,1,0,0),(0,0,0,0),(.6,1,0,0),
                              (0,.2,.15,1),(.1,.6,.25,.3)]:
        slope = K*(L*(h1*h1+h2*h2)+.5*(1+scale*scale)*((alpha+L)*f-L))
        def est(t):
            return (mass(t, f, scale, h1, h2)-2*m)/t**2
        extrap = (4*est(.001)-est(.002))/3
        assert abs(extrap-slope) < 5.e-8
    print("Nonlinear separated source response checked on five independent profiles")


def check_collision():
    # Integrate the exact point equation with a normalized full BPST law
    # and a free pole. Scale the root before solving near coincidence.
    b = .3
    for p, moment in [(2, 2), (3, 15*pi/8)]:
        for rho in [1.e-3, 1.e-6, 1.e-10]:
            scale = np.sqrt(4*pi*pi*rho**p/b)
            def equation(y):
                def integrand(t):
                    return 12*t**(3+p)/(1+t*t)**4/(scale*t**p+y)
                # Map the tail by t -> 1/t.
                def tail(t):
                    return 12*t**3/(1+t*t)**4/(scale+y*t**p)
                cut = (scale/y)**(1/p)
                knots = []
                while cut < 1:
                    knots.append(cut)
                    cut *= 4
                return y-quad(lambda t: integrand(t)+tail(t),0,1,epsabs=1e-12,
                              points=knots,epsrel=1e-12,limit=200)[0]
            root = brentq(equation, .01, 10)
            assert 0 < root*scale < 1
        assert abs(root/np.sqrt(moment)-1.) < 5e-5
        print(f"Coincident pole power {p}, mass / leading prediction {root/np.sqrt(moment):.9f}")


if __name__ == "__main__":
    check_metric()
    check_algebra()
    check_relaxation()
    compare_kernels()
    check_discrete_response()
    check_collision()

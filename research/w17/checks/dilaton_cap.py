"""Reduced constraints, cap signs, and tail exponents for the finite five-rod chain."""
import sympy as s


def collar():
    t = s.Symbol("t", real=True)
    E = s.exp(t)
    U, Ut, lap, K, X, Y, Z, W, pi = s.symbols("U Ut lap K X Y Z W pi")
    # X,Y = radial and tangential scalar gradient squares in dt^2 + h.
    # Z,W = weighted radial and tangential Maxwell squares in that reference metric.
    N = E*U
    Nt = E*(Ut+U)
    R = 2*K/E**2-6/N**2+4*Nt/N**3-2*lap/E/N
    matter = 2*((X+Z/E**2)/N**2+Y/E**2+W/E**4+pi**2)
    rhs = U**2*lap+(1+X+Z/E**2)*U-(K-Y-W/E**2-E**2*pi**2)*U**3
    assert s.simplify((R-matter)*E**2*U**3/2-2*Ut+rhs)==0
    c = s.Symbol("c", positive=True)
    assert s.simplify(rhs.subs({K:1,X:0,Y:0,Z:0,W:0,pi:c/E,lap:0,
                                U:1/s.sqrt(1-c*c)})) == 0
    # Lift outside the support of scalar momentum, using only the spatial scalar curvature.
    # Base e^phi h_3, fibre e^-phi dy^2. Dimensions of base and fibre are 3 and 2.
    X, D, R3, phi = s.symbols("X D R3 phi")
    base = s.exp(-phi)*(R3-2*D-X/2)
    lap_b = -s.exp(-phi)*(D+X/2)/2
    grad_b = s.exp(-phi)*X/4
    R5 = base-4*lap_b-6*grad_b
    assert s.simplify(R5-s.exp(-phi)*(R3-X))==0
    # For phi constant and normal momentum pi in 4D, principal extrinsic curvatures
    # are (+,+,+,-,-) times exp(-phi/2)*pi/2, up to a common convention sign.
    d = s.exp(-phi/2)*pi/2
    assert s.simplify(R5.subs({R3:2*pi**2,X:0})+(3*d-2*d)**2-5*d**2
                      -s.exp(-phi)*pi**2) == 0
    print("Collar source terms, round lapse equilibrium and lifted constraints checked.")


def closing():
    x = s.Symbol("x",real=True)
    b,f = [s.Function(q)(x) for q in ("b","f")]
    d = lambda w:s.diff(w,x)
    M = d(b)**2+f*b**2
    eq = {d(d(b)):-f*b}
    assert s.expand(d(M).subs(eq)-d(f)*b**2)==0
    assert s.simplify(((1-d(b)**2-2*b*d(d(b)))/b**2).subs(eq)
                      - (1-M)/b**2-3*f)==0
    print("Cap energy is nondecreasing and gives positive scalar curvature.")


def exponents():
    k,slope = s.symbols("k s",positive=True)
    D = k*k+slope**2
    A,B = k-D,1-k
    # Orbit radius, radial distance scale and cut area density.
    b,lam,dA = B,1-A,B-A
    assert s.expand(dA-lam-2*b+2*slope-(-2+k+2*slope))==0
    assert s.expand(dA-2*lam-(-1-D))==0
    assert s.expand(dA-lam+k)==0
    assert s.expand(1+D-2*k-(B**2+slope**2))==0
    assert s.expand(B*D-slope**2-k*(k-D))==0
    # The two half cylinders close at b_0. There are two sheets joined at each rod.
    for n in range(1,30):
        rods = list(range(-5*n,5*n))
        assert len(rods)==10*n and len(rods)-2+1==10*n-1
        assert all(sum(j%5==i for j in rods)==2*n for i in range(5))
    print("Dilaton, return, optical exponents, net charge multiplicities and handle count checked.")


if __name__=="__main__":
    collar()
    closing()
    exponents()

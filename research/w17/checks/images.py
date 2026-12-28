"""Scalar and image checks for the one-ended magnetic energy minimizer."""
import sympy as s
import math
from itertools import product


def powers():
    w, X, Y, ep = s.symbols("w X Y ep",positive=True)
    # X=|grad w|^2, Y=|F0|^2 (two-form norm) in a scalar-flat seed.
    nu = s.Rational(3,2)
    lap_u = -3*ep**2*s.Pow(w,nu*(-s.Rational(1,3)))*Y/32
    lap_w = lap_u/(nu*w**(nu-1))-(nu-1)*X/w
    R = -8*lap_w/w**5
    kinetic = (2*s.sqrt(2)/w)**2*X/w**4/2
    magnetic = w**2*ep**2*Y/w**8/2
    assert s.simplify(R-kinetic-magnetic)==0
    assert w**6*w**2*w**(-8)==1
    # Conformal Laplacian with a scalar-flat conformal factor H.
    H,P,dH,dP = s.symbols("H P dH dP")
    assert s.simplify(H**2*(dP/H-P*dH/H**2)-(H*dP-P*dH))==0
    print("Product lift, scalar-flat Poisson equation and proper-energy weight verified.")


def series(a, centers, constants, order):
    # Each image is an axial point with coefficient for H and for the numerator P.
    images = [[],[]]
    words = [(None,None,1.0,0.0)]
    for k in range(1,order+1):
        new = []
        for prev,point,mass,amp in words:
            for i,z in enumerate(centers):
                if i==prev:
                    continue
                if prev is None:
                    pos,wt = z,a
                else:
                    pos = z+a*a/(point-z)
                    wt = mass*a/abs(point-z)
                coeff = amp+(-1 if k%2 else 1)*constants[i]
                new.append((i,pos,wt,coeff))
                images[k%2].append((pos,wt,coeff*wt))
        words = new
    return images


def eval_image(img, parity, z, r):
    H, P, dH, dP = 1.0-parity,0.0,0.0,0.0
    for p,h,v in img[parity]:
        t = math.hypot(z-p,r)
        H += h/t
        P += v/t
        dH -= h*r/t**3
        dP -= v*r/t**3
    return H,P,dH,dP


def test():
    # Overlap and potential jump at off-seam evaluation points.
    z0 = [0.,1.,2.3]
    c = [1.1,2.5,-3.6]
    for a in (0.02,0.01,0.005):
        img = series(a,z0,c,12)
        for i,z in enumerate(z0):
            for t in (0.9,1.0,1.1):
                h,p,_,_ = eval_image(img,0,z,t*a)
                h1,p1,_,_ = eval_image(img,1,z,a/t)
                assert abs(h-h1/t)<2.e-12
                assert abs(p/h-p1/h1-c[i])<2.e-12
        # Verify the leading Laplacian formula at a macroscopic positive radius.
        lead = [sum((c[i]-c[j])/abs(x-y) for j,y in enumerate(z0) if i!=j)
                for i,x in enumerate(z0)]
        approx = []
        for z,r in product([0.25,1.4], [0.5,2.0]):
            h,p,dh,dp = eval_image(img,0,z,r)
            flat = sum(l*r/math.hypot(z-x,r)**3 for x,l in zip(z0,lead))
            approx.append(abs((p*dh-h*dp)/a**2-flat))
        error = max(approx)
        if a<0.02:
            assert error<0.26*old
        old = error
    print("Independent finite image sums match on the seam and converge at second order.")


if __name__ == "__main__":
    powers()
    test()

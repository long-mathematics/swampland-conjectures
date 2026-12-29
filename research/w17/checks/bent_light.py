"""The angular estimate down to small retarded gaps and the one-lab chords."""
import sympy as sp


def zero(expr):
    assert sp.simplify(expr)==0, expr


def optical():
    s,w,P,E=sp.symbols("s w P E",positive=True)
    # s=v+a, w=-u-a.  F_w * (-F_s) is the square of the flat cost factor.
    F=2*sp.atan(sp.sqrt(w/s))
    zero(F.diff(w)*(-F.diff(s))*(s+w)**2-1)
    H=F+E*sp.sqrt(s*w)/(1+s)
    R=sp.factor((s+w)**2*H.diff(w)*(-H.diff(s)))
    zero(R-1-E*s*(s+w)/(1+s)**2
         -E**2*(s-1)*(s+w)**2/(4*(1+s)**3))
    # For w<=s, the absolute adverse term divided by the linear term <= E/2.
    t=sp.symbols("t",positive=True)
    penalty=E*(1-s)*(s+w)/(4*s*(1+s))
    zero(E/2-penalty-E*(s-w+3*s**2+s*w)/(4*s*(1+s)))
    a,r=sp.symbols("a r",positive=True)
    zero(sp.cos(F).rewrite(sp.exp).rewrite(sp.cos).simplify()-(s-w)/(s+w))
    zero(((s-w)/(s+w)).subs({s:r+a,w:r-a})-a/r)
    # Integrated logarithmic estimates with m(v) <= C min(v^3,1).
    v=sp.symbols("v",positive=True)
    zero(sp.integrate(v,(v,0,1))+sp.integrate(1/v**2,(v,1,sp.oo))-sp.Rational(3,2))


def geometry():
    k,z,r,p=sp.symbols("k z r p",real=True)
    X=r*sp.sin(p)
    Y=(sp.cos(k*z)-1)/k+r*sp.cos(p)*sp.cos(k*z)
    Z=sp.sin(k*z)/k+r*sp.cos(p)*sp.sin(k*z)
    J=sp.Matrix([X,Y,Z]).jacobian([r,p,z])
    for e in J.T*J-sp.diag(1,r**2,(1+k*r*sp.cos(p))**2):
        zero(e)
    zero(X**2+Y**2+Z**2-r**2-2*(1-sp.cos(k*z))*(1+k*r*sp.cos(p))/k**2)
    # The two chords have speed sin(theta)/t0 with t0=(1+sin(theta))/2.
    q,T=sp.symbols("q T",positive=True)
    t0=(1+q)/2
    rho2=1-q**2+(q*T/t0)**2
    zero((rho2-T**2).subs(T,t0)-(1-t0)*(1+t0))
    zero(rho2-T**2-(1-t0**2)-(1-(q/t0)**2)*(t0**2-T**2))
    zero(2*(t0-q)-(1-q))


if __name__=="__main__":
    optical()
    geometry()
    print("Angular correction, initial calibration, bent coordinates and one-receiver chords passed.")

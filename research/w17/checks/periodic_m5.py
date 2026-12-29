"""Calibrated M5 with periodic string direction. Exact identities and a flux example."""
from fractions import Fraction as Q
import math
import sympy as s

v,C,S=s.symbols("v C S",real=True)
A=s.sqrt(1+v**2)
h=s.sqrt(1+v*v*S*S)
# First tangent complex line = C (zeta,b) + S (k1,k2).
# Remove the tangential component of the s velocity (v in z, 1 in the plane).
I=s.eye(7)
t=C*I[:,0]+S*I[:,2]
jt=C*I[:,1]+S*I[:,3]
normal=I[:,6]+v*I[:,0]-v*C*t
Omega=s.zeros(7)
for i in range(0,6,2):
    Omega[i,i+1]=1
    Omega[i+1,i]=-1
basis=s.Matrix.hstack(normal,t,jt,I[:,4],I[:,5])
gram=basis.T*basis
pull=basis.T*Omega*basis
for mat in [gram-s.diag(h*h,1,1,1,1),pull-Omega[1:6,1:6]]:
    for entry in mat:
        assert s.rem(entry,C**2+S**2-1,C)==0,entry
ev=A*S*S+(1-S*S)/A
assert s.simplify(ev*A-h*h)==0
for sign in (-1,1):
    p,q=sign*A/h,sign*ev/h
    energy=sign*(p+q)
    assert s.simplify((1+p*p)*(1+q*q)-energy**2)==0
    assert s.simplify(p*(1+q*q)-sign*energy)==0
    assert s.simplify(q*(1+p*p)-sign*energy)==0
    assert s.simplify(1-p*p*q*q)==0
    assert s.simplify(energy*h-A-ev)==0

# Mean-zero pulse on [0,1] with a finite quadrature for the tuning example.
N=3000
nodes=[(k+0.5)/N for k in range(N)]
profile=[math.exp(4-1/(x*(1-x)))*math.sin(2*math.pi*x) for x in nodes]
shift=[math.exp(4-1/(x*(1-x))) for x in nodes]
norm=N/sum(shift)
shift=[x*norm for x in shift]
assert abs(sum(profile)/N)<1e-12
assert abs(sum(shift)/N-1)<1e-12


def FH(r,psi=profile):
    a=[math.hypot(1,r*t) for t in psi]
    return (sum(x-1/x for x in a)/N,sum(x-1 for x in a)/N,
            sum(r*t*t*(1+1/x**2)/x for t,x in zip(psi,a))/N,
            sum(r*t*t/x for t,x in zip(psi,a))/N)


# Z=1, j=8, lambda=mu=1. Two opposite shifts and two pulses, disjoint.
base=FH(Q(1,64),shift)
small=FH(.2)
lo,hi=0,100.
for _ in range(65):
    mid=(lo+hi)/2
    if 2*base[0]+small[0]+FH(mid)[0]<5:
        lo=mid
    else:
        hi=mid
large=FH(hi)
assert small[2]/small[3]>1.9 and large[2]/large[3]<1.1
assert abs(small[2]*large[3]-small[3]*large[2])>1e-4
F=2*base[0]+small[0]+large[0]
H=2*base[1]+small[1]+large[1]
assert abs(F-5)<1e-11
for period in (1000,1200):
    L=(period-12-H)/2
    assert L>0 and abs(2*L+12+H-F-(period-5))<1e-10

# K3 ruling matrix and torus degree. Ambient factor 16 vs band factor 4.
G=s.Matrix([[0,2],[2,0]])
dual=s.zeros(3)
dual[:2,:2]=G*s.Matrix([[0,8],[8,0]])
dual[2,2]=2
assert s.diag(1,1,8)*dual/16==s.eye(3)
m,n,j=s.symbols("m n j",positive=True,integer=True)
first=G*s.Matrix([m,n])
one=s.Matrix([8*first[1],8*first[0],2*4*j])/4
assert one==s.Matrix([4*m,4*n,2*j])
pair=2*s.diag(1/(8*m),1/(8*m),1/(8*j))*one
assert pair.subs(n,m)==s.Matrix([1,1,s.Rational(1,2)])
assert s.Matrix([[1,1,0],[1,2,0],[0,0,1]]).det()==1
# Fourier cancellation of a z-shifted leg pair is needed only at frequency 0.
delta=s.symbols("delta",real=True)
modes=[1-s.exp(2*s.pi*s.I*k*delta) for k in range(3)]
assert modes[0]==0 and modes[1].subs(delta,s.Rational(1,2))==2

# A point source distance a along axis. Flux of middle disk as a fraction.
r,a=s.symbols("r a",positive=True)
flux=(1-a/s.sqrt(a*a+r*r))/2
assert s.simplify(s.diff(flux,r)-r*a/(2*(a*a+r*r)**s.Rational(3,2)))==0
assert flux.subs(r,0)==0
assert s.limit(flux/r**2,r,0)==1/(4*a*a)
assert 2*Q(1,3)-2==Q(-4,3) and 2*(Q(1,3)-Q(1,2))==Q(-1,3)
print("Tilted planes, self-duality, two flux adjustments, periods and fixed-z measurement passed.")

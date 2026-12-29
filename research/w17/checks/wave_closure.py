"""Matter cancellation, normal-gradient separation and estimates for finite waves."""
import sympy as s

P,Z,H,K,N,D,Ht = s.symbols("P Z H K N D Ht")
# Differentiate the two surface masses, with D = Laplace N.
Nt=(N**2*D+(K+Z)*N+(P-K)*N**3)/H
mass=lambda k: (2*K*(1-N**(-k))+H*k*Nt/N**(k+1))/k
assert s.simplify(mass(1)-D-2*K+K/N+(K-P)*N-Z/N)==0
assert s.simplify(mass(2)-D/N-P-Z/N**2)==0
F,Fr,Ft,m,omega,h,n,q = s.symbols("F Fr Ft m omega h n q",real=True)
I=s.I
pi=-I*omega*F
density=momentum=current=energy=0
for sign in (+1,-1):
    grad=Fr+sign*I*h*F
    density-=sign*q*s.im(F*pi)
    momentum+=s.re(s.conjugate(pi)*grad)
    current+=sign*q*s.im(F*grad)
    energy+=(s.Abs(pi)**2+s.Abs(grad)**2+Ft**2*n**2+(m*F)**2)/2
assert s.expand(density)==s.expand(momentum)==0
assert s.expand(current-2*q*h*F**2)==0
assert s.expand(energy-((m*m+omega**2+h**2)*F*F+Fr*Fr+n*n*Ft*Ft))==0
# Inverse length scaling, surface volume and normalized flux.
beta,mu,x,t,a,b=s.symbols("beta mu x t a b",positive=True)
assert s.cancel(omega/beta*F**2*beta**3/beta**2-omega*F**2)==0
assert s.cancel((q/beta)*(beta*h)-q*h)==0
J=(1+a*t)*(1+b*t)
assert s.simplify(J-(1+t*s.sqrt(a*b))**2-t*(s.sqrt(a)-s.sqrt(b))**2)==0
assert s.integrate((1+t*s.sqrt(a*b))**-2,(t,0,s.oo)) == 1/s.sqrt(a*b)
# Exact Levi-Civita powers near the flat branch.
u=s.symbols("u", positive=True)
pt,pz,pp=(1+u)/(1+u+u**2),-u/(1+u+u**2),u*(1+u)/(1+u+u**2)
assert s.cancel(pt+pz+pp-1)==s.cancel(pt**2+pz**2+pp**2-1)==0
for r in (2,5,100,10000):
    p,v,c=[z.subs(u,r) for z in (pt,pz,pp)]
    assert 0 < c-p < 1-p < 1 < 1-v
    assert 1-c < 1-v
    assert c/2+1-c < 1
print("Matter sources, two mass derivatives, area bound, occupation and time powers passed.")

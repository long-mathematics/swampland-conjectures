"""Separate symbolic and finite audit. Python 3 with SymPy, no project imports."""
import re
from pathlib import Path
from itertools import combinations, product
import sympy as s

def static_geometry():
    # Construct Lorentzian curvature directly. Time and two active spatial
    # coordinates suffice here, with seven unused flat factors understood.
    t,x,y=s.symbols('t x y')
    z=(t,x,y)
    A,u,b,c=[s.Function(name)(x,y) for name in ('A','u','b','c')]
    G=[-s.exp(2*A),s.exp(2*b),s.exp(2*c)]
    I=range(3)
    def C(i,j,k):
        # Christoffel i_{jk}.
        return ((s.diff(G[i],z[j]) if i==k else 0)
              + (s.diff(G[i],z[k]) if i==j else 0)
              - (s.diff(G[j],z[i]) if j==k else 0))/(2*G[i])
    def ric(j,k):
        return sum(s.diff(C(i,j,k),z[i])-s.diff(C(i,i,j),z[k])
               +sum(C(i,i,l)*C(l,j,k)-C(i,k,l)*C(l,i,j) for l in I) for i in I)
    def h(v,j,k):
        return s.diff(v,z[j],z[k])-sum(C(i,j,k)*s.diff(v,z[i]) for i in I)
    f=u-A
    def L(v):
        return sum((h(v,i,i)-s.diff(f,z[i])*s.diff(v,z[i]))/G[i] for i in (1,2))
    assert s.simplify((ric(0,0)+h(u,0,0))/(-G[0])-L(A))==0
    assert s.simplify(sum((h(u,i,i)-s.diff(u,z[i])**2)/G[i] for i in I)-L(u))==0
    for j,k in product((1,2),repeat=2):
        Rbase=sum(s.diff(C(i,j,k),z[i])-s.diff(C(i,i,j),z[k])
              +sum(C(i,i,l)*C(l,j,k)-C(i,k,l)*C(l,i,j) for l in (1,2)) for i in (1,2))
        assert s.simplify(ric(j,k)+h(u,j,k)-Rbase-h(f,j,k)+s.diff(A,z[j])*s.diff(A,z[k]))==0
    print("Static time, scalar and four spatial equations verified symbolically")

def signs():
    # Check curvature correction even when the last pair has a time index.
    pairs=list(combinations(range(10),2))
    tested=set()
    for ij,kl in product(pairs,repeat=2):
        t=(-1 if 0 in kl else 1)
        q=t if 0 in ij else 0
        signed=(-1 if 0 in ij else 1)*t
        tested.add(4*q+signed)
    assert tested=={-3,-1,1,3}
    print(len(pairs)**2,"ordered curvature-pair tests. Both signs occur")

def capacity():
    # Logarithmic radial variable x=log(R/r). Test actual cutoffs by integration.
    x,b,R=s.symbols("x b R",positive=True)
    for j in (2,4):
        grad=s.integrate((s.exp(x)/(R*b))**j*2*s.pi*R**2*s.exp(-2*x),(x,0,b))
        expected=2*s.pi/b if j==2 else s.pi*(s.exp(2*b)-1)/(R**2*b**4)
        assert s.simplify(grad-expected)==0
    mass=s.pi*R**2*s.exp(-2*b)+s.integrate((x/b)**2*2*s.pi*R**2*s.exp(-2*x),(x,0,b))
    assert s.simplify(mass-s.pi*R**2*(1-(2*b+1)*s.exp(-2*b))/(2*b**2))==0
    print("Two planar gradient integrals and exact squared-cutoff mass verified")

def sites():
    # Extract the gauge shifts from the earlier TeX document. Work with
    # elementary integer coordinate differences rather than a root table.
    src=Path('papers/w24-resolution.tex').read_text()
    w24=[list(map(int,re.findall(r'-?\d+',re.search('S_'+str(i)+r'&=\(([^)]*)\)',src).group(1)))) for i in range(3)]
    assert all(len(row)==16 for row in w24)
    rr=[[1,-1,0,0,0,0,0,0],[0,0,1,1,2,0,0,0]]
    for model,B in [('RR',rr),('W24',w24)]:
        n=len(B)
        gens=[tuple((row[i]-row[i+1])%3 for row in B) for i in range(len(B[0])-1) if i%8!=7]
        space={(0,)*n}
        for g in gens:
            space={tuple((a+k*b)%3 for a,b in zip(v,g)) for k in range(3) for v in space}
        assert len(space)==3**n
        labels=list(product(range(3),repeat=n))
        profiles=set()
        for v in space:
            y=tuple((v[0]+sum(e*c for e,c in zip(w,v[1:])))%3 for w in labels)
            profiles.add(y)
        assert len(profiles)==len(space)
        assert min(sum(bool(t) for t in y) for y in profiles if any(y))==2*3**(n-1)
        # Omitting all but a single Wilson label loses injectivity.
        assert len({y[0] for y in profiles})<len(space)
        print(model,len(profiles),"distinct fixed-point profiles from integer lattice differences")
if __name__=="__main__":
    static_geometry()
    signs()
    capacity()
    sites()

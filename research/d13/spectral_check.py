"""Exact checks on products of elliptic curves. No numerical PDE solve.

Use three unit square elliptic curves. Normalize the reference scalar
eigenvalues by 4*pi^2. Each ordered pair of integer momenta contributes
one complex Fourier mode. Include the zero mode.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod


def levels(a, count):
    """Every level below the omitted cutoff, with multiplicities."""
    # The cheapest factor alone provides at least count modes up to bound.
    r=isqrt(count)+1
    bound=2*r*r*min(a)
    out=Counter({0:1})
    for w in a:
        R=isqrt(bound//w)
        h=Counter(w*(u*u+v*v) for u in range(-R,R+1)
                  for v in range(-R,R+1) if w*(u*u+v*v)<=bound)
        new=Counter()
        for i,c in out.items():
            for j,k in h.items():
                if i+j<=bound:
                    new[i+j]+=c*k
        out=new
    assert sum(out.values())>=count
    return sorted(out.elements())[:count]


def check(a,b,count=64):
    n=sum(x>0 for x in b)
    w=min(n,2)
    assert n in (1,2,3)
    h=tuple(y or x for x,y in zip(a,b))
    active=tuple(i for i,y in enumerate(b) if n==3 or y==0)
    d=len(active)
    assert d==(3 if n==3 else 3-n)
    # J_i = sqrt(prod(s))/s_i, B = 6 sqrt(prod(s)), s_i = a_i+t b_i.
    # Write L_i = sqrt(prod(h))/h_i for active i and zero for the others.
    # Remove the common sqrt(prod(h)) when checking the mixed products.
    F=tuple(Q(1,x) for x in h)
    A=prod(F[i] for i in active)*[1,1,2,6][d]
    v=prod(F[i] for i in range(3) if i not in active)*[1,1,2,6][3-d]
    assert 6*prod(F)==comb(3,d)*A*v

    base=levels([h[i] for i in active],count)
    leading=[Q(x,6*prod(h))*Q(2,n)**w for x in base]
    errors=[]
    for t in (10**4,10**7):
        s=tuple(x+t*y for x,y in zip(a,b))
        T=sum(Q(y,2*z) for y,z in zip(b,s))
        masses=[Q(x,6*prod(s))/T**w for x in levels(s,count)]
        assert masses[0]==leading[0]==0
        errors.append(max(abs(x/y-1) for x,y in zip(masses[1:],leading[1:])))
        if n<3:
            assert min(s[i] for i in range(3) if b[i])>base[-1]
        # On products the trace of the limiting pullback metric is
        # sqrt(prod(h)/prod(s)) * t^rho * sum(s_i/h_i over active i).
        ratio=Q(prod(h)*t**(2 if n==2 else 1),prod(s))
        trace_sq=ratio*sum(Q(s[i],h[i]) for i in active)**2
        assert abs(trace_sq-d*d)<Q(500,t)
    assert errors[1]<Q(1,10**5) and errors[1]<=errors[0]/900


def fractional():
    """The exact 3/2 proxy weight outside the boundary hypothesis."""
    errors=[]
    for x in (4*10**3,4*10**6,4*10**9):
        t=(x*x+3*x-4)//4
        assert x*x+3*x==4*(1+t)
        assert Q(2*(1+t),x)-Q(x,2)==Q(3,2)  # two section squares
        b=Q(9,2)+x                         # B/sqrt(x)
        i=Q(3,2)+Q(2*(2+t),x)              # I/sqrt(x)
        tension=Q(3,x*b)
        assert b-i==Q(2*t,x)
        assert tension==Q(4,2*x+3)*(Q(1,2*x)+1/b)
        ratio=1/(x*i*b)**2/tension**3
        errors.append(abs(ratio-Q(4,27)))
    assert errors[2]<errors[1]<errors[0] and errors[2]<Q(1,10**8)


if __name__=="__main__":
    fractional()
    cases=0
    for a in ((1,1,1),(2,3,5),(5,1,4)):
        for b in product((0,1,3),repeat=3):
            if any(b):
                check(a,b)
                cases+=1
    print(cases,"product rays, first 64 levels including zero, two scales and fractional proxy")

"""Local transvections, mixed parity and positive integral relations."""
from itertools import product
from math import gcd
import sympy as s


def refinements():
    V=list(product(range(2),repeat=4))
    def pairing(u,v):
        return (u[0]*v[1]+u[1]*v[0]+u[2]*v[3]+u[3]*v[2])%2
    def values(a):
        return tuple((x[0]*x[1]+x[2]*x[3]+sum(t*z for t,z in zip(a,x)))%2 for x in V)
    odd={values(a) for a in V if (a[0]*a[1]+a[2]*a[3])%2==1}
    assert len(odd)==6
    for v in V[1:]:
        perm=[V.index(tuple((a+pairing(v,x)*b)%2 for a,b in zip(x,v))) for x in V]
        image={f:tuple(f[i] for i in perm) for f in odd}
        assert set(image.values())==odd
        assert sum(f!=g for f,g in image.items())==2
    # Linear independence of the three nonzero two-vector squares.
    assert abs(s.Matrix([[i*i,i*j,j*j] for i,j in product(range(2),repeat=2)
                         if i or j]).det())==1


def lines():
    P=[(1,i) for i in range(3)]+[(0,1)]
    def point(x,y):
        return P.index((1,(x*y)%3)) if x%3 else 3
    def transvection(v,k):
        a,b=v
        return tuple(point(x+k*a*(a*y-b*x),y+k*b*(a*y-b*x)) for x,y in P)
    def compose(u,v):
        return tuple(u[i] for i in v)
    identity=tuple(range(4))
    g=transvection(P[0],1)
    assert compose(g,compose(g,g))==identity and g!=identity
    for v in list(product(range(3),repeat=2))[1:]:
        for k in (1,2):
            w=transvection(v,k)
            assert sum(i==x for i,x in enumerate(w))==1
            diff=compose(w,g if k==2 else compose(g,g))
            assert compose(diff,diff)==identity


def blocks():
    for n in list(range(1,81))+[96,125,144,243,256,540]:
        for x,y,u,v in product(range(4),repeat=4):
            if gcd(x,y,u,v)!=1:
                continue
            b=gcd(x,y,n*u,n*v)
            assert n%b==0
            z=n//b
            assert z*x%n==z*y%n==0
            if z%3 and n%3==0:
                assert u%3 or v%3
            if b%2==0:
                assert u%2 or v%2
            elif n%2==0:
                assert x%2 or y%2
    # For a power of a prime times three, check which degree divides half-sum.
    for p in [2,3,5,7,11]:
        for a in [1,2,3]:
            n=3*p**a
            ds=[i for i in range(1,n+1) if n%i==0]
            for es in product(ds,repeat=4):
                total=sum(es)
                if total%(2*gcd(*es)) or total%3:
                    continue
                assert any((total//2)%i==0 for i in es)
    rejected=0
    for b,c,d in product(range(36),range(15),range(8)):
        a=70-2*b-5*c-10*d
        if a<0:
            continue
        g=gcd(*(e for k,e in zip((a,b,c,d),(1,2,5,10)) if k))
        if 35%g:
            rejected+=1
        else:
            assert a or c
    assert rejected>0


def relations():
    J=s.Matrix([[0,1],[-1,0]])
    E=s.diag(5*J,7*J)
    expected=s.eye(4)
    degrees=[]
    for offset in (0,2):
        for i in [offset,offset+1]*6:
            v=s.eye(4)[:,i]
            q=gcd(*map(int,v.T*E))
            degrees.append(35//q)
            step=s.eye(4)+v*v.T*E/q
            assert step.T*E*step==E
            expected=expected*step
    assert expected==s.eye(4)
    assert sum(degrees)==144 and all(72%d for d in degrees)
    # Degree-25 intersection from the two Grassmannian resolutions.
    t=s.Symbol("t")
    terms={0:1,2:-5,3:5,5:-1}
    hilbert=sum(a*b*s.prod(t-i-j+k for k in range(1,10))/s.factorial(9)
                for i,a in terms.items() for j,b in terms.items())
    assert s.expand(12*hilbert)==50*t**3+70*t


if __name__=="__main__":
    refinements()
    lines()
    blocks()
    relations()
    print("All refinements, mod-three lines, parity blocks, Hilbert and mixed example passed.")

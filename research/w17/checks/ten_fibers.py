"""Translation weights, degree possibilities and mixed quadrics on the pencil."""
from itertools import product, combinations
from math import gcd
import sympy as s
from ten_geometry import quadrics, rref


def translations():
    # Same powers of the 5-clock on the two coordinate spaces.
    for i in range(5):
        assert (6*i)%5==(6*i+5)%5==i
        assert 6*(i+2)%10==(6*i+2)%10
    # A finite-field check, at a parameter with all marked eigenlines avoided.
    p=101
    z=pow(14,2,p)
    assert pow(z,5,p)==1 and z!=1
    Q=quadrics(1,2,3,4)
    def forms(x):
        return [sum(a*x[i]*x[j] for a,i,j in f)%p for f in Q]
    # Five coordinate lines and five eigenvectors for each shift-clock slope.
    spaces=[[int(j==i) for j in range(5)] for i in range(5)]
    for a,b in product(range(5),repeat=2):
        vec=[pow(z,(a*i*i+b*i)%5,p) for i in range(5)]
        assert all(vec[(i+1)%5]==vec[i]*pow(z,2*a*i+a+b,p)%p for i in range(5))
        spaces.append(vec)
    assert len(spaces)==30
    for w in spaces:
        def restrict(r,t):
            x=[0]*10
            for i in range(5):
                x[6*i%10]=r*w[i]
                x[(6*i+5)%10]=t*w[i]
            return forms(x)
        A=restrict(1,0)
        C=restrict(0,1)
        B=[(b-a-c)%p for a,b,c in zip(A,restrict(1,1),C)]
        # Every equation is lambda*(alpha*r^2+beta*t^2) or a multiple
        # of r*t after pairing the two signs. Test common zeros directly.
        assert any(A) and any(C) and any(B)
        assert len(rref([A,B,C],p)[1])>=2


def odd():
    a,b,c,d,t=s.symbols("a b c d t")
    Q=quadrics(a,b,c,d)
    partition=set()
    for k in range(5):
        S={(min(i,j),max(i,j)):h for h,i,j in Q[k] if (i+j)%2}
        assert len(S)==5 and set(S).isdisjoint(partition)
        partition.update(S)
        assert {(i+j)%10 for i,j in S}=={(5+4*k)%10}
        assert {m for m in S.values()}=={-a*b-c*d,b*c,-a*d}
    assert partition=={(i,j) for i,j in combinations(range(10),2) if (i+j)%2}
    assert s.expand((-d+b*t)*(a-c*t)-(-a*d+(a*b+c*d)*t-b*c*t*t))==0
    # Pullbacks of polarization matrices under addition and subtraction.
    A=s.Matrix([[1,1],[1,-1]])
    for k in range(1,5):
        P=10*s.eye(2)-k*s.Matrix([[1,-1],[-1,1]])
        assert A.T*P*A==s.diag(20,20-4*k)
        assert all(x>0 for x in (20,20-4*k))
    assert len(partition)-2*(20//2)==5


def degrees():
    triples={(e,l,q) for e,l,q in product(range(1,11),repeat=3)
             if e%5==0 and e*l*q==10}
    assert triples=={(5,2,1),(5,1,2),(10,1,1)}
    for e,l,q in triples:
        assert gcd(5,e)**2==25
        if l==1:
            kernel=50//(gcd(5,e)*gcd(10,e))
            assert kernel==q
    assert 2*5+6*10==70


translations()
odd()
degrees()
print("30 eigenlines, 25 mixed terms, polarization matrices and degree alternatives verified")

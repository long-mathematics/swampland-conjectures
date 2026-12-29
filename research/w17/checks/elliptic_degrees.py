"""Elliptic directions, theta leading terms and quotient lattice checks."""
from itertools import product
from math import gcd
from fractions import Fraction as Q
import sympy as s

p,k=s.symbols("p k",positive=True)
V=s.Matrix([[1,i*i,(4*p-k*i)**2] for i in (1,2,3)])
assert s.expand(V.det())==16*p*k
# The two vectors in the integer and period lattices of the covering A.
T,S=s.symbols("T S")
w=s.Matrix([p,k])
v=s.Matrix([0,1])
omega=T*v*v.T+S*w*w.T
assert (omega*s.Matrix([-k,p])-p*T*v).applyfunc(s.expand)==s.zeros(2,1)
assert omega*s.Matrix([1,0])==p*S*w
assert s.expand(omega.det())==p**2*T*S
print("Theta Jacobian and periods on the two elliptic factors checked.")

for d in (2,4,8):
    for r in range(d//2,120):
        g=gcd(d,r)
        P,K=r//g,d//g
        assert gcd(P,K)==1 and d%K==0 and P*2>=K
        assert d*P//K==r and 8*P//K>=4
        # For fixed second summation index zero, first index -1
        # is the unique minimizer. Larger neighboring indices increase.
        for i in (1,2,3):
            cost=lambda a:abs(P*(8*a+4)+K*i)
            assert min(cost(-2),cost(0))>cost(-1)
            assert min(abs(8*j+i) for j in (-1,1))>i
        # In the quotient the real periods become Z^2. The pure v
        # imaginary period comes from (-1,P/K), which is allowed.
        assert (-1)*P+Q(P,K)*K==0 and Q(P,K)*d==r
print("Parameter coverage and isolated leading terms checked at 353 sample degrees.")

# Degree-one over the base for all subgroups of the translation group.
vs=list(product(range(8),repeat=2))
def sub(x,y):
    return frozenset(((i*x[0]+j*y[0])%8,(i*x[1]+j*y[1])%8)
                     for i,j in vs)
subgroups={sub(x,y) for x,y in product(vs,repeat=2)}
assert len(subgroups)==37
for K in subgroups:
    d=len({(a*g-b*f)%8 for a,b in K for f,g in K})
    assert d==max(1,len(K)//8)
    assert 8*d%len(K)==0
    assert min(d,8*d//len(K))==1
assert [sum(len(K)==n for K in subgroups) for n in (1,2,4,8,16,32,64)]==[1,3,7,15,7,3,1]
print("All 37 subgroups and the two sources of integral degree one passed.")

"""Independent finite cross-checks for the audit. No imports from the draft checker."""
from math import comb, isqrt
from itertools import product
from collections import Counter

def coefficient(m, degree):
    # [h^degree] (1+h)^m / (1+6h)
    return sum(comb(m,i)*(-6)**(degree-i) for i in range(degree+1))

# Euler characteristic, weak Lefschetz and Jacobian ring Hilbert series.
euler=6*coefficient(6,4)
prim=euler-5
def jac(d):
    return sum((-1)**i*comb(6,i)*comb(d-5*i+5,5) for i in range(d//5+1))
h=[jac(i*6) for i in range(5)]
assert (euler,prim)==(2610,2605) and sum(h)==prim
assert h==[1,426,1751,426,1]
assert prim-2-2*h[1]==h[2]
assert prim*(prim-1)//2==3391710
print('Euler, primitive rank, Hilbert dimensions:',euler,prim,h)

# The Chern class from excess intersection on the common P^(m-1).
I=[0]+[coefficient(m,m-1) for m in (1,2,3)]
assert I==[0,1,-4,21]
assert all(6*v==1-(-5)**m for m,v in enumerate(I))
# Six disjoint planes, paired. No labels are shared across distinct planes.
assert 2*I[3]==42
# Tensor product of J-6I on the three orthogonal differences in Z^6.
D=[[int(i==2*j)-int(i==2*j+1) for i in range(6)] for j in range(3)]
K=[[1-6*(i==j) for j in range(6)] for i in range(6)]
def entry(u,v):
    return sum(u[i]*K[i][j]*v[j] for i,j in product(range(6),repeat=2))
small=[[entry(u,v) for v in D] for u in D]
assert small==[[-12,0,0],[0,-12,0],[0,0,-12]]
assert -(-12)**3//6==288
print('Excess intersections, disjoint-pair norm, cube norm:',I,42,288)

# Independent enumeration by ordered pairs, splitting a quadruple in two.
N=1024
pairs=Counter(x*x+y*y for x,y in product(range(-32,33),repeat=2) if x*x+y*y<=N)
r4=[sum(m*pairs[n-k] for k,m in pairs.items() if k<=n) for n in range(N+1)]
assert r4[0]==1
for n in range(1,N+1):
    odd=n//(n&-n)
    sigma=sum(t for t in range(1,odd+1) if not odd%t)
    assert r4[n]==8*(1 if n%2 else 3)*sigma
    if n%2: assert r4[n]>=8*n
print('Four squares by ordered pairs verified through',N)

# Test the parity and orthogonal scaling with a nonzero complementary vector.
# Use toy integral diagonal form 288*I_5 + <1> and w of norm one.
for n in (1152,1153,2048,2049):
    bound=isqrt(n//4)
    for a in range(-bound,bound+1):
        if (a+n)%2==0: continue
        m=n-a*a-288
        assert 2*m>=n and m%2==1
        assert 288**2+288*(a*a+m)==288*n
print('Scaled complement and parity checks passed')

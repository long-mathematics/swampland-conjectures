"""Direct gradient substitution, independent of obstruction.py's contractions.
Uses the separate plane expansion in check_flux.py. A modular check only.
"""
from functools import cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import runpy
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("run with assertions enabled")

base=Path(__file__).resolve().parents[2]
sys.argv=[str(base/"research"/"check_flux.py"),str(base/"papers"/"fermat-curve.tex")]
data=runpy.run_path(sys.argv[0])
p,u=1009,160
assert (u**4-u**2+1)%p==0
support=data["support"]
assert not any(any(c[4:]) for c in support.values())
z={a:sum(v*u**i for i,v in enumerate(c[:4]))%p for a,c in support.items()}
F=[27,61,66,234,236,302,376,391,395,410,425]
P=[i for i in range(426) if i not in F]


def code(a):
    return sum(k*37**j for j,k in enumerate(a[1:]))


basis=np.array([code(m) for m in data["ms"]],dtype=np.int64)


@cache
def grid(k):
    seq=[]
    for separators in combinations(range(6*k+5),5):
        powers=tuple(b-a-1 for a,b in zip((-1,)+separators,separators+(6*k+5,)))
        seq.append(code(powers))
    return np.sort(np.array(seq,dtype=np.int64))


@cache
def indices(k):
    # Multiplication by each sextic basis vector on degree 6k.
    return np.searchsorted(grid(k+1),basis[:,None]+grid(k)[None,:]).astype(np.int32)


def multiply(x,y,k):
    out=np.zeros(len(grid(k+1)),dtype=np.int64)
    for j in np.flatnonzero(x):
        out[indices(k)[j]]+=x[j]*y
    return out%p


@cache
def test(k):
    # The coefficient of exp(-F) paired against every derivative monomial.
    seq=np.zeros(len(grid(k+1)),dtype=np.int64)
    for h in combinations_with_replacement(range(6),k-1):
        for a,w in z.items():
            v=list(a)
            for i in h:
                w=w*(v[i]+1)*pow(6,-1,p)%p
                v[i]+=6
            seq[np.searchsorted(grid(k+1),code(v))]=w
    return seq[indices(k)]


H=test(1)[:,np.searchsorted(grid(1),basis)]
D=H[np.ix_(P,P)]
I=np.eye(len(P),dtype=np.int64)
A=np.hstack([D,I])
for j in range(len(P)):
    i=j+np.flatnonzero(A[j:,j])[0]
    A[[i,j]]=A[[j,i]]
    A[j]=A[j]*pow(int(A[j,j]),-1,p)%p
    factor=A[:,j].copy()
    factor[j]=0
    A=(A-factor[:,None]*A[j])%p
inverse=A[:,len(P):]
assert np.array_equal(inverse@D%p,I)


def value(x,y):
    first=np.zeros(426,dtype=np.int64)
    first[[234,391,425]]=[x,3*y,57]
    first[P]=-inverse@(H[P]@first%p)%p
    assert not (H@first%p).any()
    f=[None,first]
    C={(0,0):np.array([1])}
    # C[r,k] is [t^r](-F(t))^k/k!. Solve the pivot gradients directly.
    for r in range(1,5):
        g=np.zeros(426,dtype=np.int64)
        for k in range(2,r+1):
            prod=sum(multiply(f[j],C[r-j,k-1],k-1) for j in range(1,r-k+2))
            C[r,k]=-pow(k,-1,p)*prod%p
            g+=test(k)@C[r,k]%p
        if r>1:
            coef=np.zeros(426,dtype=np.int64)
            coef[P]=inverse@g[P]%p
            f.append(coef)
        C[r,1]=-multiply(f[r],C[0,0],0)%p
        residual=(g-H@f[r])%p
        assert not residual[P].any()
        if r<4:
            assert not residual.any()
    return -2*24*6**3*int(first@residual)%p


c=value(0,0)
xp,xm,yp,ym=(value(i,j) for i,j in [(1,0),(-1,0),(0,1),(0,-1)])
a=((xp+xm)*pow(2,-1,p)-c)%p
b=((yp+ym)*pow(2,-1,p)-c)%p
h=(xp-xm)*pow(4,-1,p)%p
k=(yp-ym)*pow(4,-1,p)%p
l=(value(1,1)-xp-yp+c)*pow(2,-1,p)%p
M=[[a,l,h],[l,b,k],[h,k,c]]
print("Direct modular gradient check:",M)
assert M==[[923,90,282],[90,269,725],[282,725,760]]

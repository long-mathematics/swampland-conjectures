"""Mod-five detector in the parent charge and spectral-flow models."""
from itertools import product
import frame as f
from sympy import Matrix, eye, zeros

def form(mask):
    return eye(16)[:,mask]

def pair(a,b):
    return (a.T*f.H*b)[0]

def word(*terms):
    return sum((n*form(i) for n,i in terms),zeros(16,1))

# u=a wedge b; the indicated two columns have a unit minor.
def wedge1(a,b):
    return sum(((a[i]*b[j]-a[j]*b[i])*form((1<<i)+(1<<j))
                for i,j in product(range(4),repeat=2) if i<j),zeros(16,1))
a,b=(1,3,0,2),(0,-2,1,-1)
u=wedge1(a,b)
point=form(15)
F=word((1,6),(-1,9),(1,10))
assert u==word((-2,3),(1,5),(3,6),(-1,9),(1,10),(-2,12))
assert f.q(u)==0 and f.q(F)==1 and pair(u,F)==5
line=form(0)-F-point
assert f.q(line)==0
assert f.S*u==u+5*(line+point)
assert f.q(f.S*u)==0 and f.q(line+point)==1
assert f.S.T*f.H*f.S==f.H
beta=f.x[4:,0]
p=f.cliff(zeros(4,1).col_join(beta))*f.k
sheet=-f.cx*p
assert f.ca**2==-eye(16) and f.ca.T*f.H*f.ca==-f.H
assert f.ca*f.S==f.S*f.ca
assert f.ca*point==form(14)
for probe,source,restriction,vals in ((u,sheet,f.d,(24,-6)),(f.ca*u,p,f.k,(36,-4))):
    assert f.integral((f.S*probe-probe)/5)
    assert all(pair(probe,f.D[:,i])%5==0 for i in range(16))
    assert (pair(probe,f.cw*source),pair(probe,restriction))==vals
    assert f.integral(f.Z*(f.cw*source-restriction))
    assert sorted((j*vals[0])%5 for j in range(5))==list(range(5))
    print("Probe on induced and simplified representatives",vals,"in mod five",vals[0]%5)
# c1(E)=u, rank 5, tensor by exp(-F); top component -u F + 5 F²/2.
assert pair(u,F)-5*f.q(F)==0
print("Rank-five bundle formula and the two elementary summands passed.")

# Count for diagonal paths n + a(s), with an optional block of five endpoint copies.
from fractions import Fraction as Q
def levels(s,sign,block=True):
    w=s*sign
    return [j+w for j in range(-6,7)]+([Q(-1,2)+s]*5 if block else [])
def count(vals,h):
    return sum(0<=v<h for v in vals)
def residues(sign,block):
    times=[Q(j,8) for j in range(9)]
    cuts=[]
    for a,b in zip(times,times[1:]):
        low=min(a*sign,b*sign)
        high=max(a*sign,b*sign)
        h=next(Q(j,64) for j in range(4,64)
               if not any(low+k<=Q(j,64)<=high+k for k in range(-2,3))
               and not (block and a-Q(1,2)<=Q(j,64)<=b-Q(1,2)))
        cuts.append(h)
    direct=sum(count(levels(b,sign,block),h)-count(levels(a,sign,block),h)
               for a,b,h in zip(times,times[1:],cuts))
    # Telescoping with an arbitrary common reference threshold at the two endpoints.
    ref=Q(5,8)
    bands=0
    for s,l,r in zip(times,[ref]+cuts,cuts+[ref]):
        vals=levels(s,sign,block)
        bands+=count(vals,l)-count(vals,r)
    return direct,bands%5
for sign in (-1,1):
    assert residues(sign,False)==(sign,sign%5)
    assert residues(sign,True)==(sign+5,sign%5)
for i in range(9):
    s=Q(i,8)
    assert sorted(x*x for x in levels(s,1,False))==sorted(x*x for x in levels(s,-1,False))
print("Spectral flow and off-zero bands agree, even with zero endpoints and five moving copies.")

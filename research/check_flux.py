"""Independent parse of displayed G_b, exact row identities, direct Taylor checks."""
from pathlib import Path
from itertools import product
from math import factorial
from fractions import Fraction as Q
from collections import defaultdict,Counter
import re,sys
source=r"""T_{305412}^{45}-T_{405123}^{24}+T_{045312}^{33}-T_{023145}^{21}-T_{504213}^{33}+C_{012435}^{014}\\
 &+C_{012435}^{032}-C_{012435}^{040}+C_{012435}^{050}+C_{012435}^{145}-C_{012435}^{305}-C_{012435}^{323}\\
 &+C_{012534}^{005}+C_{012534}^{023}+C_{012534}^{041}+C_{012534}^{043}+C_{012534}^{130}+C_{012534}^{154}\\
 &+C_{012534}^{203}-C_{012534}^{332}+C_{012534}^{423}+C_{021534}^{115}-C_{021534}^{152}-C_{021534}^{222}\\
 &+C_{021534}^{335}-C_{021534}^{442}+C_{021534}^{555}-C_{031524}^{020}+C_{031524}^{115}+C_{031524}^{151}\\
 &+C_{031524}^{154}+C_{031524}^{155}-C_{031524}^{240}-C_{031524}^{313}+C_{031524}^{335}-C_{031524}^{442}\\
 &-C_{031524}^{533}+C_{031524}^{555}
"""
if len(sys.argv)>1:
    source=Path(sys.argv[1]).read_text().split("G_b={}&")[1].split(r"\end{align*}")[0]
rows=re.findall(r'([+-]?)([TC])_\{(\d{6})\}\^\{(\d+)\}',source)
assert len(rows)==38
coeff=defaultdict(lambda:[0]*12)
def put(v,k,r,h):
    # u^j = u^(j−2)−u^(j−4) for j=4,5, with u^6=-1
    k*=2**(r//3)*(-1)**(h//6)
    j=h%6
    idx=4*(r%3)+j
    if j<4:v[idx]+=k
    else:
        v[idx-2]+=k
        v[idx-4]-=k
def phase(v,t):
    w=[0]*12
    for i,b in enumerate(v):put(w,b,i//4,t+i%4)
    return w
for sign,kind,perm,shift in rows:
    s=-1 if sign=='-' else 1
    pi=list(map(int,perm));h=list(map(int,shift))
    if kind=='C':
        s*=(-1)**sum(x>y for j,x in enumerate(pi) for y in pi[j+1:])
        for powers in product(range(5),repeat=3):
            exp=[0]*6
            for j,l in enumerate(powers):
                exp[pi[2*j]],exp[pi[2*j+1]]=l,4-l
            put(coeff[tuple(exp)],s,0,sum((2*n+1)*(l+1) for n,l in zip(h,powers)))
    else:
        for t0,t1,q0,q1 in product(range(2),repeat=4):
            exp=[4]*6
            ph=3+2*sum(h)
            for j,(t,q) in enumerate(((t0,q0),(t1,q1))):
                e=[3-2*t,t+3*(1-q),t+3*q]
                ph+=2*e[2]*h[j]
                for i,u in enumerate(e):exp[pi[3*j+i]]-=u
            put(coeff[tuple(exp)],3*s*(-1)**(q0+q1),2+t0+t1,ph)
def add(a,b):return [x+y for x,y in zip(a,b)]
assert sum((-1 if s=='-' else 1) for s,k,_,_ in rows if k=='C')==9
support={a:v for a,v in coeff.items() if any(v)}
assert len(support)==367
soc=[0]*12
for a,v in support.items():
    assert sum(a)==12 and 4<=a[0]+a[1]+a[5]<=8
    for j,x in enumerate(v):
        for k,y in enumerate(support[tuple(4-t for t in a)]):
            put(soc,x*y,j//4+k//4,j%4+k%4)
assert soc==[-1305]+[0]*11
print('367 coefficients. Signed plane count 9. Q =',Q(-soc[0],12))
ms=[m for m in product(range(5),repeat=6) if sum(m)==6]
assert len(ms)==426
pairs=[(0,1),(1,2),(0,2)]
types=set();counts=Counter()
for m in ms:
    def row(pair):
        e=list(m)
        for i in pair:e[2+i]+=3
        return coeff[tuple(e)]
    x,y,z=map(row,pairs)
    assert x==phase(add(y,z),3)
    a,b,c=m[2:5]
    if any(y):assert a+c==1
    if any(z):assert b+c==1
    if any(x) or any(y) or any(z):
        counts[(a,b,c)]+=1
        types.add((a,b,c,any(y),any(z)))
assert sum(counts.values())==49
print(len(ms),'rows,',sum(counts.values()),'active, multiplicities',sorted(counts.items()))
# Accumulate direct derivatives via Griffiths reduction in Q[i] by parity profile.
N=20
def rising(a,n):
    s=Q(1)
    for j in range(n):s*=a+j
    return s
def jet(abc):
    data=[[[Q(0),Q(0)] for _ in range(N+1)] for pair in pairs]
    for l in range(1,N+1):
        for i in range(l+1):
            for j in range(l-i+1):
                k=l-i-j
                ds=(i+k,i+j,j+k)
                parity=tuple(index for index,d in enumerate(ds) if d%2)
                if len(parity)!=2:continue
                if any(abc[idx]>1 for idx in parity):continue
                coef=Q((-1)**(l-1)*2**l,factorial(i)*factorial(j)*factorial(k))
                for m,d in zip(abc,ds):
                    coef*=rising(Q(m+3*(d%2)+1,6),d//2)
                h=j+k
                coef*=(-1)**((h+1)//2)
                v=data[pairs.index(parity)]
                for t in range(N-l+1):
                    v[l+t][h%2]+=coef
                    coef*=Q(h+2*t,t+1)
    return data
for a,b,c,y,z in sorted(types):
    d=jet((a,b,c))
    for idx,active in enumerate((y,z),start=1):
        if not active:continue
        for t,(x0,x1) in enumerate(d[0]):assert d[idx][t]==[x1,-x0]
print('Taylor ratios checked through order',N,'over Q[i]')

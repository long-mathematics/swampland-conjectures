"""Two independent residue counts and characteristic class arithmetic."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction
from math import comb

def counts_a():
    d=defaultdict(Counter)
    for a in product(range(1,6),repeat=6):
        if sum(a)%6==0:
            key=tuple((x-a[-1])%6 for x in a)
            d[key][sum(a)//6-1]+=1
    return {k:tuple(v[i] for i in range(5)) for k,v in d.items()}

def counts_b():
    d={}
    for first in product(range(6),repeat=5):
        b=first+(0,)
        if sum(b)%6: continue
        types=[0]*5
        for shift in range(6):
            a=[(v+shift)%6 for v in b]
            if 0 not in a:
                types[sum(a)//6-1]+=1
        if sum(types): d[b]=tuple(types)
    return d

def check():
    a=counts_a(); b=counts_b(); assert a==b
    assert a[(0,)*6]==(1,)*5
    c=Counter(a.values())
    assert c=={(0,0,2,0,0):360,(0,0,1,0,0):360,(0,1,1,1,0):270,
        (0,1,1,0,0):120,(0,0,1,1,0):120,(0,1,2,1,0):35,
        (0,0,3,0,0):30,(1,1,1,1,1):1}
    assert sum(c.values())==6**4
    assert tuple(sum(v[i] for v in a.values()) for i in range(5))==(1,426,1751,426,1)
    assert sum(sum(v) for v in a.values())==2605
    assert sum(n for v,n in c.items() if sum(v)==v[2])==750
    assert sum(v[2]*n for v,n in c.items() if sum(v)==v[2])==1170
    ch=[sum(comb(6,j)*(-6)**(i-j) for j in range(i+1)) for i in range(5)]
    assert ch==[1,0,15,-70,435]
    assert Fraction(ch[4]*6,24)==Fraction(435,4)
    print("Dwork: both independent enumerations agree; rank 5 + 2600; 1170 pure Tate-type dimensions; chi=2610; Qmax=435/4")
def check_hessian():
    monomials={}
    for a in product(range(5),repeat=6):
        if sum(a)!=6: continue
        k=tuple((x-a[-1])%6 for x in a)
        assert k not in monomials
        monomials[k]=a
    assert len(monomials)==426
    counts=Counter()
    for k,a in monomials.items():
        b=monomials.get(tuple(-v%6 for v in k))
        if b is None:
            counts["unpaired"]+=1
            continue
        c=[x+y+2 for x,y in zip(a,b)]
        r=c[0]%6
        assert sum(c)==24 and len({x%6 for x in c})==1 and 2<=r<=4
        counts[4-r]+=1
    assert counts=={0:141,1:120,2:45,"unpaired":120}
    # Independent dimensions and coefficient extraction.
    v=counts_b()
    assert sum(t[1]*t[3] for t in v.values())==306
    coeff=[1]
    for _ in range(6):
        out=[0]*(len(coeff)+2)
        for i,c in enumerate(coeff):
            for j in range(3): out[i+j]+=c
        coeff=out
    assert coeff[6]==141
    print("Invariant flux Hessian ranks: 141 (Fermat), 306 (nonzero smooth parameter)")
if __name__=="__main__":
    check()
    check_hessian()

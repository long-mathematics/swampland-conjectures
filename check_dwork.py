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
if __name__=="__main__": check()

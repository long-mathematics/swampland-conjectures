"""Primitive stable maps on free nonlinear four-quadric quotients."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

# K is C_a x C_b with b | a.  Store (order, exponent, m) -> length.
counts={(8,4,2):8,(16,4,4):4,(16,4,2):16,(16,8,2):16,(32,8,4):8}

def elementary_checks():
    choices=set()
    for a in (2,4,8):
        for b in (2,4,8):
            for m in (2,4,8):
                if a%b or b%m or a*b>32:
                    continue
                d=a*b//m
                if 8%d==0 and d>=3:
                    choices.add((a*b,a,m))
                    scale=8//m
                    assert scale in (2,4) and d in (4,8)
                    assert 2*d*2**(scale-2)//(d*d//(a*b))<=16
                    assert 8*d//(a*b)==scale
    assert choices==set(counts)
    for d in (4,8,16):
        for r in range(3 if d==4 else 4,8):
            q,u=divmod(d-1,r-1)
            genus=q*(q-1)//2*(r-1)+q*u
            assert genus<1+2*d
            if d==8 and r>=5:
                assert genus<=3 and (2*d)//2>genus
    mins=[(2,1,2),(4,2,4),(8,5,5),(16,14,7),(32,51,11)]
    assert all(4*k>n for n,_,k in mins)
    return mins

# Size, GAP identifier, multiplier order, four subgroup counts, length, records.
table=[
 (8,2,2,1,0,0,0,8,1),
 (16,2,4,0,1,0,0,4,2),
 (16,2,2,0,1,0,0,16,1),
 (16,4,2,2,0,0,0,8,1),
 (16,5,2,0,0,1,0,16,1),
 (16,10,2,4,0,0,0,16,3),
 (16,12,2,2,0,0,0,8,3),
 (32,2,2,12,0,0,0,24,4),
 (32,3,4,0,0,0,1,8,2),
 (32,4,2,0,1,2,0,24,1),
 (32,5,2,4,0,2,0,24,1),
 (32,13,2,4,0,1,0,16,1),
 (32,21,4,0,4,0,0,8,8),
 (32,23,2,12,0,0,0,24,2),
 (32,35,2,4,1,0,0,16,1),
 (32,47,2,12,0,0,0,24,6)]
keys=[(8,4),(16,4),(16,8),(32,8)]

def total(n,m,s):
    return sum(Fraction(o*counts[o,e,m]*k,n)
               for (o,e),k in zip(keys,s) if k)

def gap(mins):
    code="""
for n in [2,4,8,16,32] do
Print([n,NrSmallGroups(n),Minimum(List([1..NrSmallGroups(n)],
i->NrConjugacyClasses(SmallGroup(n,i))))],"\\n");
od;
QUIT;
"""
    r=subprocess.run(["gap","-q"],input=code,capture_output=True,text=True,
                     check=True,timeout=90)
    assert [tuple(json.loads(s)) for s in r.stdout.strip().splitlines()]==mins
    print("GAP minima verified for all 73 nontrivial groups of 2-power order up to 32.")

def projective(a):
    return tuple((i,(j-a[0][1])%8) for i,j in a)

def multiply(a,b):
    return tuple((b[i][0],(b[i][1]+j)%8) for i,j in a)

def matrix(M):
    assert len(M)==8 and all(len(row)==8 and sum(x!=0 for x in row)==1 for row in M)
    a=tuple((i,(abs(x)-1+(4 if x<0 else 0))%8)
            for row in M for i,x in enumerate(row) if x)
    assert sorted(i for i,j in a)==list(range(8))
    return projective(a)

def generators(literal):
    # Integer j=1,...,4 denotes the power j-1 of a primitive eighth root.
    s=literal.strip().rstrip(',').replace('{','[').replace('}',']')
    s=s.replace('rt[8]^3','4').replace('rt[8]','2').replace('rt[4]','3')
    return [matrix(A) for A in json.loads('['+s+']')[0]]

def compute(n,code,literal):
    gens=generators(literal)
    G=[tuple((i,0) for i in range(8))]
    for a in G:
        for b in gens:
            c=projective(multiply(a,b))
            if c not in G:
                G.append(c)
                assert len(G)<=n
    assert n==len(G)
    P=[[G.index(projective(multiply(a,b))) for b in G] for a in G]
    powers=[]
    for i in range(n):
        t=[0]
        while P[t[-1]][i]:
            t.append(P[t[-1]][i])
        powers.append(t)
    m=1
    sub=set()
    for i,j in combinations(range(n),2):
        if P[i][j]!=P[j][i]:
            continue
        c=(multiply(G[i],G[j])[0][1]-multiply(G[j],G[i])[0][1])%8
        if not c:
            continue
        order=8//(c&-c)
        if order>m:
            sub.clear()
            m=order
        if order==m:
            sub.add(frozenset(P[x][y] for x in powers[i] for y in powers[j]))
    if m==1:
        return None
    K=Counter((len(k),max(len(powers[i]) for i in k)) for k in sub)
    assert set(K)<=set(keys)
    s=tuple(K[k] for k in keys)
    return (n,code,m,*s,total(n,m,s))

def oxford(path):
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()=="9681ede0a604090a136802a14d7b8700a8ac290a337b98030322f2746d86c39c"
    block=data.decode().split('Num -> 7861,')[1].split('Num -> 7862,')[0]
    rows=re.findall(r'\{\{(\d+),\s*(\d+)\},\s*"[^"]+",(.*?)H11',block,flags=re.S)
    assert len(rows)==45
    result=Counter(compute(int(n),int(code),literal) for n,code,literal in rows)
    assert result.pop(None)==7 and result=={r[:-1]:r[-1] for r in table}
    print("Verified all 45 monomial representations, subgroup counts and 38 lengths.")

if __name__=="__main__":
    mins=elementary_checks()
    dist=Counter()
    for n,code,m,*s,t,r in table:
        assert t==total(n,m,s)
        dist[t]+=r
    assert dist=={4:2,8:15,16:7,24:14}
    print("Five lift types, genus and surface bounds and all primitive multiplicities passed.")
    if sys.argv[1:]==["--gap"]:
        gap(mins)
    elif len(sys.argv)==3 and sys.argv[1]=="--oxford":
        oxford(sys.argv[2])
    else:
        assert not sys.argv[1:]

"""Combine the minimal and classical bounds. Read the output of joint.cpp."""
from collections import defaultdict
from fractions import Fraction as Q
import sys

from energy import cuts, graph, names, threshold
from unpaired import base, cut, factors, pack, unitary, orthogonal

rewards={20:11,40:28,52:52,60:78,70:133,80:248}


def items():
    return [(10*v//(d+1),v) for _,_,v,d,_ in factors()]


def scores(source):
    # Keyed by absence of vertical E and by the largest three labels.
    records=defaultdict(list)
    count=0
    for line in source:
        noE,a,x,z,*p=map(int,line.split())
        count+=1
        if x<=0 and z<=0:
            records[noE,tuple(p)].append((Q(a,100),Q(z,100)))
    assert count==7*76 and len(records)==2*76
    return records


def allocations():
    """Round classical placement labels down but keep the f costs in tenths."""
    options=[(p,p,v,int(p>40)) for p,v in rewards.items()]
    for k,v in items():
        if k<=80:
            options.append((k,max((p for p in rewards if p<=k),default=0),v,0))
    table=[{} for _ in range(201)]
    table[0][(),0]=0
    for used,state in enumerate(table):
        for (p,m),w in state.items():
            for c,label,v,high in options:
                if used+c>200 or m+high>2:
                    continue
                q=tuple(sorted(p+(label,),reverse=True)[:3]) if label else p
                dest=table[used+c]
                key=(q,m+high)
                dest[key]=max(dest.get(key,0),v+w)
    out={}
    for state in table:
        for key,w in state.items():
            out[key]=max(out.get(key,0),w)
    assert len(out)==184 and max(out.values())==524
    return out


def classical_sites(z,p,m):
    # m counts prices above 40 from the minimal sector.
    if m>=2 and z[0]!="C":
        return False
    if m==1 and z[0] not in "AC" and z!="L0":
        return False
    if m and p in ((80,),(80,80)):
        # At least one actual E8. Its U cannot have charged neighbors.
        if z in ("C0","L0") or (m==2 and z=="C1"):
            return False
    return True


def joint(records):
    plans=allocations()
    shapes=list(names(51))
    assert min(cuts(z)[1]-graph(z).n*cuts(z)[0] for z in shapes)>0
    for noE in (0,1):
        gaps=[]
        for (p,m),w in plans.items():
            for z in shapes:
                if not classical_sites(z,p,m):
                    continue
                V=min(w,284) if m and z[0]!="C" else w
                beta,c,_=cuts(z)
                n=graph(z).n
                extra=18 if z=="C1" and p==(80,) and m==1 else 0
                best=max((min(beta,a)*(min(460,468-n)-1)
                          +c+beta+extra-244-Z-V,a) for a,Z in records[noE,p])
                assert best[0]>0,(p,m,w,z,best)
                gaps.append((*best,p,m,z))
        print("No vertical E" if noE else "Vertical E",
              len(gaps),"comparisons. Minimum gap, rate, labels, large count, tree:",*min(gaps))


def high_prices():
    # A single U of multiplicity two. Enforce the level-two cost
    # of the large price, and ignore restrictions on smaller companions.
    mild=[(k,v) for k,v in rewards.items() if k<=40]
    for k,actual in [(52,94),(60,111),(70,133),(80,155)]:
        assert rewards[k]+pack(200-actual,items()+mild)<=284
    # When every classical support has shape C, no vertical minimal
    # supports, and at least one high price.
    other=[(k,v) for k,v in rewards.items() if k!=80]
    for k,v in other:
        if k>40:
            assert v+pack(200-k,items()+other)<=458
    small=[(10*v//(d+1),v) for g,q,v,d,_ in factors() if g!="S" or q<23]
    assert 248+pack(120,small+other)==482
    for j in (23,24):
        assert 5*j<=120 and 10*(j-1)>120
        assert 248+j*(j-1)//2+pack(120-5*j,items()+other)<=524
    for z in names(68):
        if z[0]!="C":
            continue
        assert base(z)>482
        assert base(z)+cut(z,{0},Q(23,2))>524
    assert 496+pack(40,items()+mild)==524
    for n in range(4,52):
        k=n-3
        inverse_sum=Q(k*(k+1)*(k+2),12)
        assert 29*n+min(460,468-n)**2/(2*inverse_sum)>244+524


def mild_prices():
    # At least one price 20 or 40. No price above 40.
    low=[(20,11),(40,28)]
    shapes=list(names(68))
    de_items=[(4,11),(8,28)]
    for kind,q,v,d,x in factors():
        c=Q(v,d+1)
        y=min(x,c) if c<=4 else x
        if kind!="S" or q<24:
            de_items.append((int(2*y),v))
    for J in [0]+list(range(24,29)):
        V=J*(J-1)//2+pack(32-J,de_items)
        assert min(t for z in shapes if z[0] in "DE" and
                   (t:=threshold(z,J)) is not None)>V

    assert pack(200,low)<=287
    profile={}
    for g,q,v,d,_ in factors():
        rest=[(10*w//(h+1),w) for _,_,w,h,_ in factors() if w<=v]+low
        for cost,credit in low:
            for level in (1,2):
                cap=200-cost-10*level*v//(d+level)
                if cap<0:
                    continue
                V=credit+v+pack(cap,rest)
                if V>287:
                    assert level==1 and g in ("A","S")
                    profile[g,q]=max(profile.get((g,q),0),V)
    assert set(profile)==({("S",q) for q in range(18,37)} |
                          {("A",q) for q in (17,18,19)})
    for (g,q),V in profile.items():
        if g=="A":
            assert V-q*(q-1)//2<=287 and V-2*q*q<=287
            unitary(shapes,q,V)
        else:
            orthogonal(shapes,q,V,other_cap=11)


if __name__=="__main__":
    high_prices()
    mild_prices()
    joint(scores(sys.stdin))
    print("All joint rank checks passed.")

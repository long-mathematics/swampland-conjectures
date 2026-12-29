"""Exact local discharging for negative.md. Python 3.10+, standard library.

In the hypermultiplet lists p and z are labelled by defining dimension.
In the Sp tests k is the rank. All costs here are in anomaly units.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement as multisets, product
from math import prod

if not __debug__:
    raise RuntimeError("enable assertions")


# Simple representations that can occur at arity >= 3. Use the smallest
# physical block (half for a pseudoreal tensor product, one otherwise).
simple = {f"z{n}":(n,2*n,n==2) for n in range(2,11)}
simple.update({f"p{n}":(n,n+8,True) for n in range(2,11,2)})
simple.update({f"a{n}":(n,n+8+(n in (3,6)),False) for n in range(3,11)})

# Per occurrence, additional costs beyond half of every participating
# representation. Last entry is the amount paid by the horizontal budget.
extra = {}
def rule(names, *costs, external=0):
    row=tuple(names.split())
    assert len(row)==len(costs) and row not in extra
    extra[row]=(costs,Q(external))


rule("z2 z2 z2", Q(1,2),Q(1,2),Q(1,2), external=Q(1,2))
rule("z2 z2 p2", Q(1,2),Q(1,2),1)
rule("z2 z2 p4", 1,1,0, external=2)
rule("z2 p2 p2", 0,1,1)
rule("z2 p2 p4", 1,3,0)
rule("z3 z3 p2", 1,1,7)
rule("z3 p2 a3", 1,7,1)
for n in (3,4,5):
    rule(f"z{n} p2 p2", 0,n,n)
    rule(f"p2 p2 a{n}", n,n,0)
rule("p2 p2 p2", Q(2,3),Q(2,3),Q(2,3))
for n in (4,6,8,10):
    rule(f"p2 p2 p{n}", n//2,n//2,0)
rule("p2 p4 p4", 4,2,2)
rule("p2 a3 a3", 5,2,2)
rule("p4 p4 p4", Q(16,3),Q(16,3),Q(16,3))
rule("p4 p4 p6", 12,12,0)
rule("p4 a3 a3", 0,9,9)
rule("a3 a3 a3", Q(9,2),Q(9,2),Q(9,2))
rule("a3 a3 a4", 9,9,0)
rule("p2 p2 p2 p2", 4,4,4,4)
rule("p2 p2 p2 p2 p2", *([Q(24,5)]*5))


def many():
    items=defaultdict(set)
    seen=set()
    # It suffices to enumerate dimensions 2..10 and arities 3..5.
    for r in range(3,6):
        for row in multisets(simple,r):
            dims,slots,pseudo=zip(*(simple[x] for x in row))
            h=Q(prod(dims),2 if r%2 and all(pseudo) else 1)
            if any(h>n*L for n,L in zip(dims,slots)):
                continue
            costs,outside=extra[row]
            assert sum(costs)+outside==h*Q(r-2,2)
            seen.add(row)
            for x,n,c in zip(row,dims,costs):
                if c:
                    items[x].add((h/n,Q(c),"many"))
    assert seen==set(extra)
    print("All",len(seen),"minimal blocks with at least three factors.")
    return items


# R: ordinary dimension, representation dimension, available copies, b.
# The fifth field is the extra per Sp rank assigned by the Sp side.
# Allow an edge paying half the representation to a positive SU factor
# plus 3 per defining slot, or to Sp with the indicated extra.
def spin(n):
    return 2**((n-1)//2)


def reps(n,b):
    if n==0:  # G2
        return [(7,10-3*b,{3:Q(5,2)}.get(b,0))]
    if n==8:
        return [(8,4-b,{2:1,3:3}.get(b,0))]*3
    v={(7,2):Q(3,2),(13,2):Q(1,14),(9,3):Q(5,2),
       (10,3):2,(11,3):Q(9,4),(12,3):Q(12,5)}.get((n,b),0)
    lines=[(n,n-4-b,v)]
    if n in (7,9):
        s={(7,2):Q(1,2),(7,3):3,(9,2):Q(13,4),(9,3):6}.get((n,b),0)
        lines.append((spin(n),16*(4-b)//spin(n),s))
    # Spinors at n>=10 cannot be shared, so they need no line.
    return lines


def rate(n,b,d,k,a):
    if n==7 and d==8:
        if b==2 and k==4:
            return 0
        if b==3 and k==2:
            return Q(5,2)
    return Q(a)


def deltar(n,b):
    if n==0:
        return 7*(10-3*b)-14
    return n*(n-4-b)+16*(4-b)-n*(n-1)//2


def line_costs(n,b,d,L,a,items):
    # Each item uses an integer number of copies on this R row.
    # Keep the largest debit for each count of Z(2) arms at b=3.
    options=[]
    for k in range(1,L+1):
        if 2*(2*k+8)<d:
            continue
        charge=k*rate(n,b,d,k,a)
        options.append((k,k*Q(d,2)-charge,0))
        # Zero extras need no reservation.
        if charge:
            tag=f"R{n}/{b}/{d}"
            items[f"p{2*k}"].add((Q(d,2),charge,tag))
    # The only Z half partner is the doublet. It has no other contact.
    if d<=8:
        charge=1+Q(8-d,2)
        options.append((1,Q(d,2)-charge,int(b==3)))
        items["z2"].add((4,Q(1),"R"))
    for q in range(2,L+1):
        if 2*q>=d:
            # The whole one-unit Z excess is available.
            assert b<3 and 2*q-d<=1
            options.append((q,Q(q*d,2)-1,0))
            items[f"z{q}"].add((d,Q(1),"R"))
        if q>=3 and q+8+(q in (3,6))>=d:
            options.append((q,Q(q*d,2)-3*q,0))
            items[f"a{q}"].add((d,Q(3*q),"R"))
    val={(0,0):Q(0)}
    for used in range(L+1):
        for (u,arms),cost in list(val.items()):
            if u!=used:
                continue
            for size,x,z in options:
                if u+size<=L:
                    t=u+size,arms+z
                    val[t]=max(val.get(t,-10000),cost+x)
    return [(e,x) for (_,e),x in val.items()]


def check_r(items):
    count=0
    for b in (1,2,3):
        for n in [0]+list(range(7,14 if b==2 else 13)):
            if b==1:
                H=7*7 if n==0 else n*(n-5)+48
                assert 2*deltar(n,b)>=H
                continue
            lines=[line_costs(n,b,d,L,a,items) for d,L,a in reps(n,b) if L]
            worst={}
            for pack in product(*lines):
                arms=sum(t[0] for t in pack)
                cost=sum(t[1] for t in pack)
                worst[arms]=max(worst.get(arms,-1),cost)
            for arms,cost in worst.items():
                allowance=(8,9,11,13)[arms] if b==3 else 0
                assert cost<=deltar(n,b)+allowance,(b,n,arms,cost)
                count+=1
    print("All",count,"G2 and spinor-row checks indexed by arm count.")


def all_packs(cap, options):
    # Include repeated items, in fixed order. Stop exactly at capacity.
    options=sorted(set(options))
    def descend(left,start,current):
        yield tuple(current)
        for i in range(start,len(options)):
            size=options[i][0]
            if size>left:
                break
            current.append(options[i])
            yield from descend(left-size,i,current)
            current.pop()
    yield from descend(cap,0,[])


def check_positive(items):
    # Half of the alternating 6 with an Sp(1), and F4 at b=2.
    items["p2"].add((3,Q(2),"alt"))
    items["p6"].add((13,Q(13),"F4"))
    items["z2"].add((4,Q(1),"alt"))
    total=0
    for q in range(2,11):
        for kind in ["z","a"]:
            if kind=="a" and q==2:
                continue
            name=f"{kind}{q}"
            _,L,_=simple[name]
            if kind=="z":
                cap=Q(1)
            else:
                cap={3:10,6:20}.get(q,Q(7*q,2)+1)-(q==4)
            for pack in all_packs(L,items[name]):
                assert sum(t[1] for t in pack)<=cap,(name,pack)
                total+=1
    print("Positive unitary packs",total)

    seen=set()
    for k in range(1,9):
        # k>=8 has only the ordinary SO option with nonzero extra.
        x=f"p{2*k}"
        opts=items[x]
        opts.add((Q(k+8,2),Q(7*k,2),"S"))
        if k==1:
            # At a sixteen-dimensional S the other endpoint can send
            # one more half-unit to cover the rank-seven exception.
            opts.add((8,Q(4),"S16"))
        L=2*k+8
        for pack in all_packs(L,opts):
            # P at a cut end: no outside S edge survives.
            if k<=3 and not any(t[2].startswith("S") for t in pack):
                size=sum(t[0] for t in pack)
                cost=sum(t[1] for t in pack)
                if size<=k:
                    assert cost==0
                if k==1 and size<=4:
                    assert cost<=3
                if k==1 and size<=Q(5,2):
                    assert cost<=Q(5,2)
            paid=sum(t[1] for t in pack)
            if paid<=7*k:
                continue
            tags=tuple(sorted(t[2] for t in pack))
            seen.add((k,tags))
            left=L-sum(t[0] for t in pack)
            if k in (2,5):
                assert left==0 and paid-7*k==1
            elif k==7:
                assert left==Q(1,2) and paid-7*k==Q(1,2)
            else:
                assert k==8
    assert seen=={(2,("R7/3/8",)*3),(5,("R12/3/12",)*3),
                  (7,("R13/2/13","S","S")),(8,("S",)*3)}
    print("Sp exceptions",sorted(seen))



def check_heavy():
    triples=set()
    for k in range(1,9):
        options=[("S",k+8)]
        for n in [0]+list(range(7,13)):
            for d,L,_ in reps(n,3):
                if L>=k:
                    options.append((f"R{n}",d))
        for group in multisets(options,3):
            if sum(d for name,d in group)<=4*k+16:
                triples.add((k,tuple(name for name,d in group)))
    assert triples=={(2,("R7",)*3),(5,("R12",)*3),(8,("S",)*3)}
    # Higher k can only see S and the dimension bound excludes four.
    print("Three-neighbor current checks passed.")

if __name__=="__main__":
    items=many()
    check_r(items)
    check_positive(items)
    check_heavy()

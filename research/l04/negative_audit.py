"""Second local check of negative.md by charging the raw dimensions.

Use the higher-product payments from negative.py. Rebuild the two-factor
prices and the slots here, and optimize all links together on each row.
The separate proof removes full paths at heads and all ordinary Sp
junctions first. All costs below are multiplied by 420 for exact integers.
"""
from collections import defaultdict
from itertools import combinations_with_replacement
from math import prod
from fractions import Fraction as Q

from negative import extra

if not __debug__:
    raise RuntimeError("enable assertions")


factors={}
lines={}
choices=defaultdict(set)


def factor(name, delta, reps):
    factors[name]=delta
    lines[name]=[(name,index,d,twice,reality) for index,(d,twice,reality) in enumerate(reps)]


def prepare():
    for n in range(2,17):
        factor(f"z{n}",2*n*n-(n*n-1),[(n,4*n,"p" if n==2 else "c")])
        if n%2==0:
            factor(f"p{n}",n*(n+8)-n*(n+1)//2,[(n,2*n+16,"p")])
        if n>=3:
            # Optional shared 6 costs one, independent of defining slots.
            if n==3:
                factor("a3",28,[(3,24,"c")])
            else:
                factor(f"a{n}",n*(n+8)+n*(n-1)//2-(n*n-1),[(n,2*n+16,"c")])
    factor("a6x",65,[(6,30,"c")])
    for n in range(9,49):
        factor(f"s{n}",n*(n-8)-n*(n-1)//2+28,[(n,2*n-16,"r")])
    for b in (1,2,3):
        factor(f"r{b}00",(10-3*b)*7-14,[(7,2*(10-3*b),"r")])
        for n in range(7,14 if b==2 else 13):
            reps=[(n,2*(n-4-b),"r")]
            if n==8:
                reps*=3
            elif n in (7,9):
                d=8 if n==7 else 16
                reps.append((d,32*(4-b)//d,"r"))
            factor(f"r{b}{n:02}",n*(n-4-b)+16*(4-b)-n*(n-1)//2,reps)
    for b in (1,2):
        factor(f"f{b}",26*(5-b)-52,[(26,2*(5-b),"r")])


def add(row,used,paid,arms=0,heads=0,label="-"):
    assert used==int(used) and 420*paid==int(420*paid)
    choices[row].add((int(used),int(420*paid),arms,heads,label))


def supplement(name,d,q):
    # Additional payment on a link to Sp(q/2).
    k=q//2
    if name=="f2":
        return 13
    if not name.startswith("r"):
        return 0
    b,n=int(name[1]),int(name[2:])
    if b==1:
        return 0
    if b==2:
        if n==7:
            return Q(3,2) if d==7 else (0 if q==8 else Q(q,4))
        if n==8:
            return k
        if d==16:
            return Q(13*k,4)
        return Q(k,14) if n==13 else 0
    if n==0:
        return Q(5,2)
    if n==7:
        return 3 if q==2 else 5
    if n==8:
        return 3
    if n==9:
        return 6 if d==16 else Q(5*k,2)
    return {10:2,11:Q(9,4),12:Q(12,5)}[n]*k


def link(x,y):
    # Positive defining rows come last.
    if x[0][0] in "azp":
        x,y=y,x
    a,_,d,L,r=x
    b,_,q,M,s=y
    h=Q(d*q,2 if {r,s}=={"p","r"} else 1)
    if 2*h>d*L or 2*h>q*M:
        return
    fb=h/2
    arms=heads=0
    if a[0]=="s":
        # Full head links cut earlier. One residual edge to Sp.
        if b[0]!="p":
            return
        fb+=Q(7*q,4)
        # Correct the single possible apparent half-unit deficit.
        if d==16:
            fb+=Q((q==2)-(q==14),2)
        heads=1
    if a[0] in "rf":
        if b[0]=="p":
            fb+=supplement(a,d,q)
        elif a.startswith(("r2","r3")):
            if b[0]=="a":
                fb+=3*q
            if b[0]=="z":
                fb+=1+Q(d==7 and q==2,2)
                arms=int(a[1]=="3")
    add(x,2*h/d,h-fb,arms=arms,label=b)
    add(y,2*h/q,fb,heads=heads,label=a)

def fill():
    prepare()
    all_rows=[line for x in lines.values() for line in x]
    for a,b in combinations_with_replacement(all_rows,2):
        link(a,b)
    factors["a4"]-=1
    for n in ("z2","p2"):
        add(lines[n][0],6,5,label="alt")
    for names,(fees,bonus) in extra.items():
        rows=[lines[t][0] for t in names]
        h=Q(prod(x[2] for x in rows),2 if all(x[4]=="p" for x in rows) and len(rows)%2 else 1)
        assert sum(fees)+bonus+h*len(rows)/2==h*(len(rows)-1)
        for row,f in zip(rows,fees):
            add(row,2*h/row[2],h/2+f,label="many")


def optimize(row):
    # Unbounded integer knapsack, including all zero-transfer links
    # and the exact SO dimensions. Permit repeated neighbors.
    cap=row[3]
    states={(0,0,0):(0,())}
    for used in range(cap):
        for (c,t,m),(cost,path) in list(states.items()):
            if c!=used:
                continue
            for s,y,h,n,name in choices[row]:
                if used+s>cap or m+n>2:
                    continue
                key=(used+s,t+h,m+n)
                if cost+y>states.get(key,(-1,()))[0]:
                    states[key]=(cost+y,path+(name,))
    best={}
    for (_,t,_),v in states.items():
        best[t]=max(best.get(t,(-1,())),v)
    return best


def check():
    fill()
    fails={}
    for name,base in factors.items():
        best={0:(0,())}
        for row in lines[name]:
            updated={}
            for x,(p,labels) in optimize(row).items():
                for y,(r,u) in best.items():
                    updated[x+y]=max(updated.get(x+y,(-1,())),(p+r,labels+u))
            best=updated
        for arms,(cost,path) in best.items():
            gap=cost-420*(base+((8,9,11,13)[arms] if name.startswith("r3") else 0))
            if gap>0:
                fails[name]=(gap,path)
    assert fails=={"p4":(420,("r307",)*3),"p10":(420,("r312",)*3)},fails
    print(len(factors),"row types. Only the two predicted trivalent unit losses.")


if __name__=="__main__":
    check()

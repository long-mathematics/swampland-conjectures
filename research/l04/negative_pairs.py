"""Check which nonclassical representations can occur on a two-factor link."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from collections import Counter
from typing import NamedTuple


class Rep(NamedTuple):
    kind: str
    dim: int
    slots: Q
    reality: str
    b: int


def rows():
    # Classical slots up to 14, the largest possible partner of any new
    # representation. Multiplicity-one special tensors are included too.
    for n in range(2,15):
        yield Rep("Z",n,2*n,"p" if n==2 else "c",2)
        if n%2==0:
            yield Rep("P",n,n+8,"p",1)
        if n>=3:
            yield Rep("A",n,n+8+(n==3),"c",1)
        if n>=4:
            yield Rep("alt",n*(n-1)//2,1,"r" if n==4 else "c",1)
        if n>=8:
            yield Rep("S",n,n-8,"r",4)
            yield Rep("H",n,n-8,"c",1)
            yield Rep("sym",n*(n+1)//2,1,"c",1)
    yield Rep("A",6,15,"c",1)
    yield Rep("20",20,Q(1,2),"p",1)
    for b in (1,2,3):
        yield Rep("R",7,10-3*b,"r",b)  # G2
        for n in range(7,14 if b==2 else 13):
            yield Rep("R",n,n-4-b,"r",b)
            d=2**((n-1)//2)
            m=Q(16*(4-b),d)
            if n==8:
                m/=2  # half the total in each chirality
            # At 10 and 12 use an upper bound per chirality.
            yield Rep("spin",d,m,"r" if n<=9 else "c" if n==10 else "p",b)
    for b in range(1,6):
        yield Rep("F",26,5-b,"r",b)
    for b in range(1,7):
        yield Rep("E6",27,6-b,"c",b)
    for b in range(1,9):
        yield Rep("E7",56,Q(8-b,2),"p",b)


def halves(a,b):
    return {a.reality,b.reality}=={"p","r"}


def check():
    reps=list(rows())
    cases=Counter()
    for a,b in combinations_with_replacement(reps,2):
        w=Q(1,2) if halves(a,b) else 1
        if w*b.dim>a.slots or w*a.dim>b.slots:
            continue
        if a.kind in ("P","Z","A","S","H") and b.kind in ("P","Z","A","S","H"):
            continue
        if a.kind in ("P","Z","A"):
            a,b=b,a
        if a.kind=="alt":
            assert a.dim==6 and b.kind in ("P","Z") and b.dim==2 and w==Q(1,2)
        elif a.kind=="F":
            assert a.b<=2 and b.kind=="P" and b.dim in (6,8) and w==Q(1,2)
        else:
            assert a.kind in ("R","spin")
            if a.kind=="spin":
                assert a.dim in (8,16) and a.reality=="r"
            if b.kind=="R":
                assert a.b==b.b==1 and a.dim==b.dim==7
            else:
                assert b.kind in ("P","Z","A")
            if a.b==3 and b.kind=="Z":
                assert a.dim in (7,8) and b.dim==2 and w==Q(1,2)
        cases[a.kind,b.kind]+=1
    print("Allowed exceptional pair types checked",sum(cases.values()))
    # Every new slot count is <=7. In a 3-factor block two other
    # dimensions must multiply to <=14. It suffices to check reps
    # of dim <=7 on these two factors. Additional factors can also
    # be ruled out directly, even allowing the most favorable reality.
    old={"Z","P","A","H","S"}
    small=[a for a in reps if a.dim<=7]
    for a in reps:
        if a.kind in old:
            continue
        for b,c in product(small, repeat=2):
            weight=Q(1,2) if ("c" not in (a.reality,b.reality,c.reality)
                    and sum(t.reality=="p" for t in (a,b,c))%2) else 1
            assert a.slots<weight*b.dim*c.dim or b.slots<weight*a.dim*c.dim or c.slots<weight*a.dim*b.dim
            # For arity >=4 drop all but one more factor of dimension 2.
            assert a.slots<b.dim*c.dim or b.slots<a.dim*c.dim or c.slots<a.dim*b.dim


if __name__=="__main__":
    check()

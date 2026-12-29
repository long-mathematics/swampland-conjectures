"""Independent local arithmetic checks for classical.md. Requires Python 3.10+."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def cost(kind, n, ell):
    if kind=="SO":
        return Q(ell*n*(n-1),2*(n-2+ell))
    return Q(ell*(n*n-1),n+ell)


def positive(q):
    # kind, unshared fundamental slots, isolated Delta
    if q%2==0:
        yield "Sp", q+8, (q+8)*q-q*(q+1)//2
    if q>=4:
        yield "SUa", q+8, (q+8)*q+q*(q-1)//2-(q*q-1)
    if q==3:
        yield "SU3",12,12*3-8
    if q==6:
        yield "SU6",15,15*6+10-35


def parts(limit, start=1):
    yield ()
    for a in range(start,limit+1):
        for tail in parts(limit-a, a):
            yield (a,)+tail


def full_head(kind,n):
    if kind=="SO":
        return n*(n-8)-n*(n-1)//2
    return n*(n-8)+n*(n+1)//2-(n*n-1)


def contacts(n,m):
    # All P choices on the full path, including no P.
    if m:
        yield "-",0,0
    last = m or n
    remaining = 2*m-n if m else n-8
    for q in range(2,remaining+1):
        for name,L,delta in positive(q):
            if L>=last:
                assert L-last<=1
                if m:
                    assert remaining-q<=1
                yield name,q,delta


def levels(kind,n,m):
    if not m:
        yield (1,0)
        if kind=="SO":
            yield (0,0)
        return
    # Minimum horizontal levels according to the double edge or hat-1.
    for a,b in [(1,1),(1 if kind!="SO" else 2,0),(0,2)]:
        if not a and kind!="SO":
            continue
        if cost(kind,n,a)+cost("SU",m,b)<=20:
            yield a,b


def check():
    cases = Counter()
    pay = Counter()
    for kind in ["SO","hat"]:
        for n in range(8,51):  # oversized box, analytical confinement in the note
            for m in (0,*range(2,n-7)):
                if m and 2*m<n:
                    continue
                for a,b in levels(kind,n,m):
                    if m:
                        assert n<=22 and 8<=m<=13
                        assert (2*m-n)*2<m
                        if kind=="hat":
                            assert (a,b)==(1,0)
                        if a*b:
                            assert cost(kind,n,a)>=4 and cost("SU",m,b)>=4
                        elif a:
                            assert cost(kind,n,a)>=6 and cost("SU",m,1)>=7
                        else:
                            assert cost("SU",m,b)>=4 and cost("SO",n,1)>=8
                    elif kind=="hat":
                        assert cost(kind,n,1)>=4
                    for name,q,D in contacts(n,m):
                        remaining = n-8-(m or q)
                        assert remaining>=0
                        if m and not q:
                            assert n-m<=m
                            # Even with one extra slot per P there is no pair.
                            assert 2*(max(2,m-9))>2*m-n
                        if name!="-":
                            assert n-(m or q) in (8,9)
                        T = full_head(kind,n)
                        if m:
                            T += 2*m*m-(m*m-1)-m*n
                        T += D-(m or n)*q
                        for ks in parts(remaining if kind=="SO" else 0):
                            if any(4*k+16<n for k in ks):
                                continue
                            for k in ks:
                                # Infeasible to have another SO neighbour.
                                assert 4*k+16 < n+k+8
                            if q and m:
                                assert not ks
                            # Half-links left in other components receive
                            # a guaranteed contribution from the rest.
                            A = 2*T+(14-n)*sum(ks)
                            target = (55 if m else 28)-(kind=="hat")
                            assert A>=-2*target, (kind,n,m,name,q,ks)
                            cases[kind,bool(m)] += 1
                            if A==-2*target:
                                pay[kind,bool(m)] += 1
    assert set(cases)==set(pay)
    print("Local path checks",sum(cases.values()),"including",sum(pay.values()),"tight")


def residual(x,y,z,q,L,D,half,mp,mq,pq):
    # Sp ranks, SO defining sizes, SU(-2) sizes and SU(-1) data.
    # Only defining bifundamentals. mp, mq, pq count full products
    # between Sp and SU(-2), Sp and SU(-1), SU(-2) and SU(-1).
    P2=4*x+16-half*y-2*mp*z-2*mq*q
    R=y-8-half*x
    U=2*z-mp*2*x-pq*q
    V=L-mq*2*x-pq*z
    if min(P2,R,U,V)<0:
        return 0
    delta=x*(2*x+15)+full_head("SO",y)+z*z+1+D
    delta-=half*x*y+2*x*(mp*z+mq*q)+pq*z*q
    c=2*D-q*L
    assert c>=0
    assert 2*(delta+28)==(y-7)*R+x*P2+7*(2-half)*x+z*U+2+q*V+c
    assert delta>=-28
    return 1


check()
n_ok=0
for x,y,z,q in product((1,3,7),(9,11,15,17),range(2,9),range(3,9)):
    for name,L,D in positive(q):
        if name=="Sp":
            continue
        for a,b,c,d in product(range(2),range(3),range(2),range(3)):
            n_ok+=residual(x,y,z,q,L,D,a,b,c,d)
print("Additional mixed positive-sector tests",n_ok)

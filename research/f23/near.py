"""Whole neighborhoods of possible mixed projections."""
from periods import phi,periods,S
from flint import arb,acb,ctx
from math import comb


def centers():
    eta=acb(arb(3).sqrt(),1)/2
    return {11:8*eta,12:acb(10),13:6*arb(80).sqrt()*eta}


vectors={11:(349,224,189,160,125),12:(83,40,27,20,13),13:(681,512,393,288,169)}


def widen(z,jets,ode,r=0):
    N=18
    h=arb('1e-30')
    rec=phi(z,h,N,ode)
    assert rec is not None
    output=[]
    for row in jets:
        b=[v*h**j for j,v in enumerate(row)]
        for items in rec:
            k=len(b)
            b.append(sum(c*b[k-i] for i,c in enumerate(items,1) if k>=i))
        assert len(b)==N+1
        m=sum(abs(b[j])/2**(N-j) for j in range(N-5,N+1))
        assert r in (0,2)
        tail=sum(abs(b[j])*comb(j,r) for j in range(r+1,N+1))
        tail+=m*(N+2)**2
        e=arb(0,(tail/h**r).abs_upper())
        output.append(row[r]+acb(e,e))
    return output


def unique():
    ctx.prec=832
    for j,m in centers().items():
        p=vectors[j]
        jets=periods(j)
        for r in (0,1):
            val=sum(a*t[r] for a,t in zip(p,jets))
            assert abs(val)<arb("1e-60")
        t=widen(m,jets,S,2)
        u=sum(a*b for a,b in zip(t,p))
        assert abs(u)>arb("0.001") and abs(u)<1
        print(j,'half second derivative',u.str(20))
        if j==12:
            s=[p[0],0,p[4],p[3],p[2],p[1]]
            k=sum(a*b for a,b in zip(p,[2,-6,15,-20,15]))
            assert all(x+y==40+(k if j==0 else 0) for j,(x,y) in enumerate(zip(s,p+(0,))))
        else:
            b=p+(0,)
            assert all(x+y==p[0] for x,y in zip(b,reversed(b)))

def check():
    from blocks import run
    unique()
    run(neighborhood=True)


if __name__=='__main__':
    check()

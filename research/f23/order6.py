"""Period exclusions for order-six pairs over both surviving disks."""
from math import factorial, gcd
from flint import fmpz_mat, acb, arb, ctx
from blocks import short_relations, ode, transport
from near import centers, widen
from lifts import (CHARS, alphas, canonical, code, line, mul, phase, polynomial,
                   scale, trace)


def tests(k,row,zt,N=260):
    d=len(alphas(k))
    A=[]
    for sign in (1,-1):
        for b,r in alphas(scale(k,sign)):
            if sum(r)!=12:continue
            a=[]
            for v in range(6):
                x=arb((-1)**v)/factorial(v)
                for u in r:x*=(arb(6-u-v)/6).rgamma()
                a.append(x)
            jets=[[a[v]*zt**(j*(v+b)) for v in range(6)] for j in range(d)]
            z=acb(0)
            path=[acb(4,2),acb(7,2),acb(10)] if row==12 else [centers()[13]]
            for w in path:
                jets=transport(z,w,jets,N,coeff=ode(r))
                z=w
            p=widen(z,jets,ode(r))
            V=p+[x*zt**sign for x in p]
            A.extend([[x.real for x in V],[x.imag for x in V]])
    return A


def gram(k):
    h=polynomial(k)
    d=len(alphas(k))
    return fmpz_mat([[trace(phase(h[(j%d)-(i%d)],i//d-j//d))
                      for j in range(2*d)] for i in range(2*d)])


def run(row):
    ctx.prec=780
    zt=acb(1,arb(3).sqrt())/2
    tags=[]
    for k in sorted(set(map(canonical,CHARS))):
        if k>canonical(scale(k,-1)) or gcd(6,*k)>1:continue
        if all(sum(r)==18 for _,r in alphas(k)):continue
        H=gram(k)
        A=tests(k,row,zt)
        tags.append(code(k))
        out=short_relations(H,A,10**6,10**22)
        print('row',row,code(k),'possible rows',out,flush=True)
        if (row,code(k))==(12,'001122'):
            y=line('001122',12)
            assert len(out)==2
            for x in out:
                # Every retained vector must be an Eisenstein multiple.
                assert x[0]%13==x[3]%13==0
                assert list(zip(x[:3],x[3:]))==[mul((x[0]//13,x[3]//13),a) for a in y]
        else:
            assert not out
    assert tags==['000015','000114','000123','001122']


if __name__=='__main__':
    for j in (12,13):run(j)

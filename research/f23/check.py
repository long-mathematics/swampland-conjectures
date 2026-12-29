"""Witnesses for the rank-five Frobenius sieve, and optional direct checks."""
import subprocess
import sys
from itertools import product
from math import gcd
from trace import Q, counts, frobenius, factors, reduce_mod, rows, sieve_row


def tiny():
    # Completely direct count over prime fields, including both special
    # residue classes. Recover the sixth coordinate from the sum.
    for p in [5,7,11,13]:
        tally = [0]*p
        for y in product(range(1,p),repeat=5):
            u=6-sum(y)
            for t in y:
                u=u*t%p
            tally[u]+=1
        for u,t in counts(p,1).items():
            assert t+((p-1)**5+1)//p == tally[u]


def signs():
    checked=0
    zeros=0
    for p in [5,7,11,13,17,19,23,29,31]:
        for a in range(1,p):
            if (a-6**6)%p==0:
                continue
            u=Q(6**6,a)
            tr,e,D=frobenius(p,u)
            if e is None:
                zeros+=1
                continue
            checked+=1
            assert e%p == pow(1-reduce_mod(u,p),(p-1)//2,p)
            f,g=factors(p,a)
            assert D*p**8 == f*g
    print("Newton sign checks:",checked,"vanishing c2:",zeros)


def cases():
    # Two (or more) separate prime tests for each parameter.
    for r,ps,c in [(11,[7,23,31],193),(12,[17,31,59],19),(13,[13,29,31],129)]:
        u=rows[r]
        a=int(6**6/u)
        assert u*a==6**6
        D=0
        witnesses=[]
        for p in ps:
            f,g=factors(p,a)
            h=sieve_row(p)[a%p]
            assert h==c
            eps=1 if pow(1-reduce_mod(u,p),(p-1)//2,p)==1 else -1
            val=g if eps==1 else f
            witnesses.append((p,val))
            D=gcd(D,val)
        # For any prime l the denominator divides the gcd with
        # the witness at p=l omitted. Check the l-part explicitly.
        for p,_ in witnesses:
            d=gcd(*(v for q,v in witnesses if q!=p))
            assert (d//D)%p != 0
        print(r,a,c,witnesses,"denominator divides",D)
        assert D=={11:1737,12:684,13:1075}[r]


def direct(exe):
    items=[]
    for r,p in [(11,7),(12,17),(13,13)]:
        u=reduce_mod(rows[r],p)
        items.extend((p,n,u) for n in (1,2,3))
    for p in (5,7,11,13,17,19,23,29,31):
        for u in range(2,p):
            items.extend((p,n,u) for n in (1,2))
    inputs=''.join(f'{p} {n} {u}\n' for p,n,u in items)
    out=subprocess.run([exe],input=inputs,text=True,check=True,
                       stdout=subprocess.PIPE).stdout.splitlines()
    assert len(out)==len(items)
    for key,result in zip(items,out):
        p,n,u,t=map(int,result.split())
        assert key==(p,n,u) and t==counts(p,n)[u]
    print("Cross-checked",len(set(items)),"distinct traces with direct triples")


if __name__ == "__main__":
    tiny()
    signs()
    cases()
    if len(sys.argv)>1:
        direct(sys.argv[1])

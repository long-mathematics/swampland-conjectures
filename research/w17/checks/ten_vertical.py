"""Free groups, descended degrees and translation tests for type (1,10)."""
from itertools import product
from math import gcd, lcm

G=set(product(range(5),range(10)))
five={(a,b) for a,b in G if b%2==0}


def scale(n,x):
    return n*x[0]%5,n*x[1]%10


def order(x):
    return lcm(5//gcd(5,x[0]),10//gcd(10,x[1]))


def subgroups():
    ks={frozenset(scale(n,x) for n in range(5)) for x in five}
    ks.add(frozenset(five))
    assert len(ks)==8
    assert sum(len(K)==5 for K in ks)==6
    for x in G-five:
        assert (0,5) in {scale(n,x) for n in range(10)}
    for K in ks:
        d=next(i for i in range(1,6)
               if all(i*2*(a*v-b*u)%10==0 for (a,b),(u,v) in product(K,repeat=2)))
        assert d==(5 if len(K)==25 else 1)
        e=5*d//len(K)
        assert e*len(K)==5*d and e==(5 if len(K)==1 else 1)
        assert 35*d==7*e*len(K)


def common_loop(x,conic):
    # In coordinates (2a,b) modulo 10. On the quintic remove the 2-part.
    a,b=x
    if conic:
        b=(b+5*(b%2))%10
    r=order((a,b))
    u,v=next((i,j) for i,j in product(range(10),repeat=2)
             if 10//gcd(10,i*b-j*2*a)==r)
    return r,(u*b-v*2*a)%10


def vanish():
    counts={}
    for g,alpha in product(G,(0,5)):
        x=(g[0],(g[1]+alpha)%10)
        r=order(x)
        counts[r]=counts.get(r,0)+1
        assert (order(g)%5==0)==(r%5==0)
        for e,q in [(10,1),(5,2)]:
            t,z=common_loop(x,q==2)
            assert t==(gcd(r,5) if q==2 else r)
            for j in range(-10,11):
                for k in range(-20,21):
                    m=e*j+q*k
                    if q==2 and min(j,k)<0:
                        continue
                    if r%5==0 and m%5:
                        assert (k*z)%5
                        # A separate orientation sign cannot cancel the flat loop.
                        assert all((k*z+b)%10 for b in (0,5))
                    if r==2 and m in (1,3):
                        assert e==10 and (k*z)%10==5
                    if r==2 and m%2 and e==10:
                        assert (k*z)%10==5
        for m in range(1,201):
            assert (35*m)%5==0
            if m%r==0:
                assert (common_loop(x,False)[1]*m)%10==0
    assert counts=={1:2,2:2,5:48,10:48}


subgroups()
vanish()
print("Seven free nontrivial quotients, both signs, 50 translations, conic and line tests verified")

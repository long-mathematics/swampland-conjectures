"""Every translation subgroup, its enlarged plane and the two support tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

G=list(product(range(8),repeat=2))
def span(u,v):
    return frozenset(((a*u[0]+b*v[0])%8,(a*u[1]+b*v[1])%8)
                     for a,b in G)


def residual(K):
    # A lattice in Z^2 containing 8Z^2. Compute its basis directly.
    a=min(i for i in range(1,9) if (i%8,0) in K)
    c,b=min((j,i) for j in range(1,9) for i in range(a) if (i,j%8) in K)
    assert a*c*len(K)==64
    def coords(x,y):
        return (F(c*x-b*y,a*c)%1,F(y,c)%1)
    result={coords(x,y) for x,y in G}
    assert len(result)==a*c
    assert {v for v in G if coords(*v)==(0,0)}==K
    return result


def order(u):
    return lcm(*(x.denominator for x in u))


def check_loop(e,r):
    q=gcd(r,e)
    # The possible readings in units of a primitive r-th turn for fixed m.
    # Exhaust both equations mod 8, including terms with signed coefficients.
    for m in range(1,17):
        scroll={(m-e*j)%r for j in range(-8,8)}
        smooth={u%r for u,v in G if (u+e*v-m)%8==0}
        assert smooth==scroll
        assert (0 in smooth)==(m%q==0)
        assert (m%q==0)==(m%e==0 or m%r==0)
        assert (m%q==0) or all(a!=0 for a in scroll)


def main():
    groups={span(v,w) for v,w in product(G,repeat=2)}
    assert Counter(map(len,groups))=={1:1,2:3,4:7,8:15,16:7,32:3,64:1}
    pairs=set()
    cases=0
    for K in groups:
        s=len(K)
        d=max(1,s//8)
        e=8*d//s
        assert 8*d==s*e and min(d,e)==1
        assert 32*d==4*e*s
        R=residual(K)
        signs={x for x in R if order(x)<=2}
        for alpha in signs:
            indices=set()
            for g in R:
                u=tuple((x+y)%1 for x,y in zip(g,alpha))
                r=order(u)
                assert u in R and 8%r==0
                if order(g)>=4:
                    assert r==order(g)
                assert order(tuple((x-y)%1 for x,y in zip(g,alpha)))==r
                assert any((a*u[1]-b*u[0]).denominator==r
                           for a,b in [(1,0),(0,1)])
                indices.add(gcd(e,r))
                assert 4*e%gcd(e,r)==0
                if e>1:
                    pairs.add((e,r))
                cases+=1
            assert max(indices)==e
    for e,r in pairs:
        check_loop(e,r)
    # Order-eight cyclic quotient at degree four.
    assert (F(4,8)%1)==F(1,2) and gcd(1,8)==1
    print(len(groups),"quotients,",cases,"background/sign pairs,",
          len(pairs),"nontrivial double-curve degree/order pairs passed.")


if __name__=="__main__":
    main()

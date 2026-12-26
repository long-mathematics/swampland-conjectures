"""Exact finite subclaims of W17-INDICES.md. Standard library only."""
from fractions import Fraction as F
from itertools import product
from check_w24 import S, dot

def check_hexagon():
    # Coordinates in 1, omega. Consecutive unit directions.
    units = [(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
    def scale(u,v,d):
        return tuple(F(x+y,d) for x,y in zip(u,v))
    def plus(u,v):
        return tuple(x+y for x,y in zip(u,v))
    def q(v):
        x,y=v
        return x*x-x*y+y*y
    vertices = [scale(units[i-1],units[i],3) for i in range(6)]
    assert {q(v) for v in vertices} == {F(1,3)}
    def fits(u,b):
        return q(plus(u,b)) + q(b) <= 1
    broken = count = 0
    for i in range(6):
        ends = [vertices[i-1],vertices[i]]
        mid = scale(*ends,2)
        assert q(mid)==F(1,4)
        for r in (1,2):
            allowed=[u for u in units if sum(u)%3==r]
            broken += not any(all(fits(u,b) for b in ends) for u in allowed)
            for end in ends:
                assert any(fits(u,mid) and fits(u,end) for u in allowed)
                count+=1
    assert broken > 0
    print("Hexagon: passed",count,"half-edge tests. Whole-edge shortcut fails",broken,"times")

def check_maps():
    assert F(26,9)**3>24
    assert F(64,9)*F(27,8)==24
    assert (F(3,4)**3 * F(64,3) / F(3,4)**6) == F(64,9)**2
    for n,r,cap in [(2,1,2),(3,2,4)]:
        dims=[0]*(r+1)
        vec=list(product(range(3),repeat=r))
        for cols in product(vec,repeat=n):
            def value(coeff):
                return tuple(dot(coeff,v)%3 for v in zip(*cols))
            image={value(c) for c in product(range(3),repeat=n)}
            piv=[]
            for j,v in enumerate(cols):
                if not any(v): continue
                if not piv or v not in [cols[piv[0]],tuple(-x%3 for x in cols[piv[0]])]:
                    piv.append(j)
                if len(piv)==r: break
            k=len(piv)
            assert {value(c) for c in product(range(3),repeat=n)
                    if all(not a or j in piv for j,a in enumerate(c))}==image
            assert len(image)==3**k
            dims[k]+=1
            s=[F(2),F(4,3)] if n==2 else [F(26,9),F(2),F(4,3)]
            if k==r==1:
                j=piv[0]
                cost=s[j]+sum(s[:j])/3
            elif k<=1:
                cost=sum(x if j in piv else x/3 for j,x in enumerate(s))
            elif piv==[0,1]:
                cost=max(s[0],2*s[1])
            elif piv==[1,2]:
                cost=2*s[2]+s[0]/3
            else:
                assert piv==[0,2]
                cost=max(s[0],2*(s[2]+s[1]/3))
            assert cost<=cap
        print("All",3**(n*r),"column maps by rank:",dims)

def check_markings():
    for rows in [((1,-1)+(0,)*14,(0,0,1,1,2)+(0,)*11),S]:
        assert all(sum(x[j:j+8])%2==0 for x in rows for j in (0,8))
        for c in product(range(3),repeat=len(rows)):
            if any(c):
                assert any(dot(c,z)%3 for z in zip(*rows))
        assert all(dot(x,y)%6==0 for x in rows[1:] for y in rows)
        assert dot(rows[0],rows[0])%6==(2 if len(rows)==2 else 0)
        r=len(rows)-1
        N=3**(2*r)
        t=8*N*N+3
        assert F(4,9)/F(1,3*t)>8*N*N+2
        print("r =",r,"indices",3**r,N,"two sample t values:",t,F(1,3*t))

def run():
    check_hexagon()
    check_maps()
    check_markings()

if __name__=='__main__':
    run()

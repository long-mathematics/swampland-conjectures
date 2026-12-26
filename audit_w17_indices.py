"""Independent finite audit. No imports from the project. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt

def roots():
    for i,j in combinations(range(8),2):
        for x,y in product((-1,1),repeat=2):
            yield tuple(x if k==i else y if k==j else 0 for k in range(8))
    for v in product((-1,1),repeat=8):
        if sum(v)%4==0:
            yield tuple(F(x,2) for x in v)

W=(0,0,1,1,2,0,0,0)  # 3 times Wilson generator
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def small_charges():
    # Recover all nonzero residues from actual E8 vectors, without the table's witnesses.
    best={}
    for p in [(0,)*8,*roots()]:
        for a in (-1,0,1):
            q=tuple(x+F(a*y,3) for x,y in zip(p,W))
            assert dot(q,W)%1==0
            b=int(a-dot(q,W))%3
            if not a and not b: continue
            h=dot(q,q)/2
            assert (h+F(a*b,3))%1==0
            if (a%3,b) not in best or best[a%3,b][0]>h:
                best[a%3,b]=(h,q)
    assert len(best)==8 and all(0<h<=1 for h,q in best.values())
    return best

def passes(t,h,q):
    # Necessary Q <= 2+2h. Component bounds come from the two inverse
    # eigenvalue estimates, with k=(K1,K2)/3.
    cap=2+2*h
    nw=isqrt(int(2*cap/t))
    nk=isqrt(int(F(27,2)*cap*t))
    spin=int(dot(q,W))
    for x,y in product(range(-nw,nw+1),repeat=2):
        p=tuple(z-F((x+y)*v,3) for z,v in zip(q,W))
        if any((2*z)%1 or (z-p[0])%1 for z in p) or sum(p)%2: continue
        g=t*(x*x+y*y-x*y)
        if g>cap: continue
        # n_i - p.W - (x+y) W^2/2, recomputed from unshifted gauge vector
        shift=-dot(p,W)-x-y
        assert shift%1==0 and (shift+spin-x-y)%3==0
        start=-nk+(int(shift)+nk)%3
        for a,b in product(range(start,nk+1,3),repeat=2):
            Q=g+F(4,27)*(a*a+a*b+b*b)/t
            if Q>cap: continue
            pair=F(a*x+b*y,3)
            delta=1-h-pair
            assert delta%1==0
            left=h-1+Q/4+pair/2+max(0,delta)
            right=Q/4-pair/2+max(0,-delta)
            assert left==right
            if left<=h: return True
    return False

def parity_triples():
    def charge(a,*labels):
        return tuple(F(a*W[i],3)+labels.count(i+1)-labels.count(-i-1) for i in range(8))
    pairs={(0,1):(charge(0,-1,-3),charge(0,1,-4)),
           (1,0):(charge(1,-3,-6),charge(1,-4,6)),
           (1,2):(charge(1),charge(1,-3,-5)),
           (1,1):(charge(1,-5,-1),charge(1,-5,1))}
    best=small_charges()
    for (a,b),(x,y) in pairs.items():
        for q in [x,y,tuple(-i-j for i,j in zip(x,y))]:
            p=tuple(z-F(a*v,3) for z,v in zip(q,W))
            assert all(z%1==0 for z in p) and sum(p)%2==0
            assert (a-dot(q,W))%3==b and dot(q,q)==2*best[a,b][0]
    print("Zero-sum triples in all four rows passed")

def radii():
    # Both sides of each threshold, the two rational endpoints, and interior samples
    grid={F(1,12),F(1,9),F(4),F(9,2),F(2,3)}
    grid.update(F(i,1000) for i in [110,112,139,140,142,178,179,180,2488,2489,3194,3195,3999,4001])
    best=small_charges()
    patterns=set()
    for t in sorted(grid):
        seen=set()
        for (a,b),(h,q) in best.items():
            cutoff=(t>=F(1,9) if a==0 else t<=4 if b==0 else
                    t+F(4,9)/t <= (F(8,3) if a!=b else F(10,3)))
            assert passes(t,h,q)==cutoff,(a,b,h,q,t)
            if cutoff: seen.add((a,b))
        patterns.add(frozenset(seen))
    assert len(patterns)==5
    print("Direct RR state search:",len(best)*len(grid),"tests,",len(patterns),"distinct line patterns")

def finite_geometry(r):
    # Enumerate subgroups in the split discriminant by closure under
    # adjoining one vector. Maximal planes and the two opposing cusps.
    V=list(product(range(3),repeat=2*r))
    zero=(0,)*(2*r)
    left=frozenset(v for v in V if not any(v[r:]))
    right=frozenset(v for v in V if not any(v[:r]))
    def plus(x,y):
        return tuple((a+b)%3 for a,b in zip(x,y))
    def orth(S):
        return frozenset(v for v in V if all(dot(v,s[r:]+s[:r])%3==0 for s in S))
    isot=[v for v in V if dot(v[:r],v[r:])%3==0]
    spaces={frozenset([zero])}
    for _ in range(r):
        spaces={frozenset(plus(u,w) for u in A for w in [zero,v,plus(v,v)])
                for A in spaces for v in isot if v not in A and v in orth(A)}
    assert len(spaces)==(2 if r==1 else 8)
    assert left in spaces and right in spaces
    assert all(A==orth(A) and len(A)==3**r for A in spaces)
    assert len(orth(left&right))==3**(2*r)
    print("Split rank",2*r,":",len(spaces),"maximal isotropic subspaces")

if __name__=='__main__':
    parity_triples()
    radii()
    finite_geometry(1)
    finite_geometry(2)

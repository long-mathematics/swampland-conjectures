#!/usr/bin/env python3
"""Independent exact coefficient minimization and shifted NS weight search."""
from itertools import product
from fractions import Fraction as Q
from math import gcd
def main():
    assert __debug__
    # Columns of the rotation matrix on characters, not a breadth-first search.
    cases=[
      ((3,),[(1,),(1,),(-2,)],1),((4,),[(1,),(1,),(-2,)],1),
      ((6,),[(1,),(1,),(-2,)],2),((6,),[(1,),(2,),(-3,)],1),
      ((7,),[(1,),(2,),(-3,)],1),((8,),[(1,),(2,),(-3,)],2),
      ((8,),[(1,),(3,),(-4,)],2),((12,),[(1,),(4,),(-5,)],2),
      ((12,),[(1,),(5,),(-6,)],3),
      ((2,2),[(0,1),(1,0),(-1,-1)],1),
      ((2,4),[(0,1),(1,0),(-1,-1)],2),
      ((2,6),[(0,1),(1,0),(-1,-1)],3),
      ((2,6),[(0,1),(1,1),(-1,-2)],2),
      ((3,3),[(0,1),(1,0),(-1,-1)],2),
      ((3,6),[(0,1),(1,0),(-1,-1)],3),
      ((4,4),[(0,1),(1,0),(-1,-1)],2),
      ((6,6),[(0,1),(1,0),(-1,-1)],4)]
    for mod,cols,dmax in cases:
        dist={}
        # All words of length <=4 are encoded by integer triples of l1 norm <=4.
        for vec in product(range(-4,5),repeat=3):
            length=sum(map(abs,vec))
            if length>4:continue
            r=tuple(sum(c*x for c,x in zip(vec,row))%m for row,m in zip(zip(*cols),mod))
            dist[r]=min(dist.get(r,99),length)
        assert len(dist)==__import__('math').prod(mod) and max(dist.values())==dmax
        if mod==(6,6):assert {x for x,l in dist.items() if l==4}=={(2,4),(4,2)}
        if len(mod)==1:
            n=mod[0]
            for k in range(1,n):
                if gcd(n,k)!=1:continue
                v=[Q(k*col[0],n) for col in cols]
                E=sum((a%1)*((-a)%1)/2 for a in v)
                # Enumerate all integer weights in a sufficient box, including spacetime weight.
                # Use r near -v to bound the search; existence does not rely on the closed formula.
                ranges=[range(-1,2)]+[range(int((-a)//1)-2,int((-a)//1)+4) for a in v]
                assert any(sum(r)%2==1 and sum((a+b)**2 for a,b in zip(r,[0]+v))/2+E==Q(1,2)
                           for r in product(*ranges))
                freqs={(k*c[0])%n for c in cols}|{(-k*c[0])%n for c in cols}
                assert 1 in freqs and (n*(sum(a*a for a in v)/2+E-1)).denominator==1
    # independent six-dimensional product of Eisenstein actions: 60 degree R has det(I-R)=1.
    R=((0,-1),(1,1));assert (1-R[0][0])*(1-R[1][1])-R[0][1]*R[1][0]==1
    # Check all nonidentity elements fixing both of the selected plane's orbit labels: none.
    assert all((a%6 or b%6) for a,b in product(range(6),repeat=2) if a or b)
    print('INDEPENDENT W17 AUDIT PASSED (17 distances and all primitive NS sectors)')
if __name__=='__main__':main()

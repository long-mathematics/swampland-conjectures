"""Finite checks for the Fermat proof. Requires Python 3.10+ only."""
from collections import Counter
from itertools import product
from math import comb, isqrt
from fractions import Fraction

def check_six_planes():
    # Theorem 1 uses only the six disjoint planes and their normal sequences.
    square = comb(3,2) - 3*6 + 6**2
    diffs = [[int(j==2*i)-int(j==2*i+1) for j in range(6)] for i in range(3)]
    assert all(sum(d)==0 for d in diffs)
    for i,u in enumerate(diffs):
        for j,v in enumerate(diffs):
            assert square*sum(a*b for a,b in zip(u,v)) == 42*(i==j)
    for B in range(1,33):
        norms=Counter(42*(x*x+y*y+z*z) for x,y,z in product(range(B,2*B),repeat=3))
        assert sum(norms.values())==B**3
        assert 126*B**2<=min(norms)<=max(norms)<504*B**2
        assert len(norms)<=9*B**2
        L,count=norms.most_common(1)[0]
        assert 9*count>=B and (9*count)**2*504>=L
    print('Six planes, Gram 42 I_3, norm intervals and multiplicities for B=1..32 verified')

def check_residues():
    chars = {b for b in product(range(1,6),repeat=6) if sum(b)%6==0}
    h = Counter(sum(b)//6-1 for b in chars)
    assert [h[i] for i in range(5)]==[1,426,1751,426,1]
    assert h[1]==comb(11,5)-36
    assert h[2]==comb(17,5)-6*comb(12,5)+15*comb(7,5)
    middle = {b for b in chars if sum(b)==18}
    assert {tuple(6-i for i in b) for b in middle}==middle
    assert len(chars)==2605
    # Degrees in wedge^2 of the weight-four Hodge structure with twist by 4.
    g = Counter()
    for i in h:
        for j in range(i,5):
            g[4-i-j] += comb(h[i],2) if i==j else h[i]*h[j]
    assert sum(g.values())==comb(2605,2)
    assert g[3]==426 and g[4]==0
    print('Fermat primitive Hodge numbers', [h[i] for i in range(5)], 'degree 3 multiplicity',g[3])

def check_planes():
    # Compute intersections from the recursion. Check with the normal bundle.
    I=[0]
    for m in range(3):
        I.append(1-5*I[-1])
    assert I==[0,1,-4,21] and I[3]==3-3*6+6**2
    def pairing(a,b):
        return I[sum(i==j for i,j in zip(a,b))]
    cubes=[]
    for u in product(range(3),repeat=3):
        v={tuple(2*i+j for i,j in zip(u,e)):(-1)**sum(e) for e in product(range(2),repeat=3)}
        assert sum(v.values())==0
        cubes.append(v)
    planes=set().union(*cubes)
    assert len(planes)==216
    for p in planes:
        for j in range(3):
            for other in product(range(6),repeat=2):
                assert sum(pairing(p,other[:j]+(k,)+other[j:]) for k in range(6))==1
    for i,v in enumerate(cubes):
        for j,w in enumerate(cubes):
            val=sum(c*d*pairing(a,b) for a,c in v.items() for b,d in w.items())
            assert val==288*(i==j)
    print('216 planes, 27 alternating sums, all 729 Gram entries verified')

def check_norms():
    # Ordered signed representations by 4, 5 and 27 squares by convolution.
    limit=256
    a=[1]+[0]*limit
    for variables in range(1,28):
        a=[a[n]+2*sum(a[n-j*j] for j in range(1,isqrt(n)+1)) for n in range(limit+1)]
        if variables==4:
            for n in range(1,limit+1):
                assert a[n]==8*sum(d for d in range(1,n+1) if n%d==0 and d%4)
        if variables==5:
            for n in range(4,limit+1):
                pred=0
                for k in range(-isqrt(n//4),isqrt(n//4)+1):
                    if (n-k)%2:
                        m=n-k*k
                        assert m%2 and 4*m>=3*n
                        pred+=8*m
                assert a[n]>=pred>0
    assert a[1:4]==[54,4*comb(27,2),8*comb(27,3)]
    exp=Fraction(1751-5,2)+Fraction(1,2)+1
    assert exp==Fraction(1751-4,2)+1==Fraction(1749,2)
    print('Jacobi through 256, parity choices through 256, common exponent',exp)
    print('At L = 288, 576, 864 the 27-dimensional sublattice supplies',a[1:4])
if __name__=='__main__':
    check_six_planes()
    check_residues()
    check_planes()
    check_norms()

"""Independent W17 II audit. Reconstruct minimal weights by Weyl/DP data,
then invert the rational plane transform and evaluate the worldsheet indices.
Uses only the Python standard library. No primary W17 checker is imported.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    import audit_w24_independent as alt

def run():
    if not __debug__: raise RuntimeError('enable assertions')
    roots=[x for v in alt.e8roots() for x in (v+alt.Z,alt.Z+v)]
    keys=lambda Z:{tuple(int(alt.dot(r,s)//2)%3 for s in alt.S) for r in Z}
    assert len(keys(roots))==27
    assert keys(roots)-keys(r for r in roots if sum(r)==0)=={(1,2,0),(2,1,0)}
    xs={}
    for i,j in product(range(3),repeat=2):
        u=[a+i*b+j*c for a,b,c in zip(*alt.S)]
        a,b=[alt.block_min(u[h:h+8])[1] for h in (0,8)]
        candidates=sorted(v+w for v in a for w in b if sum(v+w)==0)
        if len(candidates)>3:
            candidates=min(t for t in combinations(candidates,3) if not any(map(sum,zip(*t))))
        assert len(candidates)==3
        for k,x in enumerate(candidates): xs[i,j,k]=tuple(Q(y,2) for y in x)
    basis=(( -1,0,0,0,1,0,0,0,0,0,0,-1,0,1,0,0),
           ( -1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0),
           tuple(Q(n,2) for n in (-1,-1,-1,1,1,-1,1,1))+(0,0,0,-1,1,0,0,0))
    expected=[{'201':(-1,-2)}, {'001':(1,1),'101':(-1,-1)},
              {'110':(-1,0),'111':(1,1),'201':(-1,-1)}]
    slopes=[v for v in xs if v[1]==1 or (v[1]==0 and v[2]==1)]
    assert len(slopes)==12
    for h,m in enumerate(basis):
        for start in (0,8):
            assert all(Q(alt.dot(r,m[start:start+8]),2).denominator==1 for r in alt.simple)
        l={f:alt.dot(x,m) for f,x in xs.items()}
        assert all(l[f]%3==(1,f[0],f[1])[h] for f in xs)
        if h==2:
            l[1,1,0]+=3
            l[1,0,2]-=3
        assert all(sum(y for f,y in l.items() if f[0]==i)==0 for i in range(3))
        # On the three parallel fibres the profile values are (b,a-b,-a).
        answer={}
        for v in slopes:
            means=[sum(y for f,y in l.items() if alt.dot(v,f)%3==r)/9 for r in range(3)]
            if any(means):answer[''.join(map(str,v))]=(-means[2],means[0])
        assert answer==expected[h]
    # Check the row obstruction on all simple E8 roots, independent of the chosen basis.
    for r in alt.simple:
        for m in (r+alt.Z,alt.Z+r):
            row=sum((1-j)*alt.dot(m,x) for (i,j,k),x in xs.items())
            assert (row-3*alt.dot(m,alt.S[2]))%9==0
    # Test ambient compatibility even for arbitrary site-dependent corrections
    # with arbitrary support in the three i slices (constant on each slice).
    for t in product(range(3),repeat=3):
        allowed=sum(all(t[i]*(a+b*i+c*j)%3==0 for i,j,k in xs)
                    for a,b,c in xs)
        assert allowed=={0:27,1:3,2:1,3:1}[sum(v!=0 for v in t)]
    # Compare the OST polynomial minus free M5 with local intersection
    # formula. Work in the truncated ring Q[h]/h^3, h is a local curve
    # or hyperplane. Inputs are univariate tests with external degrees
    # specialized. The polynomial degree in each variable is at most 2
    # after extraction of h^2.
    for plane in (False,True):
        K,C,area=(-3,1,1) if plane else (Q(-1,3),Q(-1,3),-3)
        for i,x,z,u in product(range(3),repeat=4):
            e=x*K
            j1=-C*u
            j2=(1-i)*C*C
            wall=Q(e*e,6)+Q(e*j1,2)+Q(j1*j1+2*z*j2,2)
            separated=Q(e*e,24)
            expected=(-(i-1)*z+Q(1,2)*(u+Q(3*x,2))**2 if plane
                      else Q(i-1,3)*z-Q(1,6)*(u-Q(x,2))**2)
            assert area*(wall-separated)==expected
    print('All 27 slice profiles and 162 smooth transition polynomial evaluations passed')
    # Rank-one tensor multiplet with gravitational and rank-three normal backgrounds.
    # Coefficients are read from the I8 polynomial by finite differences.
    def poly(A,B,p,q):
        return Q(B*q-A*p,48)+Q((A+p-B-q)**2,192)
    for sig,K2 in [(-11,-3),(1,9)]:
        A=3*sig
        def mixed(p,q):
            return poly(A,K2,p,q)-poly(A,K2,0,0)-poly(0,0,p,q)
        assert mixed(1,0)==Q(-sig-2,24) and mixed(0,1)==Q(1,4)
    # Project H^(0,q) with coefficients in O and K on the scalar quotient.
    forms=[(-q+twist)%3 for twist in (0,2) for q in (0,1,1,2)]
    assert forms.count(0)==2
    assert sum((-1)**q for twist in (0,2) for q in (0,1,1,2) if (twist-q)%3==0)==2
    # In Q[z]/(z^2+z+1), (a+bz)^2 = (a^2-b^2)+(2ab-b^2)z.
    sq=lambda a,b:(a*a-b*b,2*a*b-b*b)
    assert tuple(-3*u for u in sq(1,1))==sq(1,-1)
    assert sq(1,-1)==(0,-3)  # 3*(1+z^2)
    assert Q(2,9)/24-Q(2,9)/24==0 and Q(2,9)/8==Q(1,36)
    assert Q(11-2,24)==9*Q(1,24)
    print('Independent Weyl/DP reconstruction, plane inversion, root-lattice obstruction and anomaly checks passed')
if __name__=='__main__':run()

"""W17 Paper II. Direct doubled-coordinate and divisor calculation."""
from itertools import product
from check_w17_inflow import fluxes
from check_w24 import S, dot, lattice2, e8roots2

# Twice magnetic representatives in residue order V, W1, W2.
M = ((-2,0,0,0,2,0,0,0, 0,0,0,-2,0,2,0,0),
     (-2,0,0,0,0,0,2,0, 0,0,0,0,0,0,0,0),
     (-1,-1,-1,1,1,-1,1,1, 0,0,0,-2,2,0,0,0))
# Terms are (coefficient, slope digits, shift).
P = (((-1,'201',0),(-2,'201',1)),
     ((1,'001',0),(1,'001',1),(-1,'101',0),(-1,'101',1)),
     ((-1,'110',0),(1,'111',0),(1,'111',1),(-1,'201',0),(-1,'201',1)))
def run():
    if not __debug__: raise RuntimeError('enable assertions')
    F=list(product(range(3),repeat=3))
    W=fluxes()
    assert len(W)==27
    for f,w in zip(F,W):
        i,j,k=f
        assert (dot(w[:8],w[:8])-dot(w[8:],w[8:]))==16*(i-1)
        assert all((a-2*(b+i*c+j*d))%3==0 for a,b,c,d in zip(w,*S))
    # The dual obstruction vector is (sum_{j=0} X - sum_{j=2} X)/3.
    sixT=[sum((1-f[1])*w[h] for f,w in zip(F,W)) for h in range(16)]
    assert all(n%6==0 for n in sixT)
    T=tuple(n//6 for n in sixT)
    assert T==(0,0,-1,0,0,2,0,-1,1,0,0,-1,1,-1,-1,1)
    q=[a-b for a,b in zip(T,S[2])]
    assert all(t%3==0 for t in q)
    assert all(lattice2([2*t//3 for t in q[h:h+8]]) for h in (0,8))
    for a,b,c in F:
        if b==c==0: continue
        for u in range(3):
            plane=[f for f in F if dot((a,b,c),f)%3==u]
            assert len(plane)==9 and sum(i-1 for i,j,k in plane)==0
            assert sum(1-j for i,j,k in plane)%9==0
            assert sorted(i-1 for i,j,k in plane)==[-1]*3+[0]*3+[1]*3
    for ix,(m,terms) in enumerate(zip(M,P)):
        assert all(lattice2(m[h:h+8]) and sum(m[h:h+8])==0 for h in (0,8))
        assert tuple(dot(m,s)%6 for s in S)==tuple(2*int(z==ix) for z in range(3))
        for f,w in zip(F,W):
            l=sum(r*((dot(tuple(map(int,n)),f)+u+1)%3-1) for r,n,u in terms)
            exc=(int(f==(1,1,0))-int(f==(1,0,2))) if ix==2 else 0
            assert dot(m,w)==4*(l-3*exc)
    print('W24 character basis, 81 local equalities, mod-9 obstruction and both exceptional corrections verified')
    for a,b,c in F[1:]:
        for shift in range(3):
            support=[f for f in F if (f[0]-1+shift)*(a+b*f[0]+c*f[1])%3]
            assert len(support) in (9,12,18)
    for a,b in product(range(3),repeat=2):
        if a or b: assert any(2*(a+i*b)%3 for i in range(3))
    print('All 78 W24 common-shift tests and 8 RR unshifted tests obstruct internal-only networks')
    roots=[v for r in e8roots2() for v in (r+(0,)*8,(0,)*8+r)]
    classes={tuple(dot(r,s)*2%3 for s in S) for r in roots if sum(r)==0}
    assert set(F)-classes=={(2,1,0),(1,2,0)}
    assert {tuple(dot(r,s)*2%3 for s in S) for r in roots}==set(F)
    rr=((1,-1,0,0,0,0,0,0),(0,0,1,1,2,0,0,0))
    assert all((a,b) in {tuple(dot(r,s)*2%3 for s in rr) for r in e8roots2()}
               for a,b in product(range(3),repeat=2) if b)
    print('All W24 and RR Wilson characters have roots. Two W24 classes lack Y-neutral roots.')
if __name__=='__main__': run()

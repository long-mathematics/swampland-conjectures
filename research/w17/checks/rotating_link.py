"""Fixed-point-free order-five inner affine actions in the rotating sphere model."""
from frame import (sy,A,C,L,M,S,R,G,g,k,m,x,rho,w,tt,Z,integral,
                   trans,affine,cliff,ev,even)
from itertools import product,combinations

b=M[:,[0,1,2,4]]*x[4:,0]+2*k
u=5*Z*b
N=sum((R**i for i in range(5)),sy.zeros(8))
assert N==A*N[:4,:] and integral(C*N[:4,:]/5) and C*N[:4,4:]==-5*sy.eye(4)
assert any(v%5 for v in C*rho)
pi=sy.Matrix.vstack(rho.T*C,m.T*C)
I=sy.eye(16)
rows={}
for r in (1,2,3,4):
    e=(tt-r*u)/5
    P=trans(e)
    H=trans(-r*b)*G
    assert H==P*sy.diag(R,S.extract(even,even))*trans(-e)
    assert sum((H**i for i in range(5)),sy.zeros(16))==P*sy.diag(N,sy.zeros(8))
    L0=sy.Matrix.hstack(*[ev(cliff(A[:,i])*(tt-r*u)).T for i in range(4)])
    out=[]
    for q in product(range(5),repeat=4):
        y=sy.Matrix(q)
        if any(v%5 for v in L0*y):
            continue
        a,f=pi*y%5
        assert ((1+r)*a-2*r*f)%5==0
        assert (a==0)==(not any(v%5 for v in C*y))
        out.append((int(a),int(f)))
    assert len(out)==25 and all(out.count(p)==5 for p in set(out))
    rows[r]=set(out)-{(0,0)}
    assert len(rows[r])==4
for i,j in combinations(rows,2):
    assert not (rows[i]&rows[j])
assert all(a[1]!=b1[1] for a,b1 in product(rows[1],rows[4]))
print("All four finite shifts give different lines. Ranks one and four separate Q.")

# Explicit conjugate caps. The meridian has a fixed affine dressing.
V=sy.eye(8)
W=I
for j in (2,3,1,4):
    y=A[:,j-1]
    V=V*(sy.eye(8)+y*y.T*L)
    W=W*cliff(y)
assert V**5==sy.eye(8) and W**5==I
q0=sy.Matrix([1,2,1,0,-2,3,-4,0])/13
disp=q0.col_join(sy.ones(8,1)/11)
T=affine(trans(b),disp)
caps={}
for r in range(1,5):
    d=(tt-r*u-W**(-r)*tt)/5
    assert integral(d)
    J=affine(trans(d)*sy.diag(V**(-r),(W**(-r)).extract(even,even)),sy.zeros(16,1))
    h=J*g*J.inv()
    assert h[:16,:16]==trans(-r*b)*G
    q=(V**(-r)*w)[:4,:]
    caps[r]=pi*q%5
    assert tuple(caps[r]) in rows[r]
    B=T**r*h
    assert B[:16,:16]==G
    assert (B**5)[:16,16]==trans(tt/5)*(A*q+r*N*q0).col_join(sy.zeros(8,1))
    H=g*h.inv()
    assert H[:16,:16]==trans(r*b) and H*h==g
assert [list(v) for v in caps.values()]==[[3,3],[2,4],[2,3],[3,0]]
assert list((caps[2]-2*caps[1])%5)==[1,3]
print("Exact conjugate examples, exterior frame and a separately tuned control passed.")

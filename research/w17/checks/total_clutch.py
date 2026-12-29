"""Total NS clutch, exterior holonomy and arbitrary local RR representatives."""
from collections import Counter
from itertools import product
from frame import (sy, A, C, R, S, Sm, M, Z, theta, m, rho, w, k, x, tt, g,
                   affine, trans, even, odd, ev, od, cliff, integral, smith_normal_form)
from missing_label import b, rank5, null

N=sum((R**i for i in range(5)),sy.zeros(8))
assert N==A*N[:4,:] and integral(C*N[:4,:]/5)
assert (C*N[:4,:]/5)[:,4:]==-sy.eye(4)
pi=sy.Matrix.vstack(rho.T*C,m.T*C)
D=sy.Matrix([[1,4,1,2],[1,1,0,3]])
assert not any(pi*N[:4,:]%5) and not any(D*N[:4,:]%5)
assert not any((D[0,:]+pi[0,:]-2*pi[1,:])%5)
assert tuple(pi*m%5)==tuple(D*rho%5)==(0,4)
assert not any(pi*rho%5)
I=sy.eye(8)-Sm
J0=I.row_join(od(b).T).row_join(od(k).T)
assert I.det()==25 and list(map(abs,smith_normal_form(J0,domain=sy.ZZ).diagonal()))==[1]*8
assert Z*k==theta and integral(cliff(w)*Z*k)
assert integral(cliff(w)*Z*b-cliff(x)*theta)
assert not integral(cliff(w)*Z*b)
T=sy.Matrix.hstack(*(ev(cliff(A[:,i])*tt).T for i in range(4)))
W=sy.Matrix.hstack(*(ev(cliff(A[:,i])*5*Z*b).T for i in range(4)))
lookup={}
V=list(map(sy.Matrix,product(range(5),repeat=4)))
for s in V:
    label=tuple(pi*s%5)
    assert lookup.setdefault(tuple(T*s%5),label)==label
assert len(lookup)==25
for s in V:
    assert lookup[tuple(W*s%5)]==tuple(D*s%5)
rad=sy.Matrix([1,2,3,4])
assert rank5(pi.col_join(D))==3 and not any(pi.col_join(D)*rad%5)
K=null(cliff(A*rad).extract(even,odd))
assert K.cols==4 and rank5(I.row_join(K))==rank5(I)==6
print("Two coinvariant generators, the clutch matrix, lift ambiguity and radical test passed.")

def graph(y):
    return trans(theta)*(A*y).col_join(sy.zeros(8,1))

gp=[g**i for i in range(6)]
gn=[t.inv() for t in gp]
def orbit(h,z,u):
    H=affine(trans(h),z.col_join(u))
    P=sy.eye(17)
    for j in range(5):
        P=P*gp[j]*H*gn[j]
    assert P==(H*g)**5*gn[5]
    Y=N*z
    c0=sy.zeros(8,1).col_join(ev(cliff(w+Y)*Z*h).T)
    assert P==affine(sy.eye(16),graph(Y[:4,:])+c0)
    return P[:16,16]

# The displacement formula is affine in (z,u) and linear in h apart from the graph.
def product_tests():
    for h in M.columnspace():
        for z in [sy.zeros(16,1)]+sy.eye(16).columnspace():
            orbit(h,z[:8,:]/7,z[8:,:]/7)
    zero=sy.zeros(8,1)
    for shift,clutch in [(-rho,(0,0)),(sy.Matrix([-4,-6,-4,-8]),(2,0))]:
        assert integral(orbit(b,A*shift/5,zero))
        assert tuple(-pi*shift%5)==clutch
    assert integral(orbit(-k,-x/5,zero))  # zero induced label, clutch m
    print("Affine basis test and three screened controls passed.")

def residues():
    counts=Counter()
    src=[tuple(map(int,pi.col_join(D)*s%5)) for s in V]
    for r,n in product(range(5),repeat=2):
        for a,f,u,v in src:
            c1,c2=(r*u+n*a)%5,(4*r+r*v+n*f)%5
            p1,p2=(a+c1)%5,(f+c2)%5
            if c1==0 and c2:
                counts[bool(r),(p1,p2)==(0,0)]+=1
                if r:
                    slope=(r-n)*pow(2*r,-1,5)%5
                    assert (p2-slope*p1)%5==c2
                    assert p1 or (p1,p2)==(c1,c2)
    assert counts=={(True,False):2000,(False,False):300,(False,True):100}
    print("All 15,625 class and flux combinations passed:",dict(counts))

if __name__=="__main__":
    residues()
    product_tests()

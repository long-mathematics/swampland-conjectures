"""Exact polarization sums for aligned massive BPS charges."""
from itertools import combinations
import sympy as s
import quadrupole as q


def sew(Q):
    eta=s.diag(-1,*([1]*7))
    C=s.Matrix.vstack(*(m[8:,:8].T for m in Q))
    D=s.Matrix.vstack(*(-s.I*eta*m[:8,8:] for m in Q))
    j=list(C.T.rref()[1])
    H=C[j,:].inv()*D[j,:]
    B=s.diag(eta,H)
    G=s.diag(s.eye(8),-s.eye(8))
    assert C*H==D and B.det()!=0
    assert all(X.T*B+s.I*G*B*X==s.zeros(16) for X in Q)
    cols=[]
    for I in range(16):
        t=(s.eye(16)[:,0]-s.eye(16)[:,7])/2
        for j in reversed(range(4)):
            if I>>j&1:
                t=Q[8+2*j]*t
        cols.append(t)
    U=s.Matrix.hstack(*cols)
    assert U.det()==256*s.I
    W=U.T*B*U
    for A in (W,W.inv()):
        assert all((A[i,j]!=0)==(i+j==15) for i in range(16) for j in range(16))
        assert all(i.bit_count()+j.bit_count()==4 for i in range(16)
                   for j in range(16) if A[i,j])
    print("The crossed bilinear and inverse pair only complementary subsets.")


def spin(c,K):
    # Relative Clifford state under a massive 1 -> 2 splitting.
    gs=[]
    for i in range(8):
        vals=q.gamma(i)
        gs.append(s.Matrix(16,16,lambda a,b:s.nsimplify(vals.get((a,b),0))))
    def cliff(v):
        return sum((z*g for z,g in zip(v,gs)),s.zeros(16))
    def spinor(i,j):
        return (c[i]*c[j])[:8,:8]/2
    def J(i,j):
        return sum((spinor(i,j)[a,b]*gs[a]*gs[b]/2
                    for a,b in combinations(range(8),2)),s.zeros(16))
    U=K[:8,8:]
    D=s.Matrix.vstack(*(cliff(U[:,i]) for i in range(8)))
    assert D.rank()==15
    # The conjugate null direction conjugates the coefficients, not the gammas.
    Dc=s.Matrix.vstack(*(cliff(U[:,i].conjugate()) for i in range(8)))
    assert D.col_join(Dc).rank()==16
    t=D.nullspace()[0]
    assert J(1,2)*t==s.I*t
    # Reconstruct the five vector columns from rotations of the single line.
    v=[None]*6
    v[3]=J(3,1)*t
    for i in [1,2,4,5]:
        v[i]=J(i,3)*v[3]
    V=s.Matrix.hstack(*v[1:])
    assert V.rank()==5 and v[1]+s.I*v[2]==t
    for i,j in combinations(range(1,6),2):
        A=J(i,j)
        assert all(A*v[k]==int(j==k)*v[i]-int(i==k)*v[j] for k in range(1,6))
        for z in [s.I,-s.I]:
            U=(c[i]+z*c[j])[:8,8:]
            for l in range(8):
                assert cliff(U[:,l])*(v[i]+z*v[j])==s.zeros(16,1)
    print("All 20 coordinate null directions select the predicted relative vector.")


def lattice():
    # y3 <= 1 after interchange, unless both central components are 2.
    # Enumerate every shortest possibility, |y|^2=6 and y3=2.
    rho=(2,-2,0,4,-4)
    x=(-1,-1,4,-1,-1)
    solutions=set()
    for i,j in combinations((0,1,3,4),2):
        y=tuple(2*int(k==2)-int(k in (i,j)) for k in range(5))
        z=tuple(a-b for a,b in zip(x,y))
        if sum(a*b for a,b in zip(y,rho))%5==0:
            assert sum(a*b for a,b in zip(z,rho))%5==0
            assert sum(a*a for a in y)==sum(a*a for a in z)==6
            solutions.add(tuple(sorted((y,z))))
    assert len(solutions)==1
    assert (s.sqrt(14)+2-2*s.sqrt(6)).is_positive
    print("Unique unordered shortest charged split",solutions.pop())


if __name__=="__main__":
    c=q.matrices()
    K,Q=q.soft(c,return_generators=True)
    sew(Q)
    spin(c,K)
    lattice()

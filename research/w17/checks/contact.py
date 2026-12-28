"""Regular aligned contact test on the relative null cone."""
from itertools import combinations
import sympy as s
import quadrupole as q


def op(v,i,wedge):
    out={}
    for I,a in v.items():
        occupied=bool(I&(1<<i))
        if occupied!=wedge:
            out[I^(1<<i)]=a*(-1)**((I%(1<<i)).bit_count())
    return out


def add(*terms):
    out={}
    for u,v in terms:
        if u:
            for I,a in v.items():
                out[I]=out.get(I,0)+a*u
    return {i:a for i,a in out.items() if a}


def mixed(K):
    X=K[1].col_join(s.I*K[1])
    Y=K[2].col_join(s.I*K[3])
    B=X.T*Y
    assert X.T*X==Y.T*Y==s.zeros(8)
    assert B==K[2]-K[3] and B.T==-B and B.det()==16
    W=-(2*B).inv()
    assert W.T==-W
    # Use D(Y) as creators. Work in the full 256-state Clifford module.
    def D(i,v):
        return add(*[(2*B[i,j],op(v,j,False)) for j in range(8)])
    def wedge(v):
        return add(*[(W[i,j],op(op(v,j,True),i,True)) for i,j in combinations(range(8),2)])
    a=[{0:s.Integer(1)}]
    for r in range(1,5):
        a.append({i:b/r for i,b in wedge(a[-1]).items()})
        assert a[-1] and all(i.bit_count()==2*r for i in a[-1])
    assert set(a[4])=={255}
    for i in range(8):
        for r in range(6):
            assert not add((1,D(i,a[r] if r<5 else {})),
                           (1,op(a[r-1] if r else {},i,True)))
    print("Mixed anticommutator matrix determinant",B.det(),
          "before the factor two. The homogeneous line solution has degree four.")


def section(K):
    J=K[6]*K[7]
    assert J.T==-J and J**2==-s.eye(8)
    E=s.Matrix.hstack(*(J-s.I*s.eye(8)).nullspace())
    assert E.shape==(8,4) and E.T*E==s.zeros(4)
    L=(E.H*E).inv()*E.H
    for i in range(1,6):
        assert K[i]*J==J*K[i] and E*L*K[i]*E==K[i]*E
    # A second choice of polarization independent of the line construction.
    s0,t=s.symbols("s t")
    X=s0*K[1]+t*K[2]
    Y=s.I*(s0*K[1]+t*K[3])
    M=(L*X*E).col_join(L*Y*E)
    minors=[s.expand(M[list(I),:].det()) for I in combinations(range(8),4)]
    assert all(sum(k)==4 for m in minors if m for k in s.Poly(m,s0,t).monoms())
    assert s.gcd_list(minors)==1
    # Other four operators contract into these four creators.
    assert ((E.conjugate().T*X.T*E).row_join(E.conjugate().T*Y.T*E)*M).applyfunc(s.expand)==s.zeros(4)
    print("The independent four-creator solution has primitive quartic minors.")


def boosts(K):
    m=s.Symbol("m",positive=True)
    x=s.symbols("x0:5",real=True)
    P=sum((x[i]*K[i+1] for i in range(5)),s.zeros(8))
    E=s.sqrt(m*m+sum(a*a for a in x))
    B=s.sqrt(E+m)
    # Coefficients of the eight Clifford generators on all sixteen charges.
    A=(B*s.eye(8)).row_join(P/B)
    C=s.diag((E+m)*s.eye(8),(E-m)*s.eye(8))
    C[:8,8:]=P
    C[8:,:8]=P.T
    assert (A.T*A-C).applyfunc(s.simplify)==s.zeros(16)
    print("The exact massive boost gives all 256 central-charge anticommutators.")


if __name__=="__main__":
    c=q.matrices()
    K=[None]+[m[:8,8:] for m in c[1:9]]
    mixed(K)
    section(K)
    boosts(K)

"""Integral tensor coefficients and an equivariant ordered lift of the square."""
from circle_frame import (sy,O,I,G,H,Z,chi,ev,od,x,k,cx,cliff)
from frame import (L,Sm,even,odd,tt,smith_normal_form,integral)

p=x.col_join(ev(Z*(cx*k-chi)).T)
a=G*p-p
H0=H.extract(even,even)
H1=H.extract(odd,odd)
M=I(16)[:,even]
h=od(k).T
t=od(tt).T
D=I(10)
D[:8,8]=h
D[9,:8]=h.T*H1
D[9,8]=h.dot(H1*h)/2
D=D*sy.diag(Sm,1,1)
J=sy.diag(H1,sy.Matrix([[0,-1],[-1,0]]))
pi=O(2,10)
pi[0,8]=1
pi[1,8]=1
pi[1,9]=5
pi[1,:8]=-t.T*H1


def upper(Y):
    return sy.Matrix(Y.rows,Y.cols,lambda i,j:Y[i,j] if i<j else 0)


def split_rows(delta):
    # Return the ten coefficient matrices of an ordered bilinear map.
    out=[O(16) for _ in range(10)]
    for i in range(8):
        V=cliff(I(8)[:,i]).extract(odd,even)
        for j in range(8):
            out[j][i,8:]=V[j,:]
    out[8][:8,:8]=upper(L)
    out[9][8:,8:]=upper(H0)
    out[9][13,14]+=delta
    out[9][14,13]-=delta
    return out


def bil(beta,v,w):
    return sy.Matrix([v.dot(b*w) for b in beta])


def transform(beta):
    # D^{-1} B(Gv,Gw)
    A=D.inv()
    q=[G.T*b*G for b in beta]
    return [sum((A[i,j]*q[j] for j in range(10)),O(16)) for i in range(10)]


def norm(beta):
    q=beta
    N=[b.copy() for b in beta]
    for _ in range(4):
        q=transform(q)
        N=[u+v for u,v in zip(N,q)]
    return N


def test():
    assert D**5==I(10) and D.T*J*D==J and integral(D)
    assert pi*D==pi
    for r,m in [(I(10)-D,8),(pi,2)]:
        diag=smith_normal_form(r,domain=sy.ZZ).diagonal()
        assert list(map(abs,diag))==[1]*m+[0]*(len(diag)-m)
    assert a==O(8,1).col_join(ev(chi).T)
    old=norm(split_rows(0))
    assert pi*bil(old,p,a)==sy.Matrix([0,-20])
    beta=split_rows(4)
    pol=[b+b.T for b in beta]
    assert transform(pol)==pol
    ordered=[b-2*c for b,c in zip(norm(beta),pol)]
    assert transform(ordered)==ordered
    assert [b+b.T for b in ordered]==pol
    assert all(integral(b) for b in ordered)
    assert bil(ordered,a,a)==O(10,1)
    for v,u in [(p,a),(a,p)]:
        assert pi*bil(ordered,v,u)==O(2,1)
    assert pi*bil(ordered,p,p)==sy.Matrix([-2,-5])
    u=sy.Matrix(sy.symbols("u0:16"))
    val=bil(ordered,u,u)
    assert sy.expand(val.dot(J*val))==0
    print("The tensor quotient is free of rank two. The two probes are primitive together.")
    print("All 256 ordered pairs of columns satisfy equivariance and give the right square.")
    print("D4 square, invariant mixed terms and the universal null identity verified.")


if __name__=="__main__":
    test()

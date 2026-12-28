"""Integral circle conjugacy, its spin lift and all 27 vector coordinates."""
import sympy as sy
from frame import (A, R, S, H, L, Z, x, w, tt, k, cx, cw, cliff, pairing, mat,
                   even, odd, ev, od, integral, theta, G, trans)

I=sy.eye
O=sy.zeros
h5=pairing(5)
assert h5==h5.T
z=-A[:,0]
e=mat(10,8)
f=mat(10,9)
parity=sy.diag(*[(-1)**j.bit_count() for j in range(16)])
ce=O(32)
ce[:16,16:]=parity
cf=ce.T
L5=sy.diag(L,sy.Matrix([[0,1],[1,0]]))
extension=lambda a:a.col_join(O(2,1))
base=lambda a:a.col_join(O(16,1))
W,X,V=map(extension,(w,x,z))
theta5=base(theta)
R5=sy.diag(R,I(2))
S5=sy.diag(S,S)
Z5=sy.diag(Z,Z)
basis=even+[j+16 for j in odd]
obasis=odd+[j+16 for j in even]
M=I(32)[:,basis]


def c(u):
    D=cliff(u[:8,:])
    return sy.diag(D,D)+u[8]*ce+u[9]*cf


def dot(u,v):
    return (u.T*L5*v)[0]


def B(a,b):
    return (a.T*h5*b)[0]


def transvection(n,v):
    assert dot(n,n)==dot(n,v)==0
    return I(10)+(v-n*dot(v,v)/2)*n.T*L5-n*v.T*L5


def shear(t):
    C=sy.Matrix.hstack(*[c(mat(10,i))*t for i in range(10)])
    Q=I(27)
    Q[10:26,:10]=M.T*C
    Q[26,:10]=t.T*h5*C/2
    Q[26,10:26]=t.T*h5*M
    return Q


def cat(u,a,s=0):
    return u.col_join(M.T*a).col_join(sy.Matrix([s]))


def affine(Q,d):
    return Q.row_join(d).col_join(O(1,27).row_join(I(1)))


def shift(d):
    return affine(I(27),d)


def cubic(v):
    u=v[:10,:]
    a=M*v[10:26,:]
    return (dot(u,u)*v[26]-B(a,c(u)*a))/2


def graph(u):
    return shear(theta5)*cat(u,O(32,1))


T=transvection(f,-W)*transvection(e,V)
U=(I(32)+cf*c(W))*(I(32)-ce*c(V))
nu=cf*base(cw*theta)
F=sy.diag(T,M.T*U*M,I(1))
D5=sy.diag(R5,M.T*S5*M,I(1))
G5=shear(theta5)*D5*shear(-theta5)
E=shear(-nu)*F
v=W-e-24*f
a=c(v)*theta5
b0=base(I(16)[:,[1,2,4,8]]*sy.Matrix([-1,-1,2,-1]))
ell=-cf*b0
r=Z5*(a-ell)
r27=cat(O(10,1),r)
g0=affine(G5,graph(W)/5)
ge=affine(G5,graph(e)/5)
C0=shift(-r27)*affine(E,O(27,1))
chi=mat(16,6)+mat(16,10)+mat(16,12)
chi0=-mat(16,5)


def structure():
    assert dot(W,V)==4 and dot(V,V)==-2 and dot(V,X)==dot(W,X)==0
    assert T*X==X and T*W==e+5*v and T.inv()*f==f-V+e
    assert T.T*L5*T==L5 and U.T*h5*U==h5
    assert T*R5==R5*T and U*S5==S5*U
    for i in range(10):
        t=mat(10,i)
        assert U*c(t)==c(T*t)*U and h5*c(t)==c(t).T*h5
        assert S5*c(t)==c(R5*t)*S5
    for j in obasis:
        h=mat(32,j)
        assert integral(shear(h)) and shear(-h)*shear(h)==I(27)
    assert U*theta5==theta5+nu and integral(nu)
    assert E*G5==G5*E and integral(E) and abs(E.det())==1
    assert integral(G5) and G5**5==I(27)
    assert G5.extract(list(range(8))+list(range(10,18)),
                      list(range(8))+list(range(10,18)))==G
    assert E*graph(W)==graph(T*W) and E*graph(X)==graph(X)
    # Coefficients of the cubic are compared symbolically on a general vector.
    t=sy.Matrix(sy.symbols("t0:27"))
    F0=cubic(t).expand()
    for Q in [G5,E,shear(cf*base(chi))]:
        assert (cubic(Q*t)-F0).expand()==0
    print("All Clifford intertwiners and the cubic on the 27 coordinates agree.")


def conjugacy():
    assert B(a,theta5)/2==sy.Rational(24,5)
    assert B(ell,theta5)==-sy.Rational(1,5)
    assert graph(v)-(I(27)-G5)*r27==cat(v,ell,-5)
    assert integral(g0**5) and integral(ge**5)
    h=C0*g0*C0.inv()-ge
    assert h[:27,27]==cat(v,ell,-5) and h[:,:27]==O(28,27)
    assert integral(h)
    print("The residual RR translation and the singlet are removed modulo periods.")


def seed(q):
    b=-cliff(z)*q
    seed=base(b)+cf*base(q)
    assert U*seed==cf*base(q)
    assert integral(Z*cw*q) and integral(Z*(cw*b-q))
    assert integral(Z*(q-cx*k))
    assert integral(Z*q-cx*theta)
    p=x.col_join(ev(Z*(cx*k-q)).T)
    assert G*p-p==O(8,1).col_join(ev(q).T) and integral(p)
    graph4=trans(theta)*x.col_join(O(8,1))
    assert sum((G**i*p for i in range(5)),O(16,1))==5*graph4
    h0=affine(shear(seed),O(27,1))
    h1=affine(shear(cf*base(q)),O(27,1))
    delta=C0*h0*C0.inv()-h1
    assert delta[:26,:]==O(26,28) and delta[:,:27]==O(28,27)
    assert (5*delta[26,27]).is_integer
    print("RR jump",list(ev(q)),"wrapped vector",list(p[8:,:]),
          "pulled-back class",list(od(b)),"seed shift",delta[26,27])


if __name__=="__main__":
    structure()
    conjugacy()
    for q in [chi,chi0]:
        seed(q)

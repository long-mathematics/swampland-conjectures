"""Exact eight-variable identities and a separate lattice check for cyclic braids."""
from itertools import combinations
from math import prod
from sympy.polys.rings import ring
from sympy.matrices.normalforms import hermite_normal_form
from frame import (sy, A, C, S, Sp, Sm, M, K, R, H, m, rho, k, od,
                   odd, trans, integral, smith_normal_form)
from missing_label import b, rank5, null
from total_clutch import pi, N, rad
from normal_flux import beta

I=sy.eye(8)
Y=I-Sp
Q=2*I-Sp**2-Sp**3
F=sy.Matrix.hstack(*(Y**i*I[:,j] for j in (0,1) for i in range(4)))
assert F.det()==1
B=F.inv()
assert B*Y*F==sy.diag(*([B[:4,:]*Y*F[:,:4]]*2))
assert Q*Y**2==-5*Sp and not any((Q*Y-Y**3)%5)
assert R*K[:,:3]==K[:,1:] and R*K[:,3]==-K*sy.ones(4,1)
assert rank5(pi)==2 and rank5(sy.Matrix.hstack(m,rho,rad))==3
assert not any(pi[0,:]*sy.Matrix.hstack(m,rho,rad)%5)
assert not any((A*rad-K*rad)%5)
coords=sy.Matrix([[1,0,2,3,2,0,2,1],[3,3,0,1,4,1,2,0]])
lam=sy.Matrix([[1,4,1,0,4,2,3,0]])
assert coords*od(b).T.row_join(od(k).T)%5==sy.eye(2)
assert not any(coords*(I-Sm)%5)

def operators(h):
    B0=trans(h)[8:,:8]
    B1=trans(S*h)[8:,:8]
    B2=trans(S**2*h)[8:,:8]
    U=-Sp**4*(B0*R-B1)
    V=-(Sp**4+Sp**3)*(B0*R**2-B2)
    return U,U+V

def chi(h):
    return (h.T*H*(S-S**2)*h)[0].expand()

def determinant(U):
    # First j rows, expanding in the final row of each minor.
    D,*_=ring("p:8",sy.ZZ)
    mat=[[D.from_expr(v) for v in row] for row in U.tolist()]
    minors={():D.one}
    for j in range(1,9):
        minors={c:sum((-1)**(j-1+i)*mat[j-1][t]*minors[c[:i]+c[i+1:]]
                      for i,t in enumerate(c)) for c in combinations(range(8),j)}
    return D,minors[tuple(range(8))]

def universal():
    p=sy.Matrix(sy.symbols("p:8"))
    h=M*p
    U,W=operators(h)
    assert (U*R*K-Sp**4*U*K).applyfunc(sy.expand)==sy.zeros(8,4)
    assert (W*K).applyfunc(sy.expand)==sy.zeros(8,4)
    assert ((W-Q*U)*A).applyfunc(sy.expand)==sy.zeros(8,4)
    D,d=determinant(U)
    q=(h.T*H*h)[0].expand()/2
    assert 16*d==(D.from_expr(chi(h))**2-5*D.from_expr(q)**2)**2
    assert len(d)==6205
    G=H.extract(odd,odd)*(Sm-Sm**2)
    G=(G+G.T)/2
    assert [int((2*G[:i,:i]).det()) for i in range(1,9)]==[4,12,32,64,160,300,500,625]
    t=sy.Matrix(sy.symbols("t:4"))
    assert (chi(beta(t))-(t.T*C*t)[0]).expand()==0
    n1,n2=sy.symbols("n1 n2")
    W0=(B*Q*F)[:4,:4]
    assert (((n1-n2)*sy.eye(4)+n2*W0).det()-(n1**2+3*n1*n2+n2**2)**2).expand()==0
    print("Intertwining, quadratic forms and the 6,205-term determinant passed.")

    def mod(v):
        return sy.Poly(v,*p,modulus=5).is_zero
    r,l=coords*p
    assert mod(chi(h+M*(I-Sm)[:,1])-chi(h)-r)
    gen=B*U*K[:,0]
    assert mod(gen[0]-l+r) and mod(gen[4]+2*l+2*r)

    # Components in the uniformizer basis 1, Y, Y^2, Y^3.
    def project(v):
        t=B*v
        return sy.Matrix([sum(gen[j]*t[4+i-j]-gen[j+4]*t[i-j]
                              for j in range(i+1)) for i in range(4)])
    a=project(U*A*rho)
    assert mod(a[0]) and mod(a[1]+r**2)
    t=r*m+2*(r-l)*rho
    c0=project(U*A*t)
    assert all(mod(x) for x in c0-chi(h)*sy.Matrix([0,0,r,(lam*p)[0]]))
    j=sy.symbols("j")
    u=5*j*sy.Matrix([1,1,1,0])-sy.eye(4)[:,0]
    assert B[:4,:]*operators(beta(u))[0]*K[:,0]==sy.Matrix([-1,0,0,0])
    assert ((u.T*C*u)[0]/2-(25*j**2-5*j+1)).expand()==0
    print("Projection modulo five, the shear count and primitive growth family passed.")
def lattice():
    # Enumerate no fluxes. Compute the lattice of possible y by solving the
    # full eight-dimensional system and applying column Hermite reduction.
    periods=hermite_normal_form(N[:4,:].row_join(rho))
    assert periods.det()==25
    examples=[b,b+k,2*b-3*k,b+M*(I-Sm)[:,4],beta(sy.Matrix([0,1,0,3])),
              2*b,3*beta(sy.Matrix([4,5,5,0])),b+2*M[:,7]+M[:,1]]
    total=screen=0
    for h in examples:
        U,W=operators(h)
        r,l=coords*od(h).T%5
        assert r and rank5(U*K)==4
        t=r*m+2*(r-l)*rho
        a=abs(prod(smith_normal_form(U*K,domain=sy.ZZ).diagonal()))
        for n1,n2 in [(1,0),(0,1),(2,1),(5,1),(6,1),(1,-4),(-2,3),(5,0),(5,10)]:
            delta=n1-n2
            T=delta*U+n2*W
            norm=(n1**2+3*n1*n2+n2**2)**2
            assert T.det()==delta**4*U.det()*norm
            basis=(N[:4,:]*T.inv()).row_join(periods)
            den=sy.ilcm(*(x.q for x in basis))
            whole=den*basis
            assert integral(whole)
            basis=hermite_normal_form(sy.Matrix(whole.tolist()))/den
            e=5 if n1%5==n2%5==0 else 1
            assert periods.det()/basis.det()==U.det()*norm/(a*e)
            possible=delta%5==0 or chi(h)%5==0
            assert integral(basis.inv()*m)==possible
            if possible:
                # Independent construction reducing four mod-five coordinates.
                L=null((U*K).row_join(-T*A*t))
                v=next(v for v in L.columnspace() if v[4]%5)
                z=-A*t/5+K*v[:4,:]*pow(int(v[4]),-1,5)/(5*delta)
                assert N*z==-A*t and integral(T*z)
                assert integral(periods.inv()*(r*m-t))
                screen+=1
            total+=1
    print(total,"unequal winding checks with",screen,"explicit zero readings passed.")

if __name__=="__main__":
    universal()
    lattice()

"""Exact charge projections, alignment ranks and split height bounds."""
import sympy as s
from itertools import combinations, combinations_with_replacement

t,mu=s.symbols("t mu",positive=True)
A=s.Matrix([[1,t],[0,1]])
J=s.Matrix([[0,-1],[1,0]])
G=A.T*A
assert -J*A*J==A.inv().T
assert G.inv()==s.Matrix([[1+t*t,-t],[-t,1]])
U=t+s.I
X=s.Matrix(2,2,s.symbols("x0:4",real=True))
D=s.Matrix(2,2,s.symbols("d0:4",real=True))


def rank(polys):
    cols=[s.Poly(s.rem(s.expand(f),t**13-2,t),t) for f in polys]
    return s.Matrix([[p.nth(j) for j in range(13)] for p in cols]).rank()


def parts(x):
    return s.expand_complex(x).as_real_imag()


Z=[]
for sign in (1,-1):
    V=t**3+sign*s.I*t**9
    base=(1,U,V,U*V)
    assert rank([parts(s.conjugate(a)*b)[1] for a,b in combinations(base,2)])==6
    assert rank([parts(s.conjugate(a)*b)[0]
                 for a,b in combinations_with_replacement(base,2)])==10

    def form(B):
        return (s.Matrix([[1,U]])*B*s.Matrix([1,V]))[0]

    z=form(X)
    Z.append(s.expand(z*s.conjugate(z)))
    geom=(s.Matrix([[1,s.I]])*(A*X+mu*A.inv().T*D)*s.Matrix([1,V]))[0]
    assert s.expand(geom-z+s.I*mu*form(J*D))==0
assert s.expand(Z[0]-Z[1]+4*t**9*X.det())==0
pair=X.T*D
gram=pair+pair.T
split=s.zeros(4)
split[:2,2:]=split[2:,:2]=s.eye(2)
full=X.col_join(D)
assert full.T*split*full==gram
pure=X.col_join(s.zeros(2))
dsz=(pure.T*split*full)[0,1]-(pure.T*split*full)[1,0]
assert s.expand(dsz-(pair-pair.T)[0,1])==0
R=A.row_join(A.inv().T/2)
assert s.simplify(R*split*R.T)==s.eye(2)
C=s.Matrix([[1,0],[t**3,t**9]])
assert s.expand((A*X*C).det()-t**9*X.det())==0
assert s.expand(sum(e**2 for e in A*X*C)-(Z[0]+Z[1])/2)==0
target=s.Matrix([[1,2],[3,4]])
for B in (target,target*2,target*7):
    D0=B.inv().T
    assert B.T*D0==(B.T*D0).T and D0.det()!=0
rank_one=s.Matrix([[1,2],[2,4]])
assert rank_one.det()==0 and rank_one.T==rank_one
coeff=s.Matrix([[s.Poly(e,t).nth(i) for e in G.inv()] for i in range(3)])
assert coeff.rank()==3
# The charge Gram matrices of a returning multiple in the split torus.
Y=X-mu*G.inv()*D
assert s.simplify(Y.T*D+D.T*Y-gram+2*mu*D.T*G.inv()*D)==s.zeros(2)
assert 4*(13-1)+3==51 and 2*(26-1)+3==53 and 2*(24-1)<50
print("Both projection signs, exterior and symmetric ranks, torus density and norm losses passed.")

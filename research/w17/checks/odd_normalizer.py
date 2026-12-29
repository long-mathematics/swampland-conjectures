"""Odd internal rotations with common external reflection in the IIA island."""
from itertools import product
import sympy as sy
from frame import K, A as J, C, L, M, G, g, R, S, theta, tt, even, odd
from frame import affine, trans, cliff, integral, H as mukai


I = sy.eye(5)
roots = I[:4,:]-I[1:,:]
to_simple = C.inv()*roots
p = (3,0,2,4,1)
s = (4,3,2,0,1)
l = (0,3,2,4,1)
lam = to_simple*(I[:,2]-sy.ones(5,1)/5)
assert (lam.T*C*lam)[0] == sy.Rational(4,5)
def mat(a):
    return to_simple*I[:,list(a)]*roots.T

def lift(D, a):
    j = 0
    out = sy.eye(16)
    for _ in range(3):
        j = a.index(j)
        out *= cliff(D*to_simple*(I[:,0]-I[:,j]))
    assert a[0] == j
    return out

P,Q,T = map(mat,[p,s,l])
r = mat((1,2,3,4,0))
assert P*r == r**2*P and T*P == Q*T and T.det() == 1
assert all(H*lam==lam for H in (P,Q,T))
assert all((X-sy.eye(4)).rank()==3 and X.det()==-1 for X in (P,Q))
assert R*K == K*r and R*J == J
rho = sy.Matrix([2,0,0,4])
assert Q*rho == sy.Matrix([4,0,0,-2]) and integral((Q*rho-2*rho)/5)

frame = K.row_join(J)
split = lambda a,b: frame*sy.diag(a,b)*frame.inv()
V = split(P,Q)
diag = split(Q,Q)
U0 = lift(K,p)*lift(J,s)
U = -U0
geom = lift(K,s)*lift(J,s)
assert geom[0,0] == 1
assert diag[:4,4:] == sy.zeros(4) and diag[:4,:4] == Q
# l=(3 4 1) on positive roots alone
Lt = sy.eye(16)
for j in [1,4]:
    Lt *= cliff(K*to_simple*(I[:,3]-I[:,j]))
assert Lt*U0 == geom*Lt
for V1,U1 in [(V,U),(diag,geom),(split(T,sy.eye(4)),Lt)]:
    assert integral(V1) and V1.T*L*V1 == L
    for y in sy.eye(8).columnspace():
        assert cliff(V1*y)*U1 == U1*cliff(y)
assert V*R == R**2*V and U*S == S**2*U
assert U.T*mukai*U == -mukai
assert U**4 == sy.eye(16) and V**4 == sy.eye(8)
assert (U*tt-tt)/5 == M*sy.Matrix([1,-1,0,-1,0,1,-1,1])
assert not integral((U0*tt-tt)/5)
Gp = trans(theta)*sy.diag(V,U.extract(even,even))*trans(-theta)
assert integral(Gp)
u = sy.zeros(8,1).col_join(sy.Matrix([0,1,0,1,2,2,3,2])/5)
W = affine(Gp,u)
assert integral(W**4) and (W**4)[:16,:16]==sy.eye(16)
dv = W*g*W.inv()-g**2
assert dv[:,:16]==sy.zeros(17,16)
assert list(dv[:,16])==[0,0,0,-2,0,0,0,2,1,2,-2,2,2,-2,2,-2,0]
print("The matched sign reverses theta. The opposite sign gives an integral affine normalizer.")
def spectra(hand):
    return sorted(sum(a*b for a,b in zip(e,[4,2,1,1]))%16
                  for e in product((-1,1),repeat=4) if sy.prod(e)==hand)

A,B = spectra(1),spectra(-1)
assert A == [2,2,4,8,8,12,14,14] and B == [0,0,4,6,6,10,10,12]
assert sorted((i+8)%16 for i in A)==B
assert 0 in B and 0 not in A
vector = [8,8,4,12,2,14,2,14]
trace = lambda xs: sy.expand(sum(sy.cos(i*sy.pi/8) for i in xs))
v=2*sy.sqrt(2)-2
assert trace(A)==trace(vector)==v and trace(B)==-v
assert sy.expand((v-trace(B))*(v+trace(A)))==48-32*sy.sqrt(2)
assert (v+trace(B))==0 and (v-trace(A))==0
# The first massive chiral character is 44+84-128 of Spin(9).
# The extra left sign makes the spinor contribution positive.
from itertools import combinations
nine = vector+[0]
sym2 = trace([a+b for i,a in enumerate(nine) for b in nine[i:]])-1
ext3 = trace([sum(xs) for xs in combinations(nine,3)])
gamma = (trace(nine)-1)*trace(A+B)
assert sy.simplify(sym2+ext3+gamma) == 0
# For each n check all possible fixed labels. g^j W are conjugated by g^(-j).
for n in range(1,151):
    labels = [t for t in range(-n,n+1) if (t-n)%5==0]
    assert [t for t in labels if t*t==n*n]==([-n,n] if n%5==0 else [n])
    assert all(2*(n*n-t*t)%5==0 for t in labels)
for j in range(5):
    assert r**j*P==r**(-j)*P*r**j
    err = (g**(-j)*W*g**j)*(g**j*W).inv()
    assert integral(err) and err[:16,:16]==sy.eye(16)
print("Spin traces, level-one cancellation, orbit projection and fixed labels passed.")

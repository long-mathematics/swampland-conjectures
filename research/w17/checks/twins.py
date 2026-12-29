"""Two half-turns in the order-five island, in ambient A4 coordinates."""
from itertools import product
from sympy import Matrix, eye, diag, zeros
import frame as f

def vec(*args):
    return Matrix(args)

def perm(*p):
    return eye(5)[:, [i-1 for i in p]]

def simple(v):
    assert sum(v)==0
    return Matrix([sum(v[:i]) for i in range(1,5)])

R=perm(2,3,4,5,1)
P=perm(5,4,3,2,1)
D=perm(2,1,3,5,4)
sigma=perm(2,4,5,3,1)
rho=vec(2,-2,0,4,-4)
m=vec(1,1,0,-1,-1)
alpha=vec(1,-1,0,0,0)
v=rho/5
y=v-alpha
assert simple(rho)==f.rho and simple(m)==f.m
assert R**5==sigma**5==D**2==P**2==eye(5)
assert P*R*P==R**4 and P.det()==D.det()==R.det()==1
assert (eye(5)-D).rank()==(eye(5)-P).rank()==2
assert D*m==m and D*v==-v and D*y==-y
assert (rho.dot(alpha),5*v.dot(y),y.dot(y)/2)==(4,4,1)

def refl(z):
    return eye(8)-2*z*z.T*f.L/(z.T*f.L*z)[0]

a,b=f.K*vec(1,1,1,1),f.K*vec(0,1,1,0)
x,z=f.A[:,0],f.A[:,3]
V=refl(a)*refl(b)*refl(x)*refl(z)
U=-f.cliff(a)*f.cliff(b)*f.cliff(x)*f.cliff(z)
assert U**2==eye(16) and V**2==eye(8)
assert U*f.S*U==f.S**4
ts=3*(f.tt+U*f.tt)
assert U*ts==ts and f.integral((ts-f.tt)/5)
assert f.integral((ts-f.S*ts)/5)
W=f.trans(f.theta)*diag(V,U.extract(f.even,f.even))*f.trans(-f.theta)
H=f.affine(W,zeros(16,1))
assert f.integral(H) and H**2==eye(17) and H*f.g*H==f.g.inv()
def tor(t):
    return f.affine(eye(16),f.trans(f.theta)*(f.A*simple(t)).col_join(zeros(8,1)))
for t in (alpha,y):
    assert H*tor(t)*H==tor(-t)
    assert tor(t/2)*H*tor(-t/2)==tor(t)*H
    assert tor(t)*f.g==f.g*tor(t)
print("Parent affine actions invert both shifts. An invariant theta representative exists.")

# Basis columns for E in simple coordinates, dual to E* with the Cartan pairing.
B=Matrix([[5,0,3,3],[0,5,4,2],[0,0,1,0],[0,0,0,1]])
B=B.col_join(-Matrix([[1]*4])*B)/5
J=Matrix.hstack(*(simple(t) for t in B.columnspace()))
coords=lambda t:J.inv()*simple(t)
assert 25*abs(J.det())==1
assert f.integral(J.inv()*f.C.inv()) and f.integral(coords(v))
assert all(f.integral(tor(5*t)) for t in B.columnspace())
assert not f.integral(tor(m)) and f.integral(coords(m))
assert f.integral(B.T*m) and m.dot(m)==4
assert all(f.integral(coords(S*t)) for S in [D,sigma] for t in B.columnspace())
assert f.integral(coords(sigma*m-m)/5)
for t,rank in ((alpha,2),(y,4)):
    orbit=Matrix.hstack(*[sigma**i*t for i in range(4)])
    A=Matrix.hstack(*[coords(w) for w in orbit.columnspace()])
    assert f.integral(A)
    assert len({tuple(int(j)%5 for j in A*Matrix(b)) for b in product(range(5),repeat=4)})==5**rank
    for i in range(4):
        L=sigma**i*D*sigma**(-i)
        assert [k for k in range(5) if f.integral(coords((eye(5)+L)*(orbit[:,i]+k*m))/5)]==[0]
    print("Rank",rank,"on fifth torsion. Pairings with Q in fifths",[z%5 for z in m.T*orbit])

# F=(C5 x C10) semidirect C2. Audit two-cocycle and conjugacy classes.
elts=list(product(range(5),range(10),range(2)))
def mul(u,v):
    a,b,e=u
    j,k,d=v
    return ((a+(-1)**e*j)%5,(b+(-1)**e*k)%10,e^d)
def eps(u,v):
    return u[0]*(-1)**u[2]*v[1]%5
def conj(u,v):
    a,b,e=u
    i=(-1)**(1-e)
    return mul(mul(u,v),(i*a%5,i*b%10,e))
for u in elts:
    for t in elts:
        ut=mul(u,t)
        for w in elts:
            assert (eps(u,t)+eps(ut,w)-eps(t,w)-eps(u,mul(t,w)))%5==0
for i in (0,1):
    h=(0,i,1)
    assert {conj(u,h) for u in elts}=={u for u in elts if u[2] and u[1]%2==i}
    assert all(eps(u,h)==eps(h,u) for u in elts if mul(h,u)==mul(u,h))
for k in range(5):
    assert (eps((k,0,0),(0,1,0))-eps((0,1,0),(k,0,0))+k*rho.dot(alpha))%5==0
for t in [alpha,y]:
    assert f.integral(simple(5*t))
    for k,j in product(range(5),repeat=2):
        d=k*v+j*t
        assert (5*d.dot(d)/2).is_integer
        assert (5*v.dot(d)).is_integer and (5*t.dot(d)).is_integer
print("100 elements, two reflection classes, 10^6 cocycle identities, all shift tests passed.")

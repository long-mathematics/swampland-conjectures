"""Cyclic braids, repeated local monodromy, and a competing twisted product."""
from frame import (sy,A,C,L,M,S,Sp,R,G,g,k,m,rho,tt,x,w,Z,even,theta,
                   affine,trans,integral,cliff,ev,od,smith_normal_form)
from itertools import product
from collections import Counter

b=M[:,[0,1,2,4]]*x[4:,0]+2*k
assert list(od(b))==[-1,-1,2,0,-1,0,0,0]
u=5*Z*b
zero=sy.zeros(16,1)
Id=sy.eye(17)
def rr(a):
    return sy.zeros(8,1).col_join(ev(a).T)
def graph(y):
    return trans(theta)*y.col_join(sy.zeros(8,1))
def orbit(f):
    H=[g**i*f*g**(-i) for i in range(5)]
    p=Id
    for a in H:
        p=p*a
    assert p==(f*g)**5*g**-5
    assert p[:16,:16]==sy.eye(16)
    return p
def closed(p):
    return integral(g*p*g.inv()-p)

# Positive Artin cycle and its fifth power on the free group.
def reduce_word(w):
    stack=[]
    for j in w:
        if stack and stack[-1]==-j:
            stack.pop()
        else:
            stack.append(j)
    return stack
def inv(w):
    return [-x for x in reversed(w)]
def beta(w):
    for i in (4,3,2,1):
        D={i:[i+1],i+1:[-i-1,i,i+1]}
        w=reduce_word([a for j in w for a in
                       (D.get(j,[j]) if j>0 else inv(D.get(-j,[-j])))])
    return w
word=[1,2,3,4,5]
assert beta(word)==word
for i in word:
    assert beta([i])==([i+1] if i<5 else reduce_word(inv(word)+[1]+word))
    y=[i]
    for a in range(5):
        y=beta(y)
    assert y==reduce_word(inv(word)+[i]+word)

N=sum((R**i for i in range(5)),sy.zeros(8))
assert N*A==5*A and N==A*N[:4,:]
assert integral(rr(cliff(w)*Z*b)-graph(x))
def powers(z,v,r):
    y=N*z
    f=affine(trans(b),z.col_join(v))
    p=orbit(f**r)
    extra=rr(cliff(r*w+r*r*y)*Z*b)
    assert p[:16,16]==graph(r*y)+extra
    assert closed(p)==integral(cliff(r*r*y)*b)
    assert closed(p)==integral(f**r*p*f**(-r)-p)
    return p
# The translation formula is affine linear in the seed translation for fixed r.
for z in [zero]+list(sy.eye(16).columnspace()):
    for r in [1,2]:
        powers(z[:8,:]/7,z[8:,:]/7,r)

B=trans(b)[8:,:8]*A
assert list(abs(j) for j in smith_normal_form(B,domain=sy.ZZ).diagonal())==[1,1,1,4]
T=sy.Matrix.hstack(*[ev(cliff(A[:,i])*tt).T for i in range(4)])
U=sy.Matrix.hstack(*[ev(cliff(A[:,i])*u).T for i in range(4)])
pi=sy.Matrix.vstack(rho.T*C,m.T*C)
D=sy.Matrix([[1,4,1,2],[1,1,0,3]])
assert (D[0,:]+pi[0,:]-2*pi[1,:])%5==sy.zeros(1,4)
def as_tuple(M,v):
    return tuple((M*v)%5)
R0={}
for a in product(range(5),repeat=4):
    v=sy.Matrix(a)
    t=as_tuple(T,v)
    assert R0.setdefault(t,as_tuple(pi,v))==as_tuple(pi,v)
assert len(R0)==25
for i in range(4):
    assert R0[tuple(U[:,i]%5)]==tuple(D[:,i])
assert tuple(pi*m%5)==(0,4)
dist=Counter()
for a in product(range(5),repeat=4):
    s=sy.Matrix(a)
    L0=pi*(s+4*m)
    L1=D*s
    values=[tuple((r*(L0+r*L1))%5) for r in (1,2,3,4)]
    dist[values.count((0,0))]+=1
    p,q=values[:2]
    assert (4*p[1]-q[1]-p[0])%5==2
    if p==(0,0):
        assert q[1]==3
    if not p[0] and not q[0] and q[1]==2*p[1]%5:
        assert p==(0,1)
assert dist=={0:525,1:100}
print("Cyclic braid closure, 625 dressing residues and the two-rank identity passed.")

# Integral change of frame and twisted addition.
v=sy.eye(8)
h=sy.eye(16)
for j in (2,3,1,4):
    t=A[:,j-1]
    v=v*(sy.eye(8)+t*t.T*L)
    h=h*cliff(t)
assert h*S==S*h and v*R==R*v
assert v**5==sy.eye(8) and h**5==sy.eye(16)
assert all(h*cliff(t)==cliff(v*t)*h for t in sy.eye(8).columnspace())
delta=(tt+u-h*tt)/5
assert integral(delta) and integral((h*u-u)/5)
assert list(od(delta))==[-1,1,1,0,-1,0,-1,0]
def rotate(v,h,d):
    return affine(trans(d)*sy.diag(v,h.extract(even,even)),zero)
J=rotate(v,h,delta)
assert J**5==Id
def comm(q):
    return q*g*q.inv()*g.inv()
F=[comm(J**r) for r in range(6)]
assert F[1][:16,:16]==trans(b)
assert F[1][:8,16]==(v*w-w)/5
assert not integral(F[1][:8,16]) and F[5]==Id
for r in range(6):
    W=sum((h**j*b for j in range(r)),zero)
    assert F[r][:16,:16]==trans(W)
    assert integral(Z*(W-r*b))
    assert integral(orbit(F[r])-Id)
    assert closed(orbit(F[1]**r))
    assert integral(orbit(F[1]**r)-Id)==(r%5 in (0,1))
    for s in range(6):
        assert F[(r+s)%5]==J**r*F[s]*J**-r*F[r]
    d=(tt+r*u-h**r*tt)/5
    assert integral(d)
    Jr=rotate(v**r,h**r,d)
    H=comm(Jr)
    assert H[:16,:16]==trans(r*b) and integral(orbit(H)-Id)
    if r==2:
        assert not integral(H[:8,16]-(F[1]**2)[:8,16])
print("Order-five conjugation screens every twisted rank. Ordinary repetition does not.")

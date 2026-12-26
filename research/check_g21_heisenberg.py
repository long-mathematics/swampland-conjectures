"""Independent test of the integral obstruction in the G21 spectrum draft.

Standard-library only. Use pairs a+b*zeta in the original covering coordinates.
Basis conversion is postponed until the determinant or cochain is evaluated.
"""
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
from itertools import combinations
from fractions import Fraction as F
from functools import lru_cache
def mul(a,b):
    x,y=a; z,t=b
    return x*z-y*t,x*t+y*z-y*t
def plus(a,b):
    return (a[0]+b[0],a[1]+b[1])
def minus(a,b):
    return (a[0]-b[0],a[1]-b[1])
def A(x,y):
    return tuple(map(plus,x,y))
def D(x,y):
    return tuple(map(minus,x,y))
def M(c,x):
    return tuple(mul(c,v) for v in x)
Z=(0,0)
one=(1,0)
z=(0,1)
pi=minus(z,one)
q=(F(-2,3),F(-1,3))
assert mul(pi,q)==one
x=(one,one,one)
a=(Z,pi,Z)
b=(Z,Z,pi)
basis=[x,a,b]+[M(pi,u) for u in [x,a,b]]
def coordinates(X):
    c=X[0],mul(q,minus(X[1],X[0])),mul(q,minus(X[2],X[0]))
    return tuple(i+j for i,j in c)+tuple(j for i,j in c)
for i,u in enumerate(basis):
    assert coordinates(u)==tuple(int(i==j) for j in range(6))
tr={'p':(Z,Z,(2,0)), 'h':(q,q,q), 'z':(Z,Z,Z)}
@lru_cache(None)
def move(g,X=(Z,Z,Z),aff=False):
    for l in g[::-1]:
        if l=='z': X=M(z,X)
        elif l=='h': X=X[0],mul(z,X[1]),mul(mul(z,z),X[2])
        elif l=='p': X=(X[2],X[0],X[1])
        if aff: X=A(X,tr[l])
    return X
def t(g):
    return move(g,aff=True)
def det(u,v,w):
    s=Z
    for i in range(3):
        s=plus(s,mul(u[i],minus(mul(v[i-2],w[i-1]),mul(v[i-1],w[i-2]))))
    return s
letters=['h','p','ph','phh']
residues=[]
for l in letters:
    w=M(pi,t(l))
    # convert standard coordinate determinant to basis determinant
    cube = coordinates(t(l*3))
    assert all(x == int(x) for x in cube)
    value = mul(mul(q,q),det(w,move(l,w),move(l*2,w)))[1]%3
    residues.append(value)
    print(l, tuple(map(int,cube)), value)
assert residues == [2,2,1,1]
# Evaluate the integer relation on one unknown at a time.
coeff={4:1,5:1,6:1,13:-1,14:-1,40:-1,45:1,46:-1,47:-1,50:-1,54:-1,67:-2,70:-1,71:1,74:1,75:1,79:1,81:-1,82:-1,83:1,84:1}
assert sum(coeff[81+i]*v for i,v in enumerate(residues))%3==1
for vi in range(33):
    def beta(y,u):
        if vi>=15: return 0
        a,b=list(combinations(range(6),2))[vi]
        r,s=coordinates(y),coordinates(u)
        return r[a]*s[b]-r[b]*s[a]
    def ell(g,X):
        if vi<15: return 0
        idx,j=divmod(vi-15,6)
        return sum(coordinates(move(g[k+1:],X))[j] for k,c in enumerate(g) if c=='phz'[idx])
    rows=[]
    for m in 'phz':
        for X in basis:
            for Y in basis:
                if X==Y:break
                rows.append(beta(move(m,X),move(m,Y))-beta(X,Y))
    for g,h in [('ppp',''),('hhh',''),('zzz',''),('hp','phz'),('zh','hz'),('zp','pz')]:
        d=D(t(g),t(h))
        for X in basis:
            assert move(g,X)==move(h,X)
            rows.append(ell(g,X)-ell(h,X)-beta(d,move(h,X)))
    rows+=[ell(g,t(g*3)) for g in letters]
    assert len(rows)==85 and sum(rows[k]*i for k,i in coeff.items())==0
print('all 33 independent column checks passed')
from itertools import product
words=['p'*i+'h'*j+'z'*k for i,j,k in product(range(3),repeat=3)]
def mod3(v):
    assert all(i==int(i) for i in v)
    return tuple(int(x%3) for x in v)
@lru_cache(None)
def reduced(u):
    v=coordinates(u)
    return mod3(v[:3]),mod3(v[3:])
def bar_det(u,v,w):
    return sum(u[i]*(v[i-2]*w[i-1]-v[i-1]*w[i-2]) for i in range(3))
@lru_cache(None)
def low(g,v):
    return reduced(move(g,v))[0]
@lru_cache(None)
def vg(g):
    return M(pi,t(g))
@lru_cache(None)
def tri(v):
    return A(A(M((v[0],0),basis[0]),M((v[1],0),basis[1])),M((v[2],0),basis[2]))
@lru_cache(None)
def JJ(g,v,w,sign=1):
    a,b=reduced(v)
    c,d=reduced(w)
    return bar_det(b,a,low(g,w))+sign*bar_det(a,low(g,tri(d)),low(g,w))
def R(G,H,K,sign=1):
    # u,v,w are the transported columns of D.
    J = lambda a,b,c: JJ(a,b,c,sign)
    g,r=G;h,s=H;k,t=K
    u,v,w=r,move(g,s),move(g+h,t)
    dd=mul(mul(q,q),det(u,v,w))[1]%3
    return (dd+J(h,s,t)-J(g+h,A(u,v),t)+J(g,r,A(s,move(h,t)))-J(g,r,s))%3

# Regression against the erroneous negative sign in the old private note.
example=(('h',vg('h')),('',M(pi,basis[1])),('p',vg('p')))
assert R(*example,sign=-1)==2 and R(*example)==0
for g,h in product(words,repeat=2):
    a,b=(g,vg(g)),(h,vg(h))
    for d in basis:
        c=('',M(pi,d))
        assert R(a,b,c)==R(a,c,b)==R(c,a,b)==0
print('13,122 mixed triples and sign regression pass')

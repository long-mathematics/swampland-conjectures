"""Exact check of the affine Heisenberg calculation in geometry.md.
Eisenstein integers a+b*zeta are stored as pairs (a,b).
Use Python 3 with assertions enabled. No external packages are needed.
"""
from itertools import product
from fractions import Fraction as F
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):
 a,b=x;c,d=y;return a*c-b*d, a*d+b*c-b*d
def inv(x):
 a,b=x;n=a*a-a*b+b*b
 return F(a-b,n),F(-b,n)
def conj(x):
 a,b=x;return a-b,-b
Z=(0,0);E=(1,0);W=(0,1);pi=(-1,1);om=((1,0),W,(-1,-1))
def sm(v):return sum(x for x,y in v),sum(y for x,y in v)
# transposes
def T(A):return tuple(zip(*A))
def mv(A,v):return tuple(sm([mul(x,y) for x,y in zip(r,v)]) for r in A)
def mm(A,B):return T([mv(A,v) for v in T(B)])
def scal(c,A):return tuple(tuple(mul(c,b) for b in r) for r in A)
def star(A):return tuple(tuple(conj(b) for b in r) for r in A)
def mat(fun):return tuple(tuple(fun(i,j) for j in range(3)) for i in range(3))
I=mat(lambda i,j:E if i==j else Z)
def inverse(M):
 a=[list(r)+list(s) for r,s in zip(M,I)]
 for i in range(3):
  j=next(j for j in range(i,3) if a[j][i]!=Z)
  a[i],a[j]=a[j],a[i]
  a[i]=[mul(inv(a[i][i]),b) for b in a[i]]
  for j in range(3):
   if j!=i:a[j]=[add(v,mul(mul((-1,0),a[j][i]),u)) for u,v in zip(a[i],a[j])]
 return tuple(tuple(r[3:]) for r in a)
P=mat(lambda i,j:E if (i-j)%3==1 else Z)
D=mat(lambda i,j:om[i] if i==j else Z)
Q=mat(lambda i,j:om[int(i==j==0)] if i==j else Z)
def powm(A,k):
 M=I
 for _ in range(k):M=mm(A,M)
 return M
G={scal(om[c],mm(powm(P,a),powm(D,b))):(a,b,c) for a,b,c in product(range(3),repeat=3)}
def red(A):
 if any(a.denominator!=1 or b.denominator!=1 for r in A for a,b in r):return None
 return tuple(tuple(int(a+b)%3 for a,b in r) for r in A)
def vadd(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def vsub(x,y):return tuple((a-b)%3 for a,b in zip(x,y))
def act(M,x):return tuple(sum(a*b for a,b in zip(r,x))%3 for r in M)
def evalc(g,h,x,y,a,b):
 v=O
 for _ in range(b):v=vadd(y,act(h,v))
 for _ in range(a):v=vadd(x,act(g,v))
 return v
M=list(product(range(3),repeat=3));O=M[0]
for n,B in enumerate([I,T(((E,Z,(-1,0)),(Z,E,(-1,0)),(Z,Z,pi))),T(((E,E,E),(Z,pi,Z),(Z,Z,pi))),T(((E,E,E),(Z,pi,mul((-1,0),pi)),(Z,Z,mul(pi,pi))))]):
 U=inverse(B);g=red(mm(U,mm(P,B)));h=red(mm(U,mm(D,B)))
 C=[(x,y) for x in M for y in M if evalc(g,h,x,y,3,0)==evalc(g,h,x,y,0,3)==O and vadd(x,act(g,y))==vadd(y,act(h,x))]
 eq=[(vsub(act(g,v),v),vsub(act(h,v),v)) for v in M]
 def rep(x,y):return min((vadd(x,u),vadd(y,v)) for u,v in eq)
 assert len(G)==27
 # Each cocycle is checked directly, including every coboundary translate.
 todo=set(C)
 assert len(set(rep(x,y) for x,y in C))==[3,27,27,3][n]
 steps=[]
 for j in range(3):
  R=powm(Q,j)
  m=red(mm(U,mm(R,star(B))))
  if m is None:continue
  assert red(mm(inverse(star(B)),mm(inverse(R),B))) is not None
  Ri=inverse(R)
  a,b,c=G[mm(R,mm(star(P),Ri))]
  d,e,f=G[mm(R,mm(star(D),Ri))]
  # t(R bar(g) R^-1) + ((R bar(g) R^-1)-1)*u
  # must match s*m*t(g).  Both signs include the factor pi/bar(pi).
  for s in [1,-1]:
   for x,y in todo.copy():
    xp=act(m,x);yp=act(m,y)
    if s<0:xp=vsub(O,xp);yp=vsub(O,yp)
    if any(xp==evalc(g,h,vadd(x,u),vadd(y,v),a,b) and
           yp==evalc(g,h,vadd(x,u),vadd(y,v),d,e) for u,v in eq):
     todo.remove((x,y))
  steps.append(len(todo))
 print('lattice', n, 'cocycles',len(C), 'classes', len(set(rep(x,y) for x,y in C)), 'remaining',steps)
 assert not todo

from math import gcd, isqrt
for fundamental in (-3,-4):
 for f in range(1,5):
  disc=fundamental*f*f
  for a in range(1,isqrt((-disc)//3)+1):
   for b in range(-a,a+1):
    c,r=divmod(b*b-disc,4*a)
    if r==0 and a<=c and gcd(a,b,c)==1:
     assert b==0 or abs(b)==a or a==c
print("All eight reduced-form tests passed.")

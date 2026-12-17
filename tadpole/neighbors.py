"""Exhaust the specified one- and two-move corrections to G_*."""
from sextic import D,full,exact,opp
import itertools as it
import numpy as np
from scipy.sparse import csr_matrix
from collections import defaultdict
from sympy import isprime
p,r,u=2113,152,1047
assert isprime(p) and (r**3-2)%p==(u**4-u**2+1)%p==0
M=[a for a in it.product(range(5),repeat=6) if sum(a)==12]
I={a:i for i,a in enumerate(M)}
def terms(desc):
 typ,a,h=desc
 if typ=='C':
  sign=(-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
  for b in it.product(range(5),repeat=3):
   e=[0]*6
   for i in range(3):e[a[2*i]],e[a[2*i+1]]=4-b[i],b[i]
   yield tuple(e),sign*pow(u,sum((2*x+1)*(y+1) for x,y in zip(h,b)),p)%p
 else:
  for d,f,j,k in it.product(range(2),repeat=4):
   e=[0]*6
   for i,(v,w) in enumerate([(d,j),(f,k)]):
    b,c,l=a[i*3:i*3+3]
    e[b],e[c],e[l]=3-2*v,v+3*(1-w),v+3*w
   yield tuple(e),3*r**(2+d+f)*u**3*(-1)**(j+k)*pow(u,2*sum(z*(e[a[3*i+2]]+1) for i,z in enumerate(h)),p)%p
A,B,C=zip(*((j,I[e],v) for j,t in enumerate(D[1:]) for e,v in terms(t)))
X=csr_matrix((C,(A,B)),shape=(6480,len(I)),dtype=np.int64)
del A,B,C
q,z=exact(full)
w=np.asarray(np.sign(full)@X[np.abs(full)-1]).ravel()%p
assert all(w[i]==sum(x*r**(k//4)*u**(k%4) for k,x in enumerate(z.get(opp(a),[])))%p for i,a in enumerate(M))
def center(a):return (a+p//2)%p-p//2
d=center(-(X@w[::-1]))
def gram(A,B):
 g=np.empty((A.shape[0],B.shape[0]),dtype=np.int16)
 for i in range(0,len(g),100):
  g[i:i+100]=center(-(A[i:i+100]@B[:,::-1].T).toarray())
 return g
C,T=X[:3240],X[3240:]
g=gram(C,C)
assert set(np.unique(g))=={-25,-1,5,125} and np.all(np.diag(g)==125)
a=d[:3240]
z=125+a[:,None]-a[None,:]-g
np.fill_diagonal(z,9999)
assert z.min()==-6
I,J=np.where(z<=48)
delta=z[I,J]
order=np.argsort(delta)
I=I[order];J=J[order];delta=delta[order]
assert len(I)==6124
checked=0
for m,(i,j,h) in enumerate(zip(I,J,delta)):
 end=np.searchsorted(delta,42-h,side='right')
 if end<=m:break
 k,l=I[m:end],J[m:end]
 w=h+delta[m:end]+g[i,k]+g[j,l]-g[i,l]-g[j,k]
 assert np.all(w>-18)
 checked+=len(w)
assert checked==71206
print('plane differences retained',len(I),'unordered pairs checked',checked)
del g,z
g=gram(T,T)
assert np.all(np.diag(g)==576)
a=d[3240:]
assert 288-max(abs(a))==126
for s in (1,-1):
 z=576-abs(a[:,None]+s*a[None,:])+s*g
 if s==-1:np.fill_diagonal(z,9999)
 print('two T signs',s,'minimum increment times six',int(z.min()))
 assert z.min()==(126 if s==1 else 78)
g=gram(T,C)
print('maximum absolute T-plane pairing times six',int(np.max(abs(g))))
assert np.max(abs(g))==24

"""Exact sextic certificates. Python 3, NumPy. No search data needed."""
from itertools import product,permutations
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
def match(a):
 if not a:yield ();return
 for x in a[1:]:
  for w in match([j for j in a[1:] if j!=x]):yield (a[0],x)+w
D=[None]+[('C',a,h) for a in match(list(range(6))) for h in product(range(6),repeat=3)]
D+=[('T',a,h) for a in permutations(range(6)) if a[1]<a[2] and a[4]<a[5] and 0 in a[:3] for h in product(range(6),repeat=2)]
# basis index 4i+j means r^i u^j, with r^3=2 and u^4=u^2-1
@lru_cache(None)
def red(i,j):
 if i>=3:return tuple(2*x for x in red(i-3,j))
 if j>=4:return tuple(x-y for x,y in zip(red(i,j-2),red(i,j-4)))
 return tuple(int(k==4*i+j) for k in range(12))
def mul(x,y):
 v=[0]*12
 for i,a in enumerate(x):
  if a:
   for j,b in enumerate(y):
    if b:
     for k,w in enumerate(red(i//4+j//4,i%4+j%4)):v[k]+=a*b*w
 return v
def add(z,x,k=1):
 for i,w in enumerate(x):z[i]+=k*w
def opp(a):return tuple(4-x for x in a)
def exact(v):
 Z=defaultdict(lambda:[0]*12)
 assert sum(1 if x>0 else -1 for x in v if abs(x)<=3240)%6==3
 for label in v:
  typ,a,h=D[abs(label)]
  sign=1 if label>0 else -1
  if typ=='C':
   sign*=(-1)**sum(a[j]>a[k] for j in range(6) for k in range(j+1,6))
   for i,j,k in product(range(5),repeat=3):
    b=[4-i,i,4-j,j,4-k,k]
    q=sum((2*x+1)*(y+1) for x,y in zip(h,(i,j,k)))
    add(Z[tuple(b[a.index(l)] for l in range(6))],red(0,q),sign)
  else:
   pieces=[(3,3,0,0,1),(3,0,3,0,-1),(1,4,1,1,1),(1,1,4,1,-1)]
   for x,y in product(pieces,repeat=2):
    b=x[:3]+y[:3]
    q=3+2*(h[0]*(x[2]+1)+h[1]*(y[2]+1))
    add(Z[tuple(b[a.index(l)] for l in range(6))],red(2+x[3]+y[3],q),3*x[4]*y[4]*sign)
 soc=[0]*12
 for a in list(Z):add(soc,mul(Z[a],Z.get(opp(a),[0]*12)))
 assert not any(soc[1:])
 return F(-soc[0],12),{opp(a):x for a,x in Z.items() if any(x)}
B=[a for a in product(range(5),repeat=6) if sum(a)==6]
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def mat(z,p,r,u):
 assert (r**3-2)%p==(u**4-u**2+1)%p==0
 d={a:sum(w*r**(k//4)*u**(k%4) for k,w in enumerate(x))%p for a,x in z.items()}
 return np.array([[d.get(plus(x,y),0) for x in B] for y in B],dtype=np.int64),d
def gauss(A,p):
 a=A.copy();d=1;k=0
 for j in range(len(a)):
  i=next((i for i in range(k,len(a)) if a[i,j]),None)
  if i is None:continue
  if i!=k:a[[k,i]]=a[[i,k]];d=-d
  d=d*int(a[k,j])%p
  a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
  a[k+1:,j:]=(a[k+1:,j:]-a[k+1:,j,None]*a[k,j:])%p
  k+=1
 return k,d if k==len(a) else 0
full=[5610, -5957, 4306, -3686, 438, 1128, 508, -6430, 237, -631, 1296, 1870, 227, 616, 1796, 1844, -1930, 1868, 505, 1711, -1920, -1719, -1707, -1709, 1817, -1167, -330, -1741, -561, -1651]
budget=[5610, -5957, 4306, -3686, -6430, 227, 237, -241, 247, 282, -330, -340, 438, 448, 458, 460, 487, 503, 508, -561, 592, 1128, -1149, -1167, 1212, -1251, 1296, -1741, 1776, 1796, 1799, 1800, -1825, -1846, 1860, -1899, -1930, 1944]
deg=[-6443,-5356,-4802,-2902,-1741,1819,1879,2869,2929,2989,3241,3537,5342]
def check():
 for v,q0,r0,ds in [(full,447,426,[88, 8, 168]),(budget,435,415,[0]*3),(deg,495,425,[0]*3)]:
  q,z=exact(v);print('Q =',q,'terms',len(z))
  assert 4*q==q0
  for args,d0 in zip([(109,57,101),(157,62,22),(229,52,140)],ds):
   H,_=mat(z,*args)
   result=gauss(H,args[0]);assert result==(r0,d0)
   print(args[0],result,flush=True)
if __name__=='__main__':check()

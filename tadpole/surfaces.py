"""Exact cyclotomic charge and modular rank on the degree-24 elliptic model."""
from itertools import permutations, product
from collections import defaultdict
from functools import lru_cache
from sympy import primitive_root
import numpy as np
import subprocess
from weighted import mon,good,enc,b,val
planes=[(i,j,k,l,h,a,d) for i,j,k,l in permutations(range(4)) if i<j
        for h,a,d in product(range(24),range(3),range(2))]
short=[557,747,1445,1517,801,485,1258,166,274,1222,690,582,414,366]
long=[880,162,674,1503,598,1272,66,1620,619,57,89,627,1119,1252,
      738,474,774,38,833,35,1239,1572,1156,1200,509,468,1440]
@lru_cache(None)
def power(k):
 # Cyclotomic polynomial X^16-X^8+1
 if k>=16:return power(k-8)-power(k-16)
 return np.array([int(k==j) for j in range(16)],dtype=np.int64)
def opp(e):return tuple(i-j for i,j in zip((22,22,22,22,1),e))
def terms(v):
 i,j,k,l,h,a,d=v
 sign=(-1)**sum(x>y for t,x in enumerate(v[:4]) for y in v[t+1:4])
 for r,m in product(range(1,24),[1,2]):
  e=[0]*5
  e[i],e[j],e[k],e[l],e[4]=r-1,23-r,8*m-1,11,2-m
  yield tuple(e),sign,((2*h+1)*r+8*(2*a+1)*m+12*(2*d+1))%48
def check(ids,target,rank):
 Z=defaultdict(list)
 for j in ids:
  for e,s,k in terms(planes[j]):
   assert good(e)
   Z[e].append((s,k))
 Q=sum(-2*s*t*power((k+l)%48) for e in list(Z)
       for s,k in Z[e] for t,l in Z[opp(e)])
 assert (Q==target*power(0)).all()
 p=1009;u=pow(int(primitive_root(p)),21,p)
 assert (pow(u,16,p)-pow(u,8,p)+1)%p==0
 val.fill(0)
 for e,L in Z.items():
  val[enc(np.array(opp(e)))]=sum(s*pow(u,k,p) for s,k in L)%p
 G=val[b[:,None]+b[None,:]].astype(np.int32)
 got=int(subprocess.check_output(['./surface_rank'],input=G.tobytes()))
 print('surfaces',len(ids),'Q',int(Q[0]),'u',u,'rank mod 1009',got,flush=True)
 assert got==rank
if __name__=='__main__':
 check([0],92,186)
 check(short,944,2336)
 check(long,2120,3878)

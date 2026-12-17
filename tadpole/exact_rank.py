"""Prove an upper bound on rank by reducing all embeddings at split primes."""
import subprocess
from sympy import primerange, primitive_root
from sextic import *
v=budget
q,z=exact(v)
assert q==F(435,4) and all(not any(x[4:]) for x in z.values())
for a,x in z.items():
 y=[0]*12
 for j,t in enumerate(x[:4]):add(y,red(0,(-j)%12),-t)
 assert y==z[opp(a)]
M=np.array([[z.get(plus(a,b),[0]*12)[:4] for b in B] for a in B],dtype=np.int32)
P=1
args=[]
for p in reversed(list(primerange(13,10000))):
 if p%12!=1:continue
 u=pow(int(primitive_root(p)),(p-1)//12,p)
 for i in (1,5,7,11):args.append([p,pow(u,i,p)])
 P*=p
 if P>1305**208:break
print('split primes',len(args)//4,'product bits',P.bit_length(),flush=True)
assert P>1305**208
a=subprocess.run(['./upper'],input=M.tobytes()+np.array(args,dtype=np.int32).tobytes(),stdout=subprocess.PIPE,check=True)
r=list(map(int,a.stdout.split()))
print(len(r),min(r),max(r))
assert len(r)==len(args) and max(r)==415

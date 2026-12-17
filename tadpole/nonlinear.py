from sextic import *
q,z=exact(deg)
p=109
H,mod=mat(z,p,57,101)
assert q==F(495,4) and gauss(H,p)[0]==425
# The kernel is supported on even exponent vectors. Solve there over Q.
import ast
V=ast.literal_eval(open('kernel.txt').read())
assert all(b in B for b in V)
for a in B:
 out=[0]*12
 for b,x in V.items():
  if plus(a,b) in z:add(out,mul(z[plus(a,b)],x))
 assert not any(out)
def deriv(a):
 # Raw tensor of order k scaled by (-6)^(k-2), after normalizing D2.
 v=1
 b=[]
 for i in a:
  while i>=6:
   v*=i-5
   i-=6
  b.append(i)
 return [v*w for w in z.get(tuple(b),[0]*12)]
def phi(x):return sum(w*57**(i//4)*101**(i%4) for i,w in enumerate(x))%p
# Square of the polynomial representing the null vector
W=defaultdict(lambda:[0]*12)
for a,x in V.items():
 for b,y in V.items():add(W[plus(a,b)],mul(x,y))
out=[0]*12
for a,x in W.items():
 for b,y in V.items():
  u=deriv(plus(a,b))
  if any(u):add(out,mul(mul(x,y),u))
assert not any(out)
# Mixed third derivatives and fourth derivative on the kernel, reduced at 109.
w={a:phi(x) for a,x in W.items() if phi(x)}
def contraction(a):
 return sum(x*phi(deriv(plus(a,b))) for b,x in w.items())%p
L=np.array([contraction(a) for a in B],dtype='int64')
j=next(B.index(a) for a,x in V.items() if phi(x))
ids=[i for i in range(426) if i!=j]
R=np.column_stack((H[np.ix_(ids,ids)],L[ids]))
for i in range(425):
 k=i+np.flatnonzero(R[i:,i])[0]
 R[[i,k]]=R[[k,i]]
 R[i]=R[i]*pow(int(R[i,i]),-1,p)%p
 rows=np.flatnonzero(R[:,i]);rows=rows[rows!=i]
 R[rows]=(R[rows]-R[rows,i,None]*R[i])%p
b=np.zeros(426,dtype='int64');b[ids]=R[:,-1]
assert not np.any((H@b-L)%p)
fourth=sum(x*contraction(a) for a,x in w.items())%p
correction=3*(L@b)%p
print("omitted index, raw fourth, correction, reduced fourth",j,fourth,correction,(fourth-correction)%p)
assert (fourth-correction)%p

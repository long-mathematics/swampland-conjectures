"""Exploratory residual derivatives for the 11-dimensional kernel, only mod 109."""
from sextic import budget,exact,mat,B
import numpy as np
import scipy.sparse as sp
b=np.array(B)
N=len(B)
def kern(A,p):
 A=A.copy()
 piv=[]
 i=0
 for j in range(A.shape[1]):
  ix=np.nonzero(A[i:,j])[0]
  if not len(ix):continue
  k=i+ix[0]; A[[i,k]]=A[[k,i]]
  A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
  a=np.nonzero(A[:,j])[0];a=a[a!=i]
  A[a,j:]=(A[a,j:]-A[a,j,None]*A[i,j:])%p
  piv.append(j);i+=1
  if i==A.shape[0]:break
 free=sorted(set(range(A.shape[1]))-set(piv))
 K=np.zeros((len(free),A.shape[1]),int)
 if len(free):K[:,free]=np.eye(len(free),dtype=int);K[:,piv]=-A[:i,free].T%p
 return K

q,z=exact(budget)
H,z=mat(z,109,57,101)
K=kern(H,109)
assert len(K)==11
# Choose an invertible coordinate complement using pivots in the kernel.
d=len(K);p=109
L=K.copy();ids=[]
for i in range(d):
 j=np.nonzero(L[i])[0][0];ids.append(j)
 L[i]=L[i]*pow(int(L[i,j]),-1,p)%p
 for h in range(i+1,d):L[h]=(L[h]-L[h,j]*L[i])%p
J=np.array([i for i in range(N) if i not in ids])
pn=17**np.arange(6)
U=b@pn
V=(U[:,None]+U[None,:]).flatten()
V,ind=np.unique(V,return_inverse=True)
E=np.array([np.bincount(ind.flatten(),weights=(x[:,None]*y).flatten()) for x in K for y in K],dtype=int)%p
mask=E.any(axis=0);V=V[mask];E=E[:,mask]
print('pair exponents',len(V))
# Base 17 packs exponents without carry through four derivatives.
P=np.zeros(17**6,np.int32)
for a,w in z.items():
 for j in range(6):
  P[a@pn+6*pn[j]]+=w*(a[j]+1)
T=(E@P[V[:,None]+(b@pn)[None,:]])%p
assert not (T@K.T%p).any()
print('cubic zero mod 109')
# Raw fourth derivative contracted against all kernel pairs.
P[:]=0
for a,w in z.items():
 for j in range(6):
  for l in range(j,6):
   P[a@pn+6*pn[j]+6*pn[l]]+=w*(a[j]+1)*(a[l]+1+6*(l==j))
D=np.zeros((len(E),len(E)),int)
for i in range(0,len(V),300):
 G=sp.csr_matrix(P[V[i:i+300,None]+V[None,:]])
 D+=E[:,i:i+300]@(G@E.T)
# Eliminate the complement. Subtract the three mixed contractions.
R=np.hstack([H[np.ix_(J,J)],T[:,J].T]).astype(np.int32)
for j in range(len(J)):
 k=j+np.flatnonzero(R[j:,j])[0];R[[j,k]]=R[[k,j]]
 R[j]=R[j]*pow(int(R[j,j]),-1,p)%p
 idx=np.nonzero(R[:,j])[0];idx=idx[idx!=j]
 R[idx,j:]=(R[idx,j:]-R[idx,j,None]*R[j,j:])%p
assert np.all((H[np.ix_(J,J)]@R[:,len(J):]-T[:,J].T)%p==0)
F=(T[:,J]@R[:,len(J):]%p).reshape((d,)*4)
Q=(D.reshape((d,)*4)-F-F.transpose(0,2,1,3)-F.transpose(0,3,2,1))%p
print('quartic',np.count_nonzero(Q),'radical',len(kern(Q.reshape(d,-1).T,p)),np.count_nonzero(Q,axis=(1,2,3)))
assert not Q.any()

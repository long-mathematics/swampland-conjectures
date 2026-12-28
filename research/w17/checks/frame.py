"""Torus and Clifford conventions. A is the matrix J of the text, C the Cartan matrix.
The magnetic test vector is x=A*m and w=A*rho is the integral shift.
The even and odd polyforms are represented in the full 16-component exterior algebra.
"""
from itertools import product
import sympy as sy
n=4
I=sy.eye(n)
B=I.copy()
for i in range(3): B[i,i+1]=-1
C=B+B.T
K=I.col_join(B)
A=I.col_join(-B.T)
wedges=[]
for i in range(n):
    g=sy.zeros(16)
    for j in range(16):
        if not (j & (1<<i)):
            g[j+(1<<i),j]=(-1)**((j% (1<<i)).bit_count())
    wedges.append(g)
def cliff(v):
    return sum((v[i]*wedges[i].T+v[4+i]*wedges[i] for i in range(4)),sy.zeros(16))
S=sy.eye(16)
for i in range(4): S=S*cliff(K[:,i])
if S**5==-sy.eye(16): S=-S
assert sum((S**i for i in range(5)),sy.zeros(16))==sy.zeros(16)
even=[j for j in range(16) if j.bit_count()%2==0]
odd=[j for j in range(16) if j.bit_count()%2==1]
assert all(S*cliff(A[:,i])==cliff(A[:,i])*S for i in range(4))
rho=sy.Matrix([2,0,0,4])
M=sy.Matrix.hstack(*[sy.eye(16)[:,i] for i in odd])
def pairing(n):
    return sy.Matrix(1<<n,1<<n,lambda a,b:int(a^b==(1<<n)-1)*(-1)**(int(a).bit_count()*(int(a).bit_count()-1)//2+sum((int(b%(1<<i)).bit_count()) for i in range(n) if a&(1<<i))))
H=pairing(4)
tt=M*sy.Matrix([-1,2,0,2,-2,-2,0,-1])
m=sy.Matrix([1,2,2,1])
def q(t):return (t.T*H*t)[0]/2
def ev(t):return t.extract(even,[0]).T
def od(t):return t.extract(odd,[0]).T
def diff(t):return (sy.eye(16)-S)*t/5
a=A[:,0]; w=A*rho; x=A*m
ca=cliff(a);cw=cliff(w);cx=cliff(x)
k=diff(tt);d=cx*k;d3=ca*d
L=sy.zeros(4).row_join(I).col_join(I.row_join(sy.zeros(4)))
R=sy.eye(8)
for j in range(4):
    R=R*(sy.eye(8)-K[:,j]*K[:,j].T*L)
assert R.T*L*R==L and R*w==w and R*x==x
D=sy.eye(16)-S
Z=D.inv()
b=M[:,0]
eta=cx*tt

from sympy.matrices.normalforms import smith_normal_form
def mat(n,i): return sy.eye(n)[:,i]
def trans(t):
    out=sy.eye(16)
    out[8:,:8]=sy.Matrix.hstack(*[(cliff(mat(8,i))*t).extract(even,[0]) for i in range(8)])
    return out
def affine(X,h):
    return X.row_join(h).col_join(sy.zeros(1,16).row_join(sy.eye(1)))
def integral(z):return all(i.is_integer for i in z)
Sp=S.extract(even,even)
Sm=S.extract(odd,odd)
theta=tt/5
G=trans(theta)*sy.diag(R,Sp)*trans(-theta)
g=affine(G,trans(theta)*w.col_join(sy.zeros(8,1))/5)


P=sy.Matrix([[-2,0,1,1],[-3,1,-1,1],[-2,-1,1,-1],[-2,1,1,-2]])
assert P.T*C*P==5*C

assert integral(G) and integral(g**5)

"""All allowable NS periods for a primitive unfluxed normal in the given class."""
from frame import (sy, A, C, M, m, rho, Z, cliff,
                   integral, smith_normal_form)
from total_clutch import D, pi, rank5, b, k, V, rad, orbit, graph

e1,e2,e3,e4=sy.eye(4).columnspace()
one=sy.eye(16)[:,0]
F0=A[4:,:]
normals=M[:,[0,1,2,4]]*F0
assert abs(F0.det())==1
def n(t):
    return (t.T*C*t)[0]/2

def beta(t):
    return normals*t

def y0(t):
    return t/n(t)+e1

L0=sy.Matrix([[4,2,0,3],[0,2,4,1]])
for i in range(4):
    assert integral(Z*(normals[:,i]-L0[0,i]*b-L0[1,i]*k))
    assert cliff(A[:,i])*normals[:,i]==-one
    for j in range(i):
        assert cliff(A[:,i])*normals[:,j]+cliff(A[:,j])*normals[:,i]==-C[i,j]*one
assert integral(Z*(one-cliff(A*e1)*b))
assert tuple(D*e1%5)==(1,1)
u=m-3*rho
assert (u.T*C*e1)[0]%5==3
assert (u.T*C*m)[0]%5==4 and rank5(D.col_join(u.T*C))==2
a0=sy.Matrix([0,1,0,3])
assert rank5(a0.row_join(rad))==2
assert not any(D*a0.row_join(rad)%5) and rank5(D)==2
assert tuple(pi*a0%5)==(2,1)
assert not any(C*rad%5)
assert tuple(L0*a0%5)==(1,0) and not any(L0*rad%5)
assert rank5(sy.Matrix.hstack(rho,rad,a0))==3
base=[t for t in V if tuple(L0*t%5)==(1,0)]
assert len(base)==25
for t in base:
    assert not any(D*(t+n(t)*e1)%5)
    assert tuple(pi*t%5)==((2-n(t))%5,(1-n(t))%5)
    assert ((u-t).T*C*t)[0]%5==0
print("Normal coordinates, Clifford identity, 25 residues and probe congruences passed.")

def gaussian(k0):
    # (-1)^k i (2+i)^k in the (2,4) plane
    a,c0=0,1
    for _ in range(k0):
        a,c0=c0-2*a,-a-2*c0
    return a*e2+c0*e4

for j in range(1,26):
    t=gaussian(j)
    assert sy.gcd(t[1],t[3])==1 and n(t)==5**j
    assert integral(Z*(beta(t)-b)) and integral(cliff(A*y0(t))*Z*beta(t))
    assert tuple(pi*t%5)==(2,1)
    if j in (1,2,10):
        assert integral(orbit(beta(t),A*y0(t)/5,sy.zeros(8,1))-graph(m+y0(t)))
print("Primitive normals at norm half-square 5^k through k=25 passed.")

def lift(t,j):
    s=t.copy()
    for a in range(1,j):
        assert n(s)%5**a==0 and (C*s)[3]%5
        s[3]+=5**a*((-n(s)//5**a)*pow(int((C*s)[3]),-1,5)%5)
    assert n(s)%5**j==0
    return s

def four(j):
    starts=(a0,a0+rad,a0-rad,a0+5*e1)
    reps=[lift(v,j+1) for v in starts]
    for s in reps:
        assert sy.gcd_list(list(s))==1
        assert integral(Z*(beta(s)-b))
        assert integral(cliff(A*s)*Z*beta(s)/5**j)
    return sy.Matrix.hstack(*(s+5**j*m for s in reps))

for j in range(1,13):
    mat=four(j)
    if j==1:
        assert mat.det()==-325
        assert (mat-5*m*sy.ones(1,4)).det()==-75
    assert not any(D*mat%5)
    assert [sy.gcd(x,125) for x in smith_normal_form(mat,domain=sy.ZZ).diagonal()]==[1,1,5,5]
lifts=0
for v in V:
    if not any(D*v%5) and any(pi*v%5):
        assert n(v)%5==0 and (C*v)[3]%5 and (rho.T*C*v)[0]%5
        lifts+=1
assert lifts==20
print("Four primitive examples through k=12, determinants and 20 initial residues passed.")

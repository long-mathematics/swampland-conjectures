"""Check the affine symmetry, its fixed line and the two-order test."""
from frame import (sy, product, A, K, C, L, I, M, S, R, G, g, tt, theta, rho, m,
                   w, b, Z, odd, even, P, cliff, trans, affine, integral,
                   od, smith_normal_form)
D5=sy.eye(5)
T=sy.Matrix.hstack(*[D5[:,i]-D5[:,i+1] for i in range(4)])
def simple(u):return sy.Matrix([sum(u[:j+1,0]) for j in range(4)])
cyc=[2,4,0,1,3]
p=sy.eye(5)
rot=sy.eye(8)
ss=sy.eye(16)
for i in reversed(cyc[1:]):
    y=D5[:,2]-D5[:,i]
    p=p*(D5-y*y.T)
    v=A*simple(y)
    rot=rot*(sy.eye(8)+v*v.T*L)
    ss=ss*cliff(v)
if ss**5==-sy.eye(16): ss=-ss
sig=sy.Matrix.hstack(*[simple(p*T[:,j]) for j in range(4)])
assert p*T==T*sig and rot*A==A*sig and rot*K==K
assert ss**5==sy.eye(16) and ss*S==S*ss
assert all(ss*cliff(v)==cliff(rot*v)*ss for v in sy.eye(8).columnspace())
print('sigma',sig,'rho',list(T*sig*rho),'m',list(T*sig*m))
print('t compensator',od((tt-ss*tt)/5))
assert integral((ss*tt-tt)/5)
Q=trans(theta)*sy.diag(rot,ss.extract(even,even))*trans(-theta)
assert integral(Q) and G*Q==Q*G and Q**5==sy.eye(16)
pi=sy.Matrix.vstack(rho.T*C,m.T*C)
print('pi',pi%5,'action',pi*sig%5)
for l in range(5):
    if (pi*sig-sy.Matrix([[1,0],[l,1]])*pi)%5==sy.zeros(2,4):
        print('shear',l)
        assert l!=0
        break
else:assert False
delta=(sig*rho-rho)/5
assert integral(C*delta)
e0=sy.zeros(4,1).col_join(-C*delta)
N=sum((G**i for i in range(5)),sy.zeros(16))
shift=g[:16,16]
res=(Q-sy.eye(16))*shift-e0.col_join(sy.zeros(8,1))
assert N*res==sy.zeros(16,1)
h=sum(((4-i)*G**i for i in range(4)),sy.zeros(16))*res/5
W=affine(Q,-h)
assert integral(W*g-g*W)
assert -5*h[:8,0]==K*sy.Matrix([4,4,0,2])
for i,j in product(range(1,5), repeat=2):
    assert (sy.eye(8)-R**i*rot**j).det()==25 and integral((g**i*W**j)**5)
print('translation',list(-h),'fifth',list((W**5)[:16,16]))
print('winding correction',list(e0))
print('rational charpoly',sig.charpoly().as_expr())
print('S1 fixed denominator', (sig-sy.eye(4)).det())
print('m shift',list(sig*m-m))


assert integral(W**5)

assert P.T*C*P==5*C
Mlat=P.inv()*sig*P
TT=Mlat-sy.eye(4)
assert integral(Mlat) and abs(TT.det())==5 and integral(TT*P.inv()*m)
assert not integral(P.inv()*m) and integral(5*P.inv()*m)
obs=sy.Matrix.hstack(*[TT**j*P.inv()*m for j in range(1,5)])
print('period action',Mlat,'m fractional',list(P.inv()*m),'link class',list(TT*P.inv()*m))
assert integral(obs)
print('period Smith of sigma-1 powers')
for j in range(1,6):
    print(j,[abs(v) for v in smith_normal_form(TT**j,domain=sy.ZZ).diagonal()])
assert integral(TT**4/5) and (TT**4/5).det()==1
assert (pi*sig-sy.Matrix([[1,0],[3,1]])*pi)%5==sy.zeros(2,4)
all5=[sy.Matrix(y) for y in product(range(5),repeat=4)]
line=frozenset(tuple((5*P.inv()*m*j)%5) for j in range(5))
assert len(line)==5
counts=[0]*5
for v in all5:
    for j in range(5):
        nxt=TT*v%5
        if nxt==sy.zeros(4,1):
            assert tuple(v%5) in line
            counts[j+int(v!=sy.zeros(4,1))]+=1
            break
        v=nxt
    else: assert False
print('5-torsion nilpotence lengths',counts)
assert counts==[1,4,20,100,500]
# F1 translation of order 5 on the charge torus lifting twist.
lam=sy.Matrix([0,0,1,0])
assert tuple(pi*lam%5)==(1,1)
assert integral(P.inv()*((sig-sy.eye(4))*lam-2*m))
print('twist lift',tuple(pi*lam%5),'commutator',tuple(pi*(sig-sy.eye(4))*lam%5))
# Cyclic dressings cannot erase the nonzero signal in two indexing orders.
def cb(y):return trans(y)[8:,:8]
F5mat=cb(tt)*A
def act5(y):return F5mat*y%5
fx=act5(m)
assert fx!=sy.zeros(8,1)
assert integral(Z*b*5)
for j in range(-2,3):
    bj=M[:,0]+j*M[:,1]
    coeff=cb(5*Z*bj)*A
    assert integral(coeff) and (coeff*rho-fx)%5==sy.zeros(8,1)
    # y mod 5 denotes a localized dressing with denominator n_j, reduced over F_5.
    blind=[0]*4
    for y in all5:
        first=fx+act5(y)
        extra=coeff*y
        failures=0
        for a1 in [1,2,3,4]:
            if (first+a1*extra)%5==sy.zeros(8,1):
                failures+=1
                blind[a1-1]+=1
        assert failures<=1
    assert blind==[25]*4
    print('seed',j,'silent per order',blind,'max one silent')
assert integral(trans(theta)*w.col_join(sy.zeros(8,1)))
# action on 5 charge classes over E and lifts of the twisted character
assert integral(C*(sig*rho-rho)/5)
assert integral(C*(sig*m-m-2*rho)/5)
print('Q shift',list((C*(sig*m-m-2*rho))/5))


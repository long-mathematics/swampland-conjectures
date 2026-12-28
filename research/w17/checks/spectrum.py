"""Independent charge, circle lift, Clifford and supercharacter checks."""
from itertools import product
import sympy as s

def root(x):  # orthogonal coordinates to simple root basis
    assert sum(x)==0
    return s.Matrix([sum(x[:j]) for j in range(1,5)])
I=s.eye(4)
B=I.copy()
for i in range(3):
    B[i,i+1]=-1
D=B+B.T
H=s.diag(D,s.Matrix([[0,1],[1,0]]))
v=root([2,-2,0,-1,1])
a=root([-1,1,0,1,-1])
u=root([-3,3,0,4,-4])
rho=root([2,-2,0,4,-4])
q=root([1,1,0,-1,-1])/5
assert (u-rho)%5==s.zeros(4,1)
def sc(x,y): return (x.T*D*y)[0]
assert (sc(a,a),sc(v,v),sc(a,v),sc(u,u),sc(q,q))==(4,10,-6,50,s.Rational(4,25))
def V(x): return x.col_join(s.zeros(2,1))
e=s.eye(6)[:,4]; f=s.eye(6)[:,5]
def t(r,x):
    X=V(x)
    return s.eye(6)+(X*r.T-r*X.T-sc(x,x)*r*r.T/2)*H
T=t(e,-a)*t(f,v)
assert T.T*H*T==H and T.det()==1
assert T*e==V(u)+5*e-5*f and T*V(q)==V(q)
assert T*V(rho)/5!=e/5 and ((T.inv()*V(rho)-e)%5)==s.zeros(6,1)
Astar=s.diag(D.inv(),s.eye(2))
assert all(x.is_Integer for x in (T-s.eye(6))*Astar)
print("T from auxiliary to direct (right positive, e winding and f negative momentum)")
print(T)
print("shift",list(T*e),"Q",list(T*V(q)))
print("image of direct shift",list(T.inv()*V(rho)/5))
alpha=[sc(q,I[:,i]) for i in range(4)]
print("Q pairings with A4", alpha)
assert any(not x.is_Integer for x in alpha)

# Full spinor lift on five internal directions, actual Narain metric = -H.
# Exterior direction 5 is the extra circle. Check both polarizations separately.
# First e acts by contraction, hence by a geometric shift on the circle.
def wedge(i):
    W=s.zeros(32)
    for j in range(32):
        if j & (1<<i)==0:
            W[j|(1<<i),j]=(-1)**(j%(1<<i)).bit_count()
    return W
W=[wedge(i) for i in range(5)]
def cl(x):
    xi=-B.T*x[:4,0]
    return sum((x[i]*W[i].T+xi[i]*W[i] for i in range(4)),x[4]*cw-x[5]*cw.T)
def lift(r,x): return s.eye(32)+cl(r)*cl(V(x))
odd=[j for j in range(16) if j.bit_count()%2]
even=[j for j in range(16) if not j.bit_count()%2]
theta=s.eye(32)[:,odd]*s.Matrix([-1,2,0,2,-2,-2,0,-1])
for name,cw in [('geometric',W[4].T),('dual',W[4])]:
    S=lift(e,-a)*lift(f,v)
    for x in s.eye(6).columnspace():
        assert S*cl(x)==cl(T*x)*S
    theta2=S.inv()*theta
    assert (cl(V(v))*theta)%5==s.zeros(32,1)
    if name=='geometric':
        assert (theta2-theta)%5==s.zeros(32,1)
        assert (cl(V(5*q))*theta2)[:16,0]%5!=s.zeros(16,1)
    else:
        assert theta2[:16,0]%5==s.zeros(16,1)
        assert theta2[16:,0]%5!=s.zeros(16,1)
        assert (cl(V(5*q))*theta2)[16:,0]%5!=s.zeros(16,1)
    print(name,'shift, theta direct to auxiliary without circle leg',list(theta2[odd,0]%5))
    print('with circle leg',list(theta2[[16+j for j in even],0]%5))
# Independent lower bound on denominator and possible perturbative charges in 5D.
# E physical right charges scale by 1/5, circle -2 nw, w multiple of 1/5.
squares={i*(5-i) for i in range(5)}
assert squares=={0,4,6}
print("residues of 25 q^2 mod 10",sorted(squares),"perturbative",0)

# Spin test. R(Spin5)=Z[r4,r5]. Polynomial kernel when first SU(2) variable trivial.
X,Y,A,C=s.symbols("X Y A C")
Dchar=3+C-2*A
assert s.expand(Dchar.subs({C:1+X*Y,A:X+Y})-(2-X)*(2-Y))==0
assert Dchar.subs({A:-4,C:5})==16
assert Dchar.subs({A:2+Y,C:1+2*Y}).expand()==0
# candidate reduced irreps of dimensions <=16 checked by Weyl dimension
def dim(a,b): # Spin5 labels for vector, spinor respectively
    return (a+1)*(b+1)*(a+b+2)*(2*a+b+3)//6
assert [(a,b,dim(a,b)) for a in range(17) for b in range(17) if dim(a,b)<=16]==[(0,0,1),(0,1,4),(0,2,10),(1,0,5),(1,1,16),(2,0,14)]
print("minimal hidden signed dimension 16, total states 256")
# Positive twisted heat trace at primitive charge. beta scaled by BPS mass.
for x in (8,12,20):
    ratio=float((s.exp(x)*s.sqrt(2*x/s.pi)*s.besselk(3,x)).evalf())
    print("beta M",x,"one-particle factor after leading Boltzmann-density division",ratio)

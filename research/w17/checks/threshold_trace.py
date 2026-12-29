"""Weakly tilted vacuum tests, twist, graph, soft spectator, failure family."""
from itertools import product
import sympy as s

# Matrix with a zero, a nonzero pair and an arbitrarily small additional pair.
# Tilt V away from the symmetry eigenspaces and calculate the zero graph.
zero, one = s.zeros(5), s.eye(5)
for l in [1,s.Rational(1,100),s.Rational(1,10**5)]:
    H = s.diag(0,1,-1,l,-l)
    J = one[:,[0,2,1,4,3]]
    assert J*H==-H*J
    r = s.Rational(1,100)
    V = one[:,:3]
    V[:,1]=((1-r**2)*one[:,1]+2*r*one[:,3])/(1+r**2)
    V[:,0]=((1-r**2)*one[:,0]+2*r*one[:,4])/(1+r**2)
    P = V*V.T
    assert P**2 == P and P*J!=J*P
    e = s.symbols("e",positive=True)
    Z = (H+s.I*e*one).inv()*V
    lift = Z*(V.T*Z).inv()
    X = lift.applyfunc(lambda x:s.limit(x,e,0))
    A = V.T*H*X
    assert A==A.T and H*X==V*A and V.T*X==s.eye(3)
    assert (H*X)[:,0] == s.zeros(5,1)
    b2=(X-V).norm()**2
    assert abs(s.trace(P*J)-1)**2 <= 9*3**2*b2

# Fixed weights of the small supercharge are invariant for opposite external angles.
for eps in product((-1,1),repeat=4):
    t=sum(a*b for a,b in zip(eps,[4,2,1,1]))
    if t%8==0:
        assert eps[2]==eps[3]
x,y=s.symbols("x y")
D=3+(1+x*y)-2*(x+y)
assert s.expand(D.subs(x,2))==0 and D.subs({x:-2,y:-2})**2==256
assert (2**8==256 and 48-32*s.sqrt(2)>0)
# Self-adjoint spectator square and phases of fermionic commutators.
a,b,r=s.symbols("a b r",real=True)
Q=s.Matrix([[0,a-s.I*b],[a+s.I*b,0]])
S=Q.row_join(r*s.eye(2)).col_join((r*s.eye(2)).row_join(-Q))
assert S.H==S and s.simplify(S**2-s.diag(Q**2,Q**2)-r**2*s.eye(4))==s.zeros(4)
E,k=s.symbols("epsilon k",positive=True)
f=s.sqrt(k)
u=-k*f/(k*k+E*E)
v=s.I*E*f/(k*k+E*E)
assert s.simplify(f+k*u+s.I*E*v)==s.simplify(k*v+s.I*E*u)==0
loss=s.integrate(s.simplify(s.Abs(u)**2+s.Abs(v)**2),(k,0,1))
assert s.limit(loss+s.log(E),E,0)==0
print("Tilted trace, fixed supercharge circle, spectator square and logarithmic loss passed.")

"""Finite checks for the order-sixteen Gross--Popescu quotients."""
from itertools import product
import sympy as s

v=list(product(range(8),repeat=2))
def sp(x,y):
    return frozenset(((i*x[0]+j*y[0])%8,(i*x[1]+j*y[1])%8) for i,j in v)

def det(x,y):
    return (x[0]*y[1]-x[1]*y[0])%8

Ks={g for x,y in product(v,repeat=2) if len(g:=sp(x,y))==16}
assert len(Ks)==7
K0=sp((2,0),(0,2))
K1=sp((4,0),(0,1))
assert all({det(x,y) for x in g for y in g}=={0,4} for g in Ks)
# Orbit under the standard shear and quarter-turn.
orbit={K1}
for i in range(12):
    orbit|={frozenset((x,(x+y)%8) for x,y in g) for g in orbit}
    orbit|={frozenset(((-y)%8,x) for x,y in g) for g in orbit}
assert orbit==Ks-{K0}
print("Seven translation subgroups in two orbits with polarization descent index two.")

x=s.symbols("x0:8")
a,b,c=s.symbols("a b c")
y=(0,a,b,c,0,-c,-b,-a)
point=dict(zip(x,y))
F=s.Matrix([
    a*c*(x[i]**2+x[i+4]**2)-b*b*(x[(i-1)%8]*x[(i+1)%8]+x[i+3]*x[(i+5)%8])
    +(a*a+c*c)*x[(i-2)%8]*x[(i+2)%8] for i in range(4)])
assert F.subs(point).applyfunc(s.expand)==s.zeros(4,1)
pairs=[
    (s.Matrix([(x[0]-x[4])*(x[2]-x[6]),x[1]**2-x[3]**2+x[5]**2-x[7]**2]),2,2),
    (s.Matrix([x[1]*x[3]-x[5]*x[7],x[2]**2-x[6]**2]),4,1)]
for P,sh,ph in pairs:
    assert P.subs(point).applyfunc(s.expand)==s.zeros(2,1)
    T=P.xreplace({x[i]:x[(i-sh)%8] for i in range(8)})
    assert (T+P).applyfunc(s.expand)==s.zeros(2,1)
    for q in P:
        assert {ph*sum(i*n for i,n in enumerate(mon))%8
                for mon in s.Poly(q,x).monoms()}=={4}

sample={a:1,b:2,c:3}
J=F.jacobian(x).subs(point).subs(sample)
assert J.rank()==3
relation=J.T.nullspace()[0]
H=s.hessian(relation.dot(F.subs(sample)),x)
chart=s.eye(8)[1,:]
R=s.Matrix.hstack(*J.col_join(chart).nullspace())
assert R.cols==4 and (R.T*H*R).det()!=0
for (P,_,_),expected in zip(pairs,(3824,-30600)):
    D=P.jacobian(x).subs(point).subs(sample)
    R=s.Matrix.hstack(*J.col_join(chart).col_join(D).nullspace())
    assert R.cols==2
    value=(R.T*H*R).det()
    assert value==expected
    print("Nodal tangent restriction determinant",value)

# Incidence conic matrix, where v_j are hyperplane coefficients in the w plane.
l,m,n=s.symbols("l m n")
M=s.Matrix([[n,0,l],[0,-m,0],[l,0,n]])
assert s.factor(M.det()+m*(n**2-l**2))==0
# On the quartic m^4=8*l*n*(l^2+n^2) take l=1,n=2 so m^4=80.
assert M.det().subs({l:1,m:80**s.Rational(1,4),n:2})!=0

# Quotient intersections and the flop to the other limiting charge ray.
u,t=s.symbols("u t")
v1=(16*(2*u)**3+3*16*(2*u)**2*t)/16
assert s.expand(v1-8*u**3-12*u**2*t)==0
v2=v1-4*t**3
assert s.expand(v2.subs({u:u+t,t:-t},simultaneous=True)-v1)==0
assert s.expand((s.diff(v1,u)-s.diff(v1,t)*2).subs(t,0))==0
assert 8*2//16==1 and 64//16==4
print("Conic, intersection, flop and charge arithmetic passed.")

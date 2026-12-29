"""Exact, independent consistency tests. Python 3 and SymPy. No network."""
import itertools as it
import sympy as S

def zero(expr):
    assert S.cancel(expr) == 0, expr

x,y,z = S.symbols('x y z', positive=True)
coords = S.Matrix([x,y,z])
def projected_metric(F):
    dF = S.Matrix([F.diff(a) for a in coords])
    return -S.hessian(S.log(F),coords)/2 - dF*dF.T/(6*F**2)
# Normalized logarithmic projection removes the pure radial term.
a,b,c = S.symbols('a b c',real=True)
W = S.Matrix([x*a,y*b,z*c])
zero((W.T*projected_metric(x*y*z)*W)[0]-(a*a+b*b+c*c-(a+b+c)**2/3)/2)
zero((W.T*projected_metric(x*y*z)*W)[0].subs({a:1,b:0,c:-1})-1)
M=S.Matrix([[1,-S.Rational(1,2)],[-S.Rational(1,2),1]])
G=M.inv()
assert G==S.Matrix([[4,2],[2,4]])/3
T=S.Matrix([[S.sqrt(3)/2,0],[-S.Rational(1,2),1]])
assert S.simplify(T*G*T.T)==S.eye(2)
print("Log projection, Enriques speed, dual matrix and edge coordinates passed.")
# F and F' at an arbitrary point on a chord, using the ordinary second derivative.
F,F1,F2=S.symbols("F F1 F2",positive=True)
cc=F1/(3*F)
bb=2*cc-F2/F1
speed=F1**2/(3*F**2)-F2/(2*F)
zero(cc*bb-S.Rational(2,3)*speed)
zero(F2/(3*F)-2*F1**2/(9*F**2)+S.Rational(2,3)*speed)
# Bicubic. Follow x, holding y fixed before projection, or follow the volume slice.
F=9*x*y*(x+y)
q=S.Matrix([1,0,0])
speed=(q.T*projected_metric(F)*q)[0]
c0=F.diff(x)/(3*F)
b0=2*c0-F.diff(x,2)/F.diff(x)
vals={x:1,y:1+S.sqrt(3)}
for term in (b0,c0):
    assert S.simplify((term**2/speed).subs(vals)-S.Rational(2,3))==0
dy=-x*F.diff(x)/F.diff(y)
V=S.Matrix([x,dy,0])
g=S.cancel((V.T*projected_metric(F)*V)[0])
assert S.limit(g.subs({x:1}),y,0)==3
assert S.limit((dy/y).subs(x,1),y,0)==-2
print("Chord identity, concavity, both bicubic extrema and infinite end passed.")
# Verify the monomial transport list without assuming it is exhaustive.
for base in [(2,1),(1,1,1),(1,2)]:
    mon=[m for m in it.product(range(4),repeat=len(base)) if sum(m)==3 and m[-1]>=1 and m[0]<=base[0]]
    assert len(mon)=={(2,1):3,(1,1,1):5,(1,2):2}[base]
    for m in mon:
        assert all(sum(m[:i])<=sum(base[:i]) for i in range(1,len(base)))
print("All 10 allowed monomials including three leading terms passed.")
# Independent edge metric on an abstract cubic 3a Q(U) + C(U).
du,lp,e0,e1,e2=S.symbols("du lp e0 e1 e2")
# e0=U^3, e1=U^2 U', e2=U U'^2. x=exp(u), lp=L(P')^2.
A=x*(1-e0)/3
Ap=A*du-x*e1
v2=-3*(A*(lp+du**2/4)/x+2*Ap*(-du/(2*x))+e2)
zero(v2.subs({e0:0,e1:0,e2:0})-(3*du**2/4-lp))
# Leading mixed monomial and interior model.
L,D,H=x/3,3*y/(2*x),1/(3*y)
zero(6*L*D*H-1)
zero(2*D*H-1/x)
zero(2*L*D-y)
print("Surface-fibre speed and interior comparison constants passed.")
print("No test certifies existence of a physical state or convergence of all rays.")

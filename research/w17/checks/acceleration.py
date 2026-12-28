"""Independent checks of the a=1 accelerating exterior and the angular ratio."""
import sympy as s

r=(1+s.sqrt(21))/4
C=s.sqrt(r*r+r+1)/r
B=r*C
D=B*C/(B+C)
p=1/(B+C-D)
assert s.simplify(4*r*r-2*r-5)==0
assert s.simplify((B-C)/(B+D)-s.Rational(1,5))==0
assert s.simplify(p*B*C*D-1)==0
assert s.simplify(B*C-D*(B+C))==0
print("Cubic roots", [float(v) for v in (-B,-C,D)], "r_+ A", float(p))

# Verify field equations exactly at several rational points using the full
# curvature tensor calculation. beta=r_- A, L=1/A. The roots need not be fixed.
t,y,x,angle=s.symbols("t y x angle")
coords=(t,y,x,angle)
def check(P,beta,L,X,Y):
    G=lambda w:1-w*w-P*w**3
    f=lambda w:1+beta*w
    q=L*s.sqrt(P*beta/2)
    metric=s.diag(f(x)*G(y),-f(x)/G(y),f(y)/G(x),f(y)*G(x))*L**2/(x-y)**2
    a=f(y)/f(x)
    phi=-s.log(a)/2
    at={x:X,y:Y}
    def ev(expr):return s.cancel(expr.subs(at))
    I=range(4)
    val=metric.subs(at)
    assert val[0,0]<0 and all(val[i,i]>0 for i in (1,2,3))
    Gamma=[[[(metric[k,j].diff(coords[i])+metric[k,i].diff(coords[j])
              -metric[i,j].diff(coords[k]))/(2*metric[k,k]) for j in I] for i in I] for k in I]
    T=[[[ev(Gamma[k][i][j]) for j in I] for i in I] for k in I]
    F=s.zeros(4)
    F[2,3]=q
    F[3,2]=-q
    F2=sum(F[i,j]**2/val[i,i]/val[j,j] for i in I for j in I)
    for i in I:
        for j in I:
            Ric=sum(ev(Gamma[k][i][j].diff(coords[k])-Gamma[k][i][k].diff(coords[j]))
                 +sum(T[k][k][l]*T[l][i][j]-T[k][j][l]*T[l][i][k] for l in I) for k in I)
            source=2*ev(phi.diff(coords[i]))*ev(phi.diff(coords[j]))
            source+=ev(a)*(2*sum(F[i,k]*F[j,k]/val[k,k] for k in I)-val[i,j]*F2/2)
            assert s.cancel(Ric-source)==0
    detroot=f(x)*f(y)*L**4/(x-y)**4
    lap=sum(ev((detroot*phi.diff(coords[i])/metric[i,i]).diff(coords[i])) for i in I)/ev(detroot)
    assert s.cancel(lap+ev(a)*F2/2)==0
    assert s.cancel(detroot*a*q/metric[2,2]/metric[3,3]-q)==0
for point in [(s.Rational(1,4),s.Rational(1,9),13,0,-2),
              (s.Rational(1,3),s.Rational(1,8),11,s.Rational(1,3),-2),
              (s.Rational(3,8),s.Rational(1,14),101,-1,s.Rational(-5,3))]:
    check(*point)
print("Einstein, Maxwell and scalar equations at three rational points passed")

"""Nonlinear constitutive, stretch, momentum and cut identities."""
import sympy as s
from itertools import combinations

p,h,k,l=s.symbols("p h k l",real=True)
a,y,w=[s.Matrix(s.symbols(b+"0:3",real=True)) for b in "ayw"]


def pfaff(x):
    return x[0,1]*x[2,3]-x[0,2]*x[1,3]+x[0,3]*x[1,2]


def flow(x):
    return s.Matrix([(-1)**i*pfaff(x.minor_submatrix(i,i)) for i in range(5)])


def norm(x):
    return x.dot(x)


def zero(x):
    assert s.expand(x)==0,x


F=s.zeros(5)
F[0,1]=p
F[0,2:]=-w.T
F[1,2:]=y.T
F[2,3],F[2,4],F[3,4]=a[2],-a[1],a[0]
F=F-F.T
pi=flow(F)
d=a.dot(w)
r=a.dot(y)
cross=p*a-y.cross(w)
for x in pi-s.Matrix([r,d,*cross]):
    zero(x)
for x in F*pi:
    zero(x)
H2=1+p*p+norm(a)+norm(y)+norm(w)+norm(cross)+r*r+d*d
zero((s.eye(5)+F).det(method="berkowitz")-H2)
S2=s.eye(5)+F*F.T-pi*pi.T
tension=1+p*p+norm(y)-d*d
zero(S2[1,1]-tension)
stretch=l*l*H2.subs({x:x/l for x in (*a,*w)},simultaneous=True)
zero(s.diff(stretch,l).subs(l,1)/2-tension)


def scale(*args):
    return sum(t*s.diff(H2,t)/2 for t in args)


zero(scale(p,*y)-p*p-norm(y)-norm(cross)-r*r)
zero(scale(p,*w)-p*p-norm(w)-norm(cross)-d*d)
zero(tension+scale(*a)-scale(p)-1-norm(y)-norm(a)-r*r)
# E*H from all ten independent skew entries. Includes both off-block signs.
E=s.zeros(5)
for i,j in combinations(range(5),2):
    t=F[i,j]
    D=next(iter(t.free_symbols))
    E[i,j]=s.diff(H2,D)*s.diff(t,D)/2
E=E-E.T
for x in flow(E)-H2*pi:
    zero(x)
sub={x:0 for x in (p,*y)}
for x in (E[0,2:].T+w+d*a).subs(sub):
    zero(x)
for x in (s.Matrix([E[3,4],-E[2,4],E[2,3]])-a-d*w).subs(sub):
    zero(x)
for sig in (-1,1):
    zero(norm(w+sig*a)-(H2.subs(sub)+2*sig*d-1-d*d))
    for x in a+sig*w-sig*(w+sig*a):
        zero(x)
# Block stretch at fixed B
for block,response in (((1+h*h)*(l*l+k*k),1+h*h),
                       ((1+k*k)*(l*l+h*h),1+k*k),
                       (l*l+h*h+k*k+h*h*k*k/l**2,1-h*h*k*k)):
    zero(s.diff(block,l).subs(l,1)/2-response)
print("M5 cut determinant, two scalings, axial stress, electric flow and stable cuts passed.")

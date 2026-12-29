"""Rational relative cup products and the GP two-lens construction."""
from itertools import combinations
import sympy as s


def square(x):
    return x*x.T


for d in range(1,9):
    es = s.eye(d).columnspace()
    ms = [square(e) for e in es]
    ms.extend(square(e+f) for e,f in combinations(es,2))
    assert s.Matrix.hstack(*(m.reshape(d*d,1) for m in ms)).rank()==d*(d+1)//2
    for a,b in combinations(es,2):
        assert square(a+b)-square(a)-square(b)==a*b.T+b*a.T

r=s.symbols("r",positive=True)
x,y=s.symbols("x y",integer=True)
T=16*s.Matrix([[1+r,1],[1,0]])
t=s.Matrix([1,r])
L,R=s.eye(2).columnspace()
M=(square(2*(L+R))-square(2*R))/2
assert M==s.Matrix([[2,2],[2,0]])
assert s.simplify(T.inv()*M*t-L/8)==s.zeros(2,1)
assert s.simplify((2*L).dot(T.inv()*M*t))==s.Rational(1,4)
D=s.Matrix([x,y])
N=M+16*s.Matrix([[x+y,x],[x,0]])
assert s.simplify(N*t-T*(D+L/8))==s.zeros(2,1)
assert s.expand(N.det()+(16*x+2)**2)==0
assert s.gcd(16,2)==2 and 2%16!=0
a,b=s.symbols("a b",integer=True,positive=True)
e=s.Matrix([b,a])
sq=16*s.Matrix([b*b+2*a*b,b*b])
beta=s.Matrix([a,-b])
Tr=T.subs(r,a/b)
assert s.simplify(Tr*e*b-sq)==s.zeros(2,1)
assert beta.dot(e)==s.simplify(sq.dot(Tr.inv()*beta))==0
assert s.simplify((Tr.inv()*beta).norm()).is_positive
print("Symmetric span in ranks 1-8, two lens terms, rank obstruction and rational ray passed.")

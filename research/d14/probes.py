"""Direct full-metric tests of the exceptional divisor example and Table 4.

Run with Python 3 and SymPy. We use no determinant rank asymptotics.
"""
import sympy as S

x,y,z,u,t,a = S.symbols("x y z u t a",positive=True)
X = S.Matrix([x,y,z])
F = (3*x*y*(x+y)-z**3)/2
K = -S.log(F)
g = S.hessian(K,X)/2
inv = g.inv(method='DM').applyfunc(S.factor)


def checks(P):
    # M_osc = sqrt(P/F) and M_KK = u^(-1/2) P^(-1/4).
    q = S.Rational
    ans=[]
    for f,c0,want in [(q(1,2)*(S.log(P)-S.log(F)),0,q(1,2)),
                      (-q(1,4)*S.log(P),-q(1,2),q(3,4))]:
        grad = S.Matrix([f.diff(s) for s in X])
        norm = grad.dot(inv*grad)+2*c0**2
        lap = (inv*S.hessian(f,X)).trace()-2*c0
        def along(v):
            # The two expressions have homogeneous degree zero in x,y,z.
            return S.factor(S.limit(S.cancel(v.subs({x:t,y:1,z:a})),t,S.oo))
        assert along(norm)==want
        ans.append(along(lap))
    return ans


P = sum(F.diff(s) for s in X)
vals=checks(P)
print("Bicubic blowup",vals)
assert S.cancel(vals[0]-(2-1/a))==0
assert S.cancel(vals[1]-(S.Rational(3,2)+1/(2*a)))==0
assert checks(F.diff(y))==[2,S.Rational(3,2)]
assert checks(F.diff(x)+F.diff(y)+a*F.diff(z))==[1,2]
for V in [F.diff(y),F.diff(x)+F.diff(y)+a*F.diff(z)]:
    h = S.log(P)-S.log(V)
    v = S.Matrix([h.diff(s) for s in X])
    assert S.limit(S.cancel(v.dot(inv*v).subs({x:t,y:1,z:a})),t,S.oo)==0
assert (2-1/a).subs(a,S.Rational(3,4))==S.Rational(2,3)
assert (S.Rational(3,2)+1/(2*a)).subs(a,S.Rational(3,4))==S.Rational(13,6)

for variables,G in [([x],x**3),([x,y],x*x*(x+6*y)),
                    ([x,y,z],3*x*y*z+(x+y)*z*z)]:
    Y = [u]+variables
    r = len(variables)
    metric = S.hessian(-S.log(u*G),Y)/2
    inverse = metric.inv(method='DM')
    row=[]
    for q,p,c in [(0,-S.Rational(1,6),S.Rational(1,6)),
                  (-S.Rational(3,8),-S.Rational(1,8),S.Rational(3,8)),
                  (-S.Rational(1,3),-S.Rational(1,6),S.Rational(7,18))]:
        f = q*S.log(u)+p*S.log(G)
        v = S.Matrix([f.diff(s) for s in Y])
        assert S.cancel(v.dot(inverse*v))==c
        value = S.cancel((inverse*S.hessian(f,Y)).trace())
        assert value==-2*q-2*p*r
        row.append(value)
    print('h11 =',r,'Planck coefficients in 5, 10, 11 dimensions',row)
print('Bicubic blowup for arbitrary fixed ratio in (0,1) passed')

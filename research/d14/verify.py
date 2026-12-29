"""Metric tests independent of the ambient divergence computation. Requires SymPy."""
import sympy as S
x,y,z,w,h = S.symbols('x y z w h', positive=True)


def compute(F, eliminate, coords, mass, scale, path, expected, exact=False):
    full = (eliminate, *coords)
    graph, = S.solve(F-1,eliminate)
    sub = {eliminate:graph}
    def reduce(expr):
        return S.factor(S.cancel(expr))
    J = S.Matrix([graph,*coords]).jacobian(coords)
    g = (-J.T*S.hessian(F,full).subs(sub)*J/2).applyfunc(reduce)
    inv = g.inv().applyfunc(reduce)
    det = reduce(g.det())
    def logdiff(f):
        f = f.subs(sub)
        return S.Matrix([reduce(S.diff(f,i)/f) for i in coords])
    dm = logdiff(mass)
    v = (inv*dm).applyfunc(reduce)
    lap = sum(S.diff(vi,i)+vi*S.diff(det,i)/(2*det)
              for i,vi in zip(coords,v))
    actual = [lap, v.dot(dm),v.dot(logdiff(scale))]
    out = []
    for i,(expr,answer) in enumerate(zip(actual,expected)):
        f = reduce(expr)
        if exact and i == 0:
            assert S.simplify(f-answer)==0
        value = S.limit(reduce(f.subs(path)),h,0,dir='+')
        assert S.simplify(value-answer)==0,(F,f,value,answer)
        out.append(value)
    print(F, '  Laplacian, slope squared, species pairing:', *out)
    return g


third = S.Rational(1,3)
half = S.Rational(1,2)
if __name__ == '__main__':
    compute(x*y**2-z**3,x,(y,z),y,x**(-half),{y:h,z:h},
            (half,third,third),True)
    compute(x*(y*z+y*w+z*w)+y*z*w,x,(y,z,w),S.sqrt(y*z+y*w+z*w),
            x**(-half),{y:h,z:2*h,w:3*h},(0,third,third))
    compute(x**2*y-x*z**2,y,(x,z),y,x**(-half),{x:1/h,z:h**2},
            (1,4*third,third))
    g = compute(x**2*y-z**3,y,(x,z),y,x**(-half),{x:1/h,z:h**2},
                (half,4*third,third),True)
    # Use log of x/(1+z^3)^(1/3) times sqrt(3) as the new first coordinate.
    J = S.Matrix([[x/S.sqrt(3), x*z**2/(1+z**3)],[0,1]])
    assert (J.T*g*J-S.diag(1+z**3,3*z/(1+z**3))).applyfunc(S.simplify)==S.zeros(2)
    compute(x**2*y+y**2*z-z**3,x,(y,z),y,x**(-half),
            {y:h,z:h/S.sqrt(3)},(0,4*third,third))

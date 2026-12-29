"""Local coordinate, scaling, and model potential checks for the nodal smoothing."""
from fractions import Fraction as F
from sympy import I, Rational, symbols, simplify, sinh, cosh, expand, diff, Matrix

def model():
    b,A=symbols("b A",positive=True)
    # Use the tangent frame of section 2. The bilinear quadric and Hermitian
    # radial derivatives have different pairings on the first tangent vector.
    c,d=cosh(b/2),sinh(b/2)
    z=Matrix([c,I*d,0,0])
    j=Matrix([[-I*d,0,0],[c,0,0],[0,1,0],[0,0,1]])
    assert simplify((z.T*z)[0])==1 and z.T*j==Matrix.zeros(1,3)
    assert simplify(z.row_join(j).det())==1
    v,w=symbols("v w",real=True)
    h=j.H*(v*Matrix.eye(4)+w*z*z.H)*j
    assert simplify(h-Matrix.diag(v*cosh(b)+w*sinh(b)**2,v,v))==Matrix.zeros(3,3)
    phi=A*(sinh(2*b)-2*b)**Rational(1,3)
    assert simplify(diff(phi,b)*(phi/sinh(b))**2)==4*A**3/3
    # Unit quaternion frame gives a global angular trivialization on the link.
    a,x,y,z=symbols("a x y z",real=True)
    q=Matrix([[a,-x,-y,-z],[x,a,-z,y],[y,z,a,-x],[z,-y,x,a]])
    assert expand(q.T*q)==(a*a+x*x+y*y+z*z)*Matrix.eye(4)
    # The graph z=w+t conjugate(w)/(2 |w|^2) on Q(w)=0.
    norm,t=symbols("norm t",nonzero=True)
    l=t/(2*norm)
    assert simplify((Matrix([[1,l]])*Matrix([[0,norm],[norm,0]])*Matrix([1,l]))[0])==t

def rates():
    target=F(5,2)
    for j in range(1,129):
        k=F(1,j)
        for w in (F(1,20),F(1,2),F(19,20)):
            gamma=w+(1-w)*target/(target+k)
            assert 0<gamma<1
            # Fixed, moving, transition and core errors in the target norm.
            assert min(3,3-gamma/2,gamma*(target+k),4*gamma)>target
            assert 2+gamma/2<target  # cutoff of an unmatched model constant
            # Annulus volume and normal graph costs are summable uniformly.
            assert sum(F(1,2**(4*i)) for i in range(j))<F(16,15)

if __name__=="__main__":
    model()
    rates()
    print("Cone graph, Stenzel determinant, link frame and gluing powers passed.")

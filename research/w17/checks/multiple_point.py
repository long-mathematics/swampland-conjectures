"""Period plane, multiplicity bounds, rank and gluing arithmetic."""
import sympy as s
from fractions import Fraction as Q

U,Z,T,m,N,n,r,a,x,y,z,w=s.symbols("U Z T m N n r a x y z w")
O=s.Matrix([[U,Z],[Z,T]])
L=s.Matrix([[m,1],[-N,0]])
D=s.diag(8,1)
A=s.Matrix([[x,y],[z,w]])
B=s.diag(1,8)
down=(O*B.inv()).T*A
up=(B.inv()*O).T*A
plane={U:(m*Z-N*T)/8}
def alt(M):
    return s.expand((M[0,1]-M[1,0]).subs(plane))
assert s.expand(8*alt(down)-(m*y+8*w-x)*Z+(N*y+z)*T)==0
assert s.expand(8*alt(up)-(m*y+w-8*x)*Z+(N*y+z)*T)==0
assert s.expand((D+a*L).det()-8-a*m-a*a*N)==0
delta=m**2-32*N
for expr,d in [({x:m*y+8*w,z:-N*y},x+8*w),
               ({w:8*x-m*y,z:-N*y},8*x+w)]:
    assert s.expand((d*d-32*A.det()).subs(expr)-delta*y*y)==0
assert s.simplify((O.det()/T**2).subs(plane).subs(Z,m*T/16)-delta/256)==0
print("Both Riemann relations and both saturated lattice discriminants passed.")

# Difference of the three exponents eliminates the sheared first diagonal.
assert s.Matrix([[1,-8*j,j*j] for j in range(1,4)]).det()==-16
# Multiplicity costs after passing to the appropriate parity at a half period.
for i in range(1,120):
    assert sum(2*j+1 for j in range(i))==i**2
    assert sum(2*j+2 for j in range(i))==i*(i+1)
assert s.expand((r*(2*m-r)-(r-1)*(2*m-r+1)).subs(m,4*n+r))==8*n+1
assert s.expand(((m-16*a)**2-(m**2-16*n**2))/16-(n-4*a)**2+2*a*(m-4*n))==0
print("The Jacobian determinant, jet costs and irreducibility estimates agree.")

def test(n,m):
    e=n%2
    N=(n*n-e)//2
    disc=m*m-32*N
    assert disc>=17 and N%2==0
    # Rational witness for the leading coefficients, perturbing the center
    # when m/16 is integral. The proof allows any sufficiently small perturbation.
    t=Q(m,16)
    r=t-(m//16)
    if not r:
        r=Q(1,256)
    var=Q(disc,256)-(r-(t-(m//16)))**2
    for j in (1,2,3):
        assert var*128>(j-4*r)**2
        if n<=4 and m<=24:
            def val(a,b):
                return a*a*var+(b+a*r)**2
            vals=sorted((val(8*l+4,8*h+j),l,h) for l in range(-5,6) for h in range(-5,6))
            assert vals[0][1:]==(-1,0) and vals[0][0]<vals[1][0]
    if n<=10 and m<=50:
        # Every effective numerical splitting with the stated bounds would
        # have a component with odd L-coordinate and all remaining D-multiples.
        r=m-4*n
        for h in range(1,m+1):
            for b in range(h//4+1):
                if h-4*b>r: continue
                if h*h-16*(b*b-1)<disc: continue
                assert h-4*b==r
                if (m-h)%16==0: assert h==m
    return disc
assert test(2,9)==17
for i in range(2,100):
    for j in range(4*i+1,4*i+61):
        test(i,j)
print("The (9,2) case and 5,880 interior charge tests passed.")

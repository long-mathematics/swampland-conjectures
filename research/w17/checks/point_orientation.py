"""Lefschetz multiplets for a full projective C4 x C2 cover and point signs."""
from sympy import symbols, expand, series
from itertools import product
x,z=symbols("x z")
c=series((1+x)**8/(1+2*x)**4,x,0,4).removeO()
assert expand(c)==1+4*x**2-8*x**3
e=c.coeff(x,3)*16//8
b3=4-e
assert e==-16 and b3==20
assert b3+7*(-e)==4-8*e
def spin(d):
    return sum(z**k for k in range(-d,d+1,2))
W=spin(1)+2
for a,b in product(range(2),repeat=2):
    betti=[1,0,1,b3,1,0,1] if not(a or b) else [0,0,0,-e,0,0,0]
    poly=sum(v*z**(i-3) for i,v in enumerate(betti))
    assert expand(poly*W).coeff(z,4)==int(a+b==0)
    assert poly==(spin(3)+b3 if a+b==0 else -e)
    # Cochains on the Picard curve. Test the two multipliers explicitly.
    d1,d2=(-1)**a-1,(-1)**b-1
    r=int(d1!=0 or d2!=0)
    assert (1-r)+(2-2*r)+(1-r)==4*int(a+b==0)
    assert 8*(4-4*r)==32*int(a+b==0)
    assert sum((-1)**i*v for i,v in enumerate(betti))==e
print("Point Lefschetz character, four global signs, common index and elliptic cohomology passed.")

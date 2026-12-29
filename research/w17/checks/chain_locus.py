"""Group, period dimension and exceptional-set tests."""
from sympy import symbols, I, expand, Matrix
from math import comb

for g, m, chart, ambient, r, entries in [
        (102,2874,comb(9,4)-1,24,101,586296),
        (87,15,2*comb(8,4)-comb(7,4)-1,24-2*3,86,2610)]:
    assert chart-ambient==r==g-1
    assert m*(2*g)==entries
    # Nonnegative flag-orbit codimensions via the adjoint type grading.
    # Sym^2(V) with four blocks of types 3,2,1,0 of dimensions 1,g-1,g-1,1.
    neg1 = (g-1) + g*(g-1)//2
    neg2 = g-1
    neg3 = 1
    d = neg1+neg2+neg3
    assert d==g*(g+1)//2+g-1
    assert d + (m-1)*g == d + m*g-r-1
    assert g*(2*g+1) == 2*d+(g-1)**2+1
    # On a product, a loss in just one factor need not beat twice r.
    assert g<=2*r
A=Matrix([[1,I],[1,-I]])
assert A.det()==-2*I
a,b=symbols("a b",real=True)
f=(a+I*b)**2+(a-I*b)**3
assert expand(f*f.conjugate()).as_poly(a,b).domain.is_ZZ
print("Single-family flag loss, ambient automorphisms, paired parameters and reality passed.")

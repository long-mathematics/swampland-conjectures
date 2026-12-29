"""Boost descent and failure without rank control."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, symbols, simplify, diff, sqrt

a,b,c,d,t,z,x,n = symbols("a b c d t z x n", positive=True)
# t=sinh of the rapidity on its positive side.
M=Matrix([[a,0],[c*t,d*t]])
squared=(M.T*M).trace()+2*M.det()
assert simplify(diff(sqrt(squared),t).subs(t,0)-d)==0
# z=sech t and x=n tanh t. On the indicated interval det is nonnegative.
A=Matrix([[(a-x)/z,-c*x/(n*z)],[0,b]])
assert simplify(z**2*((A.T*A).trace()+2*A.det())-
                ((a-x+b*z)**2+(c*x/n)**2))==0
F=a+b
assert simplify((1-(x/n)**2)*F**2-(F-x)**2-(c*x/n)**2
                -(2*F*x-(1+c**2/n**2)*x**2-F**2*(x/n)**2))==0
assert max(2*Q(8,9),Q(5,4),5*Q(1,9))==Q(16,9)
# tanh t/t >= sech(t)^2 >= 99/100 throughout.
assert (2-Q(16,9)-Q(1,100))*Q(99,100)/2 > Q(1,12)
for a0,b0,n0,m0 in product(range(17),range(17),range(1,9),range(9)):
    if not a0 or n0<m0 or (m0 and not b0):
        continue
    A0,B0,N0,M0=a0,b0,n0,m0
    if a0>8*b0 and 2*m0>=n0:
        A0,B0,N0,M0=b0,a0,m0,n0
    assert A0>0 and 2*N0>=n0
    assert (1+Q(M0,N0)**2)*Q(A0,A0+B0)<=Q(16,9)
assert 53+50==103
print("Support descent: cusp, singular column choice, boost loss and height substitution passed.")

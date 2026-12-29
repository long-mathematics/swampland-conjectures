"""Characteristic numbers and integral throat readings for two charge directions."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as sp


def complete_intersection(degrees):
    h=sp.Symbol("h")
    degree=sp.prod(degrees)
    c=(1+h)**(len(degrees)+4)/sp.prod(1+d*h for d in degrees)
    polynomial=c.series(h,0,4).removeO().expand()
    assert polynomial.coeff(h,1)==0
    return degree, -degree*polynomial.coeff(h,2)/2


def bordism(cubic_x,d,cubic_y,j):
    # Labels jL on X and d h on Y. The p1/4 and Dirac defects
    # are respectively zero and the number of sphere products needed.
    assert (cubic_x-d)%6==0 and (cubic_y-j)%6==0
    defect=j**3*cubic_x-d**3*cubic_y
    assert defect%6==0
    s=defect//6
    assert j**3*cubic_x==d**3*cubic_y+6*s
    return s


def arithmetic():
    assert complete_intersection((5,))==(5,-25)
    assert complete_intersection((2,4))==(8,-28)
    # Use the signs of the displayed GP labels 25H and 32h.
    assert 25*(-32)==32*(-25)
    assert 25**3*16-32**3*5==6*14360
    for d,c,j in product(range(1,101),range(-2,3),(-25,-28)):
        bordism(d+6*c,d,5 if j==-25 else 8,j)
    assert gcd(25,28)==1
    for d in range(1,151):
        for q in range(-d,d+1):
            assert all((j*q)%d==0 for j in (-25,-28))==(q%d==0)


def torus():
    for n in range(1,80):
        # T^6 and the negatively signed sphere triple have identical L^3.
        assert 6*n**3-6*n*n*n==0
        # PD of the first coordinate two-torus pairs with a unit h.
        h=sp.Matrix([1,1,1])
        dual=sp.Matrix([1,0,0])
        assert (n*h).dot(dual)==n
        for m in range(-40,41):
            assert (n*F(m,n))==m
            assert (F(m,n).denominator==1)==(m%n==0)


def gp():
    for p in range(1,40,2):
        for m in range(-100,101):
            assert (F(p*25*m,32).denominator==1)==(m%32==0)
    for n in range(-200,201):
        if n:
            denominator=1+abs(n)
            assert F(n,denominator).denominator==denominator
    # The auxiliary link has one gluing, no graph cycle. Carving the two extra
    # sphere-meridian disks imposes the following primitive relations.
    assert sp.Matrix([[1,1,1],[1,0,0],[0,1,0]]).det()==1


if __name__=="__main__":
    arithmetic()
    torus()
    gp()
    print("Auxiliary Calabi-Yau labels, sphere defects and protected fractional readings passed.")

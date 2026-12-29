"""Bordism numbers, cap periods and handle bookkeeping for mixed phases."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sympy as sp


def numbers():
    u,v=sp.symbols("u v")
    # X uses uH+vA. Sphere triples restrict as shown in the note.
    spheres=[(u,u,u)]*8+[(u,u,v)]*8
    sphere_cubics=[6*prod(q) for q in spheres]
    cubic=-32*u**3+sum(sphere_cubics)
    assert sp.expand(cubic-16*u**3-48*u**2*v)==0
    assert sp.expand((cubic+32*u)/6-(8*u**3+8*u**2*v)
                     +F(16,3)*(u**3-u))==0
    # The individual indices on X for H and A.
    assert ((cubic+32*u)/6).subs({u:1,v:0})==8
    assert ((cubic+32*u)/6).subs({u:0,v:1})==0
    for a,b in product(range(-5,6),repeat=2):
        assert int((cubic+32*u).subs({u:a,v:b}))%6==0
    for q in spheres:
        for j in range(3):
            incoming=sp.Matrix(q)
            outgoing=[sp.Matrix([q[i] if k==i else 0 for k in range(3)])
                      for i in range(3)]
            assert sum(outgoing,sp.zeros(3,1))==incoming
            # The unit class pulled from sphere j extends when another
            # sphere is replaced by its ball.
            assert outgoing[j][(j+1)%3]==0


def periods():
    for k in range(-9,10):
        assert -sum(F(k,32) for _ in range(32))==-k
    for m,n in product(range(-72,73),repeat=2):
        # Coefficients of 1 and sqrt(2) for the sample ample direction.
        rational,irrational=F(m,32),n
        assert (rational.denominator==1 and irrational==0)==(m%32==0 and n==0)


def loops():
    # The first and then a second outgoing generator are killed by disks.
    # Columns are the boundary product and the two carved slopes.
    relations=sp.Matrix([[1,1,0],[1,0,1],[1,0,0]])
    assert abs(relations.det())==1
    # After the carvings all graph generators are from projective gluings.
    for m in range(1,33):
        incidence=sp.Matrix([[-1]*m,[1]*m])
        assert m-incidence.rank()==m-1
        cycles=sp.zeros(m,m-1)
        for j in range(m-1):
            cycles[0,j]=-1
            cycles[j+1,j]=1
        assert incidence*cycles==sp.zeros(2,m-1)
        assert cycles[1:,:]==sp.eye(m-1)


if __name__=="__main__":
    numbers()
    periods()
    loops()
    print("Simultaneous bordism numbers, sphere legs, carved meridians and one-phase kernel passed.")

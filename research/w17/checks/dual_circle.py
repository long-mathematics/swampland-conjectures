"""Integral bookkeeping for every nontrivial flat Gross-Popescu circle lift."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import gcd


G=tuple(product(range(8),repeat=2))


def det(x,y):
    return (x[0]*y[1]-x[1]*y[0])%8


def mult(a,x):
    return tuple(a*t%8 for t in x)


def minus(x,y):
    return tuple((u-v)%8 for u,v in zip(x,y))


def add(x,y):
    return tuple((u+v)%8 for u,v in zip(x,y))


def test(h):
    # Dual character measured in eighths via the polarization commutator.
    d=gcd(8,*h)
    a=8//d
    c={x:det(h,x) for x in G}
    K={x for x in G if c[x]==0}
    assert len(K)==64//a
    assert {det(x,y) for x in K for y in K}==set(range(0,8,a))
    choices=[x for x in G if c[x]==d]
    g,f=next((g,f) for g in choices for f in K if det(g,f)==1)
    assert K=={add(mult(a*i,g),mult(j,f))
               for i in range(d) for j in range(8)}
    phi={y:det(g,y)%a for y in K}
    assert set(phi.values())==set(range(a))
    assert {y for y in K if not phi[y]}=={mult(a,x) for x in G}
    for alt in choices:
        assert all(det(alt,y)%a==phi[y] for y in K)
    # Projection of a decomposable two-cycle with base windings i,j.
    # The oriented slice has loop class i*y-j*x.
    for x,y in product(G,repeat=2):
        i,j=c[x]//d,c[y]//d
        loop=minus(mult(i,y),mult(j,x))
        assert loop in K and phi[loop]==det(x,y)%a
    # Linking, Gysin index and harmonic normalization.
    assert 64//a//a==d*d
    assert Q(d*a,8)==1
    assert all((Q(t,a).denominator==1)==(t%a==0)
               for t in range(-18,19))
    return a


def fm():
    # Exterior algebra over a marked four-torus and its dual.
    def wedge(left,right):
        if set(left)&set(right):
            return (),0
        return tuple(sorted(left+right)),(-1)**sum(i>j for i in left for j in right)
    p={():1}
    for i in range(4):
        for term,n in list(p.items()):
            key,s=wedge(term,(i,i+4))
            p[key]=s*n
    def push(x):
        out={}
        for a,n in x.items():
            for b,m in p.items():
                c,s=wedge(a,b)
                if s and c[:4]==(0,1,2,3):
                    out[tuple(i-4 for i in c[4:])]=n*m*s
        return out
    assert push({():1})=={(0,1,2,3):1}
    assert push({(0,1,2,3):1})=={():1}
    assert push({(0,1):1,(2,3):8})=={(0,1):-8,(2,3):-1}
    # PD of the unit torus e0,e1 on the source goes to minus PD
    # of e2*,e3*, a unit torus for the dual polarization.
    assert push({(2,3):1})=={(0,1):-1}


if __name__=="__main__":
    fm()
    count=Counter(test(h) for h in G if h!=(0,0))
    assert count=={2:3,4:12,8:48}
    print("Fourier transform, all 63 characters, Wang slices and magnetic denominators passed.")

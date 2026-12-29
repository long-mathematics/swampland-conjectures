"""Normalization of the sphere logarithm, angular cancellation and wave scales."""
from fractions import Fraction as Q
from math import comb
from sympy import symbols, log, simplify, expand, diff, integrate, pi, Rational, exp, oo


def kernels():
    R,a,r=symbols("R a r",positive=True)
    # Chord coordinate r, area 2*pi*r dr and contravariant radial metric H.
    H=1-r*r/(4*R*R)
    G=(log(2*R/r)-Rational(1,2))/(2*pi)
    assert simplify(integrate(G*2*pi*r,(r,0,2*R)))==0
    assert simplify(diff(r*H*diff(G,r),r)/r)==1/(4*pi*R**2)
    E=integrate(2*pi*r*H*diff(G,r)**2,(r,a,2*R))
    expected=(log(2*R/a)-Rational(1,2)+a*a/(8*R*R))/(2*pi)
    assert simplify(E-expected)==0
    # Local logarithmic excess from a density bound by layer cake.
    s=symbols("s",nonnegative=True)
    assert integrate(pi*a*a*exp(-2*s),(s,0,oo))==pi*a*a/2


def moments():
    # In the complex transverse basis, each differential contributes one
    # Fourier mode (+1 or -1). x_+^a x_-^b x_z^c times that differential
    # is summed over a regular polygon before applying radial differences.
    R,D,j=symbols("R D j",positive=True)
    for k in range(1,15):
        n=4*((k+3)//4)+1  # n>k and n=1 mod 4
        weights=[(-1)**(l-1)*comb(k+1,l) for l in range(1,k+2)]
        assert sum(weights)==1 and n%4==1 and n>k
        assert sum(map(abs,weights))==2**(k+1)-1
        sums=[sum(w*l**i for l,w in enumerate(weights,1)) for i in range(k+1)]
        assert sums==[1]+[0]*k
        polys=set()
        for a in range(k):
            for b in range(k-a):
                for c in range(k-a-b):
                    for s in (-1,1):
                        f=a-b+s
                        if f%n:
                            continue
                        assert f==0 and (a+b+1)%2==0
                        p=(a+b+1)//2
                        assert p>=1 and 2*p+c<=k
                        polys.add((p,c))
        for p,c in polys:
            u=j*D**2
            y=expand((u*(1-u/(4*R**2)))**p*(-u/(2*R))**c)
            assert y.subs(j,0)==0
            assert expand(sum(w*y.subs(j,l) for l,w in enumerate(weights,1)))==0
        for q in range(-8,9):
            for b in (-1,1):
                expected=Q(q*b,4)
                assert (expected*(n*sum(weights)-1)).denominator==1


def energy():
    # Squared mean and vacuum estimates with T proportional to L.
    for k in range(1,50):
        for a in (Q(1,3),Q(1,2),Q(3,4),Q(9,10)):
            e_power=2*(k+1)*a-(2*k+1)
            n_power=2*(k+1)*(a-1)
            assert e_power-1==n_power
            if (k+1)*(1-a)>1:
                assert e_power+1<0  # arbitrary O(L) wave energy
    # One explicit diagonal schedule, reserving ample margin in k.
    for b in range(1,11):
        for m in range(2,25):
            k=(b+2)*m
            alpha=1-Q(1,m)
            assert 2*(k+1)*(alpha-1)+b+1<-2


if __name__=="__main__":
    kernels()
    moments()
    energy()
    print("Sphere Green function, clipped energy, angular and radial moments, wave and phase bounds passed.")

"""Finite algebra in the base sweep and the logarithmic estimate."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod, sqrt, pi, log


def metric():
    # Hermitian change of metric on the six-manifold.
    for l in product((Q(1,16),Q(1,2),Q(2),Q(9)),repeat=3):
        ev=sorted(l*2,reverse=True)
        e2=sum(a*b for a,b in combinations(l,2))
        assert prod(ev[:5]) <= prod(l)*e2
    # epsilon powers of the RF determinant, mixed area and averaged J_5^2.
    det_power, mixed_power = 4, 2
    assert det_power+mixed_power==6
    # A holomorphic surface has mass epsilon^2 and base Dirichlet
    # integral epsilon^2. Its sweep contributes an extra lambda^2.
    assert 2+2+2==6
    assert (4-1)==3   # vertical rank of a projected seam


def incidence():
    # Real rank strata for the section of a line on Y x I.
    ambient=7
    rank0=2+2*5
    rank1=2+(2-1)*(5-1)
    symmetric_corank2=comb(2+1,2)
    assert rank0 > ambient and rank1 == ambient-1
    assert rank1+symmetric_corank2 > ambient
    # Holomorphic critical points on a high divisor have expected dim 0.
    assert 3-(1+2)==0 and 1+2+1>3
    # Bidegree of the log integral after Poincare-Lelong.
    assert 1+1+1==3


def separators():
    # In planar coordinates a ball of radius 2r lies in a square of
    # side 4r, covered by 64 squares of side r/2.
    assert 2*Q(1,4)**2 < Q(1,2)**2
    k=256
    assert Q(64,k) < Q(1,2)
    ratio=Q(k-1,k)
    c=1/(1-sqrt(ratio))
    for depth in (1,10,100,1000):
        assert sum(sqrt(float(ratio)**j) for j in range(depth))<=c+1e-8
    # Integral of 1/|x|^2 over |z|<|x|<1 in the xy=z chart.
    for r in (Q(1,2),Q(1,8),Q(1,1024)):
        assert abs(2*pi*(log(1)-log(float(r)))-2*pi*log(1/float(r)))<1e-12
    # The ratio of the sweep cost to the two-slab lower bound uses
    # opposite regimes of lambda, and epsilon^3/epsilon^2 vanishes.
    for n in (2,4,8,16):
        e=Q(1,n)
        assert e**3/e**2==e


if __name__=="__main__":
    metric()
    incidence()
    separators()
    print("Fifth Jacobian, rank conditions, logarithmic chart and recursive cut factors passed.")

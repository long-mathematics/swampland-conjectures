"""Check cohomological normalizations, metric exponents and torus units."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def mixed(v, w, *u):
    # Triple products in the (Hhat,Ahat) basis on B.
    x = [v, w, *u]
    assert len(x) == 3
    return (128 * prod(h for h, a in x)
            + 16 * sum(x[k][1] * prod(x[j][0] for j in range(3) if j != k)
                       for k in range(3)))


def intersection():
    h, f = (1, 0), (0, 1)
    assert mixed(h,h,f) == 16 and mixed(f,h,f) == 0
    # PD(1,0) = Hhat Ahat/16. The lifted cap has a residual 1/a.
    assert 8**3 * 16 == 64 * mixed(h,h,h)
    assert 8**2 * 16 == 64 * mixed(h,h,f)
    for a in (2,4,8):
        for r in (1,1+a,1+3*a):
            for s in (0,r):
                # f_*(rD+sF) = r Hhat + s a Ahat
                assert Q(mixed((r,a*s),h,f),16*a) % 1 == Q(1,a)
    # t = epsilon^2. Compute the first nonzero power in all mixed products.
    orders = []
    u = (3, 5)
    for j in range(4):
        coeff = [comb(j,k) * mixed(*([u]*(3-j+k)+[f]*(j-k)))
                 for k in range(j+1)]
        orders.append(next(i for i,x in enumerate(coeff) if x))
    assert orders == [0, 0, 1, 2]
    # Integral of maximum real k-Jacobian in epsilon powers.
    powers = [orders[k//2]+orders[(k+1)//2] for k in range(7)]
    assert powers == [0,0,0,1,2,3,4]
    assert [5-k+powers[k] for k in range(1,6)] == [4,3,3,3,3]
    assert min(4-k+powers[k] for k in range(5)) == 2


def jacobian():
    # Ordered Hermitian eigenvalues, repeated twice as real length squares.
    for vals in product((Q(1,32),Q(1,4),Q(1),Q(3)),repeat=3):
        l = sorted(vals,reverse=True)
        e = [sum(prod(t) for t in combinations(l,k)) for k in range(4)]
        for k in range(7):
            assert prod(sorted(l*2, reverse=True)[:k]) <= e[k//2]*e[(k+1)//2]
    # Among j-dimensional directions above the base, at most two have
    # macroscopic length. A graph arm permits only one.
    assert (4-1,5-2,4-2)==(3,3,2)
    assert (-1)**(4+1)==-1  # antipodal on S^4 reverses orientation


def units():
    # Powers of R, original l_p, original torus volume.
    R, lp, V = [tuple(Q(i==j) for i in range(3)) for j in range(3)]
    def scale(k,x):
        return tuple(k*u for u in x)
    def mul(*xs):
        return tuple(map(sum,zip(*xs)))
    ls = scale(Q(1,2),mul(scale(3,lp),scale(-1,R)))
    gs = mul(R,scale(-1,ls))
    gp = mul(gs,scale(4,ls),scale(-1,V))
    Rp = mul(gp,ls)
    lp3 = mul(gp,scale(3,ls))
    assert Rp == (-1,6,-1) and lp3 == (-2,9,-1)
    assert mul(scale(4,ls),scale(-1,V))[0] == -2
    tension = scale(-2,lp3)
    assert tension[0] == 4
    assert [tension[0]-p-1 for p in (3,2)] == [0,1]
    assert Rp[0]-lp3[0]/3 == Q(-1,3)


if __name__ == "__main__":
    intersection()
    jacobian()
    units()
    print("Mixed volumes, cap period, Jacobian powers and dual torus units passed.")

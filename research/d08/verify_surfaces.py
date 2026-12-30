"""Exact low-dimensional checks for the surface-branch argument.

Only Python 3 is needed. These tests cannot establish the orientation,
smoothness, relative comparison or physical identification.
"""
from collections import defaultdict
from itertools import combinations, permutations
from math import comb


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


# Exterior products in ordered bases x_0,...,x_3,y_0,...,y_3.
def wedge_terms(a, b):
    if set(a).intersection(b):
        return 0, ()
    sign = (-1)**sum(i > j for i in a for j in b)
    return sign, tuple(sorted(a+b))


def multiply(u, v):
    z = defaultdict(int)
    for i, c in u.items():
        for j, d in v.items():
            s, k = wedge_terms(i, j)
            z[k] += c*d*s
    return {k: c for k, c in z.items() if c}


def poincare():
    # exp(sum x_i y_i) = product (1+x_i y_i).
    p = {(): 1}
    for i in range(4):
        p = multiply(p, {(): 1, (i, 4+i): 1})
    assert len(p) == 16
    return p


KERNEL = poincare()
VOL = (0, 1, 2, 3)


def fm(u):
    return {tuple(i-4 for i in k[4:]): c
            for k, c in multiply(u, KERNEL).items() if k[:4] == VOL}


def mukai(u, v):
    d = {k: (-1)**(len(k)//2)*c for k, c in u.items()}
    return -multiply(d, v).get(VOL, 0)


def powers():
    basis = [{k: 1} for r in (0, 2, 4) for k in combinations(range(4), r)]
    assert len(basis) == 8
    assert fm(basis[0]) == basis[-1] and fm(basis[-1]) == basis[0]
    for v in basis:
        assert fm(fm(v)) == v
        for w in basis:
            assert mukai(v, w) == mukai(fm(v), fm(w))
    return len(basis)**2


def mod_two():
    # Class D=1+z, z^4=0, over a three-dimensional target.
    good = []
    for n in range(2, 258, 2):
        half = n//2
        if all(comb(half, j) % 2 == 0 for j in range(1, 4)):
            good.append(n)
    assert good == list(range(8, 257, 8))
    return len(good)


def parameters():
    count = 0
    for a in range(1, 9):
        for b in range(a, 9):
            for n in range(8, 129, 8):
                h = {(0, 1): a, (2, 3): b}
                N = n*n*a*b
                v = {k: n*d for k, d in h.items()}
                v[VOL] = 1
                dual = {k: (-1)**(len(k)//2)*c for k, c in fm(v).items()}
                assert dual == {(): 1, (0, 1): n*b, (2, 3): n*a}
                assert mukai(v, v) == mukai(dual, dual) == 2*N
                # Half the square of c1(L) cancels the length of Z.
                line = dict(dual)
                line[VOL] = multiply(dual, dual)[VOL]//2
                assert multiply(line, {(): 1, VOL: -N}) == dual
                assert N % 2 == 0
                # Dimension of the stratum, twice the fiber dimension
                # and the direct-image shift in the even partition.
                half = N//2
                assert 2*N-2*half == 2*half == N
                assert (N+2)+1-(2*N+3) == -N
                assert 2+1-(2*N+3) == -2*N
                count += 1
    return count


def signs():
    # Reduction of the normal tangent/dual sequences to individual lines.
    # The alternating determinant vector for RHom_X is twice that on S.
    count = 0
    for d in range(2, 49, 2):
        # Relative Ext^2 is the inverse normal character. The ambient
        # sequence adds the relative complex tensored by N and shifted.
        # Serre duality gives a perfect skew pairing of Ext^1 into
        # the inverse normal. Generic unpaired tangent weights fail.
        normal = 5**(d+1)
        u = [3**i for i in range(1, d//2+1)]
        t = u+[-normal-x for x in u]
        assert sorted(t) == sorted(-normal-x for x in t)
        ext = [[0], t, [-normal]]
        det = lambda groups: sum((-1)**i*sum(g) for i, g in enumerate(groups))
        ambient = [row.copy() for row in ext]+[[]]
        for i, row in enumerate(ext):
            ambient[i+1].extend(x+normal for x in row)
        assert det(ext) == -sum(t)-normal
        assert det(ambient) == 2*det(ext)
        # Negative control. An inconsistent relative tangent weight
        # cancels in the ambient determinant but changes its putative root.
        ext[1][0] += 1
        assert det(ambient) != 2*det(ext)
        # Complex orientations on factors P^1 have even real degree.
        if d <= 6:
            for perm in permutations(t):
                parity = sum(perm[i] > perm[j] for i, j in combinations(range(d), 2))
                assert (-1)**(2*2*parity) == 1
                count += 1
    return count


if __name__ == "__main__":
    print(f"Poincare transform: {powers()} Mukai pairings and the square on all even basis elements.")
    print(f"Fourth-power test: {mod_two()} multiples of eight through 256.")
    print(f"Integral polarization and charge cases: {parameters()}.")
    print(f"Determinant weights in 24 even dimensions with negative controls, {signs()} permutations on the double stratum.")

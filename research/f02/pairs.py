"""Two Legendre parameters. Run with SageMath's Python. No floating point."""
from math import isqrt, lcm
from collections import defaultdict, Counter
from fractions import Fraction
from sage.all import ZZ, matrix, identity_matrix
from verify import reduced


def even(triple):
    a, _, c = triple
    return a % 2 == c % 2 == 0


def exponent(m, n):
    return 7 if m and n else 14 if m else 17


def det(m):
    a, b, c = m
    return a*c-b*b


def root(n):
    a = isqrt(n)
    assert a*a == n
    return a


def kernel(Q, J, s):
    I = identity_matrix(ZZ, J.nrows())
    assert J*J == s*s*I
    U = (J-s*I).right_kernel_matrix()
    assert U.nrows()*2 == J.nrows() and U.index_in_saturation() == 1
    G = U*Q*U.transpose()
    assert G.is_positive_definite()
    return G.det()


def determinants(limit=24):
    B = matrix(ZZ, [[0, 1], [-1, 0]])
    Q = B.tensor_product(B)
    Q4 = Q.tensor_product(Q)
    def action(m):
        a, b, c = m
        return matrix(ZZ, [[a, b], [b, c]])*B
    tested = Counter()
    for m in reduced(limit):
        D, U = det(m), action(m)
        UU = U.tensor_product(U)
        XX = kernel(Q, UU, D)
        for n in reduced(limit):
            E, V = det(n), action(n)
            s = isqrt(D*E)
            if s*s != D*E:
                continue
            UV = U.tensor_product(V)
            XY = kernel(Q, UV, s)
            XXXY = kernel(Q4, UU.tensor_product(UV), D*s)
            L, F = lcm(D, E), lcm(D**3, E)
            j = exponent(even(m), even(n))
            assert XX == D*(1 if even(m) else 4)
            assert XY == L*(1 if even(m) and even(n) else 4)
            assert XXXY == L**3*F*(1 if even(m) and even(n) else 256)
            total = 12*(4*XX)**3*(4*XY)**3*XXXY
            assert total == 3*2**(2*j)*D**3*L**6*F
            VV = V.tensor_product(V)
            YY = kernel(Q, VV, E)
            XXYY = kernel(Q4, UU.tensor_product(VV), D*E)
            k = 7 if even(m) and even(n) else 16 if even(m) or even(n) else 17
            assert YY == E*(1 if even(n) else 4)
            assert XXYY == D**2*E**2*L**2*(1 if even(m) and even(n) else 256)
            total = 12*(4*XX)*(4*YY)*(4*XY)**4*XXYY
            assert total == 3*2**(2*k)*(D*E)**3*L**6
            tested[even(m), even(n)] += 1
    assert len(tested) == 4
    print("Saturated pairs by even diagonals:", dict(tested))


def enclosure(limit=16384):
    by_det = [[0, 0] for _ in range(limit+1)]
    for m in reduced(limit):
        a, b, c = m
        h = (2 if b == 0 else 3 if 2*b == a else 1) if a == c else 1
        by_det[det(m)][even(m)] += 6//h
    groups = defaultdict(list)
    for D in range(1, limit+1):
        if sum(by_det[D]):
            g = max(i for i in range(1, isqrt(D)+1) if D % (i*i) == 0)
            groups[D//(g*g)].append((D, g))
    scale = 10**24
    lo, lo22, terms, upper_weight = 0, 0, 0, 0
    for d, group in groups.items():
        for D, u in group:
            a, b = by_det[D]
            upper_weight += (a+b)*scale//(d*d*u**3)+1
            for E, _ in group:
                x, y = by_det[E]
                # Common factor 2^17 in the denominator.
                numerator = a*(x+y)+8*b*x+1024*b*y
                denominator = (2**17)*lcm(D, E)**3*root(D**3*lcm(D**3, E))
                lo += numerator*scale//denominator
                numerator22 = a*x+2*(a*y+b*x)+1024*b*y
                denominator22 = (2**17)*lcm(D, E)**3*root(D*E)**3
                lo22 += numerator22*scale//denominator22
                terms += 1
    bound = (Fraction(54, limit**3)
             + Fraction(45*upper_weight, 256*scale*limit**2))
    hi = Fraction(lo+terms, scale)+bound
    print("Truncation, pairs, upper weighted sum:", limit, terms,
          upper_weight//scale+1)
    print("Normalized constant in units of 10^-15:",
          lo//10**9, hi*10**15//1+1)
    hi22 = Fraction(lo22+terms, scale)+Fraction(208, limit**2*isqrt(limit))
    print("Normalized 2+2 constant in units of 10^-15:",
          lo22//10**9, hi22*10**15//1+1)


if __name__ == "__main__":
    determinants()
    enclosure()

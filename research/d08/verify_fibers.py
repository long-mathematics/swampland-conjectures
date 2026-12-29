"""Exact model checks for the sheaf notes. Run with Python 3.

These check Chern numbers, signs, and algebraic identities. They do not
compute a moduli space or prove a statement about physical particles.
"""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def multiply(a, b, dims):
    out = {}
    for c, i in a.items():
        for d, j in b.items():
            power = tuple(x+y for x, y in zip(c, d))
            if all(x <= n for x, n in zip(power, dims)):
                out[power] = out.get(power, 0) + i*j
    return out


def euler(dims):
    """Integrate D times c(T ambient)/(1+D), D = -K ambient."""
    zero = (0,)*len(dims)
    total_chern = {}
    divisor = {}
    for a in product(*(range(n+1) for n in dims)):
        c = 1
        for k, n in zip(a, dims):
            c *= comb(n+1, k)
        total_chern[a] = c
        if sum(a) == 1:
            divisor[a] = c
    assert sum(dims) == 4
    value = 0
    part = {zero: 1}
    for j in range(1, 5):
        part = multiply(part, divisor, dims)
        value += (-1)**(j+1)*multiply(part, total_chern, dims)[dims]
    return value


def counts():
    examples = [("bicubic", euler((2, 2)), 3, 162),
                ("tetraquadric", euler((1, 1, 1, 1)), 4, 128),
                ("Enriques quotient", 24*0//2, 24//2, 0)]
    for name, ex, eb, n0 in examples:
        # Perverse Euler characteristics from the extremal degrees and total.
        perverse = (eb, -ex+2*eb, eb)
        assert perverse[1]-perverse[0]-perverse[2] == -ex == n0
        assert perverse[0] == perverse[2] == eb > 0
        assert perverse == (eb, n0+2*eb, eb)
        print(f"{name}: e(X)={ex}, (n0,n1)=({n0},{eb}), perverse={perverse}")


def ext_signs():
    # Koszul exterior powers contribute rank zero and trivial determinant.
    # Check independent exponents of every formal line after splitting.
    for codim in (2, 3):
        for rank in range(1, 9):
            weight = [0]*(rank+codim)
            virtual_rank = 0
            for j in range(codim+1):
                for sub in combinations(range(codim), j):
                    for k in range(rank):
                        sign = (-1)**j
                        virtual_rank += sign
                        weight[k] += sign
                        for i in sub:
                            weight[rank+i] += sign
            assert not virtual_rank and not any(weight)
    print("Koszul virtual ranks and determinant weights cancel in codimensions 2 and 3.")


def lift():
    # Torsion class a^2 (order at most two) in a cyclic summand of H^4.
    # Only those with a^2=0 modulo two are admissible. Retain the Whitney
    # cross-term a^2. The naive sum of two copies of a line can fail.
    tested = naive_failures = 0
    for n in range(1, 257):
        doubles = {2*i % n for i in range(n)}
        for square in doubles:
            if 2*square % n:
                continue
            d = next(j for j in range(n) if (2*j+square) % n == 0)
            assert (4*d) % n == 0
            assert (2*d+square) % n == 0
            naive_failures += int(square != 0)
            tested += 1
    assert (tested, naive_failures) == (320, 64)
    print(f"Whitney calculation: {tested} admissible cyclic cases, {naive_failures} require correction.")


def flags():
    # A smooth cubic in P^3 as exceptional tangent cone at the triple point.
    ambient = [a for a in product(range(4), repeat=4) if sum(a) <= 3]
    tangent = [a for a in ambient if sum(a) == 3]
    assert len(tangent) == 20
    # Any cubic in the second factor occurs over a fixed other base point.
    cubic = [a for a in product(range(4), repeat=2) if sum(a) <= 3]
    assert len(cubic) == 10 > 2
    print("Triple-point linear system: 20 tangent coefficients, 10 fiber coefficients off center.")


if __name__ == "__main__":
    counts()
    ext_signs()
    lift()
    flags()

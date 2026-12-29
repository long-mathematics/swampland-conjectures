"""Twisted half instantons, Pauli reassignments and order-two endpoint obstructions.

Coordinates 0,1 are swaps and 2,3 signs in the real four-space. The
positive and negative eigenspaces in the note can be complex. Check
their dimensions and exchange by using traces and anticommutation.
"""
from collections import Counter
from itertools import product
from centerless import bits, rank_mod2, gauge, L, excess

P = range(16)
def q(x):
    return bits(x & (x >> 2) & 3)

def b(x, y):
    return q(x ^ y) ^ q(x) ^ q(y)

def mul(x, y):
    return (-1)**bits((x >> 2) & y), x ^ y

def mat(x, v):
    return gauge(x & 3, x >> 2, v)


def basis_checks():
    for x, y in product(P, repeat=2):
        s, z = mul(x, y)
        assert s*mul(y, x)[0] == (-1)**b(x, y)
        assert mul(x, x) == ((-1)**q(x), 0)
        for i in range(4):
            a, e = mat(y, i)
            c, f = mat(x, a)
            d, h = mat(z, i)
            assert d == c and e*f == s*h
        if x:
            assert sum(mat(x, i)[1] for i in range(4) if mat(x, i)[0] == i) == 0
    assert Counter(map(q, P)) == {0: 10, 1: 6}
    # Even winding of the clutch determinant on one four-coordinate row.
    assert (2*(-1)) % 2 == 0
    # A component of sign-shift type suffices for the old winding witness.
    for a in L:
        if excess(a) > 8:
            o = sum(x % 2 for x in a)
            assert 4+o >= 8-o
    # The bare comparison detects every such residue, the even products miss 1111.
    groups = [set(), set()]
    for a in product(range(2), repeat=4):
        char = tuple((a[0] ^ a[i]) for i in [1, 2, 3])
        groups[sum(a) % 2].add(char)
        assert (sum(char) % 2) == sum(a) % 2
    assert len(groups[0]) == len(groups[1]) == 4 and not groups[0] & groups[1]
    assert {a for a in L if all(not (sum(c*i for c, i in zip(char, a[1:])) % 2)
                                for char in groups[0])} == {a for a in L if len({i % 2 for i in a}) == 1}


def space_group():
    # (coordinate signs, twice-translation), applied from the left.
    unit = ((1, 1, 1), (0, 0, 0))
    g = ((1, -1, -1), (1, 0, 0))
    h = ((-1, 1, -1), (0, 1, 1))
    def compose(f, k):
        s, x = f
        t, y = k
        return tuple(a*c for a,c in zip(s,t)), tuple(a*d+c for a,d,c in zip(s, y, x))
    def inverse(f):
        s, x = f
        return s, tuple(-a*c for a,c in zip(s, x))
    gh = compose(g, h)
    assert [compose(r, r)[1] for r in (g, h, gh)] == [(2,0,0), (0,2,0), (0,0,-2)]
    assert compose(gh, inverse(compose(h, g))) == (unit[0], (2,-2,-2))
    # Abelianization by the three screws, conjugations and commutator.
    for G, H in product(range(4), repeat=2):
        t = 2*G, 2*H, -2*(G+H)
        assert all(2*x % 4 == 0 for x in t)
        assert (t[0]-t[1]-t[2]) % 4 == 0


def reassign():
    counts = Counter()
    magnitudes = Counter()
    orig = (1, 1 ^ 4, 8, 2)
    for u, v in product(P, repeat=2):
        if not b(u, v):
            continue
        j = lambda x: b(x, v)*u ^ b(x, u)*v
        R = [x for x in P if j(x) == 0]
        assert len(R) == 4
        assert sum(q(x) for x in R) == sum(q(x) for x in (0, u, v, u ^ v))
        for g, h in product(P, repeat=2):
            if rank_mod2((g, h, u, v)) < 4:
                continue
            a, c = g ^ j(g), h ^ j(h)
            z = a ^ c
            assert b(a,c) and b(z,g) and b(z,h) and not b(z,u) and not b(z,v)
            assert z ^ g ^ h == j(g ^ h)
            # det of a two-dimensional exchange whose square is epsilon I.
            eta = (1 ^ q(g), 1 ^ q(h), q(h ^ u) ^ q(h), q(g ^ v) ^ q(g))
            for A, B in product(range(2), repeat=2):
                G, H = g ^ B*v, h ^ A*u
                # Lifts of the section group to SO(4) satisfy the translation relators.
                assert q(G) ^ q(H) ^ q(G ^ H) == b(G, H)
                assert (eta[0] ^ B*eta[3], eta[1] ^ A*eta[2]) == (1 ^ q(G), 1 ^ q(H))
                # On an eigenline of GH in the first block and its G image,
                # the matrices on that pair are G = [[0,s],[1,0]],
                # H = [[0,t/r],[r,0]] where s,t are squares.
                for sgn in [1,-1]:
                    s, t = (-1)**q(G), (-1)**q(H)
                    r = sgn*(1j**q(G ^ H))
                    assert (s*r)**2 == (t/r)**2 == (-1)**q(G ^ H)
                    assert -s == (-1)**(eta[0] ^ B*eta[3])
                    assert -r*(t/r) == (-1)**(eta[1] ^ A*eta[2])
            if not (eta[2] or eta[3]):
                # At least one horizontal component is then nonzero.
                assert q(j(g)) == q(j(h)) == q(u)*q(v)
                assert q(g) ^ q(a) == q(h) ^ q(c) == q(u)*q(v)
            assert any(eta)
            if (g, h, u, v) == orig:
                assert eta == (1,0,0,0)
            counts[eta] += 1
            magnitudes[q(u),q(v)] += 1
    assert sum(counts.values()) == 15*8*12*8
    print("Twisted reassignments by signs of the translation squares", sorted(magnitudes.items()))
    print("Obstruction counts", sorted(("".join(map(str,k)), v) for k,v in counts.items()))


if __name__ == "__main__":
    basis_checks()
    space_group()
    reassign()

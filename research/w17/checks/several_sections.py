"""Small translation subgroups, elliptic intersections and gluing ranks."""
from itertools import product

G = tuple(product(range(8), repeat=2))


def span(v, w):
    return frozenset(((i*v[0]+j*w[0]) % 8, (i*v[1]+j*w[1]) % 8) for i, j in G)


def exp_mod(k):
    return min(n for n in (1, 2, 4, 8) if
               all((n*x % 8, n*y % 8) in k for x, y in G))


groups = {span(v, w) for v, w in product(G, repeat=2)}
small = [k for k in groups if len(k) <= 8]
extended = {span(v, (4*w[0], 4*w[1])) for v, w in product(G, repeat=2)
            if (v[0]*w[1]-v[1]*w[0]) % 8 == 1}
assert len(extended) == 6 and all(len(h) == 16 for h in extended)
# On the v-period line an imaginary coefficient j/8 is permitted iff 2j/8 is integral.
assert {v for v in G if 2*v[1] % 8 == 0} in extended
assert len(small) == 26
for k in small:
    assert any(k <= h for h in extended)
    s = len(k)
    b = 8//s
    e = exp_mod(k)
    if s > 1:
        assert e % (2*b) == 0
    for n in range(e, 257, e):
        rank = -(-n//(2*b))
        multiplicities = [min(rank, max(0, n-i*rank)) for i in range(2*b)]
        assert sum(multiplicities) == n
        assert 1 <= max(multiplicities) <= rank
        extra = 4 if s == 1 and n % 16 else 0
        assert rank*b == n//2+extra
        for m in range(n//2, n//2+20):
            tail = m-rank*b
            if tail < 0:
                assert s == 1 and n % 16 == 8 and 0 <= m-n//2 <= 3
            else:
                assert rank*b+tail == m and multiplicities[0] >= 1
print("26 small subgroups in the six marked stabilizers. All rank and tail tests passed.")

"""Node conditions, rank rigidity and twists on ruling chains."""
from itertools import product
from math import gcd

for r, s in product(range(1, 16), repeat=2):
    for t in range(1+min(r, s)):
        assert r*s-t*(r+s-t) == (r-t)*(s-t) >= 0
for length in range(1, 8):
    for ranks in product(range(1, 5), repeat=length):
        bound = sum(x*x for x in ranks)-sum(x*y for x, y in zip(ranks, ranks[1:]))
        assert 2*bound == ranks[0]**2+ranks[-1]**2+sum(
            (x-y)**2 for x, y in zip(ranks, ranks[1:]))
        assert (bound == 1) == (max(ranks) == 1)
    for values in product(range(-2, 3), repeat=length):
        if sum(values) == 0:
            assert all(sum(values[:i]) <= 0 and sum(values[i:]) <= 0
                       for i in range(1, length)) == (not any(values))
for m in (1, 2, 3):
    assert m*m < 16
    for x, y in product(range(8), repeat=2):
        if gcd(x, y, 8) == 1:
            assert 8//gcd(m*x, m*y, 8) == 8//gcd(8, m)
            for a, b in product((0, 4), repeat=2):
                assert (m*x+a) % 8 or (m*y+b) % 8
print("Node, simple-rank, stability and primitive shift tests for ruling chains passed.")

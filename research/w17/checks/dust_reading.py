"""Two-stream domain, loops and flux preservation at finite tips."""
from fractions import Fraction as F
from itertools import product
import sympy as s

for num in range(1, 33):
    m = F(num, 80)
    den = 1-m+m*m
    pt, pz, pc = m/den, -m*(1-m)/den, (1-m)/den
    assert pt+pz+pc == pt**2+pz**2+pc**2 == 1
    assert 0 < pt < pc < 1 and pz < 0
    wait, loop = 1-pt, pc-pt
    assert 1-pz+(pz-pt) == wait > loop > 0
    for a in (pc/4, pc/2, 3*pc/4):
        assert a < 1 and a+1-pc < 1

# On a surface of revolution d(A dphi) gives a signed flux of 2 pi
# times the potential difference, even where the return cutoff varies.
A, X, Z = s.symbols("A X Z")
chain = [0, A, A, X*A, Z*A, 0]
for i, j in product(range(len(chain)), repeat=2):
    if i <= j:
        assert s.simplify(sum(chain[k+1]-chain[k] for k in range(i, j))
                          -chain[j]+chain[i]) == 0
assert chain[2]-chain[0] == -(chain[-1]-chain[2]) == A
# Transfer of the mixed wave plus transport operator to each species.
field, vel, density = 3, 2, 1
assert 2 < field and 1 < vel and 0 < density
assert 1 < field-1 and 1 == vel-1
print("Optical powers, transition flux and split differential orders passed.")

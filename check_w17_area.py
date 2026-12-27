"""W17 area checks. Standard library only. Does not check brane dynamics."""
from fractions import Fraction as F
from math import pi, sqrt, isclose
from itertools import product


def rot(z):
    a, b = z
    return -b, a-b


def sub(z, w):
    return tuple(a-b for a, b in zip(z, w))


def norm(z):
    a, b = z
    return a*a-a*b+b*b


def cls(z):
    return sum(z) % 3


# Coordinates in thirds of a lattice basis. Recompute fixed points and
# translations of sections, for either sign of the monodromy.
fixed = [z for z in product(range(3), repeat=2)
         if all(a % 3 == 0 for a in sub(z, rot(z)))]
assert len(fixed) == 3
for power in [1, 2]:
    translations = []
    for p in fixed:
        q = p
        for _ in range(power):
            q = rot(q)
        translations.append(cls(tuple(a//3 for a in sub(p, q))))
    assert sorted(translations) == [0, 1, 2]
for p, q in product(fixed, repeat=2):
    if p != q:
        v = sub(p, q)
        assert min(norm((v[0]+3*i, v[1]+3*j))
                   for i,j in product(range(-2,3), repeat=2)) == 3

# Corner links. Each quarter arc of p times q goes from a first-plane
# ray to a second-plane ray. The arc of -rot(p) times q goes back to
# the rotated first ray. Concatenate upstairs, then read the deck step.
# Simultaneous overall orientation is immaterial.
links = {}
for end, sign in [(1,1), (2,-1)]:
    for outer in (1,2):
        for site, boundary in [(outer,1), (0,-1)]:
            key = (end,site)
            links[key] = (links.get(key,0) + sign*boundary) % 3
assert all(links[i,j] == i for i in (1,2) for j in range(3))
# Enumerate all Wilson profiles and both section orders.
profiles = {tuple((a+b*i)%3 for i in range(3))
            for a,b in product(range(3), repeat=2) if b}
assert profiles == {tuple((int(i==p)-int(i==q))%3
                         for i in range(3))
                    for p,q in product(range(3), repeat=2) if p!=q}

# Exact normalized coarea integral. Variable t=s/h, normalized integrand
# min(2t, 3x/2). Independently bound by the rectangular competitor.
for n in range(1, 3001):
    x = F(n, 900)
    cut = min(F(1), 3*x/4)
    v = cut**2 + 3*x/2*(1-cut)
    assert v == 1 - max(F(0), 1-3*x/4)**2
    assert v <= 1 and 3*v*v <= 16*x*x
    assert (v == 1) == (3*x >= 4)

# Stress the two-cut estimates across 16 orders of magnitude, L2=1.
B = 1/(2*sqrt(3))
for n in range(-800,801):
    x = 10**(n/100)
    w = x/(8*sqrt(3))
    lam = min(2*pi*w/3,1)
    e = min(w*w,lam*w/4,B/4)
    gap = min(e/16,e*w*w/(32*B),lam*lam*w*w/(48*B))
    assert gap > 0 and gap+e/2 < e and e/w < lam
    factor = 1-e/(2*pi*w*w)
    assert factor > .5
    length2 = 2*(2*B+gap)*(gap/factor)/(w*w)
    assert length2 < lam*lam/4
    err = length2/(4*pi)
    assert gap+err < B and gap+2*err < e/4
    assert isclose(4*(x/(2*sqrt(3)))**2, x*x/3)
print("PASS: sections, distances, link signs, 6 profiles, 3000 rational ratios, 1601 gap tests")

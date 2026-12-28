"""Massless spectrum at a fifth-turn cone, with independent chiral enumerators.

Momenta and shifts are stored as five times the ambient vectors.
Polarizations carry 10 times normal spin and tangent helicity, respectively.
Only the free closed string before the RR completion is included.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product

RHO = (2, -2, 0, 4, -4)
ZERO = (0,) * 5
TWISTS = (1, 2, -1, -2)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def combine(u, v, a=1, b=1):
    return tuple(a * x + b * y for x, y in zip(u, v))


def ambient(u):
    return (*u, -sum(u))


def shifts():
    """The columns in cones.py are a basis of 5E."""
    for a, b, c, d in product(range(5), repeat=4):
        y = ambient((5*a + 3*c + 3*d, 5*b + 4*c + 2*d, c, d))
        if dot(y, y) % 50:
            continue
        if any(x % 5 for x in y) or dot(y, RHO) % 25:
            yield y


@cache
def rns(l, k, left, ramond, cost):
    """Bosonized RNS. Absolute energy is in ordinary conformal units."""
    s = 1 if left else -1
    twist = (F(6*l*s, 5), F(2*k*left, 5), F(4*k*left, 5), F(0))
    offset = F(ramond, 2)
    base = F(cost, 50) - F(1, 2) + sum((t % 1) * (-t % 1) / 2 for t in twist)
    # Each individual shifted charge has magnitude at most one.
    choices = [[(a, a + offset + t) for a in range(-5, 6)
                if abs(a + offset + t) <= 1] for t in twist]
    bosons = [((j*t) % 1, j if i == 0 else 0)
              for i, t in enumerate(twist) for j in (-1, 1)
              if 0 < (j*t) % 1 <= F(1, 2)]
    out = []
    for state in product(*choices):
        labels, w = zip(*state)
        if sum(labels) % 2 != (int(not left) if ramond else 1):
            continue
        deficit = -base - dot(w, w) / 2
        if deficit < 0:
            continue
        for occ in product(*(range(1 + deficit // f) for f, _ in bosons)):
            if sum(n*f for n, (f, _) in zip(occ, bosons)) == deficit:
                normal = w[0] + sum(n*j for n, (_, j) in zip(occ, bosons))
                out.append((normal, w[1], w[2], w[3]))
    return out


# Right-moving momenta have squared norm <= 4/5 by the ground energies.
SHORT = [ambient(x) for x in product(range(-4, 5), repeat=4)
         if dot(x, x) + sum(x)**2 <= 20]


def rns_spectrum(y):
    for l, k in product(TWISTS, range(-2, 3)):
        for r in SHORT:
            p = tuple(a - k*b - l*c for a, b, c in zip(r, RHO, y))
            if len({x % 5 for x in p}) != 1:
                continue
            # At k=0 the minimal glued left norm has one Coxeter orbit.
            residue = p[0] % 5
            cost = 0 if k else 5 * residue * (5 - residue)
            if cost > 20:
                continue
            for i, j in product((0, 1), repeat=2):
                for L, R in product(rns(l, k, True, i, cost),
                                    rns(l, k, False, j, dot(r, r))):
                    J = L[0] + R[0]
                    h = F(6, 5)*J - F(dot(y, r), 25) + F(l*dot(y, y), 50)
                    if not k:
                        # No internal left boson oscillator at k=0.
                        assert h % 1 == 0
                        g = (2*L[1] + 4*L[2])/5 - F(dot(RHO, p), 25)
                        if cost == 0 and g % 1:
                            continue
                    elif h % 1:
                        continue
                    assert (10*J) % 1 == 0
                    yield (l, k, i, j, r, int(10*J), int(10*(L[3] + R[3])))


@cache
def green_schwarz(l, k, left, cost):
    """Light-cone GS. Energies are in fiftieths and weights in twentieths."""
    sign = 1 if left else -1
    twist = (6*l, 2*k*left, 4*k*left, 0)
    # Four representatives of conjugate pairs of spinor weights.
    spins = [(1, a, b, -sign*a*b) for a, b in product((-1, 1), repeat=2)]
    phases = [sign * dot(w, twist) // 2 % 5 for w in spins]

    def quad(t):
        return (t % 5) * (-t % 5)

    deficit = sum(map(quad, phases)) - sum(map(quad, twist)) - cost
    if deficit < 0:
        return ()
    vacuum = tuple(sum((2*t - 5)*w[d] for w, t in zip(spins, phases))
                   for d in range(4))
    oscillators = []
    for w, t in zip(spins, phases):
        for f, j in ((10*t, 1), (10*(5-t), -1)):
            if f <= deficit:
                oscillators.append((f, tuple(j*10*x for x in w), 1))
    for i, t in enumerate(twist):
        for j in (-1, 1):
            f = 10 * ((j*sign*t) % 5)
            if 0 < f <= deficit:
                w = tuple(j*20*(d == i) for d in range(4))
                oscillators.append((f, w, deficit // f))
    out = []
    for occ in product(*(range(mx + 1) for _, _, mx in oscillators)):
        if sum(n*f for n, (f, _, _) in zip(occ, oscillators)) == deficit:
            W = tuple(v + sum(n*w[d] for n, (_, w, _) in zip(occ, oscillators))
                      for d, v in enumerate(vacuum))
            assert W[3] % 10 == 0
            out.append(W)
    return out


WEIGHTS = [p for p in SHORT if all((x-p[0]) % 5 == 0 for x in p)]


def gs_spectrum(y):
    # Search both sides explicitly and retain one member per length-five orbit.
    for l, k in product(TWISTS, range(-2, 3)):
        for r in SHORT:
            p = tuple(a - k*b - l*c for a, b, c in zip(r, RHO, y))
            if any((z-p[0]) % 5 for z in p):
                continue
            for left in ((ZERO,) if k else WEIGHTS):
                if not k and any((x-z) % 5 for x, z in zip(p, left)):
                    continue
                if any(left) and left[0] <= left[1]:
                    continue
                for L, R in product(green_schwarz(l, k, True, dot(left, left)),
                                    green_schwarz(l, k, False, dot(r, r))):
                    J = L[0] + R[0]
                    if (3*J - 2*dot(y, r)) % 50:
                        continue
                    if not k and left == ZERO and (L[1] + 2*L[2] - 2*dot(p, RHO)) % 50:
                        continue
                    yield (l, k, int(L[3] % 20 != 0), int(R[3] % 20 != 0),
                           r, J//2, (L[3] + R[3])//2)


def check(y):
    a = list(gs_spectrum(y))
    assert Counter(a) == Counter(rns_spectrum(y))
    assert Counter((i, j) for l, k, i, j, r, J, H in a) == {
        (0, 0): 40, (1, 0): 32, (1, 1): 16}
    assert Counter(a) == Counter((-l, -k, i, j, tuple(-x for x in r), -J, -H)
                                 for l, k, i, j, r, J, H in a)
    s, = [t for t in range(5) if len({(x-t*v) % 5 for x, v in zip(y, RHO)}) == 1]
    if s:
        chi = 1 if s in (1, 4) else -1
    else:
        chi = 1 if dot(y, RHO)//5 % 5 in (2, 3) else -1
    rr = Counter((l, k % 5, r, J, H) for l, k, i, j, r, J, H in a if i and j)
    assert rr == Counter((l, -s*l % 5, ZERO, 0, h) for l in TWISTS
                         for h in (0, 0, 10*chi*(1 if l > 0 else -1),
                                   10*chi*(1 if l > 0 else -1)))
    fermions = [(l, r, J//5) for l, k, i, j, r, J, H in a if H == 5*chi]
    b = [r for l, r, m in fermions if m == 3]
    assert len(set(b)) == len(b) == 5
    assert tuple(map(sum, zip(*b))) == ZERO
    assert all(sorted(dot(x, z) for z in b) == [-5, -5, 0, 0, 10] for x in b)
    expected = [(1, ZERO, -5)] + [(-1, r, 3) for r in b]
    expected += [(1 if dot(x, z) == 0 else -2, combine(x, z, -1, -1), -1)
                 for i, x in enumerate(b) for z in b[:i]]
    assert Counter(fermions) == Counter(expected)
    nsns = Counter((l, r, J) for l, k, i, j, r, J, H in a if not i and not j)
    target = Counter((t*l, tuple(t*v for v in r), -10*t)
                     for l, r, t in product((1, -2), b, (1, -1)))
    target.update((l, combine(x, z, 1, -1), 0)
                  for l, x, z in product((1, -1), b, b) if not dot(x, z))
    assert nsns == target
    assert all(sum(J) or sum(l) % 5 for triple in product({(l, J) for l, r, J in nsns},
                                                         repeat=3)
               for l, J in [zip(*triple)])

    # Check polynomial anomaly coefficients on 5E, normal spin and the combined lift.
    charges = []
    for l, r, m in fermions:
        assert (15*m-dot(r, y)) % 25 == 0
        charges.append((l, *(dot(r, x)//5 for x in b[:4]), m, (15*m-dot(r, y))//25))
    c = list(zip(*charges))
    assert all(sum(u) == 0 for u in c[1:])
    assert all(sum(x*y*z for x, y, z in zip(u, v, w)) == 0
               for u, v, w in product(c[1:], repeat=3))
    mixed = [[sum(l*x*z for l, x, z in zip(c[0], u, v)) % 5 for v in c]
             for u in c]
    assert all(mixed[i][j] == 0 for i in range(6) for j in range(1, 6))
    assert mixed[-1][:-1] == [1, 2, 2, 2, 2, 0]
    assert (sum(c[0]), sum(l**3 for l in c[0])) == (-9, -39)
    return chi


if __name__ == "__main__":
    assert check((-3, 3, 0, 4, -4)) == 1
    signs = Counter(map(check, shifts()))
    assert signs == {1: 60, -1: 60}
    print("120 shifts, 60 of each chirality. RNS and GS agree on 88 polarizations each.")
    print("Continuous moments vanish. The combined normal lift has nonzero mixed moments.")

"""Factor the relative anomaly and vary a finite holonomy on L^3 times S^2."""
from itertools import product
from localized import gs_spectrum, shifts, dot


def test(y):
    data = list(gs_spectrum(y))
    chirality, = [H//5 for l, k, i, j, r, J, H in data if J == -25]
    fermions = [(l, r, J//5) for l, k, i, j, r, J, H in data if H == 5*chirality]
    b = [r for l, r, m in fermions if m == 3]
    # Cocharacter coordinates are (5 p, 5 a). X is ten times a.
    t = [(tuple(-x for x in y), 3), ((0,)*5, 5)]
    t.extend((tuple(5*x for x in r), 0) for r in b)
    q = [[(dot(p, r) + 5*a*m)//25 for l, r, m in fermions] for p, a in t]
    for (p, a), c in zip(t, q):
        assert all(25*w == dot(p, r) + 5*a*m for w, (l, r, m) in zip(c, fermions))
        assert dot(p, p) % 50 == 0
        assert sum(l*l*w for w, (l, r, m) in zip(c, fermions)) == -3*a
        u = [(dot(p, r)+15*a)//25 for r in b]
        assert sum(l*w*w for w, (l, r, m) in zip(c, fermions)) == (
            5*dot(u, u) - 10*a*a - 3*dot(p, p)//25)
    for i, j in product(range(len(t)), repeat=2):
        p, a = t[i]
        other = t[j][0]
        assert dot(p, other) % 25 == 0
        bilinear = dot(p, other)//25
        mixed = sum(l*c*d for c, d, (l, r, m) in zip(q[i], q[j], fermions))
        assert (mixed - 2*bilinear) % 5 == 0
        # Flat finite holonomy h_quantum^v times t[j]/5 on the lens.
        # c1 of a flat unit line is minus the positive integral Bockstein.
        d2 = (2, 0, -1, -1, 0)  # Five times the three-dimensional Dirac eta
        for v in range(5):
            phase = -sum(c * d2[(v*l+d) % 5]
                         for c, d, (l, r, m) in zip(q[i], q[j], fermions))
            level = v*2*a - bilinear
            assert (phase - 2*v*level) % 5 == 0
    # Vary the strength of an ordinary gauge holonomy against one combined flux.
    result = []
    for k in range(5):
        phase = -sum(c*d2[(l + k*d) % 5]
                     for c, d, (l, r, m) in zip(q[0], q[2], fermions))
        result.append(phase % 5)
    assert result == [2, 0, 3, 1, 4]


if __name__ == "__main__":
    count = 0
    for y in shifts():
        test(y)
        count += 1
    assert count == 120
    print("120 shifts passed exact moment identities and 29,400 mixed lens tests")
    print("One combined flux, ordinary gauge holonomy strengths 0 to 4: 2 0 3 1 4 mod 5")

"""Direct audit at X=10 using reduced fluxes, with no count by sublattices."""

from collections import Counter
from fractions import Fraction as Q
from math import isqrt


def reduced(x, r):
    return -1 <= 2*x < 1 and (r > 1 or (r == 1 and x <= 0))


def point(x, r, a, b):
    """Recover c,d in a*T^3-3*b*T^2-3*c*T-d from its upper root."""
    c = a*(4*x*x-r)/3 - 2*x*b
    d = r*(3*b-2*x*a)
    if c.denominator == d.denominator == 1 and max(abs(c), abs(d)) <= 59:
        return a, b, int(c), int(d)


def upper_pairs():
    for a in range(-6, 7):
        for b in range(-5, 6):
            if not (a or b):
                continue
            # The other real root, when present, is k/a by the rational root test.
            if a:
                for k in range(3*b-abs(a), 3*b+abs(a)+1):
                    x = Q(3*b-k, 2*a)
                    for c in range(-59, 60):
                        r = 4*x*x - (3*c+6*x*b)/a
                        if reduced(x, r):
                            yield a, b, x, r
            else:
                for c in range(-59, 60):
                    x = Q(-c, 2*b)
                    if -1 <= 2*x < 1:
                        for d in range(-59, 60):
                            r = Q(d, 3*b)
                            if reduced(x, r):
                                yield a, b, x, r


def flux_pairs():
    for h, j, x, r in upper_pairs():
        y2 = r-x*x
        norm = h*h*y2 + 9*(h*x-j)**2
        # Im(tau)>=sqrt(3)/2, N<=30 and ||H||^2=(4/3)*sqrt(y2)*norm.
        if 4*y2*norm*norm > 3*30**2:
            continue
        R = point(x, r, h, j)
        if R is None:
            continue
        # Reduced tau and N<=30 imply |tau|^2<=1/4+(90/(4*y*norm))^2.
        limit = norm/4 + Q(90**2, 16)/(y2*norm)
        max_a = min(59, isqrt(limit//y2))
        for a in range(-max_a, max_a+1):
            max_b = min(59, isqrt(limit//9)+1+(abs(a)+1)//2)
            for b in range(-max_b, max_b+1):
                if b*h-a*j <= 0 or 4*y2*(b*h-a*j) > 30:
                    continue
                tx = (a*h*y2 + 9*(a*x-b)*(h*x-j))/norm
                tr = (a*a*y2 + 9*(a*x-b)**2)/norm
                if not reduced(tx, tr):
                    continue
                P = point(x, r, a, b)
                if P is None:
                    continue
                N = h*P[3]-a*R[3]+3*(P[2]*j-b*R[2])
                assert N == 4*y2*(b*h-a*j) and N % 3 == 0
                assert tr-tx*tx == y2*(3*(b*h-a*j)/norm)**2
                yield (x, r), (tx, tr), N//3, P, R


def order(pair):
    x, r = pair
    if (x, r) == (0, 1):
        return 2
    if (x, r) == (Q(-1, 2), 1):
        return 3
    return 1


def negate(p):
    return tuple(-j for j in p)


def shift(p):
    a, b, c, d = p
    return a, b+a, c-2*b-a, d-3*c+3*b+a


def invert(p):
    a, b, c, d = p
    return d, c, -b, -a


def spatial(p, period):
    if order(period) == 3:
        return invert(shift(p))
    return invert(p)


def orbit(U, tau, n, P, R, both=True):
    for _ in range(order(U) if both else 1):
        for _ in range(order(tau)):
            yield U, tau, n, P, R
            yield U, tau, n, negate(P), negate(R)
            if order(tau) == 3:
                P = tuple(a+b for a, b in zip(P, R))
            if order(tau) > 1:
                P, R = negate(R), P
        if both and order(U) > 1:
            P, R = spatial(P, U), spatial(R, U)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to verify the assertions.")
    data = set(flux_pairs())
    assert len(data) == 252
    print("Fully reduced pairs", len(data))
    for both in (False, True):
        reps = set()
        for args in data:
            group = set(orbit(*args, both=both))
            assert group <= data and args in group
            reps.add(min(group))
        assert len(reps) == (53 if both else 108)
        counts = Counter(t[2] for t in reps)
        print(both, len(reps), [counts[k] for k in range(1, 11)])
    projected = {t[:2] for t in data}
    assert len(projected) == 42
    print("Projected", len(projected))

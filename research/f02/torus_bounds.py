"""Enclose the symmetric counting constants using integer arithmetic.

See torus.md for the analytic tail after the first H leading coefficients.
Only the Python standard library is used.
"""

from fractions import Fraction as Q
from math import ceil

SCALE = 10**20


def progression(d, e):
    """Integer enclosure of SCALE * sum_{j>=0} (d+j e)^(-2), d,e positive."""
    assert d > 0 and e > 0
    lo, error = 0, 0
    while d < 16*e:
        lo += SCALE//(d*d)
        error += 1
        d += e
    lo += SCALE//(e*d) + SCALE//(2*d*d) + (SCALE*e)//(6*d**3)
    lo += (-SCALE*e**3)//(30*d**5)
    return lo, lo + error + 5 + (SCALE*e**5)//(42*d**7)


def interior(H, c):
    lo, hi = 0, 0
    for a in range(1, H+1):
        for b in range(a+1):
            # c=0 uses all reduced forms. Otherwise c>=2 is the joint cut.
            start = a if not c else a*c*c + (b*b+4*a-1)//(4*a)
            d, e = 4*a*start-b*b, 4*a
            low, high = progression(d, e)
            if a % 3:
                offset = (a*b*b-start) % 3
                assert (d+offset*e) % 3 == 0
                p, q = progression(d+offset*e, 3*e)
                low += 9*p
                high += 9*q
            elif b % 3 == 0:
                low *= 10
                high *= 10
            if not c:
                # C=A carries half weight, except B=A (one third).
                den = 3 if b == a else 2
                r = (1+9*int(d % 3 == 0))*(den-1)*SCALE
                low += (-r)//(den*d*d)
                high -= r//(den*d*d)
            coefficient = 1 if b in (0, a) else 2
            lo += coefficient*low
            hi += coefficient*high
    return Q(lo, SCALE), Q(hi, SCALE)


def pi_bounds():
    def arctan(n):
        series = sum(Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(20))
        return series, series + Q(1, 41*n**41)
    a, b = arctan(5)
    u, v = arctan(239)
    return 16*a-4*v, 16*b-4*u


def constants(H, c):
    assert c == 0 or (isinstance(c, int) and c >= 2)
    p, q = pi_bounds()
    lo, hi = interior(H, c)
    j, k = progression(H+1, 1)
    if not c:
        # atanh(1/2) = log(3)/2
        s = sum(Q(1, (2*i+1)*2**(2*i+1)) for i in range(36))
        lo += s*j/SCALE - Q(3, 2*H**2)
        hi += (s+Q(1, 2**72))*k/SCALE + Q(3, 2*H**2)
        lo *= 27/(4*q*q)
        hi *= 27/(4*p*p)
        correction = (Q(2, 3)+Q(1, 32))/12
        return [(lo, hi), (lo+correction*p*p, hi+correction*q*q)]
    lo += Q(j, 2*c*c*SCALE) - Q(5, 8*c**4*H**2)
    hi += Q(k, 2*c*c*SCALE) + Q(5, 8*c**4*H**2)
    return [(lo*81/(4*c*q**3), hi*81/(4*c*p**3))]


def outward(lo, hi, decimals=10):
    assert 0 < lo < hi
    unit = 10**decimals

    def show(n):
        return f"{n//unit}.{n%unit:0{decimals}d}"

    return f"[{show(int(lo*unit))}, {show(ceil(hi*unit))}]"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to retain sanity checks.")
    for c, H in [(0, 720), (2, 480), (5, 240), (10, 160)]:
        for pair in constants(H, c):
            print(c, H, outward(*pair))

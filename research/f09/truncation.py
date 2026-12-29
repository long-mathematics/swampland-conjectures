"""Rational certificates for bounds in README.md and crossing.md.

Usage: python3 research/f09/truncation.py [integer_budget]
"""
from fractions import Fraction as F
from math import comb
from sys import argv


def atan(x, count):
    assert count % 2 == 0 and 0 < x < 1
    lo = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(count))
    return lo, lo+x**(2*count+1)/(2*count+1)


def exp_bounds(x):
    term = F(1)
    lo = term
    for i in range(1, 71):
        term *= x/i
        lo += term
    assert 0 < x < 71
    return lo, lo + term*x/(71-x)


def constants():
    # Machin's identity and alternating bounds.
    a, b = atan(F(1, 5), 10)
    c, d = atan(F(1, 239), 4)
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    assert pi_lo < 16*a-4*d < 16*b-4*c < pi_hi
    assert exp_bounds(5*pi_lo/3)[0] > 128
    q = F(1, 128)
    assert 16*q*exp_bounds(8*q/(1-q)**2)[1] < F(1, 7)
    assert (F(14, 3)*F(6, 5)+F(2, 3)*F(6, 5)**2*F(7, 6))/pi_lo < 3
    # y = 4 - 10^(-10), strict boundary. Bound the nome and lambda using
    # exp(-u) >= 1-u, exp(u) <= 1/(1-u).
    delta = F(1, 10**10)
    y = 4-delta
    q_lo, q_hi = F(1, 300000), F(1, 280000)
    assert 1/exp_bounds(pi_hi*y)[1] > q_lo
    assert 1/exp_bounds(pi_lo*y)[0] < q_hi
    u = 8*q_hi/(1-q_hi)**2
    left, right = F(1, 20000), F(1, 16000)
    assert 16*q_lo*(1-u) > left and 16*q_hi/(1-u) < right
    c2 = F(comb(4, 2)**2, 16**2)
    loss = F(6, 5)*c2*left**2 / (pi_hi*F(7, 6))
    recovery = 3*right**3
    assert loss > delta > recovery
    print('Q=96: order-one displacement exceeds 1e-10, order two is below 1e-10')
    # Analytic window constants of crossing.md.
    q = F(1, 150000)
    assert 8*q/(1-q)**3 < F(1, 1000)
    r = F(1, 1000)
    assert 16*q/(1-8*q/(1-q)**2) < r
    tail = r/(1-r)
    err = (2*tail+4*tail/(1-tail)*F(1, 2)/(1-r)+tail)/(1-tail)
    assert err < F(1, 100)
    assert F(1189, 1000)**4 < 2 < F(119, 100)**4
    assert pi_lo*F(1189, 10000) > F(35, 100)
    assert pi_hi*F(119, 1000) < F(38, 100)
    assert F(38, 100)*F(1001, 1000)+F(1, 50) < F(1, 2)
    assert F(35, 100)*F(999, 1000)-F(1, 50) > 0
    print('Uniform inverse and inward window estimates verified')


def orders(L):
    assert L >= 2
    n = 2
    while 16000**n <= 96*23**2*L**12:
        n += 1
    shifted = n-1
    while 16000**n <= 48*25**5*L**24:
        n += 1
    fixed = n-1
    while 16000**n <= 3*(16*n*L**4)**24:
        n += 1
    return shifted, fixed, n-1


if __name__ == '__main__':
    constants()
    for L in [int(argv[1])] if len(argv) == 2 else [6, 96, 1000, 10**6]:
        a, b, c = orders(L)
        print('budget', L, 'shifted height 4:', a, 'fixed irrational height:', b,
              'fixed height and angular window:', c)

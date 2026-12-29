"""Higher orders for seven short fluxes. Direct period and Taylor checks with Python 3.10+."""
from itertools import product
from math import factorial, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
A = sorted([e for e in product(range(3), repeat=6) if sum(e) == 4],
           key=lambda e: (e.count(1), e))
origin = (0,)*6

# Integer coordinates on 1,z,z^2,z^3 where z^4=-1.
zero = (0,)*4
one = (1, 0, 0, 0)
z = (0, 1, 0, 0)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(n, a):
    return tuple(n*x for x in a)


def times(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return (a*e-b*h-c*g-d*f, a*f+b*e-c*h-d*g,
            a*g+b*f+c*e-d*h, a*h+b*g+c*f+d*e)


def conj(u):
    a, b, c, d = u
    return (a, -d, -c, -b)


def comp(a):
    return tuple(2-x for x in a)


def parse(line):
    r, n, q, *fields = line.split()
    w = [0]*180
    for item in fields:
        c, i = map(int, item.split(":"))
        assert c and 1 <= i <= 180 and not w[i-1]
        w[i-1] = c
    assert sum(x*x for x in w) == int(q)
    amps, periods = {}, {}
    for a, x, y in zip(A, w, w[90:]):
        if x or y:
            v, b = (x, 0, y, 0), (x, y)
            for _ in range(a.count(1)//2):
                v = times(v, z)
                b = (b[0]-b[1], b[0]+b[1])
            amps[a] = v
            periods[a] = b
    for e in product(range(4), repeat=5):
        X = Y = 0
        for a, (x, y) in periods.items():
            for _ in range(sum(i*j for i, j in zip(a, e)) % 4):
                x, y = -y, x
            X += x
            Y += y
        assert X % 8 == Y % 8 == 0
    return int(r), int(q), int(n), amps


def lower_rank(amps, r):
    # Additional minor test. For r=90 the arcs also give the upper bound.
    p, root = 1009, 192
    assert all(p % j for j in range(2, 32)) and pow(root, 4, p) == p-1

    def red(v):
        return sum(c*root**j for j, c in enumerate(v)) % p

    h = {comp(a): red(v) for a, v in amps.items()}
    mix = [red(conj(amps.get(a, zero))) for a in A]
    rows = [[h.get(add(a, b), 0) for b in A]+[c] for a, c in zip(A, mix)]
    rows.append(mix+[0])
    piv = {}
    for row in rows:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in piv:
                c = pow(row[j], -1, p)
                piv[j] = [x*c % p for x in row]
                break
            row = [(x-row[j]*v) % p for x, v in zip(row, piv[j])]
    assert len(piv) == r


def flat_line(amps):
    a, b, c = (0, 0, 0, 2, 0, 2), (0, 0, 2, 0, 2, 0), (2, 2, 0, 0, 0, 0)
    assert amps[a] == amps[b]
    for i, j in product(range(2), repeat=2):
        m = add(scale(i, a), scale(j, b))
        assert comp(m) not in amps
        possible = [(beta, alpha) for beta in A for alpha in amps
                    if all((s+x+y) % 4 == 2 for s, x, y in zip(m, beta, alpha))]
        if i == j:
            assert not possible and m not in amps
        else:
            assert m in amps and possible == [(c, b if i else a)]
    # Exchanging the two pairs of positions exchanges i and j. The two
    # formal variables specialize to opposite values. See critical.md.


def read_jet():
    arc = {}
    for line in (HERE/"jet23.txt").read_text().splitlines():
        k, *coef = line.split()
        if k == "order":
            d = int(coef[0])
            assert d not in arc
            arc[d] = {}
        else:
            a = tuple(int(j)-1 for j in k)
            assert a in A and a not in arc[d] and len(coef) == 4
            arc[d][a] = tuple(map(int, coef))
    assert sorted(arc) == [1, 2, 3] and arc[1][A[0]] == scale(4, one)
    assert A[0] not in arc[2] and A[0] not in arc[3]
    return arc


def exponential(arc):
    # E_n = n! [t^n] exp(sum_{j=1}^3 P_j(x)t^j).
    terms = [{origin: one}]
    for n in range(1, 8):
        row = {}
        for j, poly in arc.items():
            if j > n:
                continue
            w = j*factorial(n-1)//factorial(n-j)
            for a, coeff in poly.items():
                c = scale(w, coeff)
                for b, v in terms[n-j].items():
                    m = add(a, b)
                    row[m] = add(row.get(m, zero), times(c, v))
        terms.append({m: v for m, v in row.items() if v != zero})
    return terms


def evaluate(weights, row, delta=origin):
    # Evaluate 4^7 times the moment. For m=r+4k the Gamma recurrence
    # contributes a denominator 4^sum(k), with sum(k) at most seven.
    value = zero
    for b, c in row.items():
        m = add(b, delta)
        r = tuple(x % 4 for x in m)
        if r not in weights:
            continue
        power = sum(x//4 for x in m)
        assert power <= 7
        factors = prod(prod(range(t+1, x, 4)) for t, x in zip(r, m))
        value = add(value, scale(4**(7-power)*factors, times(weights[r], c)))
    return value


def isolated23(amps):
    g = {comp(a): v for a, v in amps.items()}
    h = {a: conj(v) for a, v in amps.items()}
    E = exponential(read_jet())
    for row in E[:4]:
        assert evaluate(h, row) == zero
        assert all(evaluate(g, row, a) == zero for a in A)
    assert all(evaluate(g, row) == zero for row in E[:7])
    assert evaluate(g, E[7]) == scale(256*factorial(7)*4**7, one)
    print("Q=23, gradient zero through order 3, potential begins with 256 t^7")


if __name__ == "__main__":
    winners = (HERE/"best.txt").read_text().splitlines()
    further = (HERE/"other22.txt").read_text().splitlines()
    examples = [parse(s) for s in winners+further if int(s.split()[0]) >= 78]
    assert sorted((q, r, n, len(a)) for r, q, n, a in examples) == [
        (21, 78, 184320, 15), (21, 78, 368640, 21),
        (22, 84, 92160, 8), (22, 86, 184320, 17),
        (22, 90, 92160, 11), (22, 90, 184320, 17), (23, 90, 368640, 16)]
    for r, q, n, amps in examples:
        lower_rank(amps, r)
        if q < 23:
            flat_line(amps)
            print("Charge", q, "rank", r, "terms", len(amps), "line test passed")
        else:
            isolated23(amps)

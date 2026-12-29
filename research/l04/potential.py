"""Exact upper bounds in the marked forest relaxation, using integer arithmetic."""
from functools import cache

# Type -> (highest permitted label, hit budget after birth, required final
# marked degree, contribution to 4 g - 7 e).  A is the -2 of each G,A pair.
DATA = {"E": (1, 11, 0, -7), "F": (2, 4, 0, 0),
        "G": (3,  2, 1,  4), "A": (4, 1, 1,  0)}


def record(table, state, score):
    if state not in table or score > table[state]:
        table[state] = score


@cache
def edge(u, p, a, v, q, b, x):
    """Resolve a live marked edge. Endpoint types, labels and remaining hits
    are (u,p,a), (v,q,b). Use x one-parent births on interior vertices.
    States give hits and final marked neighbors at each endpoint.
    Scores exclude both endpoints.
    """
    assert min(a, b, x) >= 0
    out = {}
    if x == 0:
        if {u, v} == {"G", "A"}:
            record(out, (0, 1, 0, 1), 0)
        if min(a, b) >= 1:
            record(out, (1, 0, 1, 0), 0)  # unmarked separator
    if min(a, b) == 0:
        return out
    for w, (top, hits, degree, weight) in DATA.items():
        if p + q > top:
            continue
        # First subdivision, then independent branches and two subintervals.
        for i in range(x + 1):
            for (c, f), score in branches(w, p + q, hits, i).items():
                for j in range(x - i + 1):
                    left = edge(u, p, a - 1, w, p + q, hits - c, j)
                    for (l, lf, m, mf), ls in left.items():
                        right = edge(w, p + q, hits - c - m, v, q, b - 1, x - i - j)
                        for (n, nf, r, rf), rs in right.items():
                            if f + mf + nf == degree:
                                record(out, (1 + l, lf, 1 + r, rf), weight + score + ls + rs)
    return out


@cache
def branches(u, p, a, x):
    """All one-parent branches attached at u, with x such births in total
    including descendants. States give hits and final marked neighbors at u.
    Scores exclude u. Unused hits are allowed.
    """
    assert p >= x >= 0 and a >= 0
    if x == 0:
        return {(0, 0): 0}
    out = {}
    if a == 0:
        return out
    for v, (top, hits, degree, weight) in DATA.items():
        if p - 1 > top:
            continue
        for i in range(x):
            for (c, f), score in branches(v, p - 1, hits, i).items():
                for j in range(x - i):
                    bridge = edge(u, p, a - 1, v, p - 1, hits - c, j)
                    for (l, lf, r, rf), es in bridge.items():
                        if f + rf != degree:
                            continue
                        rest = branches(u, p, a - 1 - l, x - 1 - i - j)
                        for (d, df), rs in rest.items():
                            if lf + df <= DATA[u][2]:
                                record(out, (1 + l + d, lf + df), weight + score + es + rs)
    return out


def maxima(x):
    return {
        u: max((weight + score for (c, f), score in branches(u, x, hits, x).items()
                if f == degree), default=None)
        for u, (top, hits, degree, weight) in DATA.items() if x <= top
    }


if __name__ == "__main__":
    rows = [maxima(x) for x in range(1, 5)]
    for x, row in enumerate(rows, 1):
        print(x, row)
    assert rows == [{"E": 1, "F": 4, "G": 4, "A": 4},
                    {"F": 5, "G": 5, "A": 4}, {"G": None, "A": 8}, {"A": 9}]
    assert max(z for row in rows for z in row.values() if z is not None) == 9

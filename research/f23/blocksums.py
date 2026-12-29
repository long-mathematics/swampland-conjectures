"""Boundary graphs of the three K3 pencils in blocksums.md. Standard Python."""
from itertools import combinations
from fractions import Fraction


def rank(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    r = 0
    for j in range(len(a[0])):
        k = next((i for i in range(r, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        for i in range(r+1, len(a)):
            if a[i][j]:
                c = a[i][j]/a[r][j]
                a[i] = [x-c*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def boundary(parts):
    # Form (i,0) denotes a sum, (i,j) with j>0 a coordinate.
    sums = [(i, 0) for i in range(len(parts))]
    coords = [(i, j) for i, n in enumerate(parts) for j in range(1, n+1)]

    def meet(forms):
        return all(sum(i == k for i, j in forms) < n
                   for k, n in enumerate(parts))

    curves = [(s, x) for s in sums for x in coords if meet([s, x])]
    count = len(curves)
    edges = []
    for u, v in combinations(range(len(curves)), 2):
        s, x = curves[u]
        t, y = curves[v]
        if not meet({s, x, t, y}):
            continue
        if x == y:
            # Local equation x = unit times s^a t^b.
            edges.append((u, v))
        else:
            assert s == t
            # Local equation xy = unit times s^a.
            n = parts[s[0]]
            path = [u, *range(count, count+n-1), v]
            count += n-1
            edges.extend(zip(path, path[1:]))
    M = [[-2*int(i == j) for j in range(count)] for i in range(count)]
    for i, j in edges:
        assert i != j and M[i][j] == M[j][i] == 0
        M[i][j] = M[j][i] = 1
    seen = {0}
    for _ in range(count):
        seen.update(j for i in list(seen) for j in range(count) if M[i][j])
    assert len(seen) == count
    return len(curves), count-len(curves), rank(M)


def genus_two():
    # F_25 = F_5[e]/(e^2-2). Enumerate affine pairs directly.
    def mul(x, y):
        a, b = x
        c, d = y
        return (a*c+2*b*d) % 5, (a*d+b*c) % 5

    for e, expected in [(1, 4), (5, 24)]:
        field = [(a, b) for a in range(5) for b in range(e)]
        count = 2
        for x in field:
            t = mul(mul(x, x), ((1-x[0]) % 5, -x[1] % 5))
            a, b = mul(t, t)
            count += sum(mul(y, y) == ((a-2) % 5, b) for y in field)
        print("Points over F_%s:" % len(field), count)
        assert count == expected
    squares = {a*a % 7 for a in range(7)}
    assert all(a % 7 not in squares for a in [10, 41])


if __name__ == "__main__":
    genus_two()
    for parts, expected in [((4, 1, 1), (4, 18, 19)),
                            ((3, 2, 1), (8, 15, 19)),
                            ((2, 2, 2), (12, 12, 19))]:
        result = boundary(parts)
        print(parts, result)
        assert result == expected

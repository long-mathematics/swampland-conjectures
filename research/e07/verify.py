"""Exact direct check for maximal E07 fans. Run with python3, no packages."""
from itertools import combinations
from math import isqrt
from collections import Counter, defaultdict


def vectors(n, total, norm):
    """Integer entries with sum total and sum of squares norm."""
    if norm < 0 or total * total > n * norm:
        return
    if n == 0:
        if total == norm == 0:
            yield ()
        return
    bound = isqrt(norm)
    for i in range(-bound, bound + 1):
        for tail in vectors(n - 1, total - i, norm - i*i):
            yield (i,) + tail


def classes(r, degree, square):
    # b h - sum m_i e_i. Projecting orthogonally to the positive
    # class a bounds b by (3b-degree)^2 <= r (b^2-square).
    # The roots are (3degree +- sqrt(r(degree^2 - (9-r)square)))/(9-r).
    m = 9 - r
    s = isqrt(r * (degree**2 - m * square))
    for b in range(-(-(3*degree - s) // m), (3*degree + s)//m + 1):
        for v in vectors(r, 3*b - degree, b*b - square):
            yield (b,) + v


def dot(a, b):
    return a[0]*b[0] - sum(x*y for x, y in zip(a[1:], b[1:]))


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def cliques(masks, left, choices, selected=()):
    if not left:
        yield selected
    while left and choices.bit_count() >= left:
        first = choices & -choices
        choices ^= first
        i = first.bit_length()-1
        yield from cliques(masks, left-1, choices & masks[i], selected+(i,))


def orbit(v):
    r = len(v)-1
    roots = [tuple(int(i in (0, 1, 2, 3)) for i in range(r+1))] if r >= 3 else []
    for j in range(1, r):
        roots.append(tuple(int(i == j)-int(i == j+1) for i in range(r+1)))
    assert all(dot(t, t) == -2 for t in roots)
    done, todo = {v}, [v]
    while todo:
        x = todo.pop()
        for t in roots:
            p = dot(t, x)
            if not p:
                continue
            y = tuple(a+p*b for a, b in zip(x, t))
            if y not in done:
                done.add(y)
                todo.append(y)
    return done


def check(r):
    lines = list(classes(r, 1, -1))
    pencils = set(classes(r, 2, 0))
    n = len(lines)
    assert min(x[0] for x in lines) == 0
    assert len(set(lines)) == n
    masks = [0]*n
    pairs = defaultdict(set)
    for i, j in combinations(range(n), 2):
        a, b = lines[i], lines[j]
        p = dot(a, b)
        assert p >= 0
        if p == 0:
            masks[i] |= 1 << j
            masks[j] |= 1 << i
        if p == 1:
            pairs[plus(a, b)].add((i, j))
    assert set(pairs) == pencils
    assert orbit((1, 1) + (0,)*(r-1)) == pencils
    h_orbit = orbit((1,) + (0,)*r)
    g = set(cliques(masks, r, (1 << n)-1))
    # Every h in the orbit exposes a clique by transport of the seed.
    # Its hyperplane is unique up to scale, fixed by the degree.
    assert len(g) == len(h_orbit)
    assert not any(True for _ in cliques(masks, r+1, (1 << n)-1))
    count = Counter()
    for face in g:
        count.update(combinations(face, r-1))
    assert all(v == 1 for v in count.values())
    for f, p in pairs.items():
        ends = {i for pair in p for i in pair}
        assert len(p) == r-1 and len(ends) == 2*(r-1)
        assert all(dot(f, l) >= 0 and (dot(f, l) == 0) == (i in ends)
                   for i, l in enumerate(lines))
        assert all((masks[i] & (1 << j) != 0) == ((i, j) not in p)
                   for i, j in combinations(sorted(ends), 2))
        # Trace all ridges of this cross-polytope in Gray-code-independent order.
        pairs_list = sorted(p)
        color = []
        for k in range(1 << (r-1)):
            ridge = tuple(sorted(pair[(k >> i) & 1] for i, pair in enumerate(pairs_list)))
            color.append(ridge)
            count[ridge] += 1
        pairs[f] = color
    assert all(v == 2 for v in count.values())
    on_g = {ridge for face in g for ridge in combinations(face, r-1)}
    for ridges in pairs.values():
        for k, ridge in enumerate(ridges):
            for i in range(r-1):
                assert (ridge in on_g) != (ridges[k ^ (1 << i)] in on_g)
    assert len(g)*r == len(pencils) << (r-2)
    print(11-r, r, n, len(pencils), len(g), len(pencils) << (r-1), len(count))


if __name__ == '__main__':
    print("d r KK oscillators pure mixed KK_ridges")
    for rank in range(2, 9):
        check(rank)

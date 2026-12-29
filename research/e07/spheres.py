"""Check explicit marked spheres and compare to the upper bound in rank3.py."""
import json
from collections import Counter
from pathlib import Path
from links import canon, rotate, show
from lower import all_polygons as polygons
from rank3 import transitions, components, protected


def read():
    return json.loads(Path(__file__).with_name('spheres.json').read_text())


def verify(d, labels, links):
    vertices = set(range(len(labels)))
    assert len(labels) == len(links)
    assert all(type(x) is int and 0 <= x <= 9-d for x in labels)
    edges, corners, faces = Counter(), set(), Counter()
    for i,ring in enumerate(links):
        assert 4 <= len(ring) == len(set(ring)) and set(ring) <= vertices - {i}
        x = labels[i]
        word = tuple(labels[j] for j in ring)
        if x:
            assert canon(word) in polygons(d+x)
        else:
            assert len(ring) == 4 and all(word)
        for j,k in zip(ring, ring[1:]+ring[:1]):
            tri = [labels[v] for v in (i,j,k)]
            assert tri.count(0) <= 1 and sum(tri) <= 11-d-tri.count(0)
            edges[tuple(sorted((i,j)))] += 1
            faces[tuple(sorted((i,j,k)))] += 1
            corners.add((i,j,k))
    assert all((j,k,i) in corners and (i,k,j) not in corners for i,j,k in corners)
    assert set(edges.values()) == {2} and set(faces.values()) == {3}
    assert len(vertices) - len(edges) + len(faces) == 2
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j in links[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    assert seen == vertices
    return len(faces)


def record(labels, links, i, j):
    w = rotate(links[i],links[i].index(j))
    b = [rotate(links[x],links[x].index(i)) for x in w]
    return labels[i], tuple(labels[x] for x in w), tuple(tuple(labels[y] for y in t) for t in b)


def check():
    rows = read()
    for d in range(8,4,-1):
        R = transitions(d)
        C = list(components(R))
        used = set()
        for row in rows:
            if row['d'] != d:
                continue
            a, links = row['labels'], row['links']
            nf = verify(**row)
            part = next(k for k,c in enumerate(C) if record(a,links,0,links[0][0]) in c)
            assert part not in used
            used.add(part)
            for i,ring in enumerate(links):
                for j in ring:
                    s = record(a,links,i,j)
                    assert s in C[part] and R[s] == record(a,links,j,i)
            B = {i for i,n in enumerate(a) if n == 1}
            for expected in protected(R):
                assert B == {i for i,ring in enumerate(links)
                             if record(a,links,i,ring[0]) in expected}
                B = {i for i in B if all(a[j] or links[j][(links[j].index(i)+2)%4] in B
                                         for j in links[i])}
            types = sorted({show(sorted([a[i],a[j],a[k]]))
                            for i,r in enumerate(links) for j,k in zip(r,r[1:]+r[:1])})
            sym = all(a[i] or (a[r[0]],a[r[1]]) == (a[r[2]],a[r[3]])
                      for i,r in enumerate(links))
            print(d, len(C[part]), 'symmetric',sym, 'types',*types, 'vertices',len(a),'triangles',nf,
                  'circle labels',*sorted({show(canon(tuple(a[j] for j in links[i]))) for i in B}))
        assert used == set(range(len(C)))


if __name__ == '__main__':
    check()

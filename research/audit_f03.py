"""Integral exterior-algebra checks for F03. Standard library, Python >=3.10.
The samples supplement the proof. They do not prove the universal formula.
"""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter

pairs = tuple((2*j,2*j+1) for j in range(4))
basis = list(combinations(range(8),4))


def wedge(I,J):
    if set(I) & set(J):
        return (), 0
    return tuple(sorted(I+J)), (-1)**sum(i>j for i in I for j in J)


def lefschetz(I):
    return {K:v for p in pairs for K,v in [wedge(I,p)] if v}


def pattern(I):
    return tuple(sorted((len(set(p) & set(I)) for p in pairs),reverse=True))


def rank(maps):
    piv = {}
    for col in maps:
        v = {k:Fraction(x) for k,x in col.items()}
        while v:
            i = min(v)
            if i not in piv:
                piv[i] = {k:x/v[i] for k,x in v.items()}
                break
            for k,c in piv[i].items():
                v[k] = v.get(k,0)-v[i]*c if k!=i else v[k]
            del v[i]
            v = {k:x for k,x in v.items() if x}
    return len(piv)


def weil(word,heights):
    out = ()
    factor = Fraction(1)
    for j in word:
        t = Fraction(heights[j//2])
        out, sign = wedge(out,(j^1,))
        factor *= sign * (t if j%2==0 else -1/t)
    return out,factor


assert len(basis)==70
sizes = Counter(pattern(w) for w in basis)
dims = []
for p in sorted(sizes, reverse=True):
    columns = [lefschetz(w) for w in basis if pattern(w)==p]
    dims.append(len(columns)-rank(columns))
assert dims == [2,24,16]
print('Primitive ranks:',dims,'total',sum(dims))
assert rank(map(lefschetz,basis))==28
for H,expected in [((2,2,2,8),1),((2,2,2,4),0),((2,3,6,1),2),
                   ((2,3,7,1),0),((2,2,2,2),3)]:
    hits = []
    for I in basis:
        J,k = weil(I,H)
        assert weil(J,H)==(I,1/k)
        if not I<J or not wedge(I,J)[1]:
            continue
        for s in (-1,1):
            L,M = lefschetz(I),lefschetz(J)
            if any(L.get(t,0)+s*M.get(t,0) for t in L.keys()|M.keys()):
                continue
            if k==s and 2*s*wedge(I,J)[1]==2:
                hits.append((I,J,s))
    assert len(hits)==expected
    if H==(2,2,2,8):
        assert hits==[((0,2,4,7),(1,3,5,6),-1)]
    print('Heights',H,'two-word classes up to sign:',len(hits))

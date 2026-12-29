"""The projections for triple partitions in the order-five braid argument."""
from itertools import combinations
from collections import Counter
from missing_label import I, sy, edges, edge, rank5, null

def partitions(n):
    if n==0:
        yield frozenset()
        return
    for t in partitions(n-1):
        yield t|{frozenset([n-1])}
        for A in t:
            yield (t-{A})|{A|{n-1}}

def shift(p):
    return frozenset(frozenset((i+1)%5 for i in A) for A in p)

def refines(p,q):
    return all(any(A<=B for B in q) for A in p)

def internal(p):
    return sy.eye(10)[:,[j for j,e in enumerate(edges) if any(set(e)<=A for A in p)]]

allp=list(partitions(5))
assert len(set(allp))==52
assert Counter(map(len,allp))=={1:1,2:15,3:25,4:10,5:1}
W=sy.Matrix([[1,i+j,i*j] for i,j in edges])
U=sy.Matrix.vstack(*(edge((i-1)%5,(j-1)%5) for i,j in edges))
assert U**5==sy.eye(10) and rank5(W.row_join(U*W))==3
assert not any(sum((U**i*W for i in I),sy.zeros(10,3))%5)
for p in allp:
    assert (shift(p)==p)==(len(p) in (1,5))
    if len(p)>=3:
        K=internal(p)
        assert rank5(W.row_join(K))==3+K.cols
    if len(p)>=4:
        A0=sy.Matrix.vstack(*(edge(i,(i+j)%5)-2*edge(i,(i+j+1)%5)+edge(i,(i+j+2)%5)
                   for i in I if {i} in p for j in (1,2)))
        kernel=null(A0)
        assert kernel.cols==3+K.cols
        assert not any(A0*W.row_join(K)%5)
print("All 52 partitions and every singleton-row reduction passed.")

proj={}
for p in allp:
    if len(p)!=3 or p in proj:
        continue
    M=internal(p)
    for rows in combinations(range(10),3):
        L=sy.eye(10)[list(rows),:]
        if not any(L*M) and (L*W).det()%5:
            P=W*(L*W).inv_mod(5)*L%5
            break
    else:
        raise AssertionError("No external minor")
    for i in I:
        assert p not in proj
        proj[p]=P
        P=U*P*U.T
        p=shift(p)
assert len(proj)==25
count=0
for p,P in proj.items():
    assert U*P==proj[shift(p)]*U
    assert P*P%5==P and P*W%5==W%5 and rank5(P)==3
    assert not any(P*internal(p)%5)
    for q in allp:
        if len(q)>3 and refines(q,p):
            # All containing triple partitions use the same retraction here.
            assert P*W.row_join(internal(q))%5==W.row_join(sy.zeros(10,internal(q).cols))%5
            count+=1
assert count==85
print("Cyclic projections on the 25 triple partitions and all",count,"proper refinements passed.")

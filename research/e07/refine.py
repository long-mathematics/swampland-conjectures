"""Rank-three edge refinement, certificate matching and continuation."""
import json
from collections import Counter, defaultdict
from pathlib import Path
from rank3 import relations, rot, reverse
from links import rotate, canon
from lower import all_polygons
from pairing import lattice
from spheres import verify, record, read


def refined(d):
    E=relations(d)
    # Add the cyclic list of the records at all neighbors, anchored at the center.
    R=defaultdict(set)
    for s,t in E:
        R[s].add(t)

    def rings(s,v):
        if len(v)==len(s[1]):
            if rot(v[0],1) in R[rot(v[-1],-1)]:
                yield s,v
            return
        for x in R[rot(s,len(v))]:
            if not v or rot(x,1) in R[rot(v[-1],-1)]:
                yield from rings(s,v+(x,))

    A=sorted(t for s in list(R) for t in rings(s,()))
    ids={s:i for i,s in enumerate(A)}
    assert len(ids)==len(A)
    T={i:[ids[rot(s,j),rotate(v,j)] for j in range(len(v))]
       for i,(s,v) in enumerate(A)}
    V={i:ids[reverse(s),tuple(reverse(t) for t in rotate(v[::-1],-1))]
       for i,(s,v) in enumerate(A)}

    # A directed edge to the first neighbor must agree at its four marked
    # vertices (including the opposite corners of the incident triangles).
    index=defaultdict(set)
    for i,(s,a) in enumerate(A):
        index[s,a[0],a[1],a[-1]].add(i)
    H={(i,j) for i,(s,a) in enumerate(A)
       for j in index[a[0],s,rot(a[-1],-1),rot(a[1],1)]}
    while True:
        R=defaultdict(set)
        for s,t in H:
            R[s].add(t)
        # The triangle and rotation tests of rank3.relations, now for records
        # with one more ring. They remain necessary under refinement.
        K={(s,t) for s,t in H if (t,s) in H and
           all(any(T[u][i] in R[T[t][-i]] for u in R[T[s][i]]) for i in (-1,1))}
        roots={s for s,t in K}
        K={(s,t) for s,t in K if all(j in roots for j in T[s])}
        if K==H:
            break
        H=K
    R=dict(H)
    assert R and len(R)==len(H)
    assert all(R[t]==s and R[V[s]]==V[t] for s,t in R.items())
    return ids,R,T,V


def components(R,T,V):
    rest=set(R)
    while rest:
        x=min(rest)
        C={x}
        todo=[x]
        while todo:
            i=todo.pop()
            for j in [R[i],T[i][1],V[i]]:
                if j not in C:
                    C.add(j)
                    todo.append(j)
        assert C<=rest
        rest-=C
        yield C


def low():
    return json.loads(Path(__file__).with_name('spheres-low.json').read_text())


def check(d):
    ids,R,T,V=refined(d)
    C=list(components(R,T,V))
    encountered=set()
    protected=set()
    possible=set()
    totals=Counter()
    for row in low()+read():
        if row['d']!=d:
            continue
        verify(**row)
        a,L=row['labels'],row['links']
        base={(i,j):record(a,L,i,j) for i,r in enumerate(L) for j in r}
        cert={}
        for (i,j),s in base.items():
            around=rotate(L[i],L[i].index(j))
            cert[i,j]=ids[s,tuple(base[t,i] for t in around)]
        part,={k for k,c in enumerate(C) if cert[0,L[0][0]] in c}
        assert part not in encountered
        encountered.add(part)
        for (i,j),s in cert.items():
            assert s in C[part] and R[s]==cert[j,i]
            assert T[s][1]==cert[i,L[i][(L[i].index(j)+1)%len(L[i])]]
        # Continued circles computed on the actual sphere rather than by an
        # upper bound on possible transitions.
        B={i for i,n in enumerate(a) if n==1}
        def word(i):
            return canon(tuple(a[j] for j in L[i]))
        possible.update(word(i) for i in B)
        while True:
            D={i for i in B if all(a[j] or L[j][(L[j].index(i)+2)%4] in B for j in L[i])}
            if D==B:
                break
            B=D
        protected.update(word(i) for i in B)
        good=all(not x or word(i) in lattice(d+x) for i,x in enumerate(a))
        sym=all(a[i] or (a[r[0]],a[r[1]])==(a[r[2]],a[r[3]]) for i,r in enumerate(L))
        totals['fans']+=1
        totals['equal opposites']+=int(sym)
        totals['torus']+=int(good)
    assert encountered==set(range(len(C)))
    assert lattice(d+1)<=protected<=possible<=all_polygons(d+1)
    print(d, 'records',len(R), dict(totals),
          'links',len(possible),'continued',len(protected),'lattice',len(lattice(d+1)))
    return possible,protected


if __name__=='__main__':
    for dim in range(8,2,-1):
        check(dim)

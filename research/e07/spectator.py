"""Continuation with integer powers in a distinguished circle variable."""
from collections import defaultdict
from fractions import Fraction as Q
from chambers import atlas
from develop import develop, inner
from links import canon, show
from pairing import lattice


def check(d):
    A=atlas(d,3)
    unmarked=set()
    continued=set()
    integer=set()
    both=set()
    for C in A.components():
        s=min(C)
        pts,a,done=develop(A,s)
        adj=defaultdict(set)
        words={}
        for cell,t in done.items():
            for j,i in enumerate(cell):
                adj[i].update(set(cell)-{i})
                if a[i]==1:
                    w=canon(A.links[t][j])
                    assert words.setdefault(i,w)==w
        unmarked.update(words.values())
        opposite={}
        for i in words:
            far=set()
            for k in adj[i]:
                if a[k]==0:
                    other,=adj[k]-adj[i]-{i}
                    far.add(other)
            opposite[i]=far
        def ok(i,j):
            z=inner(d-2,A.names[s],pts[i],pts[j])
            if set(z)-{1}:
                return False
            t=Q(1,d-2)-z.get(1,0)
            return ((1 if a[j] else 2)*t).denominator==1
        def closed(B):
            while True:
                G={i for i in B if opposite[i]<=B}
                if G==B:
                    return B
                B=G
        U={i for i in words if all(ok(i,j) for j in range(len(a)))}
        integer.update(words[i] for i in U)
        continued.update(words[i] for i in closed(set(words)))
        both.update(words[i] for i in closed(U))
    assert integer==unmarked
    assert lattice(d+1)<=both<=continued<=unmarked
    if d==4:
        assert {show(w) for w in both-lattice(5)}=={'024123'}
    print('D',d+1,len(unmarked),len(continued),len(integer),len(both),
          'extra',*sorted(map(show,both-lattice(d+1))))


if __name__=='__main__':
    for dim in range(8,2,-1):
        check(dim)

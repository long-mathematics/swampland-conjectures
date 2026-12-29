"""Local transitions for lattice-compatible tower fans."""
from functools import cache
from itertools import combinations_with_replacement
from pairing import lattice
from links import show,dihedral


@cache
def words(d,x,y):
    return frozenset(v for w in lattice(d) for v in dihedral(w) if v[:2]==(x,y))


def extend(d,a):
    """Return allowed missing labels or no tuple for incompatible chambers."""
    t=d+sum(a)
    if not a[0]:
        opts=[]
        for x in a[1:]:
            W=words(t-x,0,x)
            if not W:return
            assert all(v[-1]==x for v in W)
            opts.append({v[2] for v in W})
        colors=set.intersection(*opts)
        if not colors:return
        return (colors,*({y} for y in a[1:]))
    labels=[]
    for i,x in enumerate(a):
        choices={v[2] for j,y in enumerate(a) if i!=j for v in words(t-x-y,x,y)}
        if len(choices)!=1 or any(not words(t-x-y,x,y) for j,y in enumerate(a) if i!=j):
            return
        labels.append(choices)
    return tuple(labels)


def chambers(d,r):
    A={}
    for w in combinations_with_replacement(range(11-d),r):
        if w[1]==0 or sum(w)>11-d-int(w[0]==0):continue
        opts=extend(d,w)
        if opts:A[w]=opts
    return A


def diagram(d,r):
    # Encode mixed chambers with color = neighbor label across their all-KK wall.
    nodes=set()
    for a,opts in chambers(d,r).items():
        for c in (opts[0] if not a[0] else [-1]):
            nodes.add((a,c))
    E={}
    for a,c in nodes:
        out=[]
        for i,x in enumerate(a):
            if not a[0] and x:
                W=words(d+sum(a)-x,0,x)
                color,={v[-2] for v in W if v[2]==c}
                out.append((a,color))
            else:
                if a[0]: y,=extend(d,a)[i]
                else:y=c
                b=tuple(sorted(a[:i]+a[i+1:]+(y,)))
                out.append((b,-1 if b[0] else x))
        E[a,c]=out
    assert all(t in E and s in E[t] for s,ts in E.items() for t in ts)
    rest=set(E)
    while rest:
        k=min(rest)
        todo,seen=[k],{k}
        while todo:
            s=todo.pop()
            for t in E[s]:
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        rest-=seen
        yield seen


def witness(d,a,c):
    """Sufficient fixed-space seeds. False only means this test did not select it."""
    t=d+sum(a)
    if a[0] and t==11:
        return 'pure'
    if t<=8:
        if not a[0]:
            assert len(extend(d,a)[0])==1
        return 'unused'
    if not a[0] and t==10 and all(x%2==0 for x in a):
        assert c in (0,1)
        return 'odd' if c==0 else 'even'
    return ''


def check():
    count=0
    for d in range(9,2,-1):
        for x in range(11-d):
            for y in range(1,11-d):
                W=words(d,x,y)
                if x:
                    assert len({v[2] for v in W})<=1
                else:
                    assert all(w[-1]==y for w in W)
                    for z in {w[2] for w in W}:
                        assert len({w[-2] for w in W if w[2]==z})==1
        for r in range(2,12-d):
            cc=list(diagram(d,r))
            seeds=[]
            for C in cc:
                choices=[(kind,show(a),c) for a,c in C if (kind:=witness(d,a,c))]
                assert choices
                k,a,c=min(choices)
                seeds.append(a+('/'+str(c) if a[0]=='0' else ''))
            if r==2:
                assert len(cc)==len(lattice(d))
            count+=len(cc)
            print(d,r,len(cc),*seeds)
    print('Total above rank one',count)


if __name__ == '__main__':
    check()

"""Finite chamber search for rank four and the remaining rank-five case.

Each state carries an ORDERED tuple of rays. An i-step replaces slot i.
Actions permute slots. The link at a KK slot keeps the other slots in order.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations, product
from links import canon
from refine import low, read
from lower import all_polygons


def pairs(r):
    return combinations(range(r),2)


def swap(r,i,j):
    p=list(range(r))
    p[i],p[j]=p[j],p[i]
    return tuple(p)


def pick(v,p):
    return tuple(v[i] for i in p)


def delete(v,i):
    return v[:i]+v[i+1:]


def number(seq):
    ids={}
    return [ids.setdefault(t,len(ids)) for t in seq]


def minimize(names,steps):
    # Equivalence of ordered label observations along all finite walks.
    ids=number(names)
    while True:
        new=number((i,pick(ids,adj)) for i,adj in zip(ids,steps))
        if new==ids:
            return ids
        ids=new


class Atlas:
    def __init__(self,d,names,links,steps,swaps,sizes):
        self.d=d
        self.r=len(names[0])
        self.names=names
        self.links=links
        self.steps=steps
        self.swaps=swaps
        self.sizes=sizes
        self.lookup=defaultdict(list)
        for i,v in enumerate(names):
            self.lookup[v].append(i)

    def reorder(self,x,p):
        order=list(range(self.r))
        for i,u in enumerate(p):
            j=order.index(u)
            if j!=i:
                x=self.swaps[i,j][x]
                order[i],order[j]=order[j],order[i]
        assert tuple(order)==p
        return x

    def components(self):
        rest=set(range(len(self.names)))
        while rest:
            x=min(rest)
            todo,seen=[x],{x}
            while todo:
                s=todo.pop()
                for t in (*self.steps[s],*(f[s] for f in self.swaps.values())):
                    if t not in seen:
                        seen.add(t)
                        todo.append(t)
            assert seen<=rest
            rest-=seen
            yield seen

    def verify(self):
        r=self.r
        assert len(set(minimize(self.names,self.steps)))==len(self.names)
        for s,a in enumerate(self.names):
            assert len(a)==r and a.count(0)<=1
            assert min(a)>=0 and self.d+sum(a)+a.count(0)<=11
            for i,t in enumerate(self.steps[s]):
                assert self.steps[t][i]==s and delete(a,i)==delete(self.names[t],i)
            # Symmetric group action and compatibility with wall moves.
            for (i,j),f in self.swaps.items():
                p=swap(r,i,j)
                assert f[f[s]]==s and self.names[f[s]]==pick(a,p)
                assert self.steps[f[s]]==tuple(f[self.steps[s][k]] for k in p)
                for k in range(r-1):
                    u,v=sorted((p[k],p[k+1]))
                    assert f[self.swaps[k,k+1][f[s]]]==self.swaps[u,v][s]
            # Every transverse polygon must close with its exact angle sum,
            # ray labels, retained face, and the correct ordering of the slots.
            for i,j in pairs(r):
                h=self.sizes[i,j][s]
                D=self.d+sum(a)-a[i]-a[j]
                mixed_face=0 in tuple(x for k,x in enumerate(a) if k not in (i,j))
                t=s
                ring=[]
                for k in range(h):
                    l=j if k%2 else i
                    ring.append(self.names[t][l])
                    assert self.sizes[i,j][t]==h
                    t=self.steps[t][l]
                assert t==(self.swaps[i,j][s] if h%2 else s)
                if mixed_face:
                    assert h==4 and all(ring)
                else:
                    assert canon(tuple(ring)) in all_polygons(D)


def triangles(d):
    rows=low()+read()
    flags=[]
    for sid,row in enumerate(rows):
        if row['d']!=d:
            continue
        faces={tuple(sorted((i,j,ring[k-1]))) for i,ring in enumerate(row['links'])
               for k,j in enumerate(ring)}
        flags.extend((sid,w) for face in sorted(faces) for w in permutations(face))
    index={t:i for i,t in enumerate(flags)}
    names=[]
    steps=[]
    links=[]
    for sid,w in flags:
        a,L=rows[sid]['labels'],rows[sid]['links']
        names.append(pick(a,w))
        near,edge=[],[]
        for i,x in enumerate(w):
            j,k=delete(w,i)
            pos=L[j].index(k)
            z,={L[j][pos-1],L[j][(pos+1)%len(L[j])]}-{x}
            near.append(index[sid,w[:i]+(z,)+w[i+1:]])
            r=L[x]
            sig=1 if r[(r.index(j)+1)%len(r)]==k else -1
            edge.append(tuple(a[r[(r.index(j)+sig*h)%len(r)]] for h in range(len(r))))
        steps.append(tuple(near))
        links.append(tuple(edge))
    ids=minimize(names,steps)
    reps=[ids.index(i) for i in range(max(ids)+1)]
    S={};H={}
    for i,j in pairs(3):
        p=swap(3,i,j)
        S[i,j]=[ids[index[flags[x][0],pick(flags[x][1],p)]] for x in reps]
        H[i,j]=[len(links[x][3-i-j]) for x in reps]
    A=Atlas(d,pick(names,reps),pick(links,reps),[pick(ids,steps[x]) for x in reps],S,H)
    for x,s in enumerate(ids):
        assert A.links[s]==links[x]
    return A


def local_records(d,r):
    # Every chamber has r-1 or r KK marks. Compare the rooted links of
    # each pair of KK marks in both possible projection orders.
    for a in product(range(13-d-r),repeat=r):
        if a.count(0)>1 or sum(a)+a.count(0)>11-d:
            continue
        def grow(L):
            i=len(L)
            if i==r:
                yield a,L
            elif not a[i]:
                yield from grow(L+(None,))
            else:
                B=atlas(d+a[i],r-1)
                for s in B.lookup[delete(a,i)]:
                    if all(not a[j] or B.links[s][j]==atlas(d+a[j],r-1).links[t][i-1]
                           for j,t in enumerate(L)):
                        yield from grow(L+(s,))
        yield from grow(())


def initial(d,r):
    rows=list(local_records(d,r))
    idx={s:i for i,s in enumerate(rows)}
    bucket=defaultdict(set)
    for s,(a,L) in enumerate(rows):
        for i in range(r):
            bucket[i,a,delete(L,i)].add(s)
    H,S={},{}
    for i,j in pairs(r):
        p=swap(r,i,j)
        H[i,j]=[]
        S[i,j]=[]
        for a,L in rows:
            sizes={atlas(d+x,r-1).sizes[i-int(k<i),j-int(k<j)][L[k]]
                   for k,x in enumerate(a) if x and k not in (i,j)}
            h,=sizes
            H[i,j].append(h)
            def move(k):
                if not a[k]:
                    return None
                perm=tuple(x-int(k<x) for x in p if x!=k)
                return atlas(d+a[k],r-1).reorder(L[k],perm)
            S[i,j].append(idx[pick(a,p),tuple(move(k) for k in p)])
    T=[]
    for a,L in rows:
        neighbors=[]
        for i in range(r):
            q=list(L)
            possible=set()
            for k,x in enumerate(a):
                if k!=i and x:
                    B=atlas(d+x,r-1)
                    pos=i-int(k<i)
                    q[k]=B.steps[L[k]][pos]
                    possible.add(B.names[q[k]][pos])
            new,=possible
            b=a[:i]+(new,)+a[i+1:]
            neighbors.append(bucket[i,b,delete(tuple(q),i)])
        T.append(tuple(neighbors))
    return rows,T,H,S


def prune(T,H,S,r):
    # To follow a candidate i-step, its starting chamber must be accessible
    # back across i. For each j it must also close a normal-plane circuit.
    while True:
        D=[tuple(map(set,v)) for v in T]
        for s,W in enumerate(T):
            if any(not w for w in W):
                D[s]=tuple(set() for _ in range(r))
                continue
            for i in range(r):
                D[s][i].intersection_update(t for t in W[i] if s in T[t][i])
                for j in range(r):
                    if j==i:
                        continue
                    pair=min(i,j),max(i,j)
                    h=H[pair][s]
                    start=S[pair][s] if h%2 else s
                    u={start}
                    for k in range(h-1,0,-1):
                        u={t for v in u for t in T[v][j if k%2 else i]}
                    D[s][i].intersection_update(u)
        if D==T:
            return T
        T=D


def refine(T,H,S,r):
    # Record a neighbor simultaneously at each wall. Their common circuit
    # traverses h-2 other steps between those two neighbor records.
    A=[]
    for s,W in enumerate(T):
        if any(not w for w in W):
            continue
        ok={}
        for i,j in pairs(r):
            h=H[i,j][s]
            for v in W[i]:
                u={v}
                for k in range(1,h-1):
                    u={t for x in u for t in T[x][j if k%2 else i]}
                ok[i,j,v]={t for t in W[j] if (S[i,j][t] if h%2 else t) in u}
        A.extend((s,p) for p in product(*W)
                 if all(p[j] in ok[i,j,p[i]] for i,j in pairs(r)))
    ids={t:n for n,t in enumerate(A)}
    newH,newS={},{}
    for i,j in pairs(r):
        q=S[i,j]
        newH[i,j]=[H[i,j][s] for s,a in A]
        p=swap(r,i,j)
        newS[i,j]=[ids[q[s],tuple(q[a[t]] for t in p)] for s,a in A]
    index=defaultdict(set)
    for n,(s,a) in enumerate(A):
        for i,t in enumerate(a):
            index[i,s,t].add(n)
    out=[tuple(index[i,t,s] for i,t in enumerate(a)) for s,a in A]
    return [s for s,a in A],out,newH,newS


@cache
def atlas(d,r):
    if r==3:
        return triangles(d)
    rows,T,H,S=initial(d,r)
    history=[]
    while True:
        T=prune(T,H,S,r)
        live=[i for i,W in enumerate(T) if all(W)]
        history.append(len(live))
        if all(len(w)==1 for i in live for w in T[i]):
            break
        assert len(history)<=6
        src,T,H,S=refine(T,H,S,r)
        rows=pick(rows,src)
    ids={x:i for i,x in enumerate(live)}
    labels,links=zip(*pick(rows,live))
    steps=[tuple(ids[next(iter(v))] for v in T[x]) for x in live]
    H={p:pick(h,live) for p,h in H.items()}
    S={p:[ids[t[x]] for x in live] for p,t in S.items()}
    A=Atlas(d,labels,links,steps,S,H)
    A.history=history
    return A


def test():
    for r in range(3,9):
        for d in range(11-r,2,-1):
            A=atlas(d,r)
            A.verify()
            print('d',d,'r',r,'states',getattr(A,'history',[len(A.names)]),
                  'classes',len(list(A.components())),flush=True)


if __name__=='__main__':
    test()

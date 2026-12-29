"""Enumerate balanced trees by rational leaf elimination, separately
from the graph list. Also compare the square completion to exact raw
quadratic forms under arbitrary test assignments on every tree.
"""
from fractions import Fraction as Q
from math import lcm
from energy import graph, names, cuts


def key(b,adj):
    def branch(i,parent):
        return b[i],tuple(sorted(branch(j,i) for j in adj[i] if j!=parent))
    return min(branch(i,None) for i,v in enumerate(b) if v==1)


def check_shapes(limit):
    allowed={1:(1,2,4),2:(1,2),4:(1,)}
    # With b at the parent, leading vertex v and a fixed branch size,
    # keep all proper positive definite branches and their responses.
    options={v:[] for v in allowed}
    got=set()
    def lists(v,remaining,room,degree,first,selected):
        if not remaining:
            yield tuple(selected),room
        elif degree:
            for h in range(first,len(options[v])):
                size,response,shape=options[v][h]
                if size>remaining:
                    break
                if response>room:
                    continue
                selected.append(shape)
                yield from lists(v,remaining-size,room-response,degree-1,h,selected)
                selected.pop()
    def full(shape):
        b,m,adj=[],[],[]
        def visit(s,p,weight):
            i=len(b)
            b.append(s[0])
            m.append(weight)
            adj.append([])
            if p>=0:
                adj[p].append(i)
                adj[i].append(p)
            for child in s[1]:
                visit(child,i,weight*child[2])
        visit(shape,-1,Q(1))
        scale=lcm(*(x.denominator for x in m))
        if scale*sum(x*(2-y) for x,y in zip(m,b))!=2:
            return
        assert all(m[i]*b[i]==sum(m[j] for j in adj[i]) for i in range(len(b)))
        got.add(key(b,adj))

    for size in range(1,limit+1):
        pending=[]
        for v in allowed:
            for shapes,room in lists(v,size-1,Q(v),1 if v==1 else 3,0,[]):
                if not room:
                    continue
                response=1/room
                for p in allowed[v]:
                    if response<=p:
                        pending.append((p,response,(v,shapes,response)))
        for p,r,shape in pending:
            options[p].append((size,r,shape))
        for shapes,room in lists(1,size,Q(1),2,0,[]):
            if not room:
                full((1,shapes))

    expected=set()
    for name in names(limit):
        b,_,adj,_=graph(name)
        expected.add(key(b,adj))
    assert len(expected)==len(list(names(limit))) and got==expected,(len(got),len(expected))
    print(len(got),"support shapes agree with the leaf elimination enumeration.")


def check_energy(name):
    b,m,adj,rho=graph(name)
    n=len(b)
    u=[2-z for z in b]
    beta,c,_=cuts(name)
    w=[Q(15,2)*s-beta*t for s,t in zip(u,rho)]

    def apply(x):
        return [b[i]*t-sum(x[j] for j in adj[i]) for i,t in enumerate(x)]

    # Eliminate the anchored system A v = w with v[0]=0, and solve
    # directly. A v = w verifies all linear coefficients in the square.
    diag=list(map(Q,b))
    right=w[:]
    order=[0]
    parent={0:None}
    for i in order:
        for j in adj[i]:
            if j not in parent:
                order.append(j)
                parent[j]=i
    for i in order[:0:-1]:
        j=parent[i]
        assert diag[i]>0
        diag[j]-=1/diag[i]
        right[j]+=right[i]/diag[i]
    assert diag[0]==0 and right[0]==0
    v=[Q(0)]*n
    for i in order[1:]:
        v[i]=(right[i]+v[parent[i]])/diag[i]
    assert apply(v)==w
    assert 29*(n-1)-sum(t*y for t,y in zip(v,w))/2==c

    # Additionally evaluate the original form directly on test vectors,
    # recomputing cut residuals by accumulation from leaves.
    for shift in (0,7,11):
        x=[Q((i*i+shift*i+1)%29,2) for i in range(n)]
        Ax=apply(x)
        raw=sum((t+15*s)*y for t,s,y in zip(Ax,u,x))/2+29*(n-1)
        acc=[m[i]*(Ax[i]+w[i]) for i in range(n)]
        rhs=c+beta*sum(t*y for t,y in zip(rho,x))
        for i in order[:0:-1]:
            j=parent[i]
            rhs+=acc[i]**2/(2*m[i]*m[j])
            acc[j]+=acc[i]
        assert raw==rhs and acc[0]==0


if __name__=="__main__":
    check_shapes(68)
    for name in names(68):
        check_energy(name)
    print("All anchored linear systems and raw quadratic checks passed.")

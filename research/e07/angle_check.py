"""Second exhaustive angle search by dyadic bounds and exact residual tests."""
from links import canon, factor, positive_real, product
from lower import all_polygons

BITS=14
UNIT=1<<BITS


def weight(d,x,y):
    # floor(UNIT * theta/(2 pi)). The first binary digit is zero.
    m=d-2
    p,q=(x*y,m*(m+x+y)) if x and y else (x+y,m)
    # Positive multiple of exp(2i theta) in Q[sqrt(-pq)].
    a,b=p-q,2
    w=0
    for k in range(1,BITS):
        w=2*w+int(b<0 or b==0 and a<0)
        if k+1 < BITS:
            a,b=a*a-p*q*b*b,2*a*b
    return w


def check(d):
    adj={x:{y:weight(d,x,y) for y in range(11-d)
            if 0<x+y<=11-d-int(x*y==0)} for x in range(11-d)}
    mincost=min(min(e.values()) for e in adj.values())
    assert mincost>0
    cap=UNIT//mincost
    mask=(1<<(UNIT+1))-1
    candidates=set()
    # Tabulate all sums of rounded-down edge costs from x to the
    # chosen minimum label in a fixed number of steps.
    for first in adj:
        keys=range(first,11-d)
        paths=[{x:int(x==first) for x in keys}]
        for j in range(cap):
            new={}
            for x in keys:
                bits=0
                for y,w in adj[x].items():
                    if y>=first:
                        bits |= paths[-1][y]<<w
                new[x]=bits&mask
            paths.append(new)

        def extend(w,left,cost):
            if not left:
                if w[-1]==first and cost==0:
                    candidates.add(canon(w[:-1]))
                return
            for y,v in adj[w[-1]].items():
                if y>=first and cost>=v and (paths[left-1][y]>>(cost-v))&1:
                    extend(w+(y,),left-1,cost-v)

        for length in range(5,cap+1):
            for cost in range(UNIT-length+1,UNIT+1):
                if (paths[length][first]>>cost)&1:
                    extend((first,),length,cost)

    def exact(w):
        z={(0,1):1}
        for i,x in enumerate(w):
            z=product(z,factor(d,w[i-1],x))
        return positive_real(z)

    W={w for w in candidates if exact(w)}
    assert W==all_polygons(d)
    print(d,'dyadic candidates',len(candidates),'exact',len(W))


if __name__ == '__main__':
    for d in range(9,2,-1):
        check(d)

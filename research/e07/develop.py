"""Develop marked fans in exact coordinates of an initial Gram basis."""
from fractions import Fraction as Q
from functools import cache
from collections import defaultdict
from math import gcd, isqrt
from itertools import product
from links import root
from totals import passes
from chambers import atlas


@cache
def times(a,b):
    h=gcd(a,b)
    return (a//h)*(b//h),h


def combine(terms):
    # A vector is the sorted tuple of nonzero squarefree-root coefficients.
    data={}
    for w,k,v in terms:
        for b,u in v:
            c,h=times(k,b)
            if c not in data:
                data[c]=[0]*len(u)
            for i,y in enumerate(u):
                if y:
                    data[c][i]+=y*(h*w)
    return tuple((k,tuple(u)) for k,u in sorted(data.items()) if any(u))


def projection(m,a,vecs):
    if 0 in a:
        return vecs[a.index(0)]
    return combine((Q(n,m+sum(a)),1,v) for n,v in zip(a,vecs))


def across(m,a,vecs,i,z):
    w=a[:i]+a[i+1:]
    p=projection(m,w,vecs[:i]+vecs[i+1:])
    h=0 if 0 in w else Q(1,m+sum(w))
    ratio=(h+(Q(1,z) if z else 0))/(h+(Q(1,a[i]) if a[i] else 0))
    k,b=root(ratio.numerator*ratio.denominator)
    t=Q(b,ratio.denominator)
    return combine([(1,1,p),(t,k,p),(-t,k,vecs[i])])


def develop(A,first):
    r=A.r
    initial=A.names[first]
    pts=[((1,tuple(Q(i==j) for j in range(r))),) for i in range(r)]
    ids={v:i for i,v in enumerate(pts)}
    labels=list(initial)
    done={}
    todo=[(tuple(range(r)),first)]
    while todo:
        u,s=todo.pop()
        order=tuple(sorted(range(r),key=u.__getitem__))
        key=tuple(sorted(u))
        state=A.reorder(s,order)
        if key in done:
            assert done[key]==state
            continue
        assert len(done)<20000
        done[key]=state
        a=A.names[s]
        assert tuple(labels[k] for k in u)==a
        for i,t in enumerate(A.steps[s]):
            z=A.names[t][i]
            v=across(A.d-2,a,[pts[k] for k in u],i,z)
            if v not in ids:
                ids[v]=len(pts)
                pts.append(v)
                labels.append(z)
            v_id=ids[v]
            assert labels[v_id]==z
            todo.append((u[:i]+(v_id,)+u[i+1:],t))
    return pts,labels,done


def inner(m,base,v,w):
    out=defaultdict(int)
    for a,x in v:
        for b,y in w:
            k,h=times(a,b)
            out[k]+=h*(Q(sum(x)*sum(y),m) + sum(Q(xi*yi,n) for n,xi,yi in zip(base,x,y) if n))
    return {k:t for k,t in out.items() if t}


def sign(data):
    if not data:
        return 0
    shift=8
    while True:
        lo=sum(isqrt(a << (2*shift))*t + min(0,t) for a,t in data.items())
        hi=lo+sum(abs(t) for t in data.values())
        if hi<0 or lo>0:
            return 1 if lo>0 else -1
        shift*=2


def audit(A,first):
    pts,labels,done=develop(A,first)
    base=A.names[first]
    r=A.r
    m=A.d-2
    c=Q(1,m)
    def diff(v,w):
        y=inner(m,base,v,w)
        y[1]=y.get(1,0)-c
        return {k:t for k,t in y.items() if t}
    assert all(isinstance(t,(int,Q)) for p in pts for k,u in p for t in u)
    for n,v in zip(labels,pts):
        assert diff(v,v)==({1:Q(1,n)} if n else {})
    checked={}
    adj=defaultdict(set)
    for cell in done:
        a=[labels[i] for i in cell]
        v=[pts[i] for i in cell]
        for i,x in enumerate(cell):
            for y in cell[i+1:]:
                if y not in adj[x]:
                    assert not diff(pts[x],pts[y])
                    adj[x].add(y)
                    adj[y].add(x)
        z=projection(m,a,v)
        if z not in checked:
            checked[z]=[]
        checked[z].append(cell)
    for z,faces in checked.items():
        equal=set()
        for i,v in enumerate(pts):
            side=sign(diff(z,v))
            assert side<=0
            if not side:
                equal.add(i)
        if any(labels[x]==0 for x in faces[0]):
            s,=(i for i in equal if not labels[i])
            assert pts[s]==z and len(equal)==2*r-1
            # Partners in the r-1 perpendicular directions have negative
            # transverse product. All other products are zero.
            unpaired=equal-{s}
            axes=[]
            while unpaired:
                i=unpaired.pop()
                j,=(k for k in unpaired if sign(diff(pts[i],pts[k]))<0)
                unpaired.remove(j)
                axes.append((i,j))
            expected={tuple(sorted((s,)+t)) for t in product(*axes)}
            assert set(faces)==expected
        else:
            assert len(faces)==1 and set(faces[0])==equal
    walls=defaultdict(int)
    for cell in done:
        for i in range(r):
            walls[cell[:i]+cell[i+1:]]+=1
    assert set(walls.values())=={2}
    return len(pts),len(done)


if __name__=='__main__':
    total=0
    for r in range(4,9):
        for d in range(3,12-r):
            A=atlas(d,r)
            for C in A.components():
                if all(passes(d,r,i) for i in C):
                    continue
                first=min(C)
                rays,count=audit(A,first)
                total+=1
                print(d,r,'root',first,'rays',rays,'chambers',count,flush=True)
    print('Verified exceptional components',total)

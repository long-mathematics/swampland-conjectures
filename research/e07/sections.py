"""Exact witnesses for rank-two sections of maximal fixed tower hulls."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from verify import classes, dot
from pairing import lattice
from direct import segments
from links import canon, show


def hull(points):
    def chain(seq):
        stack=[]
        for u in seq:
            while len(stack)>=2:
                a,b=stack[-2:]
                if (b[0]-a[0])*(u[1]-a[1]) > (b[1]-a[1])*(u[0]-a[0]):
                    break
                stack.pop()
            stack.append(u)
        return stack[:-1]
    v=sorted(points)
    return chain(v)+chain(reversed(v))


@cache
def lines(r):
    return tuple(classes(r,1,-1))


def section(d,x,y,odd):
    """Use x,y adjacent blocks. x=0 denotes the mixed center."""
    r,m = 11-d,d-2
    c=Q(1,m)
    assert y and x+y <= r-int(x==0)
    assert not odd or x+y == r-1
    # The first two coordinates are the b and m_1 of bh-sum m_i e_i.
    # Use axes e_2,...,e_r then e_1 for the pure frame.
    # For the second orbit switch e_2 to h-e_1-e_2.
    def pair(l):
        p = list(l[2:])+[l[1]]
        f = l[0]-l[1]
        if odd:
            p[0]=f-p[0]
        return c-(Q(sum(p[:x]),x) if x else Q(f,2)), c-Q(sum(p[x:x+y]),y)
    points=defaultdict(list)
    for l in lines(r):
        points[pair(l)].append(l)
    P=hull(points)
    if len(P)<3:
        return
    a,b=c+(Q(1,x) if x else 0),c+Q(1,y)
    det=a*b-c*c
    def inner(u,v):
        return (b*u[0]*v[0]+a*u[1]*v[1]-c*(u[0]*v[1]+u[1]*v[0]))/det
    word=[]
    for u,v in zip(P,P[1:]+P[:1]):
        pre=points[u]
        if any(dot(l,j) for l,j in combinations(pre,2)):
            return
        s,t,p=inner(u,u),inner(v,v),inner(u,v)
        if s!=c+Q(1,len(pre)):
            return
        word.append(len(pre))
        if p==c:
            continue
        if p>=min(s,t) or s*t-p*p!=c*(s+t-2*p):
            return
        word.append(0)
    return canon(tuple(word))


def sections(d):
    r=11-d
    out=defaultdict(list)
    for x in range(r):
        for y in range(max(x,1),r-x+int(x!=0)):
            for odd in range(1+int(x+y==r-1)):
                w=section(d,x,y,odd)
                if w:
                    out[w].append((x,y,odd))
    return out


def line_sections(d):
    """Certify the extreme projections at both ends by averages of preimages."""
    r=11-d
    c=Q(1,d-2)
    out=defaultdict(list)
    for x in range(r+1):
        for odd in range(1+int(x==r-1)):
            def pair(l):
                p=list(l[2:])+[l[1]]
                f=l[0]-l[1]
                if odd:
                    p[0]=f-p[0]
                return c-(Q(sum(p[:x]),x) if x else Q(f,2))

            s=c+(Q(1,x) if x else 0)
            marks=lines(r)
            assert max(map(pair,marks))==s
            value=min(map(pair,marks))
            pre=[l for l in marks if pair(l)==value]
            # The opposite extreme belongs to the original hull if the
            # average projects with unchanged norm.
            v=value**2/s
            if (c-Q(sum(dot(l,j) for l in pre for j in pre),len(pre)**2))!=v:
                continue
            if v==c:
                y=0
            elif v>c and (v-c)*len(pre)==1:
                y=len(pre)
            else:
                continue
            out[tuple(sorted((x,y)))].append((x,odd))
    return out


if __name__ == '__main__':
    assert set(segments(10))=={(0,0),(0,1)}
    for d in range(9,2,-1):
        out=sections(d)
        assert set(out)==lattice(d)
        seg=line_sections(d)
        assert set(seg)==set(segments(d))
        print('d',d,'segments',*map(show,sorted(seg)))
        print('planes',*[(show(w),min(out[w])) for w in sorted(out)])

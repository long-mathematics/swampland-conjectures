"""Reexpress one d=3 marked octagon in two frames, in Table 34 conventions."""
from fractions import Fraction as Q
from direct import sqrt_q


def frame(x):
    labels=(x,6,3-x,6)*2
    points=[(0,1),(1,0)]
    s=lambda n:1+Q(1,n)
    for i in range(2,8):
        a,b,c=labels[i-2:i+1]
        t=sqrt_q((s(b)*s(c)-1)/(s(a)*s(b)-1))
        point=tuple(1+n + (1+t)/s(b)*(v-1-n)-t*(u-1-n)
                    for n,u,v in zip((x,6),points[-2],points[-1]))
        assert all(p.denominator==1 for p in point)
        points.append(tuple(map(int,point)))
    return dict(zip(points,labels))


if __name__=='__main__':
    left,right=frame(1),frame(2)
    for (p,q),n in sorted(left.items()):
        new=Q(5-3*p+q,2)
        assert new.denominator==1 and right[new,q]==n
        print('label',n,(p,q),'->',(int(new),q))
    assert len(left)==len(right)==8

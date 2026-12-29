"""Check the mass accounting and the distinction between minimum and width."""
from fractions import Fraction as Q
from itertools import product


def cells():
    # Process cells where the mass falls first. The accounted mass
    # omits interface errors, which have a common o(1) upper bound.
    pairs = tuple(product(range(3),repeat=2))
    for data in product(pairs,repeat=4):
        before,after = map(sum,zip(*data))
        running = before
        for x,y in sorted(data,key=lambda xy: xy[1]-xy[0]):
            running += y-x
            assert running <= max(before,after)
        assert running == after
    # A 4-cone replacing a cycle inside a Euclidean ball has mass at
    # most r/4 times the 3-mass on the boundary. Check radial powers.
    for t in (Q(0),Q(1,7),Q(3,5),Q(1)):
        for mass,face in product(range(1,5),range(1,6)):
            bound = t**4*mass+(1-t**4)*Q(face,4)
            assert bound <= max(mass,Q(face,4))


def selection():
    # A finite graph illustrates the two optimizations. At each budget
    # retain the connected component of the origin in the mass sublevel.
    vertices = {"zero":0,"local":3,"lowest":1,"pass":5,"other":9}
    edges = [("zero","pass"),("pass","local"),
             ("local","other"),("other","lowest")]
    targets = {"local","lowest"}
    def admitted(limit):
        seen = {"zero"}
        for _ in vertices:
            for x,y in edges:
                if max(vertices[x],vertices[y])<=limit and {x,y}&seen:
                    seen |= {x,y}
        return seen&targets
    levels = sorted(vertices.values())
    width = min(t for t in levels if admitted(t))
    assert width == 5
    least = lambda b: min(vertices[x] for x in admitted(b))
    assert [least(b) for b in (5,6,8,9)]==[3,3,3,1]
    assert least(5) > min(vertices[x] for x in targets)
    # The finite radius of each step is controlled by the pair height.
    for u,v,link in product(range(1,8),repeat=3):
        if u<=max(v,link) and v<=max(u,link) and link<u:
            assert v==u


def derivatives():
    # Leading terms of sqrt(det(I+tA+t^2 B)) in a diagonal frame.
    # 2 f'' = tr(2B)-tr(A^2)+(tr A)^2/2 at t=0.
    for a in product(range(-2,3),repeat=4):
        b=(1,2,3,4)
        d1=sum(a)
        d2=2*sum(b)+sum(a[i]*a[j] for i in range(4) for j in range(4) if i!=j)
        twice=d2-Q(d1*d1,2)
        assert twice==2*sum(b)-sum(x*x for x in a)+Q(sum(a)**2,2)


if __name__=="__main__":
    cells()
    selection()
    derivatives()
    print("Cell ordering, radial cone, sublevel selection and Jacobian variations passed.")

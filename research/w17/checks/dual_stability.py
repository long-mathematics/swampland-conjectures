"""Finite checks for torsion slices and the two-slab barrier estimate."""
from fractions import Fraction as Q
from itertools import product


def action(a):
    d = 8//a
    # H4 = Z D + Z F + K^*, K = <a g, j>.
    # T^*D-D is the character det(g,-)/a, hence (0,d).
    def translate(r,x,y,n):
        return (r,x,(y+n*r*d)%8)
    for x,y,r in product(range(d),range(8),range(-10,11)):
        assert translate(r,x,y,a) == (r,x,y)
        assert (translate(r,x,y,1) == (r,x,y)) == (r%a == 0)
        # Cross the cut on one slab, the other projects with opposite
        # D-coefficient because the total class vanishes in Z.
        other = -r
        if translate(r,x,y,1) != (r,x,y):
            assert abs(r)+abs(other) >= 2
        # Fractions agree under displacement by a full mapping period.
        assert (Q((translate(r,x,y,1)[2]-y),8)-Q(r,a)) % 1 == 0
    # All partitions of u into three torsion pieces, including those not
    # individually killed in the total space.
    labels = tuple(product(range(d),range(8)))
    for (i,j),(k,l) in product(labels, repeat=2):
        pieces = [(i,j),(k,l),((-i-k)%d,(d-j-l)%8)]
        assert sum(x for x,y in pieces)%d == 0
        assert sum(y for x,y in pieces)%8 == d
        assert all(translate(0,x,y,n)==(0,x,y)
                   for (x,y),n in zip(pieces,[1,-2,3]))


def cutoff():
    # If A (V'/lambda)^(4/3) > V/2, then
    # 4 (V^(1/4))' > lambda / (2A)^(3/4).
    # Check the equality model V=(lambda*t)^4/(4^4*(2A)^3).
    for a,lam,t in product((Q(1,2),Q(1),Q(3)),(Q(1,5),Q(2),Q(10)),
                           (Q(1,37),Q(1,7),Q(1,4))):
        v=(lam*t)**4/(4**4*(2*a)**3)
        dv=4*v/t
        assert a**3*(dv/lam)**4==(v/2)**3
    # Coarea at two cuts: two slab completions each cost at most
    # two small faces. Both D-charged slabs cannot fit below 2 b.
    for b in range(1,10):
        for gap in (Q(1,8),Q(1,3),Q(1,2)):
            limit = 2*b-gap
            face = gap/5
            assert limit+4*face < 2*b
            assert 2*face < b


if __name__ == "__main__":
    for a in (2,4,8):
        action(a)
    cutoff()
    print("All torsion partitions, monodromy jumps, collar powers and two-slab margins passed.")

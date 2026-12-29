"""Torsion squares, cyclic lifts and odd-extension tests for spin six-manifolds."""
from itertools import product
from math import gcd, comb


def generator_lifts():
    # For one cyclic summand of H^4, z ranges through all mod-n characters.
    # A square in that summand is killed by the order of t.
    samples=0
    for n,m in product(range(2,86),range(2,86)):
        g=gcd(n,m)
        for square in range(0,m,m//g):
            obstruction=-(n*(n-1)//2)*square%m
            parity=n%2==1 or all(
                (square*z%n)%2==0 for z in range(0,n,n//g))
            # An element lifting a generator y of C_n has n*y=obstruction in C_m.
            adjustments=[a for a in range(m) if (n*a-obstruction)%m==0]
            assert bool(adjustments)==parity
            if not parity:
                assert obstruction!=0
                continue
            samples+=1
            if n%2==1:
                assert obstruction==0
            y=adjustments[0]
            assert (obstruction-n*y)%m==0
    assert samples>10000


def extension_law(n,m,obstruction):
    # Explicit presentation Z^2 / <(0,m),(n,-obstruction)>.
    elements=list(product(range(n),range(m)))
    def multiple(d,x):
        q,r=divmod(d*x[0],n)
        return r,(d*x[1]+q*obstruction)%m
    for d in range(1,n*m+1):
        killed=[x for x in elements if multiple(d,x)==(0,0)]
        target=gcd(d,n)
        image={x[0] for x in killed}
        assert len(killed)==gcd(d,m)*len(image)
        assert (len(killed)==gcd(d,m)*target)==(len(image)==target)
        if d==n:
            assert (1 in image)==(obstruction%gcd(n,m)==0)
    return max(next(d for d in range(1,n*m+1) if multiple(d,x)==(0,0))
               for x in elements)


def controls():
    # RP^5 tangent coefficient and mod-two square of the integral generator.
    assert comb(6,2)%2==1
    # F2[a]/(a^5) on RP^4 is detected through exponent four.
    def cup(i,j):
        return i+j if i+j<=4 else None
    t=cup(1,1)
    assert cup(t,t)==4 and cup(t,4) is None
    assert extension_law(2,2,1)==4
    assert extension_law(2,2,0)==2
    assert extension_law(4,8,4)==8
    assert extension_law(4,8,2)==16
    assert extension_law(8,4,1)==32
    assert extension_law(6,9,3)==18
    # For n=4,m=2 the square in C_2 itself need not be even.
    assert (4//2)*1%2==0 and 1%2==1


if __name__=="__main__":
    generator_lifts()
    controls()
    print("Cyclic squares, lift criterion, killed subgroups and nonsplit spin-free test passed.")

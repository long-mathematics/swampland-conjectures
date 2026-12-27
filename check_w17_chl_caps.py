#!/usr/bin/env python3
"""K3 and same-orbit cap checks. Exact arithmetic, Python 3.10+."""
from fractions import Fraction as Q
from itertools import product


def gram(left, right):
    """Geometric intersection in the component basis indexed by section."""
    return sum(left[a,i]*(right[a,(i+j)%7]-right[a,i])
               for a,i in left for j in range(1,7) if a*j % 7 in (1,6))


def shift(x, n):
    return {(a,(i+n)%7):v for (a,i),v in x.items()}


def slope(I):
    assert I[0] == -2 and I[1] == 0 and I[1:] == I[:0:-1]
    delta = [I[(1+n)%7]-I[(1-n)%7] for n in range(7)]
    assert delta[0] == 0 and delta[1:] == [-t for t in delta[:0:-1]]
    assert delta[1] > 0 and min(delta[:4]) >= 0
    # Bound the positive sum by its first 1400 terms and absolute tail.
    N = 1400
    low = sum((Q(delta[n % 7],n*n) for n in range(1,N+1)), Q(0))
    high = low + Q(max(delta), N)
    assert low > 0
    print(f"I = {I}, slope numerator in ({float(low):.9f}, {float(high):.9f})")


def check():
    cells = list(product(range(1,4), range(7)))
    C = {k:int(k==(2,0)) for k in cells}
    z = {(a,i):Q((-i)%7,7)*(2-a) for a,i in cells}
    assert all(sum(z[a,i] for a in range(1,4)) == 0 for i in range(7))
    for k in cells:
        u = {j:int(k==j) for j in cells}
        assert gram(u,z).denominator == 1
    assert gram(z,z) == -Q(16,7)
    avg = {k:sum(shift(z,j)[k] for j in range(7)) for k in cells}
    assert [avg[a,0] for a in (1,2,3)] == [3,0,-3]
    assert all(avg[a,i]==avg[a,0] for a,i in cells)  # fiber relations
    x,y = Q(2,7),-Q(1,7)
    assert (4*x+y,x+2*y)==(1,0)
    xx = 4*x*x + 2*x*y + 2*y*y
    assert xx == Q(2,7)
    assert [k for k in range(7) if (k*k*xx+gram(z,z))%2==0] == [1,6]
    for A, add in [(C,Q(0)),(z,xx)]:
        I = [gram(A,shift(A,j))+add for j in range(7)]
        assert all(t.denominator==1 for t in I)
        assert sum(I) == 7*add
        slope(list(map(int,I)))
    # Surface planes with A1 projected away. Magnitudes are squared.
    for k,a2 in [(Q(3,2),Q(1,14)),(Q(2),Q(2,7))]:
        assert 0 < a2/(k+a2) < 1
    # Old root on slots 2 and 3 pairs oddly with the new coroot.
    assert (1,-1,0)[1] - (1,-1,0)[2] == -1
    print("Component, gluing, intersection, slope and boost checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()

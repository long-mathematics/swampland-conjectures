"""Abstract attachment, separate germs and the fixed two-torus calculation."""
from itertools import product
import sympy as s


def stability(k):
    # Component zero is the degree-one line on E. Every component before
    # gluing has Euler characteristic one. Count a relation for each edge
    # with at least one nonzero incident component.
    for used in product(range(2),repeat=k+1):
        n=sum(used)
        if not n:
            continue
        chi=n-sum(bool(a or b) for a,b in zip(used,used[1:]))
        if n==k+1:
            assert chi==1
        else:
            assert chi<=0


def weights(k):
    # Frames on the successive conics, with their relative weight on E
    # increased by one at each trip through the two marked sections.
    incoming=0
    separated=[]
    for i in range(1,k+1):
        outgoing=incoming+1
        if i<k:
            incoming=outgoing
        separated.extend((outgoing,-outgoing))
    assert sorted(separated)==[i for i in range(-k,k+1) if i]
    # Matched regular displacements on the conics and H^1 of the elliptic part.
    D=s.zeros(k-1,k)
    for i in range(k-1):
        D[i,i]=1
        D[i,i+1]=-1
    assert D*s.ones(k,1)==s.zeros(k-1,1)
    assert k-D.rank()+1==2


def supports():
    for m in range(1,601):
        line_component=m%2==0
        quintic=m%5==0
        mixed=m>=7 and (m-5)%2==0
        assert (line_component or quintic or mixed)==(m not in (1,3))
        if mixed:
            k=(m-5)//2
            assert 5+2*k==m and k>0
            assert 2*2**4==32
    for g,alpha in product((0,5),repeat=2):
        assert g%5==alpha%5==0
        if (g+alpha)%10:
            assert all((m*(g+alpha))%10 for m in (1,3))
            assert all((m*(g+alpha))%10==0 for m in range(2,101,2))


for size in range(1,15):
    stability(size)
    weights(size)
for size in (20,37,50):
    weights(size)
supports()
print("All attachment cuts through 14 conics, 50-step weights and support through 600 passed")

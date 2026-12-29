"""Finite parts of the five-dimensional parameter obstruction; the transfer is proved in the note."""
from itertools import combinations, product
from collections import Counter
from frame import sy, rho, m, C, integral
from missing_label import I, N, null, rank5, matrix, D, cl

pi=sy.Matrix.vstack(rho.T*C,m.T*C)
reading=pi*N[:4,:]/5
assert integral(reading)
rank_count=Counter()
for a in product(I,repeat=3):
    if next((t for t in a if t),0)!=1:
        continue
    H=null(matrix(a))
    rank_count[8-H.cols]+=1
    test=reading*H
    if H.cols==2:
        assert rank5(test)==1 and not any((test[0,:]-2*test[1,:])%5)
    if H.cols==4:
        assert a==(1,4,2) and rank5(test)==2
assert rank_count=={8:25,6:5,4:1}

# A screened NS total residue still allows the four-label winding equations locally.
H=null(matrix((1,4,2)))
s=next(H*sy.Matrix(a) for a in product(I,repeat=4)
       if tuple(reading*H*sy.Matrix(a)%5)==(0,1))
assert not any(cl*s%5)
for i,e in product(I,repeat=2):
    L=sum(((i-e)*(j-e)*D[i,j] for j in I),sy.zeros(8))
    assert not any(L*s%5)
print("31 row directions and one nontrivial admissible NS residue with local four-label windings passed.")

q=sy.Matrix([[(i-e)*(i+1-e)%5 for e in I] for i in I])
assert rank5(q)==3
for i,e in product(I,repeat=2):
    assert q[i,e]==q[(i+1)%5,(e+1)%5]
    assert (q[i,e]==0)==(e in (i,(i+1)%5))
assert not any(sy.ones(1,5)*q%5)
def coeff(a):
    return int(sum(a)%5==0)-int(sum(a)%5==1)
faces=Counter()
summands=Counter()
for a in product(I,repeat=5):
    c0=coeff(a)
    summands[c0]+=1
    assert coeff(a[1:]+a[:1])==coeff(tuple((j+1)%5 for j in a))==c0
    for h in I:
        faces[h,a[:h]+a[h+1:]]+=(-1)**h*c0
assert len(faces)==5**5 and not any(faces.values())
assert summands=={1:625,-1:625,0:1875}
assert all(coeff((i,)*5)==1 for i in I)
assert 1*2%5!=0
print("Fermat link: 1,250 nonzero pieces, 3,125 side-face sums and normal Euler coefficient passed.")

proper=[frozenset(J) for size in range(1,5) for J in combinations(I,size)]
def shift(J):
    return frozenset((j+1)%5 for j in J)
assert len(proper)==30 and all(shift(J)!=J for J in proper)
# Cyclic norm and difference on a free orbit, integrally.
T=sy.eye(5)[:,[1,2,3,4,0]]
assert sum((T**i for i in I),sy.zeros(5))==sy.ones(5,5)
for i in range(1,5):
    e=sy.eye(5)
    assert (sy.eye(5)-T)*sum((e[:,j] for j in range(i)),sy.zeros(5,1))==e[:,0]-e[:,i]
print("Proper subset orbits and integral norm identities passed.")

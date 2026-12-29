"""A screened line family with the required initial tuple and conjugacy classes."""

from frame import sy, affine, g, trans, w, integral
from missing_label import B, D, b, rank5

I=range(5)
H=affine(trans(b),(-w/5).col_join(sy.zeros(8,1)))
X=[g**i*H*g**(-i) for i in I]
id17=sy.eye(17)
def eq(U,V):
    return U[:,:16]==V[:,:16] and integral(U-V)

def word(L):
    Y=id17
    for i in L:
        Y=Y*X[i]
    return Y

def central(v):
    return affine(sy.eye(16),sy.zeros(8,1).col_join(v/5))

V=[-B[i]*w for i in I]
W=sy.Matrix.hstack(*(V[i]-V[0] for i in I))
assert eq(word(I),id17)
assert rank5(W)==3
for i in I:
    Q=sy.Matrix.hstack(*(V[i]-V[j] for j in I if i!=j))
    assert rank5(Q)==3 and not any(Q*sy.ones(4,1)%5)
    for j in I:
        assert not any((V[i]-V[j]+D[i,j]*w)%5)
        assert eq(X[i]*X[j],central(V[i]-V[j])*X[j]*X[i])

T={frozenset():id17,frozenset(I):id17}
for L in [(0,),(0,1),(0,2),(0,1,2),(0,1,3),(0,1,2,3)]:
    for a in I:
        K=tuple((i+a)%5 for i in L)
        assert frozenset(K) not in T
        T[frozenset(K)]=word(K)
assert len(T)==32
for J in T:
    assert eq(g*T[J],T[frozenset((i+1)%5 for i in J)]*g)
Ti={J:Y.inv() for J,Y in T.items()}

def loop(L,J):
    return Ti[frozenset(L)]*T[frozenset(L)|frozenset(J)]

for i in I:
    assert eq(loop(range(i),[i]),X[i])
count=0
for J in T:
    if not 0<len(J)<5:
        continue
    Y=word(sorted(J))
    for L in T:
        if L&J:
            continue
        U=loop(L,J)
        v=5*(U-Y)[8:16,16]
        assert integral(v) and eq(U,central(v)*Y) and rank5(W.row_join(v))==3
        count+=1
assert count==3**5-2**5-1
print("Screened exterior, cyclic transitions and all",count,"proper cluster tests passed.")

def mer(L,i):
    return loop(L[:L.index(i)],[i])
A=(0,1,3,2,4)
A1=(0,3,1,2,4)
for i in (0,2,4):
    assert eq(mer(A,i),mer(A1,i))
assert eq(mer(A,1),X[1]) and eq(mer(A,3),X[3])
assert eq(mer(A1,3),central(V[3]-V[0])*X[3])
assert rank5((V[3]-V[0]).row_join(V[3]-V[1]))==2
assert eq(mer(A1,3)*mer(A1,1),X[1]*X[3])
print("Obstruction to simultaneous transport at the 01324/03124 wall passed.")

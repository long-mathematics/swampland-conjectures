"""Integral reconstruction of the sharp SO/Sp rank case, KVX (4.9)."""
from fractions import Fraction as Q
from energy import graph

t=graph("E8")
b=t.square+[4]
m=t.weight+[0]
n=[176,80,112,64,144,128,96,80,48,32]  # defining dimensions
types=["SO" if d==4 else "Sp" for d in b]
N=len(b)
A=[[0]*N for _ in b]
for i in range(N):
    A[i][i]=-b[i]
    if i<N-1:
        for j in t.adj[i]:
            A[i][j]=1
A[8][9]=A[9][8]=1
assert all(A[i][j]==A[j][i] for i in range(N) for j in range(N))


def times(v):
    return [sum(x*y for x,y in zip(row,v,strict=True)) for row in A]


def dot(x,y):
    return sum(a*b for a,b in zip(x,times(y),strict=True))


def inverse():
    # Integral inverse proves unimodularity.
    matrix=[[Q(x) for x in row]+[Q(i==j) for j in range(N)] for i,row in enumerate(A)]
    for j in range(N):
        t=next(i for i in range(j,N) if matrix[i][j])
        matrix[j],matrix[t]=matrix[t],matrix[j]
        pivot=matrix[j][j]
        matrix[j]=[v/pivot for v in matrix[j]]
        for i in range(N):
            if i!=j:
                z=matrix[i][j]
                matrix[i]=[x-z*y for x,y in zip(matrix[i],matrix[j])]
    inv=[u[N:] for u in matrix]
    assert all(a.denominator==1 for row in inv for a in row)
    for i,row in enumerate(inv):
        assert times(row)==[int(i==j) for j in range(N)]
    return inv


inv=inverse()
assert times(m)==[0]*9+[1]
assert dot(m,m)==0
x=[z//(2 if s=="SO" else 1) for s,z in zip(types,n)]
g=[q//8 for q in x]
assert x==[8*i for i in g]
assert times(g)==[2-d for d in b]  # characteristic
assert dot(g,m)==2 and dot(g,g)==0
# The support has corank one and negative semidefinite Gram after
# reversing the weighted Laplacian. The extra row pairs to 1 with f.
J=[sum(row) for row in inv]
assert times(J)==[1]*N
J=[c+(abs(dot(J,J))+1)*d for c,d in zip(J,m)]
assert dot(J,J)>0 and min(times(J))>0 and dot(J,m)>0

V=rank=H=0
for i,d in enumerate(n):
    sp=types[i]=="Sp"
    slots=d+8 if sp else d-8
    assert 2*slots==sum(n[j] for j in range(N) if A[i][j]==1)
    V+=d*(d+(1 if sp else -1))//2
    rank+=d//2
    for j in range(i):
        if A[i][j]==1:
            assert types[j]!=types[i] and d*n[j]%2==0
            H+=d*n[j]//2
assert rank==480 and N-1+rank==489 and H==V
assert 273-29*(N-1)+V-H==12
assert n[-1]//2==16<=20
# All vertical solutions differ from x by c*m. The external factor
# must have at least one slot for each pair of Sp dimensions at site 8.
assert x[8]==2*(n[-1]-8) and m[8]==1
print("T=9 rank=480, Hch=V=",V,"neutral=12, horizontal current=16.")

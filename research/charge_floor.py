"""Exclude Q < 9 for seven or more terms, as in referee-f06.md."""
from collections import Counter
from itertools import combinations, product

V = [a for a in product(range(3), repeat=6) if sum(a)==4]
C = ((0,), (0,1), (0,2,3))
H = [0]*90
for b in product(range(3), repeat=6):
    if sum(b)>=4:
        continue
    d = [sum(C[x][x]-C[x][y] for x,y in zip(a,b))
         if all(x>=y for x,y in zip(a,b)) else -1 for a in V]
    D = max(d)
    assert D>0
    H = [2*v+(t==D) for v,t in zip(H,d)]

table, words = {}, []
for k in (3,4):
    for s in combinations(range(90), k):
        h = 0
        for j in s:
            h ^= H[j]
        if h in table:
            for t in table[h]:
                if t[-1]<s[0]:
                    words.append(t+s)
            table[h].append(s)
        else:
            table[h] = [s]
del table
# 4+4 and 3+4 find all weights eight and seven.
# 3+3 finds all weight six words.
assert Counter(map(len,words))=={8:75}
root = ((1,0),(0,1),(-1,0),(0,-1))
def z(a,n,r):
    h = a.count(1)//2
    x,y = root[(r+sum(p*q for p,q in zip(a,n)))%4]
    return ((x,y),(x-y,x+y),(-2*y,2*x))[h]
for s in words:
    U = [(0,)+u for u in product(range(4),repeat=7)]
    for n in product(range(3),repeat=6):
        M = [[z(V[j],n,r) for r in range(4)] for j in s]
        U = [u for u in U if all(sum(v)%8==0 for v in
             zip(*(row[r] for row,r in zip(M,u))))]
        if not U:
            break
    assert not U
print('All 75 candidates excluded.')

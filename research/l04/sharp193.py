"""Known extremal graph, reconstructed over the integers from its chain.
Compare N15 #1676 (Hamada–Jeon–Kim), linked in sections.md.
"""
from collections import Counter
from fractions import Fraction as Q

link = [1,2,2,3,1,5,1,3,2,2,1]
b = (link+[12])*15 + link
n = len(b)
branches = {11:n, n-12:n+1}
b += [1,1]
k = len(b)
T = k
assert k == 193
adj = [[] for i in range(k)]
for i,j in [(i,i+1) for i in range(n-1)] + list(branches.items()):
    adj[i].append(j)
    adj[j].append(i)

# The null generator is sum(m_i C_i). The two branch leaves have
# multiplicity equal to their parents' and square -1.
m = [1]
for i in range(n-1):
    m.append((b[i] - (i in branches))*m[i] - (m[i-1] if i else 0))
m.extend([m[i] for i in branches])
assert len(m)==k and min(m)==1 and m[0]==m[n-1]==1
assert all(b[i]*m[i]==sum(m[j] for j in adj[i]) for i in range(k))
assert sum(Q(1,m[i]*m[i+1]) for i in range(n-1)) == 24
assert sum(m[i]*(2-b[i]) for i in range(k))==2

# Basis: S (square -12, meets only C_0 once), then all k vertices.
# Solve for a vector with prescribed pairing s on S and p_i on C_i.
def solve(s,p):
    c = sum(t*r for t,r in zip(m,p))
    x = [s + 12*c]
    for i in range(n-1):
        left = x[i-1] if i else c
        leaf = x[i] - p[branches[i]] if i in branches else 0
        x.append(p[i]+b[i]*x[i]-left-leaf)
    x.extend([x[i]-p[j] for i,j in branches.items()])
    assert x[0]-12*c == s
    for i in range(k):
        assert (c if i==0 else 0)+sum(x[j] for j in adj[i])-b[i]*x[i] == p[i]
    return [c]+x


def dot(v,w):
    assert len(v)==len(w)==k+1
    return sum(a*z for a,z in zip(v,w))


# Every dual basis vector is integral. The vertical Gram is negative
# semidefinite of corank one and S pairs to 1 with the radical generator.
for i in range(k+1):
    solve(int(i==0),[int(j+1==i) for j in range(k)])
p2 = [0]+[int(i==n-1) for i in range(k)]
s2 = solve(p2[0],p2[1:])
p0 = [-10]+[2-d for d in b]
g = solve(p0[0],p0[1:])
assert dot(s2,p2)==-12
assert dot(g,p0)==9-T and dot(g,p2)==-10
assert all((a-d)%2==0 for a,d in zip(p0,[-12]+[-v for v in b]))
# A common positive timelike functional, with all the vertical tensions 1.
jpair = [1]+[1]*k
j = solve(jpair[0],jpair[1:])
extra = 1+abs(dot(j,jpair))+abs(dot(j,p2))
j = [x+extra*y for x,y in zip(j,[0]+m)]
jpair[0] += extra
assert dot(j,jpair)>0 and dot(j,p2)>0 and min(jpair)>0

# The square -2 vertices next to -3 are A, the others are M.
a = {i for i in range(k) if b[i]==2 and any(b[j]==3 for j in adj[i])}
for i,d in enumerate(b):
    if d==3:
        assert sum(j in a for j in adj[i])==1
    if i in a:
        assert [b[j] for j in adj[i]].count(3)==1
    if d in (5,12):
        assert all(b[j]==1 for j in adj[i])
    if d==1:
        cost = sum(10 if j in a else {2:0,3:28,5:52,12:80}[b[j]] for j in adj[i])
        cost += 80*(i in (0,n-1))
        assert cost<=80
assert Counter(b)==Counter({12:15,5:16,3:32,2:64,1:66})
assert len(a)==32 and 2*80<=200
Y = 17*248 + 16*52 + 32*9
assert 273-29*T+Y==12
rank=8*(b.count(12)+2)+4*b.count(5)+2*b.count(3)+len(a)
assert rank==296 and rank+T==489
print("Integral T=193 example, rank 296, separation 24, anomaly slack 12.")

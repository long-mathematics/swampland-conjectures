"""Five-cycle braid with zero pair winding after five turns and its screened link."""
from itertools import combinations, permutations
from functools import reduce
import operator
from frame import sy, g, R, x, m, w, Z, ev, trans, affine, cliff, integral
from missing_label import b
from total_clutch import graph, D

I=range(5)
# Words are signed 1-based indices. Substitution acts in traversal order on tuples.
def inv(t):
    return [-v for v in reversed(t)]
def subst(t,X):
    out=[]
    for v in t:
        s=X[abs(v)-1]
        for a in (s if v>0 else inv(s)):
            if out and out[-1]==-a:
                out.pop()
            else:
                out.append(a)
    return out
def step(X,i):
    j=abs(i)-1
    a,c=X[j:j+2]
    pair=[c,inv(c)+a+c] if i>0 else [a+c+inv(a),a]
    return X[:j]+pair+X[j+2:]
def words(B):
    return reduce(step,B,[[i+1] for i in I])
def collect(t):
    # increasing generators first, then powers of [y_i,y_j] for i>j
    n=[0]*5
    q=[0]*10
    for v in t:
        i=abs(v)-1
        sign=1 if v>0 else -1
        for j in range(i+1,5):
            q[j*(j-1)//2+i]+=sign*n[j]
        n[i]+=sign
    return n,q
def wind(B):
    labels=list(I)
    count={p:0 for p in combinations(I,2)}
    for i in B:
        j=abs(i)-1
        count[tuple(sorted(labels[j:j+2]))]+=1 if i>0 else -1
        labels[j],labels[j+1]=labels[j+1],labels[j]
    return labels,set(count.values())

cyc=[1,2,3,4]
braid=[-1,-1,2,-1,-1,-2]+cyc
assert wind(cyc*5)==(list(I),{2})
assert wind(braid*5)==(list(I),{0})
assert wind(braid)[0]==[1,2,3,4,0]
actions=words(braid)
assert subst([1,2,3,4,5],actions)==[1,2,3,4,5]
X=[]
for i in I:
    u=list(range(max(0,i-2)+1,i+1))
    X.append(inv(u)+[i+1]+u)
cy=[[2],[3],[4],[5],[1]]
for i in I:
    assert collect(subst(actions[i],X))==collect(subst(X[i],cy))
p=subst([1,2,3,4,5],X)
assert collect(p)==collect(subst(p,cy))
assert collect(p)==([1]*5,[int(i-j<=2) for i in I for j in range(i)])
assert collect(p)!=collect([1,2,3,4,5])
print("Artin action, two fifth powers, and class-two cyclic basis passed.")

def prod(xs):
    return reduce(operator.mul,xs,sy.eye(17))
def equals(U,V):
    return U[:,:16]==V[:,:16] and integral(U-V)
def evaluate(t,Y):
    return prod(Y[v-1] if v>0 else Y[-1-v].inv() for v in t)
H=affine(trans(b),(-x/5).col_join(sy.zeros(8,1)))
Y=[g**j*H*g**(-j) for j in I]
M=[evaluate(t,Y) for t in X]
id17=sy.eye(17)
assert not equals(prod(Y),id17)
assert equals(prod(Y),affine(sy.eye(16),graph(-m)+
              sy.zeros(8,1).col_join(ev(cliff(w-x)*Z*b).T)))
assert tuple(-D*m%5)==(2,4)
assert not equals(prod([a*a for a in M]),id17)
for r in range(1,7):
    Mr=[evaluate(t,[a**r for a in Y]) for t in X]
    assert equals(prod(Mr),id17)
    for i in I:
        assert equals(g*Mr[i]*g.inv(),evaluate(actions[i],Mr))
assert sum((R**j*(-x/5) for j in I),sy.zeros(8,1))==-x
print("Screening through rank six, total NS lift and two geometric controls passed.")

# Test the cyclic sign convention on all 120 chambers and every adjacent wall.
def eps(i,j):
    return 1 if (j-i)%5 in (1,2) else -1
for i,j in combinations(I,2):
    assert eps(i,j)==-eps(j,i)==eps((i+1)%5,(j+1)%5)
for order in permutations(I):
    for r in range(4):
        a,c=order[r:r+2]
        x0=[order.index(j) for j in I]
        x0[a]=x0[c]
        f={e:reduce(operator.mul,((x0[i]-x0[j])**2 for i,j in combinations(I,2)
                                  if (i,j)!=e),1) for e in combinations(I,2)}
        y0=[sum(eps(i,j)*f[tuple(sorted((i,j)))] for j in I if i!=j) for i in I]
        assert eps(a,c)*(y0[a]-y0[c])>0
print("All cyclic ray choices and all adjacent walls passed.")

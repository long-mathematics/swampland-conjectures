"""Enumerate in the five-coordinate model, without lattice libraries."""
from itertools import product
from collections import Counter

rho=(2,-2,0,4,-4)
m=(1,1,0,-1,-1)
unit=(4,-1,-1,-1,-1) # 5 times first fundamental weight
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def plus(a,b,i=1):return tuple(x+i*y for x,y in zip(a,b))
def mul(a,i):return tuple(x*i for x in a)
def norm(a):return dot(a,a)
def norm5(a):
    assert norm(a)%10==0
    return (norm(a)//10)%5
def sigma(a):
    return tuple(a[next(k for k in range(5) if (rho[j]-rho[k])%5==1)] for j in range(5))
def E(a): # a = five times a charge
    return any(len({z%5 for z in plus(a,rho,i)})==1 for i in range(5))
def Gamma(a):return dot(rho,a)%5==0
def Astar(a):return len({z%5 for z in a})==1
def A(a):return not any(z%5 for z in a)
def Estar(a):return A(a) and dot(rho,a)%25==0
def key(a):return tuple(x%5 for x in a[:4])+(dot(rho,a)%25,)
zero=(0,)*5
base=(1,0,-1,0,0)
vec={}
for c in product(range(5),repeat=4):
    t=c+(-sum(c),)
    if Gamma(t):
        for j in range(5):
            a=plus(t,base,5*j)
            vec[key(a)]=a
assert len(vec)==625
flag=(Gamma,E,Astar,A,Estar)
for k,f in enumerate(flag):
    V={key(a) for a in vec.values() if f(a)}
    assert len(V)==5**(4-k)
    assert V=={key(sigma(a)) for a in vec.values() if f(a)}
    if k:
        assert V=={key(plus(sigma(a),a,-1)) for a in vec.values() if flag[k-1](a)}
print('Sizes in Gamma / 5 Gamma:',[sum(f(a) for a in vec.values()) for f in flag])
assert Gamma(m) and not E(m) and Astar(unit) and not A(unit)
assert all(norm5(mul(unit,r)) in (2,3) for r in (1,2,3,4))
V=[v for v in vec.values() if E(v)]
counts=Counter(norm5(v) for v in V)
assert counts=={0:25,1:20,2:30,3:30,4:20}
print('Norm counts on E / 5 Gamma:',sorted(counts.items()))
def line(v):return frozenset(key(mul(v,k)) for k in range(5))
lines={line(v):v for v in V if key(v)!=zero}
allowed={l:v for l,v in lines.items() if norm5(v) in (0,1,4)}
assert len(lines)==31 and len(allowed)==16
fixed=[l for l,v in allowed.items() if key(sigma(v)) in l]
assert fixed==[frozenset(key(v) for v in V if A(v))]
def plane(v):return frozenset(key(w) for w in V if dot(w,v)%25==0)
planes={plane(v) for v in lines.values()}
assert len(planes)==31 and all(len(D)==25 for D in planes)
missed=Counter(sum(norm5(vec[k]) in (2,3) for k in D) for D in planes)
assert 0 not in missed
print('Passing lines:',len(allowed),'invariant:',len(fixed),'plane failures:',sorted(missed.items()))

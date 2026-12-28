"""External fifth-turn cones. Direct enumeration before any claimed RR completion."""
from collections import Counter
from itertools import product

rho=(2,-2,0,4,-4)
def complete(v):
    return tuple(v)+(-sum(v),)
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))
def B(k):
    return (k%5)*(-k%5)
def energy(k,l):
    spins=[(3*l+a*k+2*b*k)%5 for a,b in product((1,-1),repeat=2)]
    bos=B(l)+B(2*k)+B(4*k)
    return (bos-sum(map(B,spins))),spins

for k,l in product(range(5),repeat=2):
    a,spins=energy(k,l)
    if k and l:
        assert a==0 and spins.count(0)==1
    elif k:
        assert a==-10 and sorted(spins)==[1,2,3,4]
    else:
        assert a==[0,-20,-10,-10,-20][l]
print('All 25 zero-point energies checked in units of 1/50')

# Columns form a basis of 5E in the first four ambient coordinates.
def elem(v):
    a,b,c,d=v
    return complete((5*a+3*c+3*d,5*b+4*c+2*d,c,d))
def coset(u):
    # u/5 in A*+s rho/5
    s,= [i for i in range(5) if len({(a-i*b)%5 for a,b in zip(u,rho)})==1]
    return s
def classify(u):
    s=coset(u)
    assert dot(u,u)%10==0
    n=dot(u,u)//10%5
    if s:
        return 'shift',n
    if any(a%5 for a in u):
        return 'weight',n
    return ('period' if dot(u,rho)%25==0 else 'root'),n

# In a negative common level the left torus momentum has to vanish.
# Enumerate all possible 5r in the shifted A coset of norm squared below 20.
short={}
for v in product(range(-4,5),repeat=4):
    v=complete(v)
    if dot(v,v)<20:
        short.setdefault(tuple(a%5 for a in v),[]).append(v)
def direct(u):
    neg=[]
    for l in range(1,5):
        z=energy(0,l)[0]
        a=tuple(l*b for b in u)
        for r in short.get(tuple(b%5 for b in a),[]):
            p=tuple(c-b for b,c in zip(a,r)) # 5 times unshifted right momentum
            if dot(rho,p)%25: # g projection
                continue
            # Only the external 1/5 modes can cost less than the 2/5 deficit.
            for i,j in product(range(2 if z==-20 else 1),repeat=2):
                if z+10*i==z+dot(r,r)+10*j<0:
                    neg.append((l,z+10*i))
    return tuple(neg)

counts=Counter()
for v in product(range(5),repeat=4):
    u=elem(v)
    cls,n=classify(u)
    hits=direct(u)
    assert bool(hits)==(cls=='period' or n==1)
    if n==1:
        assert hits==((1,-10),(4,-10))
    counts[cls,n,bool(hits)]+=1
    # Internal quotient, no external plane. Determine projected RR grounds.
    for l in range(1,5):
        s=coset(u)
        k=(-l*s)%5
        # Left twisted ground has one doublet at excitation 1/5.
        # For k=0 count left spinor eigenphases at zero momentum.
        left=2 if k else 2*sum((dot(rho,u)*l-5*z)%25==0 for z in range(1,5))
        h_pass=(dot(u,u)*l)%50==0
        assert (left if h_pass else 0)==(2 if n==0 and cls!='period' else 0)
print('Class, norm residue, tachyon, count')
for c,n in sorted(counts.items()):
    print(*c,n)
assert sum(counts.values())==625 and sum(c for (_,_,b),c in counts.items() if not b)==520

# Four successive cyclic permutations suffice as separate magnetic readings.
a=(-3,3,0,4,-4)
orbit=[a]
for _ in range(4):
    orbit.append(tuple(orbit[-1][next(j for j in range(5) if (r-rho[j])%5==1)] for r in rho))
assert all(classify(v)==('shift',0) and not direct(v) for v in orbit)
def coords(u):
    a,b,c,d,_=u
    assert (a-3*c-3*d)%5==(b-4*c-2*d)%5==0
    return ((a-3*c-3*d)//5,(b-4*c-2*d)//5,c,d)
four=list(map(coords,orbit[:4]))
assert len({tuple(sum(x*y for x,y in zip(col,r))%5 for col in zip(*four))
            for r in product(range(5),repeat=4)})==625
print('Four independent readings modulo 5E',four)

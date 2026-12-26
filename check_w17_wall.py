"""W24 two-wall calculation. Run with standard Python 3, assertions on."""
from itertools import combinations, product
from collections import Counter
assert __debug__
F = range(3)
S = (
    (2,2,-2,2,2,0,2,2, 5,0,2,0,-3,-2,2,-2),
    (-2,2,0,0,0,0,2,0, -2,2,2,0,2,-2,2,0),
    (0,0,2,0,0,2,0,2, -2,0,0,2,-2,2,2,-2),
)
def dot(x, y):
    return sum(a*b for a,b in zip(x,y))
def lift(f, w):
    i,j,_ = f
    return tuple(a+i*b+j*c for a,b,c in list(zip(*S))[8*w:8*w+8])
# Doubled roots
roots = [tuple(s if k==i else t if k==j else 0 for k in range(8))
         for i,j in combinations(range(8),2) for s,t in product([-2,2],repeat=2)]
roots += [r for r in product((-1,1),repeat=8) if sum(r)%4==0]
assert len(set(roots)) == 240
def components(v):
    pending = {r for r in roots if dot(v,r)%6==0}
    out = []
    while pending:
        seen = {pending.pop()}
        while True:
            new = {r for r in pending if any(dot(r,s) for s in seen)}
            if not new:
                break
            seen |= new
            pending -= new
        out.append(len(seen))
    return tuple(sorted(out))
def coeff(f,w):
    v = lift(f,w)
    assert sum(v)%2==0
    return (dot(v,v)//2 - 3*pow(4,-1,3))%3
def balance(f):
    return 1-f[0]
points = list(product(F,repeat=3))
count = Counter()
for f in points:
    t = f[0]-1
    for w in [0,1]:
        h = coeff(f,w)
        assert h == ((1-2*w)*t)%3
        assert components(lift(f,w)) == [(6,72),(72,),(84,)][h]
    for a,b in product(F, repeat=2):
        q = a-b
        # KLP matrix for one fivebrane, includes the cross term.
        anomaly = (a*coeff(f,0)+b*coeff(f,1)+2*(a*a+b*b-2*a*b))%3
        assert (anomaly+2*t*t-2*(q+t)**2)%3 == 0
        if (q+t)%3==0:
            count[anomaly]+=1
            assert anomaly == int(t!=0)
            # Contradiction test for the diagonal-only pairing.
            if a==b==1:
                assert (a*coeff(f,0)+b*coeff(f,1)+2*(a*a+b*b))%3 != 0
        for u,v in product(F,repeat=2):
            # Mixed coefficients of y times an external two-class.
            assert (a*u+b*v-b*(u+v)+t*u-(q+t)*u)%3 == 0
assert count == {1:54,0:27}
print('27 sites, 54 wall holonomies, 243 local pairs, 2187 mixed tests')
def fibres():
    for v in product(F,repeat=3):
        if not any(v[1:]) or next(x for x in v if x)!=1:
            continue
        for r in F:
            yield [f for f in points if dot(v,f)%3==r]
def mixed(sites, alloc, w):
    return tuple(sum(ab[w]*lift(f,w)[j] for f,ab in zip(sites,alloc))%3
                 for j in range(8))
def summed(sites, alloc, w):
    return sum(ab[w] for ab in alloc)
total = 0
for fibre in fibres():
    sites = [f for f in fibre if balance(f)]
    assert len(sites)==6 and sum(map(balance,sites))==0
    good = Counter()
    for bits in product([0,1],repeat=6):
        ab = [(balance(f)*(1-b),-balance(f)*b) for f,b in zip(sites,bits)]
        k = summed(sites,ab,0)
        assert k == summed(sites,ab,1)
        ok = not any(mixed(sites,ab,0)+mixed(sites,ab,1))
        assert ok == (len(set(bits[:3]))==len(set(bits[3:]))==1)
        if ok:
            good[k]+=1
        assert all(min(x)>=0 for x in ab) == (k==3)
        total+=1
    assert good == {-3:1,0:2,3:1}
assert total == 2304
print('36 balanced planes x 64 assignments: mixed test passes 4 per plane')
print('K=-3,0,0,3. Unique nonnegative minimum K=3')

#!/usr/bin/env python3
"""Exploratory (not exhaustive) sampling of order-three gauge shift residues.
Requires NumPy. Retains ground-state-only twisted spectra only; verifies
trace sign and full factorized cubic tensor for candidates. A residue
candidate is not a new certified orbifold until strong representative,
projection, and inequivalence checks are completed. Seed and sample
space are fixed for reproducibility.
"""
import numpy as np, itertools as it
from collections import defaultdict, Counter
import time
def gen_vecs(bound,par):
    def rec(seq,s,sm):
        if len(seq)==8:
            if sm%4==0: yield tuple(seq),s
            return
        for x in range(-7,8):
            if x%2 != par or s+x*x>bound: continue
            yield from rec(seq+[x],s+x*x,sm+x)
    yield from rec([],0,0)
def key(x):return tuple(int(a)%3 for a in x)
db=defaultdict(lambda:defaultdict(list)); roots=[]
for par in (0,1):
    for v,s in gen_vecs(48,par):
        db[key(v)][s].append(v)
        if s==8: roots.append(v)
assert len(roots)==240
root=np.array([list(r)+[0]*8 for r in roots]+[[0]*8+list(r) for r in roots],dtype=np.int64)
print('db',len(db),sum(len(l) for d in db.values() for l in d.values()),flush=True)
cache={}
def tw(v):
    k=key(v)
    if k not in cache:
        a,b=db[k[:8]],db[k[8:]]
        arr=[x+y for s in a for t in b if s+t in [24,48] for x in a[s] for y in b[t]]
        cache[k]=np.array(arr,dtype=np.int64).reshape(-1,16)
    return cache[k]
def sample(rng,k):
    vv=[]
    while len(vv)<k:
        v=rng.integers(0,3,16)
        if v@v%3 or any(v@u%3 for u in vv):continue
        if any(np.array_equal(v,sum((int(i)*x for i,x in zip(j,vv)),np.zeros(16,dtype=int))%3) for j in it.product(range(3),repeat=len(vv))):continue
        vv.append(v)
    return np.array(vv)
def spectrum(vv):
    pro=(root@vv.T)%3
    g=root[np.all(pro==0,axis=1)]
    u=root[(pro[:,0]==1)&np.all(pro[:,1:]==0,axis=1)]*3
    t=[tw((vv[0]+np.array(n)@vv[1:])%3) for n in it.product(range(3),repeat=len(vv)-1)] if len(vv)>1 else [tw(vv[0])]
    m=np.unique(np.concatenate([u]+t),axis=0)
    return g,m,u,t

rng=np.random.default_rng(20261220)
start=time.time()
found=[]; freq=Counter(); counts=Counter()
for i in range(2500):
    k=3 if i%2==0 else 4
    vv=sample(rng,k)
    g,m,u,t=spectrum(vv)
    # fixed points: 3^(4-k) copies of every Wilson-line label; ground-state
    # weights norm 48, oscillator weights norm 24 are triply degenerate.
    tcopy=3**(4-k)
    if any(np.any(np.sum(tt*tt,axis=1)!=48) for tt in t): 
        counts['oscillator_sector_skipped']+=1; continue
    W=np.concatenate([np.tile(u,(3,1))]+[np.tile(tt,(tcopy,1)) for tt in t],axis=0)
    T=W.sum(axis=0)
    counts['ground_state_only']+=1
    if not np.any(T):continue
    counts['anomalous']+=1
    q=W@T
    if np.min(q,initial=0)<0:continue
    counts['one_sided']+=1
    # validate full cubic tensor (T is 6p normalization)
    cube=np.einsum('wi,wj,wk->ijk',W,W,W)
    I=np.eye(16,dtype=np.int64)
    expected=3*(I[:,:,None]*T[None,None,:]+I[:,None,:]*T[None,:,None]+I[None,:,:]*T[:,None,None])
    if not np.array_equal(cube,expected):
        counts['anomaly_failed']+=1;continue
    freq[(k,len(g),len(W),tuple(sorted(Counter(q//int(np.gcd.reduce(q))).items())))]+=1
    if len(found)<12:
        found.append((i,vv.tolist(),len(g),len(W),T.tolist(),[int(x) for x in sorted(set(q))]))
        print('CANDIDATE',found[-1],flush=True)
    if i%250==0:print(i,'counts',counts,'time',time.time()-start,flush=True)
print('COUNTS',counts,'FREQUENCIES',freq,flush=True)
print('CANDIDATES',found,flush=True)

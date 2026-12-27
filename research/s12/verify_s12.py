"""Checks for S12: D3-branes at C^3/Z_k with an O7-plane and four D7-branes at z3=0. Exact arithmetic.

Nodes i in Z_k with i ~ -i. Node 0 is USp(N_0), the others SU(N_i), N_i=N_{-i}.
Fields: X^v_i in (N_i, conj N_{i+v}) for v=a,b,c, with X^v_i ~ X^v_{-i-v}; when 2i=-v the field is
antisymmetric (v=a,b) or symmetric (v=c). Flavours q_i in (N_i, F_{i-c/2}), F_m=F_{-m}, sum F_m=8.
"""
from fractions import Fraction as Q
from math import gcd, pi

def solve(M,r):                                                      # exact solution with free variables 0
    M=[[Q(x) for x in row]+[Q(y)] for row,y in zip(M,r)]; n=len(M[0])-1; piv=[]; row=0
    for c in range(n):
        p=next((i for i in range(row,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row]; f=M[row][c]; M[row]=[x/f for x in M[row]]
        for i in range(len(M)):
            if i!=row and M[i][c]!=0: g=M[i][c]; M[i]=[x-g*y for x,y in zip(M[i],M[row])]
        piv.append(c); row+=1
        if row==len(M): break
    if any(all(x==0 for x in m[:-1]) and m[-1]!=0 for m in M): return None
    s=[Q(0)]*n
    for i,c in enumerate(piv): s[c]=M[i][-1]
    return s,len(piv)

def smith(M):                                                        # nonzero invariant factors
    M=[list(r) for r in M]; out=[]; 
    while M and M[0]:
        ent=[(abs(x),i,j) for i,r in enumerate(M) for j,x in enumerate(r) if x]
        if not ent: break
        _,i,j=min(ent); M[0],M[i]=M[i],M[0]
        for r in M: r[0],r[j]=r[j],r[0]
        while True:
            p=M[0][0]; done=True
            for i in range(1,len(M)):
                f=M[i][0]//p; 
                if f: M[i]=[x-f*y for x,y in zip(M[i],M[0])]
                if M[i][0]: M[0],M[i]=M[i],M[0]; done=False; break
            if not done: continue
            for j in range(1,len(M[0])):
                f=M[0][j]//p
                if f:
                    for r in M: r[j]-=f*r[0]
                if M[0][j]:
                    for r in M: r[0],r[j]=r[j],r[0]
                    done=False; break
            if not done: continue
            bad=next((i for i in range(1,len(M)) if any(x%p for x in M[i])),None)
            if bad is None: break
            M[0]=[x+y for x,y in zip(M[0],M[bad])]
        out.append(abs(M[0][0])); M=[r[1:] for r in M[1:]]
    return out

def kernel(M,n):                                                     # integer basis of {x: Mx=0}
    B=[[int(i==j) for j in range(n)] for i in range(n)]
    for row in M:
        v=[sum(a*b for a,b in zip(row,x)) for x in B]
        while sum(1 for x in v if x)>1:
            i=min((j for j in range(len(v)) if v[j]),key=lambda j:abs(v[j]))
            for j in range(len(v)):
                if j!=i and v[j]: f=v[j]//v[i]; B[j]=[x-f*y for x,y in zip(B[j],B[i])]; v[j]-=f*v[i]
        B=[x for x,y in zip(B,v) if y==0]
    return B

class Quiver:
    def __init__(s,k,a,b,F,N2):
        s.k=k; s.v=(a%k,b%k,(-a-b)%k); s.h=pow(2,-1,k); c=s.v[2]; s.F=F; h=s.h
        assert all(gcd(k,x)==1 for x in s.v) and sum(F)==8 and all(F[j]==F[-j%k] for j in range(k))
        # ranks from cubic anomalies
        D=[[0]*k for _ in range(k)]; r=[0]*k
        for i in range(k):
            for v,e in zip(s.v,(-1,-1,1)):
                D[i][(i+v)%k]+=1; D[i][(i-v)%k]-=1
                r[i]-=4*e*(((2*i+v)%k==0)-((2*i-v)%k==0))
            r[i]-=F[(i-c*h)%k]-F[(i+c*h)%k]
        sol,rk=solve(D,r); assert rk==k-1                            # one free parameter: the overall rank
        s.n=[x-sol[0] for x in sol]; assert all(x.denominator==1 for x in s.n) and all(s.n[i]==s.n[-i%k] for i in range(k))
        s.n=[int(x) for x in s.n]; s.N=[N2+x for x in s.n]; assert min(s.N)>0
        s.idx={}
        for t,v in enumerate(s.v):
            for i in range(k):
                j=(-i-v)%k
                if (t,j) in s.idx: s.idx[t,i]=s.idx[t,j]
                else: s.idx[t,i]=len(set(s.idx.values()))
        m=len(set(s.idx.values())); s.q={}
        for j in range(k):
            if F[j]: s.q[(j+c*h)%k]=m; m+=1                          # q at node j+c/2 with F_j flavours
        s.m=m
    def terms(s):                                                    # superpotential monomials
        k,(a,b,c)=s.k,s.v; W=[]
        for i in range(k):
            for p in ((0,1,2),(0,2,1)):
                w=[0]*s.m; j=i
                for t in p: w[s.idx[t,j]]+=1; j=(j+s.v[t])%k
                assert j==i; W.append(w)
        for i in s.q:                                                # q_i  X^c  q_{i'} : node i' = c-i
            w=[0]*s.m; w[s.q[i]]+=1; w[s.q[(c-i)%k]]+=1; w[s.idx[2,(-i)%k]]+=1; W.append(w)
        return W
    def instanton(s):                                                # twice the index of each field at each gauge node
        k=s.k; out=[]
        for i in range(k//2+1):
            w=[0]*s.m; seen=set()
            for t,v in enumerate(s.v):
                for x in range(k):
                    f=s.idx[t,x]
                    if f in seen: continue
                    seen.add(f); e1,e2=x,(-x-v)%k                    # field transforms as fund of e1 and fund of e2
                    if e1==e2:
                        if e1 in (i,-i%k): w[f]+=s.N[i]+(2 if t==2 else -2)
                    else:
                        if e1 in (i,-i%k): w[f]+=s.N[e2]
                        if e2 in (i,-i%k): w[f]+=s.N[e1]
            for x,f in s.q.items():
                if x in (i,-i%k): w[f]+=s.F[(x-s.v[2]*s.h)%k]
            out.append(w)
        return out
    def charges(s):                                                  # U(1) charge at each node of each field
        k=s.k; out=[]
        for i in range(k//2+1):
            w=[0]*s.m
            for (t,x),f in s.idx.items():
                y=(-x-s.v[t])%k
                w[f]=((x==i)-(x==-i%k and i!=0))+((y==i)-(y==-i%k and i!=0)) if i else (x==0)+(y==0)
            for x,f in s.q.items(): w[f]=(x==i)-(x==-i%k and i!=0) if i else int(x==0)
            out.append([int(z) for z in w])
        return out
    def r_symmetry(s):
        """solve W=2 and gaugino anomaly 0; return the solution closest to 2/3 in a least-squares sense"""
        rows=s.terms(); rhs=[Q(0)]*len(rows)                         # unknown y=R-2/3; W: sum y=0
        for i,w in enumerate(s.instanton()):
            T=2*s.N[i] if i else s.N[0]+2                            # twice the dual Coxeter number (USp(N0): N0+2)
            rows.append(w); rhs.append(Q(sum(w),3)-T)                # T + sum w (R-1) = 0
        # minimum-norm solution: y = A^T z, A A^T z = rhs on independent rows
        A=[];b=[]
        for r_,q_ in zip(rows,rhs):
            if A:
                t=solve([list(c) for c in zip(*A)],r_)
                if t: assert sum(x*y for x,y in zip(t[0],b))==q_,'no R-symmetry'; continue
            A.append(r_); b.append(q_)
        z,_=solve([[sum(x*y for x,y in zip(u,v)) for v in A] for u in A],b)
        return [sum(A[i][j]*z[i] for i in range(len(A))) for j in range(s.m)]
    def continuous(s):                                               # rank of the continuous non-R symmetry group
        return s.m-len(hnf(s.terms()+s.instanton()))
    def baryonic(s):
        """symmetries that act trivially on all mesonic operators: invariant factors of gauge invariants mod mesons"""
        k=s.k; rel=s.terms()+s.instanton(); ch=s.charges(); n=len(ch); m=s.m
        def latt(mods):                                              # {x: ch_i.x = 0 mod mods_i}; mods 0 means exactly 0
            nz=[i for i in range(n) if mods[i]]
            M=[ch[i]+[(-mods[i] if j==i else 0) for j in nz] for i in range(n)]
            return [x[:m] for x in kernel(M,m+len(nz))]
        inv=latt([2]+[s.N[i] for i in range(1,n)]); mes=latt([2]+[0]*(n-1))
        # index structure of (inv+rel)/(mes+rel): express mes+rel in a basis of inv+rel
        gens=inv+rel; basis=hnf(gens); sub=[coords(basis,x) for x in mes+rel]
        d=smith(sub); return [x for x in d if x>1],len(basis)-len(d)

def hnf(G):
    G=[list(r) for r in G if any(r)]; out=[]; c=0
    while G:
        nz=[r for r in G if r[c]]
        if not nz: c+=1; continue
        z=[r for r in G if not r[c]]
        while len(nz)>1:
            nz.sort(key=lambda r:abs(r[c])); p=nz[0]; new=[p]
            for r in nz[1:]:
                f=r[c]//p[c]; r=[x-f*y for x,y in zip(r,p)]; (new if r[c] else z).append(r)
            nz=new
        out.append(nz[0]); G=[r for r in z if any(r)]; c+=1
    return out
def coords(B,x):
    x=list(x); out=[]
    for r in B:
        c=next(j for j,y in enumerate(r) if y); assert x[c]%r[c]==0; f=x[c]//r[c]; out.append(f); x=[u-f*v for u,v in zip(x,r)]
    assert not any(x); return out

def main():
    print('  k  weights      flavours          max|n_i|  2N max|R-2/3|  U(1)s  group acting only on baryons')
    for k,a,b,ms in [(3,1,1,'o'),(3,1,1,'u'),(5,1,1,'o'),(5,1,2,'o'),(5,1,2,'u'),(7,1,2,'o'),(7,1,1,'u'),(9,1,1,'o'),(9,1,1,'a'),(11,1,2,'o'),(11,1,2,'a'),(13,1,3,'o')]:
        F=[0]*k
        if ms=='o': F[0]=8; lab='SO(8)'
        elif ms=='u': F[1]=F[-1]=4; lab='U(4)'
        else:
            for m in (1,2,3,4): F[m]=F[-m]=1
            lab='U(1)^4'
        for N2 in ((40,46) if k<9 else (60,)):
            q=Quiver(k,a,b,F,N2); y=q.r_symmetry(); d,fr=q.baryonic()
            print(f'{k:3d}  {(a,b,-a-b)!s:12} {lab:8} N2={N2:3d}  {max(map(abs,q.n)):5d}   {float(max(map(abs,y))*N2):8.3f}       {q.continuous()}      Z_{d[0]}'); assert d==[k] and fr==0 and q.continuous()=={'SO(8)':2,'U(4)':3,'U(1)^4':6}[lab]
    print('\nlargest rank deviation max|n_i| for weights (1,1,-2), SO(8):',end=' ')
    for k in (5,11,21,31,41):
        F=[0]*k; F[0]=8; print(f'k={k}: {max(map(abs,Quiver(k,1,1,F,10**4).n))}',end='; ')
    # gravity against field theory, in units L=1, for USp rank 2N
    print('\n\ncoupling of a Cartan U(1) of the seven-brane group and of the R-symmetry type U(1)s')
    for N,k in ((10**4,3),(10**4,11),(10**6,51)):
        gs=.1; al=1/(8*pi*gs*N*k)**.5                                # L^4 = 4 pi g_s alpha'^2 (2Nk)
        inv_g2=(2*pi*al)**2*2*pi**2/(gs*(2*pi)**7*al**4*k)           # one D7 on S^3/Z_k
        assert abs(inv_g2/(N/(2*pi**2))-1)<1e-12
        CJ_bulk=6/pi**2*inv_g2; CJ_free=4*N*3/(4*pi**4); assert abs(CJ_bulk/CJ_free-1)<1e-12
        invG=pi**3/(2*k)/(8*pi**6*gs**2*al**4); assert abs(pi*invG/8/(k*N*N/2)-1)<1e-12
        M5=(invG/(8*pi))**(1/3); val=M5/inv_g2; assert abs(val/((2*pi**2)**(2/3)*(k/N)**(1/3))-1)<1e-12
    print('1/g^2 = N/(2 pi^2 L), a = k N^2/2, C_J = 3N/pi^4 (gravity = free fields), g^2 M_5 = (2 pi^2)^(2/3) (k/N)^(1/3)')
    print('all checks passed')
main()

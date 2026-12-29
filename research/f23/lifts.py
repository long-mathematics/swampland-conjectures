"""Necessary integral congruences after the period tests. python-flint 0.8.0."""
from itertools import combinations, product
from flint import fmpz_mat
from near import vectors

ZERO=(0,)*6
CHARS=[(0,)+k+((-sum(k))%6,) for k in product(range(6),repeat=4)]
# a + b*zeta, zeta^2 = zeta-1
UNITS=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))


def plus(a,b):
    return tuple((x+y)%6 for x,y in zip(a,b))


def scale(a,n):
    return tuple(n*x%6 for x in a)


def code(a):
    return ''.join(map(str,a))


def alphas(a):
    return [(b,tuple((x+b)%6 for x in a)) for b in range(6) if (-b)%6 not in a]


def canonical(a):
    return min(tuple(sorted((x+i)%6 for x in a)) for i in range(6))


def label(a):
    k=canonical(a)
    s=next(i for i in range(6) if sorted((x+i)%6 for x in k)==sorted(a))
    return code(k),s


def trace(x):
    return 2*x[0]+x[1]


def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,b*c+a*d+b*d


def phase(x,j):
    return mul(x,UNITS[j%6])


def add(v):
    return tuple(sum(t) for t in zip(*v))


def polynomial(k):
    h=[UNITS[0]]+[(0,0)]*5
    for i in k:
        h=[add([h[j],phase(h[j-1],i+3)]) for j in range(6)]
    return h


def line(tag,row):
    # Coordinates for a canonical representative.
    if tag=='000000':
        return [(v,0) for v in vectors[row]]
    if row==12:
        if tag=='000033':return [(v,0) for v in (5,4,1,2)]
        if tag=='001122':return [(13,0),(0,6),(-2,2)]
    if row==13:
        if tag=='000222':return [phase((x,0),i) for i,x in enumerate((2,4,3,1))]
        if tag=='000024':return [(v,0) for v in (21,19,21)]
    return None


def pairings(k,y):
    h=polynomial(k)
    return [add(mul(x,h[j-i]) for i,x in enumerate(y)) for j in range(6)]


def columns(k,row):
    tag,s=label(k)
    if tag in ('002244','001335','001344','001245'):
        h=polynomial(k)
        return [[phase(h[j-i],e) for j in range(6)]
                for i in range(len(alphas(k))) for e in (0,1)]
    y=line(tag,row)
    if y is None:return []
    w=pairings(k,[phase(x,s*i) for i,x in enumerate(y)])
    if k==ZERO:
        assert all(a%2==0 and b==0 for a,b in w)
        return [[(a//2,0) for a,b in w]]
    if tag=='000033':
        assert all(b==0 for a,b in w)
        return [w]
    return [w,[phase(x,1) for x in w]]


A=[k for k in CHARS if scale(k,3)==k]
B=[k for k in CHARS if scale(k,4)==k and k<=scale(k,-1)]


def dot(x,u):
    return sum(a*b for a,b in zip(x[1:5],u))


def system(p,k,row):
    # At 3 fix the order-two part k. At 2 fix the order-three part k.
    L=[(plus(k,b),i,v) for b in (B if p==3 else A)
       for i,v in enumerate(columns(plus(k,b),row))]
    ops=[]
    for u in product(range(p),repeat=4):
        if p==3:
            C=[[trace(phase(t,4*dot(j,u))) if scale(j,4)!=ZERO else t[0]
                for t in v] for j,i,v in L]
        else:
            C=[[(1 if dot(j,u)%2==0 else -1)*q for t in v for q in t]
               for j,i,v in L]
        ops.extend(zip(*C))
    return [(j,i) for j,i,v in L],fmpz_mat(ops)


def necessary(M,m):
    """Produce Y such that Mx=0 mod m implies x=Yz with z integral."""
    n=M.ncols()
    I=fmpz_mat([[int(i==j) for j in range(n)] for i in range(n)])
    D=m*I
    a=M.tolist()
    for k in range(0,len(a),32):
        X=fmpz_mat(D.tolist()+a[k:k+32])
        H,T=X.hnf(transform=True)
        assert T*X==H
        D=fmpz_mat(H.tolist()[:n])
    R=D.inv()*m
    Y=fmpz_mat([[int(x) for x in r] for r in R.tolist()])
    assert D*Y==m*I
    return Y


def multiple(Y,indices,m):
    return all(int(Y[i,j])%m==0 for i in indices for j in range(Y.ncols()))


def require_zero(Y,ids,modulus=81):
    # Restrict to an even larger set than the exact zeros by imposing
    # zero modulo modulus in the requested slots of Yz.
    W=fmpz_mat([Y.tolist()[i] for i in ids])
    return Y*necessary(W,modulus)


def check_12():
    alpha=(0,0,0,0,3,3)
    L,M=system(3,alpha,12)
    Y=necessary(M,81)
    assert len(L)==79 and L[0]==(alpha,0)
    assert multiple(Y,range(len(L)),3)
    I=[i for i,(j,_) in enumerate(L) if label(j)[0]=='001122']
    assert len(I)==6 and multiple(require_zero(Y,I),[0],9)
    S=sorted({j for j,_ in L if label(j)[0]=='001335'})
    assert len(S)==6
    for five in combinations(S,5):
        ids=[i for i,(j,_) in enumerate(L) if j in five]
        assert multiple(require_zero(Y,ids),[0],9)
    L,M=system(2,(0,0,0,0,2,4),12)
    assert len(L)==24 and all(label(j)[0]=='001335' for j,_ in L)
    assert multiple(necessary(M,16),range(len(L)),4)
    cap=1296*435//2
    assert cap-1026*15**2==15*3402
    assert 42*9+228*9+2*4*12**2>3402==42*81
    print('Row 12: |k|=15 excluded')


def check_13():
    L,M=system(3,ZERO,13)
    J=[i for i,(j,_) in enumerate(L) if label(j)[0]!='000222']
    assert J[0]==0 and L[0]==(ZERO,0)
    reduced=fmpz_mat([[row[i] for i in J] for row in M.tolist()])
    assert multiple(necessary(reduced,81),[0],9)
    L,M=system(3,(0,0,0,0,3,3),13)
    assert len(L)==72 and multiple(necessary(M,81),range(len(L)),3)
    for beta,d,n in [((0,0,0,0,2,4),2,26),((0,0,0,2,2,2),4,38)]:
        L,M=system(2,beta,13)
        assert len(L)==n and [x for x,_ in L[:2]]==[beta,beta]
        Y=necessary(M,16)
        assert multiple(Y,[0,1],d)
        if d==4:assert multiple(Y,range(n),4)
    cap=1296*435//2
    assert cap-8600*5**2==15*688*4+10*2560
    print('Row 13: remaining allowance per triple partition 2560')


def triple_test():
    # Normalize the unit at beta to 1. Test the minimum-cost case
    # after dividing the pairing lists by 4.
    beta=(0,0,0,2,2,2)
    target=columns(beta,13)[0]
    choices={}
    for a in A:
        j=plus(a,beta)
        if label(j)[0]!='001344':continue
        choices[a]=[]
        for y in product(UNITS,repeat=2):
            w=pairings(j,y)
            val=trace(add(mul(w[i],(c+d,-d)) for i,(c,d) in enumerate(y)))
            if 144*val+448+2*576>2560:continue
            if all((x-z)%2==0 for r,t in zip(w,target) for x,z in zip(r,t)):
                choices[a].append([(3*x,3*z) for x,z in w])
        assert len(choices[a])==2
    assert len(choices)==9
    matchings=0
    for a,b,c in combinations(choices,3):
        if plus(a,b)!=c:continue
        matchings+=1
        for u,v,w in product(choices[a],choices[b],choices[c]):
            assert any(x%4 for terms in zip(target,u,v,w) for x in add(terms))
    assert matchings==6
    print('All six matchings excluded')


def verify():
    assert len(A)==16 and len(B)==41
    assert sum(len(alphas(k)) for k in CHARS)==2605
    for a in sorted(set(map(canonical,CHARS))):
        tag=code(a)
        n=sum(canonical(k)==a for k in CHARS)
        grades=[sum(x)//6-1 for _,x in alphas(a)]
        assert (set(grades)=={2})==(tag in ('002244','001335','001344','001245'))
        print(tag,n,grades)
    for tag,row,target in [('000000',12,1026),('000000',13,8600),
                           ('000033',12,42),('001122',12,228),
                           ('000222',13,28),('000024',13,688)]:
        k=tuple(map(int,tag))
        y=line(tag,row)
        w=pairings(k,y)
        q=add(mul(w[i],(a+b,-b)) for i,(a,b) in enumerate(y))
        factor=4 if k==ZERO else 1
        assert q==(target*factor//(1 if scale(k,2)==ZERO else 2),0)
        print(tag,row,columns(k,row)[0])
    check_12()
    check_13()
    triple_test()


if __name__=='__main__':
    verify()

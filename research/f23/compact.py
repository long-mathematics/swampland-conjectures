"""Certified tests on the compact part of the sextic pencil."""
from itertools import combinations, product
from math import comb, factorial, isqrt, gcd
from flint import arb, acb, acb_mat, acb_poly, fmpq_mat, fmpq, ctx
from periods import B2, gram2, phi, transport, S

pairs=list(combinations(range(5),2))
BOX=(3,6,12,12,8,3)


def candidates(limit):
    bounds=[isqrt((n+1)**2*limit//435) for n in BOX]
    assert limit==5210 and bounds==[13,24,44,44,31,13]
    count=0; primitive=0; short=[]
    assert B2[4][4]==795
    for a,b,c,d in product(*(range(1,i+1) for i in bounds[:4])):
        t=a-b+c-d
        E=5*a-4*b+3*c-2*d
        u=[a,-b,c,-d,0]
        x=gram2(u)
        y=2*sum(h*j for h,j in zip(u,B2[4]))
        for e in range(max(1,1-t,1-E),min(bounds[4],bounds[5]-t)+1):
            count+=1
            norm=x+e*(y+795*e)
            if norm>0 and norm<=limit and gcd(a,b,c,d,e)==1:
                primitive+=1
                h=[a,b,c,d,e,e+t,E+e]
                if h!=[1,1,1,1,1,1,3]:
                    short.append((norm,h))
    assert (count,primitive,len(short))==(3032037,9209,9208)
    return short


def outside(interval, num, den):
    return interval*den<num or interval*den>num


def excludes(P,err,y):
    f=sum(a*b for a,b in zip(P,y))
    tail=sum(x*abs(t) for x,t in zip(err,y))
    return abs(f[0])>tail+sum(abs(c) for c in f.coeffs()[1:])


def stronger(P,Q,eps,eta,bounds,short,verbose=False):
    for n,h in short:
        if any(outside(bounds[j],435*h[j]**2,n) for j in (0,6,5,1,2,3,4)):
            continue
        z=[(-1)**j*c for j,c in enumerate(h[:5])]
        y=[sum(a*b for a,b in zip(r,z)) for r in B2]
        if not (excludes(P,eps,y) or excludes(Q,eta,y)):
            if verbose: print('split for',z,n)
            return False
    return True


def exact_matrices():
    B=fmpq_mat(B2)/2
    W=fmpq_mat([[B[i,k]*B[j,l]-B[j,k]*B[i,l] for k,l in pairs]
                  for i,j in pairs])
    # Rows of R are P_i*P'_j-P'_i*P_j. Return matrices for
    # -det Hermitian Gram and b_i-orthogonal projections.
    masks=[]
    for j in range(7):
        w=[-1]*5 if j==5 else [int(j==k) for k in range(5)]
        if j==6:w=[5,4,3,2,1]
        C=fmpq_mat([[int(y==k)*w[x]-int(x==k)*w[y] for k in range(5)]
                    for x,y in pairs])
        masks.append(C*B*C.transpose())
    return [acb_mat(-W)]+[acb_mat(m) for m in masks]


def norm1(f):
    return sum(abs(x) for x in f.coeffs())


def hermitian_bound(M):
    # The constant term and absolute sum of the other coefficients.
    n=M.nrows()
    err=sum(abs(M[i,i]) for i in range(1,n))
    err+=2*sum(abs(M[i,j]) for i in range(1,n) for j in range(i))
    return M[0,0].real + arb(0,err.abs_upper())


def test(P,Q,eps,eta,aux,order=12,verbose=False):
    """On the unit disk P,Q are jets of two period rows with errors."""
    ms,short=aux
    r=[]
    for i,j in pairs:
        f=P[i]*Q[j]-P[j]*Q[i]
        err=sum(abs(c) for c in f.coeffs()[order+1:])
        err+=eps[i]*(norm1(Q[j])+eta[j])+eta[j]*norm1(P[i])
        err+=eps[j]*(norm1(Q[i])+eta[i])+eta[i]*norm1(P[j])
        e=arb(0,err.abs_upper())
        r.append([f[k] for k in range(order+1)]+[acb(e,e)])
    R=acb_mat(r).transpose()
    T=R.conjugate().transpose()
    delta=hermitian_bound(R*ms[0]*T)
    if verbose:print('D',delta.str(5))
    if not delta>0:
        return False
    ok=True
    bounds=[]
    for j,A in enumerate(ms[1:]):
        raw=0 if j==6 else arb(2)/1296
        squared=arb(435)/2*(raw+2*hermitian_bound(R*A*T)/delta)
        bounds.append(squared)
        if verbose:print(j,squared.str(5))
        if not (squared>0 and (j==6 or squared<(BOX[j]+1)**2)):
            ok=False
            if not verbose:break
    return ok and stronger(P,Q,eps,eta,bounds,short,verbose)


def basics():
    eta=acb(arb(3).sqrt(),1)/2
    zeta=eta**2
    y=[(-1)**k/(factorial(k)*(arb(5-k)/6).gamma()**6) for k in range(5)]
    return [[y[k]*zeta**(j*(k+1)) for k in range(5)] for j in range(5)]


def get_jets(w):
    z=acb(0)
    assert w.real>0 and w.imag**2<3*w.real**2
    jets=basics()
    if w.real > 6:
        for dest in [acb(4,2),acb(7,2)]:
            jets=transport(z,dest,jets,160)
            z=dest
    if z!=w:
        jets=transport(z,w,jets,160)
    return jets


def ordinary(z,h,jets,N,rec=None):
    if rec is None:
        rec=phi(z,h,N)
    if rec is None:
        return None
    P,Q,eps,eta=[],[],[],[]
    for v in jets:
        b=[c*h**r for r,c in enumerate(v)]
        for row in rec:
            k=len(b)
            b.append(sum(row[i-1]*b[k-i] for i in range(1,min(6,k)+1)))
        m=sum(abs(b[j])/2**(N-j) for j in range(N-5,N+1))
        eps.append(m)
        eta.append((N+2)*m)
        f=acb_poly(b)
        P.append(f)
        Q.append(f.derivative())
    return P,Q,eps,eta


def falling(x,j):
    out=1
    for i in range(j):
        out*=x-i
    return out


def conifold_coeff(k,N):
    """Basis at x=1-m/6. k=4 is the x^(3/2) branch."""
    r=fmpq(3,2) if k==4 else fmpq(0)
    a=([fmpq(1)] if k==4 else [fmpq(int(i==k)) for i in range(4)])
    for n in range(len(a),N+1):
        t=n+r
        val=0
        for h in range(1,min(5,n)+1):
            c=comb(6,h+1)*falling(t-h,5)
            for j in range(max(0,4-h),5):
                c+=S[j]*comb(j+1,h+j-4)*falling(t-h,j)
            val+=(-1)**h*c*a[n-h]
        a.append(-val/(6*falling(t,4)*(t-fmpq(3,2))))
    return r,[arb(v) for v in a]


def branch_basis(N=164):
    assert N>=64
    # Inductive control at radius 1/8 after truncation.
    s=0
    for h in range(1,6):
        c=fmpq(comb(6,h+1))
        for j in range(max(0,4-h),5):
            c+=fmpq(S[j]*comb(j+1,h+j-4),64**(5-j))
        s+=c/8**h
    assert s<6*fmpq(60,64)**5
    x=arb(1)/16
    t=get_jets(acb(6*(1-x)))
    target=acb_mat([[v[j]*(-6)**j for v in t] for j in range(5)])
    jets=[]
    basis=[]
    for k in range(5):
        r,a=conifold_coeff(k,N)
        M=sum(abs(a[i])/8**i for i in range(N-4,N+1))
        tail=M*(N+3)**4*16**4*2/2**N
        err=arb(0,tail.abs_upper())
        jets.append([sum(a[i]*arb(falling(i+r,j))*x**i
                      for i in range(N+1))*x**(arb(r)-j)/factorial(j)+err
                         for j in range(5)])
        basis.append((r,a,tail))
    coef=acb_mat(jets).transpose().solve(target)
    # The singular monodromy is integral on K. Prove it negates b_0.
    turned=acb_mat([[coef[j,k]*(-1 if j==4 else 1) for k in range(5)]
                     for j in range(5)])
    mon=coef.solve(turned)
    for i in range(5):
        val=mon[i,0]
        assert val.imag.contains(0) and val.real.unique_fmpz()==-int(i==0)
    assert abs(coef[4,0])>0
    # The fractional solution has leading term x^(3/2).
    _,g,tail=basis[4]
    R=arb(1)/16
    assert sum(abs(v)*R**i for i,v in enumerate(g) if i)+tail<1
    return coef,basis,N


def branch_rows(data,n):
    assert n>=2
    coef,basis,N=data
    # w^2=x, disk |w|<=2^-n
    rad=arb(1)/2**n
    P,Q,E=[],[],[]
    for j in range(5):
        p=[acb(0)]*(2*N+4)
        q=[acb(0)]*(2*N+4)
        tail=arb(0)
        for k,(r,a,e) in enumerate(basis):
            tail+=abs(coef[k,j])*e
            for i,v in enumerate(a):
                h=2*i+int(2*r)
                p[h]+=coef[k,j]*v*rad**h
                if h>=2:
                    q[h-2]+=coef[k,j]*v*arb(i+r)*rad**(h-2)
        P.append(acb_poly(p))
        Q.append(acb_poly(q))
        E.append(tail)
    return P,Q,E,E


def conifold(ms,N=164,verbose=False):
    data=branch_basis(N)
    fixed=(5184,[2,6,15,20,15,6,6])
    from periods import times_B
    assert times_B([2,-6,15,-20,15])==[2592,0,0,0,0]
    assert fixed in ms[1]
    branch_tests=ms[0],[v for v in ms[1] if v!=fixed]
    for n in [2,3,4,5,6,7,8]:
        P,Q,E,_=branch_rows(data,n)
        if test(P,Q,E,E,branch_tests,order=22,verbose=verbose):
            return fmpq(6,4**n)
    raise ValueError('no conifold disk')


def cover(R=10,verbose=False):
    from collections import Counter
    ms=exact_matrices(),candidates(5210)
    rc=conifold(ms)
    print("Conifold radius",rc,flush=True)
    out=Counter()
    N=56

    def visit(x,y,h,depth):
        if x*x+y*y>R**2 or 3*y*y>(x+h)**2:
            return
        if max((x-6)**2,(x+h-6)**2)+(y+h)**2<=rc**2:
            out['branch']+=1
            return
        assert depth<=14
        z=acb(arb(x+h/2),arb(y+h/2))
        scale=arb(3*h/4)
        rec=phi(z,scale,N)
        if rec is not None:
            jets=get_jets(z)
            args=ordinary(z,scale,jets,N,rec)
            if test(*args,ms):
                out[depth]+=1
                if verbose and sum(out.values())%100==0:
                    print(sum(out.values()),x,y,h,flush=True)
                return
            if depth>=12:
                print("failed",x,y,h)
                test(*args,ms,verbose=True)
                raise ValueError
        for i,j in product(range(2),repeat=2):
            visit(x+i*h/2,y+j*h/2,h/2,depth+1)
    visit(fmpq(0),fmpq(0),fmpq(16),0)
    print("Compact cover",out,"total",sum(out.values()))
    return out


def signs():
    candidates=[]
    for t in product(*(range(1,m+1) for m in BOX[:5])):
        z=[(-1)**i*a for i,a in enumerate(t)]
        if not 1<=sum(z)<=BOX[-1] or sum((5-i)*u for i,u in enumerate(z))==0:
            continue
        if 0<gram2(z)<=435:
            candidates.append(z)
    print("Candidates up to sign",candidates)
    assert candidates==[[1,-1,1,-1,1]]


if __name__=='__main__':
    ctx.prec=448
    signs()
    cover(verbose=True)

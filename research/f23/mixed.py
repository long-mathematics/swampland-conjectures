"""Mixed projections in the sextic pencil."""
from itertools import product
from math import gcd, prod
from flint import (arb,acb,arb_mat,acb_mat,acb_poly,acb_series,
                   fmpq, fmpz_mat, ctx)
from cusp import Q,C,monodromy,connection,start
from collections import Counter
from math import factorial
from near import centers,vectors
from compact import get_jets, ordinary, norm1, phi, branch_basis, branch_rows
from time import monotonic


C0=[[int(C[i,j]) for j in range(5)] for i in range(5)]
counts=Counter()
found=set()


def record(p,m):
    # Every surviving enclosure must satisfy both tests.
    for j,target in centers().items():
        if p==vectors[j] and abs(m-target)<arb("1e-30"):
            print("Enclosure in row",j,p,flush=True)
            found.add(j)
            return
    raise AssertionError((p,m))


def shear(args,D):
    P,G,eps,eta=args
    return ([p-D*g for p,g in zip(P,G)],G,
            [e+norm1(D)*f for e,f in zip(eps,eta)],eta)


def bounds(rows):
    F,G,eps,eta=rows
    A=arb_mat([[f[0].real if not j else f[0].imag for f in row]
               for row in [F,G] for j in [0,1]]+[[1,0,0,0,0]])
    if A.det().contains(0):return None
    E=A.inv()
    B=E.transpose()*arb_mat(Q)*E

    def majorant(ff,err):
        R=acb_mat([[f[i] for f in ff] for i in range(1,max(f.length() for f in ff))])
        S=R*acb_mat(E)
        w=[sum(abs(S[i,j]) for i in range(S.nrows()))+
           sum(abs(E[i,j])*err[i] for i in range(5)) for j in range(5)]
        return w[0]+w[1], w[2]+w[3],w[4]

    a,b,c=majorant(F,eps)
    d,e,f=majorant(G,eta)
    det=(1-a)*(1-e)-b*d
    if not (a<1 and e<1 and det>0):return None
    h=((1-e)*c+b*f)/det
    k=(d*c+(1-a)*f)/det
    v=[h,h,k,k,arb(1)]
    R=B[4,4]-sum(abs(B[i,j])*v[i]*v[j] for i in range(5) for j in range(5)
                if (i,j)!=(4,4))
    if not R>0:return None
    cap=(870/R).sqrt()
    m=[(x*cap).upper() for x in v]
    vol=prod(m)/abs(A.det())
    return A,E,m,vol


def coordinates(E,m):
    # Use rows of a small unimodular change perpendicular to the major axes.
    B=arb_mat([[E[i,j]*m[j] for j in range(5)] for i in range(5)])
    C=fmpz_mat([[int(float(B[i,j])*2**30) for j in range(5)] for i in range(5)])
    _,U=C.lll(transform=True)
    assert abs(U.det())==1
    T=arb_mat(U)*B
    limits=[]
    for i in range(5):
        val=sum(abs(T[i,j]) for j in range(5))
        h=int(val.upper().floor().unique_fmpz())
        r=int(sum(U[i,j] for j in [0,2,4]))%2
        if h<r:return 0,[],None
        h-=(h-r)%2
        limits.append(range(-h,h+1,2))
    V=U.inv(integer=True)
    # Some integer inverses return the adjugate at determinant -1.
    if (-U*V).is_one():V=-V
    assert (U*V).is_one()
    size=prod(map(len,limits))
    return size, limits, V


def fullnorm(p):
    return sum(a*sum(b*c for b,c in zip(p,row)) for a,row in zip(p,C0))


def narrow(f,g,ef,eg):
    if abs(g[0])>sum(abs(x) for x in g.coeffs()[1:])+eg:return
    if abs(f[0])>sum(abs(x) for x in f.coeffs()[1:])+ef:return
    r=arb(0,1)
    z=acb(r,r)
    E=arb(0,eg.abs_upper())
    w=acb(E,E)
    d=g.derivative()
    for _ in range(12):
        if abs(f(z))>ef or abs(g(z))>eg or abs(z)>1:return
        a=z.mid()
        h=d(z)
        if h.contains(0):break
        t=a-(g(a)+w)/h
        if not t.overlaps(z):return
        z=acb(t.real.intersection(z.real),t.imag.intersection(z.imag))
    if abs(f(z))>ef or abs(g(z))>eg or abs(z)>1:return
    return z


def scan(rows,limit):
    res=bounds(rows)
    if res is None or res[3]>300:return
    A,E,m,_=res
    size, limits, V=coordinates(E,m)
    if size>limit:return
    if not size:return []
    counts['boxes']+=size
    output=[]
    F,G,eps,eta=rows
    M=A*arb_mat(V)
    # First trim all linear inequalities in the new coordinates.
    # Round out to integer inequalities.
    scale=2**24
    P=[]
    for i in range(4):
        row=[M[i,j]*scale/m[i] for j in range(5)]
        approx=[int(float(x)) for x in row]
        error=sum(abs(x-k)*a[-1] for x,k,a in zip(row,approx,limits))
        P.append((approx,scale+int(error.upper().ceil().unique_fmpz())))
    W=[[int(V[i,j]) for j in range(5)] for i in range(5)]
    for u in product(*limits):
        a,b,c,d,e=u
        if any(abs(r[0]*a+r[1]*b+r[2]*c+r[3]*d+r[4]*e)>t for r,t in P):continue
        if gcd(*u)!=1:continue
        p=tuple(r[0]*a+r[1]*b+r[2]*c+r[3]*d+r[4]*e for r in W)
        if p[0]<0 or p==(1,0,1,0,1):continue
        counts['norm']+=1
        n=fullnorm(p)
        if not 0<n<=870*1296:continue
        counts['roots']+=1
        f=sum(a*b for a,b in zip(F,p))
        g=sum(a*b for a,b in zip(G,p))
        ef=sum(abs(a)*b for a,b in zip(p,eps))
        eg=sum(abs(a)*b for a,b in zip(p,eta))
        z=narrow(f,g,ef,eg)
        if z is not None:output.append((p,z))
    return output


def trim(f,eta,N):
    return f.truncate(N+1),eta+sum(abs(x) for x in f.coeffs()[N+1:])


def rescale(rows,z,h,N=25):
    P,G,eps,eta=rows
    assert abs(z)+abs(h)<1
    t=acb_poly([z,h])
    A,B=zip(*(trim(f(t),e,N) for f,e in zip(P,eps)))
    C,D=zip(*(trim(f(t),e,N) for f,e in zip(G,eta)))
    return A,C,B,D


def compact_cover(maximum=10,cutout=fmpq(3,32),limit=16000):
    start=monotonic()

    def visit(x,y,h,depth,local=None):
        if x*x+y*y>maximum**2 or 3*y*y>(x+h)**2:
            return
        if max((x-6)**2,(x+h-6)**2)+(y+h)**2<=cutout**2:return
        assert depth<=15
        z=acb(arb(x+h/2),arb(y+h/2))
        scale=arb(3*h/4)
        if local is None and h<=2:
            rec=phi(z,scale,58)
            if rec is not None:
                jets=get_jets(z)
                local=ordinary(z,scale,jets,58,rec)
                counts['centers']+=1
        if local is not None and h<=fmpq(1,2):
            out=scan(shear(local,acb_poly([0,1])),limit)
            if out is not None and all(r.rad()<arb('1e-24') for _,r in out):
                counts[depth]+=1
                counts['compact']+=1
                if counts['compact']%1000==0:
                    print('time',round(monotonic()-start,2),counts,flush=True)
                for p,r in out:
                    point=z+scale*r
                    record(p,point)
                return
        for i,j in product(range(2),repeat=2):
            child=None
            if local is not None:
                R=rescale(local,acb(fmpq(2*i-1,3),fmpq(2*j-1,3)),arb(1)/2)
                child=(R[0],[g*0.5 for g in R[1]],R[2],[e/2 for e in R[3]])
            visit(x+i*h/2,y+j*h/2,h/2,depth+1,child)
    visit(fmpq(0),fmpq(0),fmpq(16),0)
    print('Compact',round(monotonic()-start,2), counts,found,flush=True)


def branch_cover(limit=16000):
    rows=branch_rows(branch_basis(),2)
    start=monotonic()

    def visit(x,y,h,depth,rows):
        if x*x+y*y>fmpq(1,64):return
        assert depth<=14
        z=acb(arb(x+h/2),-arb(y+h/2))
        r=arb(3*h/4)
        out=scan(shear(rows,acb_poly([0,2*r*z,r*r])),limit)
        if out is not None and all(r.rad()<arb('1e-24') for _,r in out):
            counts['branch']+=1
            counts[depth]+=1
            for p,u in out:
                m=6*(1-(z+r*u)**2)
                record(p,m)
            return
        for i,j in product(range(2),repeat=2):
            d=acb(fmpq(2*i-1,3),fmpq(1-2*j,3))
            child=rescale(rows,d,arb(1)/2)
            visit(x+i*h/2,y+j*h/2,h/2,depth+1,child)

    child=rescale(rows,acb(1,-1)/4,arb(3)/8,38)
    visit(fmpq(0),fmpq(0),fmpq(1,8),0,child)
    print('Branch',round(monotonic()-start,2),counts,found)


def connection_data():
    orig=ctx.prec
    ctx.prec=768
    T,N,B,G,J=monodromy(*start())
    b=connection(J)
    assert sum(abs(x) for x in b)<2
    W=B.inv()
    assert all(sum(abs(W[j,k]) for j in range(5))<=40000 for k in range(5))
    ctx.prec=orig
    return b,W


def model(z,h,aux,K=182):
    b,W=aux
    I=acb(0,1)
    pi=arb.pi()
    q=-6**6*(-12*pi*z).exp()
    qmax=abs(q)*(24*pi*h).exp()
    assert qmax<arb('0.3') and abs(z)+2*h<arb('2.4')
    ctx.cap=5
    x=acb_series([0,1])
    rho=x/(2*pi*I)
    coeff=acb_series(b)*(-I*z*x).exp()
    F=[acb_poly([coeff[j]]) for j in range(5)]
    n=0
    while qmax**(n+1)>arb('1e-60'):
        n+=1
        ctx.cap=5
        for k in range(1,6):
            coeff=coeff*(1-k/(6*n-rho))
        coeff=coeff*q
        ctx.cap=K+1
        A=acb_poly(acb_series([0,-12*pi*n*h]).exp().coeffs())
        for j in range(5):F[j]+=A*coeff[j]
    ctx.cap=5
    assert qmax**(n+1)<arb('2e-60')
    D=[sum(F[j-k].left_shift(k)*((-I*h)**k/factorial(k))
           for k in range(j+1)).truncate(K+1) for j in range(5)]
    P=[sum(D[j]*W[j,k] for j in range(5)) for k in range(5)]
    G=[p.derivative() for p in P]
    e=arb(2*10**6)*(arb(2)**(-K)+arb('2e-60'))
    return P,G,[e]*5,[(K+2)*e]*5


def large_cover(first=0,last=45,limit=16000):
    one_turn=2*arb.pi()
    assert arb(10).log()/one_turn>fmpq(9,25)+fmpq(first,24)
    assert arb(10**6).log()/one_turn<fmpq(9,25)+fmpq(last,24)
    aux=connection_data()
    start=monotonic()

    def visit(z,h,depth,local):
        assert depth<=11,(z,h,depth)
        out=scan(shear(local,acb_poly([0,1])),limit)
        if out is not None and all(r.rad()<arb('1e-23') for _,r in out):
            counts[depth]+=1
            counts['large']+=1
            for p,r in out:
                point=z+h*r
                m=(2*arb.pi()*point+acb(0,arb.pi()/6)).exp()
                record(p,m)
            return
        for i,j in product((-1,1),repeat=2):
            shift=acb(i,j)/3
            R=rescale(local,shift,arb(1)/2,max(34,50-6*depth))
            child=(R[0],[g*0.5 for g in R[1]],R[2],[e/2 for e in R[3]])
            visit(z+h*shift,h/2,depth+1,child)
    for k in range(first,last):
        U=fmpq(9,25)+fmpq(2*k+1,48)
        for j in range(2):
            z=acb(U,-fmpq(2*j+1,48))
            h=arb(1)/32
            visit(z,h,0,model(z,h,aux))
        if k%10==0:print('Strip',k,counts,flush=True)
    print('Large',round(monotonic()-start,2),counts,found,flush=True)


def run():
    ctx.prec=300
    for cover,expected in [(branch_cover,set()),(compact_cover,{11,12}),
                           (large_cover,{12,13})]:
        counts.clear()
        found.clear()
        cover()
        assert found==expected


if __name__=='__main__':
    run()

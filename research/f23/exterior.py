"""Exterior region for purely invariant fluxes. Requires the cusp connection."""
from flint import ctx, fmpq, acb, arb, acb_series, arb_mat, arb_series, fmpq_mat

gamma='0.001570470238544083290438884446'


inv24=[[2,0,10,0,8],[-10,-1,-46,-17,-24],[20,4,92,56,60],
           [-20,-6,-100,-78,-80],[10,4,58,56,60]]


def identities():
    from periods import B2
    from cusp import Q, check_connection
    _,_,B,gram=check_connection()
    assert fmpq_mat(B2)/2==Q.inv()
    assert [B[i,0] for i in range(5)]==[5,4,3,2,1]
    assert gram[0,0]==0
    div=[18,54,2592,23328,279936]
    D=B.inv()*Q.inv()
    D=fmpq_mat([[D[i,j]/d for j in range(5)] for i,d in enumerate(div)])
    assert D==fmpq_mat([[17,34,33,17,1],[25,0,-39,-56,-39],[-5,-10,-9,-5,-1],
                        [-5,0,3,4,3],[5,4,3,2,1]])
    assert 24*D.inv()==fmpq_mat(inv24)
    assert [279936//d for d in div]==[15552,5184,108,12,1]
    assert 6**6*(-12*arb.pi()).exp()<arb('2.1e-12')


def box(a,b):
    v=arb((a+b)/2)
    return v+arb(0,arb((b-a)/2).abs_upper())


def rows(U,theta,large=False):
    # U>0, -12*pi*w=theta*pi. Variables already transformed to Y.
    x=acb_series([0,1])
    i=acb(0,1)
    lead=(-i*x).exp()
    if large:
        corr=acb_series([1,0,0,i*box(fmpq(0),fmpq(1,500))])
        V=lead*corr
        W=V*x
        err=arb(0,arb('1e-7'))
    else:
        corr=acb_series([1,0,0,i*arb(gamma)/U**3])
        q=-(acb(-12*arb.pi()*U,arb.pi()*theta)).exp()*6**6
        if not abs(q)<arb('0.05'): return None
        rho=x/(2*i*arb.pi()*U)
        c=acb_series([1])
        F=acb_series([1])
        N=acb_series([0])
        for n in range(1,23):
            for j in range(1,6):
                c=c*(1-j/(6*n-rho))
            c=c*q
            F=F+c
            N=N+n*c
        V=lead*corr*F
        W=lead*corr*(x*F-12*arb.pi()*i*U*N)
        err=arb(0,arb('1e-19'))
    out=[]
    for s in [V,W]:
        out.append([s[j].real+err for j in range(5)])
        out.append([s[j].imag+err for j in range(5)])
    return out


def impossible(x):
    return x.lower().ceil()>x.upper().floor()


def stronger(y,U,theta,q):
    t=arb_series([0,1])
    beta=arb(5)/288
    lam=arb(1)/7776-beta**2
    w0=(1-theta)/12
    e=(-w0*t-beta*t**2-lam*t**4).exp()
    # c_j /(279936*J) = sum e_{h-j}*Y_h*U^(4-h)
    Y=y+[arb(1)]
    u=[sum(e[h-j]*Y[h]*U**(4-h) for h in range(j,5)) for j in range(5)]
    W=[a*b for a,b in zip([15552,5184,108,12,1],u)]
    z=[sum(a*b for a,b in zip(row,W))/24 for row in inv24]
    for j in (1,2,3):
        if q*j*j>2605:
            continue
        if all(not impossible(j*w) for w in W+z):
            return False
    return True


def test(A,lower,U=None,theta=None,verbose=False):
    if A is None: return False
    M=arb_mat([a[:4] for a in A])
    if M.det().contains(0):
        return False
    # Precondition by the inverse midpoint. The input matrix,
    # including every radius, remains in the verified solve.
    R=arb_mat([[x.mid() for x in row[:4]] for row in A]).inv()
    b=arb_mat([[-a[4]] for a in A])
    try:
        sol=(R*M).solve(R*b)
    except (ValueError,ZeroDivisionError):
        return False
    y=[sol[j,0] for j in range(4)]
    q=6*216**2*arb(lower)**4*(2*y[0]-2*y[1]*y[3]+y[2]**2)
    if verbose: print([x.str(7) for x in y],q.str(5))
    return q>arb(435)/2 and (q>2605 or (U is not None and stronger(y,U,theta,q)))


def check():
    identities()
    ctx.prec=160
    ctx.cap=5
    assert arb(10).log()/(2*arb.pi())>arb('0.366')
    assert test(rows(None,None,True),1,verbose=True)
    cells=[]

    def visit(a,b,c,d,depth):
        assert depth<34,(a,b,c,d)
        U=box(a,b)
        T=box(c,d)
        if test(rows(U,T),a,U,T):
            cells.append(depth)
            return
        if 12*(b-a) >= d-c:
            mid=(a+b)/2
            visit(a,mid,c,d,depth+1)
            visit(mid,b,c,d,depth+1)
        else:
            mid=(c+d)/2
            visit(a,b,c,mid,depth+1)
            visit(a,b,mid,d,depth+1)
    visit(fmpq(366,1000),fmpq(1),fmpq(0),fmpq(1),0)
    print("Exterior cells:",len(cells),"maximum depth",max(cells))


if __name__=='__main__':
    check()

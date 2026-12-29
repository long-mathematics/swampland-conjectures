"""Certified limiting chart at infinity for the sextic invariant Hodge line."""
from math import factorial, gcd
from flint import acb, arb, fmpq, acb_mat, fmpq_mat, ctx
from periods import transport

NTERMS = 235
C = fmpq_mat([[ (2,-6,15,-20,15,-6)[(i-j)%6] for j in range(5)] for i in range(5)])
Q = C / 1296
I = fmpq_mat([[int(i == j) for j in range(5)] for i in range(5)])


def start():
    eta = acb(arb(3).sqrt(),1)/2
    zeta = eta**2
    y = [(-1)**k/(factorial(k)*(arb(5-k)/6).gamma()**6) for k in range(5)]
    jets = [[y[k]*zeta**(j*(k+1)) for k in range(5)] for j in range(5)]
    z = 12*eta
    return z, transport(acb(0),z,jets,NTERMS)


def samples(z, jets):
    """Rows store (m d/dm)^k of m*P_j for k=0,...,4."""
    S = ((1,), (1,1), (1,3,1), (1,7,6,1), (1,15,25,10,1))
    return acb_mat([[sum(v[t]*factorial(t)*z**(t+1)*c for t,c in enumerate(row))
                   for v in jets] for row in S])


def integer(x):
    assert x.imag.contains(0)
    a = x.real.unique_fmpz()
    assert a is not None
    return int(a)


def monodromy(z,jets):
    # Advance by one sixth-turn and identify by scaling x_0.
    w = acb(0,12)
    end = transport(z,w,jets,NTERMS)
    J = samples(z,jets)
    U = J.solve(samples(w,end))
    T = fmpq_mat([[integer(U[i,j]) for j in range(5)] for i in range(5)])
    assert T.transpose()*Q*T == Q
    A = T-I
    assert A**5 == 0*I and A**4 != 0*I
    N = 6*(A-A**2/2+A**3/3-A**4/4)
    assert N.transpose()*Q+Q*N == 0*I
    H = N**4
    j = next(i for i in range(5) if H[i,i])
    B = fmpq_mat([[(N**(4-h))[i,j] for h in range(5)] for i in range(5)])
    scale = gcd(*[int(B[i,0].numerator) for i in range(5)])
    assert all(B[i,0].denominator == 1 for i in range(5))
    B /= scale
    G = B.transpose()*Q*B
    assert G[0,4] > 0 and all(G[i,j]==0 for i in range(5) for j in range(5-i-1))
    return T, N, B, G, J*acb_mat(B)


def connection(J, terms=64):
    from flint import arb_series
    ctx.cap=5
    rho=arb_series([0,1])
    c=(rho*arb(12).log()).exp()
    series=c
    for n in range(1,terms+1):
        for j in range(1,6):
            c=c*(1-j/(6*n-rho))
        c=c/(-64)
        series=series+c
    err=arb(0,arb(12)/63/64**terms)
    psi=[(series[k]+err)/(acb(0,2*arb.pi())**k) for k in range(5)]
    b=[]
    for j in range(5):
        x=J[0,j]-sum(b[j-k]*psi[k] for k in range(1,j+1))
        b.append(x/psi[0])
    assert not b[0].contains(0)
    return [x/b[0] for x in b]


def check_connection():
    ctx.prec=768
    T,N,B,G,J=monodromy(*start())
    b=connection(J)
    print("One sixth of a turn:", T)
    print("Basis:", B)
    print("Connection:", [x.str(18) for x in b])
    beta = fmpq(5,288)
    lam = fmpq(1,7776)-beta**2
    gamma = arb('0.001570470238544083290438884446')
    from flint import acb_series
    e = acb_series([0, fmpq(1,12), beta, acb(0,gamma), lam]).exp()
    assert all(abs(b[j]-e[j]) < arb('1e-29') for j in range(5))
    # Gram congruence for the nilpotent-orbit variables.
    H=fmpq_mat([[int(i+j==4)*(-1)**i for j in range(5)] for i in range(5)])
    coef=[1,0,beta,0,lam+beta**2/2]
    E=fmpq_mat([[coef[j-i] if j>=i else 0 for j in range(5)] for i in range(5)])
    assert E.transpose()*H*E==279936*G
    # Shifted K-coordinates are integers plus (1,0,1,0,1)/2.
    for j,m in [(4,1296),(3,216),(2,18),(0,fmpq(1,24))]:
        q=[B.inv()[j,k]/m for k in range(5)]
        assert all(a.denominator==1 for a in q)
        assert int(sum(q[::2]))%2==0
    assert (arb(10**6).log()/(2*arb.pi())) > arb('2.19')
    print("Comparison error < 1e-29")
    return T,N,B,G


def integer_test():
    # Use exact rational bounds, independent of Arb after certification.
    from fractions import Fraction as frac
    gamma = frac(1570470238544083290438884446,10**30)
    beta = frac(5,288)
    lam = frac(1,7776)-beta**2
    low = frac(219,100)
    high = frac(43,10)
    eps = frac(1,10**12)
    tested=0
    mindist=1
    possible=[]
    for r in range(1,4):
        for j in range(r+1):
            w = frac(j,6*r)
            a = w*w/2-beta
            b = w**4/24-beta*w*w/2+beta*beta/2-lam

            def k2(x):
                return r*(12*x*x+72*gamma/x+72*a)

            def k0(x):
                return 31104*r*(x**4/24-x*gamma/2+a*(x*x/6+gamma/x)+b)
            for k in range(int(k2(low))-1,int(k2(high))+2):
                if k < k2(low)-eps or k > k2(high)+eps:
                    continue
                left,right=low,high
                for _ in range(72):
                    mid = (left+right)/2
                    if k2(mid) <= k:
                        left=mid
                    else:
                        right=mid
                x=(left+right)/2
                t=k0(x)
                gap=abs(t-round(t))
                tested+=1
                mindist=min(gap,mindist)
                if gap<=frac(1,10**5):
                    possible.append((r,j,k,float(x),float(t),float(gap)))
    print("Integer tests:", tested, "minimum gap:", float(mindist))
    print("Remaining triples:",possible)
    assert tested==3284 and mindist>frac(1,2000) and not possible


if __name__=='__main__':
    check_connection()
    integer_test()

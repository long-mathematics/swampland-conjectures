"""Certified enclosures for the three possible sextic Hodge lines.

Requires python-flint 0.8.0. Nonzero intervals exclude vectors.
Containment of zero does not prove the Hodge condition.
"""
from math import factorial, comb, gcd
from flint import acb, arb, arb_mat, ctx

S = (1,31,90,65,15,1)
B2 = [
    [795,1248,891,-96,-453],
    [1248,2496,2592,1248,-96],
    [891,2592,3483,2592,891],
    [-96,1248,2592,2496,1248],
    [-453,-96,891,1248,795],
]


def phi(z, h, N, coeff=S):
    """Precompute the Taylor recurrence. Return None to split a step."""
    d = len(coeff)-1
    A = 6**6-z**6
    H = [[coeff[j]*comb(j+6-d,k)*z**(j+6-d-k)*h**(d-j+k)
          for k in range(j+7-d)] for j in range(d+1)]
    R = 2
    test = sum(abs(H[j][k])*R**(d-j+k)/(N-d+1)**(d-j)
               for j in range(d+1) for k in range(j+7-d) if (j,k) != (d,0))
    if not test < abs(A):
        return None
    rec = []
    for n in range(N-d+1):
        b = [acb(0) for i in range(7)]
        for j in range(d+1):
            for k in range(min(j+6-d,n)+1):
                if (j,k) != (d,0):
                    b[d-j+k] += H[j][k]*comb(n+j-k,j)*factorial(j)
        div = 1/(A*comb(n+d,d)*factorial(d))
        rec.append([t*div for t in b[1:]])
    return rec


def advance(y, h, rec, N):
    # The values y[r] store derivatives divided by r!.
    b = [c*h**r for r,c in enumerate(y)]
    for row in rec:
        k = len(b)
        b.append(sum(row[i-1]*b[k-i] for i in range(1,min(6,k)+1)))
    assert len(b) == N+1
    # Tail coefficients satisfy |b_k| <= M*2^(-k).
    M = sum(abs(b[j])*2**j for j in range(N-5,N+1))
    out = []
    for r in range(len(y)):
        t = sum(comb(i,r)*b[i] for i in range(r,N+1))
        ratio = arb(N+2)/(2*(N+2-r))
        err = arb(0,(M*comb(N+1,r)/2**(N+1)/(1-ratio)).abs_upper())
        out.append((t+acb(err,err))/h**r)
    return out


def transport(z, w, jets, N, depth=0, coeff=S):
    assert depth < 18
    h = w-z
    rec = phi(z,h,N,coeff)
    if rec is None:
        mid = (z+w)/2
        jets = transport(z,mid,jets,N,depth+1,coeff)
        return transport(mid,w,jets,N,depth+1,coeff)
    return [advance(v,h,rec,N) for v in jets]


def periods(row, N=240):
    i = acb(0,1)
    eta = acb(arb(3).sqrt(),1)/2
    zeta = eta**2
    paths = {11:[8*eta], 12:[4+2*i,7+2*i,acb(10)],
             13:[6*arb(80).sqrt()*eta]}
    # Pham cycles e_j, j=0,...,4.
    y = [(-1)**k/(factorial(k)*(arb(5-k)/6).gamma()**6) for k in range(5)]
    jets = [[y[k]*zeta**(j*(k+1)) for k in range(5)] for j in range(5)]
    z = acb(0)
    for w in paths[row]:
        jets = transport(z,w,jets,N)
        z = w
    return jets


def unit_line(jets):
    # Convert columns from K coordinates to N coordinates by B.
    L = []
    for k in (0,1):
        x = [sum(jets[j][k]*B2[j][i] for j in range(5))/2 for i in range(5)]
        L.extend(([u.real for u in x], [u.imag for u in x]))
    for pivot in range(5):
        A = arb_mat(L+[[int(j == pivot) for j in range(5)]])
        if not A.det().contains(0):
            w = A.solve(arb_mat([[0],[0],[0],[0],[1]]))
            v = [w[j,0] for j in range(5)]
            q = sum(v[i]*v[j]*B2[i][j] for i in range(5) for j in range(5))/2
            assert q > 0
            return [u/q.sqrt() for u in v]
    raise ValueError("Insufficient precision")


def times_B(z):
    return [sum(a*b for a,b in zip(z,line)) for line in B2]


def gram2(v):
    return sum(x*y for x,y in zip(v,times_B(v)))


def check():
    from fractions import Fraction as F
    ctx.prec=832
    data={11: ([6,-20,36,-36,20],1737,10422,9),
          12: ([7,-30,63,-70,42],684,16416,72),
          13: ([60,-280,546,-546,280],1075,174150,81)}
    for row,(z,den,R,h) in data.items():
        v=unit_line(periods(row))
        # M consists of integer z with sum of even slots even.
        e=z[0]+z[2]+z[4]
        assert e%2==0 and gcd(e//2,*z[1:])==1
        assert gram2(z)==2*R and (1296*den)%R==0
        y=times_B(z)
        assert gcd(*y)==2*h
        p=[i//(2*h) for i in y]
        assert [i%2 for i in p]==[1,0,1,0,1]
        # With transport, no other integral invariant Hodge line
        # can satisfy the Frobenius denominator constraint.
        # With just the budget, 2*AG is in K with square <=870.
        for w,q,cap in [(v,z,1296*den),
                        ([x/2 for x in times_B(v)],p,870)]:
            for i in range(5):
                for j in range(i):
                    assert arb(cap).sqrt()*abs(q[i]*w[j]-q[j]*w[i])<arb('1e-24')
        pure=(gcd(*z)==2)
        assert not pure or (e//2)%2==1
        assert R>870
        charge=F(R,8*h*h)
        odds=[k for k in range(1,257,2) if k*k*charge<=F(435,4)]
        assert odds and (odds[-1]+2)**2*charge>F(435,4)
        print(row,"projected primitive",p,"projection charge",charge,
              "pure shift possible on line",pure,"odd multipliers",odds)
        # 1296*Q(AG,T^j e) at unit multiplier.
        c=(2,-6,15,-20,15,-6)
        w=[sum(F(a*c[(j-i)%6],2) for i,a in enumerate(p)) for j in range(6)]
        assert all(a.denominator==1 for a in w)
        if row in (11,12):
            assert [k for k in odds if all(k*(w[i]+w[i+3])%81==0
                                           for i in range(3))] == (
                    [] if row==11 else [3,9,15])
        print("  pairing numerators",list(map(int,w)))


if __name__=='__main__':
    check()

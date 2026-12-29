"""Bounded period relations in nontrivial J-character summands."""
from math import factorial
from flint import acb, arb, arb_mat, ctx, fmpz_mat, fmpq_mat
from periods import transport

# Character label maps to residue exponents and the effective phase.
cases = {
    'two': ((1,1,1,1,4,4),1),
    'three': ((1,1,1,3,3,3),2),
    'pair': ((1,1,1,1,3,5),1),
}


def product(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def gram(kind):
    p=[1]
    if kind=='two':
        seq=[[1,-1]]*4+[[1,1]]*2
    elif kind=='three':
        seq=[[1,-1,1]]*3
    elif kind=='pair':
        seq=[[1,-1]]*4+[[1,1,1]]
    for r in seq:
        p=product(p,r)
    p[0]+=p.pop()
    d=3 if kind=='pair' else 4
    return fmpz_mat([[p[(j-i)%6] for j in range(d)] for i in range(d)])


def ode(r):
    # product of (m*d/dm + r_i)
    coeff=[1]
    for v in r:
        a=[0]*(len(coeff)+1)
        for j,c in enumerate(coeff):
            a[j]+=(j+v)*c
            a[j+1]+=c
        coeff=a
    return coeff


def periods(kind,row,N=260,neighborhood=False):
    r,phase=cases[kind]
    D=gram(kind)
    d=D.nrows()
    eta=acb(arb(3).sqrt(),1)/2
    zeta=eta**2
    wpaths={11:[8*eta],12:[acb(4,2),acb(7,2),acb(10)],13:[6*arb(80).sqrt()*eta]}
    a=[]
    for k in range(6):
        t=arb((-1)**k)/factorial(k)
        for v in r:
            t*= (arb(6-v-k)/6).rgamma()
        a.append(t)
    jets=[[a[k]*zeta**(j*(k+phase)) for k in range(6)] for j in range(d)]
    z=acb(0)
    for w in wpaths[row]:
        jets=transport(z,w,jets,N,coeff=ode(r))
        z=w
    if neighborhood:
        from near import widen
        return widen(z,jets,ode(r))
    return [v[0] for v in jets]


def short_relations(D, tests, maximum, scale=10**30):
    d=D.nrows()
    G=arb_mat(D)
    F=arb_mat(tests)
    H=G+10**9*F.transpose()*F
    for j in range(1,d+1):
        assert arb_mat([[H[i,k] for k in range(j)] for i in range(j)]).det() > 0
    W=H.inv()
    bound=10**6
    assert all(W[j,j]*maximum < bound**2 for j in range(d))
    # For any real integral x with tests*x=0 and x^t D x <= maximum:
    # |x_i| < bound. Append the scaled period equations to the identity.
    def close(x):
        z=(x*scale).mid()
        a=int((z+arb(1)/2).floor().unique_fmpz())
        assert abs(scale*x-a)<1
        return a
    A=fmpz_mat([[int(i==j) for j in range(d)]+[close(t[i]) for t in tests]
               for i in range(d)])
    B,U=A.lll(transform=True)
    assert B==U*A and abs(U.det())==1
    inv=fmpq_mat(B*B.transpose()).inv()
    norm2=(d+len(tests)*d*d)*bound**2
    keep=[i for i in range(d) if norm2*inv[i,i]>=1]
    return [[int(U[i,j]) for j in range(d)] for i in keep]


def check(kind,row,neighborhood=False):
    p=periods(kind,row,neighborhood=neighborhood)
    D=gram(kind)
    out=short_relations(D,[[x.real for x in p],[x.imag for x in p]],10**6,
                        scale=10**23 if neighborhood else 10**30)
    for line in out:
        t=fmpz_mat([line])
        print(row,kind,line,"norm numerator",(t*D*t.transpose())[0,0],
              "period",sum(a*b for a,b in zip(p,line)).str(4))
    if not out:print(row,kind,'none')
    return out


def run(neighborhood=False):
    ctx.prec=896
    expected={(12,'two'):[5,4,1,2],(13,'three'):[2,4,3,1],
              (13,'pair'):[21,19,21]}
    for row in [11,12,13]:
        for kind in cases:
            out=check(kind,row,neighborhood)
            v=expected.get((row,kind))
            if v is None:
                assert not out
            else:
                assert len(out)==1 and (out[0]==v or out[0]==[-x for x in v])


if __name__=='__main__':
    run()

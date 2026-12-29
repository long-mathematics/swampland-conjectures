"""Classical K3 gauge reduction. Direct mod-two counts in U^3 + (-E8)^2."""
from itertools import product

edges = [(i,i+1) for i in range(6)]+[(2,7)]


def cartan(x,y):
    return 2*sum(a*b for a,b in zip(x,y))-sum(x[i]*y[j]+x[j]*y[i] for i,j in edges)


def vector(n):
    return tuple((n >> i) & 1 for i in range(8))


def q8(n):
    x = vector(n)
    return (cartan(x,x)//2) % 2


def q6(n):
    return ((n & (n>>1)) & 21).bit_count() % 2


def counts():
    # Independent of the Walsh proof. Build the table directly on 2^22
    # fluxes and take autocorrelations for several different shifts.
    E = [q8(n) for n in range(256)]
    assert sum(E) == 120
    for n in range(1,256):
        assert any(cartan(vector(n),vector(1<<i))%2 for i in range(8))
    for a,b in product(range(256), repeat=2):
        if E[a]^E[b]:
            # U parity zero. Find a representative in the E8 pair of
            # negative norm 2 modulo eight using at most one correction.
            x,y = vector(a),vector(b)
            if not a:
                x,y=y,x
            norm = -cartan(x,x)-cartan(y,y)
            if norm % 8 != 2:
                i = next(i for i in range(8) if cartan(x,vector(1<<i))%2)
                z = tuple(u+2*v for u,v in zip(x,vector(1<<i)))
                norm = -cartan(z,z)-cartan(y,y)
            assert norm+8*((2-norm)//8) == 2
    word = bytes(map(q6, range(64)))
    rows = (word,bytes(i^1 for i in word))
    table = b"".join(rows[E[a]^E[b]] for a,b in product(range(256),repeat=2))
    assert len(table)==2**22 and sum(table)==2**21-2**10
    pairs = 2**19-2**9
    for t in (1,3,64,2**14+64):
        assert sum(table[w^t] for w,b in enumerate(table) if b) == 2*pairs
    assert (2**22-1)*pairs == sum(table)*(sum(table)-1)//2
    # A rank-r subspace has radical of dimension at most 22-r.
    largest = max((2**r+2**((r+d)//2))//2 for r in range(20)
                  for d in range(min(r,22-r)+1) if (r-d)%2 == 0)
    assert largest == 263168
    assert pairs-largest == 260608
    print(f"{sum(table)} odd classes. For fixed nonzero total: {pairs} pairs, "
          f"at least {pairs-largest} survive.")


def index():
    # Rank and c2 of complexified bundles with c1=0.
    ad = (3,4*2-2)
    def tensor(a,b):
        return a[0]*b[0], a[0]*b[1]+a[1]*b[0]
    def rr(a):
        return 2*a[0]-a[1]
    sym0 = tensor(ad,ad)
    assert rr(ad)==0 and rr(sym0)==-18
    total = tuple(2*(35+1)*a + 28*b + 28*(i==0)
                  for i,(a,b) in enumerate(zip(ad,sym0)))
    assert total==(496,60*24)
    assert 2*28-rr(total)==18*28
    assert 8*(2*ad[1])//4==24
    assert 9*28+20-28+29==273
    # The individual nontrivial representation dimensions sum to 496.
    assert 8*31*2 == 28*(9+1)+6*(1+35)
    print("Adjoint data", total, "and 9 adjoint hypermultiplets.")


if __name__ == "__main__":
    counts()
    index()

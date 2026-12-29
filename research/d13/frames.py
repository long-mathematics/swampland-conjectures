"""D13. Solve the norm equation in a principal frame over the rationals.
Only the standard library is needed. Run with assertions enabled.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
from math import isqrt, lcm


def partitions(m, cap=7):
    if not m:
        yield ()
    for i in range(min(m, cap), 0, -1):
        for tail in partitions(m-i, i):
            yield (i,) + tail


def frames():
    for mixed in (False, True):
        for m in range(1-int(mixed), 8-int(mixed)):
            for k in partitions(m):
                yield mixed, k


def ordered(k, a):
    return all(v != w or i <= j for v,w,i,j in zip(k,k[1:],a,a[1:]))


@dataclass(frozen=True)
class Flow:
    mixed: bool
    k: tuple                # KK labels
    n: int                  # degree
    weights: tuple          # KK weights for squared masses
    s: Q                    # weight for squared species scale

    def coefficients(self):
        # u = n T = sum c_i K_i + c0 S
        c = tuple(v*(x-self.s) for v,x in zip(self.k, self.weights))
        c0 = 2*self.s-sum(c)
        assert min((c0,)+c) >= 0 and (self.mixed or c0 == 0)
        assert sum(x*y for x,y in zip(c,self.weights))+c0*self.s == 2*self.n
        return c,c0

    def coarse(self):
        # Forget spectators and merge equal KK rates.
        blocks = Counter()
        c,c0 = self.coefficients()
        for v,y,x in zip(self.k, c, self.weights):
            if y:
                blocks[x] += v
        return (self.n, self.s, bool(c0), tuple(sorted(blocks.items())))

    def leading(self):
        return max((self.s,)+self.weights)


def support(enforce=True):
    """Independent of Frames.lean. Enumerate projections by Cauchy,
    invert the Gram matrix, and check positivity on active generators.
    Include all label splittings, modulo simultaneous permutations.
    """
    for mixed,k in frames():
        m = sum(k)
        for n in range(1,8):
            ranges = [range(1, isqrt(n*v*(v+2))+1) for v in k]
            for b in product(*ranges):
                if not ordered(k,b):
                    continue
                if enforce and any(i > v*(v+2) for i,v in zip(b,k)):
                    continue
                w = tuple(Q(i,v) for i,v in zip(b,k))
                if mixed:
                    bound = min(4 if enforce else 9, isqrt(4*n))
                    ss = [Q(i,2) for i in range(1,bound+1)]
                else:
                    ss = [Q(sum(b),m+2)]
                for s in ss:
                    if any(x <= s for x in w):
                        continue
                    if mixed and sum(b) >= (m+2)*s:
                        continue
                    if n != s*s+sum(v*(x-s)**2/2 for v,x in zip(k,w)):
                        continue
                    yield Flow(mixed,k,n,w,s)


def spectrum():
    # (degree, s, oscillator active, ((weight, total label), ...)) -> count
    return {
        (1,Q(1),True,()): 1,
        (2,Q(1),False,((2,2),)): 2,
        (3,Q(1),False,((3,1),)): 1,
        (3,Q(3,2),False,((2,6),)): 11,
        (4,Q(2),True,()): 1,
        (4,Q(5,3),False,((2,6),(3,1))): 11,
        (5,Q(2),True,((3,2),)): 2,
        (5,Q(2),True,((Q(5,2),4),(3,1))): 2,
        (6,Q(2),False,((3,4),)): 5,
        (7,Q(7,3),False,((3,7),)): 15,
    }


def elementary():
    """Enumerate string grid sites T, allowing zero coefficients, all n."""
    for mixed,k in frames():
        m = sum(k)
        if mixed:
            shifts = (Q(1,2), Q(1))
        else:
            shifts = [Q(j,m+2) for j in range(len(k),m+1)]
        for A in shifts:
            # a_i/k_i = K_i.T = A+c_i/k_i, 0 <= c_i <= 2 A.
            ranges = [range(-(-v*A//1), 1+min(v,int((v+2)*A))) for v in k]
            for a in product(*ranges):
                if not ordered(k,a):
                    continue
                c = tuple(i-v*A for i,v in zip(a,k))
                c0 = 2*A-sum(c)
                if c0 < 0 or (not mixed and c0):
                    continue
                q = 2*A*A+sum(t*t/v for t,v in zip(c,k))
                n = 2/q
                if n.denominator != 1:
                    continue
                n = int(n)
                w = tuple(Q(n*i,v) for i,v in zip(a,k))
                yield Flow(mixed,k,n,w,n*A), a, int(2*A) if mixed else None


def denominator(f):
    c,c0 = f.coefficients()
    return lcm(f.s.denominator, (c0/2).denominator,
               *((t/v).denominator for t,v in zip(c,f.k)))


def check():
    assert __debug__, "Run without -O"
    assert Counter(s for s,k in frames()) == {False:44,True:30}
    data = list(support())
    assert Counter(f.coarse() for f in data) == spectrum()
    assert all(f.leading() in (1,2,3) for f in data)
    print("Active supports",len(data),"coarsenings",len(spectrum()))
    extra = set(support(False))-set(data)
    assert Counter((f.n,f.leading(),f.s) for f in extra) == {
        (6,4,2): 1, (7,4,2): 2, (7,3,Q(5,2)): 11}
    print("Additional supports before the individual bounds",len(extra))
    all_sites = list(elementary())
    small = [(f,a,z) for f,a,z in all_sites if f.n <= 7]
    assert (len(small),len(all_sites)) == (66,75)
    assert Counter(f.mixed for f,a,z in small) == {False:19,True:47}
    assert len({(f.mixed,f.k) for f,a,z in small}) == 48
    members = Counter()
    bad = []
    for f,a,z in all_sites:
        assert (f.leading() <= 3) == (f.n <= 7)
        assert all(x.denominator == 1 for x in f.weights)
        assert len(f.coarse()[3])+int(f.coarse()[2]) == 1
        d = denominator(f)
        assert d == f.s.denominator
        if d != 1:
            bad.append((f.k,f.mixed,a,z,d))
        if f.n <= 7:
            particle = all((x-v)%2 == 0 for x,v in zip(a,f.k))
            string = all(x%2 == 0 for x in a)
            members[particle and z!=1, string and z!=1] += 1
    assert set(bad) == {
        ((6,),False,(4,),None,2), ((3,3),False,(2,2),None,2),
        ((6,),True,(4,),1,2), ((3,3),True,(2,2),1,2),
        ((7,),False,(3,),None,3)}
    assert members == {(True,False):31,(False,False):23,
                       (True,True):11,(False,True):1}
    print("Elementary candidates",len(small),"in range,",len(all_sites),"overall")
    print("All-site exceptions",len(bad),"half-vector membership",members)


if __name__ == "__main__":
    check()

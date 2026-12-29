"""Normal-ordered matrices and all-mode partition tests at fixed moment."""
from math import sqrt, prod
import numpy as np


def partition_count(limit):
    ways = [1] + [0]*limit
    for k in range(1,limit+1):
        for color in (0,1):
            for j in range(k,limit+1):
                ways[j] += ways[j-k]
    return ways


ways = partition_count(120)
assert all(ways[d] <= 2*3**(d-1) for d in range(1,len(ways)))


def basis(n):
    def rec(j,left,items):
        if j==0:
            if left==0:
                yield items
            return
        for v in range(left//((j+1)//2)+1):
            yield from rec(j-1,left-v*((j+1)//2),(v,)+items)
    return list(rec(2*n,n,()))


def op(states,inv,create,lower,h):
    assert sum(1+j//2 for j in create) == sum(1+j//2 for j in lower)
    M = np.zeros((len(states),)*2)
    for i,t in enumerate(states):
        m = list(t)
        f = 1
        for j in lower:
            if m[j]==0:
                break
            f *= m[j]*h
            m[j] -= 1
        else:
            for j in create:
                m[j] += 1
                f *= m[j]*h
            M[inv[tuple(m)],i] = sqrt(f)
    return M


I = .16
# Axis-odd symbol with a quartic diagonal term and two independent
# helicity-changing terms involving modes two and three.
for n in range(3,9):
    states = basis(n)
    assert len(states)==ways[n]
    index = {t:i for i,t in enumerate(states)}
    h = I/n
    def monomial(c,a):
        return op(states,index,c,a,h)
    def block(sign):
        a = sign
        v = monomial([a],[a])+monomial([a,a],[a,a])
        mixed = monomial([2+a],[a,a])+monomial([4+a],[a,a,a])
        return v+mixed+mixed.T
    M = block(0)-block(1)
    assert np.allclose(M,M.T)
    reverse = [index[tuple(t[i^1] for i in range(2*n))] for t in states]
    assert np.allclose(M[np.ix_(reverse,reverse)],-M)
    target = I+I**2
    eigenvalues = np.linalg.eigvalsh(M)
    for j,sgn in enumerate((1,-1)):
        excited = index[tuple(n if k==j else 0 for k in range(2*n))]
        diag = sgn*(I+I**2*(1-1/n))
        assert abs(diag-M[excited,excited]) < 1e-14
        residual = M[:,excited].copy()
        residual[excited] -= sgn*target
        err2 = np.dot(residual,residual)
        predicted = I**4/n**2 + sum(h**(k+1)*prod(range(n-k+1,n+1)) for k in (2,3))
        assert 0 < err2 < .01/n and abs(err2-predicted)<1e-14
        assert min(abs(eigenvalues-sgn*target))**2 <= err2+1e-14
# Bound on the falling factorial used in the infinite tail comparison.
for n in (1,2,7,29,131,1000):
    factor = 1.0
    for d in range(1,n+1):
        factor *= 1-(d-1)/n
        assert 0 <= 1-factor <= d*(d-1)/(2*n)+1e-14
print("Colored partitions, full levels through eight, mixed residuals and eigenvalue bounds passed.")

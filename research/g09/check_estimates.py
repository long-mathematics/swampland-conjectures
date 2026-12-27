"""Exact finite checks for the quintic and mirror estimates. Python 3, standard library."""
from fractions import Fraction as Q
from math import comb, factorial


def harmonic(n):
    return sum((Q(1, i) for i in range(1, n + 1)), Q())


def coeff(n, k):
    return Q(factorial(n+4*k)*factorial(n+k), factorial(n)**2*factorial(k)**5)


def scaled(a, k):
    """Multiply a series by (1-z)^(5k+1), through its known precision."""
    return [sum((-1)**j*comb(5*k+1,j)*a[i-j] for j in range(min(i,5*k+1)+1))
            for i in range(len(a))]


def logarithms(k):
    # With u=1-z, the period logarithms must cancel before setting u=0.
    nmax = 10*k+12
    a = [coeff(n,k) for n in range(nmax)]
    h = [harmonic(n) for n in range(nmax + 4*k)]
    b = [a[n]*(h[n+4*k]+h[n+k]-2*h[n]) for n in range(nmax)]
    c = [a[n]*(4*h[n+4*k]+h[n+k]-5*h[k]) for n in range(nmax)]
    # Add 5 log(1-z) times the fundamental period to the second correction.
    c = [v-5*sum(a[n-j]*Q(1,j) for j in range(1,n+1)) for n,v in enumerate(c)]
    A,B,C = (scaled(s,k) for s in (a,b,c))
    assert not any(A[k+1:]) and sum(A)==Q(factorial(5*k),factorial(k)**5)
    assert not any(B[5*k+1:]) and sum(B)==0
    assert not any(C[5*k+1:])
    if k==0:
        assert not any(B) and not any(C)


def main():
    excluded = sum(comb(d+2,2)*((6-d)//2) for d in range(6))
    total = comb(9,4)
    assert (excluded,total-excluded,comb(8,3)) == (46,80,56)
    assert total-excluded-1+24 == 103 < total-1-5 == 120
    print("Quintics: symmetry locus dimension <= 103, singular at prescribed point 120")
    # Complex Hessian at y=0 from -log(Y^2*(20Y/3 + 16y)).
    a,b = Q(20,3), Q(16)
    g11,g12,g22 = b*b/(4*a*a), b/(4*a), Q(3,4)
    assert (g11,g12,g22)==(Q(36,25),Q(3,5),Q(3,4))
    assert g11*g22-g12*g12==Q(18,25)
    print("Scaled cubic metric: determinant 18/25, both principal minors positive")
    for k in range(11):
        logarithms(k)
    print("Mirror series: quintic limit and both logarithmic cancellations through x^10")


if __name__ == "__main__":
    main()

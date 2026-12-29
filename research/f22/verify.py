"""Exact local lattice and period tests. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product


def det(rows):
    a = [list(map(F, r)) for r in rows]
    d = F(1)
    for i in range(len(a)):
        j = next(j for j in range(i,len(a)) if a[j][i])
        if j != i:
            a[i],a[j] = a[j],a[i]
            d = -d
        d *= a[i][i]
        for j in range(i+1,len(a)):
            t = a[j][i]/a[i][i]
            a[j] = [x-t*y for x,y in zip(a[j],a[i])]
    return d


def pairing(x,y):
    return sum(x[i]*y[i^2] for i in range(8))


def check_lattice():
    # U^2 tensor positive two coordinates. Remaining summands unchanged.
    w = [1,1,1,1,1,-1,1,-1]
    e = [[int(i==j) for j in range(8)] for i in range(8)]
    basis = [[F(x,2) for x in w]] + [
        [x-y for x,y in zip(r,e[0])] for r in e[1:]]
    # Do these generate? The sum of w's coefficients is four.
    # Choose signs to give sum two so the determinant is one.
    basis[1][0] = 1
    assert abs(det(basis)) == 1
    gram = [[pairing(x,y) for y in basis] for x in basis]
    assert gram[0][0] == 2 and det(gram) == 1
    assert all(F(x).denominator == 1 for row in gram for x in row)
    assert all(row[i]%2 == 0 for i,row in enumerate(gram))
    for i,j in product((-1,1),repeat=2):
        # Pair with (p1+i*sqrt(-1)*p2) tensor (q1+j*sqrt(-1)*q2)
        # using exact Gaussian integer coordinates.
        real = [1,0,1,0,0,-i*j,0,-i*j]
        imag = [0,j,0,j,i,0,i,0]
        assert (pairing(basis[0],real),pairing(basis[0],imag)) == (1+i*j,i+j)
    print('Even unimodular neighbor, norm and all four top pairings passed')


def check_numbers():
    for k in range(2,102):
        m = 240*k-218
        n = m-4
        assert (n-2)%8 == 0
        h22 = 4*n+2+2
        assert h22 == 44+4*(2+m)-2*32
        chi = 2+4-128+(2+2*m+h22)
        assert chi == 6*(m-22) == 3*2*10*24*k-1440
        assert chi//24-1 == 60*(k-1)-1
        assert (n+2)*6 == 2+2*m+h22-2
        assert (h22+2-2*(m+1))%8 == 0
        for r,s in product(range(24),repeat=2):
            assert (4*r**3*s+20*r*s+24*k*r*r)%24 == 0
    print('Dimensions, Euler, Todd, signature and index residues passed')


if __name__ == '__main__':
    check_lattice()
    check_numbers()

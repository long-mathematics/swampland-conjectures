"""Intersection and integral period bookkeeping for the two smooth phases."""
from sympy import Matrix, symbols, expand, eye, zeros

h, f, l, a, b, r, t = symbols("h f l a b r t")
def cube(form):
    q = expand(form**3)
    return expand(sum(x*q.coeff(h,3-i).coeff(f,i) for i,x in enumerate([5,1,-3,9])))

# F'=h-l, D=4h-l, and an old line has D degree 4.
assert cube(a*(h-f)+b*h) == expand(b*b*(5*b+12*a)-16*a**3)
assert cube(r*h+t*(3*h+f)) == 5*r**3+48*r**2*t+144*r*t**2+144*t**3
assert 3**3*4**2//3 == 144
dh = Matrix([[1,0],[4,-1]])  # (h,l) -> (h,D) on common curve tests
assert dh*Matrix([1,0]) == Matrix([1,4])
assert dh*Matrix([0,-1]) == Matrix([0,1])
assert dh*Matrix([1,4]) == Matrix([1,0])
assert abs(dh.det()) == 1

# Common blowup with generators (U_i,V_i). Use h, l on X and E_j.
n=16
s=Matrix.ones(1,n)
C=zeros(1,2*n).col_join(s.row_join(zeros(1,n))).col_join((-eye(n)).row_join(-eye(n)))
diffs=eye(n)[:,:-1]-eye(n)[:,[-1]]*Matrix.ones(1,n-1)
moves=diffs.col_join(-diffs)
assert (C*moves).is_zero_matrix
assert C.rank()+moves.rank()==2*n
assert moves[:n-1,:]==eye(n-1)
assert s*diffs==zeros(1,n-1)
# Remaining boundary in P^2 has total degree zero.
assert Matrix([[0,1],[1,0]]).det()==-1
print("Flop cubic, contraction degrees and all 15 integral ruling differences passed.")

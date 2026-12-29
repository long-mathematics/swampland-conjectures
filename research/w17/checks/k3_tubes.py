"""Exact algebra for a nonabelian quaternionic graph and a rank-changing orbit."""
from sympy import Matrix, symbols, eye, zeros, Rational, diag, kronecker_product as kron
from itertools import product

Q = Rational
b = tuple(eye(3).col(i) for i in range(3))
q = (Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]),
     Matrix([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]))
I = tuple(kron(a,eye(3)) for a in (q[0],q[1],q[0]*q[1]))
idx = range(3)
assert all(J.T == -J and J*J == -eye(12) for J in I)
assert all(I[i]*I[(i+1)%3] == I[(i+2)%3] for i in idx)


def triple(x,k):
    return x[3*k:3*k+3,0]


def orbit(x):
    # The infinitesimal SO3 action on four triples.
    return Matrix.hstack(*(Matrix.vstack(*(u.cross(triple(x,j)) for j in range(4))) for u in b))


def graph(x):
    a,c,d,e = (triple(x,j) for j in range(4))
    return Matrix.vstack(a.cross(c),d.cross(e),a.cross(d)+c.cross(e),e.cross(a))


def derivative(f,x):
    names = Matrix(symbols('x0:12'))
    return f(names).jacobian(names).subs(dict(zip(names,x)))


def adjoint(u):
    return Matrix.hstack(*(u.cross(v) for v in b))


def example(x):
    J = derivative(graph,x)
    y = graph(x)
    X,Y = orbit(x),orbit(y)
    assert Y == J*X
    assert J*x == 2*y
    s = Matrix.vstack(*[((M*X).T*x+(M*Y).T*y)/2 for M in I])
    ds = Matrix.vstack(*[(M*X).T+(M*Y).T*J for M in I])
    p = Matrix.vstack(*[J.T*M.T*(J*x-y) for M in I])
    T = Matrix.vstack(*(Matrix.hstack(*[
        int(i==j)*(eye(12)+J.T*J)+J.T*I[i].T*(J*I[j]-I[j]*J)
        for j in idx]) for i in idx))
    D = diag(X,X,X)
    H = D.T*T*D
    keep = D.rref()[1]
    u = zeros(9,1)
    if keep:
        restricted = H.extract(keep,keep)
        assert restricted.is_positive_definite
        solution = -restricted.inv()*(D.T*p).extract(keep,[0])
        for k,c in zip(keep,solution):
            u[k]=c
    z = D*u
    assert D.T*(T*z+p) == zeros(9,1)
    v = x + sum((I[j]*z[12*j:12*j+12,0] for j in idx),zeros(12,1))
    # Check the full, uncompressed differential against bracket rotation.
    rhs = Matrix(2*s)
    for i,j,k in product(idx,repeat=3):
        if len({i,j,k})!=3:
            continue
        sign = 1 if (j-i)%3==1 else -1
        block = triple(rhs,i)-sign*adjoint(triple(u,j)).T*triple(s,k)
        rhs[3*i:3*i+3,0] = block
    assert ds*v == rhs
    assert s.dot(rhs) >= Q(3,2)*s.dot(s)
    return X.rank(),v-x,u,s


def run():
    x = Matrix([2,1,0,1,0,1,0,2,1,1,2,2])/128
    rank,w,u,s = example(x)
    assert rank == 3 and w.dot(w)>0 and s.dot(s)>0
    _,w2,u2,_ = example(x/2)
    assert 60*w2.dot(w2)<w.dot(w)<68*w2.dot(w2)
    assert 14*u2.dot(u2)<u.dot(u)<18*u2.dot(u2)
    axis = Matrix([1,0,0,2,0,0,3,0,0,-1,0,0])/128
    rank,w,_,s = example(axis)
    assert rank == 2 and w.is_zero_matrix and s.is_zero_matrix
    # Nearly parallel triples, down to a singular value around 2^-50.
    perturb = Matrix([0,0,1,0,1,0,0,0,-1,0,2,1])/128
    for k in (4,16,44):
        rank,d,u,s = example(axis+perturb/2**k)
        assert rank == 3
        assert d.dot(d)*4**k < axis.dot(axis)**2*perturb.dot(perturb)
        assert u.dot(u) < axis.dot(axis)**2
    assert example(zeros(12,1))[0] == 0
    print("Nonabelian moment correction verified at ranks 0, 2 and 3, including degenerations.")


if __name__ == "__main__":
    run()

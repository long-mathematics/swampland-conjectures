"""Exact linear models of conjugate translation spaces with Hodge halves."""
from sympy import eye, zeros, Matrix, I, diag
from itertools import product

# Simulate weight -1 halves by opposite square roots of -1.
for d in (1, 2, 4):
    n=2*d
    J=zeros(d).row_join(-eye(d)).col_join(eye(d).row_join(zeros(d)))
    proj=(eye(n)-I*J)/2
    L=eye(n).row_join(eye(n))
    swap=zeros(n).row_join(eye(n)).col_join(eye(n).row_join(zeros(n)))
    half=diag(proj,eye(n)-proj)
    assert half**2==half and swap*half*swap==eye(2*n)-half
    assert L*swap==L
    # Identity identification of the Betti spaces, conjugate Hodge types on V'.
    for signs in product((-1,0,1),repeat=d):
        # A full pair of factors for 0, a graph of an anti-Hodge involution otherwise.
        cols=[]
        for i,sign in enumerate(signs):
            for j in (i,d+i):
                w=eye(n).col(j)
                if not sign:
                    cols.extend([w.col_join(zeros(n,1)),zeros(n,1).col_join(w)])
                else:
                    cols.append(w.col_join((sign if j<d else -sign)*w))
        N=Matrix.hstack(*cols)
        assert N.rank()==N.cols
        assert N.row_join(swap*N).rank()==N.cols
        assert N.row_join(half*N).rank()==N.cols
        assert 2*(L*N).rank()==2*(L*half*N).rank()==N.cols
        assert (L*N).row_join(L*half*N).rank()==N.cols//2
    # Two graph maps with invertible difference have no common annihilator.
    A=diag(eye(d),-eye(d))
    B=diag(-eye(d),eye(d))
    assert J*A==-A*J and J*B==-B*J
    assert (eye(n)+A).rank()==d
    assert (eye(n)+A).row_join(eye(n)+B).rank()==n
print("Joint conjugate translations, half-rank projection and graph tests passed.")

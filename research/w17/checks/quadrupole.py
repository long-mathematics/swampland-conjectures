"""Six-dimensional four-supercharge relation, with full long-multiplet trace."""
import sympy as s
from itertools import product


def matrices():
    # Seven imaginary left octonion units give real skew Clifford matrices.
    I=s.eye(8)
    O=[I]+[s.zeros(8) for _ in range(7)]
    for i in range(1,8):
        O[i][i,0]=1
        O[i][0,i]=-1
    for r in ([1,2,3],[1,4,5],[1,7,6],[2,4,6],[2,5,7],[3,4,7],[3,6,5]):
        for i,j,k in [r,r[1:]+r[:1],r[2:]+r[:2]]:
            O[i][k,j]=1
            O[i][j,k]=-1
    Z=s.zeros(8)
    c=[s.eye(16)]+[Z.row_join(A).col_join(A.T.row_join(Z)) for A in O]+[s.diag(I,-I)]
    for i,j in product(range(1,10),repeat=2):
        assert c[i]*c[j]+c[j]*c[i]==2*int(i==j)*c[0]
    return c


def soft(c, *, return_generators=False):
    # Momentum k=(0,1,i,0,...). Work in k-perp modulo k.
    K=c[1]+s.I*c[2]
    assert K*K==s.zeros(16) and K.rank()==8
    tr=[0]+list(range(3,10))
    fs=s.Matrix.hstack(*K.columnspace())
    piv=fs.T.rref()[1]
    inv=fs[list(piv),:].inv()
    Q=[]
    for j in range(16):
        B=s.Matrix.hstack(*[(K*c[a])[:,j] for a in tr])
        C=inv*B[list(piv),:]
        assert fs*C==B
        D=s.Matrix.vstack(*[(1 if a==0 else -1)*c[a][j,:]*fs for a in tr])
        Q.append(s.zeros(8).row_join(D).col_join(C.row_join(s.zeros(8))))
    for i,j in product(range(16),repeat=2):
        assert Q[i]*Q[j]+Q[j]*Q[i]==2*K[i,j]*s.eye(16)
    top=Q[8]*Q[10]*Q[12]*Q[14]
    e=s.eye(16)
    assert top==2*(e[:,0]+e[:,7])*(e[0,:]-e[7,:])
    assert all(Q[i]*(e[:,0]+e[:,7])==s.zeros(16,1) for i in range(8,16))
    assert top*(e[:,0]+e[:,1])==2*(e[:,0]+e[:,7])
    f=e[:,0]+e[:,1]
    for i,j in product([8,10,12,14],repeat=2):
        w=Q[i]*Q[j]*f
        assert w[7]==w[0]==w[1]
    print("All massless anticommutators and the rank-one four-charge product verified.")
    return (K,Q) if return_generators else K


def boosts(c,K):
    m,z,t=s.symbols("m z t")
    P=m*c[0]+z*c[9]
    for sign in (-1,1):
        B=c[0]+sign*t*K/(4*m)
        assert (B.T*P*B-P-sign*t*K/2).applyfunc(s.expand)==s.zeros(16)
    print("Symmetric complex boosts realize both massive algebras.")


def gamma(i):
    # Matrix elements (row,column) of 16 gamma matrices in dimension 256.
    out={}
    for j in range(256):
        k=i//2
        v=(-1)**((j%2**k).bit_count())
        if i%2:
            v*=1j*(-1)**((j>>k)&1)
        out[j^(1<<k),j]=v
    return out


def mul(A,B):
    cols={}
    for (r,c),v in B.items():
        cols.setdefault(r,[]).append((c,v))
    out={}
    for (r,k),v in A.items():
        for c,w in cols.get(k,[]):
            out[r,c]=out.get((r,c),0)+v*w
    return {k:v for k,v in out.items() if v}


def add(*terms):
    out={}
    for c,M in terms:
        for k,v in M.items():
            out[k]=out.get(k,0)+v*c
    return {k:v for k,v in out.items() if v}


def full_trace(K):
    # m=5,z=4,t=20. Gaussian integers only, with magnitudes well below 2^53.
    gs=[gamma(j) for j in range(16)]
    I={(j,j):1 for j in range(256)}
    for i,j in product(range(16),repeat=2):
        A=add((1,mul(gs[i],gs[j])),(1,mul(gs[j],gs[i])))
        assert A==add((2*int(i==j),I))
    T=I
    rhs=I
    for n,i in enumerate([8,10,12,14]):
        g=gs[i]
        boosted=add(*[(3*complex(K[j,i]),gs[j]) for j in range(8)])
        out=add((1,g),(1,boosted))
        inc=add((1,g),(-1,boosted))
        # Pull back the full trace pairing through each Ward action.
        T=add((1,mul(T,out)),((-1)**n,mul(inc,T)))
        rhs=add((2,mul(rhs,g)))
        assert T==rhs
    assert len(T)==256 and mul(T,T)==add((256,I))
    print("All 256 polarizations give the four-gamma trace with coefficient 16.")


def scalar():
    m,z,dz,dm,y,dy=s.symbols("m z dz dm y dy")
    a=s.sqrt(2)
    dz=-z/(2*a)
    expr=s.Rational(3,4)*m-dm/a-z
    assert s.simplify(expr.subs({m:z*(1+y),dm:dz*(1+y)+z*dy})-z*(y-dy/a))==0
    # Two distinct gravitational and scalar sources with zero net static force at saturation.
    assert s.simplify(3*z*z/8+dz**2-z*z/2)==0
    print("Einstein-frame scalar normalization and excess-mass derivative verified.")


if __name__=="__main__":
    c=matrices()
    K=soft(c)
    boosts(c,K)
    full_trace(K)
    scalar()

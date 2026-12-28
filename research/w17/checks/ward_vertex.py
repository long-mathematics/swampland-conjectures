"""Construct all Ward descendants and check all spinor directions at nonzero k."""
import sympy as s
import quadrupole as q


def sign(I,j):
    return (-1)**((I%(1<<j)).bit_count())


def vertex(K,Q,source):
    # tau=1, M=5, Z=4. The two source rows simultaneously test the
    # static mass/vector coupling and the independent scalar trace source.
    active=list(range(0,16,2))
    spec=[3]*8+[1]*8
    r=[K[(j+8)%16,j+1]/K[(j+8)%16,j] for j in active]
    E=s.zeros(16,8)
    for p,j in enumerate(active):
        E[j,p]=1
        E[j+1,p]=r[p]
        assert r[p]**2==-1 and Q[j+1]==r[p]*Q[j]
    assert E.T*E==s.zeros(8)
    # Each wedge term lies on one of these eight isotropic lines.
    wedge=s.diag(*spec)*K/10
    B=wedge[active,:]
    assert E*B==wedge
    coeff={0:source}
    zero=s.zeros(source.rows,16)
    for I in range(1,256):
        p=(I&(-I)).bit_length()-1
        j=active[p]
        J=I^(1<<p)
        v=coeff[J]*Q[j]
        l=(p+4)%8
        if (J>>l)&1:
            v-=B[l,j]*sign(J,l)*coeff[J^(1<<l)]
        coeff[I]=v.applyfunc(s.expand)/(2*spec[j])
    # Check every equation, including the top and linear dependencies.
    for I in range(256):
        assert all(a==0 for a in (coeff[I][:,:8] if I.bit_count()%2 else coeff[I][:,8:]))
        for j in range(16):
            p=j//2
            l=(p+4)%8
            lhs=zero
            if not ((I>>p)&1):
                lhs=lhs+2*spec[j]*E[j,p]*sign(I,p)*coeff[I|(1<<p)]
            if (I>>l)&1:
                lhs=lhs+B[l,j]*sign(I,l)*coeff[I^(1<<l)]
            assert (lhs-coeff[I]*Q[j]).applyfunc(s.expand)==zero,(I,j)
    return coeff


def test():
    K,Q=q.soft(q.matrices(),return_generators=True)
    e=s.eye(16)
    f=e[:,0]+e[:,1]
    source=s.Matrix.vstack(5*e[0,:]-4*e[7,:],-e[0,:]+e[1,:])
    a=vertex(K,Q,source)
    assert a[240]*f==s.Matrix([s.Rational(1,8),-s.Rational(1,8)])
    assert a[0]*f==s.Matrix([5,0])
    for i,w in a.items():
        if i.bit_count()==2:
            assert (w*f)[1]==0
    for j in range(2):
        print("Nonzero pure-graviton coefficients by exterior degree",
              [sum((w*f)[j]!=0 for i,w in a.items() if i.bit_count()==l)
               for l in range(0,9,2)])
    print("The two independent sources satisfy all 4096 matrix Ward equations.")


if __name__=="__main__":
    test()

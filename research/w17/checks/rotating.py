"""Verify the five-charge array, including the unreduced six-dimensional equations."""
import sympy as s


def orbit():
    I = s.eye(4)
    D = 2*I
    for i in range(3):
        D[i, i+1] = D[i+1, i] = -1
    m = s.Matrix([1, 2, 2, 1])
    g = s.Matrix([[0,0,0,-1], [1,0,0,-1], [1,0,-1,0], [0,1,-1,0]])
    # Columns of P span Lambda=5A*+Z rho.
    P = s.Matrix([[-2,0,1,1],[-3,1,-1,1],[-2,-1,1,-1],[-2,1,1,-2]])
    rho = s.Matrix([2,0,0,4])
    def integer(x):
        return all(v.is_Integer for v in x)
    assert abs(P.det()) == 25 and P.T*D*P == 5*D
    assert integer(P.inv()*s.Matrix.hstack(5*D.inv(), rho))
    assert g.T*D*g == D and g**5 == I and (I-g).det() == 5
    assert integer(P.inv()*g*P)
    assert not integer(P.inv()*m) and integer(5*P.inv()*m)
    assert (m.T*D*m)[0] == 4 and integer((m.T*D*rho)/5)
    bs = [m-g**j*m for j in range(6)]
    assert bs[0] == bs[5] == s.zeros(4,1)
    assert all(integer(P.inv()*x) for x in bs)
    ps = [y-x for x,y in zip(bs,bs[1:])]
    assert ps[0] == s.Matrix([2,2,3,1])
    assert all(g**j*ps[0] == v for j,v in enumerate(ps))
    assert [(ps[0].T*D*x)[0] for x in ps] == [10,-5,0,0,-5]
    L = s.Matrix.hstack(*ps[:4])
    assert L.T*D*L == 5*D and abs((P.inv()*L).det()) == 1
    # A reversal acts on gaps by j -> -j and rods by j -> -j-1.
    C = -s.Matrix.hstack(*ps[::-1][:4])*L.inv()
    assert C**2 == I and C.T*D*C == D and C*m == m and C*g*C == g.inv()
    assert all(C*bs[j] == bs[5-j] for j in range(6))
    # No integral redefinition of the gauge origin erases the one-step jump.
    assert not integer(P.inv()*(I-g).inv()*ps[0])
    print("Five primitive jumps form a scaled affine A4 diagram. The fixed reading is m.")


def field_equations():
    t,r,z,o,x,y = coords = s.symbols("t r z o x y", positive=True)
    H,V,k = [s.Function(q)(r,z) for q in ("H","V","k")]
    U,phi = (H+V)/2,(H-V)/2
    dil = -s.sqrt(2)*phi
    p = s.exp(2*V)/r
    dr = lambda f:s.diff(f,r)
    dz = lambda f:s.diff(f,z)
    # Independent orthonormal components. The stress and sources add quadratically.
    aa = [s.Function(q)(r,z) for q in ("a","b","c","d")]
    def q1(f): return dr(f)**2-dz(f)**2
    def q2(f): return 2*dr(f)*dz(f)
    def quad(q): return (r*(q(H)+q(V))+p*sum(map(q,aa)))/2
    kr,kz = map(quad,(q1,q2))
    repl = {dr(k):kr, dz(k):kz, dr(dr(k)):dr(kr),
            dr(dz(k)):dr(kz), dz(dz(k)):dz(kz)}
    eq = {dz(dz(H)):-dr(dr(H))-dr(H)/r,
          dz(dz(V)):-dr(dr(V))-dr(V)/r+p*sum(dr(a)**2+dz(a)**2 for a in aa)/r}
    for a in aa:
        eq[dz(dz(a))] = -dr(dr(a))+(1/r-2*dr(V))*dr(a)-2*dz(V)*dz(a)

    def zero(f):
        res = s.expand(f.xreplace(repl).xreplace(eq))
        assert res == 0 or s.simplify(res) == 0, res

    zero(dr(kz)-dz(kr))
    # Full metric, field strengths and density of the six-dimensional theory.
    g = [-s.exp(phi+2*U),s.exp(phi+2*k-2*U),s.exp(phi+2*k-2*U),
         r*r*s.exp(phi-2*U),s.exp(-phi),s.exp(-phi)]
    vol = r*s.exp(phi+2*k-2*U)
    zero(vol**2+s.prod(g))
    w = s.exp(dil/s.sqrt(2))
    I = range(6)
    Fs = []
    for a in aa:
        F = s.zeros(6)
        for i in (1,2):
            F[i,3] = s.sqrt(2)*s.diff(a,coords[i])
            F[3,i] = -F[i,3]
        Fs.append(F)
        for j in I:
            zero(sum(s.diff(vol*w*F[i,j]/g[i]/g[j],coords[i]) for i in I))
        assert all(F[i,j] == 0 for i in I for j in I if 3 not in (i,j))
    sq = sum(F[i,j]**2/g[i]/g[j] for F in Fs for i in I for j in I)
    zero(sum(s.diff(vol*s.diff(dil,c)/g[i],c) for i,c in enumerate(coords))/vol
         - w*sq/(4*s.sqrt(2)))
    gam = {}
    for i in I:
        for j in I:
            for l in I:
                gam[i,j,l] = s.expand((
                    int(i==j)*s.diff(g[i],coords[l])+int(i==l)*s.diff(g[i],coords[j])
                    -int(j==l)*s.diff(g[j],coords[i]))/(2*g[i]))
    for i in I:
        for j in range(i,6):
            ric = sum(s.diff(gam[l,i,j],coords[l])-s.diff(gam[l,i,l],coords[j])
                      +sum(gam[l,i,j]*gam[h,l,h]-gam[l,i,h]*gam[h,j,l]
                           for h in I) for l in I)
            stress = sum(F[i,l]*F[j,l]/g[l] for F in Fs for l in I)
            if i==j:
                stress -= g[i]*sq/8
            zero(ric-(s.diff(dil,coords[i])*s.diff(dil,coords[j])+w*stress)/2)
    print("Six-dimensional Einstein, dilaton, four Maxwell equations and Weyl closure verified.")


if __name__ == "__main__":
    orbit()
    field_equations()

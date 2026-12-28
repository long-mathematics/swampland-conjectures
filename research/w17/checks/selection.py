"""Tests of the symmetry insertion at nonzero order-five theta."""
from collections import Counter
from itertools import permutations,product
from sympy import Matrix,eye,ones,zeros,diag,Rational
import triangles as T
import frame as F


def glue():
    # Faithful action on K*/K via the four generating glue rows.
    actions=set()
    for p in permutations(range(5)):
        for sign in (-1,1):
            l=sign*T.left(p)
            vals=tuple(int(x%5) for x in 5*T.X*l)
            actions.add(vals)
            if not T.odd(p):
                delta=(T.gc*l-T.gc)/2
                assert T.integral(delta) and not (delta*T.G*delta.T)[0]%2
    assert len(actions)==240
    t=(1,-1,-1,1,0)
    lam=eye(5)[2,:]-ones(1,5)/5
    assert T.coords(lam)==tuple(a%5 for a in t)
    orbs={}
    for k,c in product([1,2],range(5)):
        v=tuple((k*a+c)%5 for a in t)
        stab=[p for p in T.A5 if T.permute(v,p)==v]
        assert stab==[(0,1,2,3,4),(3,2,1,0,4)]
        for x in T.orbit(v):
            assert x not in orbs
            orbs[x]=(k,c)
    targets={z for z in product(range(5),repeat=5)
             if sum(z)%5==0 and (sum(x*x for x in z)*3)%5 in (2,3)}
    assert len(targets)==300 and set(orbs)==targets
    # Return the right stabilizer on the original A4 ambient coordinates.
    J,B=T.J,T.b
    C=B.T*(B*B.T).inv()*J
    D=eye(5)[[1,0,2,4,3],:]
    assert C.T*D*C/5+ones(5)/5==eye(5)[[3,2,1,0,4],:]
    print("All 240 gluing actions are distinct. Ten orbits exhaust the 300 residues.")


def negative_insertion():
    p=(1,0,4,3,2)
    V=-T.left(p)
    R=-T.right(T.conjugate(p))
    assert V**2==eye(6) and R**2==eye(4)
    Z=Matrix([[1,-1,-1,1,0]])*T.J.T*(T.J*T.J.T).inv()
    assert Z*R==Z and R.trace()==0
    v=Matrix([[1,-2,0,2,-1,2]])  # multiply by five
    assert T.integral(v/5-Z*T.X) and v*V==v
    # Enumerate the two NS levels by Cauchy-Schwarz in the norm G.
    limits=[int((45*t)**Rational(1,2)) for t in T.G.inv().diagonal()]
    ranges=[range(-b+(b+int(x))%5,b+1,5) for x,b in zip(v,limits)]
    vec=Counter()
    fixed=[]
    for w in product(*ranges):
        y=Matrix([w])
        p2=(y*T.G*y.T)[0]
        if p2>45:
            continue
        vec[p2]+=1
        if y*V==y:
            fixed.append((p2,(y-v)/5))
    assert vec=={20:1,45:4},vec
    assert sorted(t[0] for t in fixed)==[20,45,45]
    shorts={tuple(z) for z in (T.all_b.col_join(-T.all_b)).tolist()}
    for n,w in fixed:
        if n==45:
            assert tuple(w*T.B) in shorts and w*V==w
    # Fixed left Ramond shift. Index permutation on its ten edge fermions.
    d=Matrix([[-1,1,-1,-1,1,-1]])
    assert d*V==d and T.integral((d-T.gc)/2) and all(abs(x)==1 for x in d*T.B)
    e=[T.edges.index(tuple(sorted((p[i],p[j])))) for i,j in T.edges]
    assert sum(e[i]==i for i in range(10))==2
    assert sum(e[i]>e[j] for i in range(10) for j in range(i+1,10))%2==0
    assert (d*T.G*d.T)[0]==10
    print("The fixed left spin shift squares to a vertex with sign +1.")
    print("The two invariant internal NS states differ from the vector by fixed triangles.")


def lifts():
    ell=F.K*Matrix([1,1,1,1])
    r=F.K*Matrix([0,1,1,0])
    x,y=F.A[:,0],F.A[:,3]
    refl=lambda z:eye(8)-2*z*z.T*F.L/(z.T*F.L*z)[0]
    grade=diag(*[(-1)**k.bit_count() for k in range(16)])
    C=F.cliff(ell)*F.cliff(r)
    P=refl(ell)*refl(r)
    for V,U,a in [(-P,C*grade,2),(P*refl(x)*refl(y),-C*F.cliff(x)*F.cliff(y),1)]:
        assert F.integral(V) and V**2==eye(8)
        assert V*F.R==F.R**4*V and V*F.w==-F.w
        assert U*F.S==F.S**4*U
        assert U**2==(-1 if a==2 else 1)*eye(16)
        assert all(F.cliff(V*z)*U==U*F.cliff(z) for z in eye(8).columnspace())
        assert F.integral((U*F.tt-a*F.tt)/5)
        G2=F.trans(a*F.theta)*diag(F.R,F.Sp)*F.trans(-a*F.theta)
        g2=F.affine(G2,F.trans(a*F.theta)*F.w.col_join(zeros(8,1))/5)
        W=F.trans(a*F.theta)*diag(V,U.extract(F.even,F.even))*F.trans(-F.theta)
        Wp=F.affine(W,zeros(16,1))
        assert F.integral(W) and Wp*F.g==g2.inv()*Wp
        if a==2:
            assert V*F.A==-F.A
        else:
            assert V*F.A*F.m==F.A*F.m
    print("Both parent spin lifts intertwine the affine actions, with theta multipliers 2 and 1.")


if __name__=="__main__":
    glue()
    negative_insertion()
    lifts()

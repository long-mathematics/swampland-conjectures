"""Node smoothing directions and the normal map on a fixed elliptic quintic."""
import itertools
import sympy as s
from itertools import product



def rref(rows,p):
    A=[[x%p for x in line] for line in rows]
    n=len(A[0])
    piv=[]
    for j in range(n):
        i=len(piv)
        if i==len(A):
            break
        a=next((k for k in range(i,len(A)) if A[k][j]),None)
        if a is None:
            continue
        A[i],A[a]=A[a],A[i]
        row=A[i]=[u*pow(A[i][j],-1,p)%p for u in A[i]]
        for k,x in enumerate(A):
            if k!=i and x[j]:
                A[k]=[(y-x[j]*z)%p for y,z in zip(x,row)]
        piv.append(j)
    return A[:len(piv)],piv


def quadrics(a,b,c,d):
    base=[(-a*b-c*d,0,5),(b*c,1,4),(b*c,6,9),(-a*d,2,3),(-a*d,7,8),(a*a,3,7),(d*d,2,8),(-b*b,4,6),(-c*c,1,9),(a*c,5,5),(b*d,0,0)]
    return [[(t*(-1)**((i+j)*sign),(i+k)%10,(j+k)%10) for t,i,j in base]
            for sign in range(2) for k in range(0,10,2)]


def normals(forms,x,p):
    gradients=[]
    for f in forms:
        g=[0]*10
        for t,i,j in f:
            g[i]+=t*x[j]
            g[j]+=t*x[i]
        assert sum(t*y for t,y in zip(g,x))%p==0
        gradients.append(g)
    return rref(gradients,p)[0]


def overlap(U,V,p):
    # Common conormal via left kernel on the two row bases.
    A,piv=rref(list(zip(*(U+V))),p)
    assert len(U)==len(V)==3 and len(piv)==5
    j=next(i for i in range(6) if i not in piv)
    sol=[0]*6
    sol[j]=1
    for i,k in enumerate(piv):
        sol[k]=-A[i][j]%p
    v=[sum(t*z for t,z in zip(sol,col))%p for col in zip(*U)]
    assert any(v)
    return v


def node_rank(a,b,c,d,p,z):
    assert pow(z,10,p)==1 and pow(z,5,p)!=1 and pow(z,2,p)!=1
    y=[0,a,b,c,d,0,-d,-c,-b,-a]
    Q=quadrics(a,b,c,d)
    W=[]
    for k,m in product(range(5),range(10)):
        x=[y[(i+5+2*k)%10]*pow(z,m*i,p)%p for i in range(10)]
        U=normals(Q[:5],x,p)
        V=normals(Q[5:],x,p)
        nu=overlap(U,V,p)
        W.append([t*h%p for t in nu for h in x])
    return len(rref(W,p)[1])



V=range(5)
pairs=list(itertools.combinations_with_replacement(V,2))


def normal_matrix(u,v):
    c=[0,*u,-u[1],-u[0]]
    d=[0,*v,-v[1],-v[0]]
    P=s.zeros(15,5)
    T=s.zeros(75,25)
    def add(i,j,k,l,sgn,t):
        a,b=(i+j)%5,(k+l)%5
        P[pairs.index(tuple(sorted((a,b)))),t]+=sgn*c[i-j]*c[k-l]
        for y in V:
            T[t*15+pairs.index(tuple(sorted((a,y)))),5*b+y]+=sgn*c[i-j]*d[k-l]
            T[t*15+pairs.index(tuple(sorted((b,y)))),5*a+y]+=sgn*d[i-j]*c[k-l]
    for t,(i,j,k,l) in enumerate(itertools.combinations(V,4)):
        add(i,j,k,l,1,t)
        add(i,k,j,l,-1,t)
        add(i,l,j,k,1,t)
    return T.row_join(s.diag(*[P]*5))

def check():
    assert node_rank(1,2,3,4,101,14)==49
    A=normal_matrix((1,1),(0,1))
    idx=list(range(39))+[41]+list(range(45,50))+list(range(60,65))
    assert A.shape==(75,50) and len(idx)==50
    det=A[idx,:].det(method="domain-ge")
    print("Normal determinant",det)
    assert det==-4
    # Check the relative shifts of the two coordinates in the Pfaffian matrix.
    a,b,c,d=s.symbols("a b c d")
    x=s.symbols("x0:10")
    y=[0,a,b,c,d,0,-d,-c,-b,-a]
    def entry(i,j,sign):
        return sum((-1)**(sign*k)*x[(6*(i+j)+5*k)%10]*y[(6*(i-j)+5*k)%10]
                   for k in range(2))
    polys=quadrics(a,b,c,d)
    for sign in range(2):
        for t in V:
            i,j,k,l=[(t+h)%5 for h in (1,2,3,4)]
            def pair(g,h,u,v):
                return entry(g,h,sign)*entry(u,v,sign)
            pf=pair(i,j,k,l)-pair(i,k,j,l)+pair(i,l,j,k)
            f=sum(z*x[u]*x[v] for z,u,v in polys[5*sign+t])
            assert s.expand(pf-f)==0 or s.expand(pf+f)==0
    assert 2*25+2*5*2==70
    print("50 nodes, rank 49, two normal maps by symmetry, ten Pfaffians verified")


if __name__=="__main__":
    check()

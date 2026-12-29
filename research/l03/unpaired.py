"""Exact checks for the unpaired-vertex extension. See unpaired.md."""
from fractions import Fraction as Q
from functools import cache

from energy import cuts, graph, names, penalty, threshold


def factors():
    for q in range(2,41):
        if q>=8:
            yield "S",q,q*(q-1)//2,q-2,Q(q,2)
        if q<=21:
            yield "A",q,q*q-1,q,Q(q)
        if q%2==0 and q*(q+1)<=20*(q+4):
            yield "P",q,q*(q+1)//2,q//2+1,Q(q)


def pack(budget,items):
    assert budget>=0
    value=[0]
    for i in range(1,budget+1):
        value.append(max([value[-1]]+[value[i-k]+v for k,v in items if k<=i]))
    return value[-1]


def profiles():
    out={}
    items=list(factors())
    # Condition on one factor of maximum dimension.
    for kind,q,v,d,x in items:
        opts=[(10*w//(h+1),w) for _,_,w,h,_ in items if w<=v]
        for level in (1,2):
            k=10*level*v//(d+level)
            if k>200:
                continue
            V=v+pack(200-k,opts)
            if V<=287:
                continue
            assert level==1 and kind in ("S","A")
            if kind=="A":
                assert V-q*(q-1)//2<=287
            out[kind,q]=V
    assert set(out)==({("S",q) for q in range(18,41)} |
                      {("A",q) for q in [13]+list(range(15,22))})
    return out


def de(shapes):
    items=[]
    for kind,q,v,d,x in factors():
        c=Q(v,d+1)
        y=min(x,c) if c<=4 else x
        assert (2*y).denominator==1
        if kind!="S" or q<24:
            items.append((int(2*y),v))
    for J in [0]+list(range(24,33)):
        V=J*(J-1)//2+pack(32-J,items)
        checks=sorted((t,z) for z in shapes if z[0] in "DE"
                      and (t:=threshold(z,J)) is not None)
        print("D/E",J,"external V <=",V,"minimum",*checks[0])
        if J==32:
            assert V==496 and checks[0]==(484,"E8") and checks[1][0]>V
            assert cuts("E8")[0]==1 and min(Q(43,2),29-1)>12
        else:
            assert checks[0][0]>V


@cache
def base(z):
    beta,c,_=cuts(z)
    return beta*min(460,468-graph(z).n)+c-244


@cache
def star(z,i):
    b,_,_,rho=graph(z)
    return Q(2-b[i],2)+cuts(z)[0]*rho[i]


def cut(z,ids,h):
    """One side containing the source, with m-weighted r sum >= h."""
    b,m,adj,_=graph(z)
    d=[2*m[i]*m[j] for i in ids for j in adj[i] if j not in ids]
    assert len(d)==1
    a=sum(m[i]*star(z,i) for i in ids)
    return max(Q(0),h-a)**2/d[0]


def sites(z,q):
    b,m,_,_=graph(z)
    for i,d in enumerate(b):
        if d==4 or m[i]!=1:
            continue
        if q>=19 and (z=="C0" or (z=="C1" and d==2)):
            continue
        eps=int(d==1 and q<=15)
        p=max(Q(0),q-eps-star(z,i))**2/(2*d)
        r=Q(q,2)-1 if d==2 else Q(q-8,2) if q>=16 else Q(0)
        yield i,p,r


def unitary(shapes,q,V):
    # Could any support other than the selected one be active?
    # Retain D/E here as a 1 can give a symplectic contact.
    extra=[]
    for other in shapes:
        B,c,_=cuts(other)
        for i,p,r in sites(other,q):
            extra.append((B,c+p,graph(other).n,r,other,i))
    cross=min((base(z)-V+cost-beta*n+(B-beta)*r,z,other,i)
              for z in shapes if z[0] not in "DE" and base(z)<=V
              for beta in (cuts(z)[0],)
              for B,cost,n,r,other,i in extra if B>=beta)
    assert cross[0]>0,cross
    # The selected support is now the unique active one.
    result=[]
    for z in shapes:
        if z[0] in "DE":
            continue
        b,m,adj,_=graph(z)
        beta=cuts(z)[0]
        for i,p,r in sites(z,q):
            gap=base(z)+p-V
            if gap<=0:
                assert q>=20 and b[i]==2 and m[i]==1 and len(adj[i])==1
                assert cut(z,{i},q)==p
                j,=adj[i]
                assert m[j]==2
                if z[0] in "BL":
                    assert b[j]==1 and sorted(b[t] for t in adj[j])==[2,4]
                    gap+=cut(z,{i,j},q)
                else:
                    assert z[0]=="A" and j==1 and b[j]==2
                    k=graph(z).n if i==0 else 0
                    assert set(adj[j])=={i,k,2} and m[k]==1 and m[2]==2
                    assert b[k]==b[2]==2 and beta<=1
                    assert 2*q-Q(V-287,q)>34
                    # Fork, sibling or first trunk site uncharged.
                    for penalty in (Q((68-beta)**2,4),Q(34**2,2),
                                    Q((68-3*beta)**2,6)):
                        assert base(z)+penalty>V
                    gap+=cut(z,{i,j,k},q)+cut(z,{i,j,k,2},q)
            assert gap>0,(q,z,i,gap)
            result.append((gap,z,i))
    print("SU",q,V,"other gap",cross[0],"selected gap",*min(result))


def orthogonal(shapes,q,V,other_cap=8):
    h=Q(q,2)
    selected=[]
    extra=[]
    for z in shapes:
        b,m,adj,rho=graph(z)
        sources=[i for i,d in enumerate(b) if d==m[i]==1]
        if not sources:
            continue
        beta,c,_=cuts(z)
        n=graph(z).n
        if z[0] in "DE":
            if q<=32:
                extra.append((c-beta*n+penalty(z,q),z))
            continue
        assert z[0] in "BC" or z=="F2"
        if z=="C0" and q>=37:
            continue
        i=sources[0]  # B and C each have a reflection swapping their two sources
        assert len(adj[i])==1 and (z=="F2" or i==0)
        p=cut(z,{i},h)
        extra.append((c-beta*n+p,z))
        if z[0]=="B":
            assert b[-3:]==[1,2,1] and b[-4]==4 and b[:2]==[1,4]
            # The fork and successive vertices as far as the last 4.
            for k in range(1,n-2):
                p+=cut(z,set(range(k+1))|{n},h)
        gap=base(z)+p-V
        if gap<=0:
            assert q>=36 and z[0]=="C" and z!="C0" and b[1]==2
            selected.append((gap,z))
            gap+=cut(z,{0,1},h)
        assert gap>0,(q,z,gap)
    if selected:
        worst,where=min(selected)
        addition,other=min(extra)
        assert addition+worst>0,(q,worst,where,addition,other)
        # If the neighbor is empty and there is only one support,
        # use the direct anomaly calculation instead.
        assert V-q*(q-1)//2<=other_cap and h>12
        direct=q*(q-15)//2-(h-Q(15,2))**2/2-other_cap
        assert direct>273
        print("SO",q,"second support gap",addition+worst,"direct floor",direct)


def verify():
    shapes=list(names(68))
    assert len(shapes)==238
    assert min((base(z),z) for z in shapes)==(Q(14941,52),"A10")
    assert all(0<cuts(z)[0]<29 for z in shapes)
    assert min(cuts(z)[1]-graph(z).n*cuts(z)[0] for z in shapes)==Q(43,2)
    de(shapes)
    for (kind,q),V in profiles().items():
        if kind=="A":
            unitary(shapes,q,V)
        else:
            orthogonal(shapes,q,V)
    print("238 shapes checked. Only the original equality case survives.")


if __name__=="__main__":
    verify()

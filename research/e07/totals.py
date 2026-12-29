"""Count unfiltered and arithmetic classes without hard-coded component sizes."""
from collections import Counter
from functools import cache
from direct import segments
from lower import all_polygons
from pairing import lattice
from propagate import diagram
from chambers import atlas


@cache
def passes(d,r,s):
    A=atlas(d,r)
    if r==3:
        return all(not x or A.links[s][i] in oriented(d+x) for i,x in enumerate(A.names[s]))
    return all(not x or passes(d+x,r-1,A.links[s][i]) for i,x in enumerate(A.names[s]))


@cache
def oriented(d):
    from links import dihedral
    return set().union(*(dihedral(w) for w in lattice(d)))


def totals():
    entire=Counter()
    restricted=Counter()
    for d in range(10,2,-1):
        n=11-d
        row=[((n+1)*(n+2)//2,len(set(segments(d))))]
        if n>=2:
            row.append((len(all_polygons(d)),len(lattice(d))))
        for r in range(3,n+1):
            A=atlas(d,r)
            C=list(A.components())
            ok=sum(all(passes(d,r,i) for i in part) for part in C)
            assert ok==len(list(diagram(d,r)))
            row.append((len(C),ok))
        for i,(x,y) in enumerate(row,1):
            entire[i]+=x
            restricted[i]+=y
        print(d,*[str(x)+'/'+str(y) for x,y in row], flush=True)
    print('all',list(entire.values()), sum(entire.values()))
    print('lattice',list(restricted.values()),sum(restricted.values()))


if __name__=='__main__':
    totals()

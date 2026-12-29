"""Check the sign obstruction directly from D13's list of rates."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"d13"))
from frames import support


def gap(n,h,w,B):
    # A negative integral entry would leave absolute sum at least h*w+1
    # for the remaining blocks with total degree at most n-1.
    assert (h*w).denominator==1
    diff=(h*w+1)**2-(n-1)*(B-1)
    assert diff>0
    return int(diff)


if __name__=="__main__":
    rows=list(support())
    gaps=[]
    for f in rows:
        for k,w in zip(f.k,f.weights):
            gaps.append(gap(f.n,k,w,k*(k+2)))
        if f.mixed:
            gaps.append(gap(f.n,2,f.s,4))
    assert len(rows)==51
    print(len(rows),"frames,",len(gaps),"active marks, minimum gap",min(gaps))

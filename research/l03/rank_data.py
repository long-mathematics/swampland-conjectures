"""Optional cross-check of rank annotations in the published LST data.
Pass the directory in clusters.md. No catalog is used in the upper bound.
"""
import csv
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"l04"))
from catalog_crosscheck import graph, unpack

ranks={"e8":8,"e7":7,"e7'":7,"e6":6,"f4":4,"g2":2,
       "so(7)":3,"so(8)":4,"su(2)":1,"su(3)":2}


def read_rank(s):
    if s=="0":
        return 0
    tokens=re.findall(r"[0-9]+|e7'|[efg][0-9]|s[ou]\([0-9]+\)|[()+]",s)
    assert "".join(tokens)==s.replace(" ","")
    seq=iter(tokens)
    def group(nested):
        total=0
        while True:
            t=next(seq)
            c=1
            if t.isdecimal():
                c=int(t)
                t=next(seq)
            total+=c*(group(True) if t=="(" else ranks[t])
            end=next(seq,None)
            if end!="+":
                assert end==(")" if nested else None)
                return total
    return group(False)


def geometry(tree):
    b,nbr=graph(tree)
    total=0
    for i,d in enumerate(b):
        if d==2:
            total+=int(any(b[j]==3 for j in nbr[i]))
        elif d==3:
            total+=[2,2,3,4][sum(b[j]==2 for j in nbr[i])]
        else:
            total+={1:0,4:4,5:4,6:6,7:7,8:7,12:8}[d]
    return total,12 in b


def main(folder):
    counts=[0,0]
    biggest=(0,)
    for n in range(1,193):
        with (folder/f"TH{n:03d}.tsv").open() as file:
            rows=csv.reader(file,delimiter="\t")
            next(rows)
            for row in rows:
                R,E=geometry(unpack(row[3]))
                assert R==read_rank(row[5]),(n,row[:6],R)
                counts[E]+=1
                D=int(row[4])
                assert 20*D>=12*(R+n)
                if not E:
                    assert D>=R+n
                biggest=max(biggest,(R+n,n,row[0],row[1]))
    assert sum(counts)==12762
    print("Rank checks without and with E:",counts,"maximum R+n:",biggest)


if __name__=="__main__":
    main(Path(sys.argv[1]))

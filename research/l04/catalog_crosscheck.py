"""Optional independent data check. Pass the path to the LST/data directory
from SungminJeon/SCFT-LST-SUGRA-bases at 6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4.
No network calls. These data are not inputs to the upper bound.
"""
import csv
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def unpack(field):
    return json.loads(field.replace("{","[").replace("}","]"))


def graph(tree):
    b, adj = [], []

    def visit(node):
        if type(node) is int:
            b.append(node)
            adj.append([])
            return len(b)-1
        vertices = [visit(x) for x in node]
        for i,j in zip(vertices,vertices[1:]):
            adj[i].append(j)
            adj[j].append(i)
        return vertices[-1]

    visit(tree)
    return b,adj


def verify(row,m):
    b,nbr = graph(unpack(row[3]))
    mult = unpack(row[7])
    assert len(b)==len(mult)==m+1 and min(mult)>0
    assert all(b[i]*mult[i]==sum(mult[j] for j in js) for i,js in enumerate(nbr))
    assert sum((2-d)*n for d,n in zip(b,mult))==2
    rewards = {1:0,2:0,4:28,5:52,6:78,7:105,8:133,12:248}
    current = {1:0,4:40,5:52,6:60,7:70,8:70,12:80}
    cost, y = [],0
    arms = {i:sum(b[j]==2 for j in nbr[i]) for i,d in enumerate(b) if d==3}
    for i,d in enumerate(b):
        other = [j for j in nbr[i] if b[j]!=1]
        y += [8,9,11,13][arms[i]] if d==3 else rewards[d]
        if d==2:
            heads = [j for j in other if b[j]==3]
            assert len(heads)<=1 and all(b[j] in (2,3) for j in other)
            if heads:
                h = heads[0]
                assert arms[h]==1 or len(other)==1
                assert all(j==h or all(b[k]!=3 for k in nbr[j]) for j in other)
            cost.append(10 if heads else 0)
        elif d==3:
            assert all(b[j]==2 for j in other)
            cost.append([20,28,35,40][arms[i]])
        else:
            assert d==1 or not other
            cost.append(current[d])
    assert all(sum(cost[j] for j in nbr[i])<=80 for i,d in enumerate(b) if d==1)
    assert 29*m-y==int(row[4])
    assert 45*y<=1237*m and (12 in b or 2*y<=51*m)
    return y


def main(folder):
    count=vertices=0
    best=(Q(0),)
    for m in range(1,193):
        with (folder/f"TH{m:03d}.tsv").open() as f:
            rows = csv.reader(f,delimiter="\t")
            next(rows)
            for row in rows:
                try:
                    y=verify(row,m)
                except Exception as err:
                    raise AssertionError((m,row[:3],row[3])) from err
                best=max(best,(Q(y,m),m,row[0],row[1]))
                count+=1
                vertices+=m+1
    assert count==12762 and vertices==598484 and best[:2]==(Q(1237,45),90)
    print("Checked",count,"supports and",vertices,"vertices. Highest reward/cost:",best)


if __name__=="__main__":
    main(Path(sys.argv[1]))

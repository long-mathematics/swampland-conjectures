"""Verify the exact six-term optimum using both field and rational ranks."""
import csv
from collections import Counter
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from audit_six import pattern, rank, bound
from verify_five import (phases, weight, minimum_charge, lifts, exact_rank,
                         graph, check_witness, check_cycles, INDEX, mul, period_factor)
from verify_tadpole import orbits

here = Path(__file__).resolve().parent
for size,supports in orbits():
    least = min(minimum_charge(phases(s), tuple(map(weight,s))) for s in supports)
    assert least == (16,16,12,16)[size-1]
with (here.parent/'five_term_results.csv').open() as f:
    assert min(int(row['charge']) for row in csv.DictReader(f)) == 20

witness = {'111223':(-1,1), '112132':(-1,-1), '112312':(-1,-1),
           '113221':(-1,1), '221221':(0,-1), '222112':(0,-1)}
check_witness(*check_cycles(),witness,24)
labels = [tuple(map(int,key)) for key in witness]
s = tuple(INDEX[v] for v in labels)
z = tuple(mul(period_factor(v),a) for v,a in zip(labels,witness.values()))
assert rank(pattern(s),s,z) == exact_rank(graph(s),s,z) == 76

with TemporaryDirectory() as tmp:
    exe = str(Path(tmp)/'six29')
    source = (here/'six.cpp').read_text()
    assert source.count('64*26') == 1
    run(['g++','-O3','-std=c++17','-x','c++','-','-o',exe],
        input=source.replace('64*26','64*29'),text=True,check=True)
    lines = run([exe],check=True,stdout=-1,text=True).stdout.splitlines()
assert [l for l in lines if int(l.split()[-1]) <= 26] == (here/'six.txt').read_text().splitlines()
assert len({tuple(l.split()[:6]) for l in lines}) == len(lines) == 670

hist, maxima, passed, results = (Counter() for _ in range(4))
for line in lines:
    *s, orbit, m, q = map(int,line.split())
    s = tuple(s)
    rows = pattern(s)
    R = bound(rows)
    hist[q] += 1
    maxima[q] = max(maxima[q],R)
    if 6*R < 19*q:
        continue
    passed[q] += 1
    g, w = phases(s), tuple(map(weight,s))
    assert len(g)==m and minimum_charge(g,w)==q
    edges = graph(s)
    for Q,u in lifts(g,w,6*R//19):
        r = rank(rows,s,u)
        assert exact_rank(edges,s,u)==r
        assert Q.denominator==1 and r<=R and 6*r<=19*Q
        results[int(Q),r] += 1
assert hist == {12:4,16:2,18:3,24:109,28:552}
assert maxima == {12:64,16:50,18:52,24:81,28:82}
assert passed == {12:4,24:10}
assert results == {(12,26):160,(12,36):64,(20,58):768,(24,70):384,
                   (24,71):512,(24,72):512,(24,74):2688,(24,75):512,(24,76):256}
print('Verified 19/6 on exactly six terms, 5856 rank comparisons and minima through six.')


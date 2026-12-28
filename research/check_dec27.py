"""Offline checks of the archived Hexagon v1 sources and selected formulas."""
import csv
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

here = Path(__file__).resolve().parent
with (here / "hexagon-dec27-references.tsv").open(encoding="utf8") as stream:
    refs = list(csv.DictReader(stream, delimiter="\t"))
assert len(refs) == 97
seen = set()
for line in (here / "hexagon-dec27.sha256").read_text().splitlines():
    digest, name = line.split()
    path = here.parent / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    paper = path.name.removesuffix("-source.zip")
    assert paper not in seen
    seen.add(paper)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        assert [f for f in archive.namelist() if f.endswith(".tex")] == [paper + ".tex"]
        source = archive.read(paper + ".tex").decode()
    body, bib = source.split(r"\begin{thebibliography}")
    cited = {key for keys in re.findall(r"\\cite(?:\[.*?\])?\{(.*?)\}", body)
             for key in keys.split(",")}
    entries = re.findall(r"\\bibitem\{(.*?)\}", bib)
    records = [r for r in refs if r["paper"] == paper]
    assert len(set(entries)) == len(entries)
    assert entries == [r["key"] for r in records] and cited == set(entries)
    for row in records:
        item = bib.split(r"\bibitem{" + row["key"] + "}")[1].split(r"\bibitem")[0]
        for col in ("DOI", "arXiv", "repository_pointer"):
            if row[col]:
                assert row[col] in item
assert len(seen) == 9 and seen == {r["paper"] for r in refs}

# Integral of twice the segment density over the latter half.
for m in range(2, 65):
    assert 2 * (1 - Q(1, 2)**(1-m)) / (1-m) == Q(2**m - 2, m-1)

# The outermost exit is encountered first as r decreases. Test the
# two-facet cone, including vertex and nonvertex exits, in rational arithmetic.
for a in range(-8, 9):
    for b in range(-8, 9):
        if min(a, b) >= 0:
            continue
        h, q = (3, 2), (a, b)
        radius2 = max(-Q(x, y) for x, y in zip(q, h))
        for r2, sign in [(radius2 * 2, 1), (radius2, 0), (radius2 / 2, -1)]:
            v = min(x + r2*y for x, y in zip(q, h))
            assert (v > 0) - (v < 0) == sign

# Phase II. Differentiate the cubic on D-eE. The log derivative of
# the volume-normalized linear form includes the factor -1/2.
edge = Q(694, 100000)
assert edge * (24 + edge)**2 < 4
for j in range(1, 101):
    e = edge * j / 100
    x, y = 4 - e, e - 1
    vol, c = 5*x**3 + 12*x*x*y - 16*y**3, 50*x + 56*y
    assert vol == 144 - 9*e**3 and c == 144 + 6*e
    derivative = -(6/c + 9*e**2/vol) / 2
    metric = 3*e*9*144/vol**2
    assert derivative**2 / metric == (2+3*e**2)**2 / (3*e*(24+e)**2) > Q(1, 3)
print("Nine archives, 97 references and exact formula tests passed.")

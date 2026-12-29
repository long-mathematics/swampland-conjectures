"""Reproduce the exact F06 rank table with a C++17 compiler and Python 3.10+."""
import argparse
import csv
import hashlib
import os
from collections import Counter
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from newton import LABELS, write

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
import verify_tadpole as vt
import verify_five as vf
from research import audit_six as v6

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

# charge -> number of orbits, number of labelled vectors, maximum rank,
# number of orbits and number of labelled vectors attaining that maximum.
EXPECTED = {
    9: (1, 2880, 19, 1, 2880),
    12: (10, 118560, 36, 2, 14400),
    15: (8, 468480, 36, 2, 53760),
    16: (55, 2622060, 52, 12, 471600),
    17: (22, 2848320, 39, 22, 2848320),
    18: (38, 4677120, 38, 9, 1477440),
    19: (99, 64742400, 55, 8, 1244160),
    20: (1407, 516149232, 74, 1, 46080),
    21: (752, 520919040, 78, 2, 552960),
    22: (1747, 2039316480, 90, 2, 276480),
    23: (7024, 7110904320, 90, 1, 368640),
}


def record(line):
    r, n, q, *fields = line.split()
    v = [0]*180
    for z in fields:
        c, i = map(int, z.split(":"))
        assert c and 1 <= i <= 180 and not v[i-1]
        v[i-1] = c
    assert sum(x*x for x in v) == int(q)
    flux = {tuple(x+1 for x in a): (x, y)
            for a, x, y in zip(LABELS, v, v[90:]) if x or y}
    return int(r), int(n), int(q), flux


def winner(line, basis, inverse):
    """Rebuild using the original chi labels and integral cycle pairing."""
    r, _, q, flux = record(line)
    s = [vt.INDEX[a] for a in flux]
    assert len(s) == len(flux)
    # 128 A = -(2, 1+i, i)_d u. Compute 128 P A directly.
    amps = []
    diagonal = 0
    for ell, u in flux.items():
        d = ell.count(2)//2
        c = vt.mul([(-2, 0), (-1, -1), (0, -1)][d], u)
        amps.append(vt.mul(c, vt.period_factor(ell)))
        diagonal += 2**d * vt.norm(c)
    assert diagonal == 4*q
    F, H = [], []
    for n in basis:
        parts = [vt.mul(b, vt.ROOT[vt.dots(ell, n) % 4])
                 for ell, b in zip(flux, amps)]
        x, y = map(sum, zip(*parts))
        assert x % 128 == y % 128 == 0
        F.append(x//128)
        H.append(-y//128)
    assert -vt.dots(F, [vt.dots(row, H) for row in inverse]) == q
    # Fraction-free elimination without modular reduction. The common
    # 128 in the amplitudes does not affect the rank.
    rows = [{j: s.index(k) for j, k in row.items()}
            for row in vf.direct_graph(s).values()]
    assert rows == v6.pattern(s)
    assert v6.rank(rows, s, amps) == r


def check(path, save=False):
    byrank, total, five = Counter(), Counter(), Counter()
    best, full, further = [], [], []
    with path.open() as f:
        for line in f:
            r, n, q, flux = record(line)
            if q >= 24:
                assert not n and r == 91
                full.append(line)
                continue
            assert q in EXPECTED and n > 0 and 720*4096 % n == 0
            byrank[q, r] += 1
            total[q, r] += n
            if len(flux) == 5:
                five[q, r] += n
            if q <= 22 and 80 < r < 90:
                further.append(line)
            if r == EXPECTED[q][2]:
                best.append(line)
    assert [record(line)[2] for line in full] == list(range(24, 41))
    assert "".join(further) == (HERE/"other22.txt").read_text()
    assert sum(byrank.values()) == 11163 and sum(total.values()) == 10262768892
    old = Counter()
    with (ROOT/"five_term_results.csv").open() as f:
        for row in csv.DictReader(f):
            q = int(row["charge"])
            if q <= 23:
                old[q, int(row["rank"])] += int(row["labeled_vectors"])
    assert five == old and sum(five.values()) == 784800
    table = {}
    for q in sorted({q for q, _ in byrank}):
        r = max(j for t, j in byrank if t == q)
        table[q] = (sum(byrank[t, j] for t, j in byrank if t == q),
                    sum(total[t, j] for t, j in byrank if t == q),
                    r, byrank[q, r], total[q, r])
    assert table == EXPECTED
    assert max(Fraction(r, q) for q, r in byrank) == Fraction(45, 11) > Fraction(91, 24)
    assert max(r for _, r in byrank) == 90
    # Integer inequality in the proof of exactness of the rank certificate.
    assert 874**91 < 2**300 * 91**91
    print("q  orbits  labelled  max_rank  max_orbits  max_labelled")
    for q, vals in table.items():
        print(q, *vals)
    basis, inverse = vt.check_cycles()
    for line in best+full:
        winner(line, basis, inverse)
    print("Rechecked periods, charges and fraction-free ranks for", len(best+full),
          "maximizers or full-rank witnesses.")
    hist = "charge\trank\torbits\tlabelled\n" + "".join(
        f"{q}\t{r}\t{byrank[q, r]}\t{total[q, r]}\n" for q, r in sorted(byrank))
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    for file, text in [("distribution.tsv", hist), ("best.txt", "".join(best)),
                       ("ranks.sha256", digest+"  ranks.txt\n")]:
        if save:
            (HERE/file).write_text(text)
        else:
            assert (HERE/file).read_text() == text, file
    print("Ranks file SHA-256", digest)


def reproduce(work, args):
    flags = ["-std=c++17", "-O3", "-Wall", "-Wextra"]
    if args.native:
        flags.append("-march=native")
    if args.sanitize:
        flags += ["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all"]
    with (work/"input").open("w") as stream:
        write(stream)
    for src, inp, out in [("enumerate", "input", "vectors"),
                          ("canonical", "vectors", "reps"),
                          ("exact", "reps", "ranks.txt")]:
        subprocess.run([os.environ.get("CXX", "g++"), *flags, HERE/(src+".cpp"),
                        "-o", work/src], check=True)
        if src == "exact":
            with (work/inp).open("ab") as f:
                f.write((HERE/"full.txt").read_bytes())
        with (work/inp).open("rb") as f, (work/out).open("wb") as g:
            subprocess.run([work/src], stdin=f, stdout=g, check=True)
        (work/inp).unlink()
    check(work/"ranks.txt", args.write)
    if args.ranks:
        shutil.copyfile(work/"ranks.txt", args.ranks)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ranks", type=Path, help="save all rank and orbit records here")
    p.add_argument("--write", action="store_true", help="regenerate checked-in outputs")
    p.add_argument("--native", action="store_true", help="compile for the local CPU")
    p.add_argument("--sanitize", action="store_true", help="enable UBSan")
    with TemporaryDirectory() as directory:
        reproduce(Path(directory), p.parse_args())

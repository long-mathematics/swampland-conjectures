"""Summarize the conditional budgets after run.py and flat.py."""
from fractions import Fraction
from pathlib import Path
import sys

from dimensions import verify


def summarize(path):
    table = [tuple(map(int, line.split()[:3]))
             for line in Path(path).read_text().splitlines()]
    dims = verify(path)
    low = [i for i, (_, _, q) in enumerate(table) if q <= 20]
    assert len(low) == 1640 and sum(table[i][1] for i in low) == 591629052
    assert all(table[i][1] > 0 and table[i][2] > 0 for i in low)
    rank = max(table[i][0] for i in low)
    ratio = max(Fraction(table[i][0], table[i][2]) for i in low)
    assert (rank, ratio) == (74, Fraction(37, 10))
    winner = 11043
    assert [i for i in low if table[i][0] == rank] == [winner]
    assert [i for i in low if Fraction(table[i][0], table[i][2]) == ratio] == [winner]
    assert table[winner] == (74, 46080, 20)
    assert min(dims[i][0] for i in low) == 10 and dims[winner][0] == 11
    print("Budget 20:", len(low), "orbits, max rank", rank, "max rank/charge", ratio)
    print("Certified dimension at least 10 throughout and 11 at the maximum")
    for b in (28, 40):
        assert {q for r, _, q in table if q <= b and r == 91} == set(range(24, b+1))
        assert max(Fraction(r, q) for r, _, q in table if q <= b) == Fraction(45, 11)
        print("Budget", b, "full-rank witness at saturation, max rank/charge 45/11")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    summarize(Path(sys.argv[1]))

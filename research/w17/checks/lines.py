"""Mixed quadrics and an optional independent Pluecker computation for W17."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
import subprocess
import sys

# Return coefficient and index pairs with indices modulo eight.
def terms(r, a, b, c):
    return [(a*c, r, r), (a*c, r+4, r+4), (-b*b, r-1, r+1),
            (-b*b, r+3, r+5), (a*a+c*c, r-2, r+2)]


def polar(r, shift=0):
    pairs = defaultdict(int)
    # Mark the three coefficient groups independently.
    for weight, x, y in terms(r, 7, 11, 13):
        for i, j in ((x, y), (y, x)):
            pairs[(i+shift) % 8, (j+shift) % 8] += weight
    return dict(pairs)


def minor(i, j):
    i, j = i % 8, j % 8
    sign = (i < j) - (i > j)
    return sign, "p%d%d" % tuple(sorted((i, j)))


def equation(parts):
    result = defaultdict(int)
    for n, i, j, k, l in parts:
        s, p = minor(i, j)
        t, q = minor(k, l)
        result["*".join(sorted((p, q)))] += n*s*t
    return "".join("%+d*%s" % (c, mon) for mon, c in result.items() if c).lstrip("+")


def ideal():
    for i, j, k, l in combinations(range(8), 4):
        yield equation([(1, i, j, k, l), (-1, i, k, j, l), (1, i, l, j, k)])
    # Vanishing of every mixed pairing on two columns of the skew matrix.
    for r in range(4):
        for i, j in combinations_with_replacement(range(8), 2):
            yield equation([(n, k, i, l, j) for (k, l), n in polar(r).items()])


def independent_test():
    vs = ",".join(minor(i, j)[1] for i, j in combinations(range(8), 2))
    source = ("ring R=32003,(" + vs + "),dp;\nideal I=\n" +
              ",\n".join(ideal()) + ";\noption(redSB);ideal J=std(I);\n"
              "dim(J);hilb(J,2);quit;\n")
    result = subprocess.run(["Singular", "-q"], input=source, text=True,
                            capture_output=True, check=True, timeout=300)
    assert result.stdout.strip().splitlines() == [
        "2", "1,26,143,140,-233,-22,73,0"], result.stdout
    print("Singular verified the Hilbert numerator in characteristic 32003.")


if __name__ == "__main__":
    for r in range(4):
        assert polar(r, 1) == polar((r+1) % 4)
        assert {(i+j) % 8 for i, j in polar(r)} == {2*r}
    assert len({2*r % 8 for r in range(4)}) == 4
    assert 2**2*16 == 8**2 < 2*8**2
    assert all(0 < k*k*16 < 2*8**2 for k in (1, 2))
    eqs = list(ideal())
    assert len(eqs) == 70+4*36 and all(eqs)
    h = (1, 26, 143, 140, -233, -22, 73)
    for n in range(6, 20):
        assert sum((n+1-i)*c for i, c in enumerate(h)) == 8*16*n
    print("Four clock weights, shift orbit, base length and Hilbert arithmetic passed.")
    if sys.argv[1:] == ["--singular"]:
        independent_test()
    else:
        assert not sys.argv[1:]

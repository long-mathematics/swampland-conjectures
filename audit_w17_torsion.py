"""Independent checks for papers/w17-torsion-fivebranes.tex (NumPy).

Imports no project module. E8 is rebuilt from simple roots by reflections,
zero modes are counted by characters, the potential by a sum over images,
and the homology by a Smith normal form.
"""
import itertools
from math import gcd
import numpy as np

# Bourbaki-type simple roots, doubled to stay integral.
SIMPLE = np.array([[1, -1, -1, -1, -1, -1, -1, 1], [2, 2, 0, 0, 0, 0, 0, 0], [-2, 2, 0, 0, 0, 0, 0, 0],
                   [0, -2, 2, 0, 0, 0, 0, 0], [0, 0, -2, 2, 0, 0, 0, 0], [0, 0, 0, -2, 2, 0, 0, 0],
                   [0, 0, 0, 0, -2, 2, 0, 0], [0, 0, 0, 0, 0, -2, 2, 0]])


def roots():
    C = SIMPLE @ SIMPLE.T//4
    assert round(np.linalg.det(C)) == 1 and (np.diag(C) == 2).all()
    seen = {tuple(r) for r in SIMPLE}
    todo = list(seen)
    while todo:
        r = np.array(todo.pop())
        for s in SIMPLE:
            q = tuple(r-(r @ s)//4*s)
            if q not in seen:
                seen.add(q); todo.append(q)
    assert len(seen) == 240
    return np.array(sorted(seen))


R = roots()
V30 = np.array([10, -10, 0, 0, 0, 0, 0, 0])         # 30 V0
W30 = np.array([0, 0, 10, 10, 20, 0, 0, 0])         # 30 W
U30 = np.array([-33, -27, -39, 21, 9, 3, 27, 3])    # 30 (V0+a)


def phases(v30):
    p = R @ v30
    assert (p % 2 == 0).all()
    return (p//2) % 30                                # in thirtieths


def multiplicity(v30, target):
    """Multiplicity of exp(2 pi i target/30) in Ad on the 248 by a character sum."""
    t = phases(v30)
    tot = sum((8+np.exp(2j*np.pi*k*t/30).sum())*np.exp(-2j*np.pi*k*target/30) for k in range(30))/30
    assert abs(tot-round(tot.real)) < 1e-8
    return round(tot.real)


def components(sub):
    """Types of the simply laced root system given by a set of doubled roots."""
    G = sub @ sub.T//4
    left, out = set(range(len(sub))), []
    while left:
        comp, todo = set(), [left.pop()]
        while todo:
            i = todo.pop(); comp.add(i)
            for j in list(left):
                if G[i, j]:
                    left.discard(j); todo.append(j)
        c = sorted(comp)
        out.append((np.linalg.matrix_rank(sub[c]), len(c)))
    return sorted(out)


def gauge():
    a0 = [(multiplicity(V30+f*W30, 10), multiplicity(V30+f*W30, 20)) for f in range(3)]
    assert a0 == [(57, 57), (84, 84), (84, 84)]
    assert all(multiplicity(U30+f*W30, x) == 0 for f in range(3) for x in (10, 20))
    assert multiplicity(0*U30, 10) == multiplicity(0*U30, 20) == 0
    gap = min(min(abs((p-x+15) % 30-15) for p in phases(U30+f*W30) for x in (10, 20)) for f in range(3))
    assert gap == 2                                    # 2/30=1/15
    w = phases(W30) % 30 == 0
    assert components(R[(phases(V30) == 0) & w]) == [(2, 6), (5, 30)]
    assert components(R[(phases(U30) == 0) & w]) == [(2, 6), (5, 40)]
    # A field fixed by h commutes with h^3, whose centralizer has integral W pairing.
    K = (phases(3*U30) == 0)
    assert (phases(U30)[K] == 0).all() and (phases(W30)[K] == 0).all()
    print("Characters reproduce 57,84,84 and no size zero mode at the chosen holonomy; gap 2/30")
    print("Surviving algebras: SU(3)+SU(6)+U(1) at a=0, SO(10)+SU(3)+U(1) at the chosen holonomy")


def smith(M):
    M = [list(map(int, r)) for r in M]; d = []
    while M and any(any(r) for r in M):
        i, j = min(((i, j) for i, r in enumerate(M) for j, x in enumerate(r) if x), key=lambda p: abs(M[p[0]][p[1]]))
        p = M[i][j]; clean = True
        for a in range(len(M)):
            if a != i and M[a][j]:
                q = M[a][j]//p; M[a] = [x-q*y for x, y in zip(M[a], M[i])]; clean &= M[a][j] == 0
        for b in range(len(M[0])):
            if b != j and M[i][b]:
                q = M[i][b]//p
                for r in M: r[b] -= q*r[j]
                clean &= M[i][b] == 0
        if clean:
            d.append(abs(p)); M = [[x for b, x in enumerate(r) if b != j] for a, r in enumerate(M) if a != i]
    return d


def homology():
    # pi_1: translations e1,f1 (plane 1), e2,f2 (plane 2) and g with g e g^-1 = rotated e.
    th = np.array([[0, -1], [1, -1]]); thb = np.linalg.matrix_power(th, 2)
    A = np.zeros((4, 5), int)                          # columns e1 f1 e2 f2 g
    A[:2, :2] = (th-np.eye(2, dtype=int)).T
    A[2:, 2:4] = (thb-np.eye(2, dtype=int)).T
    d = smith(A)
    assert sorted(d) == [1, 1, 3, 3] and A.shape[1]-len(d) == 1
    # [D_f]-[D_f'] is the class of (w-1)c in Z[w]/(w-1), c=(1+2w)/3 the fixed-point difference.
    w = np.exp(2j*np.pi/3); c = (1+2*w)/3
    z = (w-1)*c
    b = round(z.imag/w.imag); a = round((z-b*w).real)
    assert abs(z-(a+b*w)) < 1e-12 and (a+b) % 3 != 0  # a+bw lies in (1-w) iff a+b=0 mod 3
    assert abs(w*c-c-z) < 1e-12
    print("H_1(X)=Z+Z_3+Z_3; the fibre difference is a nonzero torsion class of order three")


def images(c, Rc=26.0):
    """Second derivatives and barrier of the five-dimensional Green function on R^2xT^2xS^1."""
    w = np.exp(2j*np.pi/3); n = int(Rc*1.3)+2; m = int(Rc/c)+2
    I, J, M = np.meshgrid(np.arange(-n, n+1), np.arange(-n, n+1), np.arange(-m, m+1), indexing="ij")
    z = I+J*w+(1+2*w)/3; y = M*c
    r2 = abs(z)**2+y**2; k = r2 < Rc**2
    z, y, r2 = z[k], y[k], r2[k]; r = np.sqrt(r2); vol = np.sqrt(3)/2*c; N = 1/(8*np.pi**2)
    tail = 4*np.pi/(vol*Rc**2)*N                       # directions along the image lattice
    f = lambda q: N*(15*q*q/r**7-3/r**5).sum()
    gyy, gzz = f(y)+tail, (f(z.real)+f(z.imag))/2+tail
    gxx = N*(-3/r**5).sum()-3*N*4*np.pi/(vol*2*Rc**2)
    r2h = abs(z)**2+(y+c/2)**2
    bar = N*(1/r**3-(1/r2h**1.5+1/(abs(z)**2+(y-c/2)**2)**1.5)/2).sum()
    # expansion of the shifted sum at large radius averages to -(c/2)^2/2 times 2/r^5
    bar -= (c/2)**2/2*tail
    return bar, gyy, gxx, gzz


def potential():
    ref = {0.5: (.00457, -.3620, -3.1856, 3.3666), 1.0: (.06413, -1.4585, -2.0918, 2.8210),
           2.0: (.16621, -1.8188, -1.9017, 2.8111)}
    for c, x in ref.items():
        v = images(c)
        assert all(abs(a-b) < 2e-3*max(1, abs(b)) for a, b in zip(v, x)), (c, v, x)
    print("Image sums reproduce the barrier and all second derivatives")
    # Pull along the pinned direction against its twist mass, M theory units, equal scales L.
    # m^2 = -8 (2 pi)^3 l^3 G_zz/(2 pi R)^5 for the relative mode, against (2 pi/(3 l_s))^2.
    q = 8*(2*np.pi)**3*2.8210/(2*np.pi)**5*(3/(2*np.pi))**2
    print("Destabilizing pull / twist mass squared = %.3f (l_11/R)^3 at R=l_s, full circle 2 pi R" % q)
    assert q < 1


def lattice():
    """Read the stored runs. An instanton of size r has peak density 48/r^4, and
    the predicted twist energy of the pair is 2 (pi t0/l)^2 r^2. The pair starts as
    a zero mode at t0=0, so the added phase t0 is the mismatch at both fibres."""
    text = open("w17-twisted-tube-output.txt").read().split("\n## ")[1:]
    ratios = []
    for block in text:
        head, *rows = block.splitlines()
        size = int(head.split("N=")[1].split()[0])
        flux = np.sqrt(3)/2*size**2
        data = [dict(x.split("=") for x in r.replace("twist part", "twist").split() if "=" in x)
                for r in rows if "sweep" in r and ("core=" in r or "emax=" in r)]
        peak = [float(d.get("core", d.get("emax"))) for d in data]
        if "release: " in block and "delta=0.0000" not in block and size > 12:
            info = dict(x.split("=") for x in next(r for r in rows if r.startswith("release: ")).split() if "=" in x)
            t0, ell, rho = float(info["t0"]), float(info["ell"]), float(info["rho"])
            sweeps = [int(r.split()[1]) for r in rows if r.startswith("  sweep")]
            assert float(data[-1]["E"]) < .1*flux/(np.pi*rho**2)      # class lost by collapse
            for n, d, p in zip(sweeps, data, peak):
                if n >= 50 and p > 1:
                    r2 = np.sqrt(48*np.sqrt(3)/2/p)
                    ratios.append(float(d["twist"])/(2*(np.pi*t0/ell)**2*r2))
            k = [p for n, p in zip(sweeps, peak) if 30 <= n and p > 1]
            assert all(a < b for a, b in zip(k, k[1:]))                  # the core sharpens
        elif size > 12:
            late = [p for d, p in zip(data, peak) if int(d.get("sweep", 0)) >= 10]
            assert len(late) > 5 and all(a >= b for a, b in zip(late, late[1:]))  # spreads
    assert min(ratios) > .65 and max(ratios) < .95 and len(ratios) == 7
    print("Stored lattice runs: collapse with a gap, spreading without; twist energy / prediction %.2f to %.2f"
          % (min(ratios), max(ratios)))


if __name__ == "__main__":
    gauge(); homology(); potential(); lattice()

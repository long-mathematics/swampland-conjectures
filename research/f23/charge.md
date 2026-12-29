# Dwork sextic with the physical charge bound

Let $X_m$ be the smooth sextic $\sum x_i^6=m\prod x_i$,
$a=m^6$, $m=6s$. As in [the shifted flux calculation](../f24/README.md)
use $G$ primitive of type $(2,2)$ with $G+15h^2/2$ integral and
$Q(G,G)/2\le435/4$. Write $A$ for the product-one diagonal
average. No mass rank or equivalence under automorphisms is
imposed.

**Stronger result for mixed flux.** The [full complex cover](mixed.md)
gives at most three values of $a$ over all complex parameters,
even without comparison. They are real. It also removes the
rationality condition from the exact list in (3) under transport,
or for algebraic invariant projections. The arithmetic route
below is a separate check in the rational case.

**Further restrictions.** The [full character calculation](lifts.md)
removes $|k|=15$ at the positive centre and $|k|=5$ at the negative
centre from the earlier table below. This holds on the whole disks.

## Result, pending independent audit

1. At **every complex** parameter with a flux as above, $|m|<10^6$.
   This is an unconditional [cusp exclusion](cusp.md) using
   certified enclosures and exact rational tests.
2. At **every complex** parameter the [global period exclusion](global.md)
   leaves only $G=\pm F$ at Fermat for purely invariant flux.
   At the three non-Fermat parameters in the [Frobenius table](frobenius.md),
   the [period and lattice proof](periods.md) restricts the projection
   of any mixed solution. The [character calculation](blocks.md)
   excludes mixed flux at the first of these. These statements
   require no conjectural inputs.
3. Assume the [all-prime transport hypotheses](README.md), for
   instance the specified dyadic results of Goel and the affine
   input for Barez's transport. **For rational $a$**, without an
   imposed size limit, the only remaining parameter
   possibilities in this coordinate are
   $a=0,1000000,-23887872000$.
   The table below lists necessary possibilities for the two
   non-Fermat cases, not existence assertions.
4. The same rational-parameter exclusions hold for **algebraic**
   fluxes without the new transport assumptions. Here algebraic
   means a rational linear combination of cycle classes.

| $a$ | Primitive vector $p$ in $K$ for the possible projection | Required $AG$ | Possible $|k|$ |
|---|---|---|---|
| $1000000$ | $(83,40,27,20,13)$ | $k\,b(p)/2$ | 3, 9, 15 |
| $-23887872000$ | $(681,512,393,288,169)$ | $k\,b(p)/2$ | 1, 3, 5 |

Use the [specified paths](periods.md#3-the-possible-invariant-direction)
and the basis of the [projected lattice $K$](../f24/lattice.md).
Rotating $m$ by a sixth root just changes the coordinate
identification.

Indeed $AG\ne0$ by the half-integral pairing. Comparison gives
integrality of $m$ by the [pole obstruction](pole.md), and
hence $a\in\mathbb Z$ if $a$ is rational. By (1) of this
result, $|a|<10^{36}$, so the [arithmetic sieve](frobenius.md)
applies. Then (2) gives the list. At Fermat the invariant
shift consists exactly of odd multiples of $F$, which has
charge $243/4$, so only the two signs fit. For algebraic
classes all uses of transport here follow from conjugation
of algebraic cycles.

Without rationality of $a$, under the same transport hypotheses
$m$ is an algebraic integer and every archimedean conjugate
has modulus below $10^6$. Indeed conjugates of the rational
Hodge vector $G$ are again Hodge, preserve the square and
primitivity, and preserve the shift by integral comparison at
every prime. Apply the cusp exclusion to each. This gives a
height bound without a degree bound.

## Checks and limits

The scripts run from this directory with python-flint 0.8.0
and assertions enabled. No input files or network access are
required once the software is available.

~~~sh
python3 periods.py
python3 blocks.py
python3 cusp.py
python3 compact.py
python3 exterior.py
~~~

* [periods.py](periods.py) computes the invariant period matrix,
  verifies the minor bounds for two different norm caps and
  checks the exact lattice and pairing arithmetic.
* [blocks.py](blocks.py) applies the period recurrence to
  noninvariant characters. Integer basis reduction is used only
  to propose a matrix. Its determinant, lattice equality and
  inequalities excluding other directions are checked.
* [cusp.py](cusp.py) computes the integral monodromy, estimates
  the connection coefficients and checks 3284 final cases.
* A further run changed the 832, 896 and 768 bit precisions to
  1088, 1152 and 1024, increased truncation orders from 240,
  260 and 235 to 292, 318 and 285, changed the path to 10 to
  pass through $4+3i,8+3i$ and raised the integer scaling in
  the character test from $10^{30}$ to $10^{35}$. It gave the
  same vectors up to signs, the same exclusions and the same
  final integer gap.

See [the global check](global.md#5-reproduction-and-scope) for
the last two scripts and their separate reruns.

A candidate surviving ball arithmetic need not be Hodge. A
projected vector passing the stated congruences need not admit
a full integral lift of the required charge. The external
comparison hypotheses and this research argument have not
received an independent mathematical audit.

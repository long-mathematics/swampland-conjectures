# E07 · A tower section criterion in all ranks

29 December 2026. Research draft, independent adversarial review pending.
[Polygon proof and source comparison](polygons.md) · [Maximal model](model.md) · [Finite propagation](propagate.py)

## Statement

Let $3\le d\le9$, $1\le r\le N=11-d$ and $c=1/(d-2)$.
Take the [fixed complete frame hypotheses](README.md) at rank $r$,
with the two dimension caps unchanged. A mark is a KK vector $K$
of label $n$ and norm squared $c+1/n$, or an oscillator $S$ of
norm squared $c$. In either case the inner product of distinct
marks in one chamber is $c$. For any two marks put
$q(X,Y)=c-\langle X,Y\rangle$.

Let $P$ be the maximal rank-$N$ hull in the [Picard model](model.md).
Call a section by a linear space $U$ **good** if
$\pi_U P=P\cap U$, using orthogonal projection.
We classify marked fans up to isometry, ignoring all additional data
of a theory.

**Theorem.** The following are equivalent for such a fan.

1. Its marked hull is isometric to a good section of $P$ with the
   given frame marks on the section.
2. The following three tests hold for all distinct pairs of marks.

| Pair | Required integers |
|---|---|
| $K_i,K_j$ | $n_i q(K_i,K_j)$ and $n_j q(K_i,K_j)$ |
| $S,K$ | $2q(S,K)$ |
| $S,S'$ | $4q(S,S')$ |

For rank at least two, it even suffices to test the pairs **within
each transverse polygon** obtained by projecting away a common
face of $r-2$ KK generators. A realizing subspace can always be
chosen as the fixed space of a subgroup of the maximal fan's duality
symmetries in these ranks.

The geometry has 115 classes in this range, 85 above rank one.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|9|1|1| | | | | | |
|8|2|2|1| | | | | |
|7|2|2|1|1| | | | |
|6|4|4|3|1|1| | | |
|5|4|5|3|2|1|1| | |
|4|8|9|7|4|2|1|1| |
|3|9|11|8|6|3|2|1|1|

For $d=10$ the same arithmetic tests leave just KK/oscillator and
oscillator/oscillator, realized respectively in IIA and IIB. These
are separate one-dimensional models.

**Physical scope.** [Etheredge, v2, (2.2), (2.12)–(2.14)](https://arxiv.org/pdf/2505.10615v2)
gives the radion and dilaton lattice inputs motivating the tests.
Use the particle index one for a KK mode and the string tension
vector $2S$ for an oscillator. This theorem only needs the displayed
pair conditions. In particular, the lattice-constrained tower
classification requires no further search for a toroidal realization.
It does not show that all quantum gravity theories have such a
lattice, that the same realization matches brane degeneracies or
other fields, or that an arbitrary asymptotic limit gives a fixed fan.
The [asymmetric examples](rank3.md) already preclude deriving all
the pair conditions from the geometric rules alone.

## Necessity

The frame hull has the marked boundary prescribed by the chambers.
The convexity proof in the [sphere construction](rank3.md) works
in any rank at least two. Every KK mark is an exposed vertex, since
its own linear functional strictly decreases toward each neighbor.
Convexity makes this strict local maximum unique globally. An
oscillator touches the centered ball of squared radius $c$ on
a support plane. The endpoint assertions in rank one are immediate.

A boundary point in a section is a boundary point of the ambient
hull. In $P$ the pure facets have distance $3/\sqrt{N(d-2)}$
from zero, strictly greater than $\sqrt c$. Thus a marked oscillator
in the section is an ambient oscillator $p(F)/2$, where $F$ is an
integral ruling class. Here $p$ is orthogonal projection off $a$
as in the model.

Let $v$ be a KK mark in the good section. A linear functional of
$U$ exposing $v$ exposes a face of $P$ projecting to $v$. This face
contains $v$ by goodness. Thus $v$ is perpendicular to all its
differences and is its closest point to zero. A full cross-polytope
facet would give an oscillator. Every other proper face is a simplex
of mutually disjoint line classes. Its closest point is the average
of its marks by the Gram rule. Averaging $n$ such marks gives
squared norm $c+1/n$, so the face size is exactly the KK label.

For a KK pair average the first mark over its $n_i$ line classes
and represent the second by any one line in its projecting face.
The pairing is unchanged, since the first mark lies in $U$. For
ambient marks the values of $q$ are respectively the intersection
numbers $ll'$, $Fl/2$, and $FF'/4$. This proves all three integrality
assertions, with the reverse orientation giving the other KK integer.

Projection along a KK face subtracts a common vector from the marks
in its star and subtracts its squared norm from $c$. Thus it preserves
$q$ and the labels. In particular the global tests imply the
transverse ones.

## From polygon data to all chambers

For an ordered pair $x,y$ write $W(D;x,y)$ for the cyclic
orientations of the allowed [lattice polygons](polygons.md) starting
with $x,y$ at positions $0,1$ in dimension $D$. Write 0 for an
oscillator. The following are finite properties of the 34 polygons,
also checked in [propagate.py](propagate.py).

* If $x,y>0$ the following label $w_2$ is unique whenever the set
  is nonempty.
* For $x=0$ the preceding label $w_{-1}$ is $y$. Once $w_2$ is
  specified, $w_{-2}$ is unique.

In a pure chamber with sorted labels $a$ set $t=d+\sum a_i$.
To replace $x$ across a wall keep any other $y$ in the transverse
plane. Projecting the others out gives $D=t-x-y$. Require a
nonempty word set and the same following label for every such
choice of $y$. This gives each adjacent chamber uniquely by the
first property.

For a mixed chamber use the same $t$ with the zero included.
Record also the label $b$ of the ray replacing the oscillator
across its opposite wall. For each finite $y$ require a word in
$W(t-y;0,y)$ with $w_2=b$. Crossing the wall that removes $y$
then replaces it by another $y$ and updates $b$ to $w_{-2}$.
Across the wall removing the oscillator insert $b$ itself. Any
new mixed chamber entered across its all-KK wall remembers the
departing label as its new $b$. These rules are deterministic,
including repeated labels. At no point does one need to choose an
unconstrained continuation at a string vertex.

[The finite check](propagate.py) takes every sorted label tuple
allowed by the caps, adds the possible records $b$, and implements
these transitions. It checks that all transitions remain on the
list and reverse. Its connected components give an upper bound.
Indeed in a fixed component an initial record propagates to every
other record. Given two fans in that component, match an initial
chamber with the same record by its Gram matrix. Each next ray
is fixed by its length and pairings with the wall and the choice
of side. Connectivity of the actual chamber graph gives global
agreement. Also one fan cannot contain records from different
components.

## A torus witness in every component

A fixed space gives a good section by averaging over a finite
symmetry group. Its induced fan satisfies the frame hypotheses by
[orbit averaging on cones](circles.md). Thus it satisfies the
arithmetic tests by necessity. Each component in the computation
contains a record of one of the following types.

* **Pure, $t=11$.** Partition the $N$ seed KK circles into blocks
  of the listed sizes and take invariants of the within-block
  permutations.
* **Pure, $t\le8$.** Do the same on the used circles. On at least
  three unused circles impose every permutation and a triple
  reflection. A fixed vector has equal coordinates on the unused
  circles and their chosen triple sum is zero. Hence precisely
  their coordinates vanish.
* **Mixed, $t\le8$.** Take an oscillator and the positive sign
  chamber in its transverse orthants. On the used axes impose
  within-block permutations. There are at least two unused axes.
  Impose double sign flips on these, forcing every unused
  coordinate to vanish. The finite check verifies that $b$ here
  has a unique value.
* **Mixed, $t=10$, all blocks even.** Use all transverse axes,
  with the sign pattern even for $b=1$ and odd for $b=0$.
  Conjugate each within-block permutation by that diagonal sign
  pattern. This is a permutation with an even number of sign
  changes, available in the oscillator stabilizer. The all-KK wall
  of the chosen chamber has a pure neighbor in even parity and a
  mixed neighbor in odd parity by the [maximal sign rule](README.md).
  The neighbor's missing ray is fixed, since the common wall and
  the chosen side are preserved. This gives the required $b$.

These spaces have dimension equal to the number of listed marks.
For the mixed cases use the oscillator plus one direction per
transverse block. For any used chamber the interior of the
prescribed orbit-average cone is present in the fixed fan.
The constructions give existence for every component and finish
the proof above rank one.

## Rank one and reproduction

Rank one only requires trying the two endpoint labels and
$q=c+\sqrt{s_xs_y}$, where $s_n=c+1/n$ and $s_0=c$.
[direct.py](direct.py) checks rationality by integer square roots.
[sections.py](sections.py) realizes every surviving pair by taking
a line through one KK block average or an oscillator. The opposite
extreme is computed from the minimum pairing against all ambient
lines. The average of the minimizing marks is checked to have
the norm of its projection. It therefore lies on the chosen line
and certifies goodness. The script also gives a second direct
projection test for all 34 planes.

Run with assertions enabled, from the repository root.

~~~sh
python3 research/e07/lower.py
python3 research/e07/angle_check.py
python3 research/e07/pairing.py
python3 research/e07/direct.py
python3 research/e07/frame_change.py
python3 research/e07/sections.py
python3 research/e07/propagate.py
~~~

The last script prints one seed per component. Each row gives
dimension, rank and count followed by the seeds. A slash introduces
$b$ after a mixed tuple. All programs use only the Python standard
library.

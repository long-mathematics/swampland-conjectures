# E07 · Classification of complete fixed tower fans

29 December 2026. Research draft, independent adversarial audit pending.
[Definitions](README.md) · [Section theorem](section-theorem.md) · [Exact checks](#checks)

Fix $3\le d\le10$ and rank $1\le r\le11-d$. Impose the
[fixed complete frame rules](README.md) with no extra symmetry
or lattice condition. In particular the marked rays form a complete
face-to-face simplicial fan. Each cone has at most one oscillator.
The two dimension caps remain $11-d$ and $10-d$ for pure and mixed
chambers respectively. Identify fans by isometry preserving their marks.

**Theorem.** There are 826 geometries. Of these, 117 satisfy the
three [arithmetic pair tests](section-theorem.md). For $3\le d\le9$
the second number in each cell counts precisely the geometries
realized by good sections of the maximal torus model. In $d=10$ the
two realizations are IIA and IIB. The first number counts all fans
under the fixed frame hypotheses.

| $d$ | Rank 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|10|3/2| | | | | | | |
|9|6/1|1/1| | | | | | |
|8|10/2|2/2|1/1| | | | | |
|7|15/2|2/2|1/1|1/1| | | | |
|6|21/4|11/4|3/3|1/1|1/1| | | |
|5|28/4|25/5|5/3|2/2|1/1|1/1| | |
|4|36/8|93/9|22/7|6/4|2/2|1/1|1/1| |
|3|45/9|397/11|55/8|18/6|5/3|2/2|1/1|1/1|
|All|164/32|531/34|87/23|28/14|9/7|4/4|2/2|1/1|

The remaining 709 geometries fail the indicated test for torus
sections or, in ten dimensions, the pair condition on the two-KK
segment. Their exclusion from **all** physical theories would need
a physical argument. A count of geometries says nothing about the
multiplicity of theories with a given geometry. Throughout, we count
the frame complex, including oscillator marks in facets.

## Low ranks and input to the computation

In rank one the two endpoints can be any multiset of size two
from $12-d$ labels including the oscillator. In rank two see
[the two angle enumerations](polygons.md). For rank three see
[the oriented records and sphere certificates](complete3.md).
The rank-four and higher enumeration below uses those verified
spheres as its input. The earlier [maximal](README.md) and
[near-maximal](deficit.md) proofs also determine most higher-rank
entries without this search.

## Higher-rank upper bound

The finite computation is in [chambers.py](chambers.py). In this
section 0 denotes the oscillator. Work with **ordered** chambers.
An $i$-step replaces the mark in slot $i$ by the one across the
opposite wall. Reordering slots acts on such chambers. The type of
an ordered chamber includes its entire marked fan with that chamber
distinguished, up to isometry respecting its ordering.

Two ordered chambers in known fans have the same type precisely
when their label tuples agree after every finite sequence of steps.
Necessity follows by isometry. For sufficiency match initial vectors
by their Gram matrix, then use the following observation at each
step. The missing vector's length and pairings with the retained
wall are known, leaving only the choice of side. The side is fixed
by crossing. Thus agreement of labels along walks extends the initial
isometry through the connected chamber graph. The program computes
the equivalence by repeatedly splitting classes using the ordered
classes of their neighbors, starting with the ordered labels.
On the certified rank-three spheres this gives the initial transition
tables. At every higher rank the program also checks that distinct
final states can be distinguished by these label observations.

Suppose the lower ranks have been determined. In rank $r\ge4$
the following finite records bound what a fan can do.

1. Enumerate ordered labels satisfying the caps. For each KK slot
   $i$ of label $x$, choose a possible type of the ordered
   rank-$(r-1)$ link in dimension $d+x$, dropping slot $i$. Require
   that for each pair of KK slots the two projections in either order
   agree as ordered lower-rank links. In rank four the comparison
   uses the cyclic word starting at the remaining ordered pair.
   These conditions are necessary by orthogonal projection off the
   same span.
2. Across wall $i$ each retained KK link takes the corresponding
   known step. There are at least two such links. They determine
   the new label and all retained KK records. Try every allowed
   completion in the new slot. Require reciprocal steps.
3. For each pair $i,j$ the number $h$ of sectors around the common
   codimension-two face can be read in any retained KK link. There
   is at least one such link. Alternate $i,j$ for $h$ steps. The
   resulting chamber must be the starting one, with slots $i,j$
   interchanged for odd $h$. Delete transitions which cannot
   complete every such circuit. A state lacking a step is impossible.
   Iterate to stability.
4. If the step relation is still ambiguous, refine a state by
   recording one neighbor in every slot simultaneously. For slots
   $i,j$ the two chosen neighbors must connect by the remaining
   $h-2$ steps of their circuit, with the same final permutation.
   Try every tuple passing these checks. A refined transition
   must agree in both directions on the selected edge. Repeat
   the pruning and refinement.

No step discards a record arising from a fan. The ambiguous cases
and the numbers of surviving ordered records after each round are

| $d$ | $r$ | Initial and refined counts |
|---:|---:|---|
|4|4|445, 493|
|3|4|3154, 4330, 4718, 4770|
|3|5|1116, 1236, 1251, 1266|

All final relations are deterministic. The program checks permutations,
involutions, every normal circuit, its angle word and its closing
permutation. A normal circuit at a face containing an oscillator
has four right angles, since all the transverse KK directions in a
chamber are orthogonal there. Otherwise the circuit is checked against
the complete list of polygons in the projected dimension.

A component under steps and reorderings allows at most one geometry
by the Gram argument. Each fan has exactly one component because
it is connected under these operations. Distinct components cannot
describe the same fan since the final ordered states have distinct
label observations.

## Existence does not follow from local consistency alone

The verification proceeds in increasing rank. In each component test
all the transverse polygons against the [arithmetic list](polygons.md).
This can be done recursively in the KK links and is implemented in
[totals.py](totals.py). The number of components passing agrees exactly
with the independently constructed [torus models](section-theorem.md)
in each cell. Each such model has to occupy a passing component.
The upper bound of one per component makes this a bijection.

There are 16 other components in ranks four and higher. They are
constructed directly by [develop.py](develop.py). The script makes
no inference that local closure alone produces a sphere. It works in
the Euclidean space with the Gram matrix of one chamber as coordinate
metric. Suppose a wall retains the marks $v_j$. The common projection
$p$ of the departing and arriving marks to the wall span is its
oscillator if present. Otherwise
$$
p=\frac{\sum_j n_jv_j}{d-2+\sum_j n_j}.
$$
Writing $s_x$ for squared length at label $x$, the new mark is
$$
v'=p+\sqrt{\frac{s_{x'}-|p|^2}{s_x-|p|^2}}\,(p-v).
$$
All coefficients therefore lie in a multiquadratic field. The
script represents each coordinate by rational coefficients on
squarefree roots, and compares signs by refining dyadic enclosures
after exact cancellation. It follows every step recursively, identifying
equal chambers by their exact marks, and checks the ordered state on
every revisit. The largest constructed example has 162 rays and
1,600 chambers.

The following checks certify the geometric conclusion.

* Every ray has the prescribed squared norm. Each chamber has all
  the prescribed pairings. Each wall occurs twice and the formula
  puts the two missing marks on opposite sides.
* For each chamber let $z$ be the closest point of its affine
  span to zero, given by the same projection formula applied to
  the full chamber. Test $\langle z,v\rangle\le c$ against **every**
  constructed mark. At a pure chamber equality holds only on that
  simplex. At a mixed chamber equality holds exactly on the oscillator
  and the $2(r-1)$ KK endpoints. The script verifies the opposite
  pairs and all choices of signs. In particular the mixed simplices
  subdivide the corresponding facet from its center.
* The radial cones have disjoint interiors. Indeed two different
  supported facets cannot overlap radially in their relative interiors
  since moving farther on the ray would violate the nearer supporting
  inequality. Within one mixed facet the orthant subdivisions have
  disjoint interiors. The union covers the sphere. It is closed by
  finiteness and has no boundary outside the faces of codimension
  at least two by the wall check. A generic path avoids that finite
  union of lower-dimensional faces. Facets of the hull meet in
  common faces and each proper face of a cross-polytope is simplicial,
  so the subdivisions agree on overlaps.

Thus all of the extra components are realized as fans. This also
justifies the use of the rank-four table as input for rank five.

## A further obstruction to a circle argument

The [continuation test](complete3.md) can be strengthened as follows.
In a rank-three extension of a polygon in dimension $D$, require a
marked circle $K$ of label one to obey $q(K,V)\in\mathbb Z$ for every
KK mark $V$ and $2q(K,S)\in\mathbb Z$ for every oscillator. Use the
constant $c$ of dimension $D-1$ here. Impose this at every reachable
circle under arbitrarily many oscillator flips. This tests integer
powers only in the radii of the distinguished circles.

[spectator.py](spectator.py) computes the exact pairings in all the
rank-three models. At one marked circle without any continuation the
test leaves the same set of link words as unmarked extension. With
continuation it still leaves six rather than five words for $D=5$,
and sixteen rather than nine for $D=4$. The extras are

| $D$ | Words |
|---:|---|
|5|024123|
|4|0110343, 0110424, 03430424, 121525, 122225, 125133, 125152|

Hence this weakened integer input plus continuation cannot by itself
derive the section criterion. This is a failure of a proposed proof
strategy, with no assertion that the extras are physical.

## Checks

Run with Python 3 and assertions enabled from the repository root.
The [polygon](polygons.md), [rank-three](complete3.md) and
[section](section-theorem.md) verifications supply the earlier stages.

~~~sh
python3 research/e07/refine.py
python3 research/e07/chambers.py
python3 research/e07/totals.py
python3 research/e07/develop.py
python3 research/e07/spectator.py
~~~

# E07 · The rank-three classification and a circle test

29 December 2026. Research draft, independent audit pending.
[Frame hypotheses](README.md) · [Toroidal realization and physical scope](circles.md)

Use the same hypotheses as for maximal fans, with the rank now
independent of $d$. The two dimension caps remain $11-d$ and $10-d$.
We use **0** for the oscillator label in words and code.
All counts are for marked fans up to isometry.

**Theorem.** In rank three the numbers of fans in $d=8,7,6,5$ are
respectively $1,1,3,5$. Two of the five in $d=5$ have unequal
opposite KK labels at an oscillator. Both have explicit spherical
realizations. The other eight fans are rectangular torus slices.

The table gives all chamber types, writing the labels in increasing
order. The component size counts distinct local records including the
choice of oriented first edge. It need not count vertices.

| $d$ | Component size | Rays | Triangles | Chamber types | Equal opposite labels |
|---:|---:|---:|---:|---|---|
|8|7|9|14|011, 111|yes|
|7|16|10|16|012, 111, 112|yes|
|6|12|10|16|011, 022, 112, 122|yes|
|6|15|12|20|013, 113|yes|
|6|3|14|24|022|yes|
|5|18|14|24|011, 014, 114|yes|
|5|10|12|20|012, 122, 222|yes|
|5|22|13|22|023, 111, 113, 123|yes|
|5|72|14|24|011, 014, 114|no|
|5|66|13|22|011, 012, 014, 114, 122, 222|no|

For dimensions three and four the [refined enumeration](complete3.md) completes the list.

## Rank-two input with no angle tolerance

A KK mark of label $n$ has a link satisfying the same rules in
dimension $d+n$, by orthogonal projection. Subtract the common
component parallel to it. The new constant is
$c-c^2/(c+1/n)=1/(d+n-2)$. The label-dependent diagonal increments
do not change. At an oscillator, transverse directions are pairwise
orthogonal within a chamber. Its link in rank three is a four-cycle,
with no a priori equality of opposite lengths.

For a rank-two link let $D$ be its spacetime dimension, $6\le D\le9$,
and $m=D-2$. KK labels are at most $10-D$, since each has a neighbor.
The cosines between consecutive rays follow from the Gram rule. A
complex number with that argument, up to a positive real factor, is
$$
\sqrt{xy}+i\sqrt{m(m+x+y)}\quad(x,y>0),\qquad
\sqrt{x+y}+i\sqrt m\quad(xy=0).
$$
Keep the adjacent sum at most $11-D$ for two KK labels and at most
$10-D$ for a mixed pair. Adjacent oscillators are forbidden.
The angles all belong to $[\pi/4,\pi/2)$, so the word length is
between five and eight. For such lengths the sum is $2\pi$ precisely
when the product is positive real.

[links.py](links.py) generates all words starting at a least label,
tests that product exactly and takes dihedral representatives.
It keeps integer coefficients of square roots of squarefree integers,
separating real and imaginary parts. These square roots are linearly
independent over the rationals by the distinct sign characters of
the multiquadratic field of the primes involved. For a real product,
integer square-root bounds certify its sign. Termination follows
because none of the factors vanish. The results reproduce
[Taxonomy, v1, (4.6), (4.8), (4.10), (4.11)](https://arxiv.org/pdf/2405.20332v1).
In the order of that paper they are

| $D$ | Words in the source numbering, starting at I |
|---|---|
|9|01011|
|8|020202, 02112|
|7|030313, 01221|
|6|014041, 11323, 04040404, 022022, 020222, 0140404, 0220404, 010414, 014014, 014022, 014104|

## Upper bound by local propagation

[rank3.py](rank3.py) uses only finite words. Here are the complete
rules for its elimination. Choose an orientation. A record at a ray
is $(n,w,b)$ where $n$ is its label, $w$ the counterclockwise word of
its neighbors with one neighbor chosen first, and $b_i$ the word at
neighbor $i$ starting with the center, still counterclockwise.
Subscripts wrap. KK links use the rank-two list in dimension $d+n$.
An oscillator has four neighbors with labels in $1,\ldots,9-d$.
This upper bound holds since every triangle contains at least two KK
rays, and a pure triangle contains three.

1. Require $b_i[0]=n$, $b_i[1]=w_{i-1}$ and $b_i[-1]=w_{i+1}$.
   The other triangle along the edge between neighbors $i,i+1$
   requires $b_i[-2]=b_{i+1}[2]$. Remove central words admitting no
   such choices and repeat to stability. Keep every possible record.
2. Write $R_j$ for changing the first neighbor to position $j$.
   Across an edge from a record $s=(n,w,b)$ to its first neighbor,
   the new record $t$ has center label $w_0$, word $b_0$ and its own
   first neighbor is the old center. Its neighbor words in slots
   $0,1,-1$ must be $w,R_{-1}b_{-1},R_1 b_1$, respectively. Here $R$
   on a word means cyclic rotation. Retain all pairs satisfying this.
3. Require the reversed pair. For $i=\pm1$ require a record $u$ with
   both $(R_i s,u)$ and $(R_{-i}t,R_i u)$ still possible. This just
   closes the third corner of each triangle incident to the edge.
   Require all rotations of the starting record to have successors.
   Repeat all these deletions until stable.

Every actual oriented edge survives each step. The resulting finite
relation is a **function** on the surviving records, as checked in the
script. In particular one record propagates through the entire fan.
To see why this is enough geometrically, match ordered initial triangles
with the same three labels by their Gram matrix, using consistent
orientations. At either endpoint the record gives the successive
labels around that ray. Across a wall in a specified direction the new
vector is fixed by its two inner products, length and choice of side.
The unique transition gives the record for the next ray. By connectivity
this matches all triangles, without an assumption that two different
walks must have different endpoints. Thus each component under rotation,
orientation reversal and edge crossing gives **at most one** isometry
class. The component sizes in the first table are the exact outputs.

## Existence certificates

[spheres.json](spheres.json) gives a cyclic neighbor list at each
vertex of ten candidate spheres. The lists use indices starting at zero.
[spheres.py](spheres.py) verifies each allowed link and dimension cap,
simple cycles, all oriented triangle incidences, both sides of every
edge, connectivity and Euler characteristic two. It verifies agreement
with every transition and that exactly one sphere realizes each
component. Checking these lists uses no floating-point coordinates.

Here is why a certificate gives actual vectors. Give each triangle
the unit spherical metric of the three normalized rays from its
positive-definite Gram matrix. Edges agree and every link has angle
sum $2\pi$, including the four right angles at an oscillator.
The resulting compact oriented surface is a sphere by its Euler
characteristic. Developing the triangles gives a local isometry to
the round sphere. There is no monodromy since the domain is simply
connected. The map is a covering by compactness, hence an isometry.
Restoring the assigned lengths gives the complete marked fan.

The resulting radial surface is convex as well. On each cone take the
linear function equal to one on its marks. Across a wall containing
an oscillator $S$ both functions are $\langle S,-\rangle/c$.
Across an all-KK wall write $z$ for the common projection of both
missing marks onto the wall span. For labels on the wall with sum
$N$, $|z|^2=c^2N/(1+cN)<c$. The two functions have representing
vectors with common tangential part $z/c$. Their normal parts point
toward their respective missing marks, since the common tangential
contribution there is $|z|^2/c<1$. Thus the piecewise-linear function
is convex across every wall, hence convex by restriction to generic
lines and continuity. Its unit sublevel set is the hull in question.

Run these three commands from the project root with Python 3 and
assertions enabled.

~~~sh
python3 research/e07/links.py
python3 research/e07/rank3.py
python3 research/e07/spheres.py
~~~

The [circle test](circles.md) describes what these counts do and
do not imply for physical realizability.

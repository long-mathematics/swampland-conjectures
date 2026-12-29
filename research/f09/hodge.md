# Sharp cusp exponents for integral Hodge pairs

**Research theorem, pending independent review.** Use the
[notation, height bound and tangent criterion](regions.md)
for products of $N$ elliptic factors in $k$ independently
varying Legendre groups. Use the principal product polarization
and integral primitive cohomology in any degree
$2p$, $1\le p\le N/2$.

## Formula

Fix a target variable $j$. The largest cusp height $t_j$
at an isolated Hodge pair of square at most $L$ has order
$L^{\beta_j}$, with the following exhaustive rules.

1. For $k=1$, $\beta_j=1/2$.
2. For $k\ge2$, if **any other variable** has multiplicity
   at least two, $\beta_j=k-1/2$.
3. Suppose all other variables occur once. For $k=2$ the
   exponent is $1$ if the target occurs at least twice.
   If $N=k=2$, there are no isolated Hodge pairs.
4. Still with every other variable occurring once, for
   $k\ge3$ the exponent is $k-3/2$ if $p=1$ or
   $(N,k,p)=(4,4,2)$. Otherwise it is $k-1$.

Each upper bound holds with $t_j\le((5/4)^{2p} L)^{\beta_j}$.

## 1. Two necessary inequalities

Write $b_i=\log t_i/R$ with $R=\log((5/4)^{2p}L)$.
Sort the groups, with multiplicity still attached to each,
so that
$$
 0\le b_1\le\cdots\le b_k.
$$
The normalized class $h$ at the central period has each
supported weight $w$ satisfying $|w\cdot b|\le1$.

First we have
$$
 b_{j+1}-b_j\le1\qquad(1\le j<k).                         \tag{1}
$$
Second, among the $N$ individual slots there must be
**two distinct slots** whose heights on this scale sum
to at most one. In particular
$$
 2b_1\le1,\qquad b_1+b_2\le1
       \quad\text{if the smallest group occurs once and }k>1.
                                                                    \tag{2}
$$

To prove this, decompose the infinitesimal Hodge condition
on $h$ into its output words in each sector, keeping the
point class indices. The single-slot generator $B$ flips
one sign, with coefficient $\pm1$. If two nonzero contributions
meet in the same output, their source words differ in two slots.
When the two flips go in the same direction the absolute
difference of the two corresponding $b$'s is at most one.
When they go in opposite directions the sum is at most one.
Indeed the difference of the source weights evaluated at
$b$ is twice the signed difference or sum.

If a gap in (1) exceeds one, take the set of variables above
it. Their flips cannot meet those from outside the set, and
within it flips in opposite directions cannot meet. The
Hodge condition therefore says that both the sum of the
raising operators in the set and the sum of the lowering
operators there kill $h$. Their commutator, the sum of the
diagonal generators there, kills $h$ as well. This contradicts
the injective tangent test. If no two distinct slots have
sum at most one, the same argument with all variables gives
the same contradiction. This proves the two assertions.

Consequently $b_k\le k-1/2$. If all variables apart from
the target are single, the target is either below the last
position and bounded by $k-3/2$, or can be put last. In
the latter case $b_2\le1$ gives $b_k\le k-1$.

## 2. When a chain cannot suffice

Assume $k\ge3$, only the last group possibly repeated and
$b_k>k-3/2$. From (1) we have $b_2>1/2$ and thus $b_1<1/2$
by (2). Every two-step gap $b_{j+2}-b_j$ exceeds one,
since otherwise $b_k\le b_1+k-2< k-3/2$.

An active two-slot Hodge tensor is an isogeny between its
curves by alternating duality. In the central frame it is
a linear combination of the equal-letter tensor
$e_+\otimes e_+ + e_-\otimes e_-$ and the alternating
tensor $e_+\otimes e_- - e_-\otimes e_+$. For a pair
of slots in groups $a,b$, the former requires
$b_a+b_b\le1$ and the latter $|b_a-b_b|\le1$, by the
support inequality. Thus only neighboring groups may interact,
and only the first two can use the equal-letter term.
Any repeated last slot paired with itself gives just the
alternating class and hence no condition. On any neighboring
pair other than the first, all the normalized tensors are
multiples of the same alternating class. They impose at
most a single isogeny graph, even across multiple copies.

In degree two the first two single slots have only one
tensor. Even if both kinds of letters occur, there is only
one isogeny equation. Thus there are at most $k-1$ holomorphic
equations on $k$ variables. Isolation is impossible.
This also explains the $N=k=2$ exclusion directly.

When $N=k=4$, $p=2$, each two-slot sector also gives only
one tensor because the point-class coefficient is a single
difference. The four-slot sector cannot help. Indeed any
nonzero word needs a second word differing in two slots
to cancel a flip in the Hodge condition. Divide the slots
into the two changed and the two unchanged. If $u,v$ are
the corresponding signed sums of their $b$'s, we have
$|u+v|,|u-v|\le1$, so $|u|+|v|\le1$. The minimum possible
sum of absolute pair differences for four sorted numbers
is $b_4-b_3+b_2-b_1$ by adjacent pairing. Thus
$$
 b_4\le 1+b_3-b_2+b_1\le 2+b_1<5/2,
$$
a contradiction. Again isolation is impossible.

## 3. Constructions

In an active two-slot sector one can ask for a normalized
identity tensor $e_+\otimes e_++e_-\otimes e_-$, of weights
evaluating to $\pm(b_i+b_j)$, or the alternating tensor
$e_+\otimes e_--e_-\otimes e_+$, giving $\pm(b_i-b_j)$.
Here $i,j$ denote the groups of the two distinct slots.
Both are Hodge at the center. In an infinitesimal diagonal
direction their equations have respective rows $e_i+e_j$
and $e_i-e_j$ on the group coordinates. In the off-diagonal
symmetric direction one gets the same rows, with independent
output vectors, by multiplying the two-by-two tensors on
both sides. A fixed repeated pair can give the row $2e_i$.
Full row span therefore gives isolation when the equations
are in independent sectors or independent coefficient copies.

For the residual $p-1$ point classes choose a product of
$p-1$ differences on disjoint pairs of the other $N-2$
slots. The coefficient has zero derivative in the sense of
[the primitive lattice calculation](../f22/elliptic.md#5-the-primitive-integral-lattice).
Equivalently each difference is killed by the sum of its
two point classes, and the remaining unused slots cannot
support the full primitive-test power. This gives an integral
primitive coefficient, including the empty product. The
[realization step](regions.md#4-computing-and-realizing-the-shape)
now turns the patterns below into isolating classes of square
at most $L$, with each height within a fixed factor of
$L^{b_i}$.

* For $k=1$ use the row $2e_1$ on two slots of the variable
  at $b_1=1/2$.
* With a repeated variable other than the target, put that
  variable first, the target last. Use $b_i=i-1/2$, the row
  $2e_1$ and the consecutive difference rows.
* For $k=2$ and the last variable repeated use heights
  $(0,1)$ and both signs on the first edge, using distinct
  slots of the last variable in the two sectors.
* For $k\ge3$ the value $k-3/2$ at the last variable always
  follows by taking $b_1=b_2=1/2$, $b_i=i-3/2$ for $i\ge3$.
  Use the three rows $e_1+e_2,e_1-e_3,e_2-e_3$ and then
  the consecutive differences from the third variable onward.
  They span because the first three rows have determinant
  of absolute value two.
* If $p\ge2$ and $N\ge5$, take two independent residual
  point-class coefficients on the first edge. When $p=2$
  there are at least three remaining slots giving two
  independent differences. When $p\ge3$ take two different
  matchings on the first four of the remaining slots and
  use the same remaining differences. The products are
  independent by inspecting their distinct monomial supports.
  Use both signs on the first edge and then consecutive
  differences, with $b_i=i-1$.

It remains to give the special construction at $N=4,k=3,p=2$
with the last group repeated and heights $(0,1,2)$.
Use the two-slot tensors of weights $e_1-e_2$ and $e_2-e_3$.
In the four-slot sector use the identity tensor on the first
two variables times the alternating tensor on the two copies
of the third. Its weights are $\pm(e_1+e_2)$, and its
isogeny equation on the first two variables is independent
of the first difference. The alternating tensor on the last
two slots is constant under their common group. This gives
the missing independent sum row and proves attainment.

## 4. Second calculation in four factors

The [vertex check](hodge.py) uses another upper-bound argument.
For $N=4$ and all five groupings, in both degrees two and four,
it intersects the weight hyperplanes $w\cdot b=\pm1$ and the
coordinate planes $b_i=0$, retaining every nonnegative vertex.
There are 675 such vertices summed over the ten problems, with
440 in primitive fourth cohomology for four independent variables.
This list includes every possible maximizing vertex of every
retained polytope in the [joint shape theorem](regions.md).

At vertices reaching or exceeding a claimed coordinate maximum
the code computes the full rational Hodge kernel on each allowed
support, by acting with the sum of the alternating matrices.
It certifies exclusion by one of two tests. Either the weights
of the kernels fail to span, or the sector equations cannot
give $k$ independent complex conditions. For the latter, each
two-slot tensor gives at most one equation. A one-dimensional
two-slot kernel has just one complementary word pair. Identical
nonzero weight rows up to sign then give the same equation on
the same groups, and weight zero gives none. Each four-slot
tensor is allowed four equations for this exclusion test.
The two-slot sectors in degree four use the unique complementary
point-class difference.

For attainment the code evaluates the tangent matrix on integral
linear combinations of the resulting kernel bases. Seeded choices
are used only to produce positive, exactly checked Gram determinants.
Failure to find an example is an assertion failure, with no
negative inference from sampling. These tests check all the table
entries and the change from $3/2$ to $2$ for the repeated variable
in grouping $(2,1,1)$ when passing from degree two to four.

# Rigidity at the sharp ratio and the least isolating square

**Research theorem, pending independent review.** This note
uses the [tensor minimum and codimension proof](elliptic.md).
We prove that the only full four-slot Hodge tensors of square
six occur on four elliptic curves of $j$-invariant zero. We
count them and determine the optimal isolated-pair bound on
products of independently varying Legendre curves.

## 1. A four-slot rigidity theorem

Let $v$ be integral Hodge in $\bigotimes_{i=1}^4 H^1(E_i)$,
of square six in the tensor pairing. We claim that every $E_i$
is hexagonal, meaning isomorphic to the elliptic curve of
period $\rho=(1+i\sqrt3)/2$.

Use the [replacement argument](elliptic.md#2-reducing-the-tensor-minimum-to-imaginary-quadratic-periods)
first. It is enough to prove the claim for imaginary quadratic
periods. Indeed if there were any full Lie projection, a
representative slot in that block could be set to the square
period $i$ while retaining the same Hodge tensor. Once the
claim is established, that is impossible. With only line
projections the periods were already imaginary quadratic.

In the unitary coordinates of [the arithmetic inequality](elliptic.md#3-the-arithmetic-inequality)
the support consists of two, four or six balanced words,
since the tensor is real. The squared absolute values of
the coefficients sum to six. If all six words occur, every
absolute value is one. Indeed the geometric mean of the
squared absolute values in each Galois orbit is at least
one by (6) of the tensor proof, so equality holds in every
arithmetic-geometric mean inequality.

Split the four slots into two pairs and form the matrix
$A:P\to H$ of [the two-slot construction](../f02/minimum.md#2-a-two-slot-matrix-of-rank-exactly-two).
Here $P$ and $H$ are the integral tensor squares for the
source and target pairs, meaning the products of the two
possibly distinct slots. The integral adjoint for the tensor
pairings is the adjoint for the positive Hodge metrics.
The map respects Hodge types by the Hodge condition and
duality. The unitary basis gives the singular values by
ordinary complex matrix calculation. In fact using the
pairing to move one side to the dual just exchanges
complementary words with scalars of absolute value one,
as seen in real orthonormal bases at the imaginary unit.

We use a small determinant observation. Suppose an integral
endomorphism $D$ of the unimodular lattice $P$ has real
image its type $(1,1)$ plane, kills the orthogonal complement
and is invertible on that plane. The integral intersection
$\Lambda$ with the plane has rank two and is primitive,
and the orthogonal projection of $P$ to it is
$\Lambda^\vee$. Indeed every integral functional on
$\Lambda$ extends to $P$ by primitivity, and unimodularity
represents it there. Thus $D\Lambda^\vee\subset\Lambda$,
so $\det\Lambda$ divides $|\det(D|_\Lambda)|$.
This positive even binary lattice has determinant congruent
to 0 or 3 modulo four.

### Two words

Choose the first pair to have two equal letters in one
of the words. The complementary word has the opposite
letters, and both absolute values are $\sqrt3$. The
operator $A^*A$ acts by 3 on the complex lines of types
$(2,0),(0,2)$ and by zero on $(1,1)$. Apply the observation
to $3\,\mathrm{Id}-A^*A$. The lattice determinant divides
9, hence is 3. The same holds on the target.

### Four words

The missing complementary pair of balanced words prescribes
a pairing of positions by their equal letters. In the four
remaining words the letters in each such pair are opposite.
Thus $v\in\Lambda_1\otimes\Lambda_2$ integrally for the
Hodge lattices on these pairs, as in
[the tensor equality argument](elliptic.md#4-equality-in-the-tensor-minimum).
Rank one is impossible because a product of two even
squares is divisible by four. At rank two, the trace bound
$6\ge2\sqrt{\det\Lambda_1\det\Lambda_2}$ forces both
determinants to be 3, since each is at least 3.

### Six words

Use any pairing. On $(2,0),(0,2)$ the squared singular
values are both one. On $(1,1)$, before the unitary dual
identification, the coefficient block has the form
$$
 \begin{pmatrix}u&v'\\\bar v'&\bar u\end{pmatrix},
 \qquad |u|=|v'|=1 .
$$
Here conjugation exchanges the two words in each pair.
The block has rank one and squared singular values 4 and 0.
Thus $A^*A-\mathrm{Id}$ has image the $(1,1)$ plane
and determinant $-3$ there. Again both lattice determinants
are 3 by using both directions.

### The elliptic curves

A positive even binary lattice of determinant 3 has a basis
of square-two vectors pairing to one, after signs. Reduce
at a shortest vector to obtain this immediately. The two
corresponding Hodge tensors are integral elliptic isomorphisms
by alternating duality. Dividing one by the other gives an
automorphism of trace one, since the pairing polarizes twice
the determinant. It satisfies $X^2-X+1=0$. Hence the period
lattice is a rank-one module over the Eisenstein integers,
and is homothetic to them since they are Euclidean. This
proves the claim for all four slots.

## 2. Exact local enumeration

On four hexagonal curves there are exactly **72** integral
Hodge tensors of square six, counting signs. Every one
isolates the four independent elliptic variables with
a reduced germ. There are also 54 tensors of square four,
all with complex differential rank two.

Here are details of the [exact Python certificate](hexagonal.py).
Use
$$
 A=\begin{pmatrix}-1&2\\-2&1\end{pmatrix},\qquad
 J=A/\sqrt3 .
$$
In the 16 word coordinates, the kernel of the sum of the
four single-slot actions of $A$ is the Hodge space.
The six displayed rows in the script lie in it and have
a unit minor. Rational elimination gives rank ten for
the operator. This proves equality with the saturated
kernel. Its Gram matrix $G$ has positive leading principal
minors, determinant 243 and every diagonal entry of
$G^{-1}$ equal to $2/3$. Cauchy–Schwarz therefore puts all
six coefficients in $[-2,2]$ at square at most six.
The script enumerates that entire box using only integers
and fractions.

For the differential in each slot take the commutators of
$A$ with $\operatorname{diag}(1,-1)$ and the upper elementary
matrix $E_{12}$, in the order $[X,A]$. They are independent
and span the tangent plane to the conjugacy orbit. Acting on
the tensor gives the derivative of the infinitesimal Hodge
circle condition. The two ranks found over $\mathbb Q$ are
eight at square six and four at square four. These are real
ranks. The derivative is equivalent to the Hodge differential
and its conjugate, since the infinitesimal circle has nonzero
eigenvalues on both adjacent grades. Hence the complex ranks
are four and two. Full rank gives a reduced isolated germ.
The calculation works in any integral frames at these curves.

## 3. Equality in the codimension bound

In [the sector argument](elliptic.md#6-codimension-and-differential-rank)
the only possible positive-cost equality in the coefficient
$2/3$ has $s=2$ and sector square six. The stronger
[weight estimate](elliptic.md#5-the-primitive-integral-lattice)
then forces $r=0$, so the cohomology degree is four.
The outside polarization degrees have product one since
the tensor square is even and at least four. Thus every
active block is one of those in §§1–2. Different four-slot
sets must be disjoint for equality, since fixing all variables
in their union suffices. The same necessity holds for equality
of the differential rank. Conversely for independent elliptic
variables any sum on disjoint hexagonal blocks with those
outside degrees one attains equality by the differential test.

For the product of $4b$ independently varying Legendre curves
with principal product polarization, the number of **marked**
isolated primitive Hodge pairs of square $6b$ in degree four is
therefore exactly
$$
 2^{4b}\,\frac{(4b)!}{(4!)^b b!}\,72^b .
$$
The projection has exactly $2^{4b}$ points. Indeed $j=0$
has precisely the two Legendre parameters satisfying
$x^2-x+1=0$. The other factors count unordered partitions
and independent choices of the tensor on each block.
Künneth projection recovers the support blocks and their
tensors uniquely.

## 4. Least isolating square for every number of variables

Let $N=4b+r$ with $b\ge1$ and $0\le r<4$. In primitive
fourth cohomology of $N$ independently varying elliptic
curves over the full product of Legendre bases with principal
product polarization the minimum square isolating all $N$
variables is
$$
 6b+
 \begin{cases}
 0 &r=0,\\
 4 &r=1,2,\\
 6 &r=3 .
 \end{cases}
$$

The square is even. For the all-point sector the coefficients
are on two-element subsets with each incident sum zero by
primitivity. Their sum is zero, so the sum of squares is
even. Other sectors are even by (8) of the tensor proof.
The bound $N\le2Q/3$ and evenness give all the stated lower
bounds except for the possible value $6b+2$ at $r=1$.
Every nonzero sector costs at least four. For point classes
alone this follows from the incident sums, since a support
of size at most three would need a triangle, whose equations
force zero. For the other sectors it follows from the
weight estimate. A sector of square four fixes at most two
variables, one of square six at most four, and all larger
squares also at most four. Thus any cost other than six
loses at least $2/3$ in the upper bound $2Q/3$. At $6b+2$
the allowed loss for $4b+1$ variables is only $1/3$,
but the total is not a multiple of six. This is impossible.

For attainment start with $b$ disjoint square-six blocks
and all variables at the same hexagonal period.

* For one additional variable, link it to one fixed slot
  by the identity Hodge isomorphism, tensored with a
  difference of point classes on two further distinct old
  slots. This is primitive by the coefficient sum condition,
  costs four and fixes the new period.
* For two additional variables, use a four-slot tensor
  consisting of two identity isomorphisms linking them
  separately to two distinct old slots. It costs four.
* For three additional variables use a square-six block
  on the three new slots and one old slot.

Each new term is in a different Künneth sector from all
old terms. Hence the squares add and the conditions hold
separately. Each construction has full differential rank
in the indicated variables.

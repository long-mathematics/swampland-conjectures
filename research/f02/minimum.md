# The complete square-two locus on products of Legendre curves

**Research theorem, pending independent review.** Let
$X=\mathbb P^1\setminus\{0,1,\infty\}$. Take $2n\ge4$ elliptic
factors with the product principal polarization, grouped as

$$
 \prod_{j=1}^k E_{x_j}^{m_j}\longrightarrow X^k,\qquad
 m_j\ge1,\qquad \sum m_j=2n .
$$

Use the **whole** primitive integral middle cohomology with
positive polarization convention $Q=(-1)^n\int v\cup v$.
A marked pair consists of a base point and a nonzero integral
class fixed by the Weil operator. Keep opposite signs distinct.

The smallest possible positive square is two. At that square
the following description is global on the **complex** base.

* The projection lies in the product of the three real
  intervals of $X(\mathbb R)$ in each variable. Choose an
  interval for each $x_j$. Write the point there in a modular
  frame as $it_j$ with $t_j>0$. Its Legendre coordinate is
  $\lambda(it_j)$ up to relabeling the 2-torsion.
* On this product of intervals the projection is the union
  of the loci
  $$
   \prod_{j=1}^k t_j^{s_j}=1,\qquad
   s_j\in\{-m_j,-m_j+2,\ldots,m_j\}.
   \tag{1}
  $$
  The whole projection has $3^k$ connected components, each
  contractible. It has no isolated points.
* There are $3^k 2^{2n}$ marked components. Of these
  $3^k\prod_j \binom{m_j}{m_j/2}$ have real dimension $k$,
  interpreting a binomial as zero for odd $m_j$. The others
  have dimension $k-1$. Each is contractible.
* No such class is Hodge of type $(n,n)$.

Here is the complete count for primitive fourth cohomology.

| Multiplicities | Projected components | Marked components | Of dimension $k$ | Of dimension $k-1$ | Isolated pairs |
|---|---:|---:|---:|---:|---:|
| 4 | 3 | 48 | 18 | 30 | 30 |
| 3, 1 | 9 | 144 | 0 | 144 | 0 |
| 2, 2 | 9 | 144 | 36 | 108 | 0 |
| 2, 1, 1 | 27 | 432 | 0 | 432 | 0 |
| 1, 1, 1, 1 | 81 | 1296 | 0 | 1296 | 0 |

The [integer checks](minimum.py) recover the table by word
enumeration and compare with direct enumeration in Hodge
metric ellipsoids. In four slots they test 330 reduced centers,
260 off-axis, finding 106 labels. In six slots they test
three centers, two off-axis, finding 64 labels. These checks
are separate from the general proof below.

This extends the [ordered real slice](../../papers/projected-flux.tex)
for multiplicities $(3,1)$ to all centers. The key point is
to prove that the real intervals exhaust the possibilities.

## 1. Excluding all other integral Künneth sectors

Fix the slots with cohomological degree one, say $2s$ of
them. In the remaining $2r=2n-2s$ slots the coefficients
are indexed by the $r$-subsets $I$ receiving a point class.
Write these coefficient tensors as $v_I$. Primitivity is
the kernel of the incidence map $U$ adding a slot,

$$
 \sum_{I\subset J,\ |I|=r}v_I=0 \qquad (|J|=r+1).
$$

The decomposition is integral and independent by the
degree-one slots, with distinct sectors orthogonal. The
Weil operator acts on each coefficient separately. Write
$B$ for the integral alternating form on a first cohomology.

In the primitive kernel $v_{I^c}=(-1)^r v_I$. Indeed with
the subset basis orthonormal let $D$ delete a slot, the
adjoint of $U$. On subsets of size $i$ the commutator
$DU-UD$ is $(2r-2i)$ times the identity by counting. At
the middle level $Uv=0$ therefore implies $Dv=0$ by norms.
Iterating shows that the sum of the coefficients over all
supersets of each proper subset of $I$ vanishes. Apply
inclusion-exclusion for sets disjoint from $I$.

The sign for regrouping the degree-one slots in the square
is $(-1)^s$. Together with the complement sign and the
polarization sign this gives exactly
$$
 \sum_{|I|=r} B^{\otimes 2s}(v_I,v_I)
$$
in the sector. At a fixing center every nonzero summand
is positive. This follows by taking real symplectic bases
moving the centers to the imaginary unit, where the tensor
Hodge metric is Euclidean. For $s>0$ each summand is also
even, by the integral complementary words. If $r>0$ and a
coefficient is nonzero, at least $r+1$ coefficients must be
nonzero. Indeed each of the $r$ ways of enlarging its index
set needs a different further index to cancel it. For $s=0$
each term is an integer square and $r=n\ge2$. Thus only
the full first-cohomology tensor can occur at square two.

## 2. A two-slot matrix of rank exactly two

Let $v$ now be that tensor, with $B^{\otimes 2n}(v,v)=2$.
Choose **any two** slots as the source, with lattice $P$,
and the other $2n-2$ as the target, with lattice $H$. Give
them the even, unimodular symmetric forms $Q_P,Q_H$ obtained
by tensoring $B$. Use $Q_P$ to identify the tensor with an
integral matrix $A:P\to H$. Its adjoint $A^*$ for these
forms is integral. The Weil operators $C_P,C_H$ on these
even tensor products are involutions and
$AC_P=C_H A$. Consequently $A^*$ is also the adjoint for
the **positive** Hodge metrics $Q_P(-,C_P-),Q_H(-,C_H-)$.
Direct contraction gives

$$
 \operatorname{tr}(A^*A)= (Q_P\otimes Q_H)(v,v)=2.
$$

The nonzero eigenvalues of $A^*A$ are positive and their
product is a positive integer by the characteristic polynomial.
Their number is at most two by the arithmetic-geometric mean.
Rank one is impossible. An integral rank-one tensor is the
product of two integral vectors by saturation of a primitive
line, and both squares are even. Thus the rank is two and
the eigenvalues are $1,1$.

It follows that $A^*A$ is an integral self-adjoint projection
for $Q_P$. Its image splits off orthogonally over the integers
and is even unimodular of rank two. It has a basis of isotropic
vectors with mutual pairing one. Indeed its Gram matrix has
even diagonal, so the determinant must be $-1$ by reduction
modulo four. The binary form has a rational zero. Choose a
primitive isotropic vector, pair it to one by unimodularity
and subtract half the partner's square times the first vector
from the partner.

In the source $P$ the square is twice a two-by-two determinant.
Thus each isotropic vector is a pure integral tensor. Their
unit mutual pairing means that the two individual vectors
in each slot form an integral basis. The same source image
is the span of all contractions of $v$ against the other
slots, since $A^*A$ is a projection with image equal to
that of $A^*$.

## 3. Simultaneous integral bases on all slots

Apply §2 to the first two slots. In the bases obtained there
we have
$$
 v=a_1\otimes a_2\otimes U+b_1\otimes b_2\otimes V .
$$
Both $U,V$ are nonzero integral tensors and their mutual
pairing is a unit by the square of $v$. For a remaining slot
$j$, apply the rank-two statement to slots $1,j$. The
contraction image is the direct sum of $a_1$ times the
one-slot image of $U$ at $j$ and $b_1$ times that of $V$,
since the second slot separates the two terms. Thus both
one-slot images have rank one. Doing this for every $j$
shows that $U,V$ themselves are pure tensors, by factoring
off their primitive one-slot lines in succession. Their unit
pairing gives bases in each remaining slot too.

Orient all bases symplectically by changing signs, absorbing
the signs into the overall coefficients. Since the product
of the two coefficients must be one, up to overall sign
we have exactly
$$
 v=e_1\otimes\cdots\otimes e_{2n}
  + f_1\otimes\cdots\otimes f_{2n}.                            \tag{2}
$$
For each pair the plane spanned by $e_i\otimes e_j$ and
$f_i\otimes f_j$ is preserved by the pair Weil operator,
since it is the contraction image and the tensor is fixed.
Its only pure lines are the two displayed ones. They cannot
be preserved individually since an elliptic Weil operator
has no real eigenline. Thus each individual operator exchanges
the two basis lines.

## 4. Descending the axes and counting

In an oriented integral frame, exchange of the two lines
means precisely that the lifted elliptic center lies on
the imaginary axis. Indeed the matrix ray
$\left(\begin{smallmatrix}x^2+y^2&x\\x&1\end{smallmatrix}\right)$
for $x+iy$ has to be diagonal. In the other frames these
axes are the modular translates of the imaginary axis.
Two such axes either coincide or are disjoint in the upper
half-plane. To cross the imaginary axis the endpoints
$a/c,b/d$ of a translate would have to be finite, nonzero
and of opposite signs, giving $|ad-bc|\ge2$.
Sharing an ideal endpoint gives no intersection in the
open plane unless the axes coincide.

By the [Legendre description](README.md#reduction-and-isolation)
the base is the quotient by the projective level-two group.
The full projective modular group has axis stabilizer of
order two, generated by inversion $\tau\mapsto-1/\tau$.
It acts freely on the set of level cosets by right translation,
so there are three axes downstairs. Each projects injectively
since the projective level group is torsion-free.
The first is $(0,1)$ in the lambda coordinate by
[elliptic uniformization](https://dlmf.nist.gov/23.15).
Permuting the marked nonzero 2-torsion points gives the other
two intervals by cross ratios.

On a chosen axis in each variable choose a common frame
for all its copies, using disjointness of the open axes.
Any other possible frame only changes signs or exchanges
the two basis lines. Thus (2) becomes, up to overall sign,
a word plus its complement with the sign dictated by the
number of second letters. Conversely, for a word $u$ of
first and second letters and its complement $\bar u$ let
$r(u)$ count its second letters. Then
$$
 \pm\big(u+(-1)^{r(u)}\bar u\big)
$$
has square two. At $it_j$ the operator on the common basis
takes $e$ to $-f/t_j$ and $f$ to $t_j e$, up to simultaneous
sign convention. Thus it fixes these tensors exactly on
(1), with $s_j$ the excess of first letters over second
letters in the corresponding block.

There are $2^{2n-1}$ unordered complementary pairs and two
overall signs. In logarithms of the $t_j$, each fixed-label
set is a hyperplane or the full space. The latter occurs
exactly for a balanced choice in every block. The underlying
union is star-shaped about zero, so it is contractible.
It has no isolated point, since for $k=1$ the balanced choice
occurs, and otherwise each hyperplane has positive dimension.
The open real intervals are separate components of the
real base and the local system is trivial on each product
of intervals. This proves the counts without any further
identification of signs or labels.

Finally in real symplectic coordinates moving all centers
of (2) to the imaginary unit, the two products acquire
equal positive factors by the fixing equation. Expanding
in $e+if,e-if$ gives nonzero coefficients for every word
with number of conjugate letters congruent to $n$ modulo
two. For $n\ge2$ this includes $n-2$, proving the last
Hodge assertion.

In the four-factor case this also places the full **marked**
minimum locus on the [real period arcs](../f21/arcs.md) used
for sharp definability. There is no need at this shell for
the complex-open [comparison matrix](../f21/comparison.md)
which enters at square four.

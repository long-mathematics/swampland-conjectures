# Distinct stabilized points in the threefold flux model

**F01 and F02 research theorem, pending independent review.**
Use the [smooth threefold family](../f09/threefold.md), ordered
Legendre parameters, the full free integral imaginary self-dual
equation, and $0<Q=2\int_X F\wedge H\le L$ as in
[the marked count](threefold.md). Write $Z(L)$ for the set
of base points carrying at least one allowed label.

The following three counts have the **same asymptotic**.

1. The distinct base points of isolated marked pairs.
2. The topologically isolated points of $Z(L)$.
3. All connected components of $Z(L)$.

For each count the answer, for every $\epsilon>0$, is
$$
 \boxed{\frac{\pi^8}{8!\,\zeta(16)} L^8
             +O_\epsilon(L^{8-1/18+\epsilon}).}            \tag{1}
$$
On the product of four full modular curves with the variables
still ordered, divide the leading coefficient by $6^4$.
One quarter of the leading count of distinct isolated points
still escapes to the four cusp patterns described in the
marked count.

The distinction between the first two counts matters when
a point carrying an isolated label also lies on a family
for another label. The third count allows entire curves and
higher-dimensional pieces to connect different points. We
bound all these effects. Additional physical conditions and
nonfactorized period maps are outside the theorem.

## 1. What is needed from a collision estimate

Put $R=8\sqrt L$. Call an isolated marked pair exceptional
if its point carries **any** other label of square at most
$L$ linearly independent of the first, whether isolated or
not. We will show that their number is
$$
 O_\epsilon(R^{16-1/9+\epsilon}).                          \tag{2}
$$
Call a nonzero label indivisible if the gcd of its coordinates
is one. Every integral label is uniquely a positive integer
multiple of an indivisible label, with the same solution
locus and isolation property. Thus by Möbius inversion in
the [marked asymptotic](threefold.md#result), the number of
indivisible isolated pairs is
$$
 \frac{2\pi^8 L^8}{8!\,\zeta(16)}
         +O(R^{15}\log^4(2R)).
$$
Indeed the summands have budgets $L/m^2$, the leading series
has weights $\mu(m)m^{-16}$ and the error sum converges after
extracting the displayed factors. Extending the leading sum
past $m=\sqrt L$ gives a negligible tail.

At every nonexceptional such pair, its two opposite
indivisible labels are the entire indivisible fiber.
The image point is topologically isolated. Locally the
bounded-square solution labels are finite since their Hodge
metric norms are bounded and the metric is uniformly positive
on a compact neighborhood in a flat frame. Hence extra
branches accumulating without passing through the point
cannot affect isolation. The two signs remain distinct on this level cover because the projective level group is torsion-free and the lift excludes minus the identity. This proves the first two counts
from (2). For the third, every component is the image of,
or contains the image of, some indivisible marked component.
A component containing an isolated pair is counted at most
once per distinct image of those pairs. The remaining components
are at most the number of nonisolated marked components,
$O(R^{15}\log^4(2R))$ by [the representative bound](threefold.md#5-from-isolated-pairs-to-all-components).
The lower bound follows from the isolated points.

The full modular quotient uses $6^4$ fewer base sheets outside
the negligible side loci. For the height distribution apply
the same inversion to a bounded continuous test function of
the normalized logarithms. Each fixed multiplier $m$ changes
$\log L$ to $\log(L/m^2)$ with ratio tending to one, and
the height upper bounds permit a common compact domain.
The tail is uniformly bounded by a constant times
$\sum_{m>M}m^{-16}$ using the marked upper bound, enlarged
by a constant at small budgets. This proves the distribution
claim assuming (2).

## 2. A second pairing of eigenvalues

In the [two-pair notation](../f09/minimum.md#1-a-spectral-isolation-test-for-all-squares)
write $A$ for the integral map of the first label and
$D=A^*A$. Here use $J_0=B\otimes B$ for the split form on
each pair and $A^*=J_0 A^t J_0$. The use of $R$ for the size
parameter in this note differs from the notation for that
form in the spectral criterion.

Call a matrix good if, modulo at least one odd prime, the
characteristic polynomial of $D$ has one nonzero linear root
and an irreducible cubic factor, with the linear root distinct
from all the others. Then $A$ is invertible and $D$ has
distinct eigenvalues over characteristic zero. Moreover
**no partition of the four eigenvalues into two unordered
pairs is Galois invariant**. Indeed the three numbers
$$
 \lambda_i\lambda_j+\lambda_k\lambda_l
 \quad\text{for the three pairings}
$$
are the roots of a monic integer cubic by symmetry. A fixed
pairing gives a rational algebraic integer root. Modulo a
good prime the three numbers are distinct, since differences
factor into products of differences of the four roots.
Frobenius cycles them, so the cubic has no root in the
prime field. This proves the assertion.

At a solution the sign of each real eigenline of $D$ for
$J_0$ determines the splitting involution on the source.
On the target the corresponding involution is obtained by
conjugating by $A$. They are defined over the splitting
field by spectral projectors. A second rational label $M$
at this point intertwines the same two involutions. Thus
$A^{-1}M$ commutes with the source involution and, by
rationality, with every Galois conjugate. For a good first
label at least two distinct unordered partitions occur.
Intersecting the two splittings separates all four eigenlines.
Consequently $A^{-1}M$ is diagonal in the eigenbasis and
belongs to the real span of $I,D,D^2,D^{-1}$. These four
matrices give an interpolation basis since the eigenvalues
are distinct and nonzero.

Equivalently $M$ is in the span of four integral polynomial
columns, here written as matrices,
$$
 A,\qquad A D,\qquad (\operatorname{adj} A)^*,\qquad A D^2 .
                                                               \tag{3}
$$
The third is $\det(A) A D^{-1}$ when $A$ is invertible.
Their degrees are $1,3,3,5$. They transform like $A$ under
the four determinant-one slot actions. This follows from
conjugation of $D$ and extends polynomially across singular
$A$. Passing between the map and the tensor multiplies on
the right by $J_0$, a signed permutation. From now on we
list the columns in the original 16 tensor coordinates.

## 3. The polynomial minors have no common divisor

The four-row minors of (3) have degree 12. At least one is
nonzero as a polynomial, and they have no nonconstant common
divisor even over $\mathbb C$.

To see this, pass on each pair to complex bases in which
$J_0$ becomes the identity matrix as a bilinear form. Linear
basis changes take minors to fixed linear combinations of
minors, with the inverse property too. In these bases the
third column may acquire a nonzero constant factor.
On maps diagonal with entries $x_i$ the minor of diagonal
entries is, up to a nonzero constant,
$$
 \det\left[x_i,\ x_i^3,\ \prod_{j\ne i}x_j,\ x_i^5\right]_{i=1}^4
    =\pm\prod_{i<j}(x_i^2-x_j^2).                           \tag{4}
$$
Multiply row $i$ by $x_i$ and use the Vandermonde determinant.
In particular the four columns have generic rank four.

A greatest common divisor $P_0$ of the minors is homogeneous
and invariant under the four complex special linear groups.
In fact equivariance gives invariance up to a nonzero scalar.
On each elementary unipotent subgroup the scalar is a polynomial
in the parameter without zeros, hence constant, as can be seen
by evaluation at any point off the divisor. These subgroups
generate the four groups.

Their actions on each pair contain, in the new bases, the
ordinary determinant-one signed permutation matrices. Indeed
the Lie algebra map from two traceless two-by-two matrices
to the orthogonal Lie algebra is injective by partial traces
and both dimensions are six. Its image group thus contains
a neighborhood of the identity. In particular it contains
ordinary plane rotations and their products. Acting on the
two sides of the diagonal slice by the same signed permutation
realizes all permutations of $x_i$. Acting on one side gives
every even sign change. The restriction of $P_0$ divides
the nonzero square-free polynomial (4). The permutation and
sign actions are transitive on its linear factors up to
scalars. A nonconstant invariant divisor would have to be the
whole product up to scalar, which changes sign under a
transposition. Thus the restriction is a nonzero constant.
Homogeneity proves the claim.

## 4. An elementary sieve for the splitting test

Among all matrices modulo any odd prime $p$ a proportion
at least $1/300$ passes the test in §2. We give the details
so that the argument does not require an estimate for
exceptional number fields.

There are $(p^3-p)(p-1)/6$ monic quartics consisting of a
nonzero linear root and an irreducible monic cubic, with
square constant term. Indeed each cubic comes from three
conjugate elements of $\mathbb F_{p^3}\setminus\mathbb F_p$.
For each cubic half the nonzero linear roots give the required
determinant. For each polynomial realize $D$ by multiplication
by $(a,b)$ in $\mathbb F_p\times\mathbb F_{p^3}$ with this
linear root and a root of the cubic. It is self-adjoint
for the form
$$
 c\,u_0 v_0+\operatorname{Tr}(u_1v_1).
$$
The trace form is nonsingular by separability. Choose $c$
to make the determinant square, hence equivalent to $J_0$.
Indeed after diagonalizing, each nondegenerate binary form
over an odd finite field represents one by intersection of
two translated or rescaled square sets of size $(p+1)/2$.
Split off norm-one lines until only the determinant square
class remains. This proves the equivalence used here.

Write $O$ for the orthogonal group of $J_0$ over this field.
The centralizer of this $D$ in $O$ has size four. An operator
commuting with multiplication by the generator is multiplication
by some element of the algebra, and being isometric requires
its square to be one. Thus each polynomial gives at least
$|O|/4$ distinct $D$ by conjugation. The form $J_0 D$ has
square determinant too, so there are exactly $|O|$ matrices
$A$ with $A^*A=D$. Finally
$|O|\ge(p(p^2-1))^2/2$ by the tensor product of two special
linear groups, whose kernel consists of the two simultaneous
scalar signs. Dividing the product of these lower bounds by
$p^{16}$ gives at least
$(1-p^{-2})^5(1-p^{-1})/96>1/300$.

In a 16-dimensional integer box of minimum side length $U$,
the proportion failing all tests is
$O(U^{-1/3}\log(2U))$. Use primes through $U^{1/3}$, omitting
two. Their number $s$ is $\gg U^{1/3}/\log(2U)$ for large $U$,
by the elementary prime lower bound. For example
$\binom{2m}{m}\ge4^m/(2m+1)$ and its prime powers contribute
at most $2m$ per prime by the factorial valuation formula.
Let $X_p$ be the success indicator on the box and $\delta_p$
the exact proportion modulo $p$. For a modulus $l$ up to
$U^{2/3}$ the discrepancy of the probability of any residue
event from the uniform one is $O(l/U)$ by counting each
coordinate. The Chinese remainder theorem therefore gives
$$
 \mathbb E\left(\sum_p(X_p-\delta_p)\right)^2
       \ll s+s^2 U^{-1/3}.
$$
On a failure for every prime the absolute sum is at least
$s/300$. This proves the estimate. The argument applies to
tensor coordinates since the map to $A$ is a signed permutation.

## 5. Bounding short independent labels in the ordinary regions

Use the [dyadic estimate](threefold.md#3-uniform-lattice-error-in-a-region),
with widths $H_w=R u_w(Y)$ and $R=8\sqrt L$. First take
regions with
$$
 \prod Y_j\le R^{1/9}.
$$
Every width lies between $R^{17/18}$ and $R^{19/18}$ and
their product is $R^{16}$. The box $|v_w|\le C H_w$ contains
all relevant labels in the reduced frame. By §4 the cost
of failures of the good-prime test is
$O(R^{16-17/54}\log(2R))$ per region. We now take a good
label with a second independent integral solution $M$ at
the same point.

**Cramer's rule.** Fix any nonzero polynomial minor of (3)
and also its opposite, obtained by complementing all four
row words. The opposite is nonzero too by acting with $B$
in every slot. Of these two choose $P$ on rows $I$ with
$\prod_{w\in I}u_w(Y)\le1$, possible since the products
are reciprocal. Treat $P(v)=0$ as an exceptional polynomial
zero set for now. For $P(v)\ne0$ let $q$ be the positive
gcd of **all** the evaluated four-row minors. The rational
coefficients writing $M$ in (3) have denominators dividing
$q$ by Cramer's rule for every nonzero minor. Some coefficient
after the first is nonzero, hence has magnitude at least
$1/q$.

Use the diagonal frame $a_Y^{-1}$ on both labels. Their
entries in that frame are $O(R)$ by the word bounds. By
equivariance of (3), a determinant replacing one of the
columns of degrees $3,3,5$ by $M$ is $O(R^{10})$ on our
chosen rows, since restoring the frame multiplies by
$\prod_{w\in I}u_w(Y)\le1$. Thus
$$
 q\mid P(v),\qquad 0<|P(v)|\ll q R^{10}.                 \tag{5}
$$

**Common divisors on a line.** There is an integral linear
combination $G$ of the minors coprime to $P$, by §3.
Indeed avoid the finitely many proper coefficient subspaces
defined by divisibility by each irreducible factor of $P$.
Choose a fixed primitive integer direction $e$ with
$P(e)\ne0$. Complete it to a unimodular basis, using $e$
last. In the resulting coordinates $(u,t)$ the polynomial
$P$ in $t$ has degree 12 with constant leading coefficient
$P(e)$. The resultant $\mathcal R(u)$ of $P,G$ in $t$ is a
nonzero integer polynomial, and $q$ divides $\mathcal R(u)$
by the polynomial Bézout identity for the resultant.
Only two fixed choices of $P$ and the corresponding auxiliary
data are needed. For related questions on common divisors
see [Bodin and Dèbes](https://arxiv.org/abs/2105.13883v3).
We give the quantitative estimate used here.

The cases $P(v)=0$ or $\mathcal R(u)=0$ cost
$O(R^{16-17/18})$ in the box, by the polynomial grid
bound in the original coordinates. For a fixed nonzero
polynomial this follows by induction on dimension, treating
points where a nonzero leading coefficient vanishes by the
induction hypothesis. Otherwise there are $O(R^\epsilon)$
candidate divisors $q$ for each line, since $\mathcal R(u)$
is bounded by a fixed power of $R$. Here and below we use
the elementary divisor bound. For every fixed $d$ and
$\delta>0$, both the divisor function and $d^{\omega(m)}$
are $O_\delta(m^\delta)$ up to constants depending on $d$,
where $\omega$ counts distinct primes. This follows factor
by factor, absorbing the finitely many small primes in the
constant.

Fix such a $q$. For $p^a$ exactly dividing $q$, set
$$
 l=\max\left(0,\left\lceil
       \frac{a-\operatorname{ord}_p P(e)}{12}\right\rceil\right).
$$
All integers $t$ satisfying $p^a\mid P(u,t)$ lie in at most
12 residue classes modulo $p^l$. If $l>0$ and 13 distinct
classes occur, interpolate the degree-12 polynomial at those
13 representatives. Each term in the leading coefficient
formula has valuation at least $a-12(l-1)$, strictly larger
than that of $P(e)$. This is impossible. Thus the divisibility
in (5) restricts $t$ to at most $12^{\omega(q)}$ classes modulo
a number at least $(q/|P(e)|)^{1/12}$.

By factoring $P(u,t)$ over $\mathbb C$, the size restriction
in (5) puts $t$ within $O((q R^{10}/|P(e)|)^{1/12})$ of at
least one of 12 roots. The number of integers satisfying both
conditions on this line, summed over the divisors of the
resultant, is therefore
$$
 O_\epsilon(R^{10/12+\epsilon}).                            \tag{6}
$$
The factor from the possible large common divisor cancels
against the residue spacing.

An integer line parallel to $e$ meeting the box has a first
integer point in it, within a bounded-width strip of a face
since subtracting $e$ leaves the box. Thus at most
$O(R^{16-17/18})$ lines occur. Multiply by (6) to obtain
$O_\epsilon(R^{16-1/9+\epsilon})$ in this region.
In particular this holds without assuming that the four
integral columns generate the saturated solution lattice.

## 6. The remaining regions and the collision identity

Use the [table of regions](threefold.md#4-where-a-second-leading-term-is-possible)
for the first, isolated label. In any $m=0$ region with
$\prod Y_j>R^{1/9}$, equation (8) there is already
$O(R^{16-1/9})$. All $1\le m\le3$ cost $O(R^{15})$ per
region. For $m=4$ use slot 0 for the largest height
scale as in [the boundary calculation](boundary.md).
The product of the four natural widths of its unchanged
entries $A,C_1,C_2,C_3$ is $R^4/Y_0$. Whenever this
exceeds $R^{1/3}$, (8) again suffices, now giving
$O(R^{16-1/3})$. Here $A$ is a scalar as in the boundary
note, distinct from the matrix in §§2–5.

It remains to handle the regions with $m=4$ and
$R^4/Y_0\le R^{1/3}$. The four forced zeros hold for
**every** allowed integral label at this point by the
width test. Use the notation $A,C_i,B_i,D$ for the first
tensor before unipotent translation and primes for the
second one. The unchanged entries $A,C_i,A',C_i'$ are
integers. The four ratios between opposite coefficients
before translation depend only on the periods. This applies
also with zeros by using the linear relation. In particular
$B_i'=C_i' B_i/C_i$ since $C_i\ne0$.
If $C_i A'-C_i'A=0$ for every $i$, the two labels are
proportional. Therefore at least one such difference
is nonzero. The translated $\{0,i\}$ coordinates
$b_i=B_i+A x_i$ and $b_i'=B_i'+A'x_i$ are integral, so
$$
 C_i b_i'-C_i'b_i=(C_i A'-C_i'A)x_i .                    \tag{7}
$$
Each of the four natural widths is at least one by spanning
for the first label. Thus the absolute denominator in (7)
is at most a constant times their product, hence
$O(R^{1/3})$. This limits the reduced $x_i$ to $O(R^{2/3})$
rational values.

For any one prescribed value of $x_i$, repeat the high
coordinate estimate of [the marked proof](threefold.md#3-uniform-lattice-error-in-a-region)
with this equality imposed. For each fixed low tuple the
eight-dimensional image has volume zero since the parameter
dimension drops to seven. The total of the errors is
$O(R^{15})$ uniformly in the value. Hence the cost here is
$O(R^{15+2/3})$ per region. This last argument allows any
independent second label, even if some of its four unchanged
entries vanish.

Summing over $O(\log^4(2R))$ dyadic regions and finitely many
sheets proves (2), absorbing logarithms by taking a smaller
positive $\epsilon$ in the preceding estimates. The sides
already have lower order by the marked proof. This finishes (1).

## 7. Checks

The [SymPy script](projection.py) verifies the alternating
determinant on the diagonal slice, the cubic pairing polynomial,
the identity (7) and the error exponents. It tests covariance
with invertible and singular maps and enumerates all admissible
quartic splitting types in the sieve for odd primes through 13.
These finite tests supplement the uniform arguments in prose.
Independent adversarial review is pending.

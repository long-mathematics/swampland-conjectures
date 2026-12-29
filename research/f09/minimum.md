# The first isolated imaginary self-dual fluxes on the threefold family

**Research theorem, pending independent review.** Take the
[resolved threefold family and free integral flux lattice](threefold.md).
The calculation also applies to the whole pure four-slot tensor
lattice on four independent elliptic curves. Let $Q=2\int F\wedge H$
on solutions of the imaginary self-dual equation. Keep all four
variables ordered.

**The least positive square of an isolated pair is six.**
At that square each of the four elliptic moduli, including the one
for the axiodilaton, has $j=0$. The counts are exact.

| Convention | All isolated | Hodge | Outside Hodge |
|---|---:|---:|---:|
| Integral labels at one such fiber | 240 | 72 | 168 |
| Pairs on the ordered Legendre base | 3840 | 1152 | 2688 |
| Orbits under the four independent full modular groups | 8 | 4 | 4 |

All are simple upstairs. On the Legendre base the projection
of the isolated pairs consists of 16 points. In the first two
rows opposite labels are counted separately. Modular orbits are
ordinary sets of equivalence classes, with no stabilizer weights.
No extra physical constraints or factor permutations are included.

The Hodge column is consistent with the
[Hodge rigidity theorem](../f22/rigidity.md). The issue here is
to control *all* solutions of self-duality, where the four-slot
tensor can have a nonzero extreme Hodge component.

## 1. A spectral isolation test for all squares

Split the four slots into two pairs. Both source $P$ and target
$H$ have integral form $R=B\otimes B$ of signature $(2,2)$,
even unimodular and with $R^2=1$. Use $R$ on the source to
write the tensor as an integral map $A:P\to H$. If $M$ is
the matrix of coefficients with the target indexing rows,
then $A=MR$. Write
$$
 A^*=R A^t R,\qquad D=A^*A,\qquad D'=AA^*.
$$
Thus $\operatorname{tr}D=Q$ and $|\det A|=|\det M|$.

On each side the involution $C=J_i\otimes J_j$ selects a
positive two-plane and its negative orthogonal complement
as the $+1,-1$ eigenspaces. Conversely every such positive
plane arises from exactly one ordered pair of periods upstairs.
Here is a verification. The tensor representation gives
$\mathrm{SL}_2(\mathbb R)^2\to\mathrm{SO}_0(2,2)$ with
injective Lie algebra map $(X,Y)\mapsto X\otimes1+1\otimes Y$,
as seen by partial traces. Dimensions agree, so the image is
an open subgroup, hence the whole connected group. This group
is transitive on positive planes. They are graphs of strict
contractions over a fixed positive plane, hence connected,
and nearby orthonormal frames can be lifted continuously to
isometries. The central plane is therefore enough for existence.
Equality of two involutions implies equality of the factors
up to reciprocal scalars, necessarily signs since they square
to $-1$. The lower left entry of $J(z)$ is negative, fixing
the sign and determining the period along with its diagonal.
These identifications and inverses are real analytic locally.

Self-duality is the equation $AC_P=C_H A$. Consequently at a
solution $A^*$ also gives the adjoint between the corresponding
positive metrics $R(-,C-)$, and $D,D'$ are diagonalizable over
the reals with nonnegative eigenvalues. Also $\ker D=\ker A$.
The following give a necessary and sufficient test for an
**isolated** solution upstairs.

* $D$ is diagonalizable over the reals with nonnegative spectrum
  and $\ker D=\ker A$.
* Every nonempty eigenspace of $D$, including for zero, is
  definite for $R$.

In this case the solution is unique upstairs. Indeed eigenspaces
are orthogonal for $R$, and $A$ carries every positive-eigenvalue
space by a similitude of that positive multiplier to the
corresponding space for $D'$. Take the forced signs on all
these spaces. The target complement has the same signature
as the kernel and is definite too, determining its sign. This
gives existence and uniqueness by the plane description.
Conversely at a solution a mixed-sign eigenspace permits a
continuous change of positive and negative splitting there.
For a nonzero eigenvalue use the image splitting as well.
For zero one may change the source alone. This excludes
isolation. The test works in every one of the three pairings.

## 2. Arithmetic of the characteristic polynomial

Write the characteristic polynomial of $D$ as
$$
 x^4-Qx^3+e_2x^2-e_3x+d^2,\qquad d=|\det A|.
$$
We need two congruences
$$
 e_2\equiv Q/2\pmod 2,\qquad e_3\equiv0\pmod 2.          \tag{1}
$$
Order the four basis elements in complementary pairs, and
denote the partner of $i$ by $\bar i$. The matrix $R$ exchanges
partners with signs. Write $D=RS$ with $S=A^t R A$ symmetric
of even diagonal. Opposite diagonal entries of $D$ agree,
so the sum of products of two distinct diagonal entries is
$Q/2$ modulo two. The off-diagonal products
$D_{ij}D_{ji}$ on unordered pairs cancel modulo two under
simultaneous complementation, since $S$ is symmetric.
A fixed pair consists of partners and its product vanishes
modulo two by evenness. Summing principal two-row minors proves
the first congruence. The adjugate of $D$ is self-adjoint
for $R$ since it is a polynomial in $D$. Its diagonal also
comes in identical pairs, so its trace $e_3$ is even.

For rank three at an isolated solution, $e_3$ is a positive
multiple of four. Indeed the rational source and target supports
of the tensor are nondegenerate rank-three spaces by §1.
Intersect each with the integral lattice. The resulting
saturated sublattices have even determinant, since alternating
matrices in odd dimension are singular modulo two. In integral
bases of the supports the tensor has an integral coefficient
matrix $U$, by extending bases of the saturated sublattices.
The product of the three nonzero eigenvalues is then
$$
 e_3=(\det U)^2\det R_{\rm source}\det R_{\rm target},      \tag{2}
$$
by restricting the contraction to its support. Here the two
Gram matrices are those of the integral support lattices.
For rank two the analogous formula gives $e_2$. In that
case the kernel is a definite plane by isolation, so the two
supports are also definite. A definite even binary lattice
has determinant at least three, being positive in determinant
and congruent to zero or three modulo four. Thus $e_2\ge9$
at rank two.

## 3. Small squares force hexagonal periods

The square is even. Rank below two is impossible by definiteness
of the kernel. At rank two the arithmetic-geometric mean gives
$Q\ge2\sqrt{e_2}\ge6$, at rank three $Q\ge3\sqrt[3]{4}>4$.
At rank four $Q\ge4\sqrt{d}$, with equality at four requiring
all eigenvalues one. This is a mixed eigenspace. Thus there
are no positive isolated pairs below six.

Let $Q=6$. In each of the three pairings $d\le(6/4)^2$,
so $d$ is zero, one or two.

**Excluding determinant two.** At $d=2$ the product of the
eigenvalues is four. Then
$$
 12< e_2\le6(6/4)^2,\qquad
 4\cdot4^{3/4}\le e_3\le4(6/4)^3.
$$
The lower bounds follow by geometric means of the pair and
triple products, with equality impossible for the first.
The upper bounds follow by averaging any two unequal entries
with fixed sum until the maximum is attained at equal entries.
Thus $e_2=13$ and $e_3=12$ by (1). The polynomial is
$(x-1)^2(x-2)^2$. The two orthogonal eigenprojectors $2I-D$
and $D-I$ are integral. Definiteness would split the even
unimodular lattice into definite unimodular binary lattices,
impossible by the determinant restriction.

**A singular pairing exists.** Write the determinants of the
ordinary coefficient matrices with pair orders $12|34,13|24,14|23$
as $a,b,c$ using lexicographic order within each pair.
Then $a-b+c=0$. This is a polynomial identity by determinant
expansion. The [certificate](minimum.py) sums all 72 signed
monomials and checks that every coefficient is zero. Since
three odd integers cannot satisfy it, at least one pairing
is singular. Work in that pairing.

**Rank two.** Equality must hold in the rank-two bound,
so both definite support lattices have determinant three.
Their orthogonal complements have the same absolute determinant
by unimodularity and saturation. In particular both positive
plane lattices, on source and target, have determinant three.

**Rank three.** Here $e_3\le8$ by arithmetic-geometric mean.
At eight the three nonzero eigenvalues all equal two, violating
definiteness. Hence $e_3=4$ by (2). Also
$3\cdot4^{2/3}\le e_2\le12$, so (1) leaves nine or eleven.
At eleven the cubic for the nonzero eigenvalues becomes
$t^3-t+2$ under $x=t+2$. Both its local extreme values are
positive, impossible for three real roots. Thus $e_2=9$ and
the polynomial is $x(x-1)^2(x-4)$.

The repeated eigenspace is a definite plane, with projection
$D(4I-D)/3$. Therefore three times the projection to the positive
plane is integral, whether that plane is the repeated eigenspace
or its complement. The same argument applies to $D'$.
For the primitive intersection $\Lambda$ with a rational plane,
orthogonal projection of the ambient lattice gives exactly
$\Lambda^\vee$. Indeed integral functionals extend by saturation
and are represented by unimodularity. This argument also gives
the equality of absolute complementary determinants used above,
by projecting the quotient by the orthogonal sum to either
discriminant group. Here $3\Lambda^\vee\subseteq\Lambda$,
so its determinant divides nine. The even binary restriction
forces three on both sides.

**Conclusion.** The positive plane of two elliptic slots is
their real type $(1,1)$ space. As in the [elliptic lattice
argument](../f22/rigidity.md#the-elliptic-curves), a binary
Hodge lattice of determinant three gives two isomorphisms
whose quotient is a primitive sixth-root automorphism.
Consequently all four elliptic curves have $j=0$.

## 4. Counting on the hexagonal fiber

At $\rho=(1+i\sqrt3)/2$ write
$J=U/\sqrt3$ with
$U=\left(\begin{smallmatrix}-1&2\\-2&1\end{smallmatrix}\right)$.
The [standard Python certificate](minimum.py) uses rational
row reduction of $U^{\otimes4}-9I$. Its kernel has dimension
eight. In the eight free word coordinates the expression of
the pivot words has denominator three. Each diagonal entry
of the inverse restricted Gram matrix is $8/9$.
By Cauchy–Schwarz the square of each free coordinate is at
most $6\cdot8/9<9$ for square at most six. The program tests
the entire integer box $[-2,2]^8$, requiring integrality of
every pivot word as well.

It checks type by the sum of the four single-slot generators
and computes the real differential rank by varying the four
$U$'s in the product separately. The two directions used in
each slot are the commutators with the traceless diagonal
generator and the upper elementary matrix. They are independent
tangents to the conjugacy orbit. By the [tangent criterion](regions.md#2-exact-tangent-test)
a full-rank solution is isolated and simple. At square four
there are 54 Hodge and 54 other labels, all of rank four.
At square six the counts are 72 Hodge and 168 others, all
of rank eight. This proves existence and the first row.

Each elliptic factor has two Legendre parameters at $j=0$,
the roots of $\lambda^2-\lambda+1=0$. The count on the
Legendre base therefore multiplies by 16. Finally all these
periods lie in one orbit under independent full modular changes.
The stabilizer at $\rho$ is generated in each slot by
$\left(\begin{smallmatrix}1&-1\\1&0\end{smallmatrix}\right)$,
as follows by solving the fixed-point equation or using the
six units of the Eisenstein integers. The program closes
the set of labels under these four generators. The Hodge
orbit sizes are $6,6,6,54$ and the other sizes $6,54,54,54$,
giving the last row.

# A sharp Hodge tadpole bound for products of elliptic curves

**Research theorem, pending independent review.** This gives
a uniform geometric case of [Grimm and Monnee, Conjecture 3](https://arxiv.org/pdf/2311.09295v3#page=28).
No conjectural comparison input is needed.

Let a family over a smooth complex base $M$ be locally a
product of $N$ elliptic families, with integral product
polarization $\Theta=\sum d_i\omega_i$. Here $\omega_i$ is
the degree-one point class on factor $i$ and $d_i$ is any
positive integer. Repetitions and arbitrary dependence of
the elliptic moduli are allowed. Use the integral primitive
cohomology in any even degree $2p\le N$ with form

$$
 Q(v)=(-1)^p\int v^2\,\frac{\Theta^{N-2p}}{(N-2p)!}.
 \tag{1}
$$

For each integral Hodge class $v$ the germ of its Hodge locus
has complex codimension at most

$$
 \frac23 Q(v).
 \tag{2}
$$

The rank of the first-order Hodge conditions obeys the same
bound. In particular if $\dim M>2L/3$, every component of
the marked Hodge locus of square at most $L$ has positive
dimension. The bound holds for finite direct sums with their
orthogonal sum form and for isometric integral subvariations.
The unnormalized convention omitting the factorial in (1)
only increases the allowed right side.

**Sharpness.** Already for $2p=4$ there are examples with
$4b$ independent variables and a reduced isolated Hodge pair
of square $6b$ for every $b\ge1$. Thus a fixed additional
dimension threshold cannot lower the coefficient $2/3$ for
this class of variations. Here $L$ bounds self-intersection
as in Conjecture 3, equation (4.7). A convention using half
the self-intersection changes the coefficient.

The key is a tensor minimum. For $2s$ possibly different
elliptic curves, any nonzero integral tensor of type $(s,s)$
in the product of their first cohomologies has square at
least $2^s$. Equality forces a partition into pairs, with
the tensor a product of integral elliptic isomorphisms,
using alternating duality. This is quite different from
the [minimum for self-duality](../f02/minimum.md).

This result does not settle the general conjecture. In particular
the sharp examples use primitive fourth cohomology of abelian
varieties of increasing dimension. The problem for middle
cohomology of strict Calabi–Yau fourfolds remains open.

The [companion note](rigidity.md) classifies the four-slot tensors
at square six and derives exact counts and optimal isolating squares,
with a [lattice check](hexagonal.py) in standard Python.
The [Lean file](Weighted.lean) checks the weighted inequality,
averaging over embeddings given the logarithmic form of (6) and
the numerical conversion of minimum and parity to the rank bound.
It uses Lean 4.36.0 with mathlib at `fc4f59e`. The axiom reports for
`HodgeWords.norm_bound` and `HodgeWords.rank_budget` list only
propositional extensionality, classical choice and quotient soundness.
The arithmetic input, equality analysis and geometry are proved in
prose.

## 1. A weighted binary calculation

Let $\mathcal S$ be a nonempty collection of distinct binary
words of length $m$, all with the same number of ones.
Give the coordinates weights $w_i\ge b>0$, and write $W$
for their sum. For $\epsilon\in\mathcal S$ let $q_\epsilon$
be the least total weight of a set of positions whose values
on $\epsilon$ distinguish it from all other words. Put

$$
 \delta_\epsilon=W-2q_\epsilon.
$$

This is nonnegative. Indeed keeping all the ones or all the
zeros suffices, by the common word weight.

Order the positions by increasing $w_i$, breaking ties
arbitrarily. Read them in that order. At a position whose
value is already forced by the prefix, skip it. Otherwise
branch on it. Write $d_\epsilon$ for the number of branches
along the path to $\epsilon$. Then

$$
 \delta_\epsilon\ \ge\ b\max(0,m-2d_\epsilon),
 \qquad \sum_\epsilon 2^{-d_\epsilon}=1.                 \tag{3}
$$

The second identity is the leaf probability sum with fair
branching. For the first, induct on length, with the empty
word immediate. In the suffix conditioned on the first value
the remaining words still have common weight in the sense of
number of ones. If the first position is forced, deleting it
subtracts its weight from $\delta$ and leaves the branch count
unchanged. Otherwise $q_\epsilon$ is at most the first weight
plus the conditional cost on the suffix. Thus
$\delta_\epsilon\ge\delta_{\rm suffix}-w_1$. If
$m-2d_\epsilon>0$, apply induction with lower bound $w_1$
and suffix branch count $d_\epsilon-1$, obtaining
$w_1(m-2d_\epsilon)$ after subtraction. In the other case
nonnegativity suffices.

Suppose now $m=2s$, with $s$ ones, and $b>\frac12\log 2$.
It follows that

$$
 \sum_{\epsilon\in\mathcal S} \exp(\delta_\epsilon)
 \ \ge\ \sum_{\epsilon\in\mathcal S}2^{s-d_\epsilon}=2^s.
 \tag{4}
$$

We need one equality condition. If equality holds then
**two fixed positions are opposite in every word**. Indeed
equality forces $d_\epsilon=s$ and $\delta_\epsilon=0$
on every path, for every ordering of ties. The first assertion
follows from strictness when $d_\epsilon<s$ and from
$\exp(\delta_\epsilon)\ge1$ when $d_\epsilon>s$.

Let $I$ be the set of positions of minimum weight $w$, and
fix any path. Suppose it branches $a$ times in $I$.
If there is a remaining weight, let $w'>w$ be the next one.
After the queries in $I$ the entire prefix is known, and by
(3) the conditional suffix has excess at least
$w'\max(0,2a-|I|)$. Using the $a$ queries and the best suffix
test gives

$$
 0=\delta_\epsilon\ \ge\
 w(|I|-2a)+w'\max(0,2a-|I|).
$$

Therefore $2a=|I|$ and the suffix excess is zero. If $I$
is all positions, the same statements hold with empty suffix.
Both the full word and the conditional suffix have equal total
weight in ones and zeros, since otherwise the cheaper of these
two tests gives positive excess. Thus each word has equally
many ones and zeros within $I$.

Take the uniform distribution on $\mathcal S$ and write the
bits as signs $Z_i$. Every actual branch is fair under this
distribution since all leaves are at depth $s$. No position
in $I$ is constant, since the argument with that position
first in (3) would give strictly positive excess for every
word. More explicitly, skipping a forced positive-weight
position gives $\delta_\epsilon=w_i+\delta_{\rm suffix}>0$.
Any minimum position can be read first, so is balanced.
Any two can be read first and second. The second is then
either fair on both branches or forced on both with opposite
values, by marginal balance. Consequently
$\mathbb E[Z_i Z_j]\in\{0,1,-1\}$ for distinct $i,j\in I$.
Multiplying $\sum_{j\in I} Z_j=0$ by any $Z_i$ in this set
and taking expectations shows that some correlation must
be $-1$. This proves the equality condition.

## 2. Reducing the tensor minimum to imaginary quadratic periods

Write $V_i=H^1(E_i,\mathbb Z)$ with unimodular alternating
pairing $B_i$. For $2s$ slots put $Q_0=\bigotimes_i B_i$.
On type $(s,s)$ the form $Q_0$ is the positive tensor Hodge
metric. In oriented symplectic bases at the imaginary unit
it is Euclidean on that space. A real tensor is of type
$(s,s)$ exactly when it is fixed by the simultaneous Hodge
circle, equivalently killed by the infinitesimal action of
the tuple of elliptic complex structures $J_i$.

We may change the complex structures to imaginary quadratic
ones while keeping the same integral tensor $v$ of Hodge type
and the same square. Here is an elementary argument. Let
$\mathfrak h\subset\bigoplus_i\mathfrak{sl}_2(\mathbb Q)$
be the rational Lie algebra annihilating $v$. Its real
extension contains the tuple $J$. Each projection is a
rational line or all of $\mathfrak{sl}_2$. Indeed over the
reals a subalgebra containing an elliptic generator contains
either just its line or also the complementary two-plane on
which bracketing with it is a rotation. In the line case
the elliptic center is already imaginary quadratic, since
the complex structure is proportional to a rational matrix.

On the full projections the derived algebra is a product of
diagonally embedded copies of $\mathfrak{sl}_2$ with rational
automorphisms. To see this, a subalgebra surjecting onto each
of a list of simple factors is of this form by induction.
Project off the last factor. The kernel is an ideal in the
last simple factor, hence either the full factor or zero.
In the latter case the subalgebra is the graph of a
surjection from the previous product, which factors through
one simple factor by commuting of the distinct images.
Each rational automorphism of $\mathfrak{sl}_2$ is conjugation
by a rational matrix. Indeed the image of
$\operatorname{diag}(1,-1)$ has adjoint eigenvalues $0,2,-2$,
so is rationally diagonalizable with eigenvalues $1,-1$.
The remaining automorphism scales the two root vectors by
reciprocal rational factors.

The projection of $\mathfrak h$ to the full factors is itself
such a product and hence perfect. Its derived algebra lifts
back with zeros on the line projections. We can thus replace
the generator of each diagonal block of $J$ by the standard
complex structure at $i$, keeping its prescribed rational
conjugates and leaving all line projections unchanged.
Conjugations within a block preserve the chosen half-plane
since the original tuple has that property. This gives the
claimed replacement. Only the auxiliary Hodge structures have
changed. There is no modification of the integral lattice.

## 3. The arithmetic inequality

Work now with imaginary quadratic periods. Take on each
lattice an eigenfunctional $(x,y)\mapsto x+\tau_i y$ and
its conjugate, where $\operatorname{Im}\tau_i>0$, choosing
the same Hodge convention in all slots. Put
$h_i=2\operatorname{Im}\tau_i$. The two functionals divided
by $\sqrt{h_i}$ give a unitary coordinate map for the Hodge
metric on the complexified lattice. Indeed on real vectors
the squared norm is $|x+\tau_i y|^2/\operatorname{Im}\tau_i$,
the determinant-one metric for this complex structure.

Evaluate the tensor $v$ on a choice of these functionals
in each slot, **without** the normalization. Denote the
value by $t_\epsilon$ for the associated binary word.
The support $\mathcal S$ of nonzero values consists of words
with $s$ ones, by Hodge type, and
$$
 Q_0(v,v)=\sum_{\epsilon\in\mathcal S}
             \frac{|t_\epsilon|^2}{\prod_i h_i}.             \tag{5}
$$

Let $K_i=\mathbb Q(\tau_i)$ and let $\mathfrak a_i$ be the
fractional ideal generated by $1,\tau_i$ in its maximal
order. Write $N_i$ for its absolute ideal norm, and set
$$
 H_i=h_i/N_i,\qquad w_i=\log H_i.
$$
The lattice $\mathbb Z+\mathbb Z\tau_i$ has finite integral
index in $\mathfrak a_i$. Comparing areas gives $H_i$ equal
to this index times $\sqrt{|\operatorname{disc}K_i|}$.
Thus $H_i\ge\sqrt3$, also for nonmaximal endomorphism orders.
Only ideals of maximal orders are used. For ideal norms and
extension see [Sutherland, Lecture 6, §§6.1–6.2](https://math.mit.edu/classes/18.785/2021fa/LectureNotes6.pdf).

Let $K$ be the compositum of the $K_i$, of degree $d$.
Fix $\epsilon\in\mathcal S$ and let $I$ be a set of positions
distinguishing it as in §1. Write $\alpha_i$ for the chosen
$\tau_i$ or $\bar\tau_i$ and $\mathfrak b_i$ for the ideal
generated by $1,\alpha_i$ extended to $K$. Its absolute norm
in $K$ is $N_i^{d/2}$. Fix the evaluations in $I$ and leave
the remaining choices as formal variables $z_j$. This gives
a multiaffine polynomial $F$ with coefficients in
$\prod_{i\in I}\mathfrak b_i$, by integrality of the tensor.
On the remaining grid of pairs $\alpha_j,\bar\alpha_j$ it
vanishes except at the indicated corner. Hence interpolation
gives
$$
 F=c\prod_{j\notin I}(z_j-\bar\alpha_j),\qquad c\ne0.
$$
The ideal generated by **all** its coefficients therefore
satisfies
$$
 (c)\prod_{j\notin I}\overline{\mathfrak b_j}
 \ \subseteq\ \prod_{i\in I}\mathfrak b_i .
$$
Taking norms, and then multiplying in the differences
$\alpha_j-\bar\alpha_j$ whose absolute values in every
embedding are $h_j$, gives
$$
 \frac{|N_{K/\mathbb Q}(t_\epsilon)|^{2/d}}{\prod_i h_i}
 \ \ge\ \frac{\prod_{j\notin I} H_j}{\prod_{i\in I}H_i}.
 \tag{6}
$$
In particular the left side is at least
$\exp(\delta_\epsilon)$ by choosing $I$ of least weight.

Every embedding of $K$ acts on binary words by interchanging
the two functionals at some positions.
It permutes the nonzero values with their indexing words
because the tensor has integer coefficients. Thus summing
the arithmetic means of $|\sigma(t_\epsilon)|^2$ over all
words gives the same numerator sum as in (5). The geometric
mean lower bounds (6), followed by (4) with
$b=\log\sqrt3$, prove
$$
 Q_0(v,v)\ \ge\ 2^s .                                       \tag{7}
$$
This uses no common-field or common-order assumption.

## 4. Equality in the tensor minimum

At equality the support has two opposite positions by §1.
In these two slots the tensor lies in the type $(1,1)$
space, and in the others it lies in type $(s-1,s-1)$.
More precisely the integral tensor belongs to
$L_1\otimes L_2$, where $L_i$ is the integral Hodge lattice
on the indicated group of slots. Indeed contraction against
any integral functional in one group lands in the Hodge
lattice of the other by the support condition. Both Hodge
lattices are saturated, so choose integral bases extending
bases of them. The claim follows, and the first lattice
has rank at most two.

We recall the elementary rank-two tensor estimate in the
needed form. Let $\mu_i$ be the minimum nonzero **squared**
length in two positive lattices. A rank-two tensor in their
product can be written as $a_1\otimes b_1+a_2\otimes b_2$
with both pairs independent integral vectors, by integral
matrix reduction. Its squared length is
$\operatorname{tr}(G_aG_b)$ for the two Gram matrices and
hence at least $2\sqrt{\det G_a\det G_b}$. The generated
binary lattices have determinants at least $3\mu_i^2/4$
by reducing a basis at a shortest vector. Thus the squared
length is at least $3\mu_1\mu_2/2$.

By (7) rank two is impossible at equality. Rank one gives
a product of integral tensors, necessarily attaining (7)
in both factors. Iterating gives $s$ pair tensors. For
$s=1$ alternating duality identifies a Hodge tensor with
an integral intertwiner of the complex structures. Its
square is twice its determinant. At square two this is
an isomorphism, and such examples attain (7) by products.

The factorization is an identity of integral tensors, so
it also holds for the original complex structures in §2.
The original Hodge circle fixes the product and must therefore
preserve each real factor line. A compact connected group
acts trivially on a real line, so every pair is Hodge for
the original structures too. This proves the equality
classification in full.

## 5. The primitive integral lattice

Consider all degree-one slots of a Künneth sector, say $2s$.
In the other $a=N-2s$ slots put $r=p-s$. Each coefficient
$v_I$ is indexed by the $r$-subset receiving point classes.
It is itself an integral Hodge tensor of type $(s,s)$ since
the Künneth splitting is integral and by Hodge structures.
For $s=0$ it is just an integer.

In this section $I$ ranges in the $a$ other slots. Write
$d_I=\prod_{i\in I}d_i$, $P=\prod_{i=1}^a d_i$, and
$u_I=v_I/d_I$. The condition of being killed by
$\Theta^{a-2r+1}$ reads
$$
 \sum_{I\subset J,\ |I|=r}u_I=0 \qquad (|J|=a-r+1),
$$
after dividing by the common degree and factorial factors.
Thus sums over $I$ avoiding any specified $r-1$ positions
vanish. The same holds when avoiding fewer positions, by
summing over all enlargements with their constant multiplicity.
Inclusion-exclusion then gives
$\sum_{I\supset H}u_I=0$ for every $|H|<r$ and
$$
 \sum_{J\cap I=\varnothing} u_J=(-1)^r u_I.
$$
For $r=0$ only the last formula is needed and is immediate.

With the regrouping sign $(-1)^s$ in the tensor slots, (1)
therefore gives the following exact contribution of this
sector, orthogonal to all others.
$$
 (-1)^r P \sum_{I\cap J=\varnothing} Q_0(u_I,u_J)
   =\sum_I \frac{P}{d_I^2} Q_0(v_I,v_I).                   \tag{8}
$$
Here $Q_0$ on zero tensor slots means ordinary multiplication.
The first expression is integral by $I\cap J=\varnothing$,
and even for $s>0$. Indeed when $r>0$ the terms come in
equal pairs, and at $r=0$ complementary tensor words pair.
All nonzero terms on the right are positive.

**A coefficient with weight at least one.** Order the $a$
slots by nonincreasing $d_i$. Take the lexicographically first
binary word in the nonzero support of $u$, preferring 0 to 1.
In every prefix it has at most as many ones as zeros. To see
this, write the coefficient array as a square-free homogeneous
polynomial $f$ with vector coefficients, and let
$\partial=\sum_i\partial/\partial x_i$. The sums over
supersets give $\partial f=0$. More generally suppose a
nonzero remaining polynomial $g=g_0+x_i g_1$ is killed by
$\partial^b$ for $b\ge1$, using just the remaining variables.
If $g_0\ne0$, read 0. Then $g_0$ is killed by the remaining
derivative to power $b+1$, by the constant and linear terms
in $\partial^b g$. If $g_0=0$, read 1. Then $g_1\ne0$ is
killed by the remaining derivative to power $b-1$, so this
choice requires $b\ge2$. Starting at $b=1$ proves the prefix
claim. Match each 1 to a distinct preceding 0. Their degrees
and the unmatched degrees, all at least one, show that
$d_I^2\le P$ for this word.

In fact if $r>0$ there are two nonzero coefficients whose
weights in (8) sum to at least two. Let $i$ be the first 1
of the leading word $I$. Match this 1 to position 1, which
is a 0, and continue the preceding matching. Thus
$P/d_I^2\ge d_1/d_i$. The vanishing sum over supersets of
$I\setminus\{i\}$ gives another nonzero coefficient with
$J=(I\setminus\{i\})\cup\{j\}$. Its weight is
$(P/d_I^2)(d_i/d_j)^2$. The two weights have product at
least one because $d_j\le d_1$. Thus their sum is at least
two.

Consequently any nonzero sector with $s>0$ has contribution
at least $2^s$, and at least $2^{s+1}$ if $r>0$. If equality
holds at $2^s$, there is just one coefficient and it attains
the tensor minimum.

## 6. Codimension and differential rank

In a nonzero sector with $s>0$, keeping the $2s$ elliptic
period coordinates fixed suffices to preserve all the Hodge
conditions of that sector. If the sector has the minimum
square $2^s$, §4 instead gives at most $s$ holomorphic
equations. Each requires the two points of a pair to be
related by the fixed integral isomorphism acting fractionally
linearly on their period coordinates. Otherwise the sector
has square at least $2^s+2$ by evenness. The uniform ratios
follow from
$$
 \frac{s}{2^s}\le\frac12,\qquad
 \frac{2s}{2^s+2}\le\frac23 ,
$$
the latter equivalent to $2^s+2\ge3s$ for $s\ge1$.
The sectors with $s=0$ impose no Hodge equation.

Take all these sufficient equations at once in a local
marking. They are holomorphic on the base and hold at the
given point. The analytic dimension theorem gives a germ
through it of codimension at most their number. It lies in
the marked Hodge locus, proving (2). For a statement on
each irreducible branch take a point of that branch off
the other local branches. The differential rank bound
follows too. In the nonminimum case the equations factor
through at most $2s$ period coordinates. In the minimum
case the tensor remains Hodge modulo first-order variations
preserving each pair, by differentiating the product. One
can do this first on independent period variables, where the
pair graphs are smooth with disjoint coordinates, and then
pull the differential back to the given base. No transversality
assumption on that base is needed.

## 7. Sharp isolated examples

For four independent elliptic curves take all four periods
equal to $\rho=(1+i\sqrt3)/2$. In the convention in which
the elliptic Weil operator is proportional to
$$
 A=\begin{pmatrix}-1&2\\-2&1\end{pmatrix},
 \qquad A^2=-3\,\mathrm{Id},
$$
take the symmetric tensor whose word coefficients by number
of second letters are
$$
 (2,1,1,1,2).
$$
Its square is $2\cdot 2^2-8+6=6$. It is Hodge. In binary
quartic notation it is $2(X^2+XY+Y^2)^2$, invariant under
the circle of the form
$\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$.

Here is a direct check including isolation. In a common
eigenbasis all six balanced word coefficients are equal by
symmetry, and nonzero since the tensor is nonzero of Hodge
type. Write their value as $c$. The four independent
infinitesimal period changes turn one holomorphic letter
into an antiholomorphic one. In the four output words with
one holomorphic letter remaining, the matrix is $c$ times
the four-by-four matrix with zeros on the diagonal and ones
elsewhere, up to conventions for the sign of the tangent
map. Its determinant is $-3c^4$. Thus the first-order Hodge
conditions have rank four. This gives a reduced isolated
Hodge point by the holomorphic inverse function theorem.

For $b$ such blocks on $4b$ independently varying elliptic
curves take the sum of their pullbacks in fourth cohomology
with all $d_i=1$. Each term is primitive by its four
degree-one slots. The terms are orthogonal and (1) gives
the same square six per block. Their infinitesimal conditions
are independent by Künneth projection. This gives square
$6b$ and rank $4b$ as asserted. One may take the Legendre
base with full level-two markings locally, or any local
period charts. The examples also disallow any smaller
common coefficient in (2) after discarding all base
dimensions below a fixed bound.

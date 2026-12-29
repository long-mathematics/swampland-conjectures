# F13 and F14 · One index on the closed dual effective cone

29 December 2026 · Conditional research draft · [Earlier interior theorem](README.md)

## Result and convention

Let $X$ be a smooth connected projective complex threefold with
$K_X\simeq\mathcal O_X$ and $h^1(\mathcal O_X)=0$. Write $E$ for
the cone of finite nonnegative sums of effective divisor classes, $M$
for the closed movable divisor cone, and $C=E^\vee$ in curve space.
Write $G$ for the numerical pseudo-automorphism group.

**Inputs.** Assume that translates under $G$ of a rational polyhedral
cone in $M\cap E$ cover the big movable classes, and translates of a
rational polyhedral cone in $E$ cover the big cone. These are the two
covering assertions supplied by [Xingying Li, Theorem A, v2](https://hexagonmath.org/pdf/2612.03531v2#page=1)
with zero boundary. We use the theorem as a hypothesis. We checked its
statement and have not independently certified the proof. No claim
about disjoint interiors is required. [The F11 dependency audit](../f11/README.md)
checks a second source, Liu v3, and reduces both hypotheses to a single
cover of the movable interior by translates of an effective polyhedral cone.

**Conclusion.** One integer $k=k(X)>0$ works for every integral
$q\in H_2(X,\mathbb Z)$ with nonzero real image in $C$. There is an
effective one-cycle in class $kq$ with connected support. Its components
can be taken smooth, through a common general point, avoiding any
prescribed closed subset of codimension at least two. The common point
may range over a dense open depending on the charge and excluded set.
One can also represent $kq$ by a holomorphic map from a connected nodal
curve, with nonconstant restriction to every component.

This answers the two geometric questions on [p. 42 of Alim, Heidenreich
and Rudelius](https://arxiv.org/pdf/2108.08309v1) under the stated inputs
and cycle convention. Multiplicities are essential. The connected
**reduced embedded** interpretation fails even for F13, as shown below.
No claim about a single quantum particle or a nonzero enumerative
invariant follows.

## 1. A rational orthogonality alternative

By Serre duality $h^2(\mathcal O_X)=0$. Thus real divisor classes
span degree two and the numerical pairing identifies the free curve
lattice with the dual of the integral divisor lattice, by the exponential
sequence, hard Lefschetz and the universal coefficient theorem. Small
birational maps identify divisor lattices by strict transform and curve
spaces by duality. They preserve effectivity, movability and divisor
volume, the latter by equality of section spaces. We only transport
actual curves lying entirely on the common isomorphism open.

For a nonzero integral $q\in C$ put
$$
b(q)=\inf_{D\ {\rm big}}\frac{q\cdot D}{\operatorname{vol}(D)^{1/3}}.
$$
One may restrict to big movable $D$ by divisorial Zariski decomposition,
discarding an effective part at unchanged volume. Equivalently one can
use movable approximations by the moving parts of large complete
linear systems and Fujita approximation.

If $b(q)=0$, there exists a **nonzero rational** $P\in M\cap E$
with $q\cdot P=0$. Indeed let $P_1,\ldots,P_s$ be nonzero integral
generators of the first covering cone. If no such orthogonality holds
then $q\cdot gP_i\ge1$ for every $i,g$. For
$D=g\sum t_iP_i$ with $t_i\ge0$ we have
$$
q\cdot D\ge\sum t_i,\qquad
\operatorname{vol}(D)^{1/3}\le B\sum t_i
$$
by the maximum $B$ on the fixed coefficient simplex and invariance.
This contradicts the infimum. Merely taking a real limiting direction
would not give the rational divisor needed here.

If $b(q)>0$, [Lehmann–Xiao, Definition 3.1 and Theorem 3.12](https://arxiv.org/pdf/1607.05337)
give $q=\langle D^2\rangle$ for a big movable real divisor $D$, since
their polar volume is $b(q)^{3/2}$. Here we use the duality of
pseudo-effective divisors and movable curves.

In both cases use [Kawamata, Theorems 1.9 and 2.3](https://arxiv.org/pdf/alg-geom/9701006)
to pass by flops to a projective nef model $Y$. The threefold flops
preserve smoothness ([Kollár, Flops](https://doi.org/10.1017/S0027763000001240)).
For the second case the positive product is the ordinary square there.
For example, differentiate the equal volume functions across the marking,
using the volume derivative formula at the big nef class.
For the first case the rational effective nef class is semiample up
to numerical equivalence. Indeed take an effective rational representative
by solving the finite rational coefficient system, scale down to a klt
boundary and apply threefold log abundance. Here the effectivity in
the covering assumption is important.

We now give individual cycles up to positive rational scaling. Each
construction lets every supporting curve pass through a general point
and miss a fixed closed set $Z\subset Y$ of codimension at least two.
This suffices after transport, since the exceptional sets of the small
maps and the closure of the transform of any prescribed excluded set
can be included in $Z$.

## 2. Positive polar volume

On $Y$ write $D$ as a finite positive real sum of rational big nef
classes $A_i$. This follows from local rational polyhedrality in the
big cone, by taking a small rational box there and intersecting with
the nef inequalities. Expanding the square gives $q$ in the cone of the
finitely many rational products $A_i A_j$. The coefficients can now
be chosen rational by rational linear feasibility. No rational square
root or inverse Lefschetz operator on a divisorial wall is required.

Each product up to a positive integer factor is a smooth irreducible
complete intersection of two general basepoint-free multiples. The
first system has three-dimensional image and the second on the general
surface has two-dimensional image by positivity of $A_i A_j^2$
for big nef classes. Bertini applies twice. The first divisor cuts
$Z$ in at most finitely many points and the second misses those.
Incidence with a marked point before restricting to good pairs is
a product of projective bundles over $Y$. Hence the good incidence
still dominates and its image contains a dense open. Intersect these
opens for all products and clear denominators.

The [surface argument](wall.md) strengthens this case to one smooth
connected representative for every sufficiently divisible multiple,
without either covering hypothesis.

## 3. Zero polar volume

The divisor $P$ gives a contraction $f:Y\to B$ with connected fibers
and $P=f^*H$ for an ample rational $H$. The base has dimension one
or two since $P$ is nonzero and $q$ is strictly positive on big
divisors. Denote the geometric generic fiber by $F$. It is smooth
connected with trivial canonical bundle.

**Descent to the fiber.** Any rational divisor class $D$ whose
restriction to $F$ is ample satisfies $q\cdot D\ge0$. A sufficiently
divisible multiple has a section on the generic fiber by base change.
A rational section extending it has poles only over proper subsets
of the base. Add a pullback of a sufficiently large member of a
multiple of $H$ vanishing on those images with adequate multiplicities.
This costs zero against $q$. Now apply the assertion to $\epsilon A\pm D$
for $A$ ample, $\epsilon>0$ rational and $D|_F$ numerically zero.
Letting $\epsilon$ tend to zero shows that $q$ factors through
$$
V=\operatorname{im}\big(N^1(Y)_{\mathbb Q}\to N^1(F)_{\mathbb Q}\big).
$$
This also handles relative degree-zero divisors that do not come from
the base.

For a curve fiber, $V$ is the degree line, so $q$ is a positive
rational multiple of the general fiber class. General fibers miss
$Z$ since the base is a surface.

For a surface fiber the intersection form on $V$ is nondegenerate by
the Hodge index theorem, since $V$ contains an ample class. There is
a unique $R\in V$ with $q\cdot D=R\cdot D|_F$ for all $D$. It is
nonzero and nef on the **whole** geometric fiber. Indeed any integral
curve on $F$ is defined over a finite extension of the base function
field. Sum its distinct conjugates over a Galois closure and take the
closure of the descended divisor on $Y$. This is effective and Cartier
on smooth $Y$. Its intersection against $q$ is the orbit size times
the intersection of $R$ with the original curve, because $R$ is
invariant. This proves nefness without assuming the restriction map
is onto.

A positive multiple of $R$ is represented numerically by a basepoint-free
line bundle on $F$. For positive square use the basepoint-free theorem.
For square zero the surface is K3 or abelian by the classification of
surfaces with trivial canonical bundle. On a K3, Riemann–Roch gives a
nonzero effective multiple (the negative has negative ample degree),
and log abundance for a small multiple gives semiampleness. On an
abelian surface use the quotient by the connected kernel of the
associated polarization homomorphism, or take a symmetric representative
of the nef class, which is semiample. Only numerical equivalence is
needed. One may alternatively apply [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf)
with zero boundary on the geometric generic surface.

In the big case take a smooth irreducible general member. In the
isotropic case take a general smooth connected fiber after Stein
factorization of the semiample map. Its numerical class is a positive
rational multiple of $R$, since an ample divisor on the image curve
is numerically determined by its degree. In either case the curves
cover a dense open and can miss $Z\cap F$, a finite set or empty.

To make the specialization precise, the line bundle, system, map and
incidence data descend to a finite extension after enlarging it as
needed. Normalize an open of $B$ in that extension and spread out the
chosen dominating family of good curves there. Shrink the parameter
space to a nonempty open of an integral component dominating the
geometric generic surface by evaluation, using generic flatness and
openness of smoothness and geometric integrality. Disjointness from
$Z$ is open by properness. Evaluation remains dominant on $Y$ since
it dominates the geometric generic fiber. Intersection degrees with
the finitely many fixed divisor generators are constant in the flat
family, by constancy of Euler characteristics after twisting. Thus
the same rational proportion to $q$ holds over complex points.
Clearing denominators permits multiplicity on a single supporting
curve.

Together with [the positive-volume case](wall.md), this gives an
individual F13 representative by a map from a **smooth connected**
curve under the first covering hypothesis alone. Indeed on a zero-volume
ray we obtained one smooth curve with free class a positive rational
multiple of the charge. Take a connected cover of it of degree divisible
by the denominator and the homology torsion exponent. Its pushforward
has exactly the desired integral multiple.

## 4. A common index

Use [Looijenga, Proposition–Definition 4.1](https://webspace.science.uu.nl/~looij101/conepaper.pdf#page=11)
on the open big cone and the lattice-preserving group $G$. This cone
is open, full dimensional and nondegenerate. The second covering cone
is in the rational hull of its closure since it is rational polyhedral
and effective. The implication (ii) to dual (i) supplies a polyhedral
cone in the rational hull of $C$ whose contragredient translates cover
that hull. Enlarge it there to a rational polyhedral cone $\Pi$ by
writing its finitely many generators as finite sums of rational points
of $C$. In particular every **integral** charge is covered, with no
claim about irrational boundary coverage.

Gordan's lemma gives finitely many nonzero monoid generators of
$\Pi\cap\Lambda$ for the free homology lattice $\Lambda$. For each
take a cycle from §§2–3, of class a positive integer times that
generator in $\Lambda$. Take $d$ the least common multiple of those
integers. For a charge, translate it back to $\Pi$ and decompose it
in the monoid. Choose all needed cycles through a common point in
the intersection of finitely many dense opens, excluding also the
indeterminacy locus of the return map and the inverse transform of the
prescribed excluded set. Their supports transfer isomorphically.
The free classes transform by the contragredient action because the
intersection degrees can be measured inside the common open.
Multiply and add to obtain the desired free class times $d$. Finally
multiply by the exponent of the finite torsion in $H_2(X,\mathbb Z)$
to get a common index $k$ for **all** lifts. This step does not assume
a pseudo-automorphism acts on integral torsion.

For the map formulation take as many copies of the smooth curves as
their multiplicities. With two copies glue at the common marked point.
With at least three one may use a contracted rational component with
distinct attaching points, as in a stable map. To keep every component
nonconstant instead, for each distinct smooth curve take a connected
cover of the indicated degree unramified over the marked point (a cyclic
cover from a general section of a sufficiently positive power suffices).
For three or more distinct curves **with multiplicity one**, there
need not be enough preimages to attach a tree without a contracted
component. We therefore double the common index for the nonconstant
formulation and take covers of twice each multiplicity, joining them
in a chain with distinct preimages. A single component needs no nodes.

## 5. Testing the opposite convention

Take a general hypersurface of bidegree $(3,3)$ in
$\mathbb P^2\times\mathbb P^2$. It is smooth by Bertini, has trivial
canonical bundle by adjunction and $h^1=0$ by Lefschetz. The ten
coefficients of the cubic in the second factor are general cubics
in the first and have no common zero. Thus every fiber of first
projection is a plane cubic, including singular fibers. A general
fiber $F_0$ moves and has nonnegative degree against any effective
divisor, so $q=2[F_0]$ belongs to $C$.

Any connected reduced curve in class $kq$ would have degree zero
against the first hyperplane. Each component is then vertical, and
connectedness puts them all in one fiber. Its reduced support has
second degree at most three, whereas $kq$ has second degree $6k$.
This excludes every $k\ge1$. Even allowing a reduced irreducible
singular curve cannot fix this. A multiple cover or cycle is entirely
consistent with the example. The example does not decide the
primitive-ray-only version or the quantum conjectures.

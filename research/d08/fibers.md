# D03, D07 and D08 · The whole sheaf space at a genus-one charge

29 December 2026. Research draft. Independent audit pending.

[Examples and audit targets](fiber-tests.md) · [Nonflat case](nonflat.md) · [Orientation argument](orientation.md) ·
[Rate theorem](quotient.md) · [Earlier existence result](../../papers/brane-distance.tex)

Let $X$ be a smooth connected projective threefold over $\mathbb C$,
$K_X\simeq\mathcal O_X$, $h^1(\mathcal O_X)=0$. Let
$f:X\to B$ be a surjection with connected fibers onto a normal
projective surface. The general fiber is a smooth curve of genus one.
Fix the integral homology class $F$ of a general fiber. For $m\ge1$
write $M_m$ for the moduli of stable pure sheaves of dimension one
with cycle class $mF$ and Euler characteristic one. No section,
primitivity of $F$, or irreducibility of singular fibers is assumed.

**Theorem.** On the smooth locus of the base away from fibers of
dimension two, the part of $M_m$ lying over this open set is
isomorphic as a scheme over the base to the corresponding part of
$X$. The cycle of the sheaf at $x$ is $m$ times the *whole scheme
fiber* over $f(x)$, with its multiplicities.

In particular, if $B$ is smooth and $f$ is equidimensional, then
for every $m\ge1$,

$$
 M_m\simeq X,\qquad
 n_{0,mF}=-e(X),\quad n_{1,mF}=e(B)>0,\quad n_{g,mF}=0\quad (g\ge2).
$$

Here $e$ denotes topological Euler characteristic and $n$ uses the
vanishing-cycle definition in
[Maulik and Toda, v4, Definition 3.7](https://arxiv.org/pdf/1610.07303v4#page=13).
With the ordinary square root on the smooth space, the underlying
hypercohomology is $H^{*+3}(X,\mathbb Q)$.

For arbitrary $f$ as above, including dimension jumps, see
[the nonvanishing theorem](nonflat.md). That result concerns
specified orientations and makes a weaker assertion about cohomology.

## Relation to earlier calculations

[Maulik and Toda, §9.2](https://arxiv.org/pdf/1610.07303v4#page=57)
give the formula under the integral-fiber hypothesis.
[Toda, v4, Lemma 3.4 and Theorem 3.5](https://arxiv.org/pdf/1710.01843v4#page=20)
also treats other Euler characteristics on a Weierstrass model.
[Huang, Katz and Klemm, §3.1.2, (3.7)–(3.11)](https://arxiv.org/pdf/2010.02910v1#page=12)
use successive extensions to discuss higher multiples. The relative
scheme isomorphism used below already follows from
[Hernández Ruipérez, López Martín, Sánchez Gómez and Tejero Prieto,
v2, §1.3, Corollary 1.28](https://arxiv.org/pdf/0806.2034v2#page=13).
We detail the passage to the absolute space, its full cycles, and
the effect of reducible fibers on the perverse calculation. No
priority claim is made for the moduli isomorphism or the index
formula.

## 1. Restriction to one fiber, including infinitesimal families

Let $U$ be the smooth part of $B$ over which all fibers have dimension
one and $V=f^{-1}U$. The complement of $U$ is finite. A normal
surface has isolated singularities and a curve of two-dimensional
fibers would give a proper closed subset of dimension at least three
in $X$. Over $U$ the morphism is flat by miracle flatness. Every
fiber $C$ there is a complete intersection locally in $X$, with
trivial dualizing sheaf by adjunction. We have
$h^0(\mathcal O_C)=h^1(\mathcal O_C)=1$ by connected general fiber
and [Kollár and Kovács, v2, Theorem 1(1.1)](https://arxiv.org/pdf/2508.16507v2#page=1)
applied to the flat projective map from $V$. In particular we may
use this conclusion even for nonreduced fibers.

For the absolute moduli space use
[Maulik and Toda, §3.1](https://arxiv.org/pdf/1610.07303v4#page=12).
Stability with $\chi=1$ is independent of polarization. For a pure
sheaf $G$ it says that every proper nonzero subsheaf has Euler
characteristic at most zero. There are no strictly semistable
objects. We have a projective fine moduli space, where families are
considered up to tensoring by line bundles from the parameter scheme.

All components of a cycle of class $mF$ are vertical by pairing with
a pullback of an ample divisor of $B$. A stable sheaf is simple and
cannot split over distinct fibers. Moreover it lies
scheme-theoretically in the fiber over a single point. On an affine
neighborhood of that point any function on the base acts on the
sheaf by a scalar, necessarily its value at that point.

Here is the corresponding statement in families. Given a flat
family $\mathcal E$ over a finite type base $T$ with simple fibers,
let $p:X\times T\to T$. The canonical map
$\mathcal O_T\to p_*\mathcal Hom(\mathcal E,\mathcal E)$ is an
isomorphism compatible with base change. Indeed the derived
endomorphism pushforward is perfect and commutes with derived base
change since $X$ is smooth projective and the family is flat.
The cone of the unit has fiber cohomology only in strictly positive
degrees, so it has this same lower bound after any base change.
This avoids a reduced-base assumption. Around a parameter where
the support maps to an affine open of $B$, shrink $T$ so this holds
for the entire family, using properness. The algebra of that affine
open acts by scalars from $\mathcal O_T$, defining a map $T\to B$.
The graph ideal pulls back to zero on $\mathcal E$. These maps
agree on overlaps by uniqueness. Conversely a family of stable
sheaves on the scheme fibers pushes forward under the graph
inclusion, with the same stability and flatness.

This gives the support map $M_m\to B$ and identifies its open part
over $U$ with a relative moduli problem. We still have to identify
the cycle class of the sheaves in that relative problem.

## 2. All sheaves of the given fiber degree

Fix a very ample polarization $H$ of $X$ and put $h=HF$. On a
fiber $C$ over $U$ use Hilbert polynomial $mh\,t+1$. For
$0\ne I\subsetneq\mathcal O_C$, any nonzero section would be a
nonzero constant giving $I=\mathcal O_C$. By Serre duality
$h^1(I)=\dim\operatorname{Hom}(I,\mathcal O_C)\ge1$. Thus
$\chi(I)\le-1$. Also $\mathcal O_C$ is pure by the complete
intersection property.

Any stable sheaf $G$ with this polynomial has a nonzero section.
The map $\mathcal O_C\to G$ is injective. Otherwise its image has
Euler characteristic at least one by the preceding calculation,
and is proper by its smaller leading coefficient. This contradicts
stability. The quotient $G'$ has polynomial $(m-1)h\,t+1$.
For $m=1$ it is a length-one skyscraper. For $m>1$ it is pure and
stable. Indeed any zero-dimensional subsheaf, or any proper
subsheaf of positive Euler characteristic, would have a proper
preimage of positive Euler characteristic in $G$.

Consequently at every step the cycle increases by the cycle of the
whole fiber. In particular every sheaf in this relative problem has
the required class in integral homology. Fiber cycles over the
connected smooth open $U$ are algebraically equivalent in $X$ by
flatness. All isomorphisms below remember the support over $U$.

For clarity the pointwise construction starting with $G_0=k_x$
is the unique nonsplit extension on $C$
$$
 0\longrightarrow\mathcal O_C\longrightarrow G_j
   \longrightarrow G_{j-1}\longrightarrow0 .
 \tag{1}
$$
Inductively $h^0(G_{j-1})=1$, $h^1(G_{j-1})=0$, so by duality
$\operatorname{Ext}^1_C(G_{j-1},\mathcal O_C)=\mathbb C$.
The connecting map from $H^0(G_{j-1})$ to $H^1(\mathcal O_C)$
is nonzero by the perfect pairing. This gives the same cohomology
for $G_j$. Conversely these extensions are pure and stable.
A subsheaf of positive Euler characteristic must surject onto
$G_{j-1}$ and have intersection either zero or all of
$\mathcal O_C$ by the strict inequality for $I$. The first case
splits the sequence and the second gives the entire sheaf.
This also excludes zero-dimensional torsion at the first step.
A split extension could never have been stable.

## 3. Scheme structure and universal families

One can now apply the relative isomorphism in Corollary 1.28 cited
above successively with $(r,d)=(jh,1)$. The branch $d/r\le1/h$
reduces $r$ by $h$ at each application and ends at the relative
length-one space $V$.

Here are direct functorial details for use with the orientation.
For a family over $T\to U$ on $C_T=V\times_U T$ write $p_T:C_T\to T$.
In (1), evaluation of $p_{T*}G_j$, a line bundle by cohomology
and base change, gives a fiberwise injection. Its cokernel is flat
by the local flatness criterion. In the opposite direction the
relative complex of extensions is
$$
 Rp_{T*}R\mathcal Hom(G_{j-1},\mathcal O_{C_T})
     \simeq \mathcal A[-1]
$$
for a line bundle $\mathcal A$ compatible with base change.
Indeed $p_T$ is Gorenstein of relative dimension one and its
relative dualizing sheaf comes from the base, so this follows by
relative duality and $Rp_{T*}G_{j-1}$ being a line in degree zero.
The identity gives a global extension with kernel
$p_T^*\mathcal A^\vee$. It is flat and nonsplit on every fiber.
Any family of nonsplit extensions with kernel $p_T^*P$ for a line
bundle $P$ arises from a nowhere vanishing section of
$\mathcal A\otimes P$, thus differs only by the corresponding
line identification. The construction respects tensoring the family
by a parameter line. This inverts evaluation and quotient on the
moduli functors, including over nonreduced bases.

In particular on $X\times V$ we may use universal families
$\mathcal E_j$ starting with the graph of $V\hookrightarrow X$,
and sequences
$$
 0\to\mathcal O_{X\times_B V}\otimes p_V^*P_j
 \to \mathcal E_j\to\mathcal E_{j-1}\to0
 \tag{2}
$$
with $P_j$ a line bundle on $V$ and $p_V$ the projection. This
proves the scheme assertion.

## 4. Perverse calculation when $U=B$

Here $M_m=X$ is smooth. Use the zero-function chart and the
orientation $K_X$ of the d-critical scheme. This line is trivial,
in particular a CY orientation as in [Maulik and Toda,
Appendix A](https://arxiv.org/pdf/1610.07303v4#page=60).
The perverse sheaf is $\mathbb Q_X[3]$. The support cycle map is
$f$ followed by the map $B\to\mathrm{Chow}_{mF}(X)$ sending $b$
to $m[C_b]$. The latter map is finite onto its image by properness
and distinct supports. Finite pushforward is perverse exact and
preserves total cohomology. There is no need to identify the
whole Chow variety with a symmetric power when fibers split.

Put $K=Rf_*\mathbb Q_X[3]$. The only perverse degrees are
$-1,0,1$, with
$$
 {}^p H^1(K)={}^p H^{-1}(K)=\mathbb Q_B[2].
$$
Indeed a simple summand on an irreducible support of dimension $a$
in perverse degree $i$ contributes to ordinary stalk cohomology at
a general point of that support in degree $i-a$ by the decomposition
theorem. Stalks vanish above $-1$ by the fiber dimension. Hence
$i\le a-1$, and by duality also $-i\le a-1$. Degree one therefore
has full support only, with local system given by the top cohomology
of a smooth connected curve. It is constant of rank one. The same
holds in degree minus one. Reducible fibers can affect degree zero.

Thus the Laurent polynomial of perverse Euler characteristics is
$$
 e(B)(y^{-1}+y)+2e(B)-e(X)
     = -e(X)+e(B)(y^{1/2}+y^{-1/2})^2 .
$$
Evaluation at $y=-1$ uses the total Euler characteristic of the
shifted complex. The formula in the theorem follows. Finally
$h^1(\mathcal O_B)=0$ by connected fibers and $h^1(\mathcal O_X)=0$,
so $e(B)=2+b_2(B)>0$.

This supplies all multiplicities of the genus-one charge in the
specified counting theory. In particular a vanishing genus-zero
index alone would be a poor test. A statement about five-dimensional
single particles still needs a physical identification.

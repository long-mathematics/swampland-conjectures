# G21 • Frobenius tests for the conjugation index

These criteria concern the geometric Cecotti–Vafa question for a smooth
projective rigid Calabi–Yau threefold. They require no special presentation
of the variety. A positive test needs a nonzero map to start with. A
negative test for *all* integral Hodge isomorphisms needs an additional
hypothesis, stated below.

## The lattice and its arithmetic subspace

Assume $h^1(\mathcal O_X)=0$ as usual. Any such complex $X$ has a
number-field model. Indeed embed by a complete very ample linear system
in $P=\mathbf P^N$. The Euler sequence on $P$ and its restriction show
$H^0(T_P)\twoheadrightarrow H^0(T_P|_X)$ by completeness and the
vanishing above. Contraction with a volume form gives
$H^1(T_X)=H^1(\Omega^2_X)=0$. The normal sequence therefore makes the
differential of the projective linear orbit surjective onto the Hilbert
tangent space $H^0(N_{X/P})$ [7, Chapter 1]. In characteristic zero the
orbit is smooth and locally closed. Its dimension equals the ambient
tangent dimension there. Hence the Hilbert scheme is regular there and
the orbit contains an open neighborhood. The $\overline{\mathbf Q}$-points
of the Hilbert scheme are dense even after base extension to $\mathbf C$.
On affine charts this follows by expanding any function vanishing on
them in a finite $\overline{\mathbf Q}$-linearly independent set of
complex coefficients and using the Nullstellensatz. A point of the
orbit over $\overline{\mathbf Q}$ gives the required model by finite
presentation.

Take a number field $K\subset\mathbf C$ stable under ordinary complex
conjugation $c$, put $F=K\cap\mathbf R$, and suppose $[K:F]=2$.
A real model already settles the reality question. One can enlarge a
given field of definition to its compositum with its conjugate.
Let $X/K$ be as above, $V=H^3_B(X,\mathbf Z)/\mathrm{tors}$ and
$V^c=H^3_B(X^c,\mathbf Z)/\mathrm{tors}$. Conjugation of complex points
gives $C:V\longrightarrow V^c$ (pullback in the reverse direction).
It exchanges the Hodge summands. Each lattice has rank two with a
unimodular alternating pairing. A rational Hodge map
$U:V^c_{\mathbf Q}\to V_{\mathbf Q}$ acts complex linearly for the
complex structures specified by the $(3,0)$ lines. Every nonzero such
map is invertible. The reality of the period $j$ is equivalent to the
existence of an integral Hodge isomorphism $U$. Indeed $UC$ is then an
anti-linear automorphism, and passage to the dual lattices gives the
corresponding statement on periods in either direction.

Use either of the following rational spaces $M$ of Hodge maps.

* Take the actions of rational algebraic correspondences of codimension
  three on $X^c\times X$ over $\overline K$.
* Take the absolute Hodge morphisms in the simultaneous Betti, de Rham
  and étale sense of Deligne [1, §2, especially Proposition 2.9]. The
  relevant tensor is a class in the $H^3\otimes H^3$ summand of
  $H^6(X^c\times X,\mathbf Q)(3)$ by Poincaré duality.

No conjecture is required to work *inside* either space. In each case
$G_K=\mathrm{Gal}(\overline K/K)$ acts on $M$, compatibly for every
prime $\ell$ with
$$
 (\sigma U)_\ell=\rho(\sigma)U_\ell\rho_c(\sigma)^{-1}.
$$
Here $\rho,\rho_c$ act on the corresponding free integral étale
cohomologies via comparison. For correspondences, this follows by
conjugating cycles and using compatibility of cycle classes, cup product
and trace. For absolute Hodge morphisms, this is the Galois action of
[1]. Integrality of $U$ is preserved since it can be checked over all
$\mathbf Z_\ell$. Its determinant, measured in bases with compatible
orientations, is preserved as well. The two Galois determinants both
equal $\chi_\ell^{-3}$ by the perfect cup pairings into
$\mathbf Z_\ell(-3)$, with $\chi_\ell$ the cyclotomic character.
Under Betti–étale comparison [1, §1] and [Milne, Theorem 21.1](https://www.jmilne.org/math/CourseNotes/LEC.pdf),
analytifying conjugate étale objects agrees with pulling back along
ordinary complex conjugation. Apply comparison to finite coefficients,
then take inverse limits and divide by torsion. Thus $C\rho(g)C^{-1}=\rho_c(cgc)$ for $g\in G_K$. This
topological comparison is used only for ordinary complex conjugation.

Fix $0\ne U\in M$, rescaled to be integral and primitive (the gcd of
its entries is one). Set
$$
 n=[V:U(V^c)],\qquad T=UC.
$$
In a complex coordinate on $V_{\mathbf R}$ the map $T$ has the form
$z\mapsto u\overline z$. Hence $\det T=-n$ and $T^2=nI$.
The integer $n$ refers to the primitive map. Scaling a correspondence
before removing its content would distort this index.

## The two possible dimensions

The rational Hodge endomorphism algebra of $V_{\mathbf Q}$ is a subfield
of $\mathbf C$ of degree at most two. A nonzero map is invertible,
evaluation at any nonzero rational vector is injective, and a real
scalar preserving the rational space must be rational. Thus this field
is $\mathbf Q$ or imaginary quadratic. Composition with $U^{-1}$
embeds $M$ in that algebra.

At any place $w$ of good reduction, write $Q_w=\#k(w)$ and
$$
 P_w(x)=x^2-a_w x+Q_w^3,\qquad \Delta_w=a_w^2-4Q_w^3
$$
for the geometric Frobenius polynomial on $H^3$ and its discriminant.
The coefficients are rational integers independent of $\ell$ away
from the residue characteristic, by smooth proper base change and
the Weil conjectures [2].

**Field test.** If $\dim M=2$, all places with
$a_w\Delta_w\ne0$ give the same imaginary quadratic field
$\mathbf Q(\sqrt{\Delta_w})$. It equals the Hodge endomorphism field $E$.

Indeed $M U^{-1}=E$. This algebra is stable under conjugation by
$\rho(G_K)$ in each realization, with the same rational action since
$U'U^{-1}$ goes to $(\sigma U')(\sigma U)^{-1}$. A Frobenius acting
nontrivially on $E$ swaps the two eigenlines over an algebraic closure
of $\mathbf Q_\ell$ and has trace zero. Otherwise it centralizes
$E\otimes\mathbf Q_\ell$ and belongs to that algebra, as the module
has rank one over it. If $E=\mathbf Q(\sqrt{D})$, its discriminant
as a matrix is then $4Dy_\ell^2$ for some $y_\ell\in\mathbf Q_\ell$.
For nonzero $\Delta_w$ this makes $\Delta_w/D$ a rational square.
A nonsquare rational number would give a quadratic extension with
infinitely many inert primes by Chebotarev [8], contradicting the local
squares away from the residue characteristic. This proves the test.
In particular two distinct such fields force $\dim M\le1$ even
without a non-CM assumption on the period lattice.

## A consequence for domination by curves

Suppose $Y$ is an abelian variety or a product of smooth projective curves of dimension $m\ge3$ in total, and dominates $X$ by a rational map. The source and map may be taken over $\overline{\mathbb Q}$ by spreading out and specializing on a nonempty open set preserving smoothness and dominance (the latter by full differential rank on some chart). Then for
the **absolute Hodge** choice of $M$ one has $\dim M=2$.
In particular two places with $a_w\Delta_w\ne0$ giving distinct
fields as above rule out every such domination. A split summand at
the level of abstract Hodge structures would suffice for the CM step
below, but the absolute realizations of the splitting matter for
the Frobenius conclusion.

To see the splitting, resolve the graph by $p:D\to Y$, $q:D\to X$.
The algebraic correspondence $i=p_!q^*$ embeds $H^3(X,\mathbf Q)$
in $H^3(Y,\mathbf Q)$, since it takes a holomorphic volume form to its
nonzero pullback on the domain of the rational map, and likewise for
the conjugate. Take a very ample class $h$ on $Y$. The transpose
$q_!p^*$ after cupping with $h^{m-3}$ is a map $s$ back. The composite
$si$ acts on the top line by
$$
 \frac{\int_Y i(\Omega)\wedge\overline{i(\Omega)}\wedge h^{m-3}}
 {\int_X \Omega\wedge\overline\Omega}.
$$
This is real and nonzero by positivity for holomorphic forms. Hence
$si$ acts by the same scalar on both lines, and that scalar is rational.
Rescale $s$ so that $si=1$.

The Hodge structure on $H^3(X)$ is thus generated by curves. By
Totaro [9, Corollary 4.2] it is of CM type. In rank two this gives an
imaginary quadratic Hodge endomorphism field. Indeed the commutative
Mumford–Tate group centralizes the image of the Deligne torus. Its
two characters on the complexification are independent, of types
$(3,0)$ and $(0,3)$, so its Lie algebra acts by both diagonal directions.
Thus the rational Lie algebra supplies a nonscalar Hodge endomorphism.
Identifying the rational plane with a line over this field gives
an anti-linear rational automorphism by field conjugation. Composing
with $C^{-1}$ and multiplying by the field yields two independent
rational Hodge maps from $V^c_{\mathbf Q}$ to $V_{\mathbf Q}$.

Both maps are absolute. In fact for any such map $U$ the tensor of
$i U s^c$ is a Hodge class on $Y^c\times Y$, using the splitting on
the conjugate variety as well. All such classes are absolute on an
abelian variety by Deligne [1, Main Theorem 2.11]. The same follows
for a product of curves by embedding each positive-genus curve in its
Jacobian. Pullback from the product of Jacobians surjects on cohomology
by the identification on first cohomology and cup products, and the surjection
splits as rational Hodge structures by polarizability. Genus-zero
factors contribute only algebraic Tate summands. Composing with $s$
and $i^c$ proves the claim for $U$. The field test now applies.
The CM conclusion by itself does not imply a real period invariant.

## Sign and index tests

Suppose $\sigma U=\epsilon(\sigma)U$ for every $\sigma\in G_K$.
This is automatic when $\dim M=1$, by determinant preservation.
Here $\epsilon$ is a quadratic or trivial character. It is unramified
where both $X$ and $X^c$ have good reduction, by the displayed
Galois formula at any auxiliary prime. We have
$$
 T\rho(g)T^{-1}=\epsilon(cgc)\rho(cgc).
$$
Applying this identity twice and using $T^2=nI$ gives
$\epsilon(cgc)=\epsilon(g)$. It extends to $G_F$ by assigning
$\epsilon(c)=1$. If the map is defined over $K$, the sign is trivial.

1. At conjugate good places $w,w^c$ over a split place of $F$,
   $a_{w^c}=\epsilon(\mathrm{Fr}_w)a_w$.
2. For each prime power $\ell^e\mid n$, the representation on
   $V/\ell^e V$ has a $G_K$-stable free rank-one direct summand.
   Thus $P_w$ has a root modulo $\ell^e$ for every good $w\nmid\ell$.
3. Let $v$ be inert in $K/F$, $q=\#k(v)$ of characteristic $p$, with
   $w$ above it good. Write a geometric Frobenius lift as $\mathrm{Fr}_v=cg$.
   Then
   $$
   b_v=2q^3+\epsilon(g)a_w,\qquad
   b_v/n\in\{s^2:s\in\mathbf Q\}\cap\mathbf Z[1/p].
   $$
   In particular the prime-to-$p$ part of $n$ divides $b_v$. For
   $b_v\ne0$ its rational square class determines that of $n$.

The split assertion follows by conjugating a Frobenius lift. For the
second assertion, $T$ has Smith factors $(1,n)$, so its image and kernel
modulo $\ell^e$ are free direct summands of rank one. They coincide
because $T^2=0$ modulo $\ell^e$ and they have equal order. The
intertwining identity makes this line stable. This is an invariant line,
with no assertion of a stable complement.

For the inert assertion take any $\ell\ne p$ and set $A=T\rho(g)$.
Then $\mathrm{Fr}_v^2$ is a lift of geometric Frobenius at $w$,
$\chi_\ell(g)=-q^{-1}$, and
$$
 A^2=n\epsilon(g)\rho(\mathrm{Fr}_v^2),\qquad
 \det A=(-n)(-q^3)=nq^3.
$$
Thus $(\mathrm{tr}\, A)^2=n b_v$ by the two-dimensional trace
identity. Modulo $\ell^{v_\ell(n)}$ when $\ell\mid n$, the map $A$
has image in the line above and annihilates it. In a basis beginning
with a generator of the line both diagonal entries vanish. Hence
$\mathrm{tr}\,A/n\in\mathbf Z_\ell$, and $b_v/n$ is its square.
As in the field test, simultaneous local squares away from $p$ give a
rational square, allowing zero. No common rational value of
$\mathrm{tr}\,A$ is assumed. The argument does not give integrality
at $p$. The case $b_v=0$ gives no index bound.

## What finite data can certify

* Given a nonzero member of $M$ and two distinct fields in the field
  test, one can bound the primitive index independently of the
  denominator of the given map. At each inert place try both signs
  if necessary. Keep only positive integers $n$ satisfying the square
  and divisibility tests and then the polynomial root tests. Two
  nonzero bounds with different residue characteristics give a finite
  search for a fixed choice of signs. If only $1$ remains, the period
  $j$ is real. A nonzero map plus the sign hypothesis alone also suffices
  for this procedure.
* For example, use inert norms $2,3$ with traces $-15,-5$ over the
  respective quadratic residue extensions. The fields are
  $\mathbf Q(\sqrt{-31})$ and $\mathbf Q(\sqrt{-59})$.
  The alternatives for $b_v$ are $1,31$ and $49,59$. The only common
  square class is $1$. The first bound leaves powers of $2$ and the
  second excludes every positive power of $2$. These are test data,
  obtainable by squaring the weight-four Frobenius matrices with traces
  $1,7$ in [6]. The trace of a squared matrix is $a_p^2-2p^3$,
  distinct from the Fourier coefficient $a_{p^2}=a_p^2-p^3$. This
  illustrates the calculation without asserting a new geometric example.
* For a negative test, suppose an integral Hodge isomorphism $U$ belongs
  to $M$. If some $\sigma U\ne\pm U$, the integral Hodge automorphism
  $(\sigma U)U^{-1}$ is a nonreal unit of modulus one with integral
  trace in $\{-1,0,1\}$. Thus $\dim M=2$ and the field in the field
  test is $\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$. A single
  nonexceptional field with $a_w\Delta_w\ne0$ rules out this case.
  The sign case now requires equal absolute split traces and at least
  one of $2q^3\pm a_w$ an integer square at every inert good place.
  Failure rules out any integral isomorphism **in $M$**.
* Consequently the negative test implies nonreal $j$ if every
  hypothetical integral Hodge isomorphism has the absolute realizations
  above, using the second choice of $M$. This is a conditional step.
  The rational Hodge conjecture on $X^c\times X$ would suffice, since
  algebraic classes are absolute. If an actual nonzero correspondence
  is given and the Hodge endomorphism algebra is independently known
  to be $\mathbf Q$, all Hodge maps are its rational multiples and
  no such conjecture is needed. Distinct Frobenius fields alone do
  not prove this last assertion about the full Hodge algebra.

Neither the presence of a nonzero correspondence for every rigid $X$
nor the existence of a primitive index-one map follows from rigidity
in this argument.

## Sources and priority

The Frobenius-square identity and its sign ambiguities have a classical
analogue for $\mathbf Q$-curves [3, p. 40], [4, p. 507]. The sign of the
determinant in a modular realization with nontrivial nebentype must be
accounted for separately. Quadratic-field point counts for rigid
threefolds are also established practice [5]. The use here is to test
a primitive *integral conjugation index* in weight three. The argument
does not claim priority for the constituent representation theory or
for an exhaustive search of the literature.

1. P. Deligne, notes by J. S. Milne, [Hodge Cycles on Abelian
   Varieties](https://jmilne.org/math/Documents/Deligne82.pdf), in
   *Hodge Cycles, Motives, and Shimura Varieties*, LNM 900 (1982), §§1–2.
2. P. Deligne, [La conjecture de Weil. I](https://doi.org/10.1007/BF02684373),
   *Publ. Math. IHÉS* 43 (1974), 273–307, Theorem 1.6.
3. B. B. Roberts and L. C. Washington, [The modularity of some
   Q-curves](https://doi.org/10.1023/A:1000210813088), *Compos. Math.*
   111 (1998), 35–49.
4. M. A. Bennett, P. Michaud-Jacobs and S. Siksek, [Q-curves and the
   Lebesgue–Nagell equation](https://doi.org/10.5802/jtnb.1254),
   *J. Théor. Nombres Bordeaux* 35 (2023), 495–510.
5. S. Cynk, M. Schütt and D. van Straten, [Hilbert modularity of some
   double octic Calabi–Yau threefolds](https://arxiv.org/abs/1810.04495),
   *J. Number Theory* 210 (2020), 313–332.
6. LMFDB Collaboration, [Newform orbit 25.4.a.b](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/25/4/a/b/),
   Fourier expansion.
7. R. Hartshorne, [Deformation Theory](https://doi.org/10.1007/978-1-4419-1596-2),
   GTM 257 (2010), Chapter 1.
8. J. S. Milne, [Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT210.pdf),
   Theorem 8.31.
9. B. Totaro, [Hodge structures of type
   $(n,0,\ldots,0,n)$](https://www.math.ucla.edu/~totaro/papers/public_html/structure.pdf),
   Theorem 4.1 and Corollary 4.2.

[Two-prime order bound and decision theorem](g21-decision.md) · [Audit and priorities](g21-extension.md)

# Signs on the open space of fiber sheaves

29 December 2026. Proof draft. Independent review pending.

[Setup and families](fibers.md) · [Global nonvanishing](nonflat.md)

Use $M_m$, $U$, $V$ and the families (2) of [the fiber proof](fibers.md).
For each **even** $m>0$ there exists an orientation of $M_m$ for
which the vanishing-cycle sheaf on the smooth open $V$ is
$\mathbb Q_V[3]$. If $H^1(U,\mathbb Z/2)=0$ the same holds for
every $m>0$. When $H^1(X,\mathbb Z/2)=0$ no correction in Step 3
is necessary.

An orientation here is a square root of the d-critical canonical
line on the reduction. The conclusion specifies a restriction, not
a canonical choice on exceptional components. We do not assume
the Calabi–Yau orientation conjecture for arbitrary Hilbert–Chow
maps or conclude that our global root has that property.

## 1. A sign on $V$ is detected by its Chern class

We have $H^1(V,\mathbb Z)=0$. To see this, put $E=X\setminus V$.
Since $H^1(X,\mathbb Z)=0$, the support sequence injects
$H^1(V,\mathbb Z)$ into
$H^2_E(X,\mathbb Z)=H_4(E,\mathbb Z)$, with image the kernel of
the class map to $H^2(X,\mathbb Z)$. The indicated homology group
is free on the irreducible surface components $E_j$. Restrict to
a general very ample smooth surface $S$ in $X$. The curves
$E_j|_S$ have no common components in pairs and are orthogonal to
the nef and big pullback of an ample divisor of $B$ on $S$, since
each maps to a point and $S\to B$ is generically finite. They are
numerically independent. A nontrivial relation could be written as
an equality of classes of two nonzero effective sums with no common
components. The square of either sum would be nonnegative by
pairing with the other, contrary to Hodge index. A one-sided
relation is excluded by an ample divisor. This proves injectivity.

On $V$ the d-critical structure is the smooth zero-function model.
The difference between any orientation and $K_V$ is a sign system
in $H^1(V,\mathbb Z/2)$. Its integral Bockstein is the first Chern
class of the difference line and is injective by the preceding
paragraph. Since $K_V$ is trivial, vanishing of the Chern class of
the orientation itself suffices. In particular a possible choice of
the isomorphism squaring the line introduces no hidden sign here.

## 2. Exact sequences reduce the question to points of $X$

Start with the square root $J$ of
[Joyce and Upmeier, v2, Theorem 4.4, Definition 4.2 and (4.6)](https://arxiv.org/pdf/2001.00113v2#page=20)
on the stack of coherent sheaves on $X$ with the chosen volume
form. Its restriction by a universal family is an orientation
by [Maulik and Toda, Theorem 3.3](https://arxiv.org/pdf/1610.07303v4#page=12).
Write $J_0$ for its pullback along the family of skyscrapers on $X$,
$J_C$ for its pullback along the structure sheaves of fibers over
$U$, and $J_m$ for its pullback to $M_m$. These pullbacks are
unchanged up to line isomorphism by tensoring a family with a line
from the parameter scheme. The scalar inertia acts trivially on
the determinant of self-Ext and hence has weight zero on a square
root as well. One may trivialize the parameter line locally to see
the assertion.

For a short exact sequence with end terms $A,D$ the root on the
middle term is the product of the two roots and the determinant
of the relative Hom complex from $A$ to $D$. In (2) of the fiber
proof this extra determinant is trivial as a line bundle. Indeed
$Z=X\times_B V$ is a regular embedding of codimension two in
$X\times V$ with normal bundle pulled back from
$N=(f|_V)^*T_U$ on $V$. For $D$ pushed forward from $Z$, the
relative Hom from $\mathcal O_Z$ to $D$ has, in the group of
perfect complexes on the parameter space, class
$$
 [Rp_{V*}D]\,(1-[N]+[\det N]).
$$
This follows by the Koszul resolution locally, or by the
self-intersection formula. It works for a sheaf on $Z$ that is
not locally free, since the Koszul differentials act by zero.
Globally one can filter by the cohomology sheaves given by the
exterior powers tensored with $D$. The second factor has rank
zero and trivial determinant. Tensoring by the inverse of a
parameter line preserves these two properties. The same calculation
with the universal fiber over $U$ gives $J_C^{\otimes2}\simeq
\mathcal O_U$. Also $J_0^{\otimes2}\simeq\mathcal O_X$, by
the smooth skyscraper moduli $X$ and its trivial canonical bundle
or the codimension-three Koszul calculation on the diagonal.

It follows that, writing $g=f|_V$,
$$
 J_m|_V\simeq J_0|_V\otimes g^*J_C^{\otimes m}.
 \tag{1}
$$
For even $m$ only $J_0$ matters. For odd $m$ the same reduction
holds on first Chern classes if $H^1(U,\mathbb Z/2)=0$. If $X$
has no mod-two first cohomology this already suffices for these
multiplicities.

## 3. A lift of two-torsion in topological K-theory

We include details because the Chern classes are **not** an additive
coordinate system for K-theory. See the caution in
[Addington, v4, p. 3, footnote 1](https://arxiv.org/pdf/1306.6538v4#page=3).
Only the following lift of a single class is needed.

**Lemma.** For any $a\in H^2(X,\mathbb Z)$ with $2a=0$ there is
$x\in K^0_{\rm top}(X)$ of rank zero with $2x=0$ and $c_1(x)=a$.

Write $a=\operatorname{Bock}(u)$ with $u\in H^1(X,\mathbb Z/2)$,
so $\bar a=u^2$. For any $b\in H^2(X,\mathbb Z/2)$, the spin and
orientation assumptions give
$$
 0=\langle Sq^2(u^2 b),[X]\rangle
  =\langle u^4 b+u^2 b^2,[X]\rangle,\qquad
 \langle u^2 b^2,[X]\rangle
  =\langle Sq^1(u b^2),[X]\rangle=0 .
$$
Here $w_2(TX)=0$ by $c_1(TX)=0$. We used the Wu formula and
$Sq^1$ of a square being zero. By mod-two Poincaré duality
$\overline{a^2}=0$. Thus $a^2=-2d$ for an integral class
$d\in H^4(X,\mathbb Z)$, necessarily torsion.

By [Bănică and Putinar, v1, pp. 271–272](https://arxiv.org/pdf/math/0609282v1#page=2),
on a compact complex threefold the rank-three topological Chern
triples are classified by the mod-two condition
$c_3\equiv c_1c_2+c_1(TX)c_2$. Take a rank-three topological
bundle $A$ with triple $(a,d,0)$. The condition holds since
$ad$ is torsion in top cohomology, hence zero. The triple of
$A\oplus A$ is $(2a,2d+a^2,2ad)=(0,0,0)$ by the Whitney product.
It is stably trivial. Indeed a bundle of rank above three on
a real six-complex splits off trivial lines down to rank three
by the sphere-bundle obstruction bound, and the quoted classification
is injective in rank three. Take $x=[A]-3$. This proves the lemma.

## 4. Correcting the orientation globally

Apply the lemma to $a=c_1(J_0)$. For the universal sheaf $\mathcal E$
on $X\times M_m$ define a topological class
$$
 b_m=c_1\left((p_M)_!\big([\mathcal E]\,p_X^* x\big)\right)
       \in H^2(M_m,\mathbb Z).
 \tag{2}
$$
Here the shriek map is integration in complex topological K-theory
along the fixed compact complex manifold $X$. One may embed $X$
in even-dimensional Euclidean space, use the stable complex normal
Thom class and then Bott periodicity, all in product with the
parameter space. No smoothness of the parameter space is required.
The universal sheaf is perfect since it is parameter-flat with
smooth $X$, and gives the indicated topological K-class via a
locally free resolution. Its product with $x$ pushes to a class
killed by two, hence of rank zero. Thus $2b_m=0$, and tensoring
the universal sheaf by a parameter line does not affect $b_m$.

Over $V$ evaluate (2) by the exact sequences (2) of the fiber
proof. The first term from the graph of $V\hookrightarrow X$
is $c_1(x|_V)$. Explicitly the class of the graph sheaf is the
K-theoretic Gysin image of $1$ by the complex graph embedding,
as the Koszul class on the normal bundle is the complex Thom
class. Integrating the graph along $X$ is the identity on the
parameter. Each added fiber term contributes the same class,
independent of the line $P_j$ by the rank-zero observation.
Their sum vanishes for even $m$. For odd $m$ with
$H^1(U,\mathbb Z/2)=0$, this term also vanishes since it is
pulled back from a two-torsion class of $H^2(U,\mathbb Z)$ by
base change from the universal fiber over $U$. Consequently
$$
 b_m|_V=c_1(J_0)|_V .
$$

By the coefficient sequence lift $b_m$ to a class in
$H^1(M_m,\mathbb Z/2)$. The resulting double cover is algebraic
by Riemann existence, equivalently by finite analytic covers and
GAGA on the projective reduction. Let $P$ be its sign line,
with its specified trivialization of $P^{\otimes2}$. Then
$c_1(P)=b_m$. The orientation $J_m\otimes P$ has trivial Chern
class on $V$ by (1), hence agrees there as an orientation with
the ordinary one by Step 1. The smooth-chart description of
vanishing cycles gives the claimed restriction.

This construction only uses a choice of square root on each moduli
space. It does not prove compatibility of the corrected roots with
all exact sequences on the stack. No such compatibility after
correction is used for [the nonvanishing statement](nonflat.md).

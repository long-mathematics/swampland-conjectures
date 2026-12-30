# A sign calculation for a family of surfaces

30 December 2026. Part of the [surface proof](surfaces.md).
Independent review pending.

Let $X$ be smooth connected projective over $\mathbb C$ with
$\omega_X\simeq\mathcal O_X$ and $h^1(\mathcal O_X)=0$. Choose a
volume form. Let $f:X\to B$ have connected fibers over a smooth
projective curve. Then $B=\mathbb P^1$. Over a nonempty open
$U\subset B$ assume that $f$ is smooth. Denote $f^{-1}U$ by $S$.
We use parameter schemes smooth and quasi-projective over $\mathbb C$.
A sign will mean a class in $H^1(-,\mathbb Z/2)$, equivalently a
double cover, allowing the trivial one.

We need an orientation of the **whole** projective threefold
sheaf moduli, even though the calculations will use only the
open lying over $U$. We construct a choice for which the sign
relative to the ordinary orientation on a smooth open is additive
on the K-group of surface families and vanishes on two particular
kinds of objects.

## 1. The surface root

For a parameter map $T\to U$, put $Y=S\times_U T$. This embeds
as a relative Cartier divisor $i:Y\hookrightarrow X\times T$ with
normal bundle $N$ pulled back from $T_B$ on $B$. By the volume
form and adjunction $N=\omega_{Y/T}$. Write $p:Y\to T$ and
$$
 C(E,D)=Rp_* R\mathcal Hom_Y(E,D).
$$
For a $T$-flat sheaf $E$ on $Y$ a square root of the threefold
determinant of self-Ext of $i_*E$ is
$$
 J^S(E)=\det C(E,E).
$$
In fact the self-intersection triangle for the embedding has first
term $C(E,E)$, middle term the threefold relative self-Ext complex
and last term
$C(E,E\otimes N)[-1]=C(E,E)^\vee[-3]$ by duality. Taking
determinants gives the square isomorphism. This requires no splitting
of the triangle. For the triangle, truncate $Li^* i_*E$ at its two
cohomology sheaves $E$ and $E\otimes N^\vee$ in degrees zero and
minus one, then apply relative Hom into $E$.

Compare with the root $J$ on the stack of coherent sheaves from
[Joyce and Upmeier, v2, Definition 4.2 and Theorem 4.4](https://arxiv.org/pdf/2001.00113v2#page=20).
The two square identifications give a sign
$\delta_0(E)$, the torsor of compatible isomorphisms. This sign
adds in exact sequences. Here are details to keep track of the
square identifications as well as the lines.

* For a direct sum $E\oplus D$ the cross factor for $J^S$ is
  $\det C(E,D)\otimes\det C(D,E)$. The threefold relative Hom
  from $i_*E$ to $i_*D$ has determinant equal to this very factor,
  by the same triangle with last term $C(D,E)^\vee[-3]$.
  This is the cross factor for $J$ in (4.6) of the source.
* The squares agree under these identifications up to the
  determinant commutation signs. Indeed the triangle for the
  direct sum is the direct sum of the four ordered triangles.
  The pairing between the two off-diagonal triangles identifies
  the first term of each with the shifted dual of the last of
  the other. This is adjunction followed by the trace, using
  $N=\omega_{Y/T}$. In local divisor coordinates the normal
  degree-one generator pairs with degree zero by the residue
  evaluation. The trace on the sum is the sum of the traces.
  Thus passing from ordered blocks to the two dual pairs only
  reorders determinant factors and applies biduality. The resulting
  constant signs on connected components have square roots over
  $\mathbb C$ and give no double-cover class.
* Scaling an extension class from one to zero deforms any exact
  sequence of flat families to its split sequence over
  $T\times\mathbb A^1$. Concretely push out the subobject by the
  scalar parameter. All middle terms form a flat family by the
  extension. The sign is unchanged by homotopy.

The rule is functorial under base change of flat families. In
particular it defines an additive map on vector bundles on $Y$,
and thus on $K_0(Y)$ since $Y$ is smooth quasi-projective. It
still computes the sign of every $T$-flat coherent sheaf, by
resolving by bundles and using that the successive kernels remain
$T$-flat. Pullbacks of arbitrary K-classes below use derived
pullback. A line twist from $T$ has no effect on the sign of a
flat family. Both scalar actions on the roots have weight zero,
since the self-Ext determinant has trivial action and the weights
are integers. The same invariance for a general K-class follows
by taking differences of bundles.

## 2. Normalization at skyscrapers

We explain a coherent choice of the correction in
[the genus-one sign argument](orientation.md). This time a Chern
class computation on the open alone could miss a sign around a
puncture of the base.

Let $J_0$ be $J$ along the family of points of $X$. Its square is
trivial. For $a=c_1(J_0)$ choose $x\in K^0_{\rm top}(X)$ of rank
zero killed by two with $c_1(x)=a$, using
[the spin lift lemma](orientation.md). Fix a lift
$\widetilde x\in K^{-1}_{\rm top}(X;\mathbb Z/2)$ by the coefficient
exact sequence. For every perfect family $\mathcal F$ on $X\times T$
use the sign
$$
 \nu_T(\mathcal F)=
 \mathrm{edge}\left((p_T)_!
     ([\mathcal F]\,p_X^*\widetilde x)\right).
 \tag{1}
$$
The shriek map is along the fixed complex manifold $X$. The product
uses integral K-theory acting on K-theory with coefficients. The
topological construction works on a singular parameter space too.

For precision, the edge in (1) maps degree minus one with mod-two
coefficients to $H^1(-,\mathbb Z/2)$. One construction is to use
the homotopy fiber of multiplication by two on
$\mathbb Z\times BU$. This represents the indicated degree by the
coefficient sequence. A map to the fiber records a rank-zero class
and a nullhomotopy of its double. Apply determinant, with direct sum
going to tensor product, to get a map to the fiber of doubling on
$BU(1)=K(\mathbb Z,2)$. The latter fiber is $K(\mathbb Z/2,1)$.
In particular the integral Bockstein of the sign is the first Chern
class of the underlying integral K-class. Equivalently one may
evaluate on loops. On $S^1$ the map is the isomorphism
$\mathbb Z/2\to\mathbb Z/2$ by the determinant on $\pi_2(BU)$.
This also proves additivity since classes in degree one are
detected by loops. Integration and pullback commute with forgetting
the nullhomotopy by the Thom construction of the shriek map.

Thus $\nu$ is natural and additive, and unchanged by a parameter
line twist since such lines are topologically trivial on a loop.
For the graph of the identity on $X$ the class in (1) before
taking the edge is $\widetilde x$, by the graph Thom class as in
[the earlier calculation](orientation.md). Its sign is exactly the
one of $J_0$ relative to the ordinary point orientation since both
have Bockstein $a$ and $H^1(X,\mathbb Z)=0$.

On a projective fine moduli scheme use (1) on its universal
family and tensor the root $J$ there by the resulting sign line.
A topological double cover of the projective reduction is algebraic
by Riemann existence. Thus this is a global orientation in the
d-critical sense. The correction is specified by the same choice
of $\widetilde x$ in all degrees. No strong associativity of
orientation data on a derived category is claimed.

For $Y$ over $T$ as above put
$$
 \delta(E)=\delta_0(E)+\nu_T(i_*E).
$$
This is a natural homomorphism $K_0(Y)\to H^1(T,\mathbb Z/2)$.
For the second summand regular immersion and derived base change
apply, since the relative divisor stays a Cartier divisor after
base change. In particular the sign kills twice any K-class.

## 3. Two vanishing tests

1. For the family of points on the varying surfaces, $\delta=0$.
   On a surface the determinant of the point self-Ext is the
   determinant of the alternating exterior powers of the relative
   rank-two tangent bundle, canonically trivial. Its square
   identification with the threefold determinant is the ordinary
   point identification up to constant signs. Indeed the triangle
   on Ext is given by the exterior powers of the tangent exact
   sequence of the smooth family, with the top exterior pairing
   given by the volume form. This is the Koszul calculation on the
   graphs. The correction in Step 2 therefore cancels precisely
   this sign, including along loops that move in the base.
2. For restrictions to the surfaces of a fixed line bundle on
   $X$, $\delta=0$. The family extends over **all** of $B$.
   Indeed the graph of $X\to B$ in $X\times B$ is a Cartier
   divisor, with flat projection to $B$ and relative dualizing
   sheaf equal to its normal bundle. Thus the same determinant
   triangle and duality for the line bundle, the global root $J$,
   and the correction (1) define the sign on $\mathbb P^1$.
   There are no nontrivial signs there. This argument works also
   when omitted fibers are multiple or singular.

## 4. The ordinary root on a smooth family of stable sheaves

Suppose a smooth open $W$ of the absolute stable sheaf moduli
is a smooth relative moduli space over $U$ with simple sheaves
on the fibers of $S\to U$. Take the universal family. In relative
surface Ext, degree zero is the scalar line, degree one is the
relative tangent of $W/U$ and degree two is the trace line
$\Omega^1_U$ pulled back to $W$, by duality and
$\omega_{S/U}=f^*T_U$. Hence $J^S=K_W$.

The square is the ordinary one for the smooth d-critical chart,
up to a constant sign. In fact the degree-one part of the
self-intersection triangle is precisely
$$
 0\to T_{W/U}\to T_W\to T_U|_W\to0
$$
where the last map is the variation of fiber support. The scalar
normal deformation gives the last term and smoothness gives
surjectivity. The degree-two sequence is the dual by the
threefold Serre pairing, and degrees zero and three cancel.
Thus the determinant square is the one given by the tangent
and cotangent of the smooth moduli, with the same trace
identifications as above. Equivalently use the determinant of
the symmetric deformation complex in
[Maulik and Toda, v4, Theorem 3.3](https://arxiv.org/pdf/1610.07303v4#page=12).
The identifications use the given threefold volume form throughout.

On $W$ the corrected vanishing cycles are consequently the
rational sign system of $\delta$ shifted by $\dim W$. This is the
only claim about the orientation needed in the [surface proof](surfaces.md).

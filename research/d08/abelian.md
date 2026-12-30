# Abelian surface fibers · A relative transform and an even partition

30 December 2026. Part of the [surface proof](surfaces.md).
Independent audit pending.

Keep the notation of that proof, with abelian fibers and $8\mid n$.
Write $A=\mathrm{Pic}^0(S/U)$, an abelian scheme of relative
dimension two. Its dual acts simply transitively on $S$.
There need not be an origin on $S$. Write
$$
 Y=S\times_U A^{[N]},\qquad N=(nh)^2/2 .
$$
The bracket denotes the relative Hilbert scheme of points.
We prove that $W$ and $Y$ are birational over $U$ and compare
the signs on them. The end result is a summand isomorphic to
$R^2 f_*\mathbb Q|_U$ in $R^{N+2}g_*\ell$.

The separation of hypotheses is important here.
[Yoshioka, v2, §3](https://arxiv.org/pdf/math/0009001v2)
and [Honigs, McDonald and McDonald, v1, introduction](https://arxiv.org/pdf/2608.23779v1#page=1)
discuss Fourier–Mukai descriptions under additional assumptions.
We only need a rational map on generic sheaves and prove that
part below. The inputs on Fourier–Mukai duality are the usual
Poincaré equivalence, its action on translations and points and
Riemann–Roch. See [the latter paper, Lemma 1.1](https://arxiv.org/pdf/2608.23779v1#page=4)
and [Yoshioka, §2](https://arxiv.org/pdf/math/0009001v2#page=5).

## 1. Normalization without a section

For $x\in S_b$ let $\Phi_x:D^b(S_b)\to D^b(A_b)$ use the
Poincaré bundle trivialized at $x$ and along the origin of $A_b$.
This is available in families after inserting the variable $x$.
Indeed over $S$ the surface family has the tautological section,
so the rigidified degree-zero line bundles have a universal family.
The inverse is induced by the dual kernel with the two factors
reversed and the relative dualizing shift and line. These statements
hold in smooth families. The integral transforms with the adjoined
origin have adjoints by relative duality, and the unit and counit
are isomorphisms on every fiber by Mukai duality, hence are
isomorphisms by derived base change.

Denote by $\hat h$ minus the degree-two transform of $(0,h,0)$.
It satisfies $\hat h^2=h^2$. In the action on even cohomology
the two end entries are exchanged, and the intersection form
on the middle entries is preserved, by Riemann–Roch or Mukai
isometry. In particular
$$
 v\big((\Phi_x E)^\vee\big)=(1,n\hat h,0)
 \qquad\text{if } v(E)=(0,nh,1).
$$
The dual here is derived. We require a global line bundle $D$
on $A$ with fiber class $2\hat h$. Take the inverse determinant
of the transform of $[H]-[H^{-1}]$ on the surface family. That
class has vector $(0,2h,0)$ and the transform has virtual rank
zero. Thus the determinant is independent of the choice of
Poincaré normalization. More explicitly work on local sections
in the étale topology. The kernels differ by a line from the
target and its scalar ambiguity acts on the determinant with
exponent zero. The determinant identifications therefore satisfy
descent. Put $L=D^{n/2}$ on $A$.

As $x$ varies, $\det((\Phi_x E)^\vee)$ varies by the degree-zero
line corresponding to the difference of origins, with coefficient
one. Indeed passing from $x$ to $x'$ divides the kernel by its
restriction at $x'$, and the transform has rank one. Hence there
is exactly one $x$ for which the determinant is the line $L_b$
as a Picard point. The choice varies algebraically in families,
using the isomorphism of torsors just described. This is the
reason the first factor of $Y$ is the original torsor.

## 2. Birationality for arbitrary polarization type

On a smooth fiber of $S$ choose a smooth curve $C$ in $|nh|$
and a general line bundle $P$ of degree $N+1$ on $C$. In this
paragraph $|nh|$ denotes the system of $H^n$ on the fiber.
Then $g(C)=N+1$ by adjunction. Put $E=i_{C*}P$. We claim that
$$
 \{a\in A_b: H^1(C,P\otimes a|_C)\ne0\}
$$
is finite or empty. Indeed the degree $g(C)$ line bundles with
nonzero $H^1$ form a locus of dimension at most $g(C)-2$,
by duality and the Abel map in degree $g(C)-2$. Incidence with
the varying $a$ adds at most two dimensions. Projection to the
space of all $P$ thus has general fiber of dimension zero or empty.
This argument requires no injectivity of the restriction of $A_b$.

A local two-term vector bundle model for $\Phi_x E$ has degrees
zero and one and rank difference one. Its differential is surjective
off the finite locus just bounded, by base change. The dual complex
is a rank-one sheaf, since the generically injective dual differential
has zero kernel. It is locally free off finitely many points and
has a locally free resolution of length at most one. The depth
bound on a smooth surface excludes zero-dimensional torsion, so
it is torsion-free. It is therefore $L_b\otimes I_Z$ after the
normalization of Step 1, with $\operatorname{length}(Z)=N$
by its Chern character.

These properties hold on a dense open of the relative moduli.
One can work over the geometric generic fiber. Amplitude, the
bound on degeneracy-locus dimension and the ideal description are
open there by the two-term model, properness and generic flatness.
The moduli fibers are irreducible by smoothness and connectedness.
The line and ideal description is intrinsic, so it gives a rational
map to $Y$ over $U$. At a field-valued generic point, take the
double dual and quotient to obtain the finite subscheme. The
construction descends by uniqueness and the determinant normalization.
Both relative dimensions are $2N+2$. The map is generically
one-to-one with inverse on its image
$$
 (x,Z)\longmapsto
 \Phi_x^{-1}\big((L_b\otimes I_Z)^\vee\big)
 \tag{1}
$$
by the equivalence. Thus it is birational in characteristic zero.
Shrinking to common open subsets identifies families up to a line
twist from the parameter.

## 3. The sign extends to the Hilbert model

We use (1) as a **perfect complex** over all of $Y$, without a
claim that it gives a sheaf outside the common open. The family
with its chosen origin, the ideal and the integral kernels are
defined over $Y$. Apply the homomorphism
$\delta:K_0(S\times_U Y)\to H^1(Y,\mathbb Z/2)$ from
[the orientation proof](surface-signs.md). Its resulting sign $\eta$
agrees with $\ell$ over the common open. In particular both
signs are defined on their whole smooth families.

Shrink $U$ if needed and fix a length-$N$ curvilinear subscheme
$Z_0$ at the zero section of $A$ in each fiber, varying over $U$.
For instance choose relative parameters at the generic zero
point, take the ideal $(u,v^N)$ in the infinitesimal neighborhood,
and spread out. Its structure sheaf has a filtration by $N$
copies of the zero-section sheaf after shrinking, by the powers
of the parameter.

The pullback of $\eta$ to $S\times\{Z_0\}$ over $U$ is trivial.
To see this, in $K_0(A)/2$ the ideal class is $1$ by the even
length, and $[L]=1$ since $L$ is a fourth power on a smooth
threefold. Explicitly $([D]-1)^4=0$ in $K_0(A)$.
Write $D$ as a quotient of globally generated line bundles by
a sufficiently ample twist. A product of four differences from
one for the generated bundles vanishes by the Koszul complex
of general sections without common zeros. Expand after clearing
the denominator to get the assertion for $D$. Now use
$(1+z)^4=1+z^4$ in characteristic two. Thus after pullback to
the family with origin $x$, duality and inverse transform, (1)
has the same K-class modulo two as $\Phi_x^{-1}(\mathcal O_{A_b})$.
The latter family is the moving point $k_x$, since the kernel
is normalized at $x$. Its sign is trivial by Step 3 of
[the orientation proof](surface-signs.md). This shows triviality
on the entire section over $S$, including loops in the base.

## 4. Sum of points and the even partition

Let $\sigma:A^{[N]}\to A$ be the addition map after Hilbert–Chow.
We claim that $\eta$ is pulled back via $\sigma$ from a sign
$\xi$ on $A$ trivial along its zero section. Indeed the summation
map on the Hilbert scheme of an abelian surface for $N\ge2$ is
a smooth fibration with connected simply connected fiber, the
generalized Kummer variety. To see local triviality pull back
by multiplication by $N$ and translate the points. Simple
connectedness also follows here from
[Yoshioka, Theorem 0.2 and §4.3](https://arxiv.org/pdf/math/0009001v2#page=1)
for the ideal-sheaf Mukai vector $(1,0,-N)$, since $N\ge3$.
The map $Y\to A$ therefore has smooth connected fibers of the
form $S_b$ times such a Kummer fiber. At zero the sign is
trivial on the $S_b$ factor by Step 3, and there is no other
factor of the fundamental group of the fiber. The homotopy
sequence proves the claim, including triviality on the zero
section because $S\to U$ surjects on fundamental groups.

Multiplication by two on $A$ pulls $\xi$ back to the trivial
sign. It kills the restriction to each fiber on mod-two first
cohomology, and the remaining base sign vanishes by the section.
Consequently the sign from summation becomes trivial on
$A^{(N/2)}$ under the map doubling every multiplicity in the
symmetric product.

Recall the Hilbert–Chow decomposition for a smooth surface, for
instance [de Cataldo and Migliorini, Theorem 7.1.1](https://arxiv.org/pdf/math/0204067v1#page=16).
Here we spell out its use with coefficients. The relative
Hilbert–Chow morphism over $U$ is semismall for the partition
strata, since the common base adds the same dimension to source
and target. Along the stratum of $N/2$ distinct double points
the fiber is a product of $N/2$ projective lines. Its dimension
is half the codimension, and its top homology has trivial monodromy
by the complex fundamental class. The semismall decomposition theorem
therefore includes the intersection complex of the closure with
constant coefficients. This closure is parametrized by the finite
generically one-to-one doubling map from $A^{(N/2)}$, which is
rationally smooth as a finite quotient of a smooth complex variety.
Equivalently its summand is finite pushforward of the shifted
constant sheaf on that symmetric product, by smallness.
The local system from $\xi$ on $A^{(N)}$ is pulled back by
summation. Apply the projection formula to the decomposition.
On this summand it is trivial by the preceding paragraph.

Removing shifts and pushing to $U$ gives a constant summand in
degree $2(N-N/2)=N$, from degree zero on $A^{(N/2)}$.
In particular we have tracked the coefficient **around loops of
the base**, not just on each fiber. Relative Künneth with the
first factor $S$ gives the required summand in degree $N+2$
on $Y$ with coefficient $\eta$. The [comparison of families](families.md)
transfers it to $W$ with coefficient $\ell$. This finishes
[the abelian case](surfaces.md).

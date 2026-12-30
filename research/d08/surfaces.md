# D03, D07 and D08 · Cohomology at the critical surface end

30 December 2026. Research draft. Independent adversarial audit pending.

[Combined result and charge transport](transport.md) · [Examples and audit targets](surface-tests.md) · [Orientation construction](surface-signs.md) · [Abelian calculation](abelian.md) ·
[Birational comparison](families.md) · [Genus-one case](nonflat.md) ·
[Rate theorem](quotient.md)

Let $X$ be a smooth connected projective complex threefold with
$\omega_X\simeq\mathcal O_X$ and $h^1(\mathcal O_X)=0$. Suppose
$f:X\to B$ has connected fibers over a smooth projective curve.
Thus $B=\mathbb P^1$ and a general fiber $S_b$ is a K3 or abelian
surface. Fix a very ample line bundle $H$ on $X$ and write
$h=H|_{S_b}$, $q=[S_b]H$ as an integral curve class. For $n>0$
put $N=(nh)^2/2$ and let $M_n$ be the projective moduli scheme
of pure one-dimensional stable sheaves on $X$ with class $nq$ and
Euler characteristic one. These sheaves are stable independently
of polarization.

**Theorem.** There is a choice of orientation on $M_n$ giving the
following lower bounds for its rational vanishing-cycle cohomology.
Both signs of the degree are asserted.

| General fiber | Levels | Lower bound |
|---|---|---|
| K3 | every $n\ge1$ | $\dim\mathbb H^{\pm 2N}(M_n,\phi_n)\ge2$ |
| Abelian surface | every $n\in8\mathbb Z_{>0}$ | $\dim\mathbb H^{\pm N}(M_n,\phi_n)\ge2$ |

In fact the abelian proof uses a fourth power on the dual abelian
scheme and an even length. We do not claim optimal spacing. No
section or semistable reduction hypothesis on $f$ is needed.
The conclusion concerns cohomology with the
[indicated orientation](surface-signs.md), without a claim of
nonzero numerical invariants or a comparison with M2 particles.

## 1. The smooth open

Let $U$ be a nonempty Zariski open proper subset of $B$ over
which $S=f^{-1}U\to U$ is smooth. We allow further shrinking.
Every stable sheaf in the problem is supported on a single scheme
fiber. Indeed $q$ pairs to zero with the pullback of the base
polarization. Use simplicity and the scalar action on families
as in [Step 1 of the genus-one calculation](fibers.md).

Over $U$ take the part $W$ with fiberwise Mukai vector
$v=(0,nh,1)$. Fixing the class **on the surface** selects an open
and closed part over $U$, since this relative class is locally
constant with values in the fiber cohomology local system and $h$
is global. These sheaves have the required integral class in $X$.
The rank-zero Mukai vector has square $2N>0$ and is primitive
because the last entry is one.

The map $g:W\to U$ is smooth and projective, of relative dimension
$2N+2$, with connected fibers. Indeed there is no strictly
semistable locus, and fiberwise simple sheaves have only the trace
in obstruction degree two, by Serre duality. The trace is the
obstruction to deforming the determinant, which deforms because
the relative Picard part containing $H^n$ is smooth. This is the
relative determinant argument used in
[Yoshioka, v2, proof of Proposition 5.1](https://arxiv.org/pdf/math/0009001v2#page=26). We use the trace argument only. The extra Picard-rank assumption
of that proposition is unnecessary here because we do not vary
polarization across walls.
Fiber dimension follows from Riemann–Roch and simplicity. For
connectedness and the deformation types see
[Theorems 0.1 and 8.1 there](https://arxiv.org/pdf/math/0009001v2#page=33).
The generic polarization condition causes no restriction for
$\chi=1$. Equivalently choose a primitive generic polarization separately
on each surface. The moduli functor does not change. The canonical
bundles of the moduli fibers are trivial by the symplectic form.

Write $\ell$ for the sign local system from
[the orientation proof](surface-signs.md). Then
$$
 \phi_n|_W=\ell[2N+3].
 \tag{1}
$$

## 2. Detecting global cohomology using the open

For a rational local system $L$ on $U$ abbreviate
$$
 I(L)=\operatorname{im}\big(H_c^1(U,L)\to H^1(U,L)\big).
$$
For any smooth projective family $a:Z\to U$ and local system $D$
on $Z$, the rank of $H_c^j(Z,D)\to H^j(Z,D)$ equals
$\dim I(R^{j-1}a_*D)$. Indeed $U$ is an open curve, so the
ordinary Leray sequence has only columns zero and one. The
compactly supported sequence has only columns one and two,
using properness for the same direct images. The comparison
preserves the filtrations, kills the source column two and
lands in target column one. The induced map on column one is
the asserted comparison. This also explains the use of a proper
open subset even if a family happened to be smooth everywhere.

For the surface family itself,
$$
 \dim I(R^2 f_*\mathbb Q|_U)\ge2 .
 \tag{2}
$$
The holomorphic three-form on $X$ and its conjugate both vanish
when restricted to the union of the finitely many omitted fibers,
of dimension at most two. Their classes lift to $H_c^3(S)$ and
remain independent in $H^3(S)$ by their nonzero pairing.
See [the compact support argument](nonflat.md) for details.
The same bound holds after any further shrinking of $U$.

Consequently, if $R^j g_*\ell$ contains the local system in (2)
as a summand, or contains its orthogonal complement to $h$, then
$$
 \dim\mathbb H^{j+1-(2N+3)}(M_n,\phi_n)\ge2.
 \tag{3}
$$
Indeed $I$ is additive on direct sums and $I(\mathbb Q_U)=0$
because $B=\mathbb P^1$. The comparison from compact to ordinary
cohomology on $W$ factors through the cohomology of the projective
$M_n$ by (1). Self-duality and properness give the opposite degree
as well. No conclusion about singularities on the complementary
locus is required.

## 3. K3 fibers

Each fiber of $W$ is simply connected by deformation equivalence
to the Hilbert scheme of $N+1$ points of a K3 surface. Thus
$\ell$ comes from $U$. To evaluate it, take a general member of
$|nH|$ on $X$, and shrink $U$ so that its restrictions $C_b$ are
smooth connected curves of genus $N+1$. On the relative ordered
product of $N+1$ copies of this curve family use the sheaves
$$
 \mathcal O_{C_b}(x_1+\cdots+x_{N+1}).
$$
The points may coincide. These sheaves have Euler characteristic
one and are stable. The sign of $\mathcal O_{C_b}$ is trivial by
its two-term resolution by fixed line bundles restricted from
$X$. Adding the points in order gives successive quotients
supported on their graphs, up to parameter lines. Their signs are
also trivial by [the sign calculation, Step 3](surface-signs.md).
Therefore $\ell$ pulls back trivially. The product maps
surjectively on fundamental groups to $U$ by proper smoothness
and connected fibers, proving $\ell=\mathbb Q_W$.

The orthogonal complement of $h$ in $R^2 f_*\mathbb Q|_U$ embeds
in $v^\perp$ by $\alpha\mapsto(0,\alpha,0)$ and is a direct summand
by the nondegenerate intersection pairing. The fiberwise Mukai
map identifies $v^\perp$ with $R^2g_*\mathbb Q$. See
[Perego and Rapagnetta, v1, Theorem 1.6 and the preceding construction](https://arxiv.org/pdf/2012.10649v1#page=9).
This identification is one of local systems because it uses the
Chern classes of the universal sheaf with the surface Todd factor,
pushforward along the fibers and restriction to $v^\perp$.
Twisting the family by a parameter line contributes zero on that
orthogonal complement. Thus (3) applies at $j=2$.

## 4. Abelian fibers

The [abelian calculation](abelian.md) gives a relative birational
model over a smaller open with sign coefficients. It is the
product over $U$ of $S$ and the relative Hilbert scheme of $N$
points of the dual abelian scheme. The sign comes from the sum
of the points and becomes trivial over cycles with all multiplicities
even. The Hilbert–Chow summand for the partition $(2^{N/2})$
then supplies a constant line in degree $N$ on the Hilbert scheme.
By the [family comparison](families.md) the resulting summand
$R^2 f_*\mathbb Q|_U$ occurs in $R^{N+2}g_*\ell$. Hence (3)
applies at $j=N+2$.

## 5. Consequence for the rate theorem

On the critical branch of [the quotient theorem](quotient.md)
the ray lies on a single adapted model on a tail. If $L$ is the
primitive direction of the surface fiber then $qL=0$ and $qt>0$.
[The rigidity formula](rates.md) gives exactly
$-(\log qt)'=1/\sqrt3$ on the tail. The theorem here supplies
nonzero cohomology at a fixed spacing of numerical charges also
on this branch. For the other branches see
[the genus-one result](nonflat.md). No fundamental-string claim
follows from cohomology of curve sheaves.

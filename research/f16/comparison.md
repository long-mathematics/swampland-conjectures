# Comparison input and audit for the attractor period calculation

## Exactly what the coordinate argument uses

Put $k=\overline{\mathbb Q}$. On a common smooth algebraic spread of
the threefolds over $k$, let $x$ be the chosen complex point, taken
generic over $k$ by using the field of definition of the whole list.
Take one family, or the family and its complex conjugate in two slots.
The two varieties in the second case are specified at $x$. No
antiholomorphic constraint is imposed on nearby fibres. Use a local
Betti marking and algebraic de Rham bases, and let $c$ be the block
Betti-to-de Rham matrix.

The exact input for the [classification](README.md) is

$$
 \operatorname{Lie}(G_x)_\mathbb C
 \subseteq
 \left\{ c^{-1}\big(\partial c-dc_x(\partial x)\big):
              \partial\in\operatorname{Der}_k(\mathbb C,\mathbb C)
 \right\}.
 \tag{1}
$$

Here $G_x$ is the joint Hodge group of the actual third cohomologies.
The field derivative acts on complex entries. The second term is the
ordinary complex differential of the analytic period matrix. These
operations need not agree. If a separate Tate line is included one
projects to the displayed blocks. Hodge groups of Hodge substructures
are images in their representations, so Lie elements lift in
characteristic zero.

[Long and Le Blanc, Proposition 3.1](https://hexagonmath.org/2612.01663v1)
gives the stronger generic-group statement for generators assuming
the lifting and submersion assertion in
[OpenAI, Theorem 7.6(ii)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2792-L2862).
Restriction to a compatible subspace follows by differentiating the
comparison inclusion. Below is a direct check of the shorter route
to (1) for the pure systems used here. We assume the quoted
finite-precision theorem with its stated applicability. We do not
assert a proof of that theorem.

## Passing from the finite-precision theorem to (1)

**Geometric presentation.** Descend the finitely many equations to a
finitely generated field over $k$, spread out, and shrink a smooth
affine model so the projective families and chosen hyperplane sections
are smooth. The degree-three cohomology embeds by restriction in that
of the affine hyperplane complement in each fibre. Indeed the Gysin
kernel is the image of $H^1$ of the section, which vanishes by weak
Lefschetz and $h^{1,0}=0$. This inclusion is compatible with Betti,
de Rham and étale comparison. The original families compactify the
complements with smooth boundary. Thus the direct sum is among the
[presentations by cohomology](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L1731-L1766)
with trivial coefficients. Include the separate Tate line, pass to
the indicated finite level and work in a marked interior chart.
The level cover and the chosen embedding of the enlarged field
do not change the claim.

**Ordinary algebraic locus.** Write $p=(x,c(x))$, using inverse
coordinates as in the theorem. Let $Z$ be the $k$-Zariski closure of
$p$ in the frame space. The point is smooth on $Z$ by genericity.
Define

$$
 \Phi(y,C)=c(y)^{-1}C,\qquad
 \Omega=\Phi^{-1}d\Phi=C^{-1}\nabla C,\qquad E=\Omega_p(T_pZ).
$$

Horizontality makes $\Omega$ algebraic over $k$. Every tangent vector
at $p$ to $Z$ comes from a field derivation. Indeed evaluation embeds
$k(Z)$ in $\mathbb C$, and a derivation extends by a transcendence
basis and separability. Thus $E$ is exactly the space on the right
of (1) with any extra slots retained.

**Why a nearby representative suffices.** The rank of $\Omega$ on $Z$
is maximal at $p$ by genericity. Use the analytic constant rank theorem
for $\Phi|_Z$. On a sufficiently small neighborhood the images of its
differentials are identical at points of the same fibre over the
identity, since they are tangents to one fixed image manifold at the
identity. In particular the image is $E$ at every nearby point of
$Z$ on the comparison graph.

Apply the quoted theorem in its ordinary ultrapower with exponent
$g=0$ to the constant tuple $p$. By its last sentence one can take
a representative with gap **on the graph**. It is infinitesimally
close to $p$. Every fixed defining polynomial of $Z$ is low and
vanishes in the residue, so it vanishes on the representative and
on its low locus. The smooth open conditions also persist. Applying
the preceding constant rank observation to the component points,
the image under $\Omega$ of the tangent of that low locus is contained
in $E$ componentwise on a set in the ultrafilter. By Theorem 7.6(ii)
this image is the Lie algebra of the generic Mumford–Tate group
on the corresponding base locus. This is the constant rank step of
[Long and Le Blanc, §2](https://hexagonmath.org/2612.01663v1).
There is no assumption that $p$ itself has gap.

**Taking the actual fibre group.** Here are details to avoid an
inference from a limit of varying rational groups to a rational group
without further justification. In flat coordinates set

$$
 R=E\cap\operatorname{End}_{\mathbb Q}(V_{\rm total}).
$$

This is a rational Lie algebra. For $A\in R$ the linear equations
$\Omega(X)=A$ have a rational vector field solution on $Z$ over
$k(Z)$, since they are solvable at the generic point after extension
to $\mathbb C$. Such fields are defined at $p$. The Maurer–Cartan
identity gives $\Omega([X,Y])=[A,B]$ for two such solutions.
This proves bracket closure for $R$ without requiring it for $E$.

The rational Lie algebras of the generic groups just obtained belong
to $R$ on a set in the ultrafilter. On the pure marked variations,
the infinitesimal Hodge circle of each corresponding fibre belongs
to the complexification of its generic Lie algebra. Indeed generic
Hodge tensors persist by closedness on a marked smooth branch,
as in [OpenAI, variation of the orbit](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L1531-L1543).
The circle generator varies continuously, so that of the actual fibre
belongs to $R_\mathbb C$, a fixed closed linear subspace.

For completeness, choose a connected rational algebraic subgroup
of maximal dimension with Lie algebra contained in $R$. It contains
every connected rational algebraic subgroup with that property.
Indeed each one normalizes $R$ by bracket closure and connectedness.
Given two of them, the closures of the alternating products of their
points stabilize by dimension and irreducibility, giving the group
they generate after Zariski closure. The differential of a dominant
product map, translated to the identity, is a sum of conjugates of
directions in $R$ by elements normalizing $R$. Generic smoothness in
characteristic zero thus puts the generated Lie algebra in $R$ too.
This is the maximal subgroup argument of
[Long and Le Blanc, §3](https://hexagonmath.org/2612.01663v1).

Consequently the single chosen group contains the identity components
of all the relevant generic groups. It contains the limiting circle
generator in its Lie algebra, hence contains the actual Hodge circle
by exponentiation. Its rationality puts the actual Hodge group inside
it. Projection to the required slots proves (1).

## Rank-two descent

Here is a separate route to the positive direction of F15. Assume
only the rational de Rham conjugation assertion for the charge
projector, as in [Goel, Theorem 1.2](https://hexagonmath.org/2612.01812v3).
Every conjugate stays rank two, since the transported rational projector
has rank two and fixes the top filtered line.

The rank-two isomorphism classes of polarized pairs with fixed Hilbert
polynomial are countable. One may work locally on a Kuranishi family
with a marking. The top period map is immersive by contraction with
the holomorphic volume form. For a fixed rational extreme plane its
infinitesimal motion inside the plane must have zero image modulo
the top line, since the image is of type $(2,1)$ and the plane
contains no such type. Thus the locus for that plane is locally
isolated. There are countably many planes and one can use countably
many local charts. Equivalently use transverse slices to the projective
orbits in the Hilbert scheme as in
[Long, §4](https://hexagonmath.org/2612.11170v1).

The orbit of the polarized coarse moduli point under automorphisms
fixing $k$ is therefore countable. In a fixed algebraic embedding
over $k$ a transcendental coordinate would have uncountably many
conjugates. Hence the moduli point is over $k$. Its preimage in the
polarized Hilbert parameter space has a $k$-point by algebraic
closedness. If one uses a very ample power of the polarization, the
original line bundle descends as well because $H^1(\mathcal O)=0$
makes the Picard scheme zero-dimensional locally. All data then
descend to a number field. This argument needs no compatibility at
odd primes. A different proof under the cited OpenAI analytic
inputs is [Long, Theorem 1.1](https://hexagonmath.org/2612.11170v1).

## Audit boundaries

* A transcendence degree bound for separate comparison matrices
  would not supply (1) for a pair. The proof requires a simultaneous
  derivation on both slots.
* The geometric conjugation map reverses indices. Applying complex
  conjugation to the derivation itself would change the argument.
* The full symplectic group is obtained on the simple top summand.
  A complementary level-one summand may remain present.
* No case of the argument concludes the algebraicity of a cycle
  from rational Hodge transport.

## Formal check of the polynomial argument

[Derivations.lean](Derivations.lean) proves that a tuple over a
characteristic-zero field is algebraically independent once field
derivations over that field realize every coordinate direction
simultaneously. It establishes the chain rule and the strict
total-degree decrease used in the minimal-polynomial-relation
argument, including the constant case. In §3 of the note take
coordinates on the relevant rational affine space and use the
varying directions constructed there.

Run `lake env lean /absolute/path/to/Derivations.lean` in a Lean
4.36.0 environment with Mathlib at
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The axiom report for
`AttractorPeriod.independent` lists only propositional extensionality,
classical choice and quotient soundness. The existence of the
derivations and the Hodge-theoretic reductions are mathematical
inputs to this step.

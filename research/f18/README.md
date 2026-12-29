# Integral charge descent from comparison in degree three

[The source of the question and Moore’s discriminant](provenance.md)

**Full conditional answer for F18 in the rank-two threefold setting.** Let $X$ be a smooth connected projective
complex threefold with $h^{3,0}=1$. Write $H=H^3(X,\mathbb Z)/\mathrm{tors}$,
with its unimodular alternating cup form $Q$. Suppose the sum of the
extreme Hodge lines is the complexification of a rational plane $P$.
Put $\Gamma=H\cap P$ and $d=|Q(e,f)|$ for any integral basis of $\Gamma$.

Under the comparison hypotheses below every conjugate $X^\sigma$ is
rank two. At **every** prime the canonical integral étale transport
identifies the completed charge lattices. In particular

$$
 d(X^\sigma)=d(X),\qquad
 (H,\Gamma)\simeq (H^\sigma,\Gamma^\sigma)
 \quad\text{as integral symplectic lattices with a marked sublattice}.
$$

For CM planes the same inputs supply both (H) and (AT) of the
[cube-law note](../../CUBE-LAW.md). This includes rank-two fibres in
hypergeometric families. It needs no generic monodromy assumption and
no proof of algebraicity of an exceptional cycle. It also gives no
isometry assertion for the Hodge metric.

There are two sufficient sets of inputs. The second proof uses only
**linear** equations in degree three to pass from one prime to all.
Two algebraic steps are [checked in Lean](Transfer.lean).
The geometric hypotheses and their applicability have not received
an independent certificate here.

## Source map and precise assumptions

1. **Number-field subspace transport (S).** For degree three of a
   smooth projective threefold over a number field, allowing finite
   disjoint unions, a rational Hodge substructure has a rational Hodge
   substructure as conjugate. Its de Rham space is the algebraic
   conjugate and its étale spaces are the transported ones simultaneously
   for all primes. This is the geometric reading needed from the OpenAI
   archive below. For a number-field model, (S) alone suffices.
2. **Dyadic transport (D2) and linear comparison (Lin).** Assume de Rham
   conjugation of the rational Hodge endomorphisms used below gives
   rational Hodge endomorphisms compatible with étale conjugation at
   2. For number fields use only that case of
   [Goel, Theorems 1.1–1.2, v3](https://hexagonmath.org/2612.01812v3).
   For each smooth equidimensional affine threefold over $\mathbb Q$,
   possibly disconnected, express the action of the absolute Galois
   group in a common rational Betti basis of $H^3$ by comparison.
   Assume **every homogeneous linear equation with rational coefficients
   in the matrix entries holding on the entire dyadic image holds on
   the entire image at every prime**. This last assumption is (Lin) in
   this note.
3. For **arbitrary complex** models add just the de Rham assertion
   of Goel's Theorem 1.2 on the relevant Hodge endomorphisms over
   $\mathbb C$ to either number-field route. The specialization proof
   below explains why an all-primes comparison over transcendental
   extensions is unnecessary.

Prior work is important here. [Barez, Theorem C](https://hexagonmath.org/2612.04513v1)
already gives all-primes transport for finite-orbit vectors of mixed
Nori motives assuming his affine assertion, and identifies the Hodge
conjugate using the dyadic mixed comparisons. Applying that theorem
to the endomorphism tensors supplies a broader conditional route.
The argument below specializes to the charge problem, avoiding mixed
motivic generation and the comparison of all polynomial ideals in the
second route. [Goel's dyadic theorem](https://hexagonmath.org/2612.01812v3)
explicitly leaves odd-prime compatibility open when used alone.

### What is assumed from the OpenAI archive

All source references here point to revision
`d8a83e95f2784780115951f4e26343f0de305676`.

* The [assembly](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Proofs/PeriodComparison.lean#L551-L561)
  targets [ComparisonTheorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/ComparisonTheorem.lean#L20-L40).
  For (S), use
  [LiteralResults.transport](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/LiteralDefs.lean#L117-L125)
  and [LiteralTransport.subspace](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/LiteralDefs.lean#L74-L94).
  Choose one degree-three cell and matched de Rham frames at the two
  embeddings of the field of definition. Use the
  [realization, filtration and conjugate clauses](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/Realization/Actual.lean#L27-L100).
  The intended assertion concerns the usual rational Hodge subspaces
  and the **canonical** comparison maps. Abstract existence of some
  isomorphisms of local representations would be insufficient.
* For (Lin) it suffices to take the
  [native monodromy clause](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/NativeDefs.lean#L59-L63)
  in the geometric sense of [Barez, §2 and Remark 2.1](https://hexagonmath.org/2612.04513v1).
  That clause identifies the full ideal of relations on a matrix
  and its inverse with the extension of a single rational ideal.
  A rational linear form vanishing at 2 belongs to this ideal by
  contraction under field extension and therefore vanishes at every
  prime. Matching identity components alone gives no such argument.

These are internal statements. This source inspection does not certify
their formal proofs, their full mathematical interpretation or the
external analytic inputs. The argument uses no implication from
automorphy or a bound on Frobenius eigenvalues to Betti transport.

## The Hodge maps that suffice

The cup form pairs the extreme lines nondegenerately. The orthogonal
projector $T=\pi_P$ is a rational Hodge endomorphism. Its image is
primitive for any hyperplane polarization, since cup product by the
hyperplane kills both extreme lines by type. The projector kills
$L H^1$, where $L$ denotes cup product by that hyperplane.

In the CM case fix the embedding of the imaginary quadratic field $K$
giving the action on $H^{3,0}$. Extend the $K$-endomorphisms of $P$
by zero on $P^\perp$. On the cube of a CM elliptic curve $F$ of
matching type take the rational equal-character plane $N$ of
[the cube-law note, §1](../../CUBE-LAW.md). Indeed the three commuting
$K$-actions on $H^1(F)^{\otimes3}$ agree precisely on the two pure
extreme tensors after complexification. Any $K$-linear isomorphism
$N\to P$ is Hodge by its two eigenspaces. Extend it by zero off $N$
to a block endomorphism of $H^3(F^3\sqcup X)$. All these maps act on
primitive cohomology and kill $L H^1$.

### Route 1. Graphs over number fields

For any one of these maps $T$ on $H^3(Y)$ take its graph in
$H^3(Y\sqcup Y)$. Apply (S). The first projection on the conjugate
subspace is invertible by the de Rham comparison and the transported
graph identity. Hence this subspace is the graph of a rational Hodge
endomorphism $T'$ with exactly the required de Rham and all étale
realizations. This works for the map connecting two different
threefolds because the two summands are defined geometrically.
It transports the **specific** comparison isomorphism needed for (AT).

### Route 2. Transfer of linear identities over number fields

Choose a number field $k$ of definition, enlarged to contain the
de Rham entries of $T$ in an algebraic basis. This enlargement exists
under (D2). Indeed the orbit of that de Rham matrix under automorphisms
fixing the initial field is countable, since its conjugates come from
rational Betti endomorphisms of one fixed complex fibre. A transcendental
entry would have uncountably many images by extension of transcendence
bases. Thus for each embedding $b:k\to\mathbb C$ the de Rham conjugate
determines a unique rational Hodge endomorphism $T_b$, independent of
the extension of $b$ to $\mathbb C$.

Take a smooth hyperplane section $D$ in each component of $Y$ over
$k$, enlarging $k$ if necessary. Write $U=Y\setminus D$. The Gysin
sequence and weak Lefschetz identify the kernel of
$H^3(Y)\to H^3(U)$ with $L H^1(Y)$, since $H^1(Y)\to H^1(D)$ is an
isomorphism. Hard Lefschetz gives a complementary primitive summand.
Thus restriction embeds its Betti space into $H^3(U)$ and is compatible
with the canonical étale transports. The conjugate maps still preserve
the primitive summand and kill $L H^1$ by their de Rham equations.

Regard $U$ as a $\mathbb Q$-scheme by **composition** of structure
maps. This is smooth affine of pure dimension three, with complex
fibre the disjoint union of the $U_b$. Write $\rho_\ell$ for its
Galois representation in Betti coordinates. For each $b$ let $A_b$
include the primitive space at $b$ by restriction into its summand and
let $B_b$ be any rational left inverse there, zero on the other
summands. With the convention that $g$ sends the summand at $a$ to
that at $ga$, put

$$
 C_{ba,\ell}(g)=B_b\rho_\ell(g)A_a.
$$

This matrix is zero for $ga\ne b$. For $ga=b$ it is precisely
transport on primitive cohomology. In fact restriction commutes with
transport, so the image lies inside the chosen subspace and no
equivariance assumption on the rational retraction is needed. Using
the inverse convention for the Galois action reindexes the same set
of matrices.

For fixed $a,b$, (D2) now gives **on the whole image**

$$
 C_{ba,2}(g)T_a=T_b C_{ba,2}(g).
$$

Each entry of the difference is a homogeneous rational linear form
in the entries of $\rho_2(g)$. Apply (Lin). Taking $ga=b$ gives
$C_{ba,\ell}(g)T_a=T_b C_{ba,\ell}(g)$ at every prime. The vanishing
on $L H^1$ handles the complementary summand. This is why keeping
the embedding blocks matters. Restricting attention to a single
connected component of the algebraic monodromy group would lose
precisely some of the transports to be proved.

## Specializing an arbitrary complex model

Assume the de Rham assertion over $\mathbb C$ in addition to either
number-field route. Spread $Y$, the hyperplane bundle and the algebraic
de Rham matrix of $T$ over a smooth irreducible base $S$ over
$\overline{\mathbb Q}$. Shrink so that the family is smooth projective,
the components in use are specified and the matrix is regular. Take
the base from the finitely generated field of the coefficients,
so the chosen point $s\in S(\mathbb C)$ is generic over
$\overline{\mathbb Q}$. The conditions of preserving the primitive
part and vanishing on $L H^1$ are algebraic and persist on this spread.

Every other such generic point comes from $s$ by an automorphism of
$\mathbb C$ over $\overline{\mathbb Q}$. At each such point the
section is therefore rational Betti and Hodge. In a small connected
simply connected analytic ball express it in a flat Betti frame. The
entries are holomorphic. Its possible rational matrices form a countable
set, and the nongeneric points belong to a countable union of proper
closed algebraic subsets. Unless one rational matrix is attained
identically, the ball would be a countable union of closed nowhere
dense sets. By Baire it is constant and rational there. This proves
flatness and Betti rationality everywhere. Preservation of the Hodge
filtration holds by closedness on this dense set, hence on every fibre.
The same argument applies to the algebraic conjugate section on
$S^\sigma$. This usage of horizontal sections is related to
[Charles and Schnell, §3.2](https://arxiv.org/abs/1101.3647).

Choose $a\in S(\overline{\mathbb Q})$. Both $a$ and $\sigma a$ are
algebraic points. At $a$ the number-field argument identifies the
actual transported endomorphism at every prime with the section at
$\sigma a$. For each prime the global flat rational section gives a
section of the étale endomorphism local system on $S_\mathbb C$.
Indeed one may clear denominators, use comparison on the finite
quotients of the torsion-free lattice, then pass to the inverse limit
and invert the prime. Equivalently the topological monodromy is dense
in its profinite completion. Transport of structure carries this
étale section to a section on $S^\sigma_\mathbb C$. There it agrees
with the conjugate section at $\sigma a$, hence everywhere by
connectedness. Evaluating at $\sigma s$ proves the claim for the
given complex model. This argument never applies a discontinuous
field automorphism to an analytic path.

## Integral and CM conclusions

Apply the result to $\pi_P$. Its conjugate remains idempotent of
rank two and fixes the top filtered line by de Rham transport. The
conjugate top line has dimension one by base change. Rationality
supplies the complex conjugate line, so the image is exactly the
extreme plane on $X^\sigma$. The orthogonality identity also transports
by compatibility with cup product.

The saturated charge lattice is characterized locally by

$$
 \Gamma\otimes\mathbb Z_\ell
   =\{v\in H\otimes\mathbb Z_\ell:\ \pi_P v=v
                       \text{ in }H\otimes\mathbb Q_\ell\}.
$$

For example clear a common denominator of $\pi_P-1$ and use flatness.
Integral étale transport on torsion-free cohomology is an isomorphism
preserving the alternating pairing up to a unit from the top cohomology.
The ideals of values on the fixed lattices are therefore equal. They
are $d\mathbb Z_\ell$ and $d^\sigma\mathbb Z_\ell$. This proves equality
of the two positive integers. The abstract integral isometry follows
from [the primitive sublattice lemma](../../papers/charge-descent.tex).
For $b_3=2$ both charge lattices are the whole unimodular lattice.
An integral symplectic isometry obtained by normal form need not be
the canonical family of local similitudes.

Transporting the $K$-action and the extended isomorphism $N\to P$
gives (H) and (AT). For $\sigma$ fixing the specified copy of $K$ the
action remains normalized on the holomorphic line by the de Rham
identity. Consequently [Theorem 2 of the cube-law note](../../CUBE-LAW.md)
gives, with its Artin convention,

$$
 [\Gamma(X^\sigma)]=c(\sigma)^{-3}[\Gamma(X)].
$$

This does not imply invariance of the smallest norm or the list of
black-hole entropies. Nor does it give a polynomial lower bound on
the Galois orbit of a general non-CM rank-two point.

### Stress tests and formal boundary

* Agreement only at 2 gives no equality of integers. In the standard
  symplectic basis $e_1,f_1,e_2,f_2$ take the primitive planes spanned
  integrally by $e_1, df_1+e_2$. The discriminant is $d$. For positive
  odd $d$ the symplectic diagonal matrix $(1,1,d^{-1},d)$ carries the
  lattice for 1 to the lattice for $d$ over $\mathbb Z_2$. It fails
  to be integral at primes dividing $d$. This is a lattice test, with
  no claim of geometric realization.
* Equivalence of representations up to arbitrary local conjugation
  would allow a different choice of Betti basis at each prime. The
  rational coefficients in the block proof would then change.
* To replay [Transfer.lean](Transfer.lean), use Lean 4.36.0 and
  Mathlib at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. From that
  Mathlib environment run `lake env lean /absolute/path/to/Transfer.lean`.
  The theorem `ChargeTransport.intertwine` proves the block step
  assuming transfer of rational linear identities, the on-block
  identity and off-block vanishing at the starting prime.
  `ChargeTransport.pairingIdeal` proves equality of pairing ideals for
  fixed integral vectors given the compatible maps and unit similitude.
  Both axiom reports use only the standard Lean axioms. Neither
  declaration formalizes the geometric hypotheses or the specialization
  argument. Run `python3 check_charge_descent.py` from the repository
  root for the earlier examples of the integral and CM formulas.

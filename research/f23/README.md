# Arithmetic restrictions on exceptional Dwork fibres

**F17, F18, F23 and F24.** Use the coefficient $m$ of the monomial,
so the usual Dwork parameter is $s=m/d$:

$$
 X_m:\quad \sum_{i=0}^{d-1}x_i^d=m\prod_{i=0}^{d-1}x_i,\qquad
 d\ge3,\qquad m^d\ne d^d .
$$

Put $n=d-2$. Use the product-one diagonal group $J$ and let $V_m$
be the $J$-invariant primitive middle rational cohomology. Its
dimension is $d-1$, with a one-dimensional piece in each Hodge
grade. Call a parameter **exceptional for endomorphisms** when

$$
 \operatorname{End}_{\rm HS}(V_m)\ne\mathbb Q.
$$

This condition includes every nontrivial splitting into rational
Hodge substructures. All assertions below are research arguments
pending independent review.

| Input | Consequence for the coefficient $m$ |
|---|---|
| A nonscalar **algebraic correspondence** on the invariant summand | $m$ is an algebraic integer. No new comparison conjecture is used. |
| A nonscalar Hodge endomorphism, assuming the stated Zhang–Yang or Goel dyadic results | $m$ is algebraic and integral away from 2. |
| The same with finite Galois orbit also at one odd auxiliary prime | $m$ is an algebraic integer, including at 2. |
| All-prime comparison and the specified generic surface correspondences for the sextic | The rational Hodge conjecture holds for each smooth sextic in this pencil for which $6s$ is **not** an algebraic integer. |

The distinction between the two primes matters. In the
[local argument](pole.md) the cohomological coefficient prime
$\ell$ must differ from the residue prime $p$. One odd $\ell$
suffices to treat the residue prime 2 in addition to the dyadic
test everywhere else. The argument works at $p\mid d$.

**Finite range for the sextic.** The [Frobenius square-class sieve](frobenius.md)
uses this integrality restriction and the all-prime transport for a
rational invariant line. For rational $a=(6s)^6$ with $|a|\le10^{36}$
it leaves just Fermat and three smooth candidates. The same
exclusion for algebraic classes is independent of that transport.

**Geometric obstruction.** On every smooth nonzero complex
sextic in the family, [vertical surfaces](triples.md) for
any of ten maps to a plane have zero invariant primitive
projection. A pair of elliptic curves over a two-variable
function field describes the remaining affine Chow group.
[Ninety K3 fibrations](blocksums.md) give additional necessary
dominance and Jacobian conditions on every contributing surface.

**Physical charge bound.** The [period and character argument](charge.md)
removes the size cutoff for shifted Hodge flux when $a$ is rational.
The [global invariant bound](global.md) gives the two purely invariant
solutions at Fermat for all complex parameters without comparison.
The [mixed cover](mixed.md) gives at most three real values of $a$
in all, without comparison. Under comparison only Fermat and two
explicit candidates remain, even without a rationality condition.

## 1. Isolated Hodge endomorphisms and descent

The invariant primitive projector is algebraic over $\mathbb Q$.
For even $n$ subtract the projector to the line of the middle
hyperplane power using its square $d$. Average over $J$, whose
graphs are permuted by Galois. Throughout, an endomorphism of
$V_m$ can be extended by zero on its orthogonal complement in
middle cohomology. The corresponding class on $X_m\times X_m$
is a rational Hodge class of codimension $n$ under Künneth and
Poincaré duality.

On a simply connected chart follow a fixed nonscalar rational
endomorphism as a flat section. The locus where it is Hodge is
analytic, by the condition of preserving the Hodge filtration.
If this holds on an open set, analytic continuation preserves the
condition on the universal cover. At the original point the
monodromy orbit now lies in the Hodge endomorphisms, has bounded
denominators in a fixed integral basis, and has constant norm for
the tensor polarization. The latter is positive definite on real
type $(0,0)$. The orbit is finite, so the endomorphism commutes
with the connected algebraic monodromy group.

By [Katz, Theorem 8.6](https://web.math.princeton.edu/~nmk/dworkfam64.pdf#page=29)
for all weights one, the group in question is symplectic or
special orthogonal on its standard representation. In the
orthogonal case the rank is at least three. Its commutant is the
scalars, a contradiction. Thus each such Hodge condition is
isolated, and the union of the exceptional parameters is countable.

We give three routes to arithmeticity, with different hypotheses.

1. For an algebraic correspondence, conjugation preserves the
   property of inducing a nonscalar operator. This can be read
   in algebraic de Rham cohomology. Hence every conjugate
   parameter remains exceptional. A transcendental number has
   uncountably many conjugates under automorphisms of $\mathbb C$
   fixing $\overline{\mathbb Q}$, by extending transcendence bases.
   Consequently $m$ is algebraic. For algebraic $m$, an algebraic
   correspondence over $\mathbb C$ with the given class can be
   taken over $\overline{\mathbb Q}$. Spread a finite tuple of
   cycles on the fixed product in Hilbert schemes and specialize
   to an algebraic point of the same connected family. The
   cohomology class is constant by compatibility with algebraic
   equivalence. This gives finite Galois orbit at every $\ell$.
2. Assume [Zhang–Yang v1, (A1)–(A2), Theorem 3.1 and Corollary 4.1](https://hexagonmath.org/2612.01726v1).
   Apply projected Hodge locus descent to the isolated tensor of
   the previous paragraph, clearing denominators. Equivalently
   use middle cohomology of the relative square and its dual
   after twisting. This gives algebraicity of $m$. The
   number-field corollary gives finite Galois orbit of the
   dyadic class. No cycle map surjectivity is required here.
3. Alternatively assume [Goel v2, Theorems 1.1–1.2](https://hexagonmath.org/2612.01812v2).
   Algebraic de Rham conjugation again preserves the nonscalar
   Hodge condition and gives algebraicity of $m$ by countability.
   At an algebraic parameter the dyadic conjugates over the
   field of definition all come from rational Betti tensors.
   Their compact Galois orbit is countable and therefore finite.
   Indeed a countable compact metric space has an isolated point
   by Baire's theorem, and transitivity then makes it discrete.
   One may instead use the de Rham assertion to descend all
   coefficients of this tensor by the same countability argument.

For the additional odd auxiliary prime, one sufficient input is
[Barez, Theorem C](https://hexagonmath.org/2612.04513v1) under the
affine monodromy hypothesis of that paper. In fact only transport
of **finite orbit** is needed. At the chosen embedding the dyadic
fixed vector after finite extension has the same rational Betti
representative at every prime, and is fixed there over the
extension. Equivalently use the common connected monodromy
groups in Theorems A–B with their stated inputs. None of these
comparison assertions is independently certified here.

## 2. Local contradiction at a pole

The endomorphism algebra of a polarizable pure rational Hodge
structure is semisimple and remains so over $\mathbb Q_\ell$.
Use a rational basis of the Hodge endomorphisms and a common finite
extension making all its members Galois invariant at $\ell$.
If $m$ has a pole at a place of residue characteristic $p\ne\ell$,
the [local theorem](pole.md) gives a single Jordan block of length
$d-1$ on $V_{m,\ell}$. The centralizer contains no semisimple
subalgebra larger than the scalars. This contradicts exceptionality.

For the first row of the table we only assumed **one** algebraic
correspondence. In this case use the subalgebra of algebraic
endomorphisms, including the identity. It is closed under the
polarization adjoint because transpose and the invariant primitive
projectors are algebraic. It is semisimple: its radical is stable
under adjoint, so each element $a$ of the radical has $a^*a$
nilpotent. On Hodge endomorphisms the adjoint agrees with that
for the positive Hodge metric. Hence $\operatorname{tr}(a^*a)=0$
forces $a=0$. The same centralizer argument now applies for each
$p$ using any $\ell\ne p$.

Nonzero algebraic invariant primitive middle classes in positive
even weight give algebraic rank-one projectors by polarization.
Thus even **without** the comparison hypotheses, a proposed
surface with nonzero invariant primitive projection on a smooth
Dwork sextic must pass the algebraic-integer test.

## 3. Consequences in dimensions three and four

**Quintic.** The invariant primitive variation contains the extreme
lines, by the residue description. At a rank-two attractor the
rational extreme plane therefore splits off its rank-four fibre.
Under the comparison hypotheses $5s$ must be an algebraic integer.
This argument requires neither CM of the plane nor prior
algebraicity of the attractor projector. If the projector is
algebraic, the same test applies unconditionally.

**Sextic.** A nonzero rational Hodge class in $V_m$ spans its full
middle Hodge line and gives a rank-one projector. Thus under the
comparison hypotheses $6s$ must be an algebraic integer. This
applies to **all shifted primitive Hodge fluxes**, including mixed
ones, by the [half-integral pairing](../f24/README.md). It also
applies to arbitrary unshifted rational Hodge classes whose
invariant primitive projection is nonzero.

Assume the generic surface comparisons specified in
[the supported-projector argument](../../DWORK-AUDIT.md) from
[Zheng v1, §24](https://hexagonmath.org/2612.04681v1). This gives
algebraicity of all rational Hodge classes in the noninvariant
primitive summand for every smooth fibre. The ambient line is
algebraic. Under the comparison hypotheses in §1, the only
parameters where the fourfold Hodge conjecture for this pencil
can still fail thus have $6s$ an algebraic integer. With only the
dyadic inputs replace this by integrality away from 2.

## 4. The remaining cycle test over a field of degree at most two

Fix such a sextic parameter with a rational invariant Hodge line
and put $E=\mathbb Q(m)$. Let $v$ be a nonzero rational generator
in the Tate-twisted invariant primitive space. Under Goel's v2
compatibility, the Galois group over $E$ on its dyadic realization
acts by a character $\chi:G_E\to\{1,-1\}$. Indeed all conjugates
come from the **same rational line** by invariance of the
projectors. The nonzero square is preserved, forcing the signs.
Let $E'/E$ be the at-most-quadratic extension cut out by $\chi$.

Here the following three tests are equivalent.

* The Hodge line is algebraic on the complex fibre.
* The dyadic class of $v$ is in the image of the codimension-two
  cycle map over $E'$ with $\mathbb Q_2$ coefficients.
* Some surface over $E'$ has nonzero invariant primitive projection
  in cohomology. One may equally use a rational combination.

For the first implication spread to algebraic cycles over a finite
extension of $E'$ as in §1 and average by normalized trace. The
dyadic class is fixed over $E'$, hence unchanged. For the second,
a finite expression with nonzero projected class uses a cycle
with nonzero projection, detected by Betti comparison. For the
third, apply the algebraic primitive and averaging projectors to
that cycle. Its nonzero rational Hodge class generates the
one-dimensional Hodge line. In these statements a surface over
$E'$ may have several geometric components.

There is no need to search over all quadratic fields at a fixed
$m$. In the field $E$ the character is unramified at all finite
places of good reduction of residue characteristic different
from 2 by smooth proper base change. In particular away from
$2\cdot6$ and primes dividing $m^6-6^6$ the displayed model is
smooth proper when $m$ is integral. The Kummer classes with even
valuations off this finite set are finite modulo squares, by
the finite generation of the group of units with these primes
inverted and finiteness of the ideal class group. These necessary
local conditions may leave more than one character.

Adding [Goel v3 on finiteness of optima, Theorem 1.1(2)](https://hexagonmath.org/2612.05291v3)
as in [F24](../f24/README.md) leaves finitely many parameters,
each with just this cycle test. The finiteness input gives no
effective list here. Even for a fixed parameter, identifying a
Tate vector has not constructed a surface. In particular
[Zhang–Yang, Theorem 1.1](https://hexagonmath.org/2612.01726v1)
requires a separate cycle map surjectivity assumption. We do
not use that assumption as a consequence of comparison.

## 5. Scope

This is a restriction on the locus and a reduction of the cycle
test, not a general solution of F23. The Dwork parameter is
normalized differently in some papers. In the coordinate
$u=(d/m)^d$, at nonzero $m$ the test says precisely that $d^d/u$
is an algebraic integer. It gives no upper bound on the
archimedean size of its conjugates. In particular it does not
establish finiteness by itself.

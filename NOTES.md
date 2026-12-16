# First research notes

15 December 2026 · [Catalog](CATALOG.md) · [Priority list](README.md)

## Counting pairs

**F20 · Conditional obstruction.** Grimm and Monnee [v3, §4.1, Conjecture 1 and Appendix A](https://arxiv.org/pdf/2311.09295v3#page=25) impose level at least three on an even-weight polarized integral variation. At fixed positive self-intersection L they count pairs (z,v), with z isolated in the Hodge tensor locus and v an integral middle Hodge class at z. They propose a bound by a constant times L^ε for every ε > 0. Their revision excludes a known issue with reduced level on special loci. The following is a separate multiplicity test.

**Lemma.** Suppose a single eligible z contributes all vectors of a rank-r positive definite integral Hodge sublattice in its fiber, with r ≥ 3. Then infinitely many norms L have at least a constant times L^(r/2−1) distinct pairs at this one z.

**Argument.** Choose an integral basis of the sublattice. Take integer coordinates from B through 2B−1 in each direction. Positive definiteness puts the B^r vectors in a norm interval from cB² to CB², with positive constants depending only on the Gram matrix. There are at most O(B²) integral norms, so a shell contains at least a constant times B^(r−2) vectors. As B tends to infinity the selected norms escape to infinity. This contradicts the proposed bound for any ε strictly between zero and r/2−1. Dividing by a fixed finite stabilizer changes only the constant. The script checks small boxes for the identity form. The proof is the counting argument.

**What remains.** Establish an eligible point and the intended meaning of isolation. An isolated component of a countable union can differ from an isolated point in its analytic topology. For a primitive variation one needs rank three inside that variation. Counting only distinct z, imposing a moving quotient, or selecting a restricted set of fluxes changes the problem. We have not established an unconditional counterexample. A useful test family is a one-dimensional slice through a high-rank special fiber of a hypersurface family. Verify the generic adjoint level on the slice, Hodge tensors and isolation separately. The [positive-period-dimension theorem](https://arxiv.org/abs/2107.08838v4) leaves a zero-dimensional check.

## Class S diameter

**D19–D20 · Two statements with different scopes.** Fenati, Montero and Valenzuela [v2, Eqs. (4.8), (4.19)–(4.22)](https://arxiv.org/pdf/2608.28333v2#page=30) infer an O(√g) Weil–Petersson diameter for the genus-g moduli quotient without punctures. Wu [v1, Theorems 1.1 and 1.3, Proposition 8.1](https://arxiv.org/pdf/2610.19707v1#page=3) subsequently gives a lower bound of order √g log g for fixed puncture count, including zero. The ratio grows without bound, so no fixed normalization can reconcile the mathematical estimates. This comparison assumes Wu's estimates. We read the statements and final volume argument, without auditing the entire curvature proof.

**Restriction to controlled endpoints.** Let T be the systole-at-least-one subset and E a measurable subset of T. Use ambient Weil–Petersson distance on the quotient. From Wu's (1.2)–(1.3), a ball of radius R centered in T intersects T in volume at most exp(Cg + K√g R), whereas T has volume at least exp(2g log g − C′g). If E retains a fraction at least exp(−ag) of T for constant a, center at any point in E and let R decrease to its ambient diameter. This gives

$$
\operatorname{diam}_{WP}(E)\ \ge\ \frac{2\sqrt{g}\log g-(a+C+C')\sqrt{g}}{K}.
$$

Equivalently, a thick subset of ambient diameter O(√g) can occupy at most exp(−2g log g + O(g)) of thick volume. This implication also applies to each connected controlled region separately. Disconnected collections alone do not supply a physical path.

**Physical test.** It suffices to find, along a sequence N(g), one connected Einstein regime containing such an E, with the physical length element divided by √c bounded below by a genus-independent positive multiple of the Weil–Petersson length element divided by √(g−1) on all permitted paths. Its intrinsic normalized diameter then grows at least logarithmically. Endpoints alone do not bound lengths through a thin region where the metric changes. If ambient distances in a corrected full space are intended, paths exiting the controlled region also need comparison. Check which distance is physically required, the order of limits, the uniformity of the metric estimate and the absence of another light tower. This tests a uniform refined AdS prediction. The asymptotic distance conjecture D01 survives the comparison.

## Finite fibers

**F01–F03.** [Bakker, Grimm, Schnell and Tsimerman, Theorem 1.1](https://arxiv.org/pdf/2112.06995v3#page=3) consider a polarized integral variation of even weight on a nonsingular complex algebraic variety. For fixed positive integer q, integral classes fixed by the Weil operator with self-pairing q form a closed definable real-analytic locus proper with finite fibers over the base. Definability gives finitely many components and thus finitely many isolated pairs. A fixed finite norm budget permits a finite union. No effective uniform count follows just by taking this union.

For a constant rank-three variation of type (2,2) with identity polarization on an affine line, q = 1 gives six copies of the base. Every fiber has six elements, while the total locus has infinitely many points and zero isolated points. This example tests the quantifiers in F01. Its level does not qualify for F20. For a physical application check flux quantization shifts, the sign of the pairing and any additional potential terms.

## Tadpole normalizations

**F04–F08.** [The original proposal](https://arxiv.org/abs/2010.10519v3) concerns generic full stabilization at large dimension. In the [non-geometric 2⁶ model, §§4.2–5](https://arxiv.org/pdf/2407.16758v2), the reported maximum partial ratio is 68/20 = 3.4, above the proposed type IIB value 3/2. The full-rank example with charge 40 is a different configuration. [Higher-order obstructions](https://arxiv.org/abs/2406.03435v2) can lift a direction with zero quadratic mass. The [December construction](https://arxiv.org/abs/2612.19035v1) explicitly addresses twisted moduli and D3-branes. These are author reports. A finite ratio, even above a proposed cap, cannot exclude all linear bounds.

## Six-dimensional bounds

**L03–L05.** In [the anomaly analysis, §§3–4](https://arxiv.org/pdf/2507.20949v1), the non-Abelian bound is T ≤ 3003. [The tensor-branch argument](https://arxiv.org/abs/2411.19155v3) reaches T ≤ 193 using additional string and classification inputs. The first bound allows a model saturating it within the analyzed constraints. Simply optimizing the same necessary conditions cannot exclude that example. Test a specific additional constraint on the extremizer, record its physical hypothesis, and only then attempt a smaller rational certificate. The Abelian charge problem needs its own argument.

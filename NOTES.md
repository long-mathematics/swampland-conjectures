# First research notes

Updated 25 December 2026 · [Catalog](CATALOG.md) · [Priority list](README.md)

## December 25 review

[G21 follow-up and adversarial audit](research/g21-extension.md). Positive augmented irregularity on a singular birational model with Cartier trivial canonical divisor and klt singularities suffices for real $j$. The [K3 argument](research/g21-products.md) bounds the conductor using the smaller translation invariant factor. The [Schoen argument](research/g21-schoen.md) constructs a common base conjugation. The [two-prime method](research/g21-decision.md) decides reality given a nonscalar absolute Hodge endomorphism. Arbitrary rigid threefolds remain open.

See the [three Hexagon submissions and final review](research/hexagon-dec25.md). The [audit index](research/README.md) links the new results and their limitations. The [G21 proof](papers/graviphoton-quotients.pdf) now covers arbitrary finite volume-preserving actions on abelian threefolds under the rigid resolution hypothesis. The [F07 proof](papers/fermat-curve.pdf) exhibits an actual Hodge curve for the rank-415 sextic flux. The [geometric L04 bound](research/referee-l04.md) assumes the specified ruled model and discriminant data.

## Heterotic positive-cone conjecture

**W24 · Disproved here (corrected preprint submitted, perturbative massless spectra).** Hexagon **2612.04725**, corrected package received 20 December 2026 at 06:57 UTC; processing and moderation pending at receipt. CC BY 4.0; primarily AI-generated; human understanding: no parts. [Submitted source archive](papers/heterotic-positive-cone-source.zip) · [Paper](papers/heterotic-positive-cone.pdf) · [Audit](W24-AUDIT.md) · [Exact checks](check_w24.py) · [Independent computation](audit_w24_independent.py) · [Monoid check](check_w24_monoid.py).

The modular-invariant symmetric heterotic Z3 orbifold with two discrete Wilson lines has 72 anomalously charged doublets, all with Q=2, and no negatively charged massless chiral fields. The entire non-Abelian invariant charge monoid is $L_0+\mathbb Z_{\geq0}b\cong\mathbb Z^9\oplus\mathbb Z_{\geq0}$, $Q(b)=4$; its pure anomalous vectors are exactly $\mathbb Z_{\geq0}(Y/2)$. Charge 8 is the minimum positive pure anomalous charge, realized by a degree-six invariant. Orthogonal projection to the anomaly-free space gives a lattice containing $L_0$ with index 2. This rules out the conjectured sublattice in the original pre-FI massless-spectrum setting.

**Anomaly-free cone class theorem.** Let the rational projection kill the anomalous Abelian direction and suppose the projected matter trace vanishes. If each species of multiplicity $m_i$ and representation $R_i$ has a homogeneous invariant of degree $e_i>0$ using only its own copies, multiplication of the trace relation by a common multiple of the $e_i$ yields a strictly positive integral relation among the projected invariant charges. Therefore every projected invariant charge has an additive inverse in the monoid. This includes the W24 projection, self-dual species with two copies, and standard symmetric factorizable Z3 shift orbifolds with at most two independent Wilson lines and product-of-A1 non-Abelian algebra without extra discrete projections. The anomaly-free $SU(5)\times U(1)$ chiral field theory $\mathbf{10}_1+\overline{\mathbf5}_{-3}+\mathbf1_5$ has one-sided holomorphic invariant charges; no string realization of this example is proved. The [new argument](research/heterotic.md) allows arbitrary multiplicities for products of rank-one simple factors under rational projection and the two mixed trace conditions. The unrestricted heterotic anomaly-free conjecture remains open.

**Other directions.** The neutral lattice admits an explicit perturbative massive charge tower; this is compatible with the known tree-level sublattice WGC, not a new finite-coupling WGC proof. At the origin the leading FI potential scales as $s^{-3}$ with dilaton $s$, giving a runaway rather than a finite dilaton stationary point along this trajectory. No all-loop supersymmetric vacuum or general WGC violation is asserted. [Exploratory scan](scan_w24_followup.py) ([output](w24-scan-output.txt)) found a candidate that still requires full projection, embedding and inequivalence checks. Independent mathematical and computational checks and priority search are recorded in the audit; external expert review is pending.

## Confined monopoles (W17)

**W17 · Partial.** [Paper I](papers/heterotic-sublattice.pdf) · [Paper II draft](papers/heterotic-fivebranes.pdf) · [Proof audit](W17-II-AUDIT.md) · [All W17 notes](RESULTS.md#w17-notes)

**Electric spectrum.** Paper I proves tree-level mass bounds on the Wilson-neutral lattice for all 17 conventional Abelian point-group types and strict bounds on primitive twisted cosets for all nine cyclic types. The [two-vacuum argument](W17-MAGNETIC.md) requires a physical transport hypothesis. The [W24 rank analysis](W24-RANK-REDUCTION.md) treats the massive anomalous photon separately.

**Magnetic sources.** On the chosen W24 resolution, torus fibres alone realize nine of 27 gauge characters. A difference of exceptional planes supplies the missing generator. Each component passes the integrated tensor test. At the orbifold, the unmodified tensor class obstructs compact internal membrane networks for every nonzero character under Paper II’s hypotheses. On one balanced fibre, six signed intervals to a wall solve the formal boundary equation. The wall states and their localized anomalies remain unknown.

**Stability.** The [classical simulation](W17-ENDPOINTS.md) found spreading for selected initial configurations. The [root reduction](W17-STABILITY.md) supplies representatives for Wilson-charged classes. It does not classify all tubes or rule out other local minima. Two Wilson-charged W24 classes lack a neutral root. Physical confinement and the existence of finite-energy monopole endpoints remain open.

## Counting pairs

**F20 · Disproved here in the revised draft. External review pending.** [Proof](papers/isolated-hodge.pdf) · [TeX](papers/isolated-hodge.tex) · [Checks](verify_hodge.py) · [Verification scope](VERIFICATION.md)

The [published conjecture, p. 23](https://doi.org/10.1007/JHEP08(2024)039) counts pairs. On a very general pencil through the Fermat sextic, the complete Hodge tensor locus is finite. Removing the other exceptional points leaves one point. The variation has level three. Theorem 1 uses six disjoint planes. Their three pairwise differences have Gram matrix $42I_3$. For every positive integer $B$, some $126B^2\le L<504B^2$ has $N(L)\ge B/9$. Theorem 2 uses the rank-1,751 primitive Hodge lattice to obtain growth exponent $1749/2$ on $L=288n$.

[Baldi, Klingler and Ullmo](https://arxiv.org/abs/2107.08838v4) give algebraicity for the union of positive-period special subvarieties. The remaining special subvarieties have dimension at most 35 in the 461-dimensional parameter space. Projection away from the Fermat point lets us avoid all of them away from that point simultaneously. The argument works with analytic isolation and does not require the full Hodge locus conjecture.

**Follow-up.** A repaired question could count distinct isolated base points carrying a class of norm L. In this example that number is at most one. A second direction is to obtain an explicit pencil over a number field, which the very general choice does not provide. See the [original conditional argument](https://github.com/long-mathematics/swampland-conjectures/blob/5d9f9d7b309220220b765c381a9205823a1f6b4a/NOTES.md#counting-pairs).

## Rank-two attractors

**F17 · Counting solved here in the draft; finiteness open.** [Revised paper](papers/rank-two-attractors-v2.pdf) · [Hexagon 2612.04034](https://hexagonmath.org/2612.04034) · [Audit](RANK-TWO-AUDIT.md) · [Checks](check_rank_two.py)

The [fixed-norm theorem](https://arxiv.org/abs/2112.06995v3) bounds rank-two points one discriminant at a time. The new draft makes the bound uniform. Put $d=\lvert Q(e,f)\rvert$ for a basis of the integral charges in $H^{3,0}\oplus H^{0,3}$. Then $e\wedge f$ is an indivisible Hodge class of square $d^2$ in $\bigwedge^2H^3$, and the [rank theorem](papers/hodge-rank.pdf) counts such classes. At level at least three the number of rank-two points with $d\le X$ outside positive-dimensional strict special subvarieties is $O_\varepsilon(X^\varepsilon)$. On a curve with full symplectic monodromy this covers every rank-two point. Without the level hypothesis the same bound holds for points isolated in the rank-two locus.

**Where it stops.** The symmetric cube of the universal elliptic curve has level one, CM rank-two points with $d=3\lvert D\rvert/\gcd(3,D)$, and $X^{3/2}$ growth. Finiteness needs Galois orbits of size at least a power of $d$, with conjugates of polynomially bounded discriminant. A count by the shortest charge needs a different method, since a single rational charge gives no Hodge class in $\bigwedge^2H^3$. At CM points the [cube law](CUBE-LAW.md) supplies that method conditionally: Galois orbits of size at least $\lvert\mathrm{Pic}(\mathcal O)^3\rvert$ at fixed $d$, with the RT2 count, give $\lvert D_{\mathcal O}\rvert\ll d^\varepsilon$ and hence $d\ll S_{\min}^{1+\varepsilon}$.

## Integral charge descent

**F18 · Answered here in a draft, under an absolute Hodge hypothesis.** Submitted to Hexagon as **2612.04662**; moderation pending. [Paper](papers/charge-descent.pdf) · [Checks](check_charge_descent.py)

Suppose the projector onto the charge plane is absolute Hodge. Then every Galois conjugate is again rank two, and étale transport carries $\Gamma\otimes\mathbb Z_\ell$ onto the conjugate lattice at every prime $\ell$. It multiplies the cup product by a unit, so the charge discriminant $d$ is unchanged. For $b_3\ge4$ a primitive rank-two sublattice of a unimodular alternating lattice is determined up to isometry by $d$, so the whole integral charge lattice survives. The hypothesis is unconditional on products of singular K3 surfaces with CM elliptic curves and on their free quotients, where the projector is algebraic.

**What moves.** At a CM point the entropies are $\pi d/\sqrt{\lvert D_{\mathcal O}\rvert}$ times the norm values of an ideal class, and only the class changes. Paper II's least per-charge discriminant, which rises from 20 to 80, is this class moving with $d=20$ fixed. For F17 the conjugate-discriminant hypothesis of Corollary 9 holds with exponent one. Under the absolute Hodge conjecture, orbits have size $O_\varepsilon(d^\varepsilon)$ at level three, so finiteness is equivalent to a polynomial orbit lower bound.

## Cube law

**F18 follow-up · Proved under hypothesis (AT).** [Note](CUBE-LAW.md). Conjugation over $K$ multiplies the charge class of a CM rank-two attractor by $c(\sigma)^{-3}$ when the Hodge isomorphism with the cube of a CM elliptic curve is absolute Hodge. Steps: the discrepancy idèle of étale transport on $P$ determines the class; on $N\subset H^3(F^3)$ it is $t^{-3}$ by the main theorem of complex multiplication; (AT) transfers it to $P$. Without (AT) the argument controls nothing beyond the discrepancy homomorphism, so the earlier remark claiming the law from the Proposition 4 hypotheses alone was too strong.

## Class S diameter

**D19–D20 · Two statements with different scopes.** Fenati, Montero and Valenzuela [v2, Eqs. (4.8), (4.19)–(4.22)](https://arxiv.org/pdf/2608.28333v2#page=30) infer an O(√g) Weil–Petersson diameter for the genus-g moduli quotient without punctures. Wu [v1, Theorems 1.1 and 1.3, Proposition 8.1](https://arxiv.org/pdf/2610.19707v1#page=3) subsequently gives a lower bound of order √g log g for fixed puncture count, including zero. The ratio grows without bound, so no fixed normalization can reconcile the mathematical estimates. This comparison assumes Wu's estimates. We read the statements and final volume argument, without auditing the entire curvature proof.

**Restriction to controlled endpoints.** Let T be the systole-at-least-one subset and E a measurable subset of T. Use ambient Weil–Petersson distance on the quotient. From Wu's (1.2)–(1.3), a ball of radius R centered in T intersects T in volume at most exp(Cg + K√g R), whereas T has volume at least exp(2g log g − C′g). If E retains a fraction at least exp(−ag) of T for constant a, center at any point in E and let R decrease to its ambient diameter. This gives

$$
\operatorname{diam}_{WP}(E)\ \ge\ \frac{2\sqrt{g}\log g-(a+C+C')\sqrt{g}}{K}.
$$

Equivalently, a thick subset of ambient diameter O(√g) can occupy at most exp(−2g log g + O(g)) of thick volume. This implication also applies to each connected controlled region separately. Disconnected collections alone do not supply a physical path.

**Physical test.** It suffices to find, along a sequence N(g), one connected Einstein regime containing such an E, with the physical length element divided by √c bounded below by a genus-independent positive multiple of the Weil–Petersson length element divided by √(g−1) on all permitted paths. Its intrinsic normalized diameter then grows at least logarithmically. Endpoints alone do not bound lengths through a thin region where the metric changes. If ambient distances in a corrected full space are intended, paths exiting the controlled region also need comparison. Check which distance is physically required, the order of limits, the uniformity of the metric estimate and the absence of another light tower. This tests a uniform refined AdS prediction. The asymptotic distance conjecture D01 survives the comparison.

## Finite fibers

**F01–F02 (background also used for F03).** [Bakker, Grimm, Schnell and Tsimerman, Theorem 1.1](https://arxiv.org/pdf/2112.06995v3#page=3) consider a polarized integral variation of even weight on a nonsingular complex algebraic variety. For fixed positive integer q, integral classes fixed by the Weil operator with self-pairing q form a closed definable real-analytic locus proper with finite fibers over the base. Definability gives finitely many components and thus finitely many isolated pairs. A fixed finite norm budget permits a finite union. No effective uniform count follows just by taking this union.

**F02, 29 December.** For the Legendre curve we obtain asymptotics for both connected components and isolated self-dual pairs of positive square at most L. The [symmetric fourth power](research/f02/README.md) grows as L^(5/2), and the [whole primitive fourth cohomology of the fourth fiber power](research/f02/geometric.md) as L^11. These are research drafts awaiting independent review.

For a constant rank-three variation of type (2,2) with identity polarization on an affine line, q = 1 gives six copies of the base. Every fiber has six elements, while the total locus has infinitely many points and zero isolated points. This example tests the quantifiers in F01. Its level does not qualify for F20. For a physical application check flux quantization shifts, the sign of the pairing and any additional potential terms.

## Self-dual semialgebraicity

**F03 · Disproved here in the draft.** Earlier marked paper on [Hexagon 2612.04655v1](https://hexagonmath.org/2612.04655v1). [Paper](papers/self-dual-semialgebraicity.pdf) · [Source](papers/self-dual-semialgebraicity.tex) · [Audit](SELF-DUAL-AUDIT.md) · [Exact checks](check_self_dual.py)

A semialgebraic arc of a horizontal section in the algebraic bundle over a curve forces finite monodromy by Nash algebraicity and analytic continuation. The rank-five symmetric fourth Legendre variation has an infinite-orbit class of norm 6 self-dual on a real interval. The primitive fourth cohomology of a product of four Legendre elliptic curves has such a class of norm 2. Conversely on curves, if all non-isolated self-dual pairs have finite monodromy, their locus is a finite union of algebraic multisections and isolated points.

**Follow-up.** A separate [projection counterexample](papers/projected-flux.pdf) handles the entire primitive lattice. The quotient locus in BGST Proposition 5.3 and sharp definability in Grimm and Monnee Conjecture 2 remain distinct issues. No physical Calabi–Yau tadpole counterexample is claimed.

## Tadpole normalizations

**F04–F08.** [The original proposal](https://arxiv.org/abs/2010.10519v3) concerns generic full stabilization at large dimension. In the [non-geometric 2⁶ model, §§4.2–5](https://arxiv.org/pdf/2407.16758v2), we reproduced the published 68/20 = 3.4, above the proposed type IIB value 3/2. Our [four-term proof](TADPOLE.md) and [five-term search](FIVE-TERM.md) establish optimality through five terms in the specified basis at τ = i under the paper’s formulas. The five-term search at Q ≤ 26 found a tie at 68/20. Only Q = 20 and Q = 24 occurred, and the best rank at Q = 24 was 75. The [six-term extension](research/referee-f06.md) gives an exact six-term maximum of 19/6 and proves minimum positive charge nine for arbitrary support. The later [all-support census](research/f06/README.md) gives the sharp ratio 90/22. At the [revised cutoff of 20](research/f06/budgets.md) with the same period lattice and equations, the maximum rank is 74 at charge 20 and even the all-orders closed germ has dimension at least ten. [Higher-order obstructions](https://arxiv.org/abs/2406.03435v2) can lift a direction with zero quadratic mass. The [December construction](https://arxiv.org/abs/2612.19035v1) explicitly addresses twisted moduli and D3-branes. The [all-orders classification](research/f06/isolation.md) concerns the quartic model. In the cubic-sextic model the [charge and determinant check](research/f08/README.md) verifies one of the December examples in the stated effective theory. Its extension to a full vacuum requires the listed physical assumptions. The [original conjecture, (3.17)–(3.19)](https://arxiv.org/pdf/2204.05327v3#page=25) has a classical regime restriction. A finite ratio, even above a proposed cap, cannot exclude all linear bounds.

## Six-dimensional bounds

**L03–L05.** In [the anomaly analysis, §§3–4](https://arxiv.org/pdf/2507.20949v1), the reported non-Abelian bound is T ≤ 3003. A [matter audit](research/l04/matter.md) identifies a counting gap for isolated chains in the simple-row interpretation and a repair at that scope. [The tensor-branch argument](https://arxiv.org/abs/2411.19155v3) reaches T ≤ 193 using additional string and classification inputs. The first bound allows a model saturating it within the analyzed constraints. Simply optimizing the same necessary conditions cannot exclude that example. The [L04 proof and exact certificate](L04-ANOMALY-CERTIFICATES.md) now show that the displayed 3003 extremal embedding survives existential numerical H-string unitarity, including coverage of each gauge factor. Neutral probes exist exactly from 134 repeated blocks; a three-E8 candidate violates the budget if BPS, giving a conditional exclusion of 136 or more repetitions. Global realization and LST completion remain open. The Abelian charge problem needs its own argument.

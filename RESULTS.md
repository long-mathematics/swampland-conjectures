# Swampland conjectures — detailed results

[Project home](README.md) · [Full catalog](CATALOG.md)

**28 December 2026** · [W17 at order five and in a smooth type K compactification](research/w17/README.md) · [Reproducible checks](research/w17/verify.py)

**27 December 2026** · [Nine Hexagon submissions, revised bounds, priority review and source archives](research/hexagon-dec27.md)

Which low-energy theories can arise from quantum gravity? We track the proposed constraints and the mathematical questions they raise. **An early result is a counterexample to the isolated Hodge pair count in Grimm and Monnee’s Conjecture 1.** The distinction is between an isolated point of a moduli space and the many integral classes it can support. **A preprint counts rank-two attractors:** at most $O_\varepsilon(X^\varepsilon)$ of charge discriminant up to $X$ on every one-parameter Calabi–Yau family with full symplectic monodromy ([F17](#f17)). **Hexagon 2612.04662 shows that this discriminant survives Galois conjugation** whenever the charge plane is absolute Hodge ([F18](#f18)). **In heterotic orbifolds**, an explicit model disproves the massless-spectrum positive-cone conjecture ([W24](#w24)), and we test a fivebrane mechanism for confined monopoles ([W17](#w17)).

**25 December 2026** · [Scored catalog](CATALOG.md) · [Research notes](NOTES.md) · [Sources](SOURCES.md) · [Scoring guide](GUIDE.md) · [CSV](catalog.csv) · [Offline browser](swampland.html)

## Research results

The [25 December review](research/README.md) covers the new proofs, computational evidence and prior work. In particular, see the [product-of-rank-one charge theorem](research/heterotic.md), [tower estimates](research/towers.md), [conditional arithmetic comparisons](research/comparison.md) and [ruled-surface proof](research/vertical.md). In the repeated family with $T=11n$, an effective integral discriminant of class $-12K$ with exact order ten on each $E_8$ forces one marked fiber and [at most five blocks](research/referee-l04.md). The anomaly-only tensor bound is unchanged.


### Six-dimensional anomaly certificates

**L03 · Partial.** The [tree energy proof](research/l03/README.md) derives sharp bounds of 480 on rank and 489 on rank plus tensors in the specified classical matter model. It treats all support and external allocations together. The [extension to empty sites](research/l03/unpaired.md) replaces the extra slot assumption with a current bound at uncharged $-1$ vertices and includes the additional $SU(3)$ and $SU(6)$ choices. A second enumeration checks all 238 shapes, and [the equality reconstruction](research/l03/saturation.py) verifies the known rank-480 spectrum in an integral unimodular lattice. The [minimal cluster theorem](research/l03/clusters.md) gives a separate sharp rank bound of 296 with $T=193$ at the known example. The [joint theorem](research/l03/joint.md) preserves 480 and 489 when the two families occur on separate supports with the stated contact rules and no shared matter between families.

**L04 · Partial (exact arithmetic obstruction).** [Proof and scope](L04-ANOMALY-CERTIFICATES.md) · [Exact checks](check_l04.py) · [Catalog entry L04](#l04).

The Hamada–Loges anomaly extremizer at T=3003 has an explicit 11-dimensional integral block embedding. In this embedding a gauge-neutral primitive heterotic-type null-charge candidate exists exactly from 134 repetitions onward. Even existential numerical coverage of every simple gauge factor by a separate unitarity-compatible null probe does not improve 3003. An explicit candidate with level one on three E8 factors requires central charge 24, exceeding 20; if realized as a suitable BPS string, it excludes 136 or more repetitions of this block (conditional T<=1485 for this family only). No actual BPS realization is proved. Global BPS-cone and little-string constraints are the remaining obstacle; no general improvement to T<=193 is claimed. Independent specialist review and exhaustive priority checking remain pending.

A [matter audit](research/l04/matter.md) finds a 27-unit discrepancy in each of two frozen clusters when the simple gauge rows alone are counted in the published matter estimate. Extra reserved columns repair this for isolated chains. A general audit of the estimate remains open.

A [mixed-spectrum bound](research/l04/probe.md) adds positive integral decompositions of the null probe, adjunction and a local E8 neighbor rule to the current budget and four specified Hamada–Loges inequalities. It gives T ≤ 1939. The [certificate](research/l04/cap.py) is sharp for the resulting five aggregate inequalities. Attainability with the full probe constraints remains open.

The [local section model](research/l04/sections.md) has maximum T=193. A finite recurrence handles supports of arbitrary size, including a final lattice check on the distance between external sections. The [equality check](research/l04/sharp193.py) reconstructs the known spectrum with 12 neutral hypermultiplets at the level of its lattice and anomaly counts.

The [mixed-attachment proof](research/l04/attachments.md) keeps 193 sharp for the specified cluster and current rules even with arbitrary-multiplicity sites, split clusters and the extra frozen configurations. The unspecialized vertical inequality is sharp at 1237/45 anomaly units per independent direction. An optional check verifies the vertical inputs on all 12,762 published supports.

An [exact matter identity](research/l04/branching.md) corrects a further 28-unit discrepancy at symplectic junctions. The [extension to orthogonal and symplectic factors](research/l04/junctions.md) retains 193 under the stated incidence and slot rules and gives 179 if a three-way junction occurs. The [classical enhancement theorem](research/l04/classical.md) allows arbitrary multiplicities of the specified defining bifundamentals and unitary factors in the same components.

The [negative-square theorem](research/l04/negative.md) proves the conditional sharp tensor bound of 193 across the stated simple matter table, including spinors and all 27 possible product blocks with three or more factors. It derives the matter estimate directly under explicit null-string, current and incidence tests.

In the separate [ruled-surface problem](research/l04/README.md) with exact order ten on all selected E8 curves, the sharp maximum is two blocks. A [Weierstrass equation](research/l04/example.md) attains T=22 with the stated marked intersection data. Its vertical graph is already catalogued by Hamada, Jeon and Kim.

### Dwork sextic exceptional fibres and attractor projectors

**F23 · Partial (external comparison input; internal deductions).** [Zheng v1](https://hexagonmath.org/2612.04681v1) · [Proof and audit](DWORK-AUDIT.md) · [Independent arithmetic enumerations](check_dwork.py). Generic surface comparisons in §§24.2–24.6, if verified, give a supported projector whose specialization implies algebraicity of all rational Hodge classes in the rank-2600 noninvariant primitive summand at **every** smooth Dwork sextic. The remaining rank-five invariant part has at most one rational Hodge line, not settled at arbitrary exceptional fibres. Fermat itself was known. No full proof certification of the external preprint.

**F23 and F24 · Four smooth candidates in a rational range.** [Arithmetic restrictions](research/f23/README.md) · [Local proof at all residue primes](research/f23/pole.md) · [Frobenius sieve and audit](research/f23/frobenius.md)

Under the comparison hypotheses, nonscalar Hodge endomorphisms of the invariant Dwork summand require the monomial coefficient $ds$ to be an algebraic integer. This applies to rank-two attractors in the quintic pencil and all shifted primitive Hodge fluxes on the sextic. For rational $a=(6s)^6$ of absolute value at most $10^{36}$, the only smooth sextic candidates with an invariant Hodge line are $0,-262144,1000000,-23887872000$. Exclusion of nonzero invariant primitive **algebraic** classes elsewhere in this range uses no new comparison conjecture. With the generic surface comparison and transport inputs the fourfold Hodge conjecture follows throughout this range except possibly at the three non-Fermat candidates. Independent audit is pending.

**F23 · A geometric obstruction without a height or charge bound.** On every smooth nonzero complex Dwork sextic, a surface with nonzero invariant primitive projection must dominate all ten bases given by the sum and product of a coordinate triple on the quotient. The [Chow group calculation](research/f23/triples.md) rules out even the split degree-five isogeny construction. [Finite checks](research/f23/triples.py) accompany the argument. The [ninety K3 fibrations](research/f23/blocksums.md) give further dominance conditions and require a prescribed Jacobian quotient on each normalized image curve. In particular every two quotient coordinates must be algebraically independent. The [splitting and monomial argument](research/f23/monomial.md) excludes every translate of a one-dimensional subtorus in the indicated three coordinates at fixed generic triple sum. [Exact counts and ranks](research/f23/blocksums.py) cover the finite checks. Constructing such a surface with nonzero projection and independent review remain open.

**Dwork sextic at charge at most $435/4$.** [Result and checks](research/f23/charge.md) · [Cusp proof](research/f23/cusp.md) · [Period bounds](research/f23/periods.md) · [Mixed cases](research/f23/blocks.md)

Across the smooth complex pencil, at most three values of $a=(6s)^6$ support shifted primitive Hodge flux in budget, including mixtures. By the [mixed period cover](research/f23/mixed.md) they are real and restricted to zero and at most one within $10^{-38}$ of each of $1000000,-23887872000$. Under all-prime transport or for algebraic invariant projections, the centres themselves are the only possibilities. The [character and cost test](research/f23/lifts.md) leaves two possible projection multipliers per nonzero case. Neither case is established to exist. For [purely invariant flux](research/f23/global.md) exactly $\pm F$ at Fermat work. Independent review is pending.

**F04 and F05 · Exact integral splitting.** The [paired coset calculation](research/f24/lattice.md) gives Smith factors $3,144,1296,1296,1296$. Every shifted primitive flux has nonzero invariant projection. On its own, invariant Hodge flux gives Hessian rank 141 at Fermat and 306 elsewhere on the smooth pencil. Mixed stabilization is open.

**F21 and F24 · Global Dwork counts.** At most $O_\varepsilon(T^\varepsilon)$ parameters carry a shifted primitive Hodge flux of charge at most $T$, including mixtures, by the [half-integral pairing and period-domain calculation](research/f24/README.md). [Marked counts](research/f24/counts.md) grow as $\sqrt T$ for invariant flux and as $T^{1751/2}$ for all shifted Hodge fluxes cumulatively. For every sufficiently large charge $T\in\mathbb Z+3/4$ the exact count has order $T^{1749/2}$. [Finite checks](research/f24/check.py) cover the lattice and local witnesses. Under [Goel’s finiteness assertion](https://hexagonmath.org/2612.05291v3), only finitely many parameters can occur at any charge. Independent review is pending.

**F17 and F18.** Under the comparison hypothesis the exterior-square source reduces algebraicity of the rank-two projector to the Hodge conjecture on an auxiliary fourfold. The separate [F18 argument](research/f18/README.md) gives conditional charge descent directly.


### Heterotic positive-cone conjecture: one-sided anomalous charges

**W24 · Disproved here (published preprint; perturbative-spectrum formulation).** [Hexagon 2612.04725v2](https://hexagonmath.org/2612.04725v2). [Submitted source archive](papers/heterotic-positive-cone-source.zip) · [Manuscript](papers/heterotic-positive-cone.pdf) · [TeX](papers/heterotic-positive-cone.tex) · [Technical and priority audit](W24-AUDIT.md) · [Exact checks](check_w24.py) · [Independent algorithm](audit_w24_independent.py) · [Monoid certificate](check_w24_monoid.py) · [Catalog entry W24](#w24)

An explicit modular-invariant heterotic $E_8\times E_8$ $T^6/\mathbb{Z}_3$ model with two order-three Wilson lines has gauge algebra $\mathfrak{su}(2)^6\oplus\mathfrak{u}(1)^{10}$. The anomalous generator $Y=(1^{16})$ has 144 positively charged matter weights of charge 2 and no negative matter charges. The **entire** non-Abelian-singlet holomorphic charge monoid is $M=L_0+\mathbb Z_{\geq0} b\cong\mathbb Z^9\oplus\mathbb Z_{\geq0}$, where $Q(b)=4$. Its pure anomalous vectors form $\mathbb Z_{\geq0}(Y/2)$, with minimum positive pure charge 8 (a six-field witness). The real positive cone is the full half-space $Q\geq0$. This contradicts [Aldazabal–Ibáñez §2](https://arxiv.org/abs/1804.07322v1) and obstructs leading massless-scalar FI cancellation. Two distinct exact spectrum algorithms and an integral lattice certificate verify these results.

**Anomaly-free follow-up (class theorem, general conjecture open).** Projection along the anomalous direction gives a lattice whenever every matter species admits a nonconstant homogeneous invariant using only its own copies and the projected trace vanishes. This applies to self-dual matter with at least two copies per species and to standard symmetric factorizable $\mathbb Z_3$ shift orbifolds with at most two independent Wilson lines and non-Abelian algebra a product of $\mathfrak{su}(2)$ factors (without extra discrete projections). An anomaly-free field-theory example $SU(5)\times U(1)$ with $\mathbf{10}_1+\overline{\mathbf5}_{-3}+\mathbf1_5$ shows that anomaly cancellation alone is insufficient. No heterotic realization of that obstruction is established.

**Anomalous U(1) and rank reduction:** [W24-RANK-REDUCTION.md](W24-RANK-REDUCTION.md) treats the leading orbifold projection. The separate smooth resolution and the strengthened orbifold spectral bound are developed in the follow-up **Crepant resolution and gauge rank reduction of a heterotic positive-cone counterexample** (Hexagon **2612.05677**, received 21 December 2026 at 22:52 UTC; processing/moderation pending at receipt; [PDF](papers/w24-resolution.pdf) · [TeX](papers/w24-resolution.tex) · [source](papers/w24-resolution-source.zip) · [submitted ZIP](papers/w24-resolution-hexagon.zip) · [audit](W24-FOLLOWUP-AUDIT.md)). The smooth bundle has rank-nine exceptional flux, integral Bianchi equality, zero classical slopes, and a nonzero universal Green–Schwarz coefficient 24 on the remaining Abelian kernel. The combined leading axion mass matrix has rank ten, with only the six non-Abelian Cartan directions in its kernel. An independent smooth Dirac-index trace is $18Y$. Separately, the rank-15 orbifold projected lattice has index 81 in the projected ambient lattice and a strict tree-level spectral margin, including small charges. Neither is a stabilized vacuum claim.

**WGC and vacuum scope:** The paper constructs a rank-nine perturbative massive charge tower in the nonanomalous directions and derives the leading dilaton runaway $V\propto s^{-3}$. Neither the massless holomorphic monoid nor this leading runaway disproves a physical WGC, or establishes an all-loop spacetime vacuum result. [Exploratory residue scan](scan_w24_followup.py) found one same-sign candidate among 2,500 samples, not yet certified inequivalent.

**Audit:** Three exact scripts and recorded outputs, seven-page corrected manuscript, 13 bibliography entries checked; targeted priority search found no earlier equivalent obstruction but is not exhaustive. CC BY 4.0; primarily AI-generated; human understanding: no parts. External specialist review remains desirable. Publication as a preprint is not peer review. The follow-up has passed an internal mathematical and two-algorithm exact audit; external specialist review remains pending.

### Confined monopoles and lattice WGC failure

**W17 · Partial (electric theorem and magnetic tests).** [Paper II draft](papers/heterotic-fivebranes.pdf) · [Audit](W17-II-AUDIT.md) · [All W17 notes](#w17-notes) · [Catalog entry W17](#w17)

[Etheredge et al.](https://arxiv.org/abs/2502.14951) and [Reece–Rudelius](https://arxiv.org/abs/2603.04494) propose that failures of the lattice weak gravity conjecture come with fractionally charged monopoles confined by flux tubes, and that superextremal particles fill the dual of the confined-monopole lattice. We test this in heterotic orbifolds.

**Order-five string island, 28 December.** In the [six-dimensional calculation](research/w17/README.md), the perturbative lattice $E$ has index five. Assuming the [right rotation](research/w17/symmetry.md) preserves the physical characters, their common kernel lies in $E$ precisely when the generated group is infinite or has order divisible by five. The [electric calculation](research/w17/electric.md) explains how 256 polarizations can escape a spin test. A finite-coupling particle bound remains open.

An [unfluxed D6 orbit](research/w17/rr-link.md) supplies the required current in a specified equivariant charge theory. The [one-ended initial data](research/w17/handle.md) and [smooth cap](research/w17/regularization.md) give classical geometries in a prescribed relative flux sector. The microscopic junction and its admissible magnetic readings are unresolved. In a separate [five-dimensional type K example](research/w17/type-k.md), opposite half fluxes coexist with a preparation-dependent meridian phase. [Assumptions and checks](research/w17/README.md)

**Free strings at order seven, 27 December.** The earlier one-string gap at $2r$ disappears when two massless gauge bosons are allowed. The [free threshold calculation](papers/w17-thresholds.pdf) gives a different charge $X=(2,2,0,1,0,0)$ at an abelian point. In units $\mu^2=7\alpha'M^2/4$, the squared minimum total mass is $3-2\sqrt{5}/5>2$, even allowing any number of free strings. The one-string minimum is $7$ in the same units. At a separate unmixed enhancement, 49 winding-two charges and a winding-28 charge fail the free test at every dimensionless covering radius $\lambda\ge12$. Their perpendicular projections cover all 50 isotropic lines over $\mathbb F_7$.

**Magnetic test at a different vacuum.** At the mixed point with an order-five symmetry, a physical character $(n+\nu k)/7$ and its symmetry images suffice for the one-string inclusion when $\nu\not\equiv\pm1\pmod7$, assuming a finite character group and the stated symmetry action. The [audit](W17-THRESHOLDS-AUDIT.md) separates this calculation from the free thresholds. The interacting spectrum and the charges carried by actual junctions must be determined in the same vacuum.

**Order-five and order-seven CHL models, 27 December.** Under the one-string tree-level comparison with all charges fixed, twice a diagonal gauge root has minimum mass parameter $1$ against a bound $4/p$. Every central quotient retains that site. The [electric note](papers/w17-chl.pdf) proves minimum indices $p^3$ and, with root reflection imposed, $p^4$. Varying spectator charges can remove the obstruction. The order-five deformation in §8 retains a gap even for that weaker test.

**Order-seven magnetic interaction.** In a [prescribed-source model](papers/w17-chl-interaction.pdf), a bound on nonabelian screening gives six relative-position minima at large period. At least one pair shifts from the seventh-root phases. Section 8 tests the resulting charges assuming a separate circle defect. Actual finite-energy endpoints, tension, lifetime and the connection between dual regimes remain open. [Audit, priority and checks](W17-CHL-AUDIT.md).

**Boundary action and capped fivebranes.** The [new calculation](papers/w17-chl-caps.pdf) matches the signed scalar coupling at an $A_1$ point and minimizes the classical energy for a prescribed planar pair of endpoints. The energy including source work is finite for each compact loop, but grows in magnitude like length times log length. Two single-sphere sweeps give a second construction. A local gauge enhancement permits smooth trials of finite end excess. A stationary microscopic endpoint and a physical string tension remain open. [Independent audit and checks](W17-CHL-CAPS-AUDIT.md).

**Paper I: Sublattice Weak Gravity Bounds in Abelian Heterotic Orbifolds.** [Hexagon 2612.05687](https://hexagonmath.org/2612.05687) · [PDF](papers/heterotic-sublattice-v2.pdf) · [TeX](papers/heterotic-sublattice-v2.tex) · [Source ZIP](papers/heterotic-sublattice-v2-source.zip) · [Revision record](research/hexagon-bibliographies.md) · [Proof and priority audit](W17-PAPER-AUDIT.md). The explicit character-distance theorem bounds the Wilson-neutral lattice in all 17 point-group types; the exceptional order-36 root has a short Narain-orbit construction. Every primitive twisted coset of all nine cyclic types is strictly populated, including small charges. For prime orders 3 and 7 an enlarged lattice has index p^(2r) under the stated modular congruences. Internal publication-level audit passed, external specialist review pending.

**Paper II · Wrapped Fivebranes and Local Anomaly Matching in Heterotic Orbifolds.** [PDF](papers/heterotic-fivebranes.pdf) · [TeX](papers/heterotic-fivebranes.tex) · [Audit and limitations](W17-II-AUDIT.md). On the chosen W24 resolution, balanced torus fibres realize nine of 27 gauge characters. Two exceptional planes with opposite orientations supply a third generator. Each wrapped component passes the integrated tensor test. At the orbifold, an ordinary compact membrane network with no wall ends cannot cancel the unmodified ambient tensor class for any nonzero character. The physical tensor equation and wall spectrum remain open.

**Where it stands.** The perturbative electric bound holds at tree level in the stated class. A [new static obstruction](papers/w17-capacity.pdf) excludes a class of smooth tubes even with nonflat internal fields. The [core tests](W17-CORES.md) give finite Yang–Mills energy trial junctions on prescribed cones and an [exterior obstruction](W17-EXCISION.md) for separated positive fivebrane tails. A [smooth relative of the RR model](papers/w17-torsion-fivebranes.pdf) has long-lived confined monopoles at the semiclassical level. In M-theory at large volume a [flat three-form in a torsion class](papers/w17-torsion-flux.pdf) always gives them when it gives fractional charges. At the orbifold points the microscopic tension and dynamical endpoints remain open.

| Result | Status |
| --- | --- |
| Tree-level mass bound on the Wilson-line-neutral lattice for all 17 conventional Abelian point groups, strict at every nonzero site for six of them ([note](W17-ABELIAN.md)) | Proved, reading the bound as extremality via Heidenreich–Reece–Rudelius (HRR) |
| W24 at rank 15, after the anomalous $U(1)$ becomes massive: every nonzero site of the projected uniform lattice is strictly superextremal ([note](W24-RANK-REDUCTION.md)) | Proved at tree level, given HRR |
| Explicit charges violate the lattice WGC at large radius: $t>(4+2\sqrt3)/3$ in the Reece–Rudelius $T^4/\mathbb Z_3$ model and $t>(5+\sqrt{21})/3$ in W24, at zero $B$-field ([note](W17-STABILITY.md)) | Proved, given HRR |
| Smooth Cartan fields can model a monopole exterior with compensating flux of arbitrarily low tension ([note](W17-ENDPOINTS.md)) | Classical massless gauge sector only |
| Each Wilson-charged class in the two examples has a root representative admitting a four-dimensional $SU(2)$ truncation ([note](W17-STABILITY.md)) | Two W24 classes lack a $Y$-neutral root |
| Selected compact initial configurations spread in the simulation | Numerical, classical |
| A small gauge instanton can concentrate on a fibre with bounded classical action | Explicit trial family in Paper II |

**Magnetic charge and stationary fields, 27 December.** The [worldsheet test](W17-WORLDSHEET.md) on a [free lens collar](W17-LENS-BOUND.md) detects a flat compensator and gives cutoff estimates even for moving support. There are separate tests for [compensation on the second wall](W17-SECOND-WALL.md), [absolute magnetic charge](W17-WILSON-MEASUREMENT.md) and [toroidal monodromy](W17-NARAIN-JUMP.md).

For the [exterior measurement](W17-APERTURE.md) at width comparable to $r^\gamma$, smooth trial fields with zero absolute charge can have bounded cost for $1/2<\gamma<1$. The square-root width costs a logarithm. Imposing ordinary source-free Yang–Mills on the fixed product changes the result. For a persistent signal at uniformly sublinear width the [small-field theorem](W17-STATIONARY-RETURN.md) forces at least linear gauge cost. [Without global smallness](W17-EMPTY-ANNULUS.md) the cost still diverges under the vacuum and anomaly hypotheses.

The [singular fixed-plane extension](W17-FIXED-STRESS.md) gives a linear bound for a genuinely nonremovable strand under a specified stress balance and computes a local charge-one interface force. Neither the physical defect stress nor the existence and stability of the endpoints follows. [Audit, hypotheses and prior work](W17-LENS-AUDIT.md) · [Lattice checks](check_w17_jump.py) · [Analytic checks](check_w17_lens.py).

**Changing the lift and ending the flux, 27 December.** The [outgoing wall bundle](W17-CHANGE-OF-LIFT.md) transfers the unit class to a relative lift defect. An isolated event changing the seven-plane trace has infinite bare quadratic action. The [wall trace estimate](W17-WALL-CAPACITY.md) has a sharp logarithmic threshold. A [stationary gauge cone](W17-WALL-CONE.md) has finite local gauge cost and divergent uncanceled Bianchi energy.

At a [wrapped endpoint](W17-CAPPED-EXIT.md), the first gauge period on each small normal four-sphere is nonzero modulo three and the unshifted second period vanishes modulo three. A compensating term is required. [Integral exits of uniformly bounded width](W17-ENDPOINT-SUPPORT.md) imply a linear energy lower bound under a kinetic comparison. A [widening differential source](W17-DIFFERENTIAL-EXIT.md) evades the width hypothesis with the full exterior Wilson class. With the source freely prescribed, a convex cost quadratic at low density and linear at high density permits bounded pair energy including singular caps. No single power does so if the exterior source keeps its measured disk flux. The microscopic source, tensor state and stability remain open. [Audit and prior work](W17-CHANGE-AUDIT.md) · [Checks](check_w17_lift.py).

**Nonlinear response and the cost of retaining the unit charge, 27 December.** The [magnetic slab minimization](W17-TRANSFER-ENERGY.md) allows angular dependence and noncommuting colour fields. With the point transition retained and a full quadratic wall cost of strength $\lambda$, the minimum in magnetic units is $1/\epsilon-\lambda^{-1}\log(\lambda/\epsilon)+O(1)$. A local wall power $p>2$ gives a finite renormalized minimum and a scalar nonlinear boundary equation. The finite part changes sign once with the coupling. On [jointly lifted unit flux](W17-PAULI-RESPONSE.md), the free tensor-branch matter has a $1/(r^4\log(r/R_*))$ tail with a computable length. [Conformal descent](W17-NONLINEAR-RESPONSE.md) predicts a leading cubic response under separate hypotheses. At unit strength the entire predicted constant coefficient of $r^{-4}$ comes from the wall Green–Schwarz term. The [intrinsic tensor calculation](W17-TENSOR-INDEX.md) gives phase one for the shifted vacuum in the invariant-index extension. The physical fixed-set state and the energy of removing the point transition are undetermined. [Scope and audit](W17-TRANSFER-AUDIT.md) · [Checks](check_w17_microscopic.py).

**Supersymmetry and wall contact, 27 December.** A [local kinetic matrix](W17-SUSY-COMPLETION.md) cancels the leading magnetic cutoff coefficient under a specified matching condition. The [candidate parent wall](W17-BOUNDARY-WARD.md) gives $\tau=162$ and a supersymmetric current response whose auxiliary derivative survives on BPS sources. In the [nonlinear slab with a positive quadratic wall response](W17-SCREENED-SLAB.md), the magnetic density on the Wilson wall remains bounded and the regular image term changes to $+P/(4\ell)$. The limiting field still carries $2\pi P$ on a small hemisphere. The prescribed defect has reached the wall without being absorbed. The [fivebrane link calculation](W17-TENSOR-LINK.md) detects a possible mixed tensor shift by one lens product under a spin-bordism hypothesis and excludes a particular extra stabilizer lift. The singular tensor state, full nonlinear coupling and conversion energy remain open. [Audit and sources](W17-SUSY-AUDIT.md) · [Checks](check_w17_susy.py).

**Minimized incoming interaction, 26 December.** The [bulk variational problem](W17-MINIMUM.md) has an exact convex formulation of its infimum for reflected pairs. At fixed smooth profiles and weak coupling the product energy falls by $\tfrac12 b^3\|J\|_2^2+O(b^4)$ on full magnetic minimization in the warped ansatz. Shrinking the two neutralizing profiles first drives the infimum to zero and forces unbounded curvature. With specified endpoint matching the [split seven-plane calculation](W17-PLANE-ENERGY.md) gives an orientation-dependent linear wall term. At the next order, [localization in all four transverse directions](W17-LOCAL-RESPONSE.md) produces a magnetic response proportional to the inverse smearing volume, with a nonzero pair-minus-isolated contribution. This tests the iteration of the leading action. A fully matched microscopic energy and a physical verdict on W17 remain open. [Audit and literature](W17-MINIMUM-AUDIT.md) · [Checks](check_w17_minimum.py).

**Gravitating fivebrane conversion, 26 December.** In the leading interval theory, [time-symmetric constraints and wall stress](W17-BACKREACTION.md) give a [conversion path](W17-CONVERSION.md) with matching point limits and strictly decreasing energy on the outgoing gauge branch in a fixed finite range at weak coupling. A full interval calculation gives a negative quadratic size term that the pure zero mode misses. For matched parallel sources its sign depends on [the compensator](W17-COMPENSATOR.md) and on [the external and internal moments](W17-CORE-MOMENTS.md). A fractional loss of internal second moment above $0.323511\ldots$ at equal scales, with fixed external spread, reverses the large-box quadratic sign in that test. This is a model threshold. A [charge-preserving variation](W17-FLUX-RELAXATION.md) proves that the incoming product energy is not minimized. The true defect Hamiltonian and the transition between relaxed states are undetermined. [Audit](W17-CONVERSION-AUDIT.md) · [Checks](check_w17_conversion.py).

**Ten-dimensional Wilson wall, 26 December.** One [equivariant connection](W17-WALL-SPREADING.md) gives the six RR traces at once. Its Yang–Mills energy decreases strictly from two wrapped units to zero. The [real three-form calculation](W17-WALL-SOURCES.md) gives bare descent, an exact free-space reference difference and a sensitivity test for an opposite source. [Open caps](W17-WALL-CAP.md) allow bounded gauge and three-form energy as separation grows with a widening return region. A [global flag inequality](W17-WALL-FLAG.md) excludes a smooth zero of the ideal holomorphic moment equation under the framed minuscule hypotheses. The charged path uses a regulated energy. The existence of a physical core, its conversion energy and other trapped branches remain open. [Audit and priority](W17-SPREADING-AUDIT.md) · [Checks](check_w17_wall_spreading.py).

**String-scale and singular cores, 26 December.** In the [order-three cone test](W17-CORES.md) the required individual phases fail cyclic level matching, while differences of passing phases realize the target group algebraically. For the specified through-going cone, only the zero class in W24 and one order-three line in RR allow smooth equivariant gauge caps. A separate singular construction has finite quadratic gauge energy and zero gauge Pontryagin density for each Wilson-charged root profile. Its fourth curvature power is nonintegrable and the explicit connection fails the source-free stationarity test. The [exterior flux estimate](W17-EXCISION.md) also excludes separated fivebrane and antifivebrane tails with positive Einstein-lapse flux under explicit matching, scale and error bounds. [Audit and prior work](W17-CORES-AUDIT.md).

**Static flux tubes, 26 December.** The [capacity estimate](papers/w17-capacity.pdf) keeps the torsionful curvature term in the retained heterotic equations. On a smooth torus cover with bounded metric distortion, lapse and dilaton and the stated smallness bounds, an entire static straight tube must be flat. For a long static segment, a persistent gauge character costs at least $cL$ in the middle at fixed width $w$, while a positive field integral there is bounded by $O(L/\log(L/w))$. The endpoint cores may be excised. This does not exclude string-scale or singular carriers, different realizations of the phase, or time-dependent confinement. [Source](papers/w17-capacity.tex) · [Audit, limits and priority](W17-CAPACITY-AUDIT.md)

**Sharp indices, 26 December.** For the original gauge Cartan, the [minimum-index calculation](W17-INDICES.md) gives worst-case indices 3 in RR and 9 in W24 when the electric sublattice may depend on the modulus. A single marked sublattice across all moduli requires 9 and 81 respectively. This includes metrics mixing the planes. The radius test in RR identifies precisely which of the four lines pass. The calculation constrains candidate magnetic charges under the tree-level prescription. [Audit and prior work](W17-INDICES-AUDIT.md).

**Six wall insertions, 26 December.** The [two-wall calculation](W17-WALL.md) on one balanced W24 fibre gives a unique minimum with common positive orientation, three segments on each wall. Every active covering sector has the same nonzero order-three anomaly under the unshifted source condition. The equivariant Green–Schwarz square supplies the inverse pure class in a relative calculation. Mixed probes require the full-string response in the split assignment. Four of 64 minimal signed choices per plane pass the diagonal mixed test. [Independent calculations, prior work and limits](W17-WALL-AUDIT.md).

**Open.** Determine the physical differential C-field and localized inflow, including the realization of the full-string term and the singular wall sectors. Prove or exclude a finite-tension, stable tube with a physical monopole endpoint and identify its charge in both frames. All checks are internal.

**Long-lived tubes, 26 December.** In a [smooth five-dimensional quotient](papers/w17-torsion-fivebranes.pdf) built from the RR gauge data, the charges that fail at large volume are strings wound on a torsion cycle. Their tube is a fivebrane and an antifivebrane pinned at different fixed points of one torus. With a suitable circle holonomy the instanton size mode is gapped on both walls, and no smooth $E_8$ field has the energy of one brane. Given the standard theory of one fivebrane, the pair is a classical local minimum with finite-energy endpoints and an exponentially long life at large volume. The tension is $2\alpha'/(\sqrt3R^2)$ in Planck units. A lattice test agrees on the two larger tori and is inconclusive on the smallest. W24 has massless size modes on both walls, so the same argument gives no trap there. [Audit, limits and prior work](W17-TORSION-AUDIT.md).

**Test of the fivebrane step.** The gap condition has a second derivation from M-theory on K3 that does not use the fivebrane theory. A numerical solution of the dual vacuum equations at the $E_8$ point agrees. The test corrected one statement. A single wrapped brane does have extra vacua at each wall, but they are compact. [Audit](W17-DUAL-AUDIT.md).

**Torsion flux in M-theory.** On a closed Ricci-flat seven-manifold with a flat three-form of odd torsion class, M5-branes carry fractional electric charge exactly when other M5-branes are confined, and the two lattices are dual. At large volume the lattice conjecture fails at the fractional charges. The tubes are M2-branes on shortest torsion one-cycles, with a computed decay exponent. [Note](papers/w17-torsion-flux.pdf). One example is flat with sixteen supercharges. Another is the strong-coupling dual of the heterotic model above on one more circle. No size mode exists there.

<a name="w17-notes"></a>**Notes, in order.** Later notes correct earlier ones.

1. [Original $\mathbb Z_3$ spectral theorem](W17-HETEROTIC.md) · [checks](check_w17.py)
2. [Abelian point groups](W17-ABELIAN.md) and [two-vacuum magnetic reduction](W17-MAGNETIC.md) · [checks](check_w17_extensions.py)
3. [Bianchi obstruction and proposed flux tubes](W17-FLUX-TUBES.md), whose Corollary 4 is not established, and [W24 at rank 15](W24-RANK-REDUCTION.md) · [checks](check_w17_w24_physical.py)
4. [Equivariant sources and the W24 resolution](W17-SINGULARITY.md) · [checks](check_w17_resolution.py)
5. [Fivebrane inflow and the cap obstruction](W17-INFLOW.md) · [checks](check_w17_inflow.py), [independent audit](audit_w17_inflow.py)
6. [Smooth endpoints and tube instability](W17-ENDPOINTS.md) · [checks](check_w17_endpoints.py), [simulation](w17_tube_lattice.c), [output](w17-tube-output.txt)
7. [Stability and the strong form](W17-STABILITY.md) · [checks](check_w17_stability.py)
8. [Local differential data and analytic virial test](W17-PHYSICAL-NEXT.md): the flat torsion class on a five-dimensional lens-space link determines its flat character uniquely; fractional ALE instanton charge alone cannot exclude a mobile integer-charge fivebrane. Classical stationary tubes on the flat-internal branch have vanishing external curvature. The full microscopic problem remains open.
9. [Paper II](papers/heterotic-fivebranes.pdf) · [Proof audit](W17-II-AUDIT.md) · [Direct checks](check_w17_ii.py) · [Independent calculation](audit_w17_ii.py)
10. [Six wall insertions](W17-WALL.md) · [Audit](W17-WALL-AUDIT.md) · [Direct checks](check_w17_wall.py) · [Independent calculation](audit_w17_wall.py)
11. [Sharp indices and the RR radius test](W17-INDICES.md) · [Audit](W17-INDICES-AUDIT.md) · [Finite checks](check_w17_indices.py) · [Direct spectrum search](audit_w17_indices.py)
12. [Static capacity obstruction](papers/w17-capacity.pdf) · [TeX](papers/w17-capacity.tex) · [Audit](W17-CAPACITY-AUDIT.md) · [Local tests](check_w17_capacity.py) · [Symbolic checks](audit_w17_capacity.py)
13. [Order-three cones and monopole junctions](W17-CORES.md) · [Excision and fivebrane flux](W17-EXCISION.md) · [Audit](W17-CORES-AUDIT.md) · [Direct checks](check_w17_cores.py) · [Independent checks](audit_w17_cores.py)
14. [Codimension-two tension and torus-invariant tubes](papers/w17-capacity.pdf), §5 of the capacity note · [Lattice and sign checks](check_w17_codimension_two.py) · [Symbolic checks](check_w17_warped.py)
15. [Long-lived confined monopoles](papers/w17-torsion-fivebranes.pdf) · [TeX](papers/w17-torsion-fivebranes.tex) · [Audit](W17-TORSION-AUDIT.md) · [Checks](check_w17_torsion.py) · [Independent audit](audit_w17_torsion.py) · [Lattice code](w17_twisted_tube.c) · [Output](w17-twisted-tube-output.txt)
16. [Torsion flux in M-theory](papers/w17-torsion-flux.pdf) and the test of the fivebrane step · [TeX](papers/w17-torsion-flux.tex) · [Audit](W17-DUAL-AUDIT.md) · [Exact checks](check_w17_dual.py) · [Numerical test](audit_w17_dual.py) · [Output](w17-e8-vacua-output.txt)
17. [CHL electric test](papers/w17-chl.pdf) · [TeX](papers/w17-chl.tex) · [Magnetic interaction](papers/w17-chl-interaction.pdf) · [TeX](papers/w17-chl-interaction.tex) · [Audit](W17-CHL-AUDIT.md) · [K3 enumeration](check_w17_chl.py) · [Independent checks](audit_w17_chl.py)
18. [CHL boundary action and capped fivebranes](papers/w17-chl-caps.pdf) · [TeX](papers/w17-chl-caps.tex) · [Audit](W17-CHL-CAPS-AUDIT.md) · [K3 and slope checks](check_w17_chl_caps.py) · [Field and energy checks](audit_w17_chl_caps.py)
19. [Free string thresholds and magnetic characters](papers/w17-thresholds.pdf) · [TeX](papers/w17-thresholds.tex) · [Source ZIP](papers/w17-thresholds-source.zip) · [Audit](W17-THRESHOLDS-AUDIT.md) · [Exact checks](check_w17_thresholds.py) · [Independent winding calculation](audit_w17_thresholds.py)

### Discrete symmetries and gauge couplings

**S12 · Disproved here (draft).** [PDF](papers/discrete-coupling.pdf) · [TeX](papers/discrete-coupling.tex) · [Audit](research/s12/README.md) · [Checks](research/s12/verify_s12.py) · [Catalog entry S12](#s12)

[Buratti et al.](https://arxiv.org/abs/2003.09740v2) propose that with a discrete $\mathbb Z_k$ gauge symmetry the coupling of a $U(1)$ gauge symmetry scales as $g\sim k^{-\alpha}$ with $\alpha>0$. Their test in $AdS_5\times S^5/\mathbb Z_k$ uses isometries. With an O7-plane and four D7-branes the $\mathbb Z_k$ charge of wrapped D3-branes survives, and the seven-brane gauge fields have $1/g^2=N/(2\pi^2L)$ for every $k$. In Planck units $g^2M_5=(2\pi^2)^{2/3}(k/N)^{1/3}$, which grows with $k$ at fixed $N$. The normalization agrees with the dual quiver, where each flavour sees one gauge node.

The supergravity derivation holds for $k\ll(g_sN)^{1/3}$. Inside this window a bound $g\le Ck^{-\alpha}$ with $C$ independent of $N$ is not excluded. A version for at least one $U(1)$ in each theory is not affected. External review is pending.

### Towers and the scalar weak gravity conjecture

**D05 · Partial (submitted).** [PDF](papers/tower-scalar.pdf) · [TeX](papers/tower-scalar.tex) · [Audit](research/d05/README.md) · [Checks](research/d05/verify_d05.py) · [Catalog entry D05](#d05)

[Etheredge](https://arxiv.org/abs/2308.01331v1) proposes that at every point of moduli space the closed convex hull of the vectors $-\nabla\log m$ of all towers contains the ball of radius $1/\sqrt{d-2}$. For M-theory on any Calabi–Yau threefold this holds in the vector multiplet directions, with towers of M2-branes on holomorphic curves. If no tower has slope above $s$ in the direction $v$, then $D=v+st$ is pseudo-effective and $t\cdot D\cdot E\ge0$ for all effective $E$. Taking $E=D$ gives $s^2\ge|v|^2/3$. The radius $1/\sqrt3$ is attained at every point of the Kähler cone of a K3 or abelian fibration. The note also proves, within one Kähler cone, that two emergent string boundaries always bound a decompactification face, and it treats strings in six dimensions.

Hypermultiplet directions and quantum BPS indices are not covered. The statement is pointwise and does not follow one tower along a geodesic. Other compactifications remain open. External review is pending in [issue #45](https://github.com/long-mathematics/swampland-conjectures/issues/45).

### Particles, strings and distance

**D08 · Partial (draft).** [PDF](papers/brane-distance.pdf) · [TeX](papers/brane-distance.tex) · [Ray audit](research/d08/theorem-9-audit.md) · [Checks](research/d08/README.md) · [Catalog entry D08](#d08)

[Etheredge, Heidenreich and Rudelius](https://arxiv.org/abs/2407.20316) ask for a particle tower or fundamental brane. For two points at distance $\Delta$ on the fixed-volume Kähler slice, let $A,B$ be the supremal logarithmic decreases of volumes over D05 tower classes and prime divisors. Theorem 2 gives $A\ge\Delta/\sqrt3$ and $AB\ge2\Delta^2/3$. The resulting constant $\sqrt{2/3}$ for the maximum is optimal on the bicubic.

Theorem 9 applies to geodesics that minimize between every two sufficiently late points and stay in one rational polyhedral nef cone on a tail. It gives a fixed product $q$ with $A_q(s)=\beta s+a_0+O(e^{-cs})$ and $\beta\ge1/\sqrt3$. If $\beta<1$, a fixed square-zero nef divisor gives $B_L(s)=\alpha s+b_0+O(e^{-cs})$ with $\alpha\ge1$. The Enriques example shows sharpness at one for curves and divisors, even modulo automorphisms.

Semiampleness supplies fibrations. A genus-one fibre need not be a D05 tower class, as the bicubic demonstrates. The spectrum of particles and fundamental strings remains a separate input. The six-dimensional statements concern curve pairings. See [issue #63](https://github.com/long-mathematics/swampland-conjectures/issues/63).

### Directions of infinite distance

**D06 · Disproved here (draft).** [PDF](papers/dense-directions.pdf) · [TeX](papers/dense-directions.tex) · [Audit](research/d06/README.md) · [Checks](research/d06/verify_d06.py) · [Catalog entry D06](#d06)

[Etheredge](https://arxiv.org/abs/2308.01331v1) conjectures, for maximal supergravity and possibly beyond, that at each point of moduli space the directions of geodesics going to infinite distance are dense. [Baines et al.](https://arxiv.org/abs/2508.18401v1) proved this for locally symmetric spaces. It fails with eight supercharges. If $D^3>0$ for all nonzero classes in a fundamental cone of Kähler classes, the vector multiplet moduli space of M-theory has finite diameter. A complete intersection in $\mathbb P^3\times\mathbb P^3$ with two symmetric flops gives an interval on which all geodesics are complete and none reaches infinite distance. For the degree-18 hypersurface in $\mathbb P(1,1,1,6,9)$, half of all directions in the full moduli space end at finite distance where a $\mathbb P^2$ shrinks. The tower scalar weak gravity conjecture still holds in the vector multiplet directions, by [D05](papers/tower-scalar.pdf), so it does not need dense directions.

If geodesics are reflected at finite-distance boundaries, no failure is shown for the full moduli space. For the first examples that question is equivalent to the one for the hypermultiplet space. External review is pending in [issue #47](https://github.com/long-mathematics/swampland-conjectures/issues/47).

### Towers along geodesics

**D07 · Failure and Recovery of Tower Alignment in Maximal Supergravity** · Submitted to [Hexagon 2612.10240](https://hexagonmath.org/2612.10240) · [Source ZIP](papers/tower-alignment-source.zip) · [PDF](papers/tower-alignment.pdf) · [TeX](papers/tower-alignment.tex) · [Audit and priority](research/d07/README.md) · [Original checks](research/d07/verify_d07.py) · [Revision checks](research/d07/check_revision.py) · [Issue 61](https://github.com/long-mathematics/swampland-conjectures/issues/61)

[Etheredge's published Definition 3](https://doi.org/10.1007/JHEP01%282024%29122) allows a geodesic whose shortest distance back to its starting point tends to infinity even when winding consumes part of its length. In maximal supergravity the following distinctions matter.

- **Corrected conjecture (Theorem 3).** For $4\le d\le9$, eventual minimization gives one half-BPS tower with a constant rate at least $1/\sqrt{d-2}$ on the entire ray. The argument applies [Baines et al., equations (5.11)–(5.12)](https://arxiv.org/abs/2508.18401v1) with an integral KK charge and the sharp chamber bound.
- **Winding (Theorems 1–2).** In nine dimensions the exact BPS failure fraction is $7\sqrt2/16$. For all towers the lower bound $7\sqrt2/24$ assumes a neutral mass estimate at compact shape returns. At prescribed escape speeds in dimensions 4–8 the charged result uses the central charge bound. All-tower versions and the heterotic extension specify the additional spectral assumptions at repeated phases.
- **Slow escape (Theorem 4).** In dimensions 4–8, if tower scales have a uniform positive lower bound on each compact set, interleaved modular excursions give a divergent regular ray with sublinear escape and no eventual positive exponential rate in arclength.
- **Strong conjecture (Theorem 5).** A constant-shape volume ray in nine dimensions has no equivalent ray from a different shape under the vanishing-separation convention of Definition 4. This is independent of masses.

The catalog verdict concerns tower alignment under the stated physical inputs. The paper leaves the unrestricted neutral spectrum and theories with eight supercharges open.

### Finitely many charges for all limits

**D16 · Proved here (submitted).** [PDF](papers/finite-towers.pdf) · [TeX](papers/finite-towers.tex) · [Audit](research/d16/README.md) · [Checks](research/d16/verify_d16.py) · [Catalog entry D16](#d16)

With several moduli the tower of the distance conjecture can depend on the path. [Grimm, Li and Palti](https://arxiv.org/abs/1811.02571v3) treat single growth sectors, and [Grimm, Lanza and Li](https://arxiv.org/abs/2206.00697v1) argue for finitely many towers assuming the distance conjecture and tameness. In the complex structure moduli space of any polarized family of Calabi–Yau varieties finitely many integral charges suffice without these assumptions. Near each boundary point one charge $u$, invariant under the unipotent monodromies, satisfies $|Z(u)|\le\|u\|\le Ce^{-\Delta/\sqrt2}$ at every point of a threefold family, for all orders of the limits. The exponent is optimal for Hodge norms. On bounded angular branches each ordered sector has a finite list containing every exact shortest lattice vector. A rational basis controls all successive minima within uniform factors.

The theorem concerns charges and central charges. It does not construct stable particles, which is the question [D15](#d15). Hypermultiplets are not covered. External review is pending in [issue #51](https://github.com/long-mathematics/swampland-conjectures/issues/51).

### Populated and empty charge orbits

**D15 · Disproved here (draft).** [PDF](papers/orbit-population.pdf) · [TeX](papers/orbit-population.tex) · [Audit](research/d15/README.md) · [Checks](research/d15/verify_d15.py) · [Catalog entry D15](#d15)

[Grimm, Palti and Valenzuela](https://arxiv.org/abs/1802.08264v2) obtain the tower of the distance conjecture from an infinite monodromy orbit of light charges, assuming that one member is a BPS state. This assumption is needed. On every Calabi–Yau threefold with $h^{1,1}\ge2$ there are infinite light orbits of D2–D0 charges whose curve class $\beta$ and its negative are both not effective, and no member is a BPS state at large volume. For type IIA on $K3\times E$ the orbit of the Mukai vector $(1,0,3)$ is light when $E$ becomes large and has no BPS state at any point of the moduli space. The distinguished seed $N^2a_0$ behaves better. If $kL$ is very ample, every charge $(0,0,k^2L^2,n)$ is that of a stable sheaf, so this orbit is populated at every step.

[Palti](https://arxiv.org/abs/2107.01539v1) had noted empty D2 charges in one example. Stable non-BPS particles are not excluded, and the large volume chamber can depend on the charge. External review is pending in [issue #53](https://github.com/long-mathematics/swampland-conjectures/issues/53).

### Loops of minimal length

**G07 · Disproved.** [PDF](papers/minimal-loop.pdf) · [TeX](papers/minimal-loop.tex) · [Audit](research/g07/README.md) · [Checks](research/g07/verify_g07.py) · [Catalog entry G07](#g07)

[Ooguri and Vafa](https://arxiv.org/abs/hep-th/0605264v1) conjecture that no nontrivial loop in moduli space has minimal length in its homotopy class. [Cecotti](https://arxiv.org/abs/2004.06929v1) noted that this fails for a Calabi–Yau moduli space and proposed homology classes instead. Our draft gives an example in which the metric on the full scalar space is exact. For type IIB on $(T^4\times E)/\mathbb Z_4$ the exact $R^2$ coupling shows that the duality group acts on the complex structure of $E$ through exactly $\Gamma_0(4)$. This group has no fixed points, and the quotient is a sphere with three cusps. The shortest nontrivial loop that is not contractible at infinite distance has length $\sqrt2\log(3+2\sqrt2)\approx2.49$ in Planck units. For cycles with several components the homology form holds rationally in all 32 cyclic models with sixteen supercharges and trivial level-matching anomaly. For $N=11,14,15$ this depends on [Fricke S-duality](https://arxiv.org/abs/1504.07260v3).

If vacua related by a reflection of space-time are identified as well, the example is no longer a counterexample. External review is pending in [issue #55](https://github.com/long-mathematics/swampland-conjectures/issues/55).

### Marked moduli spaces

**G08 · Counterexamples for charge-marked parameter spaces (draft).** [PDF](papers/marked-moduli.pdf) · [TeX](papers/marked-moduli.tex) · [Audit](research/g08/README.md) · [Group checks](research/g08/verify_g08.py) · [Period checks](research/g08/verify_periods.py) · [Zeros](research/g08/verify_zeros.py) · [Catalog entry G08](#g08)

[Raman and Vafa](https://arxiv.org/abs/2405.11611v3) conjecture that marked moduli spaces are contractible, and for Calabi–Yau compactifications they mark by a basis of the integral middle cohomology. The charge covers of the fourteen hypergeometric parameter orbifolds split seven to seven between contractible and free fundamental group of infinite rank. The sextic has independent commuting transvections, which also exclude injectivity on the universal cover of the completed level curve of [Liu and Shen](https://arxiv.org/abs/1305.0231v6). [Filip](https://arxiv.org/abs/2110.07533v2) gives injectivity on the seven thin orbifold covers. In all fourteen the lifted top line meets every complex hyperplane, with one simple intersection per sufficiently high sheet in each direction on a suitable conifold lift. See the [29 December audit](research/g08/audit-2026-12-29.md).

These parameter models do not identify the physical marking by all observables. In the sextic the categorical action detects a charge-invisible loop. External review is pending in [issue #57](https://github.com/long-mathematics/swampland-conjectures/issues/57).

### Slope of the species scale

**E04 · Partial (submitted).** [PDF](papers/species-slope.pdf) · [TeX](papers/species-slope.tex) · [Audit](research/e04/README.md) · [Checks](research/e04/verify_e04.py) · [Catalog entry E04](#e04)

[Van de Heisteeg, Vafa, Wiesner and Wu](https://arxiv.org/abs/2310.07213v2) propose $|\nabla\Lambda|^2/\Lambda^2\le1/(d-2)$ at every point of moduli space, with $\Lambda$ read off from protected higher-curvature terms. In six dimensions with $T$ tensor multiplets the left side equals $\frac14\bigl(1-(9-T)/(a\cdot j)^2\bigr)$, because the anomaly vector satisfies $a\cdot a=9-T$. So the bound holds for $T\le9$ and fails at every point for $T\ge10$. For the heterotic string on K3 with 24 five-branes the supremum is $\frac{25}4$. In five dimensions the slope diverges where a del Pezzo surface of degree different from six shrinks to a point, which happens in the example of the source.

The earlier and weaker claim, with an unspecified constant, is not decided. The five-dimensional divergence comes with light states and can depend on the definition of $\Lambda$. The asymptotic rate is not affected. External review is pending in [issue #49](https://github.com/long-mathematics/swampland-conjectures/issues/49).

### Domain walls and scale separation

**A03 · Disproved here (draft).** [PDF](papers/domain-wall-symmetry.pdf) · [TeX](papers/domain-wall-symmetry.tex) · [Audit](research/a03/README.md) · [Checks](research/a03/verify_a03.py) · [Catalog entry A03](#a03)

[Buratti et al.](https://arxiv.org/abs/2003.09740v2) also propose that supersymmetric $AdS_4$ vacua with a $\mathbb Z_k$ symmetry for domain walls have $m_{KK}^2\sim k|\Lambda|$. M-theory on $AdS_4\times S^7/\mathbb Z_k$ is a counterexample. Five-branes on the torsion cycle $S^3/\mathbb Z_k$ are domain walls with an exact $\mathbb Z_k$ symmetry, and the first massive graviton has $m^2=\frac43|\Lambda|$ for every $k\ge3$. The squashed sphere gives the same conclusion with minimal supersymmetry. In the type IIA vacua that motivated the proposal the exact discrete group is bounded, while the scale separation is not.

Versions with further conditions on the walls are not excluded. The result does not say whether scale-separated vacua exist. [Apers et al.](https://arxiv.org/abs/2202.00682v1) had found the converse failure for $AdS_3$ vacua. External review is pending.

### BPS black holes and movable curves

**F12 · Proved here (submitted).** [PDF](papers/black-hole-cone.pdf) · [TeX](papers/black-hole-cone.tex) · [Audit](research/f12/README.md) · [Checks](research/f12/verify_f12.py) · [Catalog entry F12](#f12)

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1) argued that the charges of BPS black holes in M-theory on a Calabi–Yau threefold fill the dual of the effective divisor cone. [Gendler et al.](https://arxiv.org/abs/2212.10573v2) noted that a mathematical proof would be interesting. The geometric core is a theorem of [Lehmann and Xiao](https://arxiv.org/abs/1607.05337) on movable curve classes. The note gives a short proof for threefolds and shows that $D\mapsto D^2$ is a $C^1$ diffeomorphism between the interiors of the extended Kähler cone and the dual cone.

Fix the two-derivative, static, spherical single-centre branch $H=h+q/r^2$. From every vacuum, the flow has a regular positive-area horizon with the scalar in the interior throughout, including at the horizon, exactly for interior charges of the dual cone. The flow can cross internal flop walls. The multicentre statement gives area and scalar limits at each centre.

[Review #36](https://github.com/long-mathematics/swampland-conjectures/issues/36) found a counterexample to the original Theorem 3(b). On the opposite ray $q=-ch$ with $c>0$, the warp factor collapses while the scalar stays constant. At a nonzero exit the scalar diverges if the volume vanishes, and reaches a divisorial wall if the volume stays positive. Weyl reflections at enhancement walls can give additional charges outside this branch.

### Cone coverings in dimension three

**F11 · Preprint claims.** [Two theorem statements and the dependency on a single covering](research/f11/README.md). Li v2 and Liu v3 both state the effective, nef and movable results needed here. Full proof audits remain open.

### Holomorphic curves in black-hole charge directions

**F13/F14 · Partial (submitted).** [PDF](papers/curve-towers.pdf) · [TeX](papers/curve-towers.tex) · [Audit](research/f13/README.md) · [Exact checks](research/f13/verify_f13.py) · [Catalog entries F13](#f13) and [F14](#f14)

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1) ask for curve representatives of multiples of all integral charges in the dual cone. For each interior charge $q$ all positive multiples of some $Nq$ have smooth connected representatives on the original threefold. One $N$ works simultaneously on any closed cone whose nonzero elements lie in the interior. The proof uses only the geometric results of F12. It factors each charge on a suitable nef model, transfers the curves and keeps track of integral torsion.

On a Mori dream space a common index works on the full cone for effective cycles with connected support, allowing reducible cycles and multiplicities. The [29 December extension](research/f13/boundary.md) gives one index on the full cone under two covering assertions from Li, Theorem A. Connected reduced representatives fail on a bicubic. The [positive-volume wall theorem](research/f13/wall.md) gives smooth towers without these assumptions. These results imply neither a nonzero Gopakumar–Vafa invariant nor a quantum BPS state. [Review #38](https://github.com/long-mathematics/swampland-conjectures/issues/38).

### Finite spectra and extremal directions

**W03 · 29 December research draft.** [Quantized convex hull condition](research/w03/README.md) and [exact two-charge cutoff](research/w03/plane.md). In a two-torus momentum sector any mass cutoff can be checked on at most six short charge lines. [Rectangular truncations](research/w03/box.md) admit a sharpness criterion in all ranks. The distinction between real and quantized boundary directions was already made by [Heidenreich, Reece and Rudelius](https://arxiv.org/pdf/1906.02206v2#page=6). The physical condition remains open in general.

### Tower fans and torus sections

**E07 · 29 December research draft.** The [complete fixed fan classification](research/e07/classification.md) gives 826 marked geometries. Three arithmetic tests characterize the 115 [good torus sections](research/e07/section-theorem.md) in dimensions three through nine and select the two ten-dimensional string segments. The classification includes two [polygon counts](research/e07/polygons.md), [87 certified spheres](research/e07/complete3.md) and [exact coordinate checks](research/e07/develop.py) for the exceptional higher ranks. General physical necessity of the arithmetic tests remains open.

For $3\le d\le9$ at rank $11-d$, a [pentagon in each transverse plane](research/e07/README.md) forces a unique complete fixed tower fan under the frame hypotheses. The [toroidal construction](research/e07/model.md) realizes all chambers using standard duality inputs. [Exact checks through rank eight](research/e07/verify.py). The [rank-three classification](research/e07/rank3.md) gives ten fans across dimensions five through eight. Two asymmetric fans pass the geometric test and fail a [repeated circle test](research/e07/circles.md). The physical argument requires the indicated circle extension.

### Tower Laplacians on cubic ends

**D14/E06 · 29 December research draft.** [Rank formulas and the species pairing](research/d14/README.md) · [Geodesic analysis](research/d14/geodesics.md). A kernel correction can survive on scaling paths with the expected mass slope. On controlled circle geodesics the correction vanishes. Identifying physical principal towers and treating other kinds of limits remain open.

### Growth of vector multiplet balls

**G03/G04 · 29 December research draft.** [Volume growth from intersection cubics](research/g04/README.md) · [Surface fibers](research/g04/surface.md) · [Genus-one fibers](research/g04/genus-one.md). With the indicated cone covering, the unit-volume threefold quotient has finite, linear or quadratic ball growth. A fibration test distinguishes the cases. The rank cutoffs and the treatment of component monodromy await independent review. The full scalar space remains a separate question.

### Duality actions on charge lattices

**G05 · Disproved here (submitted).** [PDF](papers/semisimple-duality.pdf) · [TeX](papers/semisimple-duality.tex) · [Audit](research/g05/README.md) · [Exact checks](research/g05/verify_g05.py) · [Catalog entry G05](#g05)

[Delgado et al.](https://arxiv.org/abs/2412.03640v3) propose that duality actions on charge lattices are semisimple. In six dimensions an internal duality preserving the tensor pairing and the Green–Schwarz coupling fixes the anomaly vector $a$ with $a^2=9-T$. For $T=9$ and nonzero $a$, semisimplicity on string charges is equivalent to finite image. Mordell–Weil translations on a general rational elliptic surface give a rank-eight lattice of transvections. The fixed null line has no invariant complement even for the full group preserving this coupling.

The flux-free Schoen example assumes geometric pullback on the continuous fields, no extra axion shifts and trivial discrete data. The action fixes the specified neutral background. The finite-volume result concerns the tensor quotient. Compactifiability of the entire physical moduli space remains a separate question, as does the four-dimensional result of Deligne. [Review #34](https://github.com/long-mathematics/swampland-conjectures/issues/34).

### Geodesics on marked moduli spaces

**G10 · Disproved here (submitted).** [PDF](papers/conifold-geodesics.pdf) · [TeX](papers/conifold-geodesics.tex) · [Audit](research/g10/README.md) · [Checks](research/g10/verify_g10.py) · [Catalog entry G10](#g10)

[Raman and Vafa, Conjecture 2](https://arxiv.org/abs/2405.11611v3) asks for at most one geodesic and exactly one shortest path. Near the mirror-quintic conifold, two smooth geodesics have the same lifted angular change. At a transition angle above $\pi$ a smooth geodesic and a path through the tip are both shortest in the completed marked vector factor. For the tie to persist in a larger space it suffices to have a product neighborhood through the tip with positive exit cost.

The associated conjugate points also bear on [Cecotti’s stability conjecture](https://arxiv.org/abs/2407.09866v1). Contractibility (G08) is unaffected. [Review #30](https://github.com/long-mathematics/swampland-conjectures/issues/30).

**G09 · Partial (submitted).** [PDF](papers/infinite-distance-geodesics.pdf) · [TeX](papers/infinite-distance-geodesics.tex) · [Audit](research/g09/README.md) · [Estimates](research/g09/check_estimates.py) · [Crossing metric](research/g09/crossing_metric.py) · [Curve counts](research/g09/curve_counts.py) · [Two-modulus geodesics](research/g09/two_moduli.py) · [Catalog entry G09](#g09)

Conjecture 2′ asks for uniqueness when both endpoints escape every bounded ball about an interior point. The revised draft disproves this in the intrinsic Weil–Petersson space of marked smooth polarized quintics, in the full 101-dimensional deformation space. Both geodesics escape, even though their lengths tend to zero. A global Lipschitz bound for the logarithm of the mean Ricci-flat fibre distance rules out shortcuts through other charts. A uniform diameter estimate near a family of nodes makes this height diverge.

[Review #32](https://github.com/long-mathematics/swampland-conjectures/issues/32) identified the gap in the original mirror-quintic argument. Its application to the full physical space still requires a global distance bound. The two-parameter type IIA flop gives a bound within a neighborhood of the crossing. Neither example settles uniqueness for mutually diverging endpoints or minimizing arcs at infinity. See the [combined AI audit](research/review-2026-12-27.md).

### Fibre diameter, infinite distance and the scalar spectrum

**G09 / D01 · Geometric result (submitted).** [PDF](papers/fibre-diameter.pdf) · [TeX](papers/fibre-diameter.tex) · [Adversarial audit and priority](research/g09/fibre-diameter-audit.md) · [Exact checks](research/g09/check_fibre_diameter.py)

Fix a smooth projective polarized family with connected fibres of complex dimension $n$ and trivial canonical bundle over a smooth complex quasi-projective base. Let $D$ denote the Ricci-flat fibre diameter in the polarization class. The follow-up gives

$$
 c_n|\log(D/D_0)|-C\le d_{\rm pol}\le d_B\le\sqrt n\log(D/D_0)+C .
$$

Here $d_B$ is the Weil–Petersson distance from a fixed point in the base and $d_{\rm pol}$ permits paths through other smooth polarized charts. The upper coefficient is attained by products of elliptic curves. An unrestricted marked cover can have additional escape from changes of marking.

At a normal crossings boundary, $D^2$ is comparable to one plus the largest logarithmic radius among the divisors whose monodromy logarithm acts nontrivially on the limiting top form. This holds at arbitrary relative rates. The completed metric quotient of the base is proper. Ordered scalar frequencies satisfy $\sqrt{\lambda_k}\le Ck\exp(-d_B/\sqrt n)$ in the paper's metric convention. This treats the classical unwarped spectrum at fixed polarization. Stability of quantum states and the full physical versions of [D01](#d01) and [G09](#g09) remain open.

### Graviphoton theta for rigid Calabi–Yau threefolds

**G21 III · Proposed counterexample to the universal reality conjecture.** [Hexagon 2612.08270](https://hexagonmath.org/2612.08270) (submitted) · [PDF](papers/graviphoton-kummer.pdf) · [TeX](papers/graviphoton-kummer.tex) · [Source ZIP](papers/graviphoton-kummer-source.zip) · [Audit and deposit](research/g21-iii-audit.md) · [Reproducible checks](research/g21-iii/)

The manuscript constructs a simply connected projective rigid threefold with Hodge numbers $(30,0)$ by resolving a Kummer fibration. Two global graph centers resolve the common nodal cubic fibers. Two integral three-cycles have absolute intersection four, hence span a lattice of index four. An integer interval calculation excludes real $j$ for all seven possible full lattices. By birational invariance of the period lattice up to scale, this also excludes a real birational model. External expert review is pending.

Under the type IIB period identification, the example excludes a graviphoton angle of $0$ or $\pi$ in every integral duality frame. This is a statement about the [rigid Calabi–Yau proposal following equation (6)](https://arxiv.org/pdf/1808.03483v1#page=5). The QCD speculation remains separate.

**G21 II · Abelian quotient classification.** [Hexagon 2612.08246v1](https://hexagonmath.org/2612.08246v1) · [Eight intermediate Jacobians and a Saito–Yui counterexample](papers/graviphoton-spectrum.pdf) · [Audit](research/g21-spectrum.md) · [Bibliography review](research/g21-ii-bibliography.md)

**G21 I · Reality for abelian threefold quotients.** [Hexagon 2612.08092](https://hexagonmath.org/2612.08092) · [PDF](papers/graviphoton-quotients-v2.pdf) · [TeX](papers/graviphoton-quotients-v2.tex) · [Source ZIP](papers/graviphoton-quotients-v2-source.zip) · [Revision record](research/hexagon-bibliographies.md) · [Independent audit](research/referee-g21.md) · [Earlier abelian proof](GRAVIPHOTON-ABELIAN.md) · [Exact finite certificate](check_abelian_quotients.py) · [Earlier double-octic note](GRAVIPHOTON-NOTE.md) · [Catalog entry G21](#g21)

**Extensions after submission.** [Proofs and priority check](research/g21-extension.md). Let $X$ be a smooth complex projective rigid Calabi–Yau threefold. If some normal projective klt birational model $Y$ with $K_Y\sim0$ Cartier has positive augmented irregularity, then $j$ is real. The [product theorem](research/g21-products.md) handles arbitrary finite volume-preserving quotients of an elliptic curve times a K3 surface. A [separate argument](research/g21-schoen.md) proves birational conjugacy for rigid projective small resolutions of fiber products of rational elliptic surfaces with sections and reduced fibers, assuming no simultaneous additive fibers.

[Integral transfer](research/g21-transfer.md) and [Frobenius tests](research/g21-arithmetic.md) give sufficient criteria for arbitrary inputs. The [decision theorem](research/g21-decision.md) applies given a nonscalar absolute Hodge endomorphism, in particular under domination by products of curves. It does not presuppose or imply a universal affirmative answer.

**All finite groups.** Suppose a finite group acts holomorphically on a complex abelian threefold preserving a volume form. If its quotient admits a smooth projective rigid Calabi–Yau crepant resolution, the elliptic curve of integral periods has real $j$. This includes nonabelian actions, translations and fixed curves. A [proof by hand](research/geometry.md) and [three arithmetic checks](research/README.md) treat the remaining cases. Rational isogeny alone would not suffice.

**Stronger conclusion for abelian linear image.** If a volume-preserving finite action on an abelian threefold has abelian linear image and its quotient admits a rigid smooth projective Calabi–Yau crepant resolution, the quotient is isomorphic to its complex conjugate. Thus its graviphoton modular invariant is real. The proof treats integral cyclotomic lattice gluing and affine translations, including non-isolated singularities; its fourth-root affine certificate exhausts eight lattices and 128 normalized cocycles. A separate corollary of [Gleißner–Kotonski's classification](https://arxiv.org/abs/2204.01414v1) covers all eight type III₀ quotients, including nonabelian examples.

Every rigid double octic in the eight-plane classification also has real graviphoton modular invariant. The 2026 sequel ([Prop. 2.3](https://arxiv.org/abs/2602.19413v1)) already proves conjugation equivalences for the two imaginary-quadratic arrangements; our [quadratic-field certificates](check_graviphoton.py) independently verify these. Birational invariance uses the **integral** period lattice via degree-one pushforward. A nonsquare-degree rational map to the conjugate gives a finite CM test for a possible counterexample.

These positive cases and their [original deposit record](research/hexagon-dec25.md) are independent of the G21 III construction. The priority search did not identify an earlier proof of nonreality for the integral periods of a rigid threefold. It cannot establish priority.

### Counts on products of Legendre curves

**F02 · Partial, pending independent review.** In primitive fourth cohomology the number of isolated self-dual pairs and the total number of components at positive square at most $L$ both grow as $K L^{11}+O(L^{21/2})$. This holds for [four identical curves](research/f02/geometric.md), [three copies and one independent curve](research/f02/pairs.md) and [two copies of each independent curve](research/f02/balanced.md). The constants differ. [Exact lattice and tail checks](research/f02/pairs.py) cover both two-parameter cases. For the [rank-five symmetric variation](research/f02/README.md) the exponent is $5/2$. These are marked counts, including classes outside the middle Hodge type. The projected and general problems remain open.

At square two the [entire complex locus](research/f02/minimum.md) is classified for every grouping of $2n\ge4$ factors into $k$ independently varying Legendre curves. There are $3^k 2^{2n}$ marked components and $3^k$ projected components. The projection is contained in the real base. Only one independent variable permits isolated pairs, and none of these minimum classes is of middle Hodge type. [Direct tests](research/f02/minimum.py) accompany the proof, pending independent audit.

### Self-dual loci need not be semialgebraic

**F03 · Disproved here (draft).** Earlier marked paper on [Hexagon 2612.04655v1](https://hexagonmath.org/2612.04655v1). [PDF](papers/self-dual-semialgebraicity.pdf) · [TeX](papers/self-dual-semialgebraicity.tex) · [Proof and priority audit](SELF-DUAL-AUDIT.md) · [Exact checks](check_self_dual.py) · [Catalog entry F03](#f03)

Bakker, Grimm, Schnell and Tsimerman's [§1.4 question](https://arxiv.org/abs/2112.06995v3) has a negative answer in the algebraic flat bundle: the weight-four rank-five symmetric Legendre variation has a non-semialgebraic self-dual locus at norm 6. Primitive fourth cohomology of the product of four Legendre elliptic curves gives a geometric counterexample at norm 2. Over an algebraic curve, the fixed-norm self-dual locus is semialgebraic exactly when every non-isolated pair has finite monodromy orbit. The proof combines the Nash function characterization and horizontal continuation with the fixed-part theorem and regular Riemann–Hilbert.

**Projection to the base.** Submitted as [Hexagon 2612.08094](https://hexagonmath.org/2612.08094). The separate [new proof](papers/projected-flux.pdf) treats the full primitive integral lattice of $E_x^3\times E_y$. At square two and $0<y<x<1/2$ the projection is precisely $(\lambda(it),\lambda(it^3))$ for $t>1$. It defines the exponential function, and no open subarc is definable in the real exponential field, even with parameters. [Audit and prior work](research/referee-f03.md). This leaves the BGST o-minimal theorem intact. Sharp complexity and physical flux questions remain separate.

### Sharp flux complexity: algebraic and modular cases

**F21 · Partial progress; remains unsolved.** [Research note and internal audit](F21-SHARP-FLUX.md). In a fixed polarized integral variation, the bounded marked Hodge locus has cumulative algebraic degree $O_V(L^{N/2}(1+\log L)^r)$, with $N$ the rank and $r$ the rational Witt index, using the earlier flat-label bound. The same holds when the bounded self-dual locus is complex analytic. For the rank-five symmetric Legendre variation, the projected locus and flat-marked chart descriptions are semialgebraic with polynomial sharp degree, via binary quartics and special modular geodesics. This does **not** establish sharp definability in the algebraic flat bundle for general non-Hodge self-dual components or uniform format over varying families. Independent expert review and definitive priority assessment remain pending.

**F21 · Elliptic products, including non-Hodge self-duality.** [Product theorem](research/f21/README.md) · [Real period arcs](research/f21/arcs.md) · [Compact limits](research/f21/limits.md) · [Comparison matrix](research/f21/comparison.md)

The new argument gives polynomial sharp degree in the charge bound for the original marked locus of a fixed tensor variation of one elliptic curve. For independent products it gives projected format $O(k)$ for $k$ Legendre parameters and polynomial degree for each fixed variation. It covers both non-semialgebraic examples above in the indicated settings. At square four the marked problem on four independent factors already requires the real Frobenius comparison matrix. [Symbolic tests](research/f21/check.py) and Lean checks of [metric estimates](research/f21/Cuts.lean) and [projection](research/f21/Projection.lean) cover parts of the proof. Independent review of the sharp complexity transfer remains pending.

### Counting Hodge classes in the flux landscape

**A sharp rank theorem for isolated points**

**Status:** Research draft; independent review pending.  
**Links:** [PDF](papers/hodge-rank.pdf) · [TeX](papers/hodge-rank.tex) · [Proof and citation audit](HODGE-RANK-AUDIT.md) · [Arithmetic checks](check_hodge_rank.py)

For any fixed polarized integral variation of even weight, the draft bounds the number of topologically isolated points of the extra Hodge tensor locus carrying a new class of square at most $X$ by $O_\varepsilon(X^\varepsilon)$. A class is new if it does not remain Hodge nearby. The proof uses the monodromy on the smooth locus of each algebraic closure and applies Ax–Schanuel on a finite cover.

When all exact-square pair counts are finite, their upper growth exponent is $\max(0,R/2-1)$, where $R$ is the largest Hodge lattice rank at those isolated points. The same exponent holds for indivisible classes. At rank at least five the draft gives a local-density formula with a power-saving error. The weaker maximality convention requires a separate level hypothesis.

### Arithmeticity and special coordinates at attractors

**F15 and F16 · Conditional classification for Calabi–Yau threefolds.** [Proof](research/f16/README.md) · [Comparison and audit](research/f16/comparison.md) · [Lean check of the field argument](research/f16/Derivations.lean)

A single rational charge in the extreme plane forces the Hodge group on the simple top summand to be symplectic if the charge rank is one. This step uses only Hodge theory. Under the stated comparison input every ratio of rational periods in rank one is rational or transcendental. The [field table](research/f16/README.md) determines how many projected ratios are algebraically independent. It handles the full column as well as a chosen half-basis.

In rank two a projection of rank one gives rational ratios. A projection of rank two gives an imaginary quadratic field at CM points and a transcendental slope otherwise, under comparison. Under the inputs of the [arithmeticity theorem](https://hexagonmath.org/2612.11170v1) the polarized pair has a number-field model precisely in rank two. These conditional deductions still await independent review.

### Rank-two attractors

**Counting Rank-Two Attractors: A Subpolynomial Bound by Charge Discriminant**

**Status:** Research draft; independent review pending. It applies the rank theorem above.  
**Links:** [Hexagon 2612.04034](https://hexagonmath.org/2612.04034) · [PDF](papers/rank-two-attractors-v2.pdf) · [TeX](papers/rank-two-attractors-v2.tex) · [Source ZIP](papers/rank-two-attractors-v2-source.zip) · [Revision record](research/hexagon-bibliographies.md) · [Proof audit](RANK-TWO-AUDIT.md) · [Exact checks](check_rank_two.py) · [Catalog entry F17](#f17)

A Calabi–Yau threefold is a rank-two attractor when $H^{3,0}\oplus H^{0,3}$ is defined over $\mathbb Q$. Its charge discriminant $d$ is the covolume of the integral charge lattice in that plane. The charge plane gives an indivisible Hodge class $e\wedge f$ in $\bigwedge^2H^3$ with square $d^2$, and the counting argument of the rank theorem applies to it. Rational translates of $e\wedge f$ remain decomposable, so the strict dimension inequality works inside the rank-two locus.

| Question | Status and argument |
| --- | --- |
| How many rank-two points have discriminant at most $X$? | **Theorems 1–2 · Solved here in the draft.** $O_\varepsilon(X^\varepsilon)$ at points isolated in the rank-two locus, with no hypothesis on the monodromy. If the monodromy has level at least three, the bound holds at every rank-two point outside positive-dimensional strict special subvarieties. |
| Does this cover the one-parameter families of Candelas, de la Ossa, Elmi and van Straten? | **Corollary 3.** Yes, at every rank-two point of a curve with Zariski-dense symplectic monodromy, including all fourteen hypergeometric families. No comparison hypothesis is used. |
| Can the level hypothesis be dropped? | **Proposition 4 · No.** For $\mathrm{Sym}^3$ of the universal elliptic curve over $Y(3)$ the rank-two points are the CM points, $d=3\lvert D\rvert/\gcd(3,D)$, and the count grows like $X^{3/2}$. |
| Are there finitely many? | **Conditional classification.** In the [dimension test](research/f17/README.md) assume finiteness of $e$-optima as in [Goel, Theorem 1.1(2)](https://hexagonmath.org/2612.05291v3). For effective odd weight at least three, positive base dimension and rank two absent generically, unequal dimensions of the base and the top-line orbit imply finiteness outside positive-dimensional strict special subvarieties. In the equal case one surviving point implies analytic density. Only finitely many non-CM points survive in either case. Independent review is pending. |

Counting by the entropy of the shortest charge instead of the lattice discriminant is open in general, because a long thin charge lattice has a short vector and a large covolume. At CM points it now reduces to the discriminant count, conditionally: see the [cube law](#cube-law-for-cm-rank-two-attractors) below.

### Integral charge descent

[Origin of F18 and Moore’s fixed-discriminant statement](research/f18/provenance.md) · [Full conditional answer for rank-two threefolds](research/f18/README.md)

**Integral Charge Descent for Rank-Two Attractors: the Charge Discriminant is a Galois Invariant**

**Status:** Hexagon **2612.04662v1** is published (20 December 2026 UTC). Version 2 was submitted on 20 December 2026 (21 December UTC); PDF compilation succeeded and moderator review was pending at the last check. The repository revision clarifies the additional absolute-Hodge hypothesis (AT) for the CM cube law and adds conditional shortest-charge counting consequences. Independent mathematical review pending.  
**Links:** [Hexagon record](https://hexagonmath.org/2612.04662) · [Published v1](https://hexagonmath.org/2612.04662v1) · [Revised PDF](papers/charge-descent.pdf) · [Revised TeX](papers/charge-descent.tex) · [Proof, priority and citation audit](CHARGE-DESCENT-AUDIT.md) · [Exact checks](check_charge_descent.py) · [Catalog entry F18](#f18)

Which integral data of a rank-two attractor survive Galois conjugation of a model? The draft shows that all of them do whenever the projector onto the charge plane is absolute Hodge. The closest precedent is Shimada's theorem that conjugate singular K3 surfaces have transcendental lattices in one genus; no earlier statement of the attractor result was found. Étale transport carries the saturated charge lattice onto that of the conjugate at every prime and changes the cup product only by a unit. What can move is the Hodge metric on the charges.

| Question | Status and argument |
| --- | --- |
| Is the charge discriminant $d$ a Galois invariant? | **Theorem 1 · Yes, under the absolute Hodge hypothesis.** Every conjugate is again rank two and $d(X^\sigma)=d(X)$. The hypothesis holds unconditionally for products of singular K3 surfaces and CM elliptic curves and for their free quotients, where the projector is algebraic. |
| Does the integral charge lattice itself survive? | **Lemma 2 and Corollary 3 · Yes.** For $b_3\ge4$ a primitive rank-two charge lattice in $H^3(X,\mathbb Z)$ is determined up to integral symplectic isometry by $d$. |
| What changes? | **Proposition 4.** At a CM point the entropies of the charges are $\pi d/\sqrt{\lvert D_{\mathcal O}\rvert}$ times the values of the norm form of an ideal class. The order is preserved and only the class moves. This accounts for the least per-charge discriminant rising from 20 to 80 in [Paper II](https://github.com/long-mathematics/moore-attractor-conjectures/tree/5f2dc75bfe1fbcf82c12adc9d2790f51b294df89) while $d=20$ on both sides. |
| What does this give for counting? | **Corollary 5.** Under the absolute Hodge conjecture, on families of level at least three, conjugates of rank-two points keep their discriminant. Corollary 9 of the rank-two paper then holds with exponent one, and Galois orbits have size $O_\varepsilon(d^\varepsilon)$. |

The checks verify $d=m\lvert D\rvert$ on 1,176 product lattices with every pair of form classes, reproduce all three rows of the Paper II table and test Proposition 4 charge by charge. The ideal class obeys the cube law below under an abelian-type hypothesis. A [degree-three comparison argument](research/f18/README.md) now supplies both the charge projector and (AT) conditionally, including hypergeometric fibres. Over number fields the graph of each map suffices under the stated OpenAI transport input. A second route uses dyadic conjugation and rational linear identities on affine cohomology. Arbitrary complex models require an additional de Rham assertion. [Two Lean lemmas](research/f18/Transfer.lean) check the linear transfer and the pairing ideal. The geometric inputs still need independent verification.

### Cube law for CM rank-two attractors

**F18 follow-up · Proved here under an abelian-type hypothesis (research note).** [Note, proof and audit](CUBE-LAW.md) · [Catalog entry F18](#f18)

Let a rank-two attractor $X$ over $\overline{\mathbb Q}$ have CM by an order $\mathcal O$ of $K$. Assume the charge-plane projector and the $K$-action are absolute Hodge, and add hypothesis **(AT)**: the Hodge isomorphism of $P$ with the $(3,0)+(0,3)$ piece of $H^3(F^3)$, for a CM elliptic curve $F$, is absolute Hodge. Then every $\sigma$ fixing $K$ satisfies $[\Gamma(X^\sigma)]=c(\sigma)^{-3}[\Gamma(X)]$ in $\mathrm{Pic}(\mathcal O)$, with $c(\sigma)$ the Artin class. The transport is in fact $t^{-3}$ up to a rational $K$-linear map. (AT) holds under the Hodge conjecture, for products of singular K3 surfaces with CM elliptic curves and their free quotients (recovering Paper II, Theorem 4.1), and for algebraic pieces of Fermat-type varieties. The hypotheses of Proposition 4 alone do not suffice for the argument, because Deligne's main theorem of complex multiplication covers motives of abelian type. The charge-descent remark is corrected accordingly.

| Consequence | Statement |
| --- | --- |
| Field of moduli | Any field of definition $k\supseteq K$ has $[k:K]\ge\lvert\mathrm{Pic}(\mathcal O)^3\rvert$. Over $\mathbb Q$ the exponent of $\mathrm{Pic}(\mathcal O)$ divides 3, matching Schütt's classification of weight-four CM newforms with rational coefficients. |
| Shortest charges (F17) | On families of level at least three, at CM rank-two points outside special subvarieties, assuming absolute Hodge for fibre powers times abelian varieties: $\lvert D_{\mathcal O}\rvert\ll_\varepsilon d^\varepsilon$ and $d\ll_\varepsilon S_{\min}^{1+\varepsilon}$, so the count by shortest charge is $O(Y^\varepsilon)$. Ineffective through Siegel; uses Ellenberg–Venkatesh 3-torsion bounds. |
| Graviphoton (G21) | A rigid CY of abelian type with CM by $\mathcal O$, where $\mathrm{Pic}(\mathcal O)^3$ is not 2-torsion, has a conjugate with non-real graviphoton invariant. No such CY is known. |

The cube law alone leaves non-CM points open. The separate [F17 dimension argument](research/f17/README.md) gives conditional finiteness there. Independent review of both arguments and their inputs is pending.

### Earlier counterexample

**Counting Hodge Classes in the Flux Landscape: A Counterexample to Conjecture 1 of Grimm and Monnee**

**Status:** Hexagon preprint, 16 December 2026; external review pending.  
**Links:** [Hexagon 2612.02809v1](https://hexagonmath.org/2612.02809v1) · [Conjecture 1 (F20)](#f20) · [PDF](papers/isolated-hodge.pdf) · [TeX](papers/isolated-hodge.tex) · [Exact checks](verify_hodge.py) · [Verification](VERIFICATION.md) · [Adversarial audit](HODGE-AUDIT.md)

[Grimm and Monnee, p. 23, equations (4.1)–(4.2)](https://doi.org/10.1007/JHEP08(2024)039) predict that for a polarized variation of even weight and level at least three, the number of pairs $(z,v)$ at self-intersection $L$ grows more slowly than every positive power of $L$. The point $z$ must be isolated in the locus of extra Hodge tensors.

| Question | Status and argument |
| --- | --- |
| Can one such point support polynomially many classes? | **Theorem 1 · F20 disproved in our revised draft.** Six disjoint planes give three classes with Gram matrix $42I_3$. On one level-three pencil with a single exceptional point they give $N(L)\gg\sqrt L$ for infinitely many $L$. |
| How fast does the count grow in this example? | **Theorem 2 · Solved here for the exponent.** The primitive Hodge lattice has rank 1,751. For all sufficiently large $n$ we prove $N(288n)\ge c n^{1749/2}$. For all positive $L$ we prove $N(L)\le C L^{1749/2}\log(2L)$. |
| Does the count of distinct isolated base points obey a subpolynomial bound? | **Theorem 1 of the [rank paper](papers/hodge-rank.pdf).** Yes for topologically isolated points carrying a new class, even cumulatively up to the given square. |
| Can the pencil be given explicitly over a number field? | **Open in this project.** The avoidance argument chooses a very general complex direction. The planes in the special fiber are explicit. |

The revised paper incorporates the internal audit, including the comparison of tensor conventions and a second proof of connected monodromy. The computational checks cover the finite parts of this AI-assisted work. The argument uses [algebraicity in positive period dimension](https://arxiv.org/abs/2107.08838v4) and the [Fermat Hodge calculation](https://arxiv.org/abs/2401.00470v2). It makes no claim about fully stabilized physical vacua.

### Restricted Pfaffian definability

**The Binyamini–Novikov Conjecture on the Modular $j$-Function**

**Status:** Hexagon preprint, 17 December 2026; human review pending.  
**Links:** [Hexagon 2612.03174v1](https://hexagonmath.org/2612.03174v1) · [Conjecture 2 (F21)](#f21) · [PDF](papers/modular-j.pdf) · [TeX](papers/modular-j.tex) · [Proof and citation audit](MODULAR-J-AUDIT.md) · [Symbolic checks](check_modular_j.py)

The paper proves that the graph of $j$ on any nonempty complex open subset of the upper half-plane is not definable in the restricted Pfaffian structure, even with real parameters. [Grimm and Monnee’s Conjecture 2](#f21) allows other sharply o-minimal structures and remains open.

The manuscript is primarily AI-generated and licensed CC BY 4.0.

### Generalized Hodge tadpole conjecture

**The Generalized Tadpole Conjecture of Grimm and Monnee: Sharp Bounds and Counterexamples**

**Status:** Hexagon preprint, 16 December 2026.  
**Links:** [Hexagon 2612.02826v1](https://hexagonmath.org/2612.02826v1) · [Conjecture 3 (F22)](#f22)

The preprint gives sharp dimension thresholds at fixed Hodge numbers for isolated Hodge pairs and constructs square-one examples on unimodular lattices. In particular, dimension bounds uniform at fixed weight alone cannot suffice. This is distinct from the physical tadpole conjecture for Calabi–Yau fourfolds.

**29 December draft.** [A tensor construction](research/f22/README.md) gives square two and unbounded Hessian rank with linear middle Hodge number, fixed lower Hodge numbers and an even unimodular primitive lattice. The attached cohomology algebra meets the listed fourfold index and cup-product tests. Geometric realization remains open.

### Physical tadpole on Calabi–Yau fourfolds

**Physical tadpole bounds for Calabi–Yau fourfolds**

**Status:** Research draft; the physical conjecture remains open.  
**Links:** [PDF](papers/physical-tadpole.pdf) · [TeX](papers/physical-tadpole.tex) · [Audit](PHYSICAL-TADPOLE-AUDIT.md) · [Exact checks](tadpole/)

On the Fermat sextic a shifted primitive Hodge flux has rank **415 of 426** at charge 435/4. For this class the [full Hodge equations](papers/fermat-curve.pdf) cut out a smooth reduced curve on the indicated three-parameter slice. Thus the flux fails to isolate the point, even at higher order. A [subsequent calculation](research/f07/README.md) gives ambient dimension **2–10**. Four matchings deform together on a surface, while a quintic term after elimination cuts the tangent cone to at most ten dimensions. The codimension is at least 416. [F07 audit](research/referee-f07.md) · [Hexagon 2612.08093](https://hexagonmath.org/2612.08093) (submitted). A full-rank flux costs 447/4, three units above budget. No correction by at most two plane differences or signed type-three moves reaches budget from that full-rank witness. The resolved double-plane quotients with up to four nodes paired with six lines admit no isolated solution within budget. On the elliptic model over projective three-space, a transverse integral flux has rank at least 2336 of 3878 at charge 944 of 972.

### Numerical tadpole bound in type IIB

**Sparse flux bounds at the Fermat point**

**Status:** The special-point extension was disproved by [Becker et al.](https://arxiv.org/abs/2407.16758v2); our ratio calculation covers up to six terms.  
**Links:** [F06](#f06) · [Four-term proof](TADPOLE.md) · [Five-term result](FIVE-TERM.md) · [Checker](verify_five.py) · [CSV](five_term_results.csv) · [Six terms](research/six-terms.md) · [Sharp result and minimum charge](research/referee-f06.md)

We reproduced 68 massive fields at covering-space charge 20 in the non-geometric $2^6$ model. Our computer-assisted calculation gives a **sharp maximum of $17/5$** at the Fermat point with $\tau=i$ for fluxes using at most six nonzero coefficients in their basis. Exactly five terms tie the record at charge 20. For exactly five at charge 24 the highest rank is 75. For exactly six the maximum ratio is $76/24=19/6$. The least positive charge on arbitrary support is nine. An improvement on $17/5$ requires seven to twenty-six terms and charge at most 26. The unrestricted optimum and the generic questions F04–F05 remain open in this project.

## Results by others

These precise cases have answers even though their broader catalog questions may remain open.

| Question | Resolution and scope |
| --- | --- |
| S01, S02, S04 and S05 in holography | [Harlow and Ooguri](https://arxiv.org/abs/1810.05338v2) exclude global symmetries and treat long-range gauge completeness under AdS/CFT hypotheses. Compactness uses an additional boundary condition. |
| W04, W07 and W25 in toroidal orbifolds | **Disproved in general.** The [example near (4.31)](https://arxiv.org/abs/2201.08380v2) violates primitive-charge and lightest-particle requirements while twice every lattice vector works. |
| W21 for general conformal field theories | **Disproved as proposed.** A [clockwork construction](https://arxiv.org/abs/2301.08262v3) defeats the uniform order-one starting charge. The projected three-dimensional result in W22 has narrower hypotheses. |
| D17 in two dimensions | [A vanishing nontrivial primary dimension](https://arxiv.org/abs/2405.00674v2) forces infinite distance, exponential decay and a tower under the paper’s unitarity assumptions. |
| F01 for fixed self-intersection | [Bakker, Grimm, Schnell and Tsimerman, Theorem 1.1](https://arxiv.org/abs/2112.06995v3) prove definability, properness over the base and finite fibers for the self-dual locus. Positive-dimensional components can still contain infinitely many points. |
| F24 in positive period dimension | [Baldi, Klingler and Ullmo, Theorem 1.5](https://arxiv.org/abs/2107.08838v4) give algebraicity for the factorwise positive-period locus at level at least three. Corollary 1.6 covers the sextic family. |

## Implications

Read an arrow as a deduction with the stated hypotheses. It makes no assertion that the premise holds universally. The IDs link to the register below.

| Implication | Reason and scope | Evidence |
| --- | --- | --- |
| [W04](#w04) → [W05](#w05) → [W06](#w06) → [W01](#w01) | Full lattice to sublattice to tower to electric weak gravity. A finite-index subgroup contains a multiple of every lattice vector. Use one nontrivial charge lattice and the same extremality convention. | [2201.08380v2](https://arxiv.org/abs/2201.08380v2) |
| [W04](#w04) → [W25](#w25) | Coverage of all nonzero sites includes the primitive generator on each rational ray. | [W04](#w04) |
| [W07](#w07) → [W01](#w01) | A superextremal lightest charged particle is an electric witness. | [W07](#w07) |
| [W25](#w25) → [W01](#w01) | A superextremal smallest-charge particle is also a witness. | [W25](#w25) |
| [W26](#w26) → [W01](#w01) | A particle below the black-hole threshold satisfies the weaker existence requirement. | [W26](#w26) |
| [W03](#w03) → [W01](#w01) | For a single Abelian factor with antiparticles and an attained extremal support value, covering the unit interval supplies a superextremal state. | [1402.2287v2](https://arxiv.org/abs/1402.2287v2) |
| [S02](#s02) + [S03](#s03) → [S04](#s04) | For compact gauge groups in the cited setting, exclude all the relevant topological operators, including non-invertible ones. Ordinary group-like one-form symmetry alone can miss representations. | [2104.07036v2](https://arxiv.org/abs/2104.07036v2) |
| [G03](#g03) → [G04](#g04) | An actually finite total volume bounds every ball. This uses the unregulated metric version. | [2412.03640v3](https://arxiv.org/abs/2412.03640v3) |
| [G10](#g10) → [G09](#g09) | At most one geodesic for all pairs includes the asymptotic pairs on the same marked space. | [2405.11611v3](https://arxiv.org/abs/2405.11611v3) |
| [G12](#g12) → [G11](#g11) | A common bound on the number of massless fields covers each regular theory in that class. | [G12](#g12) |
| [G17](#g17) → [G16](#g16) | Apply the common complexity bound to a single theory above the fixed positive cutoff. | [2601.18863v3](https://arxiv.org/abs/2601.18863v3) |
| [G17](#g17) → [G15](#g15) | The theory-space part of the sharp complexity proposal gives ordinary definability on that same cutoff domain. | [2601.18863v3](https://arxiv.org/abs/2601.18863v3) |
| [D03](#d03) → [D01](#d01) | The sharpened rate has a positive lower bound in fixed dimension greater than two. | [2206.04063v1](https://arxiv.org/abs/2206.04063v1) |
| [D07](#d07) → [D03](#d03) | Integrate the projected logarithmic slope along a unit-speed escaping geodesic for the same tower, using the decay-bound formulation of D03. | [2308.01331v1](https://arxiv.org/abs/2308.01331v1) |
| [D06](#d06) + [D07](#d07) → [D05](#d05) | Density gives the lower support bound by continuity on directions for bounded tower gradients. This yields containment in the closed convex hull. In maximal supergravity D06 and D07 hold for eventually shortest geodesics, which is enough for this step. | [2308.01331v1](https://arxiv.org/abs/2308.01331v1) |
| [D08](#d08) → [D03](#d03) | Take the maximum worldvolume dimension to be one, in the particle-tower case. | [2407.20316v1](https://arxiv.org/abs/2407.20316v1) |
| [E01](#e01) → [E02](#e02) | If the full kinetic term comes from the same tower loops in the same prescription, their sum gives the leading scaling. | [2212.03908v2](https://arxiv.org/abs/2212.03908v2) |
| [F14](#f14) → [F13](#f13) | Uniform finite-index support gives infinitely many multiples on every eligible rational ray. The particle interpretation must be the same. | [2108.08309v1](https://arxiv.org/abs/2108.08309v1) |
| [F05](#f05) → [F04](#f04) | A strict positive linear cost for generic full stabilization implies a linear lower bound on that subclass alone. | [2010.10519v3](https://arxiv.org/abs/2010.10519v3) |
| [L01](#l01) → [L02](#l02) | Restrict string universality to six dimensions and eight supercharges. | [0906.0987v4](https://arxiv.org/abs/0906.0987v4) |
| [A02](#a02) → [A01](#a01) | The exponent one half is positive. This implication applies to the supersymmetric sequences covered by A02. | [1906.05225v2](https://arxiv.org/abs/1906.05225v2) |
| [A07](#a07) → [A06](#a06) | An instability principle for every non-supersymmetric vacuum includes non-supersymmetric AdS vacua. | [2102.01111v2](https://arxiv.org/abs/2102.01111v2) |
| [C02](#c02) → [C03](#c03) → [C01](#c01) | The gradient alternative suffices for the disjunction. At a smooth positive minimum the gradient vanishes and the Hessian has no negative eigenvalue. Assume a complete field set and positive constants. | [1810.05506v2](https://arxiv.org/abs/1810.05506v2) |
| [C04](#c04) → [C03](#c03) | For normalized gradient norm x and least normalized Hessian eigenvalue y, x^q − ay ≥ b with fixed positive a and b implies x^q ≥ b/2 or y ≤ −b/(2a). The refined bound must allow these constants. | [1811.08889v2](https://arxiv.org/abs/1811.08889v2) |
| [C06](#c06) → [C05](#c05) | The strong slope threshold is positive. Match the asymptotic region, gradient definition and normalization. | [2306.17213v5](https://arxiv.org/abs/2306.17213v5) |

**Where the arrows stop.** W05 does not give W04, as the orbifold example shows. WGC extremality and repulsive force differ in the presence of [massless scalar exchange](https://arxiv.org/abs/1906.02206v2). A finite-volume quotient need not have finite diameter. D03’s asymptotic slope does not specify D02’s onset scale. A02 by itself need not control the Kaluza–Klein gap in A04 if another tower is light. A positive maximum can violate C02 while satisfying C03. F01 at each fixed norm gives no growth bound as the norm varies, as our F20 example demonstrates.

## Conjecture status and sources

| Assessment | Entries |
| --- | ---: |
| Unsolved | 52 |
| Debated | 36 |
| Partial | 47 |
| Disproved | 7 |
| Disproved here (draft) | 11 |
| Disproved here (submitted) | 1 |
| Proved here (draft) | 2 |
| Challenged | 1 |
| Counterexamples reported | 2 |
| Contradicted in preprint | 1 |
| **Total** | **160** |

**Unsolved** means open in the works screened. **Partial** includes conditional arguments, verified subclasses and limited evidence, with the scope indicated in the row. **Debated** flags a formulation or interpretation still in dispute. **Disproved** applies to the version in that row. Reported counterexamples, conflicting preprints and our project draft carry separate labels. A linked source can motivate a follow-up question we formulated ourselves. The [full catalog](CATALOG.md) gives the first check for each question.

[Symmetry, charges and topology](#area-s) · [Weak gravity and extremality](#area-w) · [Moduli geometry and finiteness](#area-g) · [Distance, light towers and strings](#area-d) · [Emergence and the species scale](#area-e) · [Fluxes, stabilization and Calabi–Yau geometry](#area-f) · [String universality and low-dimensional classification](#area-l) · [Anti-de Sitter space, scale separation and stability](#area-a) · [Positive potentials, cosmology and consistency conditions](#area-c)

The three scores in each row give **importance / research fit / approachability**, each out of 10. A 10 for importance means a breakthrough. Approachability rates a first check. Click a title for its source, or see the [full catalog](CATALOG.md) for all references.

<a name="area-s"></a>

### Symmetry, charges and topology

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="s01"></a>S01 | [No global symmetries](https://arxiv.org/abs/1810.05338v2) | **Partial** | 10/6/3 | Consistent quantum gravity has no exact internal global symmetry, including discrete ones. Holographic proofs require boundary hypotheses. *The holographic argument requires a suitable boundary theory.* |
| <a name="s02"></a>S02 | [No higher-form global symmetries](https://arxiv.org/abs/1810.05338v2) | **Partial** | 9/7/5 | Genuine extended operators cannot carry unscreened exact global higher-form charges. *The holographic argument extends to higher forms under its bulk and boundary assumptions.* |
| <a name="s03"></a>S03 | [No non-invertible global symmetries](https://arxiv.org/abs/2610.31749v1) | **Debated** | 9/7/5 | An exact topological defect implementing a non-invertible symmetry must be accounted for by gauging or breaking. The defect definition matters. |
| <a name="s04"></a>S04 | [Charge completeness](https://arxiv.org/abs/1810.05338v2) | **Partial** | 10/8/5 | All charges allowed by the actual compact gauge group occur in the physical spectrum. Composites may count. *Holography gives a long-range case. The global group matters.* |
| <a name="s05"></a>S05 | [Compact gauge group](https://arxiv.org/abs/1810.05338v2) | **Partial** | 9/7/4 | Internal continuous gauge groups in the usual quantum gravity setting are compact. AdS results assume the appropriate boundary symmetry. *The boundary argument requires an additional condition on the CFT.* |
| <a name="s06"></a>S06 | [Magnetic and higher-form completeness](https://arxiv.org/abs/2502.14951v1) | **Unsolved** | 8/8/6 | Every allowed magnetic or higher-form charge has a dynamical carrier of the appropriate dimension. |
| <a name="s07"></a>S07 | [BPS completeness](https://arxiv.org/abs/2108.08309v1) | **Debated** | 9/9/5 | Charges independently allowed to support a supersymmetric state are populated by such states in the relevant chamber. |
| <a name="s08"></a>S08 | [Cobordism conjecture](https://arxiv.org/abs/2008.11729v2) | **Unsolved** | 10/7/4 | The relevant quantum-gravity bordism groups vanish once all physical defects and transitions are included. |
| <a name="s09"></a>S09 | [Dynamical cobordism](https://arxiv.org/abs/2107.09098v2) | **Unsolved** | 7/6/4 | Topological endings should admit physical end-of-space solutions, often at finite spacetime distance with a running scalar. |
| <a name="s10"></a>S10 | [Chern–Weil symmetries](https://arxiv.org/abs/2012.00009v2) | **Unsolved** | 8/7/5 | Characteristic-class currents should be gauged or broken by the full theory. |
| <a name="s11"></a>S11 | [Baby universe hypothesis](https://arxiv.org/abs/2004.06738v3) | **Debated** | 9/4/2 | In the proposed higher-dimensional setting the baby-universe Hilbert space is one-dimensional. |
| <a name="s12"></a>S12 | [Weak coupling for discrete symmetries](https://arxiv.org/abs/2003.09740v2) | **Disproved here (draft)** | 8/7/5 | With a discrete Z_k gauge symmetry the coupling of any U(1) gauge symmetry is proposed to scale as a negative power of k for large k. This fails for seven-brane gauge fields. In AdS5 × S5/Z_k with an O7-plane and four D7-branes the coupling is independent of k in units of the AdS radius and grows as k^(1/6) in Planck units at fixed flux N. Isometry U(1)s in the same theory still obey the proposed scaling. [Derivation](papers/discrete-coupling.pdf) · [Audit and checks](research/s12/README.md) |

<a name="area-w"></a>

### Weak gravity and extremality

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="w01"></a>W01 | [Electric weak gravity (WGC)](https://arxiv.org/abs/2605.03525v1) | **Partial** | 10/8/4 | A long-range Abelian force admits a charged state at or above the relevant black-hole charge-to-mass threshold. Perturbative bosonic string results have limited scope. *The perturbative bosonic string argument is restricted to its worldsheet assumptions.* |
| <a name="w02"></a>W02 | [Magnetic WGC](https://arxiv.org/abs/2612.02568v1) | **Partial** | 10/7/4 | In weakly coupled 4D Einstein–Maxwell theory the effective description breaks down at or below order e times the Planck mass. *The December derivation assumes a gravitational path-integral positivity condition.* |
| <a name="w03"></a>W03 | [Convex hull condition](https://arxiv.org/abs/1906.02206v2) | **Partial** | 9/9/8 | For several Abelian factors, the convex hull of charge-to-mass vectors including antiparticles contains the extremality body. With infinitely many stable species the physical condition requires the boundary point on every quantized charge ray. *Literal containment of every real boundary point can fail by Heidenreich, Reece and Rudelius, footnote 3. [Quantized test and exact nine-dimensional hull](research/w03/README.md) under the protected spectrum inputs. The general rational-direction statement is open.* |
| <a name="w04"></a>W04 | [Full lattice WGC](https://arxiv.org/abs/2502.14951v1) | **Disproved** | 8/9/7 | Every nonzero allowed site supports a superextremal particle. String examples violate the unrestricted statement. |
| <a name="w05"></a>W05 | [Sublattice WGC](https://arxiv.org/abs/2201.08380v2) | **Partial** | 10/9/6 | One finite-index sublattice has a superextremal particle at every nonzero site. *The cited orbifold admits twice every vector.* |
| <a name="w06"></a>W06 | [Tower WGC](https://arxiv.org/abs/2201.08380v2) | **Partial** | 9/9/6 | For each nonzero lattice vector some positive multiple supports a superextremal particle. The multiple may depend on the vector. *Follows for each example satisfying W05, including the even-sublattice example.* |
| <a name="w07"></a>W07 | [Strong or lightest-particle WGC](https://arxiv.org/abs/2201.08380v2) | **Disproved** | 8/7/4 | The lightest charged particle should pass extremality. Orbifold compactifications violate this choice even when the sublattice condition holds. |
| <a name="w08"></a>W08 | [Strict WGC outside supersymmetry](https://arxiv.org/abs/1610.01533v3) | **Unsolved** | 9/7/4 | Extremality saturation should be protected by supersymmetry, with a strict superextremal channel otherwise. |
| <a name="w09"></a>W09 | [Repulsive force conjecture](https://arxiv.org/abs/2004.10768v2) | **Unsolved** | 9/8/5 | Some like-charged states repel or exert zero net force including massless scalar exchange. |
| <a name="w10"></a>W10 | [Higher-form WGC](https://arxiv.org/abs/2006.15154v2) | **Unsolved** | 8/8/5 | A charged extended object meets the appropriate charge-to-tension bound for a form gauge field. |
| <a name="w11"></a>W11 | [Membrane WGC](https://arxiv.org/abs/1610.01533v3) | **Unsolved** | 8/7/5 | Flux-changing membranes meet the domain-wall version of the extremality bound under the specified potential and boundary conditions. |
| <a name="w12"></a>W12 | [Axionic WGC](https://arxiv.org/abs/2605.05305v1) | **Unsolved** | 9/8/5 | Some instanton has action times decay constant at most order its charge in Planck units. |
| <a name="w13"></a>W13 | [Multi-axion WGC and alignment](https://arxiv.org/abs/1402.2287v2) | **Partial** | 8/9/7 | Normalized instanton charge vectors cover every direction with the prescribed convex hull bound. For worldsheet instantons and the Kähler axions of any Calabi–Yau threefold at large volume a preprint proves this from the cubic volume form. *The proof covers Kähler axions at large volume and leading order. Other axions, and whether the instantons contribute to the potential, remain open.* |
| <a name="w14"></a>W14 | [Scalar WGC](https://arxiv.org/abs/1906.02206v2) | **Debated** | 8/7/5 | For a light scalar, some particle has sufficiently strong scalar coupling relative to gravity. |
| <a name="w15"></a>W15 | [Strong scalar WGC](https://arxiv.org/abs/1903.08878v2) | **Debated** | 7/6/6 | A pointwise inequality relates the second through fourth derivatives of a single canonical scalar potential. |
| <a name="w16"></a>W16 | [Non-Abelian WGC](https://arxiv.org/abs/2603.04494v1) | **Unsolved** | 8/8/5 | Superextremal representations populate the appropriate weight lattice or a finite-index subset. |
| <a name="w17"></a>W17 | [Confined monopole explanation](https://arxiv.org/abs/2603.04494v1) | **Partial** | 8/9/8 | Failures of lattice WGC are proposed to accompany confined fractional monopoles. Explicit tree-level spectral bounds cover the Wilson-neutral lattice in all 17 conventional Abelian point-group types; all nine cyclic types have strict primitive twisted-sector bounds. Smooth source tests pass in one resolution. The unmodified tensor class obstructs compact internal membrane networks at the orbifold under the stated hypotheses. A semiclassical argument gives long-lived confined monopoles in a smooth relative of the Reece–Rudelius model. In M-theory at large volume torsion flux gives fractional charges and confined monopoles with dual lattices. The order-seven CHL model has a strict gap for arbitrary collections of free strings at an abelian point and 50 failing charges at a separate enhancement. An order-five symmetry gives a conditional magnetic criterion. An unfluxed D6 orbit passes a relative charge test in a specified model. A smooth type K example separates endpoint flux from meridian measurements. The orbifold points and the general claim remain open. *Paper I establishes the electric bound in the stated class. Paper II gives smooth source identities and an obstruction to ordinary compact membrane networks under a specified tensor equation. Microscopic inflow, wall endpoints, stability and the physical magnetic lattice remain open. In two CHL models the fixed-charge one-string test excludes central quotients. The order-seven interaction assumes prescribed defects. [Scope and priority](W17-CHL-AUDIT.md) The [capped pair](W17-CHL-CAPS-AUDIT.md) has finite energy in a signed defect model. Smooth end trials require extra gauge fields. The [order-seven free thresholds](papers/w17-thresholds.pdf) allow arbitrary numbers of strings at fixed total charge. [Magnetic tests](W17-THRESHOLDS-AUDIT.md) at the mixed point require physical symmetry closure and a finite character group.* |
| <a name="w18"></a>W18 | [Minimal WGC under circle reduction](https://arxiv.org/abs/1509.06374v2) | **Debated** | 8/7/5 | A physical lower radius for circle reduction may let a finite particle spectrum satisfy the reduction test. |
| <a name="w19"></a>W19 | [Asymptotic tower WGC](https://arxiv.org/abs/2208.00009v2) | **Unsolved** | 9/8/5 | At weak gauge coupling a superextremal tower should emerge. Decompactification can change the relevant dimension. |
| <a name="w20"></a>W20 | [AdS weak gravity](https://arxiv.org/abs/2201.08380v2) | **Debated** | 9/6/4 | A charged operator spectrum should permit the appropriate AdS discharge channel. Flat-space mass inequalities have inequivalent translations. |
| <a name="w21"></a>W21 | [CFT charge convexity](https://arxiv.org/abs/2301.08262v3) | **Disproved** | 8/7/6 | A clockwork construction refutes the proposed superadditivity of the minimum dimension on multiples of an order-one charge in general CFTs. |
| <a name="w22"></a>W22 | [Restricted large-charge convexity](https://arxiv.org/abs/2301.08262v3) | **Partial** | 7/8/6 | Which charge projections and large-charge regimes restore the sign bound on the constant term in three-dimensional CFTs? *The projected single-charge bound holds under the stated moduli-space hypotheses.* |
| <a name="w23"></a>W23 | [Black-hole entropy and extremality shifts](https://arxiv.org/abs/2201.08380v2) | **Unsolved** | 8/8/6 | Do consistency conditions on higher-derivative corrections force large extremal black holes toward greater charge-to-mass ratios? |
| <a name="w24"></a>W24 | [Heterotic massless charge semigroup](https://arxiv.org/abs/1804.07322v1) | **Disproved here (draft)** | 7/9/8 | A modular-invariant tree-level supersymmetric heterotic Z3 orbifold has exact holomorphic invariant charge monoid Z^9 plus N_0, anomalous charges 4N_0 and pure anomalous charges 8N_0. The leading massless FI cancellation fails; the anomaly-free projection is a lattice. At the orbifold point the leading anomalous photon mass gives a rank-15 projected spectral bound. A separate smooth Z3 resolution has an explicit rank-nine exceptional flux with global integral Bianchi cancellation and tree-level zero slopes; the internal axion shifts have rank nine and the nonzero universal coupling 24 raises the combined leading Abelian mass rank to ten. The projected orbifold spectral lattice has index 81. These are different backgrounds. [Counterexample and audit](W24-AUDIT.md) · [Projection theorem](research/heterotic.md) |
| <a name="w25"></a>W25 | [Smallest-charge WGC](https://arxiv.org/abs/2201.08380v2) | **Disproved** | 7/8/7 | The primitive charge should have a superextremal particle. In the orbifold example near Eq. (4.31) the odd sector fails while the even sublattice works. |
| <a name="w26"></a>W26 | [Particle WGC below the black-hole threshold](https://arxiv.org/abs/2312.04619v2) | **Unsolved** | 9/7/4 | A non-black-hole particle should satisfy the bound even if small extremal black holes could already satisfy a mild version. |
| <a name="w27"></a>W27 | [Scalar scattering version](https://arxiv.org/abs/2004.12476v2) | **Debated** | 7/7/5 | Leading nonrelativistic scalar interactions should dominate their gravitational counterpart in the proposed comparison. |
| <a name="w28"></a>W28 | [Bound state conjecture](https://arxiv.org/abs/1912.09485v3) | **Debated** | 7/6/5 | A renormalizable theory with heaviest stable particle mass m is conjectured to have no bound state of radius below 1/m in natural units. |

<a name="area-g"></a>

### Moduli geometry and finiteness

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="g01"></a>G01 | [No continuous free parameters (OV 0)](https://arxiv.org/abs/hep-th/0605264v1) | **Unsolved** | 9/7/4 | Continuous choices within a quantum-gravity family arise as scalar expectation values. |
| <a name="g02"></a>G02 | [Infinite diameter (OV 1)](https://arxiv.org/abs/1802.08264v2) | **Unsolved** | 9/9/6 | A positive-dimensional moduli space in the original setting has points arbitrarily far from any base point. |
| <a name="g03"></a>G03 | [Finite moduli volume](https://arxiv.org/abs/2412.03640v3) | **Partial** | 9/9/6 | The physical scalar space at finite Planck scale should have finite volume, with regulator qualifications in the original proposal. *Finite volume holds in arithmetic locally symmetric examples. [Vector sector criterion](research/g04/README.md) under cone covering hypotheses.* |
| <a name="g04"></a>G04 | [Compactifiability](https://arxiv.org/abs/2508.18401v1) | **Unsolved** | 9/9/6 | Metric ball volumes should grow no faster than Euclidean volume in the stated dimension, allowing the proposed subpower slack. |
| <a name="g05"></a>G05 | [Semisimple duality action](https://arxiv.org/abs/2412.03640v3) | **Disproved here (draft)** | 8/10/7 | Delgado et al. propose semisimple charge representations. At T = 9 with nonzero anomaly vector, an internal duality group preserving the Green–Schwarz coupling has semisimple string-charge action only if the image is finite. In the flux-free Schoen example geometric section translations give infinite image at a fixed neutral background. [Proof](papers/semisimple-duality.pdf) · [Audit and checks](research/g05/README.md) |
| <a name="g06"></a>G06 | [Asymptotic negative curvature (OV 3)](https://arxiv.org/abs/2405.11611v3) | **Disproved** | 8/9/7 | The physical scalar curvature was expected to be negative near infinity in dimension above one. Calabi–Yau examples have positive divergence. |
| <a name="g07"></a>G07 | [No minimum-length nontrivial loop (OV 4)](https://arxiv.org/abs/hep-th/0605264v1) | **Disproved** | 7/8/6 | No nontrivial loop in moduli space should have minimal length in its homotopy class. Cecotti notes a failure for a Calabi–Yau moduli space and proposes homology classes. Our draft shows failure for type IIB on (T⁴ × E)/Z₄, where the metric is exact and the duality group acts on one modulus through exactly Γ₀(4). For cycles with several components the homology form holds rationally in all 32 cyclic models with sixteen supercharges and λ = 1. [Proof](papers/minimal-loop.pdf) · [Audit and checks](research/g07/README.md) |
| <a name="g08"></a>G08 | [Contractible marked moduli](https://arxiv.org/abs/2405.11611v3) | **Disproved here (draft)** for the specified charge model | 9/9/5 | Seven hypergeometric charge-marked parameter covers, including the sextic, have free fundamental group of infinite rank. The full all-observables conjecture remains open. [Proof](papers/marked-moduli.pdf) · [Audit and checks](research/g08/README.md) |
| <a name="g09"></a>G09 | [Asymptotic geodesic uniqueness](https://arxiv.org/abs/2405.11611v3) | **Partial** | 8/8/5 | Raman and Vafa ask for at most one geodesic between marked points asymptotically at infinite distance from the interior. This fails in the intrinsic Weil–Petersson metric on the full deformation space of smooth polarized quintics. Both arcs escape while their lengths tend to zero. *The full physical version is open. The mirror-quintic product argument is conditional and the two-parameter flop estimate is local. See also the [global diameter theorem](papers/fibre-diameter.pdf) and its [audit](research/g09/fibre-diameter-audit.md).* [Proof](papers/infinite-distance-geodesics.pdf) · [Audit and checks](research/g09/README.md) |
| <a name="g10"></a>G10 | [Unique shortest path](https://arxiv.org/abs/2405.11611v3) | **Disproved here (draft)** | 9/8/5 | Raman and Vafa ask for at most one geodesic and exactly one shortest path. The marked mirror-quintic vector factor admits two smooth geodesics with the same endpoints. In its completion a smooth geodesic can tie for shortest with a path through the conifold tip. [Proof](papers/conifold-geodesics.pdf) · [Audit and checks](research/g10/README.md) |
| <a name="g11"></a>G11 | [Finitely many massless fields](https://arxiv.org/abs/2509.02632v1) | **Partial** | 9/8/5 | A fixed gravitational effective theory at a regular point has finitely many independent massless fields. *Controlled compactifications with finite cohomology give restricted examples.* |
| <a name="g12"></a>G12 | [Uniform spectrum bounds](https://arxiv.org/abs/2507.20949v1) | **Partial** | 10/9/5 | For a fixed dimension and supersymmetry class, massless field counts should be bounded across theories. Six-dimensional arguments use extra inputs. *See L03 for two different sets of six-dimensional inputs.* |
| <a name="g13"></a>G13 | [Finite landscape at fixed cutoff](https://arxiv.org/abs/2601.18863v3) | **Unsolved** | 10/9/4 | At fixed dimension and positive cutoff in Planck units only finitely many inequivalent effective families should remain after the stated restrictions. |
| <a name="g14"></a>G14 | [Tameness of fields and couplings](https://arxiv.org/abs/2206.00697v1) | **Partial** | 10/10/6 | Valid scalar domains and coupling maps should be definable in an appropriate o-minimal structure. Period maps provide a controlled case. *Definable period maps give a class of examples.* |
| <a name="g15"></a>G15 | [Tameness of theory space](https://arxiv.org/abs/2112.06995v3) | **Unsolved** | 9/10/5 | The allowed family of effective theories itself should have a definable parameterization under the cutoff assumptions. |
| <a name="g16"></a>G16 | [Local finite complexity](https://arxiv.org/abs/2601.18863v3) | **Unsolved** | 8/9/6 | A consistent effective theory admits a description with finite complexity in a sharply o-minimal structure. |
| <a name="g17"></a>G17 | [Uniform finite complexity](https://arxiv.org/abs/2601.18863v3) | **Unsolved** | 9/9/5 | In fixed dimension at a fixed positive cutoff, theory-space complexity and the complexity of two-derivative descriptions admit common bounds. |
| <a name="g18"></a>G18 | [Tame amplitudes and correlators](https://arxiv.org/abs/2210.10057v2) | **Partial** | 8/9/6 | Which amplitudes and correlation functions remain definable after integration, continuation or resummation? *The perturbative result treats each fixed loop order in renormalizable theories.* |
| <a name="g19"></a>G19 | [Finite quantum-gravity amplitudes](https://arxiv.org/abs/2412.03640v3) | **Debated** | 9/7/3 | Finiteness of appropriately compactified amplitudes could underlie spectrum and duality constraints. |
| <a name="g20"></a>G20 | [Special geometry structure criterion](https://arxiv.org/abs/2102.03205v3) | **Unsolved** | 8/10/6 | When does a candidate special Kähler system have the arithmetic monodromy and period structure required for quantum gravity? |
| <a name="g21"></a>G21 | [Graviphoton theta problem](https://arxiv.org/abs/1808.03483v1) | **Disproved here (draft)** | 8/10/7 | Cecotti and Vafa propose that the integral period lattice of every rigid Calabi–Yau threefold has real modular invariant. G21 III gives a proposed counterexample with Hodge numbers (30,0) and nonreal j. [G21 III](papers/graviphoton-kummer.pdf) · [Audit and deposit](research/g21-iii-audit.md) · [Certificate](research/g21-iii/) · [Earlier class results](research/g21-extension.md) |
| <a name="g22"></a>G22 | [Supersymmetric protection](https://arxiv.org/abs/2004.06929v1) | **Unsolved** | 8/9/5 | Exact protection beyond manifest supersymmetry should trace to a higher-supersymmetry theory. |

<a name="area-d"></a>

### Distance, light towers and strings

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="d01"></a>D01 | [Swampland distance (OV 2)](https://arxiv.org/abs/2508.18401v1) | **Partial** | 10/10/6 | At infinite geodesic distance in moduli space a tower has characteristic mass falling exponentially in Planck distance with positive rate. *Locally symmetric results assume compactifiability and spectrum conditions. The [G09 follow-up](papers/fibre-diameter.pdf) gives an exponential bound for ordered scalar eigenfrequencies in fixed-polarization algebraic families. Quantum stability remains open.* |
| <a name="d02"></a>D02 | [Refined distance conjecture](https://arxiv.org/abs/2108.00021v2) | **Debated** | 9/8/5 | Exponential lightening becomes effective within order-one Planck distance. A large prefactor can postpone a light tower. |
| <a name="d03"></a>D03 | [Sharpened distance conjecture](https://arxiv.org/abs/2004.10768v2) | **Partial** | 10/9/6 | Along each qualifying asymptotic geodesic in d dimensions a tower has decay rate at least 1/√(d−2) in canonical units. *Examples and asymptotic bounds depend on the tower and normalization.* |
| <a name="d04"></a>D04 | [Convex hull distance conjecture](https://arxiv.org/abs/2405.20332v1) | **Unsolved** | 9/9/7 | Projected tower gradients must cover the required set of asymptotic directions, constraining curved scalar trajectories. |
| <a name="d05"></a>D05 | [Tower scalar WGC](https://arxiv.org/abs/2308.01331v1) | **Partial** | 9/9/7 | At each point the closed convex hull of negative log-mass gradients of towers contains the ball of radius 1/√(d−2). This holds in the vector multiplet directions for M-theory on every Calabi–Yau threefold, with M2-branes on holomorphic curves, and the radius is attained for K3 and abelian fibrations. *Proved in the vector multiplet directions of M-theory on Calabi–Yau threefolds. Hypermultiplet directions, quantum BPS indices and other compactifications remain open. [Proof](papers/tower-scalar.pdf)* [Proof](papers/tower-scalar.pdf) · [Audit and checks](research/d05/README.md) |
| <a name="d06"></a>D06 | [Dense infinite-distance directions](https://arxiv.org/abs/2308.01331v1) | **Disproved here (draft)** | 8/9/6 | At each point the directions of geodesics reaching infinite distance are proposed to be dense. This is true for locally symmetric moduli spaces. It fails with eight supercharges: for some Calabi–Yau threefolds the vector multiplet space of M-theory has finite diameter. In the full moduli space it fails if geodesics end where a P² shrinks at finite distance. [Derivation](papers/dense-directions.pdf) · [Audit and checks](research/d06/README.md) |
| <a name="d07"></a>D07 | [Tower alignment](https://arxiv.org/abs/2308.01331v1) | **Disproved here (submitted)** | 8/9/6 | In maximal supergravity (4 ≤ d ≤ 9) every eventually minimizing ray admits a fixed half-BPS tower at constant rate at least 1/√(d−2). Divergence alone allows winding. In d = 9 the BPS failure fraction is exactly 7√2/16 and the strong two-ray statement fails geometrically. For d = 4–8 a positive tower gap on compact sets suffices for a divergent ray defeating every positive rate. Prescribed-speed all-tower examples use additional spectral input. [Proof](papers/tower-alignment.pdf) · [Hexagon 2612.10240](https://hexagonmath.org/2612.10240) · [Audit and checks](research/d07/README.md) |
| <a name="d08"></a>D08 | [Brane distance conjecture](https://arxiv.org/abs/2407.20316v1) | **Partial** | 8/8/5 | At infinite distance, for each allowed worldvolume cutoff p, a particle tower or fundamental brane of dimension at most p should lighten at rate at least 1/√(d−p−1). *Sharp two-point bounds for Kähler volumes and fixed numerical classes on eventually minimizing rays in a finite rational nef cone. The physical spectrum and general geodesics remain open.* [Geometric bounds](papers/brane-distance.pdf) · [Audit and checks](research/d08/README.md) |
| <a name="d09"></a>D09 | [Distance beyond moduli](https://arxiv.org/abs/2012.00034v1) | **Debated** | 8/8/4 | Which paths lifted by a potential admit a physical distance and an exponentially light tower? |
| <a name="d10"></a>D10 | [Generalized distance in configuration space](https://arxiv.org/abs/2212.06169v2) | **Debated** | 8/7/4 | Metric and flux deformations may support a distance principle beyond ordinary scalar moduli. |
| <a name="d11"></a>D11 | [Emergent string conjecture](https://arxiv.org/abs/2309.10024v2) | **Partial** | 10/9/5 | An infinite-distance limit is decompactification or a limit with a weakly coupled asymptotically tensionless critical string in a suitable dual frame. *The Kähler limits studied include M-theory and type IIA on Calabi–Yau threefolds.* |
| <a name="d12"></a>D12 | [Distant axionic string](https://arxiv.org/abs/2210.10797v2) | **Unsolved** | 9/9/6 | Every suitable 4D minimal supersymmetric infinite-distance end can be reached by an effective axionic string flow. |
| <a name="d13"></a>D13 | [Integral weight](https://arxiv.org/abs/2210.10797v2) | **Unsolved** | 8/9/7 | Along those flows the leading tower mass squared scales as an integral power of tension. The stronger version restricts weights to 1, 2 or 3. |
| <a name="d14"></a>D14 | [Moduli-space Laplacian spectrum](https://arxiv.org/abs/2607.20603v1) | **Unsolved** | 8/9/6 | Leading light tower masses are proposed asymptotic Laplacian eigenfunctions with quantized eigenvalues. |
| <a name="d15"></a>D15 | [Stable monodromy towers](https://arxiv.org/abs/1811.02571v3) | **Disproved here (draft)** | 9/10/7 | Do infinite light charge orbits in Calabi–Yau degenerations yield infinitely many populated stable one-particle states? For BPS states not in general. On every threefold with h¹¹ ≥ 2 some infinite light D2–D0 orbits carry no BPS state at large volume, and for K3 × E some carry none at any point. The orbit whose curve class is a multiple of L² for the ample class L of the limit is populated by stable sheaves at every step. [Proof](papers/orbit-population.pdf) · [Audit and checks](research/d15/README.md) |
| <a name="d16"></a>D16 | [Multi-parameter distance limits](https://arxiv.org/abs/2206.00697v1) | **Proved here (draft)** | 9/10/7 | Can a finite list of towers cover all allowed paths and faces with uniform asymptotic estimates? Yes at the level of charges, for the complex structure moduli of Calabi–Yau varieties. Finitely many integral charges have central charge at most C·exp(−Δ/√2) at every point, with sharp exponent for threefold Hodge norms. Sector lists contain all shortest vectors on bounded angular branches. [Proof](papers/finite-towers.pdf) · [Audit and checks](research/d16/README.md) |
| <a name="d17"></a>D17 | [CFT distance conjecture](https://arxiv.org/abs/2405.00674v2) | **Partial** | 10/8/5 | The higher-dimensional CFT distance conjecture links infinite distance to higher-spin symmetry and exponential gap closure. A two-dimensional analog is proved in the gap-closing direction. *The two-dimensional result concerns a closing operator gap.* |
| <a name="d18"></a>D18 | [CFT sharp rate at large central charge](https://arxiv.org/abs/2608.28333v2) | **Counterexamples reported** | 8/8/6 | A uniform sharpened rate across all large-central-charge sequences faces reported Class S violations at fixed rank and growing quiver size. |
| <a name="d19"></a>D19 | [Class S diameter prediction](https://arxiv.org/abs/2610.19707v1) | **Contradicted in preprint** | 9/9/8 | The proposed O(√g) Weil–Petersson diameter is incompatible with Wu’s Ω(√g log g) bound. The physical transfer is D20. [Comparison](NOTES.md#class-s-diameter) |
| <a name="d20"></a>D20 | [Class S physical field range](https://arxiv.org/abs/2610.19707v1) | **Unsolved** | 9/9/7 | Does a controlled region inherit long distances in the physical metric as genus and rank grow? |
| <a name="d21"></a>D21 | [Black-hole entropy distance](https://arxiv.org/abs/2011.12331v2) | **Unsolved** | 8/8/5 | Large entropy can correspond to infinite distance in a space of black-hole geometries with a light tower. |
| <a name="d22"></a>D22 | [Gravitino distance](https://arxiv.org/abs/2104.08288v3) | **Unsolved** | 8/7/5 | A continuously vanishing gravitino mass in the proposed setting is accompanied by a tower with power-law mass scaling. |
| <a name="d23"></a>D23 | [Massive spin-two conjecture](https://arxiv.org/abs/2311.00022v1) | **Debated** | 7/5/4 | A parametrically light massive spin-two field forces a mass-dependent cutoff and additional states. |
| <a name="d24"></a>D24 | [Ricci or gradient flow distance](https://arxiv.org/abs/1910.00453v3) | **Debated** | 7/7/4 | An infinite-distance fixed point along a suitable geometric flow should be accompanied by a light tower. |
| <a name="d25"></a>D25 | [Local distance conjecture](https://arxiv.org/abs/1910.04804v1) | **Unsolved** | 8/7/5 | Large localized scalar excursions in asymptotically flat space are bounded logarithmically by the size in cutoff units. |

<a name="area-e"></a>

### Emergence and the species scale

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="e01"></a>E01 | [Strong emergence](https://arxiv.org/abs/2607.04602v2) | **Debated** | 10/8/4 | Infrared kinetic terms arise entirely by integrating out towers up to the gravitational cutoff, with no independent bare term in the proposed prescription. |
| <a name="e02"></a>E02 | [Weak emergence](https://arxiv.org/abs/1802.08264v2) | **Partial** | 9/9/6 | Tower loops reproduce the leading parametric scaling of couplings or moduli metrics. *Tower-loop examples give scaling tests within a fixed prescription.* |
| <a name="e03"></a>E03 | [Species scale](https://arxiv.org/abs/2212.03908v2) | **Partial** | 10/7/5 | The gravitational cutoff is of order the Planck scale divided by N raised to 1/(d−2), counting the relevant species below that cutoff. *The cutoff definition affects comparisons of thresholds.* |
| <a name="e04"></a>E04 | [Species gradient bound](https://arxiv.org/abs/2310.07213v2) | **Partial** | 8/8/6 | The logarithmic slope of the species scale remains bounded in Planck units even away from infinity. The sharp form, with squared slope at most 1/(d−2) at every point, fails in six dimensions at every point of the tensor moduli space with ten or more tensor multiplets, if the scale is read off from the protected R² term. *The sharp constant 1/(d−2) is excluded for the scale defined by protected R² terms. The bound with an unspecified constant, and other definitions of the scale, remain open. [Proof](papers/species-slope.pdf)* [Derivation](papers/species-slope.pdf) · [Audit and checks](research/e04/README.md) |
| <a name="e05"></a>E05 | [Species scale distance](https://arxiv.org/abs/2306.16450v2) | **Unsolved** | 8/8/6 | At infinite distance the cutoff decays exponentially with dimension-dependent upper and lower rate bounds. |
| <a name="e06"></a>E06 | [Universal tower–species relation](https://arxiv.org/abs/2405.20332v1) | **Unsolved** | 9/9/7 | At an asymptotic limit the metric inner product of the log gradients of leading mass and species scale tends to 1/(d−2). |
| <a name="e07"></a>E07 | [Realizability of tower polytopes](https://arxiv.org/abs/2405.20332v1) | **Partial** | 8/9/8 | Which combinations allowed by the conditional classification arise from actual duality frames? *[All ranks](research/e07/classification.md) give 826 fixed frame geometries. The [pair tests](research/e07/section-theorem.md) select 115 good torus sections in dimensions three through nine and the two ten-dimensional string segments. Necessity outside the torus setting remains open.* |
| <a name="e08"></a>E08 | [BPS desert](https://arxiv.org/abs/2112.11467v1) | **Unsolved** | 8/9/6 | The maximal BPS gap falls faster with massless multiplicity than naive species scaling suggests in the proposed families. |
| <a name="e09"></a>E09 | [Operational definition of the cutoff](https://arxiv.org/abs/2405.00083v2) | **Debated** | 8/8/5 | When do the loop breakdown, higher-derivative and black-hole definitions agree parametrically? |

<a name="area-f"></a>

### Fluxes, stabilization and Calabi–Yau geometry

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="f01"></a>F01 | [Finiteness of flux vacua](https://arxiv.org/abs/2112.06995v3) | **Partial** | 10/10/7 | For bounded tadpole and fixed compactification data, do physically distinct isolated vacua form a finite set after duality? Self-dual Hodge loci give a controlled case. *The fixed-norm self-dual theorem controls components and finite fibers.* |
| <a name="f02"></a>F02 | [Effective counts for self-dual fluxes](https://arxiv.org/abs/2601.18863v3) | **Partial** | 9/10/8 | Can one compute useful bounds on components and isolated vacua as the allowed norm grows in a specified family? *[Legendre counts](research/f02/README.md) include full primitive fourth cohomology of all one- and two-parameter products of four Legendre curves. These are marked self-dual counts. More parameters, projected counts and general effective bounds remain open.* |
| <a name="f03"></a>F03 | [Semialgebraicity of self-dual loci](https://arxiv.org/abs/2112.06995v3) | **Disproved here (draft)** | 8/10/6 | Self-duality can fail to be semialgebraic both in the algebraic flat bundle and after projection. A real slice of the square-two projection for a product of Legendre curves has no open arc definable in the real exponential field. [Marked theorem](papers/self-dual-semialgebraicity.pdf) · [Projection](papers/projected-flux.pdf) |
| <a name="f04"></a>F04 | [Tadpole conjecture, linear cost](https://arxiv.org/abs/2401.00470v2) | **Unsolved** | 10/10/6 | In large families the induced charge Q should grow at least linearly with the number of stabilized moduli under the relevant genericity assumptions. |
| <a name="f05"></a>F05 | [Tadpole obstruction to full stabilization](https://arxiv.org/abs/2401.00470v2) | **Unsolved** | 10/9/5 | At generic large complex-structure dimension the required F-theory charge is proposed to exceed the asymptotic budget near one quarter per modulus. |
| <a name="f06"></a>F06 | [Numerical tadpole bound in type IIB](https://arxiv.org/abs/2407.16758v2) | **Disproved** | 8/10/9 | Extending r/Q < 3/2 to partial stabilization at the non-geometric 2⁶ Fermat point fails. Becker et al. give 68/20. Our exact check gives maximum 17/5 through six nonzero terms at τ = i. [Four terms](TADPOLE.md) · [Five terms](FIVE-TERM.md) · [Six terms and minimum charge](research/referee-f06.md) |
| <a name="f07"></a>F07 | [Higher-order stabilization](https://arxiv.org/abs/2407.16758v2) | **Unsolved** | 9/10/7 | How does the tadpole cost change when massless directions are obstructed at higher order? [Non-isolation theorem](papers/fermat-curve.pdf) |
| <a name="f08"></a>F08 | [Massless Minkowski conjecture](https://arxiv.org/abs/2612.19035v1) | **Counterexamples reported** | 9/9/7 | The broad claim that every supersymmetric Minkowski vacuum retains a massless modulus faces non-geometric constructions. The classical geometric scope differs. |
| <a name="f09"></a>F09 | [Certified flux counts near a boundary](https://arxiv.org/abs/2607.20777v1) | **Unsolved** | 8/10/7 | Can one bound the error in the number and multiplicity of vacua found with truncated periods? |
| <a name="f10"></a>F10 | [Finiteness of Calabi–Yau threefold types](https://arxiv.org/abs/2010.09769v2) | **Partial** | 10/9/4 | Are there only finitely many deformation types of smooth projective Calabi–Yau threefolds in the chosen strict class? *Boundedness up to codimension one is known in elliptic settings with section and bounded index.* |
| <a name="f11"></a>F11 | [Morrison–Kawamata cone conjecture](https://arxiv.org/abs/2212.10573v2) | **Unsolved** | 9/10/6 | Does the appropriate automorphism or birational group admit a rational polyhedral fundamental domain on the effective nef or movable cone? |
| <a name="f12"></a>F12 | [BPS black-hole cone](https://arxiv.org/abs/2108.08309v1) | **Proved here (draft)** | 9/10/6 | For a fixed BPS orientation in the two-derivative spherical single-centre ansatz, the flow from every vacuum has a regular positive-area horizon with the scalar interior throughout and at the horizon exactly for interior charges of the dual effective cone. The geometric theorem uses Lehmann and Xiao. [Proof](papers/black-hole-cone.pdf) · [Audit and checks](research/f12/README.md) |
| <a name="f13"></a>F13 | [Holomorphic curve towers](https://arxiv.org/abs/2108.08309v1) | **Partial** | 9/10/7 | Does every nonzero integral charge in the dual effective cone have a multiple represented by a holomorphic curve? For interior charges q, every positive multiple of some Nq has a smooth connected representative on the original threefold. *[Positive-volume walls](research/f13/wall.md) admit smooth towers. [All rays](research/f13/boundary.md) admit maps from smooth curves under the movable covering assumption. Connected reduced curves can fail.* [Proof](papers/curve-towers.pdf) · [Audit and checks](research/f13/README.md) |
| <a name="f14"></a>F14 | [Finite-index curve support](https://arxiv.org/abs/2108.08309v1) | **Partial** | 9/10/6 | Can one finite index work on the entire dual cone? A common index gives smooth connected representatives on any closed cone of interior directions. For Mori dream spaces it gives effective cycles with connected support on the whole cone. *[One index on the closed cone](research/f13/boundary.md) follows for connected effective cycles assuming Li’s two covering assertions. Independent audit pending. [Proof](papers/curve-towers.pdf)* |
| <a name="f15"></a>F15 | [Moore attractor arithmeticity](https://arxiv.org/abs/2009.12650v2) | **Partial** | 9/10/5 | Which Calabi–Yau attractors admit a number-field model? Shimura cases and conditional higher-dimensional counterexamples constrain a blanket claim. *Under comparison theorems, a polarized Calabi–Yau threefold attractor has a number-field model exactly in rank two. Other charge conditions in higher dimension have different scope.* |
| <a name="f16"></a>F16 | [Special coordinates at attractors](https://hexagonmath.org/2612.01933v2) | **Partial** | 9/10/6 | When do normalized period coordinates at an attractor have algebraic values? *The rank-one symmetry lemma is unconditional. The classification of projected period fields uses joint comparison on the threefold and its conjugate.* |
| <a name="f17"></a>F17 | [Rank-two attractor counting and finiteness](https://arxiv.org/abs/2107.08838v4) | **Partial** | 9/10/6 | When are rank-two points finite outside special subfamilies without fixing the charge discriminant? Our draft counts them: O(X^ε) points of discriminant at most X at level three outside special subvarieties, in particular on every one-parameter family with full symplectic monodromy. *The subpolynomial count is unconditional under the stated level hypothesis. The symmetric cube over Y(3) tests the dense case. Finiteness outside positive-dimensional strict special subvarieties now has a conditional dimension test, including unconditional horizontal and orbit bounds.* [Counting theorem](papers/rank-two-attractors.pdf) |
| <a name="f18"></a>F18 | [Integral charge descent](https://hexagonmath.org/2612.04662v1) | **Partial** | 8/10/7 | Which attractor charge lattices or discriminants survive Galois conjugation of a model? Our draft shows that the charge discriminant and the whole integral charge lattice survive whenever the charge-plane projector is absolute Hodge. Only the Hodge metric can move, through an ideal class at CM points. Our cube-law note proves that conjugation over K moves that class by the inverse cube of the Artin class, under an extra abelian-type hypothesis (AT); the Proposition 4 hypotheses alone do not suffice for the argument. *Our draft proves descent of the discriminant and of the integral lattice. It is unconditional for products of singular K3 surfaces with CM elliptic curves and their free quotients, and assumes the absolute Hodge property of the charge plane in general. A conditional follow-up derives this property and (AT) from degree-three comparison inputs.* [Descent theorem](papers/charge-descent.pdf) |
| <a name="f19"></a>F19 | [Connectivity of flux sectors](https://arxiv.org/abs/2612.22035v1) | **Unsolved** | 8/9/5 | When can distinct quantized vacua be joined through open-string field space or controlled topology change? |
| <a name="f20"></a>F20 | [Isolated Hodge pairs, Grimm–Monnee 1](papers/isolated-hodge.pdf) | **Disproved here (draft)** | 9/10/9 | Our revised draft disproves the Grimm–Monnee subpolynomial pair bound. Six disjoint planes give square-root growth or greater along a sequence. The full lattice gives exponent 1749/2 at L = 288n. |
| <a name="f21"></a>F21 | [Sharp flux complexity, Grimm–Monnee 2](https://arxiv.org/abs/2209.10972v2) | **Partial** | 9/10/6 | Self-dual flux loci should admit sharp o-minimal descriptions with format O(h^(3,1)) and degree polynomial in the tadpole limit. *For fixed elliptic tensor variations we obtain marked bounds for one elliptic variable and projected bounds for independent products. General marked sharp definability and family-uniform format remain open. Independent review pending.* |
| <a name="f22"></a>F22 | [Hodge tadpole, Grimm–Monnee 3](https://arxiv.org/abs/2311.09295v3) | **Unsolved** | 9/10/7 | Above dimension thresholds C₁ and C₂L, every component of the Hodge locus with norm at most L should have positive dimension, with prescribed uniformity. |
| <a name="f23"></a>F23 | [Hodge conjecture for fourfold fluxes](https://arxiv.org/abs/1708.04284v1) | **Partial** | 10/10/4 | Are rational (2,2) flux classes on smooth projective fourfolds represented by rational combinations of algebraic cycles? *The noninvariant projector uses Zheng’s comparisons. Transport leaves three non-Fermat candidates in the tested rational range. The vertical surface obstruction on every smooth nonzero Dwork sextic leaves dominant surfaces, general fourfolds and independent review open.* |
| <a name="f24"></a>F24 | [Hodge-theoretic Zilber–Pink](https://arxiv.org/abs/1005.1733v1) | **Partial** | 10/10/5 | Can one control atypical special subvarieties including isolated points relevant to flux and attractor loci? *The global Dwork parameter count is subpolynomial. At physical budget at most three real sixth powers of the coefficient support even mixed solutions. Exact centres use comparison or algebraic projections. Non-Fermat existence and independent review remain open.* |

<a name="area-l"></a>

### String universality and low-dimensional classification

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="l01"></a>L01 | [String lamppost principle](https://arxiv.org/abs/2303.13585v2) | **Partial** | 10/8/3 | Every consistent quantum gravity should have a string or M-theory realization. Arguments above six dimensions use supersymmetry and classification inputs. *The argument above six dimensions uses supersymmetry and classification inputs.* |
| <a name="l02"></a>L02 | [Six-dimensional string universality](https://arxiv.org/abs/2411.19155v3) | **Unsolved** | 10/9/5 | Every consistent 6D theory with eight supercharges should have a string construction. |
| <a name="l03"></a>L03 | [Sharp 6D tensor and rank caps](https://arxiv.org/abs/2507.06295v1) | **Partial** | 9/9/7 | A tensor-branch argument gives T ≤ 193 and gauge rank ≤ 480. Which inputs suffice for sharp bounds? *The [negative-square certificate](research/l04/negative.md) recovers 193 with the listed spectrum, string and incidence tests and derives the matter inequality, including higher products. The [tree energy proof](research/l03/README.md) gives sharp rank and total caps for classical rows, including the [extension to uncharged sites](research/l03/unpaired.md) using an unpaired current bound. The [minimal cluster model](research/l03/clusters.md) has sharp maxima of 296 for rank and 489 for rank plus tensors. The [joint proof](research/l03/joint.md) combines both families on separate supports. Enhancements within exceptional supports and the general reduction remain open.* |
| <a name="l04"></a>L04 | [Six-dimensional anomaly certificates](https://arxiv.org/abs/2411.19155v3) | **Partial** | 8/10/8 | How much can the weaker tensor cap be improved by adding explicit probe-string constraints to the anomaly optimization? *Our explicit T=3003 anomaly embedding admits neutral and factor-covering numerical null probes; the sharp neutral threshold is 134 blocks. A candidate with three level-one E8 factors would violate unitarity if realized as a BPS string. Under extra [decomposition, adjunction and neighbor tests](research/l04/probe.md) we derive a conditional cap of 1939 across mixed counts. The [mixed local model](research/l04/attachments.md) attains a sharp 193 with arbitrary-multiplicity attachment sites. Reduction of general matter spectra remains open. [Proof and exact checks](L04-ANOMALY-CERTIFICATES.md)* [Geometric restriction](research/referee-l04.md) |
| <a name="l05"></a>L05 | [Abelian rank and charge bounds](https://arxiv.org/abs/1110.5916v3) | **Partial** | 8/9/6 | What are the sharp allowed Abelian ranks and primitive charges in 6D, including exceptional tensor sectors? *Probe-string bounds require hypotheses on the tensor sector.* |
| <a name="l06"></a>L06 | [Hodge bounds for elliptic threefolds](https://arxiv.org/abs/2507.06295v1) | **Partial** | 9/9/5 | Can one establish the proposed h^(1,1) ≤ 491 for the relevant elliptic threefolds from geometry with explicit assumptions? *The physical deduction uses the six-dimensional spectrum bounds.* |
| <a name="l07"></a>L07 | [Rational worldsheet realizations](https://arxiv.org/abs/2603.17713v2) | **Unsolved** | 8/8/5 | Which allowed 6D spectra admit a rational worldsheet description with consistent current algebra extensions? |

<a name="area-a"></a>

### Anti-de Sitter space, scale separation and stability

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="a01"></a>A01 | [AdS distance conjecture](https://arxiv.org/abs/1906.05225v2) | **Unsolved** | 10/8/4 | As the negative cosmological constant approaches zero in Planck units a tower becomes light as a positive power of its magnitude. |
| <a name="a02"></a>A02 | [Strong AdS distance](https://arxiv.org/abs/2612.22035v1) | **Debated** | 10/8/4 | Supersymmetric sequences should have a tower at the inverse AdS radius, corresponding to exponent one half. Proposed scale-separated families test this. |
| <a name="a03"></a>A03 | [Discrete refinement of strong AdS distance](https://arxiv.org/abs/2003.09740v2) | **Disproved here (draft)** | 8/8/5 | Supersymmetric AdS4 vacua with a Z_k symmetry for domain walls are proposed to have squared Kaluza–Klein scale of order k times the cosmological constant for large k. This fails for M-theory on AdS4 × S7/Z_k. Five-branes on the torsion three-cycle carry an exact Z_k charge, and the first massive graviton has squared mass 4/3 of the absolute cosmological constant for every k ≥ 3. An N=1 family on the squashed sphere behaves the same way. [Derivation](papers/domain-wall-symmetry.pdf) · [Audit and checks](research/a03/README.md) |
| <a name="a04"></a>A04 | [Parametric scale separation](https://arxiv.org/abs/2612.22035v1) | **Debated** | 10/8/4 | Can controlled compactifications make the Kaluza–Klein gap arbitrarily large in AdS units? A different tower could still obey A02. |
| <a name="a05"></a>A05 | [No pure AdS gravity limit](https://arxiv.org/abs/1906.05225v2) | **Partial** | 9/7/4 | Can the light single-trace spectrum reduce to pure supergravity along a sequence with growing central charge? *The holographic bound applies to a class of superconformal spectra.* |
| <a name="a06"></a>A06 | [Non-supersymmetric AdS instability](https://arxiv.org/abs/2102.01111v2) | **Unsolved** | 10/6/3 | Every non-supersymmetric AdS vacuum in the intended class, especially flux-supported cases, admits a decay or instability. |
| <a name="a07"></a>A07 | [No absolutely stable non-supersymmetric vacuum](https://arxiv.org/abs/2107.02814v2) | **Debated** | 10/5/2 | The stronger proposal extends eventual decay beyond AdS, including nonsupersymmetric Minkowski space. |
| <a name="a08"></a>A08 | [Circle reductions and neutrino bounds](https://arxiv.org/abs/2107.00087v2) | **Debated** | 8/6/5 | Do realistic particle spectra avoid forbidden stable lower-dimensional AdS vacua after compactification? |
| <a name="a09"></a>A09 | [Mixed anomalous dimensions](https://arxiv.org/abs/2006.01021v2) | **Unsolved** | 8/7/5 | When does consistency of a weakly coupled AdS dual impose a definite sign on mixed anomalous dimensions? |
| <a name="a10"></a>A10 | [AdS moduli scale separation](https://arxiv.org/abs/2107.07546v2) | **Debated** | 9/7/5 | The lightest modulus cannot be parametrically heavier than the inverse AdS radius in the proposed setting. |

<a name="area-c"></a>

### Positive potentials, cosmology and consistency conditions

| ID | Question or conjecture | Status | Scores | Statement and scope |
| --- | --- | --- | --- | --- |
| <a name="c01"></a>C01 | [No metastable de Sitter](https://arxiv.org/abs/2406.13751v2) | **Debated** | 10/7/3 | No controlled quantum-gravity vacuum is a metastable positive-energy minimum. Candidate string constructions remain central to the debate. |
| <a name="c02"></a>C02 | [Original de Sitter gradient bound](https://arxiv.org/abs/1810.05506v2) | **Challenged** | 9/6/5 | Every positive potential obeys a uniform positive lower bound on its logarithmic gradient. Positive extrema including maxima challenge this form. |
| <a name="c03"></a>C03 | [Refined de Sitter](https://arxiv.org/abs/1810.05506v2) | **Debated** | 10/7/4 | At positive potential either the gradient is sufficiently steep or the smallest covariant Hessian eigenvalue sufficiently negative relative to the potential. |
| <a name="c04"></a>C04 | [Further refined de Sitter](https://arxiv.org/abs/1811.08889v2) | **Unsolved** | 7/7/6 | A weighted inequality combines a power of the normalized gradient with the minimum normalized Hessian eigenvalue. |
| <a name="c05"></a>C05 | [Asymptotic de Sitter](https://arxiv.org/abs/2004.00030v2) | **Unsolved** | 9/8/5 | Positive potentials at infinite field distance obey a nonzero asymptotic slope bound within the controlled regime. |
| <a name="c06"></a>C06 | [Strong asymptotic slope](https://arxiv.org/abs/2611.10116v1) | **Debated** | 9/8/5 | The stronger proposed threshold is 2/√(d−2) in canonical Planck units. Directional and full gradient versions differ. |
| <a name="c07"></a>C07 | [No asymptotic acceleration](https://arxiv.org/abs/2306.17213v5) | **Debated** | 9/6/4 | Sustained accelerated expansion should be impossible in controlled asymptotic regimes. |
| <a name="c08"></a>C08 | [Asymptotic acceleration implies de Sitter](https://arxiv.org/abs/2306.17213v5) | **Unsolved** | 8/6/4 | A lower-dimensional asymptotically accelerating solution would require a higher-dimensional metastable de Sitter vacuum. |
| <a name="c09"></a>C09 | [Control of KKLT-type uplift](https://arxiv.org/abs/2406.13751v2) | **Debated** | 10/9/5 | Can one certify a candidate after stabilizing all moduli and bounding warping, loop and higher-derivative corrections? |
| <a name="c10"></a>C10 | [No scale-separated quasi-de Sitter](https://arxiv.org/abs/2611.10116v1) | **Unsolved** | 9/8/5 | Can a weak-coupling regime have a shallow positive potential and a tower safely above the Hubble scale? |
| <a name="c11"></a>C11 | [Trans-Planckian censorship (TCC)](https://arxiv.org/abs/1909.11063v5) | **Debated** | 9/5/4 | An initially sub-Planckian wavelength should never cross outside the Hubble radius during the allowed expanding history. |
| <a name="c12"></a>C12 | [Anti-trans-Planckian censorship](https://arxiv.org/abs/2212.04517v3) | **Debated** | 7/5/4 | A proposed analogue for contraction limits modes entering the ultraviolet and constrains negative potentials. |
| <a name="c13"></a>C13 | [Positive-potential field range](https://arxiv.org/abs/2305.07701v2) | **Partial** | 8/7/6 | Under tower and species assumptions the diameter of slowly varying positive regions grows at most logarithmically in the inverse potential. *The logarithmic estimate uses the species cutoff and emergent string inputs.* |
| <a name="c14"></a>C14 | [Quantum breaking of de Sitter](https://arxiv.org/abs/2011.13956v2) | **Debated** | 8/5/3 | The number of Hubble times is proposed to be bounded by horizon entropy divided by light-species count. |
| <a name="c15"></a>C15 | [Festina Lente](https://arxiv.org/abs/1910.01648v4) | **Debated** | 9/6/4 | Charged particles in quasi-de Sitter should satisfy a lower mass bound of order m² ≳ g·abs(q)·H·M_Pl in four dimensions. |
| <a name="c16"></a>C16 | [Axionic Festina Lente](https://arxiv.org/abs/2206.03494v3) | **Unsolved** | 7/7/5 | The proposed dimensional reduction yields a vacuum-energy-dependent lower bound on instanton action times axion decay constant. |
| <a name="c17"></a>C17 | [Thermal Festina Lente](https://arxiv.org/abs/2611.02559v1) | **Unsolved** | 7/5/4 | A thermal background can strengthen the discharge constraint on charged masses under vacuum domination. |
| <a name="c18"></a>C18 | [Gravitino sound speed](https://arxiv.org/abs/2103.10437v2) | **Debated** | 7/5/4 | The proposed consistency condition excludes a vanishing gravitino sound speed in a controlled effective theory. |
| <a name="c19"></a>C19 | [Four-dimensional null energy condition](https://arxiv.org/abs/2107.06900v2) | **Debated** | 8/5/3 | In the proposed M-theory setting a controlled description requires nonnegative null energy in flat or closed 4D cosmologies. |
| <a name="c20"></a>C20 | [Positive Gauss–Bonnet coupling](https://arxiv.org/abs/2208.13360v1) | **Debated** | 7/6/5 | The proposal constrains the sign of the Gauss–Bonnet coefficient in the specified higher-dimensional holographic theories. |
| <a name="c21"></a>C21 | [Dark dimension hypothesis](https://arxiv.org/abs/2205.12293v3) | **Debated** | 8/5/3 | Additional assumptions relating dark energy and a tower select a single mesoscopic extra dimension. |
| <a name="c22"></a>C22 | [Tower mass versus scalar potential](https://arxiv.org/abs/2004.00030v2) | **Unsolved** | 8/8/5 | A proposed correspondence relates the falloff of tower masses to the scaling of the potential in controlled limits. |
| <a name="c23"></a>C23 | [Exclusion of eternal inflation](https://arxiv.org/abs/1810.11002v2) | **Debated** | 8/5/4 | Do quantum-gravity bounds forbid self-reproduction near shallow positive maxima? The refined derivative condition alone leaves marginal regimes. |

## Reproducing the work

Run `python3 check.py` to regenerate the catalog and check the register, ratings, references and implications. Run `python3 verify_hodge.py` for the pencil, `python3 check_hodge_rank.py` for the rank paper and `python3 check_rank_two.py` for the rank-two attractor paper. Run `python3 check_charge_descent.py` for the charge-descent draft and `python3 check_l04.py` for the L04 certificates. Run `python3 verify_tadpole.py` and `python3 verify_five.py` for the four-term and five-term searches. The [verification notes](VERIFICATION.md) describe the clean PDF build and which steps require mathematical review.

Run `python3 check_modular_j.py` with SymPy to verify the Wronskian, both scalar differential equations and the fractional linear action on the fundamental matrix. The [audit](MODULAR-J-AUDIT.md) covers the proof steps beyond these identities.

Run `python3 check_w24.py` and `python3 audit_w24_independent.py` for the two independent exact W24 spectrum certificates; `python3 check_w24_monoid.py` verifies the exact charge monoid using both algorithms. See [W24-AUDIT.md](W24-AUDIT.md) for physical scope and priority.

For W17, run `python3 research/w17/verify.py` (SymPy), `check_w17_thresholds.py` (SymPy), `audit_w17_thresholds.py`, `check_w17_chl_caps.py`, `audit_w17_chl_caps.py` (mpmath), `check_w17_chl.py` (SymPy), `audit_w17_chl.py`, `check_w17.py`, `check_w17_extensions.py`, `check_w17_w24_physical.py`, `check_w17_resolution.py`, `check_w17_inflow.py`, `audit_w17_inflow.py`, `check_w17_endpoints.py`, `check_w17_stability.py`, `check_w17_ii.py`, `audit_w17_ii.py`, `check_w17_wall.py`, `audit_w17_wall.py`, `check_w17_indices.py`, `audit_w17_indices.py`, `check_w17_capacity.py`, `audit_w17_capacity.py` (SymPy), `check_w17_cores.py`, `audit_w17_cores.py` (NumPy and SymPy), `check_w17_codimension_two.py`, `check_w17_warped.py` (SymPy), `check_w17_torsion.py`, `audit_w17_torsion.py` (NumPy), `check_w17_dual.py` and `audit_w17_dual.py` (NumPy), each with `python3`. The twisted lattice test is [w17_twisted_tube.c](w17_twisted_tube.c). The tube simulation is [w17_tube_lattice.c](w17_tube_lattice.c). Its header gives the build command and options, and [w17-tube-output.txt](w17-tube-output.txt) records the quoted runs.

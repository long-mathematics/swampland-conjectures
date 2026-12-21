# W17 Paper II — proof audit and open physical tests

21 December 2026 · [Manuscript](papers/heterotic-fivebranes.pdf) · [Source](papers/heterotic-fivebranes.tex) · [Direct calculation](check_w17_ii.py) · [Second calculation](audit_w17_ii.py) · [Output](w17-ii-checks.txt)

**Verdict.** The mathematical claims below passed internal checks under their stated hypotheses. The microscopic transition, the full singular inflow and physical W17 remain open. This is an AI-generated research draft. The two implementations use separate arithmetic methods. There has been no independent human assessment or external referee review.

## What changed

The [previous inflow note](W17-INFLOW.md) computed formal membrane ends with zero total degree. A further condition is needed to join them. If the same ambient class $t_G$ controls each signed tensor equation and the projected ends form an equivariant boundary, the projection formula gives

$$
0=\sum_s j_{s!}z_s=-d_G t_G.
$$

At a W24 site the product has coefficient $(a+bi+cj)(i-1+\delta)$ modulo three, for a common correction $\delta$. It cannot vanish everywhere for a nonzero character. In RR the unmodified multiplier is 2. This argument tests the ambient boundary condition, including for reducible sources. It allows failure of the hypotheses, especially boundary charge deposited on an interval wall.

For a single balanced W24 fibre the six nonzero site residues have three lifts of each sign. The signed tuple determines the required class because its sum is zero and the local tangent Euler numbers are units. Six unit intervals to a wall suffice formally. Fewer are impossible for ordinary charge-conserving equivariant graphs because free edge orbits transport multiples of three and invariant edges stay over one site. This is a minimum in absolute wall multiplicity for that one fibre. It is neither a mass formula nor a count of required particles in an interacting theory.

## Tests by sector

| Question | Checked result | What would invalidate a physical inference |
| --- | --- | --- |
| Can gauge curvature reach a pointlike limit? | The root-line clutching family has opposite degree-one bubbles on the cover. An annular cutoff has vanishing action cost in the limit. | A bounded off-shell path supplies no solution of the coupled field equations. A singular limit need not open a tensor branch. |
| Which roots are neutral? | All 27 W24 characters have roots. The two without a neutral root are (1,2,0) and (2,1,0). Both are Wilson charged. | A root truncation neither fixes a longer representative nor rules out other local minima. The earlier numerical test does not prove a counterexample. |
| Is the resolved charge integral? | Differences of parallel fibres cancel the inherited class. The mod-nine obstruction applies to every affine fibre, even unbalanced ones. Direct restriction and inverse plane averages give the same three identities. Simple connectivity removes possible degree-two torsion. | The answer concerns some lift per gauge character on this resolution. It does not cover arbitrary lifts, both walls separately, all magnetic sectors or a common supersymmetric orientation. |
| Does every component pass the integrated test? | The chosen fibres have three sites of each first coordinate and the added planes both have first coordinate one. Each has zero integrated imbalance. | A primitive in real forms need not be a valid quantized self-dual field. Blowing down an exceptional plane changes the geometry. |
| What is the transition anomaly? | The smooth rank-one E-string with its free hyper minus one separated M5 gives the Green–Schwarz square. The normal Euler term is retained when the exterior rotation is probed. Setting the external gauge field to zero gives rotation coefficients −3/8 and 9/8 on balanced fibres and neutral planes. | Smooth inflow does not specify interacting modes at mixed quotient loci. The cap assignment uses specified representatives. |
| What survives the free projection? | The signature and Dolbeault fixed-point contributions per site are −2/9 and 2/9 after averaging. The projected normal coefficient is 1/36. Relative to identical smooth caps the gravitational deficit is 1/24 per site. | A difference of indices does not identify the missing fields. Local counterterms and additional inflow may change the matching. |
| Can the normal self-field cancel the torsion? | At the prime three the sphere-bundle self-term is half the Euler class of a bundle containing a trivial two-plane. It vanishes without external probes. Even a common offset leaves six nonzero sites on a balanced fibre. | The smooth pushforward is being tested on the quotient. The physical side value, the intrinsic torsion correction, fractional sources and gauge-dependent shifts need their own derivation. |
| Is the string tension finite? | A magnetic determinant functional has bounded trial cost even at fixed fractional period. The quadratic collar energy and the unwarped bulk energy with a fixed shrinking-plane period diverge. | The estimates refer to different functionals. None evaluates the full tension relative to a backreacted vacuum, an endpoint mass or a lifetime. |

## Reproduction and attempted falsification

Run the following from the repository root with standard Python 3 and assertions enabled.

~~~sh
python3 check_w17_ii.py
python3 audit_w17_ii.py
python3 build.py
python3 check.py
~~~

The first implementation enumerates the two root types and shifted shells. It checks 81 site identities, the obstruction vector modulo the actual gauge lattice, all 78 nonzero-character/common-shift pairs in W24 and eight unshifted RR characters. The second uses the [separate W24 implementation](audit_w24_independent.py) for Weyl closure and unbounded block minimization. It recovers the fibre coefficients using averages, tests the row obstruction against a lattice basis, and varies all 27 first-coordinate residue functions. A multiplier supported on just one slice leaves three allowed characters, including zero. Two or more slices leave only zero. This demonstrates the importance of the shift hypothesis.

The anomaly calculation uses rational arithmetic. After taking the internal degree-four coefficient, the transition polynomials have degree at most two separately in the probe variables. Three values in each variable therefore suffice for the 162 evaluations across both component types. The free polynomial is checked by polarization and the isolated-point factors in the third cyclotomic field. These calculations verify algebra, without certifying a choice of microscopic theory.

## Literature and priority

- [Etheredge et al.](https://arxiv.org/abs/2502.14951) and [Reece–Rudelius](https://arxiv.org/abs/2603.04494) motivate confinement. Reece and Rudelius already treat the heterotic examples and the lattice proposal. The stronger longevity criterion used in the simulation note is a separate hypothesis.
- [Ohmori–Shimizu–Tachikawa](https://arxiv.org/abs/1404.3887), equations (1.1)–(1.4), supply the rank-one input including the centre of mass. [Freed et al.](https://arxiv.org/abs/hep-th/9803205) and [Harvey–Minasian–Moore](https://arxiv.org/abs/hep-th/9808060) supply smooth M5 inflow. [Monnier](https://arxiv.org/abs/1310.2250), especially (2.12), distinguishes the effective field from the full self-dual constraint.
- [Martucci–Risso–Weigand](https://arxiv.org/abs/2210.10797) provide smooth compactification context. [Bergshoeff–Sorokin–Townsend](https://arxiv.org/abs/hep-th/9805065) give the M5 Hamiltonian. The reduced variational problem is specified in the manuscript.
- [Mekareeya et al.](https://arxiv.org/abs/1707.04370) and [Zhang](https://doi.org/10.1007/JHEP12(2026)194) address ALE data and transverse orbi-instanton inflow. Here the group rotates brane tangent as well as normal directions. The transverse result cannot simply be substituted.
- The targeted search found no prior derivation of this particular W24 divisor basis or this application of ambient boundary conservation. The W24 selector, local residue formula and point-class presentation are prior project results. No priority is claimed for general instanton concentration, projection formulas, equivariant indices or the transition polynomial. The literature check is non-exhaustive.

## Next decisive calculation

For the six signed wall insertions, determine the allowed boundary conditions of the open M2 in the order-three gauge background at each end. Compute the local anomaly with the actual gauge lift on the mixed tangent and normal quotient and account for the projected charge on each wall. Then test whether the resulting configuration can terminate with finite excess energy and remain stable in both charge frames. A failure for one proposed mechanism alone would leave the general conjecture open.

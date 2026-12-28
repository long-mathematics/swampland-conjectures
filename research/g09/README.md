# G09 · Geodesics at infinite distance

27 December 2026 · Christopher D. Long · [PDF](../../papers/infinite-distance-geodesics.pdf) · [TeX](../../papers/infinite-distance-geodesics.tex) · [Review #32](https://github.com/long-mathematics/swampland-conjectures/issues/32#issuecomment-8124107874) · [Revision audit](../review-2026-12-27.md)

**Status.** Submitted to Hexagon as 2612.09916v1 alongside 2612.09907v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. Claude (Anthropic) developed the first draft, local construction and numerical programs and contributed the [parallel revision](https://github.com/long-mathematics/swampland-conjectures/pull/42). ChatGPT (OpenAI) reviewed the draft, revised the proofs and supplied the global argument for polarized quintics. Separate AI reviewers checked the new argument. No independent human verification is claimed.

## Follow-up on global distance

[Fibre diameter and global Weil–Petersson distance](../../papers/fibre-diameter.pdf) · [TeX](../../papers/fibre-diameter.tex) · [Audit and priority check](fibre-diameter-audit.md) · [Program](check_fibre_diameter.py) · [Output](fibre-diameter.txt)

The companion draft generalizes Section 4 to smooth projective polarized families of arbitrary dimension with trivial fibre canonical bundle over smooth quasi-projective bases. It compares global distance with log diameter, gives a sharp upper coefficient and proves a uniform diameter law at crossings. The scalar spectral gap gives a second proof of the global lower distance estimate. This work leaves the question of extra physical branches open.

## Which distance is controlled?

[Raman and Vafa, Conjecture 2′](https://arxiv.org/abs/2405.11611v3) asks for uniqueness of a geodesic when both marked endpoints are asymptotically at infinite distance from the interior. We take this to mean escape from every bounded ball about a fixed interior point. We use geodesic in the Riemannian sense.

**Main theorem.** On the full 101-dimensional complex-structure moduli space of smooth polarized quintic threefolds with its intrinsic Weil–Petersson metric, both endpoints and both entire arcs escape every bounded ball. The geodesics have different initial directions and are homotopic relative to the endpoints. Both lengths tend to zero. This disproves uniqueness in that space, including with distance measured in its metric completion. It leaves open formulations requiring the endpoints to separate from each other, or requiring both arcs to minimize length.

The earlier product argument needed a global hypothesis. Theorem 1 treats an actual metric product. For the mirror quintic, Corollary 2 requires a Lipschitz height on the whole space in addition to the local lift of the [G10 arcs](../g10/README.md). A global quotient by factor-preserving isometries with a hypermultiplet quotient of infinite diameter is sufficient when the indicated local lifts exist. Behavior at weak coupling with spectator fields fixed cannot by itself rule out shorter routes. Theorem 4 on the two-parameter flop bounds paths in a neighborhood of the crossing. A new branch of the physical moduli space could change the path metric. This is why the broader G09 entry remains partial. The paper leaves G08, five-dimensional theories and cases with more supersymmetry unchanged.

## Proof checks

1. **Local multiplicity, §3.** A linear shear removes the limiting mixed terms. Compare the two geodesic equations with identical initial coordinate velocities. On each rescaled annulus the model vector field has bounded first derivatives, while the error of the two vector fields only needs a first derivative estimate on the metric. A first-exit argument along the model trajectory costs a power of the logarithm over all annuli. Two shooting boxes have no zero on their common face. Both solutions hit the same lifted angle and tangential endpoint in the sheared chart.
2. **Global control, §4.** The logarithm of the mean distance between two independent volume-distributed points of a polarized Ricci-flat fibre is Lipschitz for the Weil–Petersson metric. Harmonic gauge fixes the volume measure to first order. Almost-everywhere first variation and the segment inequality bound the averaged derivative by the period norm times the diameter. Bishop–Gromov comparison makes mean distance comparable to diameter. This controls paths through other charts.
3. **The node.** The residue period vanishes simply. The analytic small resolution need not be projective. The projective blowup supplies positivity for its middle cohomology, and the pullback of the hyperplane system detects first-order equisingular deformations. A dimension estimate avoids stabilizers in the chosen pencil.
4. **Uniformity in the smoothing.** With $L = \log(1/|t|)$, two separated boxes near a coordinate vertex each retain positive probability. The residue mass is comparable to L³ even as the smoothing parameter tends to zero. The regularized logarithm of a coordinate has variance at least cL² and energy at most CL. The resulting diameter bound c√L gives a height of at least ½ log L − C near the selected nodes. The arcs may be chosen separately at each node, so no uniform radius of the conifold chart is needed.
5. **The flop, §5.** Both logarithmic periods are checked after the change of variables. Effectivity on both sides gives a linear degree bound for the nonexceptional terms, permitting normal convergence after shrinking the second radius. The scaled cubic metric has determinant 18/25 and the singular logarithm adds a nonnegative term.

## Reproducible checks

- [check_estimates.py](check_estimates.py) uses exact rationals to check the symmetry dimension count, cubic metric and the two logarithmic cancellations through degree ten. The text proves the all-degree statements.
- [crossing_metric.py](crossing_metric.py) compares the scaled crossing metric with numerical second derivatives at 20 points. The rerun matched the [recorded output](crossing_metric.txt).
- [curve_counts.py](curve_counts.py) reproduces the degree sums 16, 2875 and 609250 by exact arithmetic. See [output](curve_counts.txt).
- [two_moduli.py](two_moduli.py) and [output](two_moduli.txt) illustrate two geodesics at each of Y = 2, 10 and 30 with the instanton series truncated after first order in the second variable. The revision audit reproduced the table using an independently evaluated geodesic right-hand side and the original shooting method. These floating-point results are illustrative.

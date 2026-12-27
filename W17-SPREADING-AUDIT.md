# W17 · Audit of the ten-dimensional wall calculation

26 December 2026 · [Gauge path](W17-WALL-SPREADING.md) · [Sources](W17-WALL-SOURCES.md) · [Exterior](W17-WALL-CAP.md) · [Global sign](W17-WALL-FLAG.md) · [Checks](check_w17_wall_spreading.py)

## Determination

The calculations give a decreasing path from the concentrated **wall gauge** configuration and a zero asymptotic energy per separation for a specified open variational problem. They also extend the planar degree obstruction to a smooth holomorphic wall with unrestricted internal dependence. The physical W17 confined-monopole conjecture is **open**.

| Problem | What the calculation decides | What it leaves open |
|---|---|---|
| One $E_8$ on all six sites | A common equivariant connection, with the right projective traces, descends from a pair of opposite unit currents to arbitrarily diffuse flux. | Other representatives and other local minima. |
| Charged defect smoothing | Strict descent of a specified finite-width completed energy with prescribed slab sources and regular Higgs images. | Microscopic regularization, rest tension and removal of the interior sources. |
| Real Bianchi energy | Bare descent, a finite isolated-reference limit, and a sign test for an extra source. A constant-only subtraction for a coincident point source fails. | The actual core action, gravitational terms, interval exchange and integral defect data. |
| Open exterior | Uniformly bounded gauge plus real three-form energy at arbitrarily large separation if return regions may widen. | A stationary magnetic state, a fixed nonzero charge on a closed linking sphere, or a sector with prescribed branes. |
| Holomorphic obstruction | No ideal zero in the framed minuscule branch. Finite-width concentration is quantitatively constrained. | General moment sources, unbounded curvature inside a regulator, and nonholomorphic metastability. |

## Checks aimed at failure modes

1. **An accidental discontinuity.** The third vertex of either triangle across a shared side has the same colour. This checks the even reflection needed for the odd source. A generic divisor section has the right zeros but lacks the metric and reflection properties used here. No nonsmooth gauge field is required for the conclusion.
2. **Wrong chirality or missing action.** Direct symbolic differentiation of the right Maurer–Cartan connection with $D=d-iA$ gives $F_{12}=F_{34}$ in the identity model. For arbitrary internal derivative matrix $J$, the script computes the lifted norm and Pontryagin coefficients separately. Replacing the norm factor by $|\det J|$ would give the wrong energy on the collars. The six occupied traces of (2) are restrictions of the same field and must not be summed as six copies of the full wall kinetic energy.
3. **Small error with a large derivative.** The comparison slack vanishes as $\rho^4$ at zero and $\rho^{-2}$ at infinity. Fixed absolute errors would be insufficient. The collar, charged smoothing and exterior cutoff estimates control the size derivative in these same units. The illustrative $10^{-6}$ bound in §3 of the gauge note controls the Yang–Mills term only. The combined existence result takes $\epsilon$ sufficiently small, without a numerical bound for the Green-operator error.
4. **Torsion lost by working over the reals.** The compactified transition has a nonzero mixed equivariant class. The real Green field only solves the differential equation. On the open cap the bundle is pulled back from the vacuum and the return flux stays in the geometry. One cannot both remove the return channel and keep that justification.
5. **Self-energy mistaken for force.** Bare and size-dependent reference energies have opposite three-form derivatives on the path. A smooth surviving compensator can also introduce a term of order $\rho^2$. The point-source perturbation uses a commuting Cartan direction and misses even the fixed-site traces. Hence discarding only an infinite source constant does not yield a lower-bounded model in that limit. A microscopic cutoff could change this test.
6. **A slice pasted at zero cost.** The cap calculation pays for longitudinal derivatives, commutators and the $dt$ components of the Bianchi source. The choice $l\sim t^{3/4}$ gives finite integrals of $t^{-3/2},(9/16)t^{-2},t^{-5/2}$. At $l\sim\sqrt t$ this upper-bound argument loses integrability. The conclusion requires growth of the allowed return radius.
7. **A jumping holomorphic fibre.** A special splitting confined to the fixed sites could invalidate a pointwise use of the planar inequality. On every ruled surface (3) in the flag note is an equality between zero and a sum of nonpositive terms. Vanishing of the torsion lengths forces the graded pieces to be pullbacks after untwisting. This addresses jumps without presupposing isotriviality. A degenerating singular sheaf on the compactification could change the argument.
8. **A regulator rotating the moment.** Parallel transport is unitary but need not preserve the degree flag. The ideal sign was not used to declare nonattainment for an arbitrary fixed smearing. The finite-area bound (4) of the flag note explicitly permits cancellation at the cost of curvature concentration.
9. **Order of quantifiers.** One decreasing path rules out a mandatory barrier for that outgoing family. A universal absence of trapped solutions requires a test at every candidate. The [migration estimate](W17-TRANSFER.md) concerns a bulk sheet before conversion. It is compatible with the present gauge descent.

## Independent checks of formulas

Run **python3 check_w17_wall_spreading.py** with NumPy and SymPy. The script constructs the $E_8$ roots and differentiates the matrix potential before pulling back the curvature. It also tests the free radial integrals, the triangle derivative using area quadrature independent of radial integration, the image constant by direct paired sums, and the longitudinal cost powers. Selected comparison values follow. These are for the limiting triangular integrals, before smoothing.

| Size | $Y_0$ | $\partial_{\log\rho}Y_0$ |
|---:|---:|---:|
| 0.06 | 1.998067736 | −0.007459259 |
| 0.25 | 1.759520628 | −0.604355051 |
| 0.5 | 1.114353153 | −1.125689032 |
| 1 | 0.442123599 | −0.710568030 |
| 8 | 0.008581003 | −0.017095262 |

The finite Green difference from direct image sums on index boxes of half-widths 160 and 480 is respectively $-0.3028454941$ and $-0.3028480312$. The exact lattice evaluation gives $-\sqrt3\log(3)/(2\pi)=-0.3028483498\ldots$. These numerical comparisons check normalizations. The estimates in the notes supply the proofs.

## Targeted prior-work comparison

* [Etheredge et al.](https://arxiv.org/abs/2502.14951) and [Reece–Rudelius, especially §4.6](https://arxiv.org/abs/2603.04494) motivate the lattice and monopole questions. Distinguish matching magnetic charges and a physical Dirac string from the stronger lifetime and energetic confinement questions. [Polchinski, §1](https://arxiv.org/abs/hep-th/0510033) already explains conversion of quasi-Aharonov–Bohm strings to freely spreading ordinary flux.
* [BPST](https://doi.org/10.1016/0370-2693(75)90163-X) supplies the unit field. Analytic instanton–anti-instanton paths have a long history, including [Wang](https://arxiv.org/abs/hep-ph/9502332). The [doubly periodic charge-one construction](https://arxiv.org/abs/hep-th/0302117) and [recent self-dual monopole-chain study](https://arxiv.org/abs/2611.00639) concern self-dual fields. The calculation here uses opposite local degrees in a flat Wilson character and proves monotonicity after equivariant smoothing.
* [Strominger's heterotic soliton](https://inspirehep.net/literature/27900), [small instanton transitions](https://arxiv.org/abs/hep-th/0001133) and [their dynamics](https://arxiv.org/abs/hep-th/0508190) are relevant to the need for a microscopic energy at conversion. None of these is used as an assertion of free-space self-energy cancellation in this orbifold.
* The relative filtration and discriminant computation are classical. Compare [Sun, Lemma 2.1 and formula (2.2)](https://arxiv.org/pdf/math/0310066), [the splitting theorem](https://arxiv.org/abs/1210.8161) and [moment-map stability](https://arxiv.org/abs/math/9901076). The application uses the flat framing to make the degree flag global and identifies its compact generator with the six site generators.
* Prior repository inputs are [the equivariant gauge family](papers/heterotic-fivebranes.tex), [the open Cartan cap](W17-ENDPOINTS.md), [the root reduction and simulations](W17-STABILITY.md), [the slab solution](W17-CORE.md) and [charged smoothings and planar sign](W17-CHARGED-CORE.md). The new steps include the metric fold with uniform derivative estimates, exact real Green comparison, finite-size matching with integrable widening and the global degree test.

The targeted searches covered heterotic Wilson-line confinement, periodic instantons and pair paths, three-form sources, and relative splittings on ruled surfaces. No claim of exhaustive priority is made. This is an AI-generated internal adversarial review with independent formula checks, without external peer review.

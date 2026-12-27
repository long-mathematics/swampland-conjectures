# W17 · Audit of the minimized interaction

26 December 2026 · [Bulk infimum](W17-MINIMUM.md) · [Plane calculation](W17-PLANE-ENERGY.md) · [Four transverse directions](W17-LOCAL-RESPONSE.md) · [Checks](check_w17_minimum.py)

**Decision.** Retain the variational results in their stated models. W17 remains open. The limiting bulk energy, the first interaction coefficient and the higher-order contact term answer different questions. None determines the existence of a microscopic confined monopole.

## What is minimized?

| Calculation | Variables allowed to change | Conclusion |
| --- | --- | --- |
| Incoming bulk, fixed smooth profiles | All admissible magnetic one-forms and the gravitational warp factor, finite box | Exact convex infimum for the reflected or closed-side problem. Unique global minimum for sufficiently weak coupling with free side. |
| Shrinking neutral pair, fixed coupling | Same, with no short-distance bound | Total infimum tends to zero. A sectional curvature diverges. |
| Split seven-plane fields | Cartan magnetic field and one scalar, mixed ends, prescribed regulated divergence | Exact quadratic minimum at fixed smooth background when coercive. Constant-background matching fixes a multiplicative work factor within this model. |
| Varying the bulk after adding the plane source | Magnetic variations and the indicated constraint responses in the Taylor coefficient | The leading power depends on the transverse profile. Subtracting the isolated charges leaves a nonzero interaction coefficient. |
| Unrestricted additive extrapolation | Arbitrary fields in the bulk energy plus its first plane derivative | No lower bound for sufficiently narrow smearings. Large fields invalidate the extrapolation. |
| Physical state | Quantized magnetic and tensor sectors, two interacting ends, singular core, full metric and action | No microscopic energy or stability theorem obtained. |

## Main challenges to the derivation

1. **A stationary field need not minimize.** The two multiplier signs in (6) of the bulk note matter. Equation (7) controls finite, charge-preserving changes. Existence comes from the implicit function theorem for fixed smooth sources. There is no uniform neighbourhood as the source shrinks. The energy improvement is cubic in $b$ at fixed profiles.
2. **Convex inequalities might add spurious charge.** The recovery first concentrates the excess signed charge in balls, then cancels the atoms by oriented path currents. The actual divergence is exactly the prescribed one at every finite stage. The ball corrections have bounded weighted square even though their unweighted norm need not stay bounded. Taking the path width to zero first is essential. Only real magnetic periods have been tested.
3. **A vanishing energy could result from an inconsistent subtraction.** In the free-side problem the isolated unit bound is sharp and the energy is a boundary flux before subtraction. The point limit drives the total toward zero. The weighted-average lower bound and the sectional curvature estimate independently preclude interpreting the limit as a smooth weakly curved state.
4. **The plane energy must be converted from proper volume.** A draft used the inverse warp factor in this conversion. The corrected identity is $-\Delta W=(WU^{2/3}/2)R(h)$ for the flat-reference metric. The plane coordinate density contributes two proper-volume factors $U^{-1/3}$, giving $W e$ before applying the adjoint. The fivebrane density gives $r/W$ instead. As a second check, an isolated extremal background has $\psi=1/W$, and the matter weight $p=W\psi=1$ then agrees with direct integration using the static lapse $U^{-1/6}$. In particular $p'=0$ at $b=0$. The two site factors are $-1$ and $3$, and the normalized radial subtraction derivative tends to $-2$.
5. **A convention cannot be used to choose the force.** The relative sign in (6)–(8) of the plane note compares the projected magnetic coupling with the scalar work of a chosen endpoint. A simultaneous field redefinition changes no observable. The microscopic orientation and couplings must be matched together. The two conditional slopes cannot be treated as two physical completions. A wall flux already present on a split plane does not imply absorption.
6. **The regulator could affect only a removable constant.** Equation (10) compares the same regulated site with and without the distant source. The leading difference depends on its Green potential, even away from the walls. The leading magnetic term is negative for each total energy but its other-column correction is positive for sufficiently small interior profiles and then sufficiently small positive $b$. The expansion parameter $\lambda$ tracks the localized action independently of $b$. Neither the sign nor the power law may be extrapolated to fixed $\lambda$ through the singular limit.
7. **Averaging could fake the obstruction.** In the four-normal calculation, projection to closed forms costs half of a squared norm, and the dual two-form has squared norm two. Different localized sites separate before squaring. A zero sum of the projected currents at a given first-torus point does not imply a vanishing sum of local squares.
8. **A missing interaction could cancel the term.** The model iterates only the displayed constraint and leading action. A supersymmetric completion might enforce cancellations, change the projection, or replace a local subtraction by additional fields. Even if a flat-space contact amplitude were known, boundary and defect work terms would require matching in this state. A power divergence of an individual iterated contribution is not evidence that a consistent UV completion has divergent energy.

## Reproduction

With Python 3, NumPy, SciPy and SymPy, run the two scripts in the repository root.

```sh
python3 check_w17_conversion.py
python3 check_w17_minimum.py
```

The new checks use a nonlinear one-dimensional free-side boundary problem for the cubic correction, a direct constrained matrix solve for the Schur formula, heat and image sums for the wall derivative, an independent radial ball calculation for the subtraction, a longitudinal Fourier test for the averaged projection and exterior-algebra matrices for the unaveraged one.

| Check | Output in this run |
| --- | --- |
| Bulk improvement divided by cubic term at $b=0.08,0.04,0.02,0.01$ | $0.952604,\ 0.975857,\ 0.987815,\ 0.993878$ |
| Equal-scale large-disk internal Laplacian | $11.2442722693$ |
| Wilson slopes before site weights and couplings | $-0.4473953783,\ 1.3421861349$ |
| Radial subtraction derivative divided by the flat coefficient at radius $1/3200$ | $-1.9992375$ |
| Fraction retained by a solenoidal projection for the Gaussian test at width $1/32$ | $0.9937800$ |

The checks test algebra, limiting coefficients and examples. They do not solve the five-dimensional nonlinear system numerically or constitute independent peer review.

## Literature and scope of the priority check

The check covered the named W17 proposal, charged initial data, current concentration, hexagonal heat kernels, localized orbifold actions, heterotic instanton boundaries and higher-order orbifold amplitudes. It was a targeted literature comparison. No priority claim is made.

* [Reece and Rudelius, JHEP 11 (2026) 222](https://doi.org/10.1007/JHEP11(2026)222), [§§4–6](https://arxiv.org/pdf/2603.04494), analyze the heterotic magnetic lattice and stability and discuss the tension estimate near (68). The present question concerns an actual energy-minimizing realization of the fractional charges. [Earlier confinement proposal](https://arxiv.org/abs/2502.14951).
* [Cvetič, Gibbons and Pope](https://arxiv.org/abs/1411.1084) study harmonic-function initial data in supergravity. [Santambrogio](https://doi.org/10.1016/j.crma.2010.07.016) studies regular approximations of line-supported fields with a divergence constraint in branched transport. These are precedents for the methods. The convex recovery here uses the five-dimensional Green kernel and the inverse-cubic magnetic weight of this particular constraint.
* [Anderson, Barrett and Lukas, Phys. Rev. D 73 (2006) 106011](https://doi.org/10.1103/PhysRevD.73.106011) give the leading seven-plane action. Their [equation (4.7), discussion following it, and conclusion](https://arxiv.org/pdf/hep-th/0602055) already identify a delta-function-square problem at the next order. The occurrence of contact terms is prior work. The calculation here concerns the constrained magnetic projection, its coefficient and the subtraction for the RR pair. For general classical renormalization of localized sources see [de Rham](https://arxiv.org/abs/0707.0884).
* [Chester, Pufu, Wang and Yin, JHEP 06 (2024) 001](https://doi.org/10.1007/JHEP06(2024)001), particularly [§2 and Appendix A](https://arxiv.org/pdf/2312.13112), constrain local interactions using bulk and fixed-locus scattering. These are important checks on attempts to promote an individual subtraction to a supersymmetric vertex. Their scattering problem has no pair of heterotic ends carrying the present localized monopole sources.
* [Mekareeya, Ohmori, Tachikawa and Zafrir](https://arxiv.org/abs/1707.04370) describe the tensor branch and compactification quivers for fivebranes at an $E_8$ end with an ALE singularity. See [the boundary audit](W17-BOUNDARY.md) for what the application to these two ends assumes. [Faulhuber](https://doi.org/10.1007/s11139-019-00224-2) discusses the hexagonal heat-kernel minimum and earlier work by Baernstein.

The main unresolved input is the finite localized response for an allowed endpoint state with the actual Nahm and tensor data. It must be compared on the two sides of the transition with the **same** regulator, including the response to an independently varied distant column. Matching isolated tensions alone does not perform that comparison. A physical resolution would also require control of the outgoing wall channel and other candidate magnetic states.

AI-generated research note. Internal review only.

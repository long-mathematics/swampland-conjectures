# W17 Paper II · Magnetic charge, spreading and stationary fields

27 December 2026 · Internal adversarial review · [Earlier source models](W17-CHANGE-AUDIT.md) · [Results](RESULTS.md)

**Verdict. The physical confined-monopole question remains open.** There are new restrictions on attempts to avoid confinement by transferring the charge to a wall or spreading it in the gauge field. The distinction between absolute charge and a measurement outside an omitted disk changes the estimate. So does imposing stationarity. All lower bounds below are necessary conditions. None constructs the two physical endpoints.

## What has been established in the stated models

Let $L$ be the separation in fixed units. Gauge cost means the exterior integral of the squared curvatures, with the compact geometry fixed. The persistent exterior signal uses the projected first-wall transport in the lift over the exterior disk, detected on a fixed positive mean fraction of probes in every sufficiently large dyadic band. The width $W_r$ in a band of radius $r$ is sublinear uniformly in $L$.

| Input | Conclusion | Source |
| --- | --- | --- |
| Absolute order-three class on a free lens collar, ordinary period law off a closed set | Quantitative lower bound involving curvature, three-form cost and size of the exceptional set. Interval version for the four-form | [Lens bound](W17-LENS-BOUND.md) and [worldsheet derivation](W17-WORLDSHEET.md) |
| Charged first block with ordinary integral cancellation, unshifted second vacuum | Second gauge cost plus three-dimensional measure of holes at least linear in $L$ | [Second wall](W17-SECOND-WALL.md) |
| Low curvature with no prescribed interior lift | Chern–Simons measurement of absolute charge. A nonzero class on a fixed fraction of closed probes costs at least linearly including support | [Wilson measurement](W17-WILSON-MEASUREMENT.md) |
| Exterior signal only, $W_r\asymp r^\gamma$, $0\le\gamma<1$ | Sharp trial costs of order $L^{1-2\gamma}$ below $1/2$, $\log L$ at $1/2$ and bounded above and below by positive constants above $1/2$ | [Aperture theorem](W17-APERTURE.md) |
| Persistent signal, small-field branch of ordinary smooth source-free Yang–Mills | At least linear cost for every uniformly sublinear width | [Stationary theorem](W17-STATIONARY-RETURN.md) |
| Persistent signal, same smooth equations with vacuum holonomy at infinity, no global smallness | Divergent cost, at least $c_\gamma\log\log L-C_\gamma$ for power widths with $\gamma<1$ | [Annulus theorem](W17-EMPTY-ANNULUS.md) |
| Bare Yang–Mills on the complement of the fixed planes with the specified stress balance | The preceding divergence extends with an added localized stress cost. Genuine nonremovability along a radial set of length proportional to $L$ already costs linearly without any signal | [Fixed-plane theorem](W17-FIXED-STRESS.md) |
| Toroidal parent with a quantized magnetic lift | Two independent order-three jumps. Translated differential probes detect a freely assigned flat compensator | [Narain calculation](W17-NARAIN-JUMP.md) |

The stationary claims use a fixed product and the field and vacuum hypotheses of each linked theorem. The aperture argument uses the ordinary integral anomaly condition on a free annulus. Its smooth upper examples have zero absolute charge. The singular-strand estimate (4) in the fixed-plane note does not require this condition. The localized stress permitted there is precisely specified, including its sign and normalization.

## Attempts to invalidate the implications

1. **Moving holes, overlapping cores and wall contact.** The integral on a single singular meridian need not exist. The lens argument randomizes a subdivision and tests only intact faces. In the interval calculation wall terms have opposite boundary orientation. Omitting the interior horizontal faces changes the cutoff power. A bare divergence may admit a subtraction and implies no bound on the finite part by itself.
2. **Lost torsion.** A flat compensator costs no curvature in the earlier model. Its differential phase changes the answer on a closed worldsheet family. Dividing a congruence by three gives no valid proof of cancellation. The new period argument uses the integral class or the actual worldsheet holonomy. The toroidal jump is a separate lattice statement.
3. **Unobserved disk.** Charging a closed sphere by fiat would discard the smooth return. The exterior proof compares the actual filling with a controlled replacement. Rescaling both disks to a fixed metric and retaining the normal component of the holonomy estimate avoid a width-dependent compactness assertion.
4. **Massless scalars.** Applying a spectral gap to every mode is invalid. The proof separates parallel coefficients, completes the radial square at the critical weight and uses only the tangential mixed term in the forward stress estimate. Initializing the gapped tail from the bounded cap collars gives a coefficient independent of total energy. This is essential for the linear conclusion.
5. **Leaving the small branch.** Small total energy in seven dimensions alone does not control arbitrary trial fields. The annulus proof uses the field equation, scaled interior estimates and the entire simultaneous holonomy tuple. Both boundary losses are retained. The proof counts widely separated scales and yields no positive tension from mere divergence.
6. **Singular planes.** The removal theorem on the cover gives no predetermined second isotropy. The singular version tests the second holonomy on the free collar itself. The Yang–Mills equation only away from the planes does not imply distributional stress conservation. A displaced instanton on a four-sphere gives a local cone with nonzero force of critical two-dimensional growth. On this family the stress jump and the charge jump are separate constraints. Exact saturation of the one-instanton stress jump cannot occur at a smooth charge-one self-dual link.
7. **A physical counterexample.** Neither the widening off-shell field nor the local interface solves the coupled global problem. A finite-energy channel also needs the required quantum charge, all six local matchings, consistent global boundary data and the appropriate stability test.

Independent internal reviews addressed the period test, second-wall estimate, charge measurement, aperture comparison, stress argument and singular extension. This is AI-generated research with no external referee certification.

## Reproduction and priority

Run the following with Python 3 and SciPy, assertions enabled.

~~~sh
python3 check_w17_jump.py
python3 -W error check_w17_lens.py
~~~

The [lattice check](check_w17_jump.py) enumerates lift changes modulo three. The [analytic diagnostics](check_w17_lens.py) check cochain signs, scale powers, all 21 curvature slots, the weighted identity on harmonic modes, the trial derivative including its longitudinal part, scale selection and the instanton force integral. These checks can falsify individual formulas. They do not certify the PDE proofs.

[Reece and Rudelius, §§4.6–4.7](https://arxiv.org/abs/2603.04494) are the starting point for the orbifold and magnetic interpretation. Their paper already makes the lattice and confinement claim. The question here asks for the microscopic realization and a control of competing energies. The [ordinary worldsheet law](https://arxiv.org/abs/2207.13858), [interval boundary data](https://arxiv.org/abs/hep-th/0312069), [toroidal lattice](https://doi.org/10.1016/0550-3213(87)90001-0), [BPST instanton](https://doi.org/10.1016/0370-2693(75)90163-X), Yang–Mills heat flow, [compactness](https://doi.org/10.1007/BF01947069) and [removal](https://arxiv.org/abs/1811.03135) are prior inputs. Compare [Fadel](https://arxiv.org/abs/2112.00063) for monopole and Yang–Mills–Higgs decay on a one-ended three-manifold. Our estimates concern two separated cap balls, the compact torus modes and a specified exterior transport. The literature check is limited. No priority claim is made.

**Outstanding test.** Derive the localized stress and current, including any singular part and any change of the period law, from the actual strongly coupled boundary and chiral tensor theory. Determine whether that theory forces the measured signal or a genuine singular strand, and whether its renormalized energy with gravity and the dilaton dominates the costs above. Establish existence and stability against wall absorption, or exhibit a physically admissible competing channel. A lower bound in an empty sector would be vacuous.

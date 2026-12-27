# W17 · Audit of the wall transition and the endpoint tests

27 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Earlier audit](W17-TRANSFER-AUDIT.md) · [Reproduce the checks](check_w17_lift.py)

**Verdict.** Physical confinement in the singular Reece–Rudelius orbifold remains open. There are obstructions to a smooth wall transition, to a bulk supersymmetric gauge cone with an uncanceled Bianchi source, and to a pair of opposite Yang monopoles on the two walls at the proposed wrapped core. There is a conditional lower bound linear in separation. There is also a finite-energy family with uniformly bounded pair cost when the compensating differential source is freely assignable and its cost has two different growth regimes. These conclusions apply to different classes of fields.

## Claims and failure tests

| Calculation | What is established | What would defeat the inference to physical confinement |
| --- | --- | --- |
| [Joint lift and event](W17-CHANGE-OF-LIFT.md) | For a vacuum slab the former charge becomes a relative lift defect. An isolated event changing the projective wall bundle costs infinite bare action with a coercive wall power at least $3/2$. | A persistent excision of the projective trace, leakage, a core subtraction or a different short-distance action. |
| [Wall curvature](W17-WALL-CAPACITY.md) | Sharp logarithmic threshold for fourth-power curvature at the fixed circle. Ambient cost can vanish with a prescribed meridian. | The cheap sequence has superpolynomial peaks, fails stationarity and does not control the localized trace norm. |
| [Stationary gauge field](W17-WALL-CONE.md) | A stable projective bundle gives the correct order-three meridian. An uncanceled integrable Yang–Mills field forces a logarithmic three-form loss, or an inverse-cutoff loss for a closed bulk four-form. | An annular compensator, a nonintegrable gauge field outside the stated hypotheses, or a change in metric or kinetic weights. |
| [Endpoint and tension](W17-ENDPOINT-SUPPORT.md) | Low-dimensional defects alone cannot carry the compact exit under the real Bianchi test. Integral relative periods in uniform tubes and a kinetic comparison give linear pair cost. | A different total linking class, failing integral measurement, loss of the metric comparison, or widening supports. |
| [Differential matching](W17-DIFFERENTIAL-EXIT.md) | Genuine exterior monopole bundles and a widening source match the full differential gauge class with bounded quadratic cost outside the caps. | A required positive geometric mass term would charge this spreading as well. |
| [Four-sphere and singular caps](W17-CAPPED-EXIT.md) | At the proposed sheets the first-block gauge period is nonzero modulo three, the second zero. Two integrals characterize bounded pair cost in the specified source model. | The physical theory has to supply the compensator and its action. The trial source was freely chosen. The proof of the low-density necessity also requires a real exterior measurement. |

## Adversarial checks

### Bundles and dynamics

1. On the fixed circle a projective gauge loop could erase the centre transport if it were accessible. The mapping torus on the whole five-sphere rules out that loop in the vacuum equivariance sector. The Coulomb gauge in the trace estimate is normalized at a fixed point only after proving the symmetry acts by a constant there and throughout the sphere.
2. The outgoing choice of joint lift is an extra datum. Its localized parallel transport is trivial in the exterior lift. The nontrivial centre belongs to the comparison with the specified disk lift. A radial response calculated in a different lift cannot fix its energy. The [invariant half-index result](W17-TENSOR-INDEX.md) also does not identify the tensor state of a change of lift.
3. A time slice does not measure the cost of changing bundle class. The link for the event has dimension two and lies in the wall spacetime. The link for the static wall cone has dimension five. The separate normal link for the end of a wrapped sheet has dimension four. Interchanging these gives incompatible cutoff powers.
4. The cone has degree $-1$ and $c_2=4$ in each rank-three factor. The traceless pairing subtracts $1/3$ in each copy. The resulting $11$ is a base integral. The coefficient $121/(2\pi)$ is a lower bound on the minimum logarithmic coefficient, whose exact expression uses a Hodge inverse. A source concentrated at the tip cannot cancel an annular pairing. The three-form and bulk four-form arguments concern alternative boundary equations.

### Exits, signs and supports

1. The cap extension test uses the **total** Bianchi class. An individual gauge class need not extend when it has a nonzero ordinary four-sphere period. In the capped trials the source and gauge residues coincide, so their difference does extend. If an arbitrary branching singular set is allowed, torsion in the local obstruction group has to be checked anew.
2. In passing to the quotient, first descend the supported cycle on the free locus and then project. Dividing an equivariant homology identity by three would be invalid for this class. The covering-volume factor in the energy estimate is an integration convention.
3. Applying Stokes to a smooth full normal disk with $dH=Q$ would set every measured integer to zero. A nonzero integer requires an additional source or missing disk data. The gauge upper construction uses a vacuum outer frame and a genuine transition at the cylinder. A separate Dirac field with the same pure gauge written on both sides in one frame can erase the clutching. The alternative construction starts with the Dirac bundle and uses a source with $Q=0$ on the exterior. The cap interpolation takes place on the **same** bundle in an annulus. These procedures keep track of the winding once.
4. In the product of differential characters the difference of two topologically equivalent external lines kills the flat internal factor. The internal one-form is the difference of connections on the same line. Replacing it by an arbitrary real primitive would lose information about periods. Keeping only transverse components under a changing width would spoil closure and omit a term in the energy.
5. The mod-three residue can be read at one of the spectator fixed points by the moving normal Euler class. Constancy of the ordinary period then propagates it over the whole spectator torus. The unshifted second block also passes an independent descent test, since its underlying four-sphere number is divisible by the quotient degree. Opposite residues in the two internal columns cannot cancel a measurement on a single small sphere.
6. The two source tests distinguish real measurements from flat data. Without exterior periods one may prescribe a purely flat exterior character and concentrate all curvature cost in the caps. With those periods a power $p$ must be below $5/4$ at the core and above $3/2$ at low density to allow bounded pair energy. The convex function $\sqrt{1+s^2}-1$ passes both. A positive linear cost is sharp in order under the measurement. Even a bounded competitor in a physical theory would still require a separate analysis of possible metastability of a different tube.

## Reproducibility

Run from the project root with Python 3.9 or later and SciPy in an environment satisfying the existing scripts' dependencies. Keep assertions enabled.

```bash
python3 -W error check_w17_lift.py
python3 check_w17_microscopic.py
python3 check_w17_susy.py
python3 check_w17_defect.py
python3 check_w17_core.py
python3 check_w17_boundary.py
python3 check_w17_wall_spreading.py
python3 check_w17_area.py
python3 check_w17_ii.py
python3 audit_w17_ii.py
```

The new script checks centre residues, sphere factors, the monomial syzygy data by two criteria, the discriminant and cone coefficient, logarithmic rescaling, and the integer optimization in the tension estimate. It overenumerates regular root-factor possibilities subject to rank, full-rank determinant and central lattice conditions. All 788 surviving transport and orientation assignments pass the noncancellation test. It also checks the width moments and mixed term by radial quadrature, the two cap congruences for sample lifts, the angular transgression and both source-integral substitutions. An independent evaluation for the nonlinear test uses

$$
 \int_0^\infty \left(\sqrt{1+r^{2a}}-r^a\right)dr
 =\frac{1}{2(a+1)}\,\mathrm B\left(\frac1{2a},\frac12-\frac1{2a}\right)
 \quad(a=2,4).
$$

This follows by replacing $1$ by a parameter in the square root, differentiating and using scaling. Direct quadrature uses the rationalized expression. All ten scripts passed. These diagnostics check constants and finite cases. The general statements rely on the proofs. This audit was conducted internally, with no external peer review.

## Priority and remaining physical issue

[Reece and Rudelius, §4.7](https://arxiv.org/pdf/2603.04494) give the physical proposal and discuss a tension estimate. Our additional question is dynamical. [Bergshoeff, Gibbons and Townsend](https://doi.org/10.1103/PhysRevLett.97.231601) give the Yang-monopole boundary of an M5. The [heterotic brane letter](https://doi.org/10.1103/PhysRevLett.131.121601) and [full paper, §2.3.2](https://arxiv.org/abs/2411.04344) address four-sphere charges, opposite instanton numbers and the Bianchi equation. This comparison motivates the two-block test. The extra hypothesis here is equivariance with the RR isotropy at fixed spectator sites.

The mathematical methods have substantial precedents. The notes use the [curvature bound for holonomy](https://arxiv.org/abs/1905.01869), [small-curvature gauges](https://arxiv.org/abs/1906.03954), [Yang–Mills regularity](https://arxiv.org/abs/math/0209352), [Hermitian–Einstein connections](https://doi.org/10.1112/plms/s3-50.1.1), [syzygy bundles](https://doi.org/10.1016/j.aim.2008.04.009), [Hermitian Yang–Mills cones](https://arxiv.org/abs/1610.08283), [equivariant differential cohomology](https://arxiv.org/abs/1602.06921) and [differential characters](https://arxiv.org/abs/1303.6457). The targeted literature check did not identify a microscopic evaluation of this particular fixed-plane transition and compensated cap. No general priority claim is made.

The missing input can be stated as a boundary problem. For a unit residue on each of the two required sheets, determine what actually carries the opposite term in the Bianchi equation, what lift and tensor state it induces at the six sites, and whether flux can pass through the side boundary of an internal disk at finite cost. A tension estimate needs the resulting energy in the same normalization as the incoming brane, including backreaction. Neither a value for that action nor a proof of the existence or absence of a stable physical endpoint is supplied here.

AI-generated internal research audit.

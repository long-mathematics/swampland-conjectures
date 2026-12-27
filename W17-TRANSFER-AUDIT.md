# W17 · Audit of the nonlinear wall, tensor phase and magnetic transfer

27 December 2026 · [Previous audit](W17-SUSY-AUDIT.md) · [Reproducible checks](check_w17_microscopic.py) · [Paper II](papers/heterotic-fivebranes.tex)

**Verdict.** There is a sharp obstruction to a particular proposed transfer. A point retaining the unit relative centre twist has divergent bare magnetic energy in the two-derivative slab, even after simultaneous optimization of the non-Abelian bulk and a wall with a positive quadratic magnetic cost. The sharp bound survives cutoff-dependent wall spreading. This rules out absorption by that mechanism with a bounded bare energy. The physical W17 conjecture remains open.

## What the calculations establish

| Calculation | Result | Principal qualification |
|---|---|---|
| [Matter determinant](W17-PAULI-RESPONSE.md) | Exact exterior Green formula for radial compact flux. Fractional cubic tail and a logarithmic integer tail with a shape-dependent length. At unit joint winding the flavour moment of the tensor-branch hypers is $-\eta/(2\pi^3r^4\log(r/R_*))$ to leading order. | Free massless hypers, external fields and the stated lift. The joint calculation freezes colour. |
| [Parent nonlinear response](W17-NONLINEAR-RESPONSE.md) | The specified descent predicts $-\eta(9t-t^3)/(\pi^3r^4)$ and assigns the entire limiting unit coefficient to the Green–Schwarz term. | Requires a conformal branch, a specific lift, anomaly and R identification, and two Ward identities with no missing core term. No proof of that branch at unit winding. |
| [Intrinsic tensor](W17-TENSOR-INDEX.md) | The invariant half-index prescription gives phase one for the shifted vacuum on a detecting filling. With added class $x y^2+b u y$ the phase in turns is $(b+dx)/3$. | This evaluates one extension of the smooth tensor. Extra fixed-set fields or a different physical state can modify it. |
| [Magnetic energy](W17-TRANSFER-ENERGY.md) | Exact finite part at fixed radial trace, sharp moving-cutoff asymptotic for a quadratic wall and a nonlinear scalar minimization theorem for local powers above two. | One puncture, transition preserved, flat slab, fixed opposite end and the stated gauge energy. The scalar, gravity, wall state and change of source type require further matching. |

## Attempts to invalidate the results

1. **Discard the holonomy lift.** The central holonomy would be invisible to a distance taken directly in $PSU(3)$. The bulk and wall disks separately provide lifts. The difference of their holonomies records the relative transition. If the microscopic event ceases to admit these disks, the argument stops at that event.
2. **Screen by a noncommuting field on a shrinking annulus.** The circle variation and hemisphere estimate use the invariant norm before taking a scalar distance. Colour rotation cannot improve the bound. With a quadratic wall the lower bound completes a square against the full disk density. A smooth family of Cartan mixtures reaches both leading coefficients. Dropping the disk cost inside the cutoff is a different variational problem.
3. **Interchange cutoff and minimization.** The quadratic example has finite part unbounded below if each profile is renormalized first. At fixed cutoff the optimized energy in units of $\pi\|P\|^2/g_7^2$ is $1/\epsilon-\lambda^{-1}\log(\lambda/\epsilon)+O(1)$. It diverges positively. For power $p>2$ the dual weight is integrable at zero and the renormalized infimum is finite. The zero of that finite part changes with the subtraction. Even in the cubic model the signs at dimensionless coupling $3$ and $529$ differ.
4. **Use the magnetic answer as a brane mass.** In the split problem the regular scalar times the charge equals the optimized magnetic finite part with the kinetic wall term included. Adding its scalar partner and the prescribed source work cancels the answer. That cancellation uses a fixed puncture. It supplies no equality between the two states on opposite sides of an absorption event.
5. **Use trivial exterior holonomy to discard the unit flux.** Two waves survive at integer flux, with orders one and zero. Their log moments cancel at the next order only with both included. A common free-boundary spectrum at infinity consequently does not determine the core length. The unpaired nine-block even crosses a threshold before one unit.
6. **Use the combined derivative as the flavour derivative.** In the parent the colour anomaly cancels. In splitting the polynomial one must first hold the colour connection fixed when varying the flavour source. Differentiating the square restricted to the joint ray would assign some of the flavour response to a spurious colour variation. The two block derivatives sum to the diagonal one.
7. **Treat localized descent as a microscopic calculation at the conformal point.** The polynomial reproduces the independently normalized linear term and the smooth free hyper result in the first chamber. A continued cubic already fails for the nine-block at the unit. The derivation does not exclude localized R mixing, spectral flow or a separate term in the sphere variation.
8. **Represent the shifted vacuum by the trivial auxiliary bundle.** On the degree-two test this gives $2/3$ of a turn instead of zero. The order-three spin lift and the shift by $p_1(T)/4$ both matter. The fixed contribution for the natural lift cancels separately at both nonidentity rotations. Changing the lift within the same degree-four differential data preserves the result. Choosing a separate physical localized invertible theory is a different operation.
9. **Identify the two tensors.** The tensor in the wall anomaly square belongs to a six-dimensional parent. The invariant-index calculation is for the chiral tensor on the wrapped fivebrane. It cannot be used to delete the Green–Schwarz contribution to the parent current.

## Reproduction

Run the following from the repository root with NumPy, SciPy and SymPy installed.

    python3 -W error check_w17_microscopic.py
    python3 check_w17_susy.py
    python3 check_w17_boundary.py
    python3 check_w17_core.py
    python3 check_w17_defect.py
    python3 check_w17_conversion.py
    python3 check_w17_minimum.py

The new script differentiates the polynomial with independent block fluxes and checks the weights exactly. It evaluates the equivariant characters for 14,580 choices across four even degrees, testing all nine pairs of residues at each degree. It also solves two radial matching problems with different interiors. The flux shell gives an inferred offset $0.49989$ against $1/2$. The uniform disk gives $0.85900$ against $(e-1)/2$. These piecewise profiles allow analytic inner solutions. Matching uses a derivative jump for the shell and a regular Kummer solution for the disk. They test the limiting prescription independently of the small-momentum series for smooth profiles.

For the magnetic answer the script integrates the Coulomb energy in position space, then compares the finite-depth Bessel formula with an extrapolated strip cutoff at depths $0.6,2,6$ in units of the profile size. The largest observed discrepancy is below $6\times10^{-9}$ in the normalized energy. It checks the quadratic completion, logarithmic loss and the two analytic sign bounds. The numerical tests use floating point and are diagnostics. They do not certify convergence of the field theories. All seven scripts ran successfully on the recorded revision of the sources.

## Literature and scope of priority

The physical charge proposal is due to [Reece and Rudelius, JHEP 11 (2026) 222](https://doi.org/10.1007/JHEP11(2026)222). Their [§4 and discussion around (68)–(69)](https://arxiv.org/pdf/2603.04494) concern the magnetic interpretation and tension scaling. Our stronger dynamical question asks for finite-energy endpoints and an actual tube in the singular compactification. The lattice interpretation alone does not evaluate a wall transition.

The methods have substantial precedents.

* [Wang](https://arxiv.org/abs/2101.12648) gives the superconformal defect anomaly relations. [Bianchi et al.](https://arxiv.org/abs/2104.01220) give the monodromy current identity and free defect calculations. [Conti, Lozano and Rosen](https://doi.org/10.1007/JHEP04(2026)173) study holographic monodromy defects including six-dimensional theories. The particular parent polynomial used here comes from the [earlier tensor-branch computation](W17-BOUNDARY-WARD.md).
* [Borg and Pulé](https://web.ma.utexas.edu/mp_arc/c/03/03-189.pdf) study regularizations and extensions of the Aharonov–Bohm operator. [Kovařík](https://arxiv.org/abs/2103.08262) gives Pauli threshold resolvent expansions. The sensitive test here is the integrated six-dimensional response at a distant point, including the matching of the two exceptional waves.
* [Hsieh, Tachikawa and Yonekura, §4](https://arxiv.org/abs/2003.11550) give the smooth half-index construction. [Monnier](https://arxiv.org/abs/1310.2250) treats the M5 normal-bundle issue. The cited smooth results do not identify the singular extension used here.
* [Chanillo and Van Schaftingen](https://arxiv.org/abs/1905.01869) establish curvature bounds on holonomy. We use a two-lift distance to obtain the sharp slab estimate and give trial fields reaching the bound.

Targeted searches for these mechanisms, the singular heterotic endpoint and the paired rotation phase found no source deriving the complete W17 conversion energy. This is a limited literature check. No priority claim is made for the general methods or for a solution of W17.

## Remaining physical test

A resolving calculation must identify which joint defect occurs when the incoming fivebrane ends on the dynamical wall. In particular it must specify the relative bundle after the event, the actual tensor state on the fixed set, and the finite difference between the two core actions in the same normalization. An independent term proportional to the volume of a prescribed flat defect is invisible to the exterior flavour derivative, the mixed phase and variations at fixed geometry. Whether its coefficient is fixed by a microscopic supersymmetry algebra, tension or transition amplitude requires further input. The present observables cannot infer it. One still needs a stable or sufficiently long-lived finite-energy state, or an exclusion covering the other possible carriers, to settle the confinement question.

AI-generated internal audit. No external review.

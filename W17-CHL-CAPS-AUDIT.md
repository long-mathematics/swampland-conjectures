# W17 · Boundary action and capped fivebranes at order seven

27 December 2026 · [Note](papers/w17-chl-caps.pdf) · [TeX](papers/w17-chl-caps.tex) · [Electric test and earlier interaction](W17-CHL-AUDIT.md) · [Project register](RESULTS.md#w17)

## Verdict

**The leading signed boundary coupling, the planar loop minimum and the stated trial constructions pass this internal independent AI audit. Physical W17 remains open.** Separate passes checked the local brane model, the variational estimates, the rotated lattice root and the global endpoint argument. This is not external human peer review.

There are three different energy questions. Combining their answers would overstate what has been established.

| Question | Result | Required inputs |
| --- | --- | --- |
| What does a straight sheet source on the singular plane? | The calibrated first variation and a local two-center reduction give the same signed scalar coupling. An exact finite-length minimization is possible for one Abelian DBI sheet. | Fixed spectator period, commuting local fields, fixed contact target for the nonlinear test |
| Can a compact pair have finite energy after minimizing its localized fields? | Yes. Sections 5–8 give the exact minimum including scalar source work for a smooth planar loop. Magnetic and scalar bulk energies separately diverge in the singular limit. | Specified minimal adjoint linking, signed boundary term, prescribed smooth loop and fixed polarization |
| Does one end have finite excess over a semi-infinite straight tube? | Sections 12–14 give finite-energy trials, including a smooth construction when additional root fields are allowed. The absolute difference of energy densities is integrable. | Prescribed far phase, positive core size, local enhancement and bounded kinetic data in the smooth model |

A finite compact pair in the second line does not imply the third. The last line does not establish existence of a stationary soliton.

## Adversarial checks and corrections

1. **Relative versus full flux.** A flux on the first D6-brane decomposes into equal trace and relative contributions at quadratic order. With $a=2\pi\alpha'$ and $q=2\pi$, the sheet gives $T_4=q aT_6$, $e^{-2}=T_6a^2/2$ and $T_4a/2=q/e^2$. Assigning the entire sheet displacement to the relative generator would double its slope. The signed source uses the projection onto the calibrated direction. A transverse period variation can have zero linear response. Reversal flips magnetic charge and normal sign together.

2. **The spike cannot be continued past its target.** The sheet outside radius $\epsilon$ costs $T_4 a/(2\epsilon)$ on the matched branch. A nonnegative continuation can cancel this dependence only while the displacement fits in the available length. The fixed-target minimization gives a cusp at contact and a smaller force $T_4 c$ at finite length. There is no justification here for extending the linear boundary term through that cusp. An unmodified positive quadratic magnetic term with fixed linking and no negative boundary work diverges at least as $q^2/(8\pi e^2\epsilon)$ per unit defect length.

3. **Borderline modes and bent sources.** One cannot replace the flux moment by the scalar norm on generic boundary data. In parallel normal coordinates the factor $w=1-\kappa\cdot z$ multiplies the square and the boundary term. The potentially logarithmic contribution reduces by Bianchi to a locally integrable term and a trace whose isotropic part has zero angular integral. A logarithmic cutoff removes the $O(r^{-1/2})$ corrections at squared energy cost $O(1/|\log\delta|)+O(\delta)$ plus vanishing residual tails. This justifies the norm comparison on a dense class.

4. **Nonabelian screening and signs.** Rotational holonomy gives a scalar lower bound even for connections without rotational symmetry. With positive planar boundary orientation, normal frame $(v_1,v_2,N_{\rm in})$ and flux $+q$, the comparison form is $-db\wedge d\theta/(2\pi)$. The sign was made explicit so the Stokes comparison has matching fluxes. The proof now uses a direct potential from the planar domain and the full magnetic boundary contraction. The scalar trace estimate and magnetic correction both vanish with the cutoff. Equality forces a parallel scalar direction on compact sets, hence Cartan reduction. A flat longitudinal holonomy can remain.

5. **Infrared stress test.** A smooth loop has a finite diagonal limit because its numerator vanishes quadratically. At large leg length $H$ and fixed separation the massless circle mode produces
   $-q^2 H\log(H/L)/(\pi e^2L)+O(H)$
   in the on-shell localized energy including source work. Adding a fixed bare tension cannot remove this term. The calculation gives no cutoff-independent physical tension in this approximation. The transverse phase is measured at intermediate radii. It tends to the identity at infinity for each compact pair.

6. **A wrong complex structure would destroy the second sphere.** The class $D$ has nonzero projection to the original transcendental lattice. It becomes effective after rotating the hyperkähler complex structure and resolving the seven nodes. The primitive positive projection leaves room for only one positive-area irreducible component. Orthogonality and adjunction exclude exceptional summands. The first sphere $C$ still meets an $A_1$ point. These are distinct same-orbit sweeps, not representatives of the earlier two-fiber cap as embedded surfaces.

7. **The sign of the displacement matters.** The intersections at nonzero translates enter the heat calculation even when they lie one or more periods away. The slope numerators in Section 11 are positive for both spheres. Therefore $d_A<R$ for large $R$. A cap lies inside one base interval. The available gap shrinks like $R^{-2}$, so smooth cutoffs at fixed period provide no uniform derivative control. The two wells do not prove simultaneous rational phase recovery.

8. **Smoothing needs new fields.** The old adjoint bundle has nontrivial second Stiefel–Whitney class on a linking sphere. A smooth filling with that bundle alone is impossible. In the enlarged root sector the transition winds by a coroot and is contractible. For $C$ the projection of $\operatorname{diag}(1,-1,0)$ on the old slots is $-H$ in the paper's normalization. The revised construction makes both the triplet and the commuting scalar component constant in an inner ball. A purely linear radial profile for the commuting component could be nonsmooth there. The Kähler paths in Section 13 check that one can approach each enhancement without requiring the full orbit to become light at once.

9. **The energy upper bound does not select the magnetic phase.** The straight flux of the trial is fixed by requiring zero transverse mean in the ideal continuation, consistent with the sweep. A different invariant far phase can also have finite energy. Compact deformations and annular spreading must still be confronted for a physical endpoint. The independently required circle monopole, the intrinsic tensor sector and the relation between the two coupling regimes are unresolved.

## Prior constructions and new calculations

The Dirac–Born–Infeld spike and the monopole boundary term are established ingredients. See [Callan–Maldacena](https://arxiv.org/abs/hep-th/9708147), [Gibbons](https://arxiv.org/abs/hep-th/9709027), [Moore–Royston–Van den Bleeken, §2.1](https://arxiv.org/abs/1404.5616) and [their brane construction](https://arxiv.org/abs/1404.7158). For geometric and global input see [Garbagnati–Sarti, §4.6](https://arxiv.org/abs/math/0603742), [Fraiman–Parra De Freitas](https://doi.org/10.1007/JHEP10%282021%29002) and [Cvetič et al.](https://arxiv.org/abs/2307.13027).

[Pucci, (2.20) and (4.6)](https://arxiv.org/abs/1207.6627) gives the corresponding difference of contour integrals in flat space. See also [Gomis–Okuda–Trancanelli](https://arxiv.org/abs/0904.4486) and [Drukker–Gross–Ooguri](https://arxiv.org/abs/hep-th/9904191). The kernel itself has precedent. The deductions here include the minimization over the specified adjoint class on the periodic space, its finite-segment measurement, the two single-sphere constructions and the end-energy bounds. No exhaustive priority claim is made.

## Reproduction

~~~sh
python3 check_w17_chl_caps.py
python3 audit_w17_chl_caps.py
python3 build.py
cd papers
tectonic w17-chl-caps.tex
~~~

[Exact checks](check_w17_chl_caps.py) use the Python standard library. They compute the cyclic intersections from the section labeling, the two possible gluing signs, the slope differences and positive rational lower bounds. With the tail included, $2.2394<S_C<2.2410$ and $3.1739<S_D<3.1761$. These are slope numerators, not numerical displacements. The latter depend on the Ricci-flat metric.

[Independent numerical checks](audit_w17_chl_caps.py) use mpmath with 40 decimal places. They integrate the nonlinear equality profile and compare against the analytic minimum, check the direct circular contour integral, planar kernel normalization, tail bound, periodic Green function and a test cap transition. Both scripts passed. They do not establish a microscopic effective action or verify an eleven-dimensional solution.

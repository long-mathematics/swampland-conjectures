# W17 · Static tube obstruction, audit and priority

26 December 2026 · [Research note](papers/w17-capacity.pdf) · [TeX](papers/w17-capacity.tex) · [Local checks](check_w17_capacity.py) · [Independent calculation](audit_w17_capacity.py)

**Conclusion.** The stated estimate survived internal adversarial review. It excludes entire straight tubes in the stated smooth static system, and excludes persistent fixed-width gauge characters in the middle of arbitrarily long static segments. It leaves the microscopic confinement conjecture open. This is an AI-generated note with a separate derivation and two computational checks. No external reviewer has certified it.

## Why this tests the physical proposal

The [index calculation](W17-INDICES.md) finds abstract magnetic characters sufficient under the tree-level prescription. A proposed realization has to explain why the flux remains localized. The [earlier trial fields](W17-ENDPOINTS.md) can spread, and the [earlier virial identity](W17-PHYSICAL-NEXT.md) allows nonflat stationary solutions when the internal and transverse gauge terms balance. Neither result proves the present obstruction.

The new calculation couples the static metric, dilaton, three-form and gauge terms. On the smooth torus cover, with bounded distortion, bounded dilaton and lapse, the given scale bounds and the source hypotheses, the positive integral per compact volume in the central part of a fixed-radius cylinder is $O(L/\log(L/w))$. A fixed nonzero lift seen on a positive fraction of the disks costs at least $cL$. This contradicts the bound at large separation even with arbitrary endpoint cores removed. The integral is a field norm, not a gravitational mass. The proof never assumes a lower bound on an ADM tension.

The restricted conclusion holds for both the RR and W24 gauge realizations on their original Cartans. In particular even a topologically permitted transition on a wall must still produce an object outside this obstruction or violate one of the estimates. A sufficient way out is **not** established. Whether localized fields support a dynamical tube and finite excess endpoint energy remains unknown.

## Independent analytic checks

**1. Time sign.** Use an orthonormal time vector. On a pure electric basis form the signed norm is $-1$ while the time contraction is $+1$. On a magnetic basis form the signed norm is $+1$ while the time contraction vanishes. For a general linear combination $aA-u$ of the lapse exponent and twice the dilaton, the electric coefficients are $a/2-1$ for the three-form and $a-1$ for the gauge field after extracting $\lambda$. The magnetic coefficients are one. Thus any $a>2$ gives the requisite bulk sign. The choice four also gives coefficient one for the two test tension sources. For a tangent curvature component the second antisymmetric pair may be timelike, so both signs occur. Suppressing that term would give an invalid stronger conclusion.

**2. Alternative derivation of the highest derivative estimate.** In the notation of Section 3.4 take the locally exact form $X=dz$ and $Y_{ij}=\nabla_iX_j$. Regard $Y$ as a one-form in $i$ with a covector value in $j$. The bundle-valued Hodge identity on $\chi^2Y$ gives, with integrals in ordinary volume,

$$
 Z=\int\chi^4|\nabla Y|^2\le C(KN+J+I),
 \qquad I=\int\chi^4|{\rm Rm}(\cdot,\cdot,\cdot,X^\sharp)|^2 .
$$

Indeed $d^\nabla Y={\rm Rm}*X$ and $(d^\nabla)^*Y$ is a signed sum of $d\Delta z$ and $\mathrm{Ric}*X$. The Weitzenböck potential is bounded by $CK$ and the cutoff costs $J$. To recover the needed estimate without counting $I$ on both sides, contract $R_{ij k l}X^l$ with $\nabla_iY_{jk}-\nabla_jY_{ik}$ and integrate by parts. The derivative on curvature is its divergence, a difference of derivatives of Ricci. Integrate those derivatives off Ricci. The absolute values of the resulting integrands are bounded, up to constants, by

$$
 \chi^4 K|Y|^2+\chi^4|\mathrm{Ric}|\,|\nabla Y|
 +\chi^3|d\chi|\,|Y|\big(|\mathrm{Ric}|+|{\rm Rm}(\cdot,\cdot,\cdot,X^\sharp)|\big).
$$

Here the bounds on $X$ and $|\mathrm{Ric}|\le CK$ were used. Hence $I\le\delta(Z+I)+C_\delta(KN+J)$ for every $\delta>0$. Take $\delta$ sufficiently small in the Hodge estimate. Finally $J\le\delta' Z+C_{\delta'}I_4$ by the interpolation argument in the note. This yields $Z+I\le C(KN+I_4)$ independently of the scalar Hessian commutation formula used in the main proof.

**3. Global versus local arguments.** The proof uses no global finite-action hypothesis for the main estimate. In the harmonic-form construction the corrections have zero average on *each* flat torus by the nontrivial rotation representation. The weighted average need not vanish. The iteration uses balls with radii increasing by a fixed multiple of $D$ and zero boundary trace for the correction. The lifted local mean-value bound uses the flat cell count to cancel the torus volume, even for very unequal cycle lengths. Poincaré applied to the Gram matrix estimates the measure of the rank-loss set. It does not assume a pointwise frame everywhere. This costs $D^2K^2N$, explaining the additional smallness requirement. If the metric mixes spectators without the specified block condition, this argument no longer provides all the harmonic forms.

**4. Dimension check and a separate special case.** The complement to the controlled directions has dimension two or three. The kernel of the Ricci map on algebraic curvature tensors has dimension zero in both cases. In dimension four the kernel has dimension ten. Thus one cannot apply the same argument by merely removing one more good direction in the endpoint problem. For the separate four-dimensional transverse product check, the Euler characteristic vanishes on $D^2\times T^2$. In full tensor norms the Euler density is proportional to $|\mathrm{Rm}|^2-4|\mathrm{Ric}|^2+\mathrm{Scal}^2$. Zero boundary contribution and finite curvature integral give an independent proof of straight-tube flatness for that geometry, with only $\lambda K$ small. A general asymptotic end is not assumed to satisfy this boundary condition.

**5. Holonomy and localization.** A full boundary holonomy in $E_8$ can be the identity even for the required cocharacter. At a fixed point one retains the path lift in the local centralizer. A nontrivial lift has to leave a uniform logarithm chart in the ambient group along some sector. The ribbon estimate carries that sector to a torus ball. A disk bound only on the fixed locus would have given a measure-zero lower bound. A boundary gauge change of nonzero winding which fails to extend over the disk is not a permitted change of disk trivialization. If the physical defect carries its phase in a gerbe, a different isotropy sector, a nongeometric duality defect or a singularity, the disk criterion must be justified separately.

**6. Endpoint and scale stress tests.** The axial cutoff lies well away from the two ends. The exact radial squared mass is $\pi R^2(1-(2b+1)e^{-2b})/(2b^2)$ with $b=\log(R/w)$. This makes the axial cutoff cost $O(L/b^2)$, smaller than the radial cost. Letting $D$ or the curvature bound grow without control, dropping the lapse lower bound at a horizon, or allowing the tube to widen with separation can remove the fixed positive lower bound. The upper bound still excludes a linear amount of controlled bulk energy within $w=o(L)$ at fixed parameters and $w$ bounded away from zero. For $L$-dependent widths the holonomy argument alone need not supply this amount. The proof concerns the middle of a long segment and does not assume the existence of a static unbalanced endpoint.

**7. Correction terms.** Section 5.1 bounds the effect of an extra smooth error density. Under the same scale hypotheses, a fixed-width charged family would require error integral per compact volume of order at least $L$ in the tested region. Error densities uniformly small compared with the controlled fields can be absorbed. The result supplies no bound on the omitted heterotic terms in a string-scale core. It does not apply to delta sources by a limiting argument with unbounded $K$.

## Addendum: codimension-two sources

26 December 2026. Section 5 of the note and the general test $aA-u$ were added after the audit above. They have had an internal derivation check and [exact checks](check_w17_codimension_two.py), with no external review.

- **Gap found.** For a tension source of spacetime dimension $k$ and weight $e^{-2b\Phi}$ the coefficient of $aS_{00}-s$ is $(a(1-b)-k+8b)/2$. With $a=4$ the original hypothesis was silent about $(8,1)$, the only type with $k\le8$ for which no $a>2$ gives a positive coefficient. The wrapped vortices proposed by Reece and Rudelius have $k=8$ and unknown $b$.
- **Tension bound.** Keeping this source as a separate density $\tau$ adds $C\lambda K[\tau]$ to the capacity estimate. It enters neither the time nor the dilaton equation. The negative part of the weighted Ricci tensor does not see it either, so the bad-set estimate is unchanged. The resulting lower bound on the tension has no $\lambda$. Its constant is not explicit.
- **Product condition.** With a product metric, $H=0$ and only $\tau$, the traceless planar equation forces constant dilaton. This gives $|F|=|\kappa|$ pointwise and deficit at least $2\pi\|m\|$. All nonzero classes from $\Lambda$ have squared length at least two. In $E^\vee/\Gamma^\vee$ only $\pm W$ pass in RR and none in W24.
- **Limits.** The converse examples solve the Einstein, dilaton and Bianchi equations used here. They need a gauge current. The condition is not proved for nonproduct metrics or nonzero $H$, and says nothing about string-scale or nongeometric cores.

## Addendum: varying torus metric and three-form

26 December 2026. Section 5.4 of the note replaces the product metric and $H=0$ by invariance along the torus. The reduction formulas and the planar identities have [symbolic checks](check_w17_warped.py). The compactness proof has had an internal adversarial reading only.

- **Why the order improves.** The first estimate gives $N=O(\lambda)$. The time equation and the trace of the torus equation then contain only curvature components of squared integral $O(\lambda)$, multiplied by $\lambda$. This makes the integrals of $|H|^2$, $|J|^2$, $|dA|^2$ and $\lambda|F_1|^2$ of order $\lambda^2$. The squared traceless Hessian of $u$ has integral $O(\lambda^3)$, while $u$ itself varies at order $\lambda$.
- **Weak limits are not enough.** Oscillating $F_{12}$ and $\kappa$ could have equal weak limits of their squares and unequal integrals. The strong estimate of the traceless Hessian gives strong local convergence of $|\kappa|-|F_{12}|$ to zero.
- **Logarithmic growth.** The rescaled dilaton need not be bounded. The Liouville step allows logarithmic oscillation and excludes both the rotational and the translational case by quadratic area growth.
- **Lattice step.** The lift is tested at each fixed site. A nonzero class in $\Lambda/\Gamma^\vee$ fails to lie in the coroot lattice of some site, where every representative has squared length at least two. For W24 the bound $4/3$ holds on all of $M$.
- **Hypotheses.** Bounded dilaton and lapse, finite tension, comparability with a flat product, torus invariance, small $\lambda K$ and bounded $Kw^2$. The threshold is not explicit. Fields varying along the torus, singular or string-scale cores and nongeometric carriers are not covered. A gauge current on the source evades the final no-current statement but not the bound $2\pi\|m\|_*$.

## Computational audit

Run from the repository root with assertions enabled. The second script uses SymPy.

~~~sh
python3 check_w17_capacity.py
python3 audit_w17_capacity.py
python3 check_w17_codimension_two.py
python3 check_w17_warped.py
python3 check.py
python3 check_w17_indices.py
python3 audit_w17_indices.py
python3 check_w17_wall.py
python3 audit_w17_wall.py
tectonic papers/w17-capacity.tex
~~~

- The first script contracts all 165 independent gauge and three-form basis components with the Lorentz signs, checks the two tension examples, determines the dimension of undetected curvature by exact elimination, and tests fixed-site detection on the two $E_8$ root systems.
- The second script imports no project modules. It reconstructs the static equations from Christoffel symbols on a variable diagonal test metric, checks 2,025 ordered curvature-pair cases, integrates all three radial cutoff expressions and rebuilds the characters using integer coordinate differences and the earlier TeX data. It finds 9 distinct RR and 27 distinct W24 profiles, including zero. Using only the first Wilson label loses information.
- The calculations check identities and potential counterexamples to individual steps. They do not establish the analytic estimates by sampling or decide the string spectrum.

## Priority check

The targeted search covered the confinement papers and later citations, heterotic fivebranes of codimension two, heterotic soliton rigidity, harmonic forms and torus stability, and curvature control of holonomy. Principal overlaps are as follows.

| Source | Prior result and scope |
|---|---|
| [Etheredge et al., JHEP 10 (2025) 186](https://doi.org/10.1007/JHEP10(2025)186) and [Reece–Rudelius, JHEP 11 (2026) 222](https://doi.org/10.1007/JHEP11(2026)222) | Confinement proposal, examples, magnetic lattice inclusion and transport argument. The static localized realization tested here is stronger than the inclusion alone. |
| [Maxfield–Sethi, JHEP 08 (2014) 066](https://doi.org/10.1007/JHEP08(2014)066) | Equations (3.1)–(3.12), the same-sign dilaton source of the pair and the possibility of curvature cancellation in §4.4.4. Their domain wall problem has different asymptotics. |
| [Sasaki–Yata, JHEP 10 (2017) 214](https://doi.org/10.1007/JHEP10(2017)214) | Codimension-two gauge fivebranes. The squared-logarithmic growth in (58) evades bounded dilaton. Asymptotically small Ricci alone does not imply the hypotheses. |
| [Moroianu–Murcia–Shahbazi, NYJM 28 (2022)](https://arxiv.org/abs/2101.10309) and [Carron–Mondello–Tewodrose, JLMS 107 (2023)](https://doi.org/10.1112/jlms.12704) | Heterotic solitons in four dimensions and stability of closed tori under curvature control. Related geometry, with different equations or hypotheses. |
| [Chanillo–Van Schaftingen, PAFA 5 (2020)](https://arxiv.org/abs/1905.01869) | Curvature bounds on holonomy amplitude. We use the elementary swept-surface bound, then the fixed-point sector and torus thickening argument. |

I found no earlier source giving the displayed static heterotic capacity estimate with the torsionful curvature square retained and the fixed-site lift obstruction on long segments. This is a non-exhaustive priority check. The weighted Bochner method, the local mean-value estimate, Chern–Gauss–Bonnet, logarithmic capacity and the Lie-group fundamental group formula are standard.

# W17 — Testing the long-lived tube proposal

Research note, 21 December 2026. AI-generated; internal audit only, no external review. [Exact checks](check_w17_stability.py) · [Simulation output](w17-tube-output.txt) · Builds on [W17-ENDPOINTS.md](W17-ENDPOINTS.md).

> **Update, 26 December.** The [torsion fivebrane note](papers/w17-torsion-fivebranes.pdf) finds a long-lived tube in a smooth relative of the Reece–Rudelius model whose splitting is zero. Proposition 3 below needs a massless size mode, which depends on the holonomies at the brane. The suggestion in §6 is therefore withdrawn. The results for W24 stand. [Audit](W17-TORSION-AUDIT.md).

> **Analytic follow-up, 26 December.** A [smooth equivariant family](W17-WALL-SPREADING.md) now proves strict Yang–Mills descent from the opposite-unit limit in the root sector. The [open cap](W17-WALL-CAP.md) permits a pair of opposite exteriors at uniformly bounded gauge and real three-form energy if the return region may grow sublinearly with separation. This leaves open other starting configurations, the physical conversion and any distinct local minimum. See [the audit](W17-SPREADING-AUDIT.md).

**Strong form tested.** *Whenever the lattice WGC fails at a charge $q$, there is a long-lived flux tube ending on a fractional monopole $m$ with $m\cdot q\notin\mathbb Z$.* The published papers present a pattern and do not state it this sharply.

**Result.** In the Reece–Rudelius $T^4/\mathbb Z_3$ model and in W24, at large radius:

1. The lattice WGC fails at explicit charges $q$, given the HRR extremality criterion. *(proved)*
2. Each Wilson-charged class has a root representative admitting the same four-dimensional $SU(2)$ truncation. This is an existence statement about representatives.
3. In that problem selected compact configurations spread into diffuse flux. *(numerical, classical)*
4. There is no trap at string size on the instanton branch, at leading order in the separation. *(argument from supersymmetry and symmetry)*

**Paper II correction.** This is evidence about selected configurations. A consistent truncation does not exhaust all fields, windings or metastable minima. Neither the strong form nor the lattice statement $M^\vee\subseteq\Gamma_{\rm ext}$ has been disproved. See the [audit](W17-II-AUDIT.md).

## 1. Where the lattice WGC fails

Let $q$ lie in the winding coset $\Lambda+\sum s_iW_i$ with $s\ne0$ mod 3, and assume $V\notin M$, so no twisted state has this charge. Write $G$ for the torus metric in units of $\alpha'$. On a hexagonal plane $G=t\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}$ and $\mathrm{Im}\,T=\frac{\sqrt3}2t$.

**Theorem 1.** Every one-string state of charge $q$ satisfies
$$\frac{\alpha'm^2}4\ \ge\ \frac12\Big(\frac{q^2}2-1\Big)+\frac14\min_w w^TGw ,$$
where $w$ runs over windings in class $s$. So $q$ violates the HRR bound once $\min_w w^TGw>q^2+2$, for any compatible metric and $B$-field.

*Proof.* Level matching gives $\frac{\alpha'm^2}4=\frac{q^2}2-1+N_L+\frac{p_L^2}2=\frac{p_R^2}2+N_R$, with $N_L,N_R\ge0$. Average the two expressions and use $p_L^2+p_R^2\ge w^TGw$. ∎

As the radius grows, the bound fails at every site of these cosets with $q^2<\min_ww^TGw-2$. The number of violating sites is finite at each radius and unbounded as the radius grows.

*Sharp thresholds at $B=0$, one plane.* For the charges below, the minimum over momentum gives $t+\frac4{9t}$ in place of $w^TGw$. The bound is attained by a state with $N_L=N_R=0$ near and beyond the thresholds, so $q$ is violated exactly when $t+\frac4{9t}>q^2+2$.

| Model | Charge | $q^2$ | Violated for |
| --- | --- | ---: | --- |
| Reece–Rudelius | $SU(3)$ fundamental $\frac13(0,0,2,-1,1,0,0,0)$ | $\frac23$ | $t>\frac{4+2\sqrt3}3\approx2.49$ or $t<\frac{4-2\sqrt3}3\approx0.18$ |
| W24, each Wilson plane | $q$ with $Q_Y=0$, listed in the check | $\frac43$ | $t>\frac{5+\sqrt{21}}3\approx3.19$ or $t<\frac{5-\sqrt{21}}3\approx0.14$ |

The two thresholds multiply to $\frac49$, as the duality $T\to-1/(3T)$ requires. All eight nonzero winding cosets of W24 have minimum $q^2=\frac43$. The bound survives projection to rank 15, because $Y/2\in L$ keeps the winding coset fixed and the rank-15 bound is the stricter one.

The Reece–Rudelius model is the cleaner example. It is a supersymmetric six-dimensional vacuum without W24's uncancelled FI term, and $q$ is charged only under an unbroken $SU(3)$. Reece and Rudelius already found this violation at large radius. The threshold and Theorem 1 are what is added.

## 2. A four-dimensional sector for root representatives

**Theorem 2.** Let $m\in\Lambda$ have a nontrivial Wilson character $\chi$, and let its class contain a root $\alpha$. For every $\mathbb Z_3$-invariant metric, $SU(2)_\alpha$ fields pulled back along a suitable holomorphic projection $T^{2k}\to\mathbb C/\mathbb Z[\omega]$ form a consistent truncation. Up to an overall factor it is the problem of W17-ENDPOINTS §3: $SU(2)$ on $\mathbb R^2\times(T^2/\mathbb Z_3)$ with local phases $0,\frac13,\frac23$.

*Proof.* After conjugating the complex structure on some planes, the twist is multiplication by $\omega$ and the lattice is a free $\mathbb Z[\omega]$-module $N$. The character factors through $N/(1-\omega)N=\mathbb F_3^k$ as a nonzero linear form. $SL_k(\mathbb Z[\omega])\to SL_k(\mathbb F_3)$ is onto, so this form lifts to a primitive $\mathbb Z[\omega]$-linear map $\ell:N\to\mathbb Z[\omega]$. It induces an equivariant holomorphic projection onto $\mathbb C/\mathbb Z[\omega]$. An invariant metric is Hermitian, so $\ell$ is a Riemannian submersion onto a hexagonal torus of some area $\mathcal A_{\rm eff}$, with flat parallel fibres. The $\alpha$-holonomy depends only on $\ell$. The Yang–Mills equation on the cover preserves pullback fields because the projection is linear with parallel horizontal distribution and the root subalgebra closes under brackets. The equation then descends equivariantly. At the fixed points the phase is affine and nonconstant in $\ell$ mod 3. The energy is $V/\mathcal A_{\rm eff}$ times the four-dimensional one, which is scale invariant once $\mathbb R^2$ is rescaled with the plane. ∎

For factorized planes $1/\mathcal A_{\rm eff}=\sum1/\mathcal A_i$ over the planes with a nontrivial character (unit coefficients). No new simulation is needed for classes involving two planes.

- **W24:** 24 of the 26 nonzero classes are covered. The other two have trivial Wilson character and pair *integrally* with every winding charge, so they are irrelevant to these violations.
- **Reece–Rudelius:** all six classes with nontrivial Wilson character contain a root and are covered. The other two are irrelevant for the same reason.

The two pure-twist classes and the two classes without a $Y$-neutral root are **different pairs**. In the coordinate order of Paper II, the latter are $(1,2,0)$ and $(2,1,0)$, both Wilson-charged. Only 22 of 24 Wilson-charged classes have a neutral root. This distinction matters when imposing the anomalous-photon constraint. No reduction for arbitrary longer representatives follows.

## 3. The simulation

W17-ENDPOINTS §4 follows the compact tube with two lattice spacings and three actions. It spreads each time and its energy falls at every recorded step. Two further random starts ($N=12$, stronger noise, a different box) converge to the same compact pair, with $E=2.094$ in the disc. Both spread on release and reach $E=0.433$ after 300 sweeps. The agreement shows that this minimum is the one generic starts find. It is not a separate search for other minima.

This tests the lowest compact configurations reached from these starts. It does not prove that no other local minimum exists. For the two irrelevant W24 classes the relaxation went directly to spread flux and never formed a compact tube, so their stability remains untested.

## 4. No trap at string size on the instanton branch

> **Scope correction, 26 December.** The four-dimensional isotropic harmonic cancellation below applies to a massless exchange kernel at first order. [Keeping the interval modes](W17-CONVERSION.md) gives a quadratic size term for two opposite columns at one wall. Even the [zero-mode product energy](W17-COMPENSATOR.md) has a higher-order logarithmic effect. Neither calculation determines the microscopic force at string size. The [core moment criterion](W17-CORE-MOMENTS.md) shows why a fixed-plane contribution can matter.

Classical field theory fails when the instanton size $s$ reaches $\sqrt{\alpha'}$. One can still control the size dependence when the two branes are far apart, $d\gg\sqrt{\alpha'}$, which holds at large radius.

**Proposition 3 (leading order in $1/d$).** Assume that each wrapped brane separately has an exact moduli space, and that distant branes interact through massless exchange. Then near zero size
$$V(s,s')=V_0-C\,\frac{s^2s'^2}{d^4}+O(d^{-6}),\qquad C>0,$$
for a suitable relative orientation. The zero-size pair is not a local minimum.

*Argument.*

- *One brane.* The one-instanton moduli space of $E_8$ is the minimal nilpotent orbit. Each brane is locally half-BPS, so it has no potential of its own at any $s$. The size modulus survives the orbifold projection, because the root vector $e_\alpha$ satisfies the equivariance condition at both fixed points where a brane sits.
- *Gauge exchange.* The long-range gauge field is set by the $E_8$ moment map, which is of order $s^2$ and is a protected quantity. The dipole interaction has orientation factor $|u|^2-4|u\cdot\hat R|^2$ ([Schäfer–Shuryak, §IV](https://arxiv.org/abs/hep-ph/9610451)). Equivariance puts $u$ in the internal plane, where the average of this factor over the angle is $-1$. Some angle is therefore attractive, whatever the sum over images gives.
- *Gravity, dilaton and $H$.* These could contribute at order $\alpha's^2/d^4$ and compete at $s\sim\sqrt{\alpha'}$. They do not. $E_8$ acts transitively on the link $E_8/E_7$ of the moduli space, so a gauge-singlet source depends on $s$ alone and is invariant under rotations. The isotropic quadrupole gives $s^2\nabla^2(1/x^2)=0$ away from the brane, and the monopole is the tension, which does not depend on $s$. The explicit gauge fivebrane shows the same: $\frac{x^2+2s^2}{(x^2+s^2)^2}=\frac1{x^2}+O(s^4/x^6)$. ∎

## 5. Remaining exits

The strong form could still survive in these models through any of the following.

1. **The tensor branch.** An ordinary compact internal membrane network cannot remove the candidate tensor obstruction for any nonzero character under the hypotheses of [Paper II](papers/heterotic-fivebranes.pdf). Additional wall endpoints, a different effective class or localized sectors require a separate analysis. The existence and stability of a separated pair are open.
2. **Another local minimum** not reached by the simulation.
3. **Monopoles in $\Lambda'$.** These have good descriptions only in the dual frame. At leading order their tubes have $\kappa^2T=3\,\mathrm{Im}\,T$ at $\mathrm{Re}\,T=0$. At the two thresholds above this is 6.46 and 8.30, already beyond the conical limit $2\pi$. The formula is extrapolated there, so this is an indication and not a proof.
4. **Weaker readings of W17.** If "confined" does not require a long-lived tube, or if only the lattice inclusion is asserted, these models are not counterexamples.
5. **The HRR criterion**, on which "violation" depends.

## 6. What this suggests

In these vacua the WGC deficit is finite at each radius and the sublattice splitting $m_{\rm split}$ vanishes, as Reece and Rudelius note. The examples with robust tubes in [2502.14951](https://arxiv.org/abs/2502.14951) have $m_{\rm split}>0$. A natural corrected statement is that long-lived confining tubes accompany **nonzero splitting**, meaning violations at arbitrarily large charge, and not isolated violations. This is a proposal, not a result. *It is contradicted by the example in the update above.*

Next steps: determine the effective C-field on $\mathbb C^3/\mathbb Z_3$ and $\mathbb C^2/\mathbb Z_3$, and replace the simulation by a proof that the four-dimensional problem has no compact local minimum.

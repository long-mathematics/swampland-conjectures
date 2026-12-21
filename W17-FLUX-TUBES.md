# W17: integral Bianchi obstruction and proposed confining flux tubes

Research note, 21 December 2026. AI-generated; internal audit only, no external review. [Exact checks](check_w17_w24_physical.py) · [Electric theorem and two-vacuum reduction](W17-MAGNETIC.md) · [W24 rank reduction](W24-RANK-REDUCTION.md).

**Result.** [W17-MAGNETIC.md](W17-MAGNETIC.md) left one nonperturbative input open: that monopoles of auxiliary vacua can be carried into the target through finite-tension interfaces. This note proposes an alternative for conventional heterotic $T^6/\mathbb Z_3$ and $T^6/\mathbb Z_7$ orbifolds. The integral Bianchi identity gives an obstruction and fixes the necessary source class. **Audit correction:** [W17-SINGULARITY.md](W17-SINGULARITY.md) proves compact spin equivariant four-cycle representatives and integral lifts on crepant resolutions. These necessarily meet singularities in the orbifold. The physical fivebrane sector and the monopole solution are not proved; no transport-free physical theorem is claimed.

**Scope of Corollary 4.** The [endpoint note](W17-ENDPOINTS.md) addresses the frame equivalence used in §3 and reports spreading for selected configurations. The [Paper II audit](W17-II-AUDIT.md) explains the additional boundary and anomaly conditions for fivebranes. Corollary 4 remains unproved.

**Level of rigour.** Theorem 1 is a mathematical obstruction; Proposal 2 is a conditional semiclassical proposal, and Theorems 3 and 5 require the stated Narain identifications and full orbifold duality action for their physical conclusions. The associated lattice calculations are distinct from establishing a full duality or monopole solution. The Cobordism Conjecture is not among them. W17 for general quantum gravity stays open.

## 1. The obstruction is a torsion class

Let $S$ be the space group, $\rho:S\to T$ the gauge embedding ($\theta\mapsto V$, $e_a\mapsto W_a$) and $\Lambda$ the even unimodular gauge lattice. Let $X^\circ$ be $T^6/\mathbb Z_p$ with its fixed points removed. $S$ acts freely on $\mathbb R^6$ minus a discrete set, which is 4-connected. Hence $\pi_1(X^\circ)=S$ and $H^k(X^\circ;\mathbb Z)=H^k(BS;\mathbb Z)$ for $k\le4$. Since $S^{ab}$ is finite, the Bockstein $\beta:\mathrm{Hom}(S,\mathbb R/\mathbb Z)\to H^2(X^\circ;\mathbb Z)$ is injective.

A four-dimensional magnetic charge $m\in\Lambda$ gives a bundle $P_m$ on $S^2\times X^\circ$. Take the flat bundle of $\rho$ and clutch along the equator with $\exp(2\pi i\varphi m)$. This closes because $m\in\Lambda$, and it commutes with every holonomy. Define the character
$$\chi_m(g)=m\cdot\rho(g)\bmod 1 .$$

**Theorem 1.** Let $a$ be the degree-four class of the gauge bundle (the sum over both $E_8$ factors; for $\mathrm{Spin}(32)/\mathbb Z_2$ localize at the odd prime $p$). Then
$$a(P_m)-a(P_0)=[S^2]\cup\beta(\chi_m),$$
and this vanishes if and only if $m\in\Gamma^\vee$, the Dirac lattice of the orbifold.

*Proof.* On the maximal torus, $a$ restricts to $\tfrac12(x,x)$. The torus bundle has $c=m[S^2]+\beta(\rho)$. The square of $[S^2]$ is zero, so the difference is the cross term $[S^2]\cup(m,\beta\rho)=[S^2]\cup\beta(\chi_m)$. By Künneth and injectivity of $\beta$ it vanishes iff $\chi_m=0$, i.e. iff $m\cdot V,m\cdot W_a\in\mathbb Z$. With $m\in\Lambda$ this says $m\in(\Lambda+\mathbb ZV+\sum\mathbb ZW_a)^\vee=\Gamma^\vee$. ∎

So the Dirac condition and the integral Bianchi identity are the same condition here.

## 2. The proposed confined monopole

See the [inflow and endpoint audit](W17-INFLOW.md) for the smooth fivebrane tests, conditional fixed-point obstruction and proof that a smooth cap preserving the product and the specified linking bundle is impossible. The field-theory pair calculation there requires a core regulator.

**Inputs.**
1. The integral Bianchi identity including torsion, $a+[\mathrm{NS5}]=\lambda(TX)$ ([Witten, hep-th/9907041, (2.11)](https://arxiv.org/abs/hep-th/9907041), extended by fivebrane sources). It is used only on the smooth space $S^2\times X^\circ$.
2. The heterotic fivebrane exists, with the standard tension.
3. Large magnetically charged black holes carry any charge allowed by the bundle.
4. For Theorem 3, T-duality of the Narain compactification with the required full orbifold action.
5. **Unproved physical input:** the compact equivariant source must be an admissible NS5 sector with all localized and worldvolume anomalies canceled, a magnetic endpoint, and finite total tension. The relative integral Bianchi equality establishes none of these dynamical facts by itself.

**Proposal 2 (conditional semiclassical mechanism).** Take $m\in\Lambda$ at weak coupling and large volume.

- *Without a tube.* If $m\notin\Gamma^\vee$, no configuration with bundle $P_m$ over all of $S^2$ satisfies the Bianchi identity without fivebrane charge.
- *With a tube.* If input 5 holds, the required source class is represented by (radial ray) × $\Sigma_m$, where $\Sigma_m$ is a compact equivariant four-cycle Poincaré dual to $-\beta(\chi_m)$ on the full orbifold. Such a geometric representative exists by [W17-SINGULARITY.md](W17-SINGULARITY.md); there is no compact representative in the smooth locus for a nontrivial class.
- *Bare volume term.* For $p=3$ and $\chi_m$ supported on one Wilson plane with trivial $\theta$-component, $\Sigma_m=\pm(D_{f_1}-D_{f_0})$ and
$$\frac{T_{\rm bare}}{M_{\rm Pl}^2}\le\frac{(2\pi)^2\alpha'}{\mathcal A}=\frac1{\mathrm{Im}\,T}.$$
Here $D_f=\{z_1=f\}$ is the divisor through a fixed point of the plane, $\mathcal A$ is the area of the plane and $T$ its complexified Kähler modulus.
- *Phase.* The required Aharonov–Bohm phase for a string in sector $g$ is $\chi_m(g)$. This equals $m\cdot q$ mod 1 for every charge $q$ in that sector, so the tube cancels the visible Dirac string exactly.

*Conditional argument.* Outside a horizon, take the magnetic black hole with $F=\tfrac12m\,\mathrm{vol}_{S^2}$ and flat gauge field on the internal space. It is constant over the internal space, commutes with the holonomies and has $F\wedge F=0$. The mixed integral obstruction is the class of Theorem 1, which input 1 requires a compensating source to cancel. Other equations and source admissibility are independent. Away from a disc $D\subset S^2$ the class restricts to zero, which removes this cohomological obstruction there. It does not imply that $H=0$ or that the black-hole solution is unchanged. Torsion has zero real image, but absence of all long-range fields and finite total energy must be checked. The proposed brane passes through the horizon, whose consistency as an endpoint must be established. Adding elements of $\Gamma^\vee$ keeps the class. Adding them along Abelian directions makes the hole arbitrarily large without increasing the non-Abelian flux, whose W-boson instabilities would otherwise discharge part of it. Any such discharge is by elements of $\Gamma^\vee$ and preserves the class. Finally, $1/\mathrm{Im}\,T\ll1$ makes the leading bare volume contribution small, not necessarily the full backreaction.

For the cycle: $\mathcal O(f_1-f_0)$ on the plane is flat, and its divisor is the 3-torsion point $\tfrac13(e_1-e_2)$, which has holonomy $\tfrac13$ on both cycles. This is the shape of a $\mathbb Z_3$ Wilson character. Each $D_f$ has volume $V_4/3$. With $2\kappa_{10}^2T_5=(2\pi)^2\alpha'$ and internal volume $\mathcal AV_4/3$, each brane contributes $1/(2\,\mathrm{Im}\,T)$. All nine characters of the plane, with $\theta$-component included, are $\sum n_iD_{f_i}$ with $\sum n_i=0$ modulo $3(D_{f_i}-D_{f_j})$. Their minimal brane numbers $\sum|n_i|$ are 0 (once), 2 (six) and 4 (twice). ∎

*What the tube is.* Reece–Rudelius ([2603.04494, §4.7](https://arxiv.org/abs/2603.04494)) suggested a dynamical Gukov–Witten vortex of unknown tension. Here a wrapped fivebrane is a candidate with a computable leading geometric volume contribution. The explicit signed one-plane representative is a brane–antibrane pair in the cover, not necessarily BPS. A possible gauge-instanton replacement would require a separate existence argument. In [Polchinski's classification](https://arxiv.org/abs/hep-th/0510033) the desired character has the quasi-Aharonov–Bohm form; this does not by itself establish the physical spectrum of probes. If the physical monopoles exist, it may break by nucleating a confined monopole pair, as [2502.14951](https://arxiv.org/abs/2502.14951) also found.

## 3. The second lattice comes from T-duality

Proposal 2 concerns $m\in\Lambda$. The complementary lattice $\Lambda'$ of W17-MAGNETIC §3 was an auxiliary vacuum there. The proposed Narain interpretation is a different frame of the same parent toroidal theory; this must be checked for the full orbifold.

**Theorem 3.** Choose Wilson-line representatives as integer combinations of a basis $U_i$ of $M/\Lambda$ with $pU_i\cdot U_j\in2\mathbb Z$. (Always possible: replace $U_i$ by $(1+p)U_i$.) Let $I'\subset\Gamma_N$ be the vectors with zero gauge and zero internal momentum. Then $I'$ is primitive, isotropic, of rank 6 and invariant under the twist. Its gauge lattice $\Lambda'=I'^\perp/I'$ is even unimodular, and
$$\Lambda+\Lambda'=M,\qquad\Lambda\cap\Lambda'=L .$$

*Proof.* $I'$ is $\Gamma_N$ intersected with an isotropic subspace, so it is primitive, and the twist preserves that subspace. $I'^\perp$ consists of the vectors with zero internal momentum. Projection to the gauge directions has kernel $I'$ and preserves the norm, since $2k\cdot w=0$. So $\Lambda'$ is even unimodular. Zero momentum requires $p_0\cdot W_a=-\tfrac12W_a\cdot(w\cdot W)$ mod 1. With the stated representatives the right side is a character of $M/\Lambda$, so a solution $p_0\in\Lambda$ exists for every winding. Hence $\Lambda'$ maps onto $M/\Lambda$ and $\Lambda+\Lambda'=M$. Dualize for the intersection. ∎

If the full orbifold action, shifts, Wilson lines, and projection match, the same worldsheet theory is a $\mathbb Z_p$ orbifold with gauge lattice $\Lambda'$, the same shift $V$, dual torus and dual Wilson lines. Conditional on Proposal 2 and the frame matching, the mechanism applies to every $m\in\Lambda'$.

**Corollary 4.** Given all the inputs of §2, including unproved input 5 and the full orbifold frame equivalence, the confined-monopole lattice satisfies $M_{\rm con}\supseteq\Lambda+\Lambda'=M$, so
$$M_{\rm con}^\vee\subseteq M^\vee=L\subseteq\Gamma_{\rm ext}.$$
The last inclusion is the electric theorem of W17-ABELIAN §2 under the HRR extremality criterion. If the lattice WGC fails at $q$, then $q\notin L$. Some $m\in M$ then has $m\cdot q\notin\mathbb Z$, and that $m$ is a confined fractional monopole. This is W17 for these orbifolds.

The charge class is discrete when an object exists, but this does not prove the existence of that object throughout moduli space. The identification $M_{\rm con}\supseteq M$ is therefore conditional; PR #12 had assumed it. The cohomological mechanism supplies necessary charge data and compact geometric sources, not the missing dynamical existence theorem.

## 4. A sharper statement at each modulus

At large area the $\Lambda'$ tubes are heavy. Their leading-order tension is $|T|^2\cdot3/\mathrm{Im}\,T$ in Planck units, and strings with $T_{\rm tube}\ge2\pi M_{\rm Pl}^2$ are not asymptotically conical. It is therefore worth having a version that uses only one frame.

**Conditional best-frame theorem 5 ($p=3$, assuming the indicated full Fricke duality action at factorized moduli $T_1,T_2,T_3$).** At every such point there is a duality frame with even unimodular gauge lattice $\Lambda_*$, $L\subseteq\Lambda_*\subseteq M$, such that every nonzero site of $\Lambda_*+\mathbb ZV$ satisfies the HRR bound. With $r$ Wilson-line planes the untwisted sites obey
$$\frac{\alpha'm^2}4\le\frac{P^2}2-1+\frac r3 .$$
This is strict for $r\le2$. In each Wilson plane the frame has $\mathrm{Im}\,T_*\ge1/(2\sqrt3)$.

*Proof.* Use Eisenstein coordinates on a Wilson plane. Then $p_L=c(x-Ty)/\sqrt{2\,\mathrm{Im}T}$ with $c^2=2/\sqrt3$, and the sublattice neutral under the gauge group is $x\in\mathbb Z[\omega]$, $y\in\sqrt{-3}\,\mathbb Z[\omega]$. The group $\Gamma_0(3)$ acts on the discriminant by $\pm1$ and preserves $\Lambda$. The Fricke map $T\mapsto-1/(3T)$ exchanges $\Lambda$ and $\Lambda'$. The fundamental domain of $\Gamma_0(3)^+$ is $|T|\ge1/\sqrt3$, $|\mathrm{Re}\,T|\le\frac12$, which gives the bound on $\mathrm{Im}\,T_*$. A charged class in this frame has $|x|^2=\frac13$, $y=0$, so $p_L^2=p_R^2=1/(3\sqrt3\,\mathrm{Im}\,T_*)\le\frac23$ per plane. Take $N_L=0$ and $N_R=P^2/2-1\ge0$. A nonzero internal momentum has a free orbit under the twist, so the projection can always be satisfied. Twisted cosets are covered by W17-MAGNETIC §2. ∎

If the proposed physical source and full frame equivalence hold, a single frame suffices: its tubes generate at least $(\Lambda_*+\mathbb ZV)^\vee$, whose dual $\Lambda_*+\mathbb ZV$ is superextremal. Under those hypotheses this repairs the small-radius failure found in W17-MAGNETIC §1. There $\Gamma_0\not\subseteq\Gamma_{\rm ext}$ for $t<1/9$ because the wrong frame was used. In the frame with $T_*=-1/(3T)$ the inclusion holds.

## 5. W24

All four frames (one binary choice for each Wilson plane) are $E_8\times E_8$.

| Quantity | Value |
| --- | ---: |
| $\Lambda/\Gamma^\vee$, realized by characters $\chi_m$ | $(\mathbb Z/3)^3$ |
| $[M:\Gamma^\vee]$, candidate classes from both frames | 243 |
| $[\Gamma:E]$, uniform lattice of W17-MAGNETIC | 81 |
| $[\Gamma:\Lambda_*+\mathbb ZV]$, best frame at a given factorized modulus | 9 |
| Upper bound on $\alpha'm^2/4-P^2/2$, untwisted sites of $\Lambda_*$ | $-1/3$ |

The rank-15 version, after the anomalous $U(1)$ becomes massive, is in [W24-RANK-REDUCTION.md](W24-RANK-REDUCTION.md).

## 6. Limits

- **Tension.** The computed bound is on the leading bare wrapped volume term at large volume, not on the total dynamical tension. No positive lower bound is proved. The semiclassical value scales as $1/g_s^2$ in string units. At $\mathrm{Im}\,T_*\sim1/(2\sqrt3)$ the bound is an extrapolation.
- **Extremality.** HRR's criterion is argued, not proved, in the source. It is inherited here.
- **Theorem 5** covers factorized moduli. The full $\mathbb Z_3$ moduli space also mixes the planes, and an analogous reduction bound for $SU(3,3)$ is open. Corollary 4 is conditional on existence and transport through the relevant moduli.
- **Composite point groups** are not covered. Theorem 1 needs isolated fixed points, and some $\mathbb Z_N$ and all $\mathbb Z_N\times\mathbb Z_M$ cases have fixed planes.
- **General W17**, outside this class of vacua, remains a proposal.
- **Priority.** Branes on torsion cycles as Aharonov–Bohm strings are standard. See also the extended priority discussion and geometric completion in [W17-SINGULARITY.md](W17-SINGULARITY.md). A targeted search found no earlier use of the heterotic Bianchi identity to derive the confined monopoles of [2502.14951](https://arxiv.org/abs/2502.14951) or [2603.04494](https://arxiv.org/abs/2603.04494). The search was not exhaustive.

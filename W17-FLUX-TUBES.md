# W17: confining flux tubes derived from the integral Bianchi identity

Research note, 21 December 2026. AI-generated; internal audit only, no external review. [Exact checks](check_w17_w24_physical.py) · [Electric theorem and two-vacuum reduction](W17-MAGNETIC.md) · [W24 rank reduction](W24-RANK-REDUCTION.md).

**Result.** [W17-MAGNETIC.md](W17-MAGNETIC.md) left one nonperturbative input open: that monopoles of auxiliary vacua can be carried into the target through finite-tension interfaces. This note removes that input for conventional heterotic $T^6/\mathbb Z_3$ and $T^6/\mathbb Z_7$ orbifolds. No interface is used. The confined monopole is built directly in the target vacuum, and its flux tube is a heterotic fivebrane on a torsion four-cycle. The integral Bianchi identity forces the tube to exist and fixes its charge.

**Level of rigour.** Theorems 1, 3 and 5 are mathematical statements. Theorem 2 is a semiclassical construction in heterotic effective theory. Its inputs, listed in §2, are standard, but they are physics inputs. The Cobordism Conjecture is not among them. W17 for general quantum gravity stays open.

## 1. The obstruction is a torsion class

Let $S$ be the space group, $\rho:S\to T$ the gauge embedding ($\theta\mapsto V$, $e_a\mapsto W_a$) and $\Lambda$ the even unimodular gauge lattice. Let $X^\circ$ be $T^6/\mathbb Z_p$ with its fixed points removed. $S$ acts freely on $\mathbb R^6$ minus a discrete set, which is 4-connected. Hence $\pi_1(X^\circ)=S$ and $H^k(X^\circ;\mathbb Z)=H^k(BS;\mathbb Z)$ for $k\le4$. Since $S^{ab}$ is finite, the Bockstein $\beta:\mathrm{Hom}(S,\mathbb R/\mathbb Z)\to H^2(X^\circ;\mathbb Z)$ is injective.

A four-dimensional magnetic charge $m\in\Lambda$ gives a bundle $P_m$ on $S^2\times X^\circ$. Take the flat bundle of $\rho$ and clutch along the equator with $\exp(2\pi i\varphi m)$. This closes because $m\in\Lambda$, and it commutes with every holonomy. Define the character
$$\chi_m(g)=m\cdot\rho(g)\bmod 1 .$$

**Theorem 1.** Let $a$ be the degree-four class of the gauge bundle (the sum over both $E_8$ factors; for $\mathrm{Spin}(32)/\mathbb Z_2$ localize at the odd prime $p$). Then
$$a(P_m)-a(P_0)=[S^2]\cup\beta(\chi_m),$$
and this vanishes if and only if $m\in\Gamma^\vee$, the Dirac lattice of the orbifold.

*Proof.* On the maximal torus, $a$ restricts to $\tfrac12(x,x)$. The torus bundle has $c=m[S^2]+\beta(\rho)$. The square of $[S^2]$ is zero, so the difference is the cross term $[S^2]\cup(m,\beta\rho)=[S^2]\cup\beta(\chi_m)$. By Künneth and injectivity of $\beta$ it vanishes iff $\chi_m=0$, i.e. iff $m\cdot V,m\cdot W_a\in\mathbb Z$. With $m\in\Lambda$ this says $m\in(\Lambda+\mathbb ZV+\sum\mathbb ZW_a)^\vee=\Gamma^\vee$. ∎

So the Dirac condition and the integral Bianchi identity are the same condition here.

## 2. The confined monopole

**Inputs.**
1. The integral Bianchi identity including torsion, $a+[\mathrm{NS5}]=\lambda(TX)$ ([Witten, hep-th/9907041, (2.11)](https://arxiv.org/abs/hep-th/9907041), extended by fivebrane sources). It is used only on the smooth space $S^2\times X^\circ$.
2. The heterotic fivebrane exists, with the standard tension.
3. Large magnetically charged black holes carry any charge allowed by the bundle.
4. For Theorem 3, T-duality of the Narain compactification.

**Theorem 2 (semiclassical).** Take $m\in\Lambda$ at weak coupling and large volume.

- *Without a tube.* If $m\notin\Gamma^\vee$, no configuration with bundle $P_m$ over all of $S^2$ satisfies the Bianchi identity without fivebrane charge.
- *With a tube.* The configuration exists once a fivebrane is added on (radial ray) × $\Sigma_m$, where $\Sigma_m$ is a four-cycle Poincaré dual to $-\beta(\chi_m)$. In four dimensions this is a string ending on the monopole.
- *Finite tension.* For $p=3$ and $\chi_m$ supported on one Wilson plane with trivial $\theta$-component, $\Sigma_m=\pm(D_{f_1}-D_{f_0})$ and
$$\frac{T_{\rm tube}}{M_{\rm Pl}^2}\le\frac{(2\pi)^2\alpha'}{\mathcal A}=\frac1{\mathrm{Im}\,T}.$$
Here $D_f=\{z_1=f\}$ is the divisor through a fixed point of the plane, $\mathcal A$ is the area of the plane and $T$ its complexified Kähler modulus.
- *Phase.* A string in sector $g$ carried around the tube acquires $\chi_m(g)$. This equals $m\cdot q$ mod 1 for every charge $q$ in that sector, so the tube cancels the visible Dirac string exactly.

*Derivation.* Outside a horizon, take the magnetic black hole with $F=\tfrac12m\,\mathrm{vol}_{S^2}$ and flat gauge field on the internal space. It is constant over the internal space, commutes with the holonomies and has $F\wedge F=0$. The only failure is the class of Theorem 1, which input 1 forces fivebranes to cancel. Away from a disc $D\subset S^2$ the class restricts to zero, so $H=0$ there and the black-hole solution is unchanged. The net fivebrane charge in the noncompact transverse directions is torsion, so there is no long-range $H$ and the energy per unit length is finite. The brane passes through the horizon, so no rule for an endpoint is needed. Adding elements of $\Gamma^\vee$ keeps the class. Adding them along Abelian directions makes the hole arbitrarily large without increasing the non-Abelian flux, whose W-boson instabilities would otherwise discharge part of it. Any such discharge is by elements of $\Gamma^\vee$ and preserves the class. Finally, $1/\mathrm{Im}\,T\ll1$ makes the tube's backreaction small.

For the cycle: $\mathcal O(f_1-f_0)$ on the plane is flat, and its divisor is the 3-torsion point $\tfrac13(e_1-e_2)$, which has holonomy $\tfrac13$ on both cycles. This is the shape of a $\mathbb Z_3$ Wilson character. Each $D_f$ has volume $V_4/3$. With $2\kappa_{10}^2T_5=(2\pi)^2\alpha'$ and internal volume $\mathcal AV_4/3$, each brane contributes $1/(2\,\mathrm{Im}\,T)$. All nine characters of the plane, with $\theta$-component included, are $\sum n_iD_{f_i}$ with $\sum n_i=0$ modulo $3(D_{f_i}-D_{f_j})$. Their minimal brane numbers $\sum|n_i|$ are 0 (once), 2 (six) and 4 (twice). ∎

*What the tube is.* Reece–Rudelius ([2603.04494, §4.7](https://arxiv.org/abs/2603.04494)) suggested a dynamical Gukov–Witten vortex of unknown tension. Here it is a wrapped fivebrane with a computable upper bound. It is a brane–antibrane pair in the cover and is not BPS. A gauge instanton in the same class can replace the brane, which can only lower the minimal tension. In [Polchinski's classification](https://arxiv.org/abs/hep-th/0510033) it is quasi-Aharonov–Bohm, because only charged states see it. It can therefore break by nucleating a confined monopole pair, as [2502.14951](https://arxiv.org/abs/2502.14951) also found.

## 3. The second lattice comes from T-duality

Theorem 2 covers $m\in\Lambda$. The complementary lattice $\Lambda'$ of W17-MAGNETIC §3 was an auxiliary vacuum there. It is in fact the **same** vacuum in another duality frame.

**Theorem 3.** Choose Wilson-line representatives as integer combinations of a basis $U_i$ of $M/\Lambda$ with $pU_i\cdot U_j\in2\mathbb Z$. (Always possible: replace $U_i$ by $(1+p)U_i$.) Let $I'\subset\Gamma_N$ be the vectors with zero gauge and zero internal momentum. Then $I'$ is primitive, isotropic, of rank 6 and invariant under the twist. Its gauge lattice $\Lambda'=I'^\perp/I'$ is even unimodular, and
$$\Lambda+\Lambda'=M,\qquad\Lambda\cap\Lambda'=L .$$

*Proof.* $I'$ is $\Gamma_N$ intersected with an isotropic subspace, so it is primitive, and the twist preserves that subspace. $I'^\perp$ consists of the vectors with zero internal momentum. Projection to the gauge directions has kernel $I'$ and preserves the norm, since $2k\cdot w=0$. So $\Lambda'$ is even unimodular. Zero momentum requires $p_0\cdot W_a=-\tfrac12W_a\cdot(w\cdot W)$ mod 1. With the stated representatives the right side is a character of $M/\Lambda$, so a solution $p_0\in\Lambda$ exists for every winding. Hence $\Lambda'$ maps onto $M/\Lambda$ and $\Lambda+\Lambda'=M$. Dualize for the intersection. ∎

The same worldsheet theory is therefore a $\mathbb Z_p$ orbifold with gauge lattice $\Lambda'$, the same shift $V$, dual torus and dual Wilson lines. Theorem 2 applies in that frame to every $m\in\Lambda'$.

**Corollary 4.** Given the inputs of §2, the confined-monopole lattice satisfies $M_{\rm con}\supseteq\Lambda+\Lambda'=M$, so
$$M_{\rm con}^\vee\subseteq M^\vee=L\subseteq\Gamma_{\rm ext}.$$
The last inclusion is the electric theorem of W17-ABELIAN §2 under the HRR extremality criterion. If the lattice WGC fails at $q$, then $q\notin L$. Some $m\in M$ then has $m\cdot q\notin\mathbb Z$, and that $m$ is a confined fractional monopole. This is W17 for these orbifolds.

The class of $m$ in $M/\Gamma^\vee$ is measured by phases at arbitrary distance from the tube. It cannot change when moduli vary slowly, so it extends from the controlled corner of each frame to all moduli. Masses and tensions do change. The identification $M_{\rm con}\supseteq M$ of the first W17 note is thus recovered, now with a mechanism. PR #12 had assumed it.

## 4. A sharper statement at each modulus

At large area the $\Lambda'$ tubes are heavy. Their leading-order tension is $|T|^2\cdot3/\mathrm{Im}\,T$ in Planck units, and strings with $T_{\rm tube}\ge2\pi M_{\rm Pl}^2$ are not asymptotically conical. It is therefore worth having a version that uses only one frame.

**Theorem 5 ($p=3$, factorized moduli $T_1,T_2,T_3$).** At every such point there is a duality frame with even unimodular gauge lattice $\Lambda_*$, $L\subseteq\Lambda_*\subseteq M$, such that every nonzero site of $\Lambda_*+\mathbb ZV$ satisfies the HRR bound. With $r$ Wilson-line planes the untwisted sites obey
$$\frac{\alpha'm^2}4\le\frac{P^2}2-1+\frac r3 .$$
This is strict for $r\le2$. In each Wilson plane the frame has $\mathrm{Im}\,T_*\ge1/(2\sqrt3)$.

*Proof.* Use Eisenstein coordinates on a Wilson plane. Then $p_L=c(x-Ty)/\sqrt{2\,\mathrm{Im}T}$ with $c^2=2/\sqrt3$, and the sublattice neutral under the gauge group is $x\in\mathbb Z[\omega]$, $y\in\sqrt{-3}\,\mathbb Z[\omega]$. The group $\Gamma_0(3)$ acts on the discriminant by $\pm1$ and preserves $\Lambda$. The Fricke map $T\mapsto-1/(3T)$ exchanges $\Lambda$ and $\Lambda'$. The fundamental domain of $\Gamma_0(3)^+$ is $|T|\ge1/\sqrt3$, $|\mathrm{Re}\,T|\le\frac12$, which gives the bound on $\mathrm{Im}\,T_*$. A charged class in this frame has $|x|^2=\frac13$, $y=0$, so $p_L^2=p_R^2=1/(3\sqrt3\,\mathrm{Im}\,T_*)\le\frac23$ per plane. Take $N_L=0$ and $N_R=P^2/2-1\ge0$. A nonzero internal momentum has a free orbit under the twist, so the projection can always be satisfied. Twisted cosets are covered by W17-MAGNETIC §2. ∎

So a single frame already gives W17: its tubes generate at least $(\Lambda_*+\mathbb ZV)^\vee$, whose dual $\Lambda_*+\mathbb ZV$ is superextremal. This also repairs the small-radius failure found in W17-MAGNETIC §1. There $\Gamma_0\not\subseteq\Gamma_{\rm ext}$ for $t<1/9$ because the wrong frame was used. In the frame with $T_*=-1/(3T)$ the inclusion holds.

## 5. W24

All four frames (one binary choice for each Wilson plane) are $E_8\times E_8$.

| Quantity | Value |
| --- | ---: |
| $\Lambda/\Gamma^\vee$, realized by characters $\chi_m$ | $(\mathbb Z/3)^3$ |
| $[M:\Gamma^\vee]$, classes realized by both frames | 243 |
| $[\Gamma:E]$, uniform lattice of W17-MAGNETIC | 81 |
| $[\Gamma:\Lambda_*+\mathbb ZV]$, best frame at a given factorized modulus | 9 |
| Upper bound on $\alpha'm^2/4-P^2/2$, untwisted sites of $\Lambda_*$ | $-1/3$ |

The rank-15 version, after the anomalous $U(1)$ becomes massive, is in [W24-RANK-REDUCTION.md](W24-RANK-REDUCTION.md).

## 6. Limits

- **Tension.** The upper bound is leading order at large volume. No positive lower bound is proved. The semiclassical value scales as $1/g_s^2$ in string units. At $\mathrm{Im}\,T_*\sim1/(2\sqrt3)$ the bound is an extrapolation.
- **Extremality.** HRR's criterion is argued, not proved, in the source. It is inherited here.
- **Theorem 5** covers factorized moduli. The full $\mathbb Z_3$ moduli space also mixes the planes, and an analogous reduction bound for $SU(3,3)$ is open. Corollary 4 does not need it.
- **Composite point groups** are not covered. Theorem 1 needs isolated fixed points, and some $\mathbb Z_N$ and all $\mathbb Z_N\times\mathbb Z_M$ cases have fixed planes.
- **General W17**, outside this class of vacua, remains a proposal.
- **Priority.** Branes on torsion cycles as Aharonov–Bohm strings are standard. A targeted search found no earlier use of the heterotic Bianchi identity to derive the confined monopoles of [2502.14951](https://arxiv.org/abs/2502.14951) or [2603.04494](https://arxiv.org/abs/2603.04494). The search was not exhaustive.

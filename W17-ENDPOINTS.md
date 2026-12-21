# W17 — Classical gauge configurations and flux spreading

Research note, 21 December 2026. AI-generated; internal audit only, no external review. [Exact checks](check_w17_endpoints.py) · [Lattice code](w17_tube_lattice.c) and [output](w17-tube-output.txt) · Responds to [W17-INFLOW.md](W17-INFLOW.md) · Builds on [W17-FLUX-TUBES.md](W17-FLUX-TUBES.md).

**Results, at the orbifold point.**

1. *Classical fields.* Every $m\in\Lambda$ admits smooth trial fields matching a monopole exterior with a compensating tube, for commuting gauge shifts. This construction does not produce a dynamical endpoint or impose all heterotic field equations.
2. *The cap test is not an existence test.* It also rejects ordinary unconfined Dirac monopoles.
3. *No tension floor.* In this sector the infimum of the tube tension is zero: the flux can spread.
4. *No classical trap found.* For the 12 one-plane classes of W24, which generate all 27, a fivebrane-like tube spreads without a barrier in a lattice computation.
5. *Duality.* The second Narain frame is the same orbifold conformal field theory.

Item 4 is numerical and classical. It counts **against** long-lived confining tubes in the classical large-volume regime at the orbifold point. It does not disprove W17. **Update:** [W17-STABILITY.md](W17-STABILITY.md) covers the two-plane classes and tests the long-lived tube proposal. The open question is now whether anything traps the tube at string size or away from this regime.

## 1. Smooth cores and tubes

**Theorem 1.** Let $P_0\to X$ be the orbifold gauge bundle of the vacuum with flat connection $A_0$, for any symmetric toroidal orbifold with commuting shifts. Let $m\in\Lambda$ and let $\mathcal T\subset\mathbb R^3$ be a neighbourhood of a ray from the origin. There is a smooth equivariant connection on the pullback of $P_0$ to $\mathbb R^3\times X$ that is gauge equivalent, outside $\mathcal T$ and a core, to the Dirac monopole of charge $m$ tensored with the vacuum. It satisfies $\mathrm{tr}F\wedge F=0$ pointwise in each $E_8$ factor, and its energy per unit length along the tube is finite.

*Proof.* Let $\mathbf a$ be a smooth one-form on $\mathbb R^3$ equal to the Dirac potential with string along the ray, outside $\mathcal T$ and the core. Set $A=A_0+m\,\mathbf a$. The added term is constant on $X$ and lies in the Cartan subalgebra, so it commutes with the holonomies and is equivariant. Since $e^{2\pi im}=1$ in the gauge group, the potential outside is the usual Dirac monopole. Finally $F=m\,d\mathbf a$, and $d\mathbf a\wedge d\mathbf a$ is a four-form on $\mathbb R^3$. ∎

The bundle is pulled back from $X$, so $a_1,a_2$ keep their vacuum values. The Bianchi identity holds in each wall separately, with $H=0$ and no source. The tensor class $(a_1-a_2)/2$ is that of the vacuum. The nonzero fixed-point residues of W17-INFLOW §4 constrain a fivebrane moving *off* the walls. They are not a condition on this configuration.

This does not contradict the cap obstruction of W17-INFLOW §5. That theorem fills the tube's puncture with the bundle $P_m$, whereas here the tube itself carries the compensating class.

**Proposition 2 (the cap test proves too much).** For W24, the charges $m\in\Gamma^\vee$ realize 27 pairs of block characters $(\chi^{(1)},-\chi^{(1)})$, of which 26 are nonzero. For these the individual classes $a_i(P_m)-a_i(P_0)=\pm[S^2]\cup\beta\chi^{(1)}$ do not vanish. So $P_m$ has no smooth product cap, although $m$ satisfies Dirac quantization and carries no tube.

The same test would therefore remove unconfined monopoles required by completeness. Its failure shows that a core must change the internal geometry or bundle. It says nothing specific to confinement.

## 2. The tension has no floor

**Theorem 3.** In the sector of Theorem 1 the tension has infimum zero. A tube of cross-section $S$ with uniform flux has
$$E(S)=\frac{4\pi^2}{g^2}\,\frac{m^2V_X}{2S}.$$

*Proof.* The flux is $2\pi m/S$, so $E=\frac1{2g^2}(2\pi)^2\frac{m^2}{S}V_X$, which tends to zero. ∎

In this normalization a unit instanton costs $4\pi^2/g^2$. For a one-plane $\mathbb Z_3$ class and a root $m=\alpha$, the fivebrane pair of W17-FLUX-TUBES §2 costs $T_{\rm pair}=\frac{8\pi^2}{g^2}\frac{V_4}3$, so $E(S)/T_{\rm pair}=\mathcal A/2S$. Spread flux is cheaper than the brane pair once $S>\mathcal A/2$.

So a positive lower bound cannot be proved at the orbifold point by topology. This is the quasi-Aharonov–Bohm situation of [Polchinski](https://arxiv.org/abs/hep-th/0510033), where such a string may turn into ordinary flux and spread. A confining tube must be a *local* minimum, held in by a barrier.

*Compare W17-INFLOW §5.* Its positive tension belongs to the crepant resolution. There the internal flux makes the relevant photons massive, so flux cannot spread. It also holds the string source fixed externally. At the orbifold point those photons are massless and that argument does not apply.

## 3. Reduction to four dimensions

Every one of the 26 nonzero classes of $\Lambda/\Gamma^\vee$ contains a root. Twelve have a nontrivial Wilson character on exactly one plane, and they generate the whole group. Take such a class and a root $\alpha$ in it. Fields in $SU(2)_\alpha$, constant along the other two planes, see only the $\alpha$-component of the vacuum holonomy. They form a consistent truncation to
$$SU(2)\ \text{Yang–Mills on}\ \mathbb R^2\times(T^2/\mathbb Z_3),$$
with local phases $0,\frac13,\frac23$ at the three fixed points. The brane pair becomes an instanton at one fixed point and an anti-instanton at another. An unstable direction in this truncation is an unstable direction of the full problem.

## 4. Lattice computation

The internal plane is a triangular lattice with exact $\mathbb Z_3$ symmetry, imposed throughout because only equivariant fluctuations are physical. Links outside a disc of radius $r_0$ are frozen to the vacuum with one unit of coroot winding. Energies are in units where the pair has $E=2$.

**Artefact control.** The Wilson action makes small instantons shrink and fall through the lattice, which changes the class and gives a false $E=0$. That happened in our first runs, and those are discarded. We use the [over-improved action](https://arxiv.org/abs/hep-lat/9309009), whose bias has the opposite sign, to form the pair. The release is then done with the unbiased action ($\varepsilon=0$) and with the Wilson action ($\varepsilon=1$), whose bias is towards *shrinking*. Discs with $r_0\le3.2$ at $N=12$ still lose the instantons and are not used.

Lowest energy found in a disc ($N=12$, $\mathcal A=124.7$, over-improved):

| $r_0$ | $E_{\min}$ | $\mathcal A/S$ | rms radius |
| ---: | ---: | ---: | ---: |
| 4.0 | 2.094 | 2.48 | 2.05 |
| 5.0 | 1.469 | 1.59 | 3.64 |
| 6.0 | 1.063 | 1.10 | 4.27 |
| 7.5 | 0.699 | 0.71 | 5.31 |

At $r_0=4$ the minimum is a compact instanton pair with a sharp core. Beyond that it is spread flux. Releasing the compact pair into a disc of radius 10.5, where uniform flux gives 0.36:

| Sweeps | $E$, $\varepsilon=0$ | rms | $E$, $\varepsilon=1$ | rms |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 2.016 | 2.11 | 1.939 | 2.17 |
| 10 | 1.796 | 2.04 | 1.722 | 2.11 |
| 30 | 1.638 | 2.28 | 1.565 | 2.39 |
| 75 | 1.052 | 3.36 | 0.837 | 3.94 |
| 150 | 0.411 | 6.41 | 0.368 | 7.11 |
| final | 0.363 | 7.40 | 0.357 | 7.48 |

The energy falls at every recorded step and ends at the uniform-flux value. No intermediate metastable tube appears, even with the action biased against spreading. A finer lattice ($N=18$, same physical geometry, disc radius 16.5) agrees. There the pair has $E=2.02$ and rms radius 2.63 in lattice units at $\varepsilon=0$. Its energy is 1.8890 at sweep 30, 1.8182 at sweep 75, 1.6085 at sweep 150, 1.1784 at sweep 225, 0.6847 at sweep 300, and 0.3479 (rms 10.52) at sweep 450, still falling towards the uniform value 0.33 when the run was stopped.

**What this does not cover.** The initial core is about two lattice spacings wide, so the computation starts from a small instanton pair, not a zero-size one. It does not test a trap at $s\sim\sqrt{\alpha'}$, where the tensor branch and string corrections enter. It omits gravity, the dilaton and quantum corrections. Other classes were not simulated: Theorem 3 applies to them, but a barrier for a bound composite is not excluded.

## 5. The duality frame

**Theorem 4.** The orbifold of W17-FLUX-TUBES §3 in the frame $\Lambda'$, with the same shift $V$, is the same conformal field theory as in the frame $\Lambda$.

*Proof.* Both are orbifolds of one Narain theory by a lift of the same lattice automorphism $g$ of $\Gamma_N$, which has odd order. Two lifts differ by a character $\xi\in\mathrm{Hom}(\Gamma_N,U(1))$. Conjugation by torus elements changes $\xi$ by $(1-g)\mathrm{Hom}(\Gamma_N,U(1))$. This image is a connected torus of dimension 12, because $1-g$ is invertible on the internal part. The characters that vanish on the fixed lattice $\Gamma_N^g=L$ form $\mathrm{Hom}(\Gamma_N/L,U(1))$. This is also connected of dimension 12, since $\Gamma_N/L$ is torsion-free, and it contains the image. The two are therefore equal, and a lift is determined up to conjugacy by its phases on $L$. In both frames a state $P\in L$ has zero internal momentum and winding and phase $e^{2\pi iP\cdot V}$, so the lifts are conjugate. The frames differ on the right-movers by a constant rotation in each complex plane, which commutes with the twist and preserves the GSO projection. For a cyclic group of prime order there is no discrete torsion. ∎

This closes the perturbative frame matching. The Fricke map used in Theorem 5 of that note is an instance. It is a statement about the conformal field theory, not about nonperturbative objects.

## 6. Where W17 stands

| Problem listed after W17-INFLOW | Assessment |
| --- | --- |
| Effective C-field torsion shift | Needed only for a bulk fivebrane; bypassed by Theorem 1 |
| Localized fivebrane anomaly | Same |
| Finite-energy endpoints | Exist smoothly (Theorem 1); the cap test does not exclude them |
| Orbifold T-duality | Closed perturbatively (Theorem 4) |
| Black-hole extremality | Still conditional on HRR |
| Composite point groups | Theorem 1 already covers them; stability untested |
| **Metastability of the tube** | **New principal problem. Classical evidence is negative for the tested classes** |

In W24 the anomalous photon is massive, so flux with $m\cdot Y\ne0$ stops spreading at radius $1/m_Y$ and is carried by fundamental strings ([W24-RANK-REDUCTION §1](W24-RANK-REDUCTION.md)). This does not rescue the tubes in general. [Paper II](W17-II-AUDIT.md) identifies $(1,2,0)$ and $(2,1,0)$ as the two exceptions in twist and Wilson coordinates. Both have a Wilson component. Of the 26 nonzero classes, 24 contain a root with $m\cdot Y=0$, and the other two contain longer vectors with $m\cdot Y=0$, because $(Y/2)\cdot m$ takes the value 1 on $\Gamma^\vee$.

Three ways forward:

1. **String-size trap.** Decide whether the tensor branch stabilizes a zero-size pair. The torsion residues of W17-INFLOW §4 become relevant here, since they may stop the brane from leaving the wall.
2. **Near the orbifold.** Small twisted expectation values make photons massive and should give genuine vortices whose tension vanishes at the orbifold point. This is the Higgsing mechanism of [2502.14951, §7](https://arxiv.org/abs/2502.14951), and looks the most promising place for a positive theorem.
3. **Other regimes.** Small radius and strong coupling, where the classical computation has no authority.

No priority is claimed for over-improved cooling, instanton–anti-instanton annihilation or conjugacy of orbifold lifts. No earlier test of this tube's stability was found, but the search was brief.

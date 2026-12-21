# W24: the anomalous U(1), rank 16 to 15, and weak gravity

Research note, 21 December 2026. AI-generated; internal audit only, no external review. [Exact checks](check_w17_w24_physical.py) · [W24 audit](W24-AUDIT.md) · [Flux tubes](W17-FLUX-TUBES.md).

**Result.** The Green–Schwarz mechanism makes one photon of the W24 orbifold massive. It reduces the gauge algebra from $\mathfrak{su}(2)^6\oplus\mathfrak u(1)^{10}$ to $\mathfrak{su}(2)^6\oplus\mathfrak u(1)^9$ and does nothing further at leading order. After the reduction, every nonzero site of the projected lattice $\pi(E)$ still carries a strictly superextremal state, with a uniform margin. The projected electric spectral inequalities hold at rank 15 as well as rank 16 under the stated mass hypotheses. See [W17-SINGULARITY.md](W17-SINGULARITY.md) for a distinct smooth resolution bundle and the still-conditional magnetic interpretation.

Notation: $Y=(1^{16})$, $Y^2=16$, $Q(P)=Y\cdot P$, and $\pi$ is orthogonal projection onto $Y^\perp$. The lattices $L\subset E=L+\mathbb ZV\subset\Gamma$ and $M$ are those of [W17-MAGNETIC.md](W17-MAGNETIC.md).

## 1. The Green–Schwarz coupling

The matter trace is $T=\sum p=18Y$. With $a$ the integral instanton class and $\lambda=p_1/2$, the exact cubic identity of `check_w24.py` factorizes the anomaly polynomial:
$$I_6=\Big(\frac{T\cdot F}{12}\Big)(a-\lambda),\qquad \frac T{12}=3\cdot\frac Y2 .$$
The four-dimensional coupling is therefore $2\pi\int B\wedge\frac{T\cdot F}{12}$, with $F$ normalized to integral periods. It is properly quantized, because $Y/2\in\Gamma^\vee\subset L$. Three checks agree:

- **Instantons.** $e^{-2\pi S}$ carries charge $Q=\frac{T}{12}\cdot Y=24$. A one-instanton of any $SU(2)$ factor has 12 doublet zero modes of $Q=2$, which also gives 24.
- **Strings on monopoles.** Invariance under $\delta B=d\alpha$ requires $N(m)=\frac{T\cdot m}{12}=3\,(\frac Y2\cdot m)$ fundamental strings to end on a monopole of charge $m$.
- **Chirality.** The monopole index is $T\cdot m=12N$ Weyl modes, or 24 Majorana–Weyl modes per string. That is the mismatch required by [Polchinski](https://arxiv.org/abs/hep-th/0510033).

Only the axion in $S$ shifts at the orbifold point, because there is no bulk background flux along $Y$. Polchinski's conclusion that $E_8\times E_8$ strings do not end concerns compactifications **with** such flux, where a second axion shifts and one combination stays massless. The two statements do not conflict.

So the photon of $Y$ is massive, and its magnetic flux is confined by $|N(m)|\in3\mathbb Z_{\ge0}$ fundamental strings.

## 2. No further Higgsing

**Proposition 1.** At leading order and fixed dilaton, the Fayet–Iliopoulos term of W24 induces no charged vacuum expectation value. The rank drops by exactly one.

*Proof.* Every massless matter charge is $Q\in\{0,2\}$, and $\xi_Y$ has the sign of $\mathrm{Tr}\,Q>0$. Hence $V_D\ge\frac12g^2\xi_Y^2$, with equality only if all $Q=2$ fields vanish. At the origin their masses satisfy $m^2=g^2Q\,\xi_Y>0$ and the $Q=0$ fields are flat. ∎

This is where the W24 counterexample matters. The one-sided charge monoid that blocks FI cancellation also blocks the second stage of rank reduction found in typical orbifold models. Moving along neutral flat directions can still break some of the other $\mathfrak u(1)$ factors. That is a choice of vacuum, not a consequence of the FI term, and §3 gives a criterion for it.

## 3. Extremality after rank reduction

A state of momentum $P$ now has charge $q=\pi(P)$. Its $Y$-component adds mass but no long-range charge. For the perturbative comparison assume the HRR extremality bound for $q\perp Y$ is unchanged, $\alpha'm^2/4\le q^2/2$: a hole charged only along $Y^\perp$ does not source the massive photon or its axion, so the rank-16 solution is still a solution.

**Theorem 2 (rank reduction).** Let $B\subset\mathbb R^{16}$ be a rational subspace of broken directions and $\pi_B$ the projection onto $B^\perp$. Let $\mu$ be the covering radius of $E\cap B$ in $B$. Assume the strict mass bounds of W17-MAGNETIC §2, with twisted offset $c_p$ ($c_3=\frac23$).

1. Every nonzero site of $E\cap B^\perp$ is strictly superextremal. This sublattice has finite index in $\pi_B(\Gamma)$.
2. If $\mu^2<2c_p$, every nonzero site of $\pi_B(E)$ is strictly superextremal.

*Proof.* (1) Here $P=q$, so the earlier bound applies. Rationality of $B$ gives finite index. (2) Lift $q$ to $P\in E$ and translate by $E\cap B$ until the $B$-component $b$ has $b^2\le\mu^2$. An untwisted lift has $\alpha'm^2/4=\frac{P^2}2-1=\frac{q^2}2+\frac{b^2}2-1$. A twisted lift has $\max(0,\frac{q^2}2+\frac{b^2}2-c_p)$. Both are below $\frac{q^2}2$. ∎

**Corollary 3 (W24).** Here $B=\mathbb RY$ and $E\cap B=\mathbb Z\,Y/2$, whose generator has norm 4 and $Q=8$. Hence $\mu^2=1$ and every charge has a lift with $|Q|\le4$. For every nonzero $q\in\pi(E)$,
$$\frac{\alpha'm^2}4-\frac{q^2}2\le-\frac12\ \text{(untwisted)},\qquad\frac{\alpha'm^2}4-\frac{q^2}2\le-\frac16\ \text{(twisted, massive)}.$$
Massless twisted states satisfy the bound trivially.

The lattice $\pi(E)$ has index 81 in the physical charge lattice $\pi(\Gamma)$, the same index as at rank 16. Rank reduction costs nothing here. Because the margin is of order one in string units, corrections of order $g_s^2$ cannot reverse it for any fixed finite set of charges at weak enough coupling.

**Magnetic side.** The rank-15 Dirac lattice is $\Gamma^\vee\cap Y^\perp=\pi(\Gamma)^\vee$. Conditional on a physical realization of the magnetic lattice $M$ (not established by the cohomological source construction), all $m\in M$ remain, with visible charge $\pi(m)$. If $m\cdot Y\ne0$ they carry the strings of §1 in addition to any fivebrane tube. So
$$\pi(M)^\vee=L\cap Y^\perp\subseteq\pi(E)\subseteq\Gamma_{\rm ext},$$
which is the W17 inclusion at rank 15.

## 4. Is rank 15 the physical rank?

There is one more point, specific to vacua with uncancelled FI term.

**Proposition 4.** With $K=-M_{\rm Pl}^2\log(S+\bar S)$ and $f=kS$, at the D-term minimum of W24
$$m_Y^2M_{\rm Pl}^2=4V_D .$$
Hence $m_Y\le\sqrt{12}\,H$ in any spatially flat cosmology driven by this potential with nonnegative additional energy.

*Proof.* Let the axion shift be $\delta$ and $s=\mathrm{Re}\,S$. Then $D=\delta M_{\rm Pl}^2/2s$ and $V_D=D^2/2ks=\delta^2M_{\rm Pl}^4/8ks^3$. The vector mass is $m_Y^2=2K_{S\bar S}\delta^2/ks=\delta^2M_{\rm Pl}^2/2ks^3$. The ratio is 4. The Friedmann equation gives $V_D\le3M_{\rm Pl}^2H^2$. ∎

So the Compton wavelength of the anomalous photon is never parametrically smaller than the Hubble radius. The potential falls as $e^{-3\sqrt2\varphi/M_{\rm Pl}}$. This is steeper than $\sqrt6$, so for the expanding scalar-only attractor the evolution approaches kinetic domination and $m_Y/H\to0$. A black hole inside the horizon at late times therefore effectively sees rank 16. One larger than $1/m_Y$ would see rank 15, but it does not fit parametrically inside the horizon.

The conclusion does not depend on which rank is used. The rank-16 bound is W17-MAGNETIC §2, and the rank-15 bound is Corollary 3. What W24 does **not** have at this order is a static vacuum in which asymptotic black-hole extremality is exactly defined.

## 5. Status

- **Settled at leading order:** the massive photon and its coupling, absence of further FI-driven Higgsing, the rank-15 electric lattice and strict perturbative spectral inequality on $\pi(E)$; the physical monopole lattice and black-hole comparison remain conditional.
- **Unchanged:** W24 still disproves the massless-spectrum positive-cone statement and is not a weak-gravity counterexample.
- **Not claimed:** a stabilized dilaton, an all-orders vacuum, control for all charges at fixed coupling, or the lattice WGC on all of $\pi(\Gamma)$.
- **Inherited:** the HRR extremality criterion ([1606.08437, (3.17)](https://arxiv.org/abs/1606.08437)).

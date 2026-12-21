# W17 in heterotic Z3 orbifolds: the confined-monopole prediction holds at every site and every modulus

Research note, 20 December 2026. AI-generated; internal audit only, no independent human review. [Exact checks](check_w17.py) · [Catalog entry W17](CATALOG.md) · builds on [W24](W24-AUDIT.md).

**Summary.** The proposal of Etheredge, Heidenreich, Pittman, Rauch, Reece and Rudelius ([2502.14951](https://arxiv.org/abs/2502.14951v1), "EHPRRR") is a pattern, not a theorem. When the lattice WGC fails, there are fractionally charged confined monopoles, and superextremal particles exist at every site of the sublattice dual to the confined-monopole superlattice. We prove the precise lattice form of this prediction, at tree level, for **every** symmetric $T^6/\mathbb Z_3$ heterotic orbifold with discrete Wilson lines. That includes the chiral W24 model.

The superlattice is EHPRRR's projected Narain lattice $M=\Pi(\Gamma_N)$ (their §3.6, Table 1). Its dual $M^\vee$ is the Wilson-line-neutral lattice $\Lambda_W=\{P\in\Lambda: P\cdot W_a\in\mathbb Z\}$. Every site of $\Lambda_W$, including small charges, carries a strictly superextremal state at every point of moduli space. Any failure of the lattice WGC therefore lies outside $M^\vee$, and $M\supsetneq\Gamma^*$ supplies the fractional monopole charges. In W24, $M/\Gamma^*\cong(\mathbb Z/3)^5$.

This **resolves W17 affirmatively for perturbative heterotic $\mathbb Z_3$ orbifolds**. W17 as a general quantum-gravity statement remains a proposal, and so does its non-Abelian (center-quotient) refinement.

## 1. Precise statement tested

Let $\Gamma$ be the electric charge lattice of the massless Abelian gauge fields and $\Gamma^*$ the Dirac magnetic lattice. EHPRRR's prediction has two parts:

- **(W17a)** There is a superlattice $M\supseteq\Gamma^*$ of confined monopole charges. When the lattice WGC fails, $M\ne\Gamma^*$.
- **(W17b)** Every site of $M^\vee\subseteq\Gamma$ carries a superextremal particle.

For a Wilson line of a discrete gauge symmetry acting on a parent gauge group with electric lattice $\Gamma_N$, EHPRRR identify $M=\Pi(\Gamma_N)$, the projection to the invariant subspace $\Sigma_{\rm inv}$. They show $M^\vee=\Gamma_N\cap\Sigma_{\rm inv}$ when $\Gamma_N$ is self-dual (Table 1). They describe heterotic orbifolds as satisfying their quantitative relation (1.3) trivially, because the failures occur at finitely many sites. The lattice statement (W17b) was not checked there.

*Superextremality.* We use the tree-level criterion of Heidenreich–Reece–Rudelius ([1606.08437](https://arxiv.org/abs/1606.08437v3), eq. (3.17)), $\frac{\alpha'}4m^2\le\max(\tfrac12Q^2,\tfrac12\tilde Q^2)$, where $Q$ is the left-moving charge under massless gauge fields. For heterotic orbifolds HRR argue that this is the black-hole bound, with caveats about twisted-sector tadpoles. Their footnote 8 on logarithmic running in 4d also applies here.

## 2. Setup

Take $E_8\times E_8$ (or $\mathrm{Spin}(32)/\mathbb Z_2$) with gauge lattice $\Lambda$, even and unimodular. The $\mathbb Z_3$ twist $v=(\tfrac13,\tfrac13,-\tfrac23)$ acts on $T^6=\prod_{i=1}^3T^2_{A_2}$, with gauge shift $V$ and Wilson lines $W_1,W_2,W_3$. Orbifold invariance forces equal Wilson lines on the two cycles $e_{2i-1},e_{2i}=\theta e_{2i-1}$ of each $A_2$ torus. Shifts satisfy $3V,3W_i\in\Lambda$ and the standard modular-invariance conditions. Put:

- $\Gamma_N\subset\mathbb R^{22,6}$: the Narain lattice of $T^6$ with these Wilson lines, any metric $G$ and any $B$-field. It is even and self-dual.
- $\Sigma_{\rm inv}=\mathbb R^{16}\oplus0\oplus0$: the twist rotates the internal $6+6$ directions with no fixed vectors, and the shifts act on $\mathbb R^{16}$ by phases, not rotations.
- $M=\Pi(\Gamma_N)=\Lambda+\sum_i\mathbb ZW_i$. This is the set of gauge momenta $P=p+w\cdot W$ of winding states.
- $\Lambda_W=\{P\in\Lambda:P\cdot W_i\in\mathbb Z\ \forall i\}$.
- $\Gamma\supseteq M+\mathbb ZV$: the full 4d electric lattice, with twisted sectors contributing the $V$-cosets.

**Lemma 1.** $\Gamma_N\cap\Sigma_{\rm inv}=\Lambda_W=M^*$.

*Proof.* With Wilson lines, a Narain vector with winding $w=0$ has gauge momentum $p\in\Lambda$ and internal momentum $k_a=n_a-p\cdot W_a$, with $n_a\in\mathbb Z$. The $B$-field enters only through $w$. So $(p,0,0)\in\Gamma_N$ iff $w=0$ and some $n$ gives $k=0$, i.e. $p\cdot W_a\in\mathbb Z$. This is independent of $G$ and $B$. Duality: $Q\in M^*$ iff $Q\in\Lambda^*=\Lambda$ and $Q\cdot W_i\in\mathbb Z$. ∎

## 3. Theorem and proof

**Theorem 2.** For every symmetric heterotic $T^6/\mathbb Z_3$ orbifold with discrete Wilson lines, at tree level and at every value of the torus moduli $(G,B)$:

1. every $P\in M^\vee=\Lambda_W$ is the charge of a strictly superextremal untwisted state if $P\ne0$; for $P^2=2$ the state is massless;
2. $M\supseteq\Gamma^*$, with $M/\Gamma^*$ nontrivial whenever some $W_i\notin\Lambda$ or $V\notin\Lambda$;
3. any site at which the lattice WGC fails lies in $\Gamma\setminus\Lambda_W$.

So (W17a) and (W17b) hold with EHPRRR's $M$.

*Proof.*

(1) Fix $P\in\Lambda_W$, $P\ne0$. By Lemma 1 the untwisted string has a state with gauge momentum $P$ and zero internal momentum and winding. Take left oscillators $N_L=0$. In HRR's conventions (eq. (3.24) with $p_{L,R}=0$), $\frac{\alpha'}4m^2=\tfrac12P^2-1=\tfrac12r^2+N_R-\tfrac12$, with $r$ an $SO(8)$ weight in the GSO-allowed class. Choose $r$ a vector weight, so $r^2=1$, and $N_R=\tfrac12P^2-1\in\mathbb Z_{\ge0}$ ($\Lambda$ is even), realized by $(\alpha^\mu_{-1})^{N_R}$ with $\mu$ a noncompact transverse direction, which carries phase $0$. The point-group projection needs $P\cdot V-r\cdot v\in\mathbb Z$ (Giedt, as used in `check_w24.py`). Over vector weights, $r\cdot v$ takes all values in $\{0,\pm\tfrac13,\pm\tfrac23\}$, and $P\cdot V\in\tfrac13\mathbb Z$, so a compensating $r$ always exists. The translation part of the space group acts on this state by $e^{2\pi i(n\cdot e_a)}=1$, since $k=0$ means $n_a=P\cdot W_a\in\mathbb Z$. So the state survives. Its mass satisfies $\frac{\alpha'}4m^2=\tfrac12P^2-1<\tfrac12P^2$, which is strictly superextremal by HRR (3.17). For $P^2=2$ it is massless: a gauge boson if $P\cdot V\in\mathbb Z$, untwisted chiral matter otherwise.

(2) $\Gamma\supseteq M$ gives $\Gamma^*\subseteq M^*=\Lambda_W\subseteq\Lambda\subseteq M$. In particular each 10d coroot charge in $\Lambda\setminus\Gamma^*$ is fractional relative to the Dirac lattice. $M/\Gamma^*$ is dual to $\Gamma/\Lambda_W$, which is nontrivial when a shift lies outside $\Lambda$.

(3) is immediate from (1). ∎

*Remarks.*
- Failures do occur in parts of moduli space. A broken root $P^2=2$ with $P\cdot W_1\notin\mathbb Z$ has no zero-momentum state. Its lightest zero-winding states carry internal momentum with $p_L^2\ge 2\alpha'/(9R_1^2)$ on an $A_2$ torus of radius $R_1$. Such states are subextremal for small $R_1$ unless winding states compensate. HRR (§3.2) show that sufficiently large charges always become superextremal, so failures are finitely many at fixed moduli and $m_{\rm split}=0$. This matches EHPRRR's footnote 3: their quantitative relation (1.3) is trivial here, but the lattice relation (W17b) is not.
- At large radius, winding-coset states are subextremal. Twisted sectors carry no internal momentum or winding. Their left vacuum energy $-\tfrac23$ leaves slack, so twisted cosets can host superextremal sites outside $M^\vee$. EHPRRR explicitly allow this.

## 4. The W24 model

The model is $E_8\times E_8$ on $T^6/\mathbb Z_3$ with $V=S_0/3$, $W_1=S_1/3$, $W_2=S_2/3$, $W_3=0$, and gauge algebra $\mathfrak{su}(2)^6\oplus\mathfrak u(1)^{10}$. [`check_w17.py`](check_w17.py) verifies exactly, with the standard library only:

| Quantity | Value |
| --- | --- |
| $\Lambda=E_8\times E_8$ | unimodular, 16 generators from roots |
| $V,W_1,W_2$ mod $\Lambda$ | order 3, independent; $\Lambda\cdot V,\Lambda\cdot W_i\subset\tfrac13\mathbb Z$ |
| $[\Gamma:\Lambda]$, $[M:\Lambda]$ | 27, 9 |
| $[\Lambda:\Lambda_W]$, $[\Lambda:\Gamma^*]$ | 9, 27 |
| $M^*$ | $=\Lambda_W$ (integral pairing and $\det M\cdot\det\Lambda_W=1$) |
| $M/\Gamma^*$ | $(\mathbb Z/3)^5$: 243 classes of fractional monopole charge |
| Roots of $\Lambda_W$ | all three $P\cdot V$ classes; 12 gauge bosons and 18 untwisted matter weights, reproducing [`check_w24.py`](check_w24.py) |

So in W24 the predicted superextremal lattice $M^\vee=\Lambda_W$ has index $27\cdot9=243$ in $\Gamma$, and coarseness 3. Theorem 2 shows that all of its sites carry superextremal states, including the small-charge sites. The 243 classes of $M/\Gamma^*$ are the candidate confined monopole charges. Their physical realization as confined objects is EHPRRR's identification, which this note does not test non-perturbatively.

## 5. Scope and limits

- **What is proved.** The perturbative, lattice-theoretic content of W17 for all symmetric $\mathbb Z_3$ heterotic orbifolds with discrete Wilson lines, at every site and every value of $(G,B)$. It uses HRR's extremality criterion and EHPRRR's identification of the confined-monopole superlattice.
- **What is not.** We do not construct the confined monopoles or their flux tubes. We prove nothing beyond tree level and nothing about the general proposal. The argument should extend to other $\mathbb Z_N$ and $\mathbb Z_N\times\mathbb Z_M$ orbifolds, using left oscillators at $N_L=1$ for roots whose phase is not available at right-moving level $\tfrac12$, but that is not written out. The non-Abelian refinement ([2603.04494](https://arxiv.org/abs/2603.04494v1), center quotients controlling the deficit for $\mathfrak{su}(2)^6$) is untouched.
- **Priority.** HRR (§3.2) observed, for a $T^4/\mathbb Z_3$ example, that the untwisted lattice hosts superextremal states, with failures in Wilson-line cosets. EHPRRR state the general mechanism (§§3.6, 7). The new content is the uniform proof that $M^\vee=\Lambda_W$ is superextremal at every site and every modulus for the whole $\mathbb Z_3$ class, and the explicit W24 data. This priority search was not exhaustive.

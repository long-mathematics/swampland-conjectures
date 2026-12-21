# W17: complementary gauge lattices and a conditional two-vacuum theorem

Research note, 21 December 2026. AI-generated; internal audit only, external specialist review pending. [Spectral bounds for Abelian orbifolds](W17-ABELIAN.md) · [Exact checks](check_w17_extensions.py) · [W24](W24-AUDIT.md).

**Status:** the electric-spectrum and lattice statements below are proved for the stated conventional prime cyclic embeddings. The physical magnetic transport and inherited extremality hypotheses are essential and are NOT proved here. **Update:** [W17-FLUX-TUBES.md](W17-FLUX-TUBES.md) proposes a direct construction using the integral Bianchi identity; [W17-SINGULARITY.md](W17-SINGULARITY.md) proves compact equivariant sources, but dynamical fivebrane admissibility and the full duality remain open, and [W24-RANK-REDUCTION.md](W24-RANK-REDUCTION.md) carries out the rank-15 analysis. The general conjecture W17 remains partial.

## 1. Correction to the original magnetic interpretation

Use Lambda, M, L as in W17-ABELIAN.md. The full electric lattice is denoted Gamma, and the ordinary Dirac lattice Gamma^vee. The projection M of the parent Narain lattice is a candidate superlattice, not necessarily the spectrum of magnetic objects in the daughter orbifold. The discrete outer-automorphism circle argument in Etheredge et al. [2502.14951, §3.6](https://arxiv.org/abs/2502.14951) cannot simply be transplanted to geometric heterotic orbifolds with gauge shifts and twisted sectors. Even if all lattice sites in M^vee are electrically populated, this does not by itself prove W17. Reece and Rudelius [2603.04494, §§2.2, 4.6](https://arxiv.org/abs/2603.04494) assume finite-tension domain walls that transport monopoles from Wilson-line-free vacua. In a prime cyclic model the electric lattice of such a vacuum is Gamma_0 = Lambda + Z V; its dual is contained in Lambda, and generally cannot generate M.

There is also a concrete small-radius limitation to the electric inclusion asserted in their §4.6. In their T4/Z3 example take V=(1,-1,0,0,0,0,0,0)/3, W=(0,0,1,1,2,0,0,0)/3 in the first E8 and P=(0,0,1,0,0,1,0,0). This root has P.V=0, P.W=1/3. The same W is on both hexagonal cycles. For fixed P=p+sW, s=w_1+w_2 must be divisible by 3, and the shifted covector at B=0 is k_i=n_i-P.W+s W^2/2=n_i-1/3+s/3. Thus k_i is in Z-1/3 independently of winding. For dimensionless G=t[[1,-1/2],[-1/2,1]], min k^T G^{-1}k=4/(9t). The full two-dimensional Narain formula yields p_L^2+p_R^2=k^T G^{-1}k+w^TGw. The root mass and GSO-allowed right-moving level separately bound alpha' m^2/4 by p_L^2/2 and p_R^2/2; averaging gives
$$
\frac{\alpha'm^2}{4}\ge\frac1{9t}.
$$
This exceeds the HRR bound h=1 at t<1/9. The V and W classes are independent modulo Lambda, ruling out a twisted-sector charge equal to P. The untwisted charge exists (take winding zero and the orbit of a nonzero allowed internal momentum). B=0 is compatible with the hexagonal action: in a basis with R=[[0,-1],[1,-1]], w maps to Rw, s maps to s-3w_2, and k to R^{-T}k; the resulting integral momentum label maps to an integral label because 3P.W is integral and W^2/2=1/3. Hence this test concerns the actual compatible Narain spectrum, not only a zero-winding truncation. It refutes the all-moduli assertion Gamma_0 subset Gamma_ext under the stated HRR comparison, not the confined-monopole conjecture itself. The original paper's domain-wall assumption is unaffected.

## 2. Stronger prime-cyclic electric theorem

Restrict to conventional supersymmetric T6/Z_p with p=3 or 7 (pure rotations with no fixed internal directions for nonidentity powers, conventional space-group projection and no extra torsion phases). Write V for the shift of the generator. Impose pV,pW_a in Lambda, pV.W_a and pW_a.W_b integral, and the usual modular invariance, including local shift level matching for every constructing element. These are the relevant prime-order lattice congruences. Let Gamma = M + Z V.

For any nonidentity k, the fixed-point translation classes range over the quotient of the translation lattice by (1-theta^k); Wilson compatibility means their images exhaust the Wilson subgroup M/Lambda. Thus the local gauge cosets collectively are kV+M. No internal invariant momenta occur. The centralizer of a constructing element g=(theta^k,n) consists of the powers of g: for each possible rotation the commutation equation uniquely determines the translation since 1-theta^k is invertible; prime order exhausts the rotations. In this conventional setting, invariance under g follows from level matching (see Giedt [hep-ph/0204315](https://arxiv.org/abs/hep-ph/0204315) and the orbifold projection discussion in [Grand Unification in the Heterotic Brane World, Appendix A.5](https://d-nb.info/989905802/34#page=125); standard mass conventions in HRR). There is no independent centralizer projection.

For h=P^2/2 on a local shifted coset, modular invariance implies p h integral. The left intercept c_p=1-delta_p is 2/3 for p=3, 5/7 for p=7. The NS GSO integer odd-sum weight can be chosen with (r+kv)^2/2+delta_p-1/2=0, where v has zero spacetime component. All nonidentity powers have bosonic oscillator mode 1/p on both sides. With left level max(0,c_p-h), match with right bosonic oscillator level max(0,h-c_p). Consequently
$$
\frac{\alpha' m^2}{4}=\max(0,h-c_p)<h\quad(P\ne0).
$$
All these levels are nonnegative multiples of 1/p; the construction handles small charges. All sites in the untwisted lattice L are also strictly bounded by the D=1 case. Every untwisted charge in M occurs somewhere in the perturbative spectrum: choose winding labels giving that gauge momentum, level-match using integer oscillator levels (the Narain lattice is even), and project an orbit of generic internal momenta of trivial stabilizer. The full charge lattice is therefore Gamma. If V is in M, the first twisted coset exhausts M and all nonzero sites meet the strict spectral bound. Otherwise the p-1 nonzero V cosets are disjoint from M and the guaranteed uniformly strictly bounded sublattice is
$$
E=L+\mathbb Z V.
$$
No claim of maximality of E is needed.

## 3. Complementary unimodular gauge lattices

**Lemma (odd prime neighbor).** Suppose M/Lambda=(Z/p)^r and pM subset L, as follows from the congruences above. Then D(L)=M/L=(Z/p)^{2r}: its order follows by duality and its exponent divides p. Its nondegenerate discriminant form is a quadratic space over F_p in the sense of the pairing with values (1/p)Z/Z. Lambda/L is a maximal isotropic subspace A. There is a complementary maximal isotropic A': choose a basis e_i of A and dual vectors f_i in D(L), write C_ij=B(f_i,f_j) for the rescaled pairing, replace f_i by f_i - (1/2) sum_j C_ij e_j. These vectors remain dual and have zero mutual pairing. Since p is odd and the group is p-elementary, their quadratic form vanishes. The inverse image Lambda' of A' in M is an even unimodular rank-16 lattice. Thus Lambda' is isometric to E8 x E8 or D16+, and
$$
\Lambda\cap\Lambda'=L,\qquad \Lambda+\Lambda'=M.
$$
This is standard discriminant-form gluing applied to the Wilson-line lattice, not a new general lattice classification theorem.

Consider the two auxiliary Wilson-line-free prime-cyclic vacua with gauge lattices Lambda and Lambda' and the same shift V. They satisfy the shift modular invariance: pV belongs to L (hence both lattices), and the norm is unchanged in the identified Cartan space. This algebraic construction does NOT construct a physical spacetime interface identifying their Cartans with the target.

Assume V not in M. Their electric lattices are Gamma_0=Lambda+Z V and Gamma_1=Lambda'+Z V. Since V has order p modulo M, their intersection is E=L+Z V and their sum is Gamma. The identity for duals of full-rank lattices gives
$$
\Gamma_0^\vee+\Gamma_1^\vee=(\Gamma_0\cap\Gamma_1)^\vee=E^\vee.
$$
The quotient E^vee/Gamma^vee has order p^{2r} and exponent p, because Gamma/E is isomorphic to M/L.

## 4. Conditional physical magnetic theorem

Assume the inherited HRR mass comparison applies to the actual massless Cartan and the following nonperturbative input: magnetic charges generating each Gamma_i^vee are realized in the auxiliary theory and can be carried into the target through charge-preserving finite-tension interfaces, with actual confining flux tubes when the charges violate target Dirac quantization. Include the ordinary magnetic lattice in M_con and take the additive lattice generated by realizable magnetic charges (not necessarily all individually stable monopoles). Then
$$
M_{\rm con}\supseteq \Gamma_0^\vee+\Gamma_1^\vee=E^\vee
\quad\Longrightarrow\quad M_{\rm con}^\vee\subseteq E\subseteq\Gamma_{\rm ext}.
$$
In particular a genuine failure of LWGC implies nontrivial confined fractional magnetic charge if these physical assumptions hold. No equality of the physical magnetic lattice with M or E^vee is necessary. This is a two-vacuum reduction of the physical W17 conjecture, not an unconditional magnetic existence theorem.

In the full rank-16 perturbative gauge group, E contains every surviving gauge root, so its quotient of the electric character lattice corresponds to a finite central quotient (include the Abelian factors). The group of excluded cosets is (Z/p)^{2r} when V not in M; coarseness is p for r>0. For a dominant weight lambda in E with a strictly bounded state, suppose it occurred only in a representation of distinct dominant highest weight mu. Then mu-lambda is a nonzero nonnegative sum of simple roots and mu^2-lambda^2 is positive and even integral, hence >=2 (simply laced gauge roots at level one; Abelian charges agree). The universal heterotic left mass lower bound for mu is mu^2/2-1 in the same units, contradicting alpha' m^2/4<lambda^2/2. This gives the highest-weight spectral refinement where the inherited full-Cartan criterion applies, consistent with [2603.04494, §2]. It does not determine physical magnetic charges after Green-Schwarz or Higgs rank reduction.

## 5. W24 example

For the original W24 embedding the shifts have V^2=26/3, W1^2=W2^2=4, V.W1=V.W2=W1.W2=0, and the three classes are independent of order 3. Thus Lambda'=L+Z W1+Z W2 is explicitly an even unimodular complement. E=L+Z V and Gamma=M+Z V. Exact index checks:

| Quantity | Value |
| --- | ---: |
| [Lambda:L] = [Lambda':L] | 9 |
| [Gamma:L] | 243 |
| [E:L] | 3 |
| [Gamma:E] | 81 |
| M/Gamma^vee (original candidate quotient) | (Z/3)^5 |
| E^vee/Gamma^vee (sufficient conditional magnetic quotient) | (Z/3)^4 |
| [Gamma_i^vee:Gamma^vee], each auxiliary i | 9 |

The two auxiliary magnetic quotients intersect trivially since Gamma_0+Gamma_1=Gamma. The earlier 243-class calculation is unchanged as a lattice result, but 81 classes now suffice for the stronger electric bound. Neither count is a measurement or proof of nonperturbative magnetic objects. In particular W24 has an anomalous U(1); a conclusion for the true low-energy massless rank-reduced gauge space requires a separate projection and extremality analysis.

## 6. Outstanding physics, checks and priority

*An alternative geometric approach is in [W17-SINGULARITY.md](W17-SINGULARITY.md); the transport hypothesis is not yet discharged physically.* Within the transport approach, the chief missing input is a physical interface for each auxiliary vacuum: common Cartan matching, charge transport, finite-tension dynamical flux tubes and the heterotic Bianchi identity / bundle topology / NS5-brane accounting. The cobordism conjecture by itself does not imply all of those requirements. Small instanton transitions in [Choi–Kobayashi, Transitions of orbifold vacua](https://doi.org/10.1007/JHEP07(2019)111) and [2502.18453](https://arxiv.org/abs/2502.18453) on Narain shift orbifolds give concrete leads, not a proof of the required four-dimensional interfaces.

The finite character and right-moving ground-state checks, the small-radius rational witness and the W24 gluing/dual indices are reproducible in check_w17_extensions.py. The lattice proof, mass matching and projection hypotheses are provided above. Neither these tests nor the internal proof audit substitute for external specialist review. HRR already established a broad sLWGC; Etheredge et al. and Reece–Rudelius originated the confinement relation and the one-vacuum mechanism. The potential new contributions are the specific small-radius obstruction, the stronger twisted cosets and complementary-gauge-lattice reduction. Preliminary priority search, not exhaustive. W17 is Partial; a general non-Abelian or finite-coupling resolution has not been claimed.

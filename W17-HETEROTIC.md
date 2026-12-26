# W17 in heterotic orbifolds: the original Z3 spectral theorem (corrected scope)

Research note, 20 December 2026; scope corrected and results extended 21 December 2026. AI-generated; internal audit only. [Exact original checks](check_w17.py) · [Abelian spectral extension](W17-ABELIAN.md) · [Two-vacuum magnetic theorem](W17-MAGNETIC.md) · [New checks](check_w17_extensions.py) · [Catalog](CATALOG.md).

**Paper I update:** [Sublattice Weak Gravity Bounds in Abelian Heterotic Orbifolds](papers/heterotic-sublattice-v2.pdf) ([Hexagon 2612.05687](https://hexagonmath.org/2612.05687), [revision record](research/hexagon-bibliographies.md)) extends the strict primitive-sector construction to all nine cyclic types, including small charges. See the [audit](W17-PAPER-AUDIT.md) and [remaining physical questions](W17-PHYSICAL-NEXT.md).

**Correction to PR #12.** The original note identified the projected parent Narain lattice M with the physical confined-monopole superlattice too quickly. The electric-spectrum theorem and lattice index computations survive, but neither magnetic realization nor physical extremality in a rank-reduced vacuum follows from those computations. W17 remains Partial. The new notes extend the spectral bounds to all 17 conventional Abelian point-group types, strengthen the prime cyclic Z3 and Z7 bounds using twisted sectors, and give a two-vacuum conditional magnetic theorem. In W24 the original 243-class candidate quotient is correct algebraically; the new sufficient conditional quotient has 81 classes.

## 1. Precise original result

Let Lambda be the even unimodular E8 x E8 or D16+ gauge lattice of a conventional symmetric T6/Z3 orbifold with v=(1,1,-2)/3 and compatible discrete Wilson lines W_a, together with gauge shift V satisfying modular invariance. We fix compatible metric and B-field moduli, and keep the full rank-16 perturbative Cartan (before anomalous U(1) masses, Higgsing or other rank reduction).

Let Gamma_N be the self-dual parent Narain lattice and Pi project onto the invariant gauge space. Then M=Pi(Gamma_N)=Lambda+sum_a Z W_a and
$$
L=M^\vee=\{P\in\Lambda:P\cdot W_a\in\mathbb Z\ \forall a\}
=\Gamma_N\cap\Sigma_{\rm inv}.
$$
Here the last intersection is identified with its gauge coordinates. Indeed a zero-winding Narain vector with gauge momentum P in Lambda has physical internal momentum determined by n_a-P.W_a; this vanishes precisely under the displayed integrality conditions. Both internal momenta zero force winding zero for a nonsingular metric. This is a lattice duality statement independent of (G,B).

**Original Z3 spectral theorem.** For every nonzero P in L there exists a physical perturbative untwisted one-string state with
$$
\frac{\alpha'm^2}{4}=\frac{P^2}{2}-1 < \frac{P^2}{2}.
$$
In particular each root is massless. Proof: take N_L=0, right-moving GSO-allowed vector weight r^2=1, and N_R=P^2/2-1 noncompact transverse oscillators. The vector polarization phases 0 and +/-1/3 exhaust the possible gauge phases P.V mod Z. The corresponding polarization cancels the phase; the translation conditions are already imposed by the Narain vector. Level matching and projection hold. This argument has no large-charge approximation. For roots phase zero gives gauge bosons; nonzero phases give untwisted matter weights (including conjugates). Right-moving oscillator compensation in other point groups is treated in W17-ABELIAN.md.

This is strict relative to the tree-level mass criterion of Heidenreich–Reece–Rudelius [1606.08437, §3.2](https://arxiv.org/abs/1606.08437). The actual black-hole comparison requires their physical hypotheses, including the survival of the relevant gauge fields and control of extra scalar directions, rank reduction and infrared effects. No all-loop or nonperturbative claim is made.

## 2. Algebraic magnetic quotient

The full electric lattice Gamma contains M (generic untwisted momentum/winding orbits) and the twisted V cosets. Hence
$$
\Gamma^\vee\subseteq L\subseteq M,\qquad
(M/\Gamma^\vee)^\wedge\cong\Gamma/L.
$$
The hat denotes the finite character dual. These classes are candidate fractional magnetic charges only. The existence of finite-tension physical flux tubes and monopoles realizing them is a different statement. Etheredge et al. [2502.14951](https://arxiv.org/abs/2502.14951) motivate the confined-monopole conjecture; their discrete outer-automorphism projection mechanism is not automatically a theorem for these heterotic orbifolds. Reece–Rudelius [2603.04494](https://arxiv.org/abs/2603.04494) instead use domain-wall transport of monopoles from a vacuum with no Wilson lines. The [new magnetic note](W17-MAGNETIC.md) identifies a limitation of the single-vacuum electric argument at small radius and constructs complementary auxiliary gauge lattices for prime cyclic orbifolds.

## 3. Original W24 calculation

The model has shifts V=S0/3, W1=S1/3, W2=S2/3, W3=0 in E8 x E8 and perturbative gauge algebra su(2)^6 + u(1)^10. [check_w17.py](check_w17.py) verifies:

| Quantity | Value |
| --- | --- |
| Orders and independence of V,W1,W2 mod Lambda | independent order 3 |
| [Gamma:Lambda], [M:Lambda] | 27, 9 |
| [Lambda:L], [Lambda:Gamma^vee] | 9, 27 |
| M^vee | L |
| M/Gamma^vee | (Z/3)^5 (243 candidate classes) |
| Untwisted L roots | 12 with trivial V phase, 18 with phase 1/3, and their 18 conjugates |

This is rank-16 perturbative charge-lattice data. The original uniform sublattice L has index 243 and coarseness 3 in Gamma; the new strictly bounded lattice E=L+Z V has index 81 and coarseness 3, with E^vee/Gamma^vee=(Z/3)^4. W24's anomalous U(1) must be handled before claiming a result for its physical massless gauge space.

## 4. Status and what to do next

- Proved: the original Z3 electric-spectrum inequality, the projected Narain duality and the W24 candidate quotient. See the new notes for the 17-type extension, prime-cyclic twisted spectrum, complementary even unimodular lattices, and conditional non-Abelian highest-weight refinement.
- Conditional: W17 for conventional Z3 and Z7 using the stronger electric lattice and monopole transport from two auxiliary vacua, assuming the inherited HRR extremality criterion.
- Open: physical interfaces preserving the Cartan identification and transporting magnetic charges into finite-tension confining flux tubes, effects of rank reduction and loop corrections, and the general quantum-gravity conjecture.

These are research notes, not an externally reviewed or submitted manuscript. Priority is preliminary; HRR already proved broad perturbative sLWGC statements and the later papers originated the confined-monopole proposal.

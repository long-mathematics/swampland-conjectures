# S12 · Weak coupling for discrete symmetries

27 December 2026 · Christopher D. Long · [PDF](../../papers/discrete-coupling.pdf) · [TeX](../../papers/discrete-coupling.tex) · [Program](verify_s12.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External expert review is pending.

## What is settled

[Buratti et al.](https://arxiv.org/abs/2003.09740v2), section 2.1.3, propose that in quantum gravity with a Z_k gauge symmetry and a U(1) gauge symmetry the coupling scales as g ~ k^(−α) with α > 0 for large k.

- **Counterexample.** Type IIB on AdS5 × S5/Z_k with an O7-plane and four D7-branes, k odd. A Cartan U(1) of the seven-brane group has 1/g² = N/(2π²L), independent of k. In Planck units g²M₅ = (2π²)^(2/3) (k/N)^(1/3).
- **Discrete symmetry.** The Z_k charge of D3-branes on S³/Z_k survives the orientifold. In the quiver it is the group that acts only on baryons.
- **Reason.** A flavour sees one gauge node, and the number of nodes does not matter.

## Limits

- The result contradicts the scaling law for every U(1). Isometry U(1)s in the same theory obey it.
- Supergravity is reliable for 1 ≪ k ≪ (g_s N)^(1/3). There g²M₅ is small because N is large. A bound g ≤ C k^(−α) with C independent of N is not excluded in this window.
- For N proportional to k the field theory suggests that g²M₅ tends to a constant. This assumes that the fixed point persists, and no gravity dual was constructed.

## Points to check first

1. **Seven-brane coupling.** The volume factor 1/k cancels the factor k in L⁴. The gravity result C_J = 3N/π⁴ equals the free-field value.
2. **Discrete symmetry.** The orientifold must act trivially on H₃(S⁵/Z_k) and on the four-form. The Z_k charges of wrapped strings do not survive.
3. **Quiver consistency.** Anomalies force node ranks to differ by amounts of order one at fixed k.

## Checks

`verify_s12.py` builds the quivers in exact arithmetic for 19 cases with 3 ≤ k ≤ 13. In each case it solves the cubic anomalies with integral ranks, finds an anomaly-free R-symmetry near 2/3, counts the continuous symmetries, and computes the group that acts only on baryons, which is Z_k. It also compares the gravity normalizations with field theory in floating point.

Searches on alphaXiv and OpenAlex (titles of 50 of the 70 citing works) on 27 December 2026 found no earlier counterexample. They were not exhaustive.

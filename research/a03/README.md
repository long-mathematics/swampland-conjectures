# A03 · Discrete refinement of the strong AdS distance conjecture

27 December 2026 · Christopher D. Long · [PDF](../../papers/domain-wall-symmetry.pdf) · [TeX](../../papers/domain-wall-symmetry.tex) · [Program](verify_a03.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #43](https://github.com/long-mathematics/swampland-conjectures/issues/43).

## What is settled

[Buratti et al.](https://arxiv.org/abs/2003.09740v2), equations (1.1) and (5.34), conjecture that supersymmetric AdS4 vacua with a Z_k symmetry for domain walls have m_KK² ~ k|Λ| for large k.

- **Counterexample (Theorem 1).** M-theory on AdS4 × S7/Z_k, for the round metric (N = 6) and for the squashed Einstein metric (N = 1). M5-branes on the torsion cycle S³/Z_k are domain walls with an exact Z_k symmetry. The lightest massive graviton has m² = (4/3)|Λ| in the round case and at most (20/27)|Λ| in the squashed case, for every k ≥ 3.
- **The original examples (Proposition 3).** In the type IIA Calabi–Yau vacua that motivated the conjecture the exact discrete group has order |p||m|^h. It is bounded while the scale separation is not. The Z_k found there is effective.
- **What the source missed.** It states that AdS4 × S7/Z_k has no discrete symmetry for domain walls. [Aharony, Bergman and Jafferis](https://arxiv.org/abs/0807.4924v3), section 2.4, describe how k such walls annihilate.

## Limits

- Versions with further conditions on the walls are not excluded. The walls used here are not static.
- The graviton masses are leading-order supergravity results, valid for N ≫ k⁵ (or k ≪ N ≪ k⁵ in type IIA for the round case).
- Nothing is claimed about the existence of scale-separated vacua.
- For nonabelian quotients the extension of the five-brane charge by the M2-brane charge was not computed.

## Points to check first

1. **Exactness of Z_k.** An NS5-brane on CP² emits k D4-branes and a D2-branes. The vacuum with equal ranks has a ≡ 0 modulo k. This uses the half-integral shift of the B-field found by [Aharony, Hashimoto, Hirano and Ouyang](https://arxiv.org/abs/0906.2390v2).
2. **Meaning of the conjecture.** In the source, Z_k counts how many walls can end on a string, with couplings of bounded size neglected. The counterexample has Z_k in this sense and in the exact sense.
3. **Squashed case.** The Killing spinor survives the quotient because it is a singlet of Sp(2) × Sp(1). See [Ooguri and Park](https://arxiv.org/abs/0808.0500v2).

## Checks

`verify_a03.py` uses exact arithmetic. It checks the products in K(CP³) and the torsion groups for k ≤ 40, the Einstein condition and the eigenvalues for both metrics, the lowest invariant harmonics for k < 200, and Proposition 3 for 432 random flux choices.

[Apers et al.](https://arxiv.org/abs/2202.00682v1) found in 2022 that scale-separated AdS3 vacua lack the required symmetry, which is the converse direction. Searches on alphaXiv, OpenAlex (titles of the 67 citing works) and the web on 27 December 2026 found no earlier statement of the present counterexample. They were not exhaustive.

# D16 · Multi-parameter distance limits

27 December 2026 · Christopher D. Long · [PDF](../../papers/finite-towers.pdf) · [TeX](../../papers/finite-towers.tex) · [Program](verify_d16.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09911v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #51](https://github.com/long-mathematics/swampland-conjectures/issues/51).

## What is settled

The question is whether a finite list of towers covers all paths and faces with uniform asymptotic estimates. The answer is yes at the level of charges, for the complex structure moduli of every smooth projective polarized family of Calabi–Yau varieties.

- **Theorem 1.** Finitely many local integral charges u suffice. Near each boundary point one of them satisfies |Z(u)| ≤ ‖u‖ ≤ C exp(−Δ/√2) at every point, for all orders of the limits and any winding of the axions. Here Δ is the distance from a fixed point in the physical metric (for threefolds) and C is uniform.
- **Optimal rate.** 1/√2 = 1/√(d−2) cannot be improved. For the family (K3 × E)/Z₂ the Hodge norm of every nonzero charge satisfies the opposite bound. This does not give a lower bound for every central charge.
- **Theorem 2.** A second finite list contains, at every point, a charge of minimal Hodge norm up to a uniform factor.

[Grimm, Li and Palti](https://arxiv.org/abs/1811.02571v3) treat paths in a single growth sector under conditions on the enhancement. [Grimm, Lanza and Li](https://arxiv.org/abs/2206.00697v1) obtain finiteness by assuming the distance conjecture and tameness.

The proof has two steps. The limiting mixed Hodge structure gives a rational vector u that is invariant under all monodromies and lies in the weight space n − d_I of every face I. The norm estimates of Cattani, Kaplan and Schmid then give ‖u‖² ≤ C ∏ ρ_k^(−d_k). The distance is at most ½ Σ √d_k log ρ_k + C. The claim follows from √d_k ≤ d_k.

## Limits

- Stable particles with these charges are not constructed. This is the separate question D15.
- For threefolds the result covers the vector multiplet space of type IIB, and of type IIA where mirror symmetry applies. Hypermultiplets are not covered.
- The constants are not effective.

## Points to check first

1. **Lemma 3.** The vector u is defined by a linear form on the full limiting mixed Hodge structure. This uses that every W^I is a sub-mixed Hodge structure.
2. **Distance estimate.** (H3) is Proposition 7 of the [fibre diameter paper](../../papers/fibre-diameter.pdf), which is itself a draft.
3. **Two-sided norm estimate.** Theorem 2 uses the estimate of Cattani, Kaplan and Schmid with a common splitting of the prefix filtrations.
4. **Normalization.** Δ = √2 d_B. For one modulus at maximal unipotent monodromy this gives the Kaluza–Klein rate √(3/2).

## Checks

`verify_d16.py` needs sympy and mpmath and takes about one minute. For five cubic forms with two or three parameters it computes all weight filtrations and the space U exactly. At random points with y up to about 10²⁰ in all orders it finds ‖u‖ exp(δ) < 12, where δ is the bound for the distance, and it compares the second list with a lower bound for the lattice minimum. It uses nilpotent orbits and does not test the general estimates.

[Monnee](https://arxiv.org/abs/2610.00470v1) uses a closely related charge to bound lengths from below. A search on alphaXiv on 27 December 2026 and a reading of the papers above found no earlier statement of the two theorems. The search was not exhaustive.

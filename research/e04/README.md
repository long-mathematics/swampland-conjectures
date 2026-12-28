# E04 · Species gradient bound

27 December 2026 · Christopher D. Long · [PDF](../../papers/species-slope.pdf) · [TeX](../../papers/species-slope.tex) · [Program](verify_e04.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09915v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #49](https://github.com/long-mathematics/swampland-conjectures/issues/49).

## What is settled

There are two forms of the bound. [Van de Heisteeg, Vafa and Wiesner](https://arxiv.org/abs/2303.13580v1) argue for |∇Λ|²/Λ² ≤ c with some constant c of order one. [Van de Heisteeg, Vafa, Wiesner and Wu](https://arxiv.org/abs/2310.07213v2) propose the sharp value c = 1/(d−2) at every point, with Λ read off from protected R² terms.

- **Theorem 1 (six dimensions).** With T tensor multiplets, |∇Λ|²/Λ² = ¼(1 − (9−T)/(a·j)²). The sharp bound holds for T ≤ 9 and fails at every point of the tensor moduli space for T ≥ 10.
- **Proposition 2.** For the E8 × E8 heterotic string on K3 with 24 five-branes (T = 25) the supremum is 25/4, and the value at a symmetric interior point is 9/4. The proposed maximum is 1/4.
- **Theorem 3 (five dimensions).** With Λ = (c₂·t)^(−1/2), the slope is unbounded near a wall where a del Pezzo surface of degree k ≠ 6 shrinks to a point. The example X(2,86) used in 2310.07213 has such a wall.

So the sharp form is false for the definition of Λ used in its source.

## Limits

- The weaker form, with an unspecified constant, is not decided. The divergence in Theorem 3 comes with light states, as at the conifold in four dimensions. A definition of Λ that removes them could remove the divergence.
- The source says that protected terms give only an upper bound for the true species scale. The sharp bound could hold for a different definition.
- The asymptotic rate 1/√(d−2) is not affected.

## Points to check first

1. **Normalization.** The metric on the tensor moduli space is the unit hyperbolic metric, in which an emergent string limit has Λ ~ exp(−Δ/2). This is the normalization in which the source finds saturation.
2. **Definition of Λ in six dimensions.** Λ is (−a·j)^(−1/2), as in equation (5.12) of 2310.07213, with a = K_B.
3. **No subtraction.** In four dimensions the source removes logarithms of massless fields. The coefficient in six dimensions has mass dimension two and has no such logarithm.
4. **Proposition 2.** The Mori cone of F₁₂ blown up at 24 points of a section of square 12.

## Checks

`verify_e04.py` needs sympy and uses exact arithmetic. It computes the slope by an independent projection at random points for ten values of T, compares with the source for Hirzebruch surfaces, tests the inequalities of Proposition 2 at random points, and checks the five-dimensional example in both phases.

[Aoufia, Castellano and Ibáñez](https://arxiv.org/abs/2506.03253v2) derive a wave equation for the same coefficient but do not discuss the slope for T ≥ 10. Searches on alphaXiv, OpenAlex and the web on 27 December 2026 found no earlier statement of the violation. They were not exhaustive.

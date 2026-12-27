# G05 · Semisimple duality action

27 December 2026 · Christopher D. Long · [PDF](../../papers/semisimple-duality.pdf) · [TeX](../../papers/semisimple-duality.tex) · [Program](verify_g05.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the proof. An [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/34) found one missing step, the action on the three-form scalars in Proposition 3. It has been added. No human has reviewed the proof.

## What is settled

[Delgado et al.](https://arxiv.org/abs/2412.03640v3), section 2.4, propose that the charge lattice of objects of codimension greater than two is a semisimple representation of the duality group. Strings in six dimensions have codimension four.

- **Dichotomy (Theorem 1).** With eight supercharges and T tensor multiplets every duality fixes the anomaly vector a, and a·a = 9 − T. For T ≤ 8 the group acting on string charges is finite. For T = 9 and a ≠ 0 the action is semisimple exactly when it is finite. This bounds the full duality group, so unknown dualities cannot restore semisimplicity.
- **Example (Theorem 2).** F-theory on a general rational elliptic surface has an infinite group. It contains the E₈ lattice of Mordell–Weil translations, realized by closed loops in the tensor moduli space at fixed hypermultiplets. The tensor moduli space has finite volume.

## Limits

- The four-dimensional Calabi–Yau vector multiplet case follows from Deligne's theorem and is not in question. An earlier review of this repository had noted that this case was already settled.
- Finite volume is proved for the tensor factor. The hypermultiplet factor is not examined.
- For T = 9 with a = 0 (Enriques) there is no obstruction. For T ≥ 10 the argument gives no conclusion.

## Points to check first

1. **Invariance of a.** It uses that a duality preserves the Green–Schwarz coupling a·B tr R². [Kim, Vafa and Xu](https://arxiv.org/abs/2411.19155v3) use the same invariance for the function b₀·J in section 3.2.
2. **Translations are dualities (Proposition 3).** The Weierstrass coefficients are pulled back from the base of the elliptic fibration, so translation fixes them. It extends to Schoen's threefold as the identity on the other factor. The three-form scalars are fixed because the action on H³ is unipotent and preserves the positive definite Hodge metric.
3. **Volume (Proposition 4).** The quotient is covered by finitely many copies of Vinberg's simplex, which has two ideal vertices.

## Checks

`verify_g05.py` uses integer and rational arithmetic only. It confirms the affine E₈ relations, eight commuting unipotent isometries with trace ten, their one-dimensional fixed space, the vertex norms of the simplex, and H − V = 12 = 273 − 29T.

The matter content of the model agrees with [Morrison, Park and Taylor](https://arxiv.org/abs/1610.06929): eight Abelian vector multiplets and no charged matter.

Searches on alphaXiv, OpenAlex (36 citing works listed) and the web on 27 December 2026, and of this repository and our earlier discussions, found no earlier statement that semisimplicity fails. They were not exhaustive.

# D15 · Stable monodromy towers

27 December 2026 · Christopher D. Long · [PDF](../../papers/orbit-population.pdf) · [TeX](../../papers/orbit-population.tex) · [Program](verify_d15.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #53](https://github.com/long-mathematics/swampland-conjectures/issues/53).

## What is settled

The question is whether infinite light charge orbits in Calabi–Yau degenerations yield infinitely many populated stable one-particle states. For BPS states the answer is no in general, and yes for the distinguished orbit at large volume.

- **Theorem 1.** Every Calabi–Yau threefold with h¹¹ ≥ 2 has infinite light orbits of D2–D0 charges in which no member is the charge of a limit semistable object. The curve class β and −β are both not effective.
- **Theorem 2.** For kL very ample, every charge (0, 0, k²L², n) is the charge of a sheaf that is limit stable for all B and all ample ω. This is the orbit of the seed N²a₀ used in the distance conjecture.
- **Theorem 3.** The enumerative index of D2–D0 charges is constant on orbits. This follows from Theorem 6.16 of [Joyce and Song](https://arxiv.org/abs/0810.5645v6).
- **Theorem 4.** For type IIA on K3 × E the orbit of the Mukai vector (1, 0, 3) is infinite and light when E becomes large. It contains no BPS state at any point of the moduli space, because v² = −6 < −2.

## Limits

- A stable non-BPS particle with an empty charge is not excluded.
- In Theorems 1 and 2 the large volume chamber can depend on the charge. Theorem 4 has no such restriction, but K3 × E has holonomy SU(2).
- Theorem 2 gives nonempty moduli spaces of stable sheaves and not a nonzero index.
- Limits without a large volume description, such as K-points, are not covered.
- [Grimm, Palti and Valenzuela](https://arxiv.org/abs/1802.08264v2) assume one BPS state in the orbit. The theorems do not contradict their argument. They show that the assumption is needed.

## Points to check first

1. **Physical input.** BPS states near large volume are identified with the limit stable objects of [Toda](https://arxiv.org/abs/0803.2356v3).
2. **Heart.** An object of the perverse heart with ch₀ = ch₁ = 0 is a sheaf with support of dimension at most one.
3. **Seed.** At large volume N²a₀ has curve class L².
4. **Theorem 4.** A purely electric primitive charge has half-BPS states only if v² ≥ −2. This uses the heterotic dual.

## Checks and prior work

`verify_d15.py` needs sympy and takes a few seconds. For four intersection forms it checks the weight filtration, the orbits, the signs of the pairings with nef classes, and the curve class of N²a₀. For K3 it checks the invariance of v² and the coefficients of 1/η²⁴. It does not test the statements about stable objects.

[Palti](https://arxiv.org/abs/2107.01539v1) already notes for one hypersurface that wrapping numbers of opposite sign give no BPS state and that not all electric charges are populated. A search on alphaXiv on 27 December 2026 and a reading of the papers above found no statement for whole orbits as in Theorems 1, 2 and 4. The search was not exhaustive.

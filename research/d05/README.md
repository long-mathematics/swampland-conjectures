# D05 · Tower scalar weak gravity conjecture

27 December 2026 · Christopher D. Long · [PDF](../../papers/tower-scalar.pdf) · [TeX](../../papers/tower-scalar.tex) · [Program](verify_d05.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09909v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. The general conjecture remains open. External review is pending in [issue #45](https://github.com/long-mathematics/swampland-conjectures/issues/45).

## What is settled

The conjecture ([Etheredge et al.](https://arxiv.org/abs/2206.04063v1), [Etheredge](https://arxiv.org/abs/2308.01331v1)) says that at every point of moduli space the closed convex hull of the vectors −∇log m of the towers contains the ball of radius 1/√(d−2).

- **Theorem 1.** This holds in the vector multiplet directions for M-theory on every smooth projective Calabi–Yau threefold with h²⁰ = 0, at every interior point of the extended Kähler cone. The towers are M2-branes on classes q such that every multiple mq contains an irreducible holomorphic curve.
- **Theorem 2.** The squared radius is the infimum of 1/(3(1−θ)) with θ = (t·D²)(t³)/(t²·D)² over an explicit cone of divisors. On the Kähler cone of a threefold with a K3 or abelian fibration the radius 1/√3 cannot be increased, even if all holomorphic curves are used.
- **Proposition 3.** Within one Kähler cone, two different emergent string boundaries always bound a decompactification face. A proof of this was asked for in section 5.1 of [Etheredge et al.](https://arxiv.org/abs/2206.04063v1) The symmetric flop with 64 curves shows that the restriction to one cone is needed.
- **Proposition 4.** In F-theory on a rational surface the strings from D3-branes on curves satisfy the analogous statement with radius 1/2 in the tensor multiplet directions.

The proof of Theorem 1 is short. If the supremum of −q·v/(q·t) is s, then D = v + st is nonnegative on all tower classes. The curves from pairs of ample divisors make D pseudo-effective. The curves in prime divisors E give t·D·E ≥ 0. Taking E = D gives t·D² ≥ 0, and this is s² ≥ |v|²/3.

## Limits

- Hypermultiplet directions are not covered. The M2-brane masses do not depend on them.
- The towers are given by holomorphic curves. Nonzero quantum BPS indices are not proved.
- The statement is pointwise. It does not give one tower for a whole geodesic (D07), and by itself it does not imply the distance conjecture (D01).
- Other compactifications and dimensions remain open.

## Points to check first

1. **Normalization.** The metric is −½∂²log(t³) at fixed volume, with action ½∫(R − G ∂t∂t). It gives |α|² = 4/3 for a Kaluza–Klein tower and 1/3 for the emergent string.
2. **Movable curves.** Theorem 1 uses the duality between the pseudo-effective cone and the cone of movable curves of [Boucksom, Demailly, Păun and Peternell](https://arxiv.org/abs/math/0405285).
3. **Curves in rigid divisors.** Lemma 5(ii) needs an irreducible curve in every multiple of A·E on a possibly singular prime divisor E. This is Bertini's theorem for irreducible surfaces.
4. **Flop walls.** There t is nef and big but not ample. Theorem 1 uses only that t is nef, big and positive on t²·E for every prime divisor E.

## Checks

`verify_d05.py` uses exact rational arithmetic and takes about 12 seconds. It tests Theorem 1 at 4000 random points and directions in each of six geometries, among them both phases of one flop. It also checks the slope formula, equality for K3 fibrations, the flop with 64 curves, the normalization, and Proposition 4 for eight Hirzebruch surfaces and four del Pezzo surfaces. These tests take the cones of the examples as input. They do not test Lemma 5.

Searches on alphaXiv, OpenAlex (titles of the 24 works citing 2308.01331) and the web on 27 December 2026 found no earlier proof. They were not exhaustive.

# D06 · Dense infinite-distance directions

27 December 2026 · Christopher D. Long · [PDF](../../papers/dense-directions.pdf) · [TeX](../../papers/dense-directions.tex) · [Program](verify_d06.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #47](https://github.com/long-mathematics/swampland-conjectures/issues/47).

## What is settled

[Etheredge](https://arxiv.org/abs/2308.01331v1) conjectures that at every point of moduli space the directions of geodesics going to infinite distance are dense. He states this for maximal supergravity "and possibly more theories". [Baines et al.](https://arxiv.org/abs/2508.18401v1) proved it for locally symmetric spaces. It fails for M-theory on Calabi–Yau threefolds.

- **Theorem 1.** If D³ > 0 for all nonzero classes D in a fundamental cone of Kähler classes, the vector multiplet moduli space has finite diameter. No geodesic in it goes to infinite distance.
- **Example (a).** The complete intersection (1,1),(1,1),(2,2) in P³ × P³. Both ends of the Kähler cone are symmetric flops. The moduli space is an interval of length 2.1465, all geodesics are complete, and no boundary convention is needed.
- **Example (b).** A small resolution of a sextic in P(1,1,1,1,2). A P² shrinks at one end and a del Pezzo surface of degree two at the other. The length is 1.2389.
- **Theorem 3 (full moduli space).** For P(1,1,1,6,9)[18], half of all directions at every point, hypermultiplets included, reach the end where a P² shrinks after a finite length. If geodesics are not continued past this boundary, the conjecture fails for the full moduli space.
- **Proposition 4.** With reflection at boundaries, density in one factor is enough for the product. If the vector factor has finite diameter, the full question is equivalent to the one for the hypermultiplet space.

The tower scalar weak gravity conjecture (D05) still holds in the vector multiplet directions of these theories. So density of directions is not necessary for it.

## Limits

- With geodesics reflected at finite-distance boundaries, no failure is shown for the full moduli space. This case needs the hypermultiplet metric.
- The result does not affect maximal supergravity or other locally symmetric moduli spaces.
- Tower alignment (D07) is not tested. In the examples of Theorem 1 it is an empty condition in the vector factor.

## Points to check first

1. **Definition of moduli space.** The quotient by birational automorphisms is used, as in [Brodie et al.](https://arxiv.org/abs/2104.03325v1) In the marked space of example (a) both directions go to infinite distance.
2. **Movable cones.** In (a) the nef cone is a fundamental domain. In (b) and in Theorem 3 all outer walls contract a divisor or give a fibration.
3. **Boundary in Theorem 3.** The contracted P² gives C³/Z₃, which has no deformations, so no Higgs branch starts there.
4. **Action on hypermultiplets in (a).** The covering involutions act as −1 on H³ and fix the complex structure.

## Checks

`verify_d06.py` needs sympy and mpmath. It derives the cubic forms from the ambient spaces and checks the flops, the shrinking divisors, positivity and the slice metric exactly. The lengths are numerical.

That dualities make infinite flop chains finite was known from [Brodie et al.](https://arxiv.org/abs/2104.03325v1), and the ends for two parameters are classified in [their second paper](https://arxiv.org/abs/2108.10323v2). The relation to this conjecture appears to be new. Searches on alphaXiv, OpenAlex (titles of the 24 works citing 2308.01331) and the web on 27 December 2026 found no earlier counterexample. They were not exhaustive.

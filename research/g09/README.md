# G09 · Geodesics at infinite distance

27 December 2026 · Christopher D. Long · [PDF](../../papers/infinite-distance-geodesics.pdf) · [TeX](../../papers/infinite-distance-geodesics.tex) · [Curve counts](curve_counts.py) ([output](curve_counts.txt)) · [Two-modulus geodesics](two_moduli.py) ([output](two_moduli.txt))

**Status.** Draft, not submitted. The argument, programs and text were produced by Claude (Anthropic). No human has independently checked the proof. External expert review is pending. The first counterexample uses the [G10 theorem](../g10/README.md), which has the same status.

## What is settled

[Raman and Vafa](https://arxiv.org/abs/2405.11611v3), Conjecture 2′: two marked points asymptotically at infinite distance from the interior are joined by at most one geodesic. Two counterexamples are given.

1. **Product (Theorem 1).** The moduli space of a four-dimensional theory with eight supercharges is locally a product. The mirror quintic pair of G10 is held fixed in the vector factor and moved to weak coupling in the hypermultiplet factor. The distance from the interior tends to infinity along every path. This refutes the conjecture as stated.
2. **Vector multiplets only (Theorems 3 and 4).** Nonuniqueness holds near every conifold divisor satisfying (C1)–(C3), with any number of moduli. In type IIA on the complete intersection of bidegrees (1,1) and (1,4) in P¹×P⁴ such a divisor reaches infinite distance.

## Limits

- In the second example every path that approaches the limit point has infinite length, and lengths of paths inside a fixed neighborhood tend to infinity. A shorter route through other infinite-distance limits is not excluded. The first example has no such gap.
- Someone may read Conjecture 2′ as a statement about vector multiplet spaces alone, or about pairs separated in the direction that goes to infinity. The first example does not address those readings. The second addresses the first of them, with the limit above.
- Five-dimensional theories have no instanton terms at a flop wall. Nothing is claimed there, or for more than eight supercharges, or about contractibility (G08).

## Points to check first

1. **Stability (Lemma 7).** Errors grow by a constant factor per dyadic annulus. There are only about log(1/η) annuli, so the total factor is a power of 1/η, while the perturbation is exponentially small in 1/η.
2. **Normal form (Lemma 5).** The mixed metric coefficient has a nonzero limit and must be removed by a linear change of the coordinates along the divisor. Otherwise it is suppressed only by a power of η.
3. **Sweep bounds (Lemma 6).** The target angle lies between the values at starting angles η⁴ and η², which differ at order η² log(1/η).
4. **Prepotential at the flop wall (Lemma 8).** Uses finiteness of curve classes in each degree on both sides of the flop, and the discriminant.
5. **Distance (Theorem 4).** Uses Theorem 3.1 and the length inequality of Monnee's 2026 preprint.

## Checks

- Intersection numbers 5, 4, 0 and Euler number −168 were computed separately with computer algebra. So was the discriminant parametrization.
- `curve_counts.py` (exact rational arithmetic) gives 16 curves in degree 0, and polynomials in degrees 1 and 2 with sums 2875 and 609250, the quintic numbers.
- `two_moduli.py` integrates the full two-modulus metric at Im t₂ = 2, 10 and 30. It finds a pair of geodesics with equal end points in each case. The coefficient of the logarithm agrees with 16/(πE). Floating point, not part of the proof.

A search on alphaXiv, OpenAlex and the web on 27 December 2026 found no earlier counterexample. It was not exhaustive.

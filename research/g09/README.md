# G09 · Geodesics at infinite distance

27 December 2026 · Christopher D. Long · [PDF](../../papers/infinite-distance-geodesics.pdf) · [TeX](../../papers/infinite-distance-geodesics.tex) · [Curve counts](curve_counts.py) ([output](curve_counts.txt)) · [Two-modulus geodesics](two_moduli.py) ([output](two_moduli.txt))

**Status.** Draft, not submitted. The argument, programs and text were produced by Claude (Anthropic). No human has independently checked the proof. An [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/32) found two gaps in an earlier version. One is repaired and the other is stated as an assumption below. No human has reviewed the proof. The first counterexample uses the [G10 theorem](../g10/README.md), which has the same status.

## What is settled

[Raman and Vafa](https://arxiv.org/abs/2405.11611v3), Conjecture 2′: two marked points asymptotically at infinite distance from the interior are joined by at most one geodesic. The draft gives one counterexample that rests on two standard assumptions, and one without these assumptions whose distance estimate is local. It has no counterexample to the global statement that is free of assumptions, so the catalog lists G09 as partial.

1. **Product (Theorem 1).** The mirror quintic pair of G10 is held fixed in the vector factor and moved to infinity in the hypermultiplet factor. This refutes the conjecture if the moduli space is globally a quotient of a product and the hypermultiplet factor has infinite diameter. Supersymmetry gives the product locally. Neither assumption is proved here.
2. **Vector multiplets only (Theorems 3 and 4).** Nonuniqueness holds near every conifold divisor satisfying (C1)–(C3), with any number of moduli. In type IIA on the complete intersection of bidegrees (1,1) and (1,4) in P¹×P⁴ such a divisor reaches infinite distance.

## Limits

- In the second example every path that approaches the limit point has infinite length, and lengths of paths inside a fixed neighborhood tend to infinity. A shorter route through other infinite-distance limits is not excluded. The first example has no such restriction but needs the assumptions above.
- Someone may read Conjecture 2′ as a statement about vector multiplet spaces alone, or about pairs separated in the direction that goes to infinity. The first example does not address those readings. The second addresses the first of them, with the limit above.
- Five-dimensional theories have no instanton terms at a flop wall. Nothing is claimed there, or for more than eight supercharges, or about contractibility (G08).

## Points to check first

1. **Stability (Lemma 7).** Errors grow by a constant factor per dyadic annulus. There are only about log(1/η) annuli, so the total factor is a power of 1/η, while the perturbation is exponentially small in 1/η.
2. **Normal form (Lemma 5).** The mixed metric coefficient has a nonzero limit and must be removed by a linear change of the coordinates along the divisor. Otherwise it is suppressed only by a power of η.
3. **Sweep bounds (Lemma 6).** The target angle lies between the values at starting angles η⁴ and η², which differ at order η² log(1/η).
4. **Prepotential at the flop wall (Lemma 8).** Uses invariance of Gromov–Witten invariants under the flop and an ample class on the flop, which bound the degree in J₁ by a multiple of the degree in J₂.
5. **Distance (Theorem 4).** Uses the explicit leading metric at the crossing.

## Checks

- Intersection numbers 5, 4, 0 and Euler number −168 were computed separately with computer algebra. `crossing_metric.py` ([output](crossing_metric.txt)) compares the leading metric at the crossing with numerical derivatives.
- `curve_counts.py` (exact rational arithmetic) gives 16 curves in degree 0, and polynomials in degrees 1 and 2 with sums 2875 and 609250, the quintic numbers.
- `two_moduli.py` integrates the full two-modulus metric at Im t₂ = 2, 10 and 30. It finds a pair of geodesics with equal end points in each case. The coefficient of the logarithm agrees with 16/(πE). Floating point, not part of the proof.

A search on alphaXiv, OpenAlex and the web on 27 December 2026 found no earlier counterexample. It was not exhaustive.

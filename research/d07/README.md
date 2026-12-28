# D07 · Tower alignment

28 December 2026 · Christopher D. Long · [PDF](../../papers/tower-alignment.pdf) · [TeX](../../papers/tower-alignment.tex) · [Program](verify_d07.py) · [Output](output.txt) · [Figure](figure.py)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the derivation. External review is pending in [issue #61](https://github.com/long-mathematics/swampland-conjectures/issues/61).

## What is settled

[Etheredge](https://arxiv.org/abs/2308.01331v1) conjectures that along every geodesic going to infinite distance one fixed tower has −d log m/ds ≥ 1/√(d−2) at every point. He states this for maximal supergravity "and possibly more theories" and tests it in ten and nine dimensions. A geodesic counts as an infinite distance geodesic if the length D(s) of the shortest path back to its starting point tends to infinity.

- **Theorem 1.** In nine dimensions all geodesics with an aligned BPS tower are determined. The conjecture fails when the shape of the torus moves toward an irrational boundary point and −1/(2√2) < cos θ < 5√2/8, where cos θ ≠ 0 is the velocity of the volume modulus. This is a fraction 7√2/16 ≈ 62% of all directions at every point. For 7√2/24 ≈ 41% no tower of any kind is aligned.
- **Theorem 2.** For 4 ≤ d ≤ 8, and for the heterotic string on T^k with 1 ≤ k ≤ 5, there are such geodesics with D(s) = s cos θ + O(1) for every θ between 0 and π/2. The string coupling goes to zero while the torus runs around a closed geodesic.
- **Theorem 3.** For 4 ≤ d ≤ 9 the conjecture is true in maximal supergravity for all geodesics that are eventually shortest paths. The rate of the aligned tower is constant on the whole geodesic.
- **Proposition 4.** If all towers have |∇ log m| ≤ L, an aligned tower needs D(s) ≥ s/(L√(d−2)) − C.

The weak and the strong form of the conjecture fail by the same examples. The distance conjecture is not affected, because it uses D(s) and not s. The test in Section 6 of the original paper lists only geodesics with a rational end point or constant shape.

## Limits

- For states without gauge charge, and for the heterotic string, the counterexamples use the standard spectrum: no massive state is lighter, up to a constant, than the string scale at weak coupling or the Kaluza–Klein scale of a large torus of bounded shape. For charged states in maximal supergravity the BPS bound is enough.
- For √2/3 ≤ cos θ < 5√2/8 in nine dimensions only BPS towers are excluded.
- Theorem 3 is for maximal supergravity. Other moduli spaces, including those with eight supercharges, are not treated.
- Version 1 of the original paper on the arXiv was used. The journal version, JHEP 01 (2024) 122, could not be read.

## Points to check first

1. **Definition.** Definition 3 of the original paper asks only that D(s) tends to infinity. A reader who requires a shortest path is in the case of Theorem 3.
2. **Theorem 1.** For an irrational end point every Kaluza–Klein charge has the limiting rate (3/√14) cos θ − (1/√2) sin θ.
3. **Theorem 2.** The upper bound D(s) ≤ s cos θ + C from the closed geodesic, and the lower bound from the string tension.
4. **Theorem 3.** The use of Theorem 10.18 of [Ji and MacPherson](https://doi.org/10.5802/aif.1893), and the rational highest weight line in the top weight space.

## Checks

`verify_d07.py` needs sympy and numpy and takes a few seconds. Thresholds, the closed geodesic and the weight tables for d = 4 to 8 are exact. The classification in nine dimensions and the constant rate for SL(5) are also tested on random examples. `figure.py` draws the figure and needs matplotlib.

[Baines et al.](https://arxiv.org/abs/2508.18401v1) proved the distance conjecture and the density of directions for locally symmetric spaces and use eventually shortest geodesics [throughout](https://arxiv.org/abs/2605.26212v1). In the parts read they cite the alignment conjecture but do not discuss it. Searches on alphaXiv and OpenAlex on 28 December 2026 found no earlier counterexample. They were not exhaustive.

Earlier notes in this repository verify alignment for [straight radial geodesics](../towers.md) in one chamber. This agrees with Theorem 3.

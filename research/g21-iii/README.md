# G21 III · Certificate for the Kummer threefold

These files accompany *A rigid Calabi–Yau threefold with nonreal graviphoton invariant* by Christopher D. Long. Two three-cycles have absolute intersection four. Their periods generate an index-four sublattice. All seven possible full lattices have nonreal modular invariant.

## Required computation

From this directory run the following command with Python 3.9 or later, with assertions enabled. Only the standard library is needed.

```sh
python3 verify_g21.py
```

The script encloses the algebraic parameter by Rouché's theorem, checks the geometry of the base loops, computes transport and product integrals with integer ball arithmetic, checks the trace and basis tests, and verifies the cycle labels and vertex sum. It certifies a distance of less than $10^{-9}$ from $(40113893+595097293i)/10^9$ for the period ratio. Both the length obstruction and the seven modular reductions are checked. The index calculation uses the geometry and topology in the paper.

See [the complete log](certificate.txt). Printed centers are rounded. Each internal error radius refers to the exact stored dyadic center. All acceptance decisions are integer comparisons.

## Additional checks

```sh
python3 verify_g21.py --refine
python3 check_identities.py
python3 check_elliptic_integrals.py
```

- [Refined run](refined.txt). The same interval method with a different subdivision, 376 fractional bits and degree 56 in place of 320 and 48.
- [Symbolic check](check_identities.py). The matching and discriminant identities, exact differential and two vertex contributions. This reuses the main script's labels.
- [Independent method](check_elliptic_integrals.py) and [log](elliptic.txt). This uses complete elliptic integrals and Gauss–Legendre quadrature on different paths, with no Taylor transport from the verifier. Continuation by nearest integral basis is a numerical consistency check. Given the monodromies, the chord intersections on the entire integral graph kernel are exact. Its pairing has nonzero Smith factors 4 and 4. This makes no saturation claim for the image in middle homology.

The recorded environment used CPython 3.12.16, SymPy 1.14.0 and mpmath 1.3.0. Only the last two optional scripts require external packages. The source and output have undergone independent AI checks. The geometric argument requires separate mathematical review.

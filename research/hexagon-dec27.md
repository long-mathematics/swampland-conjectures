# Nine Swampland manuscripts submitted to Hexagon

Christopher D. Long · 27 December 2026 in New York · 28 December, 03:03–03:05 UTC

Hexagon issued nine first-version receipts. All nine reached **Under review** after compilation. The identifiers below are reserved and links may remain inactive until publication. A submission receipt establishes neither correctness nor priority. All nine use CC BY 4.0 and declare primarily AI-generated text and no parts checked and understood by a human. Individual manuscripts describe AI contributions.

[Manuscript commit](https://github.com/long-mathematics/swampland-conjectures/commit/209798ce7b746c34c761c1e0b497404da46498d2) · [Reference inventory](hexagon-dec27-references.tsv) · [Earlier review of five papers](review-2026-12-27.md)

| Catalog | Paper | Hexagon | Files | References |
| --- | --- | --- | --- | ---: |
| G09 / D01 | [Fibre diameter and global Weil-Petersson distance in degenerations of Calabi-Yau manifolds](../papers/fibre-diameter.pdf) | [2612.09907v1](https://hexagonmath.org/2612.09907v1) | [TeX](../papers/fibre-diameter.tex) · [ZIP](../papers/fibre-diameter-source.zip) | 16 |
| D16 | [A finite list of light charges for all infinite-distance limits](../papers/finite-towers.pdf) | [2612.09911v1](https://hexagonmath.org/2612.09911v1) | [TeX](../papers/finite-towers.tex) · [ZIP](../papers/finite-towers-source.zip) | 9 |
| F12 | [BPS black holes and movable curves on Calabi-Yau threefolds](../papers/black-hole-cone.pdf) | [2612.09914v1](https://hexagonmath.org/2612.09914v1) | [TeX](../papers/black-hole-cone.tex) · [ZIP](../papers/black-hole-cone-source.zip) | 14 |
| F13 / F14 | [Holomorphic curves in interior black-hole charge directions of a Calabi-Yau threefold](../papers/curve-towers.pdf) | [2612.09908v1](https://hexagonmath.org/2612.09908v1) | [TeX](../papers/curve-towers.tex) · [ZIP](../papers/curve-towers-source.zip) | 11 |
| D05 | [A sharp convex hull bound for curve towers on Calabi-Yau threefolds](../papers/tower-scalar.pdf) | [2612.09909v1](https://hexagonmath.org/2612.09909v1) | [TeX](../papers/tower-scalar.tex) · [ZIP](../papers/tower-scalar-source.zip) | 11 |
| E04 | [The slope of the species scale in six and five dimensions](../papers/species-slope.pdf) | [2612.09915v1](https://hexagonmath.org/2612.09915v1) | [TeX](../papers/species-slope.tex) · [ZIP](../papers/species-slope-source.zip) | 8 |
| G10 | [Geodesics and shortest paths are not unique near a conifold point](../papers/conifold-geodesics.pdf) | [2612.09912v1](https://hexagonmath.org/2612.09912v1) | [TeX](../papers/conifold-geodesics.tex) · [ZIP](../papers/conifold-geodesics-source.zip) | 6 |
| G09 | [Geodesics are not unique at infinite distance in moduli space](../papers/infinite-distance-geodesics.pdf) | [2612.09916v1](https://hexagonmath.org/2612.09916v1) | [TeX](../papers/infinite-distance-geodesics.tex) · [ZIP](../papers/infinite-distance-geodesics-source.zip) | 13 |
| G05 | [A duality action that is not semisimple in six-dimensional supergravity](../papers/semisimple-duality.pdf) | [2612.09913v1](https://hexagonmath.org/2612.09913v1) | [TeX](../papers/semisimple-duality.tex) · [ZIP](../papers/semisimple-duality-source.zip) | 9 |

## Audit and priority

The review tested the following proof steps against alternative cases and compared the claims with the cited literature. It was an AI review. Searches were targeted and cannot rule out unpublished or unindexed precedents.

* **Fibre diameter.** The one-parameter estimate belongs to Li and Tosatti. The extension compares endpoint distance with log diameter across different relative rates and controls shortcuts in polarized moduli. The argument follows active divisors, so the largest radius can be irrelevant. Reversing endpoints in the Ricci segment estimate gives the factor $(2^m-2)/(m-1)$. Diagonal elliptic products test sharpness of the upper coefficient $\sqrt n$. The scalar eigenvalue bound concerns the unwarped Laplacian in a fixed polarization.
* **Light charges.** Monnee already discusses replacing an auxiliary vector by an integral charge. For the endpoint estimate the chosen charge pairs nontrivially with the limiting top line. The determinant comparison prevents cancellation in a weighted basis, and a common denominator bounds the coordinates of shortest vectors. Bounded branch choices matter for the exact finite lists. The invariant charge estimate allows winding. Optimality concerns the Hodge norm. Stability of particle states is open.
* **Black holes.** Lehmann and Xiao supply the cone correspondence and concavity, and Alim, Heidenreich and Rudelius the physical flow picture. The paper studies differentiability through flops and interior horizons of fixed-orientation, single-centre, two-derivative flows. The first exit has $r_0^2=\max_{B\in\overline{\mathrm{Eff}},\ h\cdot B=1}(-q\cdot B)$. The slice is compact. A supremum over primes need not be attained by a prime. The apex example has constant scalar and collapsing warp factor, invalidating a scalar-only test.
* **Curve towers.** Density results of Lehmann and Xiao and Wu leave the exact integral-ray question in this setting. The proof transfers complete intersections avoiding flop curves and clears denominators on finitely many local models. Adjunction gives $g(C_m)-1\le C_{K,H}(mN H\cdot q)^2$. Smooth connected representatives are interior results. On the Mori dream space boundary the objects are effective cycles with connected support.
* **Tower scalar bound.** The pointwise convex hull question comes from Etheredge and collaborators. Cone duality gives the sharp geometric radius $1/\sqrt3$ on the threefold vector slice, with finite approximations on compact chamber subsets. This argument neither counts BPS states nor treats hypermultiplet directions.
* **Species slope.** The input polynomials and proposed bound come from van de Heisteeg, Vafa, Wiesner and Wu. The anomaly norm changes sign at nine tensors. For the specified protected coefficient the six-dimensional violation starts at ten, with squared supremum $25/4$ in the 24-fivebrane example. The second five-dimensional phase gives $(2+3\varepsilon^2)^2/[3\varepsilon(24+\varepsilon)^2]$. This exceeds $1/3$ for $0<\varepsilon\le0.00694$. Alternative definitions involving light states require a separate argument.
* **Conifold.** The test of Raman–Vafa and Cecotti distinguishes geodesic multiplicity from equality of minimizing lengths. Comparing a chord of offset $L^{-2}$ with the radial integral before bounding the errors locates a tie at $\pi+\pi/(2L)+O(\log L/L^2)$. One minimizer goes through the tip. The assertion uses the completed marked vector factor.
* **Escaping geodesics.** The tangential perturbation and nodal smoothing estimates give short pairs beyond every fixed ball in the marked polarized quintic space. Global escape uses a Lipschitz observable on that space. The planar comparison is shared with the conifold paper. Paths through additional physical sectors are outside this theorem.
* **Duality.** Schoen and Grassi–Morrison provide the geometry. The application to the proposal of Delgado and collaborators uses the fixed nonzero null anomaly vector at nine tensors. Translation invariance excludes an invariant complement. The geometric identifications and the action on third cohomology matter for this interpretation. The inverse eighth-power cusp tail concerns only the tensor quotient.

## Sources and reproducibility

The inventory records 97 cited entries across the papers, including shared references. DOI metadata were compared with Crossref and preprint identifiers with arXiv. Six companion citations point to immutable repository copies, including earlier proofs actually used. The review checked the relevant claims in the main antecedents separately from identifier checks. It corrected pagination, supplied publication data, distinguished preprints from journal articles and included the erratum to Bakker–Klingler–Tsimerman. Every bibliography key is used and every citation resolves locally.

All nine extracted archives compiled with pdfLaTeX locally (70 pages total) and passed the Hexagon compile preview. The ZIPs include the paper, any required figure, and ancillary programs. The calculation scripts were run separately from compilation. Numerical tests illustrate the estimates and cannot certify universal statements. The supplied conifold figure was retained.

Run from the repository root to check the submitted ZIP files.

```sh
sha256sum -c research/hexagon-dec27.sha256
python3 research/check_dec27.py
```

For a fresh build, extract one ZIP into an empty directory and run `latexmk -pdf -halt-on-error` on its sole TeX file. The individual research folders contain the computational checks and background. This record supersedes earlier submission-status notes. Catalog classifications track mathematical scope separately from the moderation process.

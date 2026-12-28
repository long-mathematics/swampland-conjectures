# D07 · Tower alignment

**Failure and Recovery of Tower Alignment in Maximal Supergravity**

28 December 2026 · [Source ZIP](../../papers/tower-alignment-source.zip) · [Reference inventory](references.tsv) · [PDF](../../papers/tower-alignment.pdf) · [TeX](../../papers/tower-alignment.tex) · [Review request #61](https://github.com/long-mathematics/swampland-conjectures/issues/61) · [Initial version](https://github.com/long-mathematics/swampland-conjectures/tree/b6279d1e68dc07d61100b46d6f687b93f9524e96/research/d07)

**Review disposition — pass within the stated hypotheses.** Theorem 3 proves the corrected single-ray conjecture in maximal supergravity for $4\le d\le 9$. It requires no assumption on a neutral gap. The strongest two-ray version fails even with a minimizing first ray. Separately, the original single-ray assertion under the divergence definition has counterexamples under the stated spectrum hypotheses.

This is an independent AI review of the original Claude draft by OpenAI Codex, followed by a recheck of the revisions and new arguments by Codex. No human verification, separate referee for the additions, or journal submission is claimed.

## Hexagon submission

Hexagon received [2612.10240](https://hexagonmath.org/2612.10240) on 28 December 2026 at 11:23 UTC. Automated screening finished and PDF compilation succeeded. The receipt showed **ready for moderator review**. The link may remain inactive until publication. The receipt establishes submission only.

- Christopher D. Long · CC BY 4.0 · primarily AI-generated · human understanding declared as no parts.
- Primary subject math.MP, cross-listed in math.DS and math.DG. MSC 2020 codes 83E50, 53C22 and 37D40.
- [Deposited source at the manuscript commit](https://github.com/long-mathematics/swampland-conjectures/blob/c098165790474649da17dec64051862e3fb51e9d/papers/tower-alignment-source.zip). The archive downloaded from the receipt was byte-for-byte identical. Extract the two files together and run pdfLaTeX on the main file until the references stabilize. The local build produced ten pages with one figure and eight references.
- The Hexagon source-package digest identifies the package as recorded by the service. The separate ZIP digest is for the original uploaded bytes.

| Item | SHA-256 |
| --- | --- |
| Hexagon source package | `6fa5d34121489eff05d4851d5f56f7341e05c4a8d479b6d251054b3ae43375a1` |
| Uploaded ZIP | `4a5c0a82ec7ca0d417c527880218f5e7590308cc9b7f4dabf07945ad609ec4c1` |
| TeX | `e5b0117b22ffdfa14477aba412d8235dd3d577ecea85c22b6db368d4a1a23f60` |
| Figure | `60dc0b24276641065934a38441a1d13e292ff3fd66f1e8c4598035be973d0b72` |

## Audit of the revised statements

| Result | Disposition | Key dependency |
| --- | --- | --- |
| 1. Nine dimensions | Exact BPS classification. Failure fraction $7\sqrt2/16$ | Fixed transported charges and the toroidal BPS formula |
| 1(3). All towers | Lower bound $7\sqrt2/24$ on failure fraction | Neutral comparison (A) at compact returns |
| 2. Periodic examples | $D(s)=cs+O(1)$ for each $0<c<1$ in dimensions 4–8. Charged exclusion holds in maximal theories | Rational radial ray and central charge inequality. Extra sectors need (A) |
| 2. Heterotic extension | Tree-level return estimate, with (A) for remaining sectors of the exact spectrum | Fixed Narain phase and projected orbifold geodesics |
| 3. Eventually minimizing rays | Constant half-BPS rate throughout the ray | Full integral Chevalley group, standard KK spectrum and exact BPS masses |
| 4. Slow escape | No eventually positive constant rate, even for a ray in the regular locus | Uniform lower bound on each compact set (K). No assumed asymptotic decay law |
| 5. Strong alignment | Geometric disproof in dimension nine | Vanishing distance to the other ray in Definition 4 |

### Attempts to break the argument

1. **Change the quantifiers.** The [journal version of Etheredge](https://doi.org/10.1007/JHEP01%282024%29122), Definitions 3–4, equations (4.1)–(4.2), pp. 14–15 and Section 6, was checked directly. Definition 3 imposes divergence of shortest distance from the start. Equation (6.5) misses nonzero volume drift with an irrational shape endpoint. Allowing a newly selected lightest charge at every point would change the alignment assertion. The weak version still requires a fixed tower on a tail.
2. **Vertical rays, mixed charges and equality.** In the vertical chart $q=0$ is the exceptional momentum toward infinity. Before squaring the irrational-endpoint inequality one needs $3c\ge\sqrt2$, which removes the spurious root. Both thresholds for BPS alignment are included. A charged non-BPS state is bounded below by the sum of the positive central-charge contributions. At zero drift an irrational endpoint gives compact returns and is outside the divergent class. The smaller all-tower interval is strict. The comparison leaves $[\sqrt2/3,5\sqrt2/8)$ open for neutral towers.
3. **Shortcuts and enhanced symmetry.** Comparing a circuit to the radial ray inside the full quotient and using [Ji–MacPherson, Proposition 10.5](https://doi.org/10.5802/aif.1893) controls shortcuts. The earlier string-charge Lipschitz argument is unnecessary. In the heterotic case a compact circuit can approach a massless enhancement wall. At exactly one repeated phase, bounded perturbative mass bounds a positive definite lattice norm and both oscillator numbers by [Font et al., (2.6)–(2.8)](https://arxiv.org/abs/2007.10358). This proves a gap strictly above zero at that phase. Extrapolation to all exact states remains an input. The heterotic circle example uses the orbifold convention at mirrors.
4. **The corrected conjecture.** [Ji–MacPherson, Theorem 10.18](https://doi.org/10.5802/aif.1893) applies to eventually minimizing rays, also with torsion. For a product, shortening a moving factor would shorten the product. After refinement to a rational Borel the flag extends over the integers by properness, and the split Borel torsor is trivial by the torus and additive filtrations. This supplies an integral duality and a physical KK tower. Rational points alone would not prove population. On a wall the highest eigenspace may be multidimensional, but the Levi preserves it and the radical acts trivially. The exact dressed-vector identity extends to all times on the lift. The radius computation checks all charged weights on each extreme ray, independently of the inverse-Cartan computation. For dimension nine the pure-shape rational case and constant-shape cases are included. A finite-index duality group with multiple cusp orbits would need its own population argument.
5. **Ambient escape.** A divergent subspace trajectory could in principle acquire compact returns after extra identifications. Here a short vector in either root factor yields a short integral adjoint vector in the ambient lattice by $w\mapsto ww^{\mathsf T}J$. The other factor commutes, and the ambient adjoint minimum is invariant. No proper embedding of the product quotient is presumed.
6. **Gaps between return times.** The next denominator of the same factor is indexed by $j+2$. Using the wrong neighbor leaves the interval endpoints unprotected. The two half-interval estimates in Section 5 cover all times. On the whole interval both shapes are in the prescribed enlargement of the compact core by comparison to opposite endpoints. The compact sets and gap thresholds are fixed before the continued fractions. The scale index can stay fixed over arbitrarily many steps, so arbitrarily fast deterioration of the compact gap is allowed. The conclusion is a full limit, stronger than a subsequence obstruction. Enlarging the compact sets by one before selecting thresholds protects the perturbation off orbifold strata.
7. **Strong version.** A shape moving at positive speed cannot converge to a regular interior point, since the tail would lift into a bounded ball. No second ray from a different shape can approach the first constant-shape ray in the sense of Definition 4. Replacing vanishing separation by bounded separation removes this obstruction.
8. **Figure and conventions.** The envelope in Figure 1 increases just before a charge switch, although its trend decays. The caption now states this distinction. The golden axis meets an elliptic point. A second axis of discriminant 77 avoids both elliptic orbits of the modular surface. The general Lipschitz argument requires a duality-invariant family of global branches. The compact-gap argument requires consistent physical normalization of the tested scales.

## Priority review

Targeted searches on 28 December 2026 used alphaXiv, OpenAlex, web and journal searches including arXiv, Hexagon and Zenodo, and comparison with the neighboring repository papers on D05, D06, D16 and G09. Search topics included tower alignment and its weak and strong versions, winding, irrational endpoints, divergent geodesics, slowly escaping trajectories on products, and the sharpened distance conjecture. This search is non-exhaustive.

- **Prior results used directly.** [Etheredge](https://doi.org/10.1007/JHEP01%282024%29122) supplies the conjectures, the rational directions and the nine-dimensional mass formula. [Ji and MacPherson](https://doi.org/10.5802/aif.1893) classify eventually minimizing rays. [Baines, Collazuol, Fraiman, Graña and Waldram](https://arxiv.org/abs/2508.18401v1) already give the general-representative exponential formula in (5.11)–(5.12), beyond the canonical ray. Their [follow-up](https://arxiv.org/abs/2605.26212v1) develops the weight-polytope analysis. Theorem 3 is presented as a specialization with explicit charge choice and chamber calculation. We make no separate priority claim for the exponential identity or the rates.
- **Dynamics.** [Cheung, §3](https://arxiv.org/abs/math/0608002) already gives the continued-fraction divergence criterion. [An, Guan, Marnat and Shi](https://doi.org/10.1016/j.aim.2021.107910) treat divergence on products more generally. The application here chooses the schedule from the spectral bounds, proves ambient escape, and converts this to a failure of alignment.
- **What was not located.** No earlier source was found giving the same angular classification and fractions, the two-ray objection under Definition 4, or these applications of periodic and slow escape to Etheredge’s conjectures. This is a search result, not proof of priority.

## Reproduction

Run from the repository root with Python 3, SymPy and NumPy. Use Tectonic with the tracked figure. Regenerating the figure separately requires Matplotlib.

~~~sh
python3 research/d07/verify_d07.py
python3 research/d07/check_revision.py
python3 build.py
(cd papers && tectonic tower-alignment.tex)
~~~

- [Original program](verify_d07.py) and [output](output.txt) cover thresholds, the golden axis, Cartan data, 3,991 sampled directions retained after the threshold filter, a torus sample and 200 rational SL(5) examples.
- [Revision program](check_revision.py) and [output](revision-output.txt) independently test the sign branches, vertical formulas, figure slope, discriminant obstruction, 25 chamber rays, the integral adjoint map and three finite continued-fraction schedules of 96 gaps each. The schedule checks certify gap bounds with rational Taylor enclosures and test the adjacent half-interval estimates on finite prefixes.
- [Figure source](figure.py) and [tracked figure](../../papers/tower-alignment-figure.pdf).

These checks exercise identities and examples. The infinite-time arguments and the stated physical inputs are evaluated separately in the text.

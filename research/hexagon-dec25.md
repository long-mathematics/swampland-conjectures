# G21, F07 and F03 · Final checks and Hexagon deposits

[G21 I bibliography revision and checks](hexagon-bibliographies.md) · 26 December 2026

Hexagon received three separate submissions on 25 December 2026, Eastern time. The receipts report processing. Publication requires subsequent compilation and moderator approval. Identifier links may be unavailable until approval. The PDFs here are local pdfLaTeX builds from the uploaded TeX. Each ZIP contains one source file plus checks under `anc/`.

| Paper | Hexagon | Receipt in UTC on 26 December | Files |
| --- | --- | --- | --- |
| G21 · Reality of the graviphoton modular invariant for finite quotients of abelian threefolds | [2612.08092](https://hexagonmath.org/2612.08092) | 02:31 | [PDF](../papers/graviphoton-quotients.pdf) · [TeX](../papers/graviphoton-quotients.tex) · [Upload](../papers/graviphoton-quotients-source.zip) |
| F07 · An exact Hodge curve through the rank-415 Fermat sextic flux | [2612.08093](https://hexagonmath.org/2612.08093) | 02:32 | [PDF](../papers/fermat-curve.pdf) · [TeX](../papers/fermat-curve.tex) · [Upload](../papers/fermat-curve-source.zip) |
| F03 · A projected self-dual locus beyond the real exponential field | [2612.08094](https://hexagonmath.org/2612.08094) | 02:32 | [PDF](../papers/projected-flux.pdf) · [TeX](../papers/projected-flux.tex) · [Upload](../papers/projected-flux-source.zip) |

Christopher D. Long is the sole contributor. Each deposit uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), primary subject math.AG, primarily AI-generated text and the declaration of no parts checked and understood by a human. The assessments below are internal AI reviews. They do not establish priority, give proof-assistant certification or substitute for peer review.

## Final adversarial review

The [review baseline](https://github.com/long-mathematics/swampland-conjectures/tree/c5a80ab6764e891b9ac10ae6932582257b9abee7) contains the earlier formulations and separate independent calculations. This pass rechecked proof dependencies and reran the six programs directly from the upload archives. All three sources compiled locally and on Hexagon's private preview service. The 38 bibliography entries are all cited. The paper references give exact titles, identifiers and the relevant results. The comparisons used public preprints, publisher records, indexed searches and the project's own prior work. They cannot exclude unindexed or equivalent statements under other terminology.

### G21

[Detailed referee report](referee-g21.md). The central risk is replacing a period lattice by a rationally equivalent one. The revised proof lifts integral cycles by the degree-one projection formula. The endomorphisms have to fix the affine translations modulo the actual lattice. In particular the order-three denominator in the reducible case comes only from an odd kernel, so it cannot combine with a nonzero 2-primary translation image. In the fixed-curve test it is the component stabilizer inside the centralizer that matters. The norm identity supplies a fixed point even after translation. The independent arithmetic check exhausts 56,632 subspaces, finds six normalized modules and checks the cohomological actions for 378 cocycles on four representative lattices. The proof itself treats all cocycle classes by hand.

[Cecotti–Vafa, equation (6)](https://arxiv.org/pdf/1808.03483#page=5) is the target. [Yasuda, Theorem 1.5](https://arxiv.org/pdf/math/0110228#page=3) supplies the orbifold comparison. [Roan, Theorem 1](https://arxiv.org/pdf/math/0407193#page=7) covers the two special cyclic examples. [Gleißner–Kotonski, Theorem 1.1](https://arxiv.org/pdf/2204.01414#page=2) imposes a nonempty finite fixed locus after removing translations. The potential contribution is the common conclusion for integral periods with arbitrary finite linear image, including fixed curves. General rigid threefolds and the broader physical conjecture remain open.

### F07

[Detailed referee report](referee-f07.md). Reconstructed the determinants in the original coordinates, including the permutation sign and the additional sign of the type-three classes. The signed geometric degree is $-27$, the socle coefficient is $-1305$ and $Q=435/4$. Rank 415 follows from reduction modulo 1009 and eleven independent exact null vectors. Testing the restricted potential alone would fail because it vanishes identically on the slice. Of 426 ambient derivatives, 49 have active coefficients. The lower-half-plane pole cancels for every odd power in the contour argument. The gamma normalization gives the factor $-i$, consistent with the separate Taylor check through order 20. The transverse minor is $-1$ after a common scaling. It gives the reduced graph on the slice, leaving ambient dimension one to eleven.

The [parent witness](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/papers/physical-tadpole.tex) predates the curve. [Villaflor Loyola](https://arxiv.org/abs/1812.03964) supplies the cycle formulas. The invariant-class example uses prior [rank](https://arxiv.org/abs/2009.11873) and [smoothness](https://arxiv.org/abs/2104.14845) results. The new comparison includes the rStation papers on finite jets, isolated schemes and independent monomials, cited in the paper as related reports. The result for this mixed class concerns an all-orders curve with dependent coefficients. It leaves other fluxes and the general tadpole question open.

### F03

[Detailed referee report](referee-f03.md). In primitive rank 42 the three sectors have ranks 2, 24 and 16. The two excluded sectors contribute positive self-dual squares divisible by four. This rules out other integral labels filling out the projected slice. The limit defining exponential uses the differentiated nome expansion. For the local obstruction, the regular implicit system bounds transcendence degree by $k+1$ for the exponential field of germs before adjoining the modular argument. The second argument is its negative cube. Adjoining that first argument and four derivatives gives at most $k+6$, contradicting $k+7$ from mixed Ax–Schanuel. Naming real parameters does not affect the calculation over the complex constants.

The [earlier paper](https://hexagonmath.org/2612.04655v1) addressed the marked question. [Jones–Wilkie, Corollary 3.5](https://arxiv.org/pdf/math/0701523#page=10) and [Blázquez-Sanz et al., Theorems D and E](https://arxiv.org/pdf/2102.03384#page=4) are essential. [Kesting](https://arxiv.org/abs/2311.06980) treats the related one-argument problem. The marked closure argument uses Nash geometry and Schmid's fixed-part theorem. The exact projected slice and the two-argument obstruction leave open the use of larger sharp structures.

## File integrity

The first column of digests records the original upload bytes in this repository. The second records the separate source-package digest displayed by Hexagon. The two values differ for every submission. Hexagon did not provide a byte-level comparison of its packaged files on the receipt page.

| ID | Uploaded ZIP SHA-256 | Hexagon source-package SHA-256 |
| --- | --- | --- |
| G21 | `9cd9eba82f4a9a8622b117088fb3b2d7219148e024018f2f99fe50d80bb30fac` | `4925180255cba504b6b6146b7f046c41c8596e93460f501232156739248a1124` |
| F07 | `d9d0b9e35e547939a0c124fa0711ca16369b160ebd98818ba1a74d3a31849d57` | `a3e0a6811261d748978a37a9151c73ef138c467d8fa4c677b39f92bdb7b2b80a` |
| F03 | `d7ae1137701d275c5c712db62ea9ffc9a9f9d845614f6f86bed25efcd38b69a3` | `c076c164f4d0b0a7611b1661a3b9269709c64b7432b513218d9a6ef8b6c60993` |

To repeat the package checks, unpack each ZIP separately. From its root compile the TeX file twice with pdfLaTeX and run each Python script in `anc/` with assertions enabled. For F07 pass `fermat-curve.tex` as the first argument. The independent rank check uses NumPy and SymPy. See the [reproduction guide](README.md) for the combined checks.


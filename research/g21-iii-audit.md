# G21 III · A rigid Calabi–Yau threefold with nonreal graviphoton invariant

26 December 2026 · Christopher D. Long · [PDF](../papers/graviphoton-kummer.pdf) · [TeX](../papers/graviphoton-kummer.tex) · [Submitted ZIP](../papers/graviphoton-kummer-source.zip) · [Programs and logs](g21-iii/)

**Submission.** Hexagon received [2612.08270](https://hexagonmath.org/2612.08270) at 08:23 UTC on 26 December 2026. The private pdfLaTeX preview succeeded. Hexagon subsequently confirmed that the submitted PDF compiled successfully and reported **ready for moderator review**. Moderator approval and public posting were pending at that check. The public link can be unavailable in the meantime.

- Primary subject math.AG, cross-list math.MP, MSC 14J32 and 14C30. The complete submission uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The submission declares predominantly AI-generated text and no parts checked and understood by a human. ChatGPT generated the proof, manuscript and programs. Separate AI reviews covered geometry, topology and periods, and priority. These checks found no blocking gap. External expert review remains outstanding.
- The source ZIP contains one main TeX file and three Python programs in `anc/`. Hexagon preserved all three as ancillary files. The calculations were run separately from the site's PDF build. The locally built paper is 11 pages long. Every one of its 18 bibliography entries is cited.

## What the calculation settles

[Cecotti and Vafa, printed p. 4, equation (6) and the paragraph that follows](https://arxiv.org/pdf/1808.03483v1#page=5) propose reality of the modular invariant for every rigid Calabi–Yau threefold. The paper constructs a smooth simply connected projective example with Hodge numbers $(30,0)$ and nonreal $j$ for the full integral period lattice. If the proof stands, this refutes that universal statement. The period identification for type IIB then excludes a duality frame with graviphoton angle $0$ or $\pi$ for this example, since either would give real $j$. There is no claim about the QCD angle, the number of rigid threefolds, or a classification of all allowed couplings.

The [first paper](https://hexagonmath.org/2612.08092v1) and [Saito–Yui companion](https://hexagonmath.org/2612.08246v1) concern quotients of abelian threefolds. Their positive reality results in that class are compatible with this example. Neither is an input to the proof. The Kummer quotient here also differs from the small resolution of a Schoen fiber product.

## Adversarial checks

### 1. Geometry and projectivity

- **Matching and geometric nonisogeny.** Re-expansion gives the two rational identities for the cyclic matching and the discriminant factorization. Counting infinity gives widths $(1,1,6,2,2)$ and $(1,1,2,6,2)$. An isogeny over a finite base change would put all width ratios in the same square class. The ramification degrees cancel locally, leaving the incompatible ratios $1$ and $3$.
- **The two nodal cubic pairs.** A local analytic resolution alone would leave a projectivity gap. The common quadratic extension splitting both residual two-torsion covers supplies two *global* graph centers. At each crossing the invariant relation is $UV=r^2s^2$. Blowing up the first graph leaves the transverse equation $U'V'=s^2$ in the only singular chart. The second graph resolves it. The two lines of the special conic are joined by one exceptional line, giving Euler number four. The ambient discrepancies vanish by multiplicity two in codimension three.
- **Fourteen ordinary nodes.** In each even fiber adjacent components have different parities, also when the polygon is a digon. Inversion preserves parity, so a component orbit through a node contributes one local ruling plane. Blowing up its image is projective and small there, and Cartier on the smooth locus. No projective small resolution upstairs is assumed.
- **Independent Euler count.** At each nodal cubic pair the unresolved fiber gives $(1+9)/2=5$. Eight ordinary exceptional fibers and the crossing add $8+3$, giving $16$. At even pairs the formula is $(nm+16)/2+16+nm/2$. Hence the five special fibers contribute $16,16,36,36,28$. Adding $(2-5)24$ from the smooth family gives $60$, agreeing with the global fixed-locus count.
- **Rigidity.** The generic Kummer surface has geometric Picard rank 18. What matters is the bound over $\mathbb C(t)$, where the sixteen exceptional classes give four singleton orbits and six pairs. Two axes give the upper bound twelve. The vertical rank is at most $1+7+7+3=18$. All exceptional divisors over curves dominate the base. The section and simple connectivity of the smooth K3 fibers kill the fundamental group. Thus the Euler number and the Picard bound force $(30,0)$.

### 2. Integral homology and the period enclosure

- The exact differential identity was checked symbolically. The trace tests determine the intersection of the primitive vanishing cycles before rounding any transported matrices to integers. In particular the recovered columns are integral bases up to a common scalar in each elliptic factor. The ratio cancels the product of those scalars.
- Puncturing the product surface at the sixteen fixed points preserves $H_2$ by excision. Boundary cancellation permits caps in the punctured fiber. The caps have zero period. Both lifts of the second representative contribute to the intersection of the pushforwards. Omitting this factor of two would give the wrong index.
- The ordered crossing computation gives $-8+6=-2$ upstairs. A separate computation used chords and all 64 choices of endpoint hubs on the rank-twelve graph kernel. It gave the same form in every case, with Smith entries $4,4$ and ten zeros after pushforward. The two specified classes pair to $\pm4$. Unimodularity of free middle homology, now of rank two, gives the index. This avoids assuming the graph cycles generate all middle homology.
- The [integer verifier](g21-iii/verify_g21.py) uses outward rounding, a Rouché disk, weighted Taylor recurrences and a product-integral tail bound. The independent review checked both off-diagonal weights, all six possible lags, the order of matrix multiplication and use of $dt$ in the integral for the rescaled second family. The required bound is $|z-(40113893+595097293i)/10^9|<10^{-9}$. Radii shown in logs apply to the stored dyadic centers.
- **Two exclusions.** The squared-length gap at the coarse rational center is at least $0.03495202$, with possible change below $0.002$. Independently, the seven Hermite normal forms all reduce to the interior of the standard domain with $0.01<|\Re w|<0.46$ and $|w|>1.06$. Thus no candidate is equivalent to its reflected conjugate. The argument does not identify which candidate occurs.
- **Different analytic method.** The [independent calculation](g21-iii/check_elliptic_integrals.py) was developed from the manuscript before consulting the Taylor code. It continues bases from complete elliptic integrals and applies Gauss–Legendre quadrature on octagons and eleven-sided polygons. It reproduced all eight monodromies. The two ratios differed by about $1.10\cdot10^{-28}$. This agreement is a numerical diagnostic. The rigorous analytic bound comes from the integer verifier.

| Run | Fractional bits | Taylor degree | Substeps for $1,0,L,M$ |
| --- | ---: | ---: | --- |
| [Required](g21-iii/certificate.txt) | 320 | 48 | 219, 202, 188, 209 |
| [Refinement](g21-iii/refined.txt) | 376 | 56 | 279, 256, 246, 267 |

Run `python3 verify_g21.py` with assertions enabled from the extracted `anc/` directory. The exact archive was unpacked and the verifier output compared byte for byte with the recorded log. See the [reproduction instructions](g21-iii/README.md) and the [fixed version referenced in the paper](https://github.com/long-mathematics/swampland-conjectures/tree/94462b3e0b17196b735d75e65d5ee95c84c083b8/research/g21-iii).

## Priority and references

Targeted searches of arXiv full text, Hexagon, scholarly records, author publication lists and the public web covered the graviphoton conjecture, intermediate Jacobians with nonreal modular invariant, conjugate rigid threefolds, the 62211 configuration, Kummer resolutions and certified periods. No earlier proof of this nonreality statement was located. Search coverage is incomplete and cannot establish priority. The contribution under review is the cyclic matching together with projectivity and the nonreality proof for the integral lattice.

| Prior work | What was checked |
| --- | --- |
| [Cecotti–Vafa](https://arxiv.org/abs/1808.03483v1), [Bönisch et al.](https://doi.org/10.1007/JHEP09(2022)019) | The conjecture follows (6). The wider physics of time reversal is background. |
| [Meyer, §3.6](https://d-nb.info/975958038/34), [Cynk–van Straten](https://doi.org/10.4064/ap180608-23-10) | The Hodge pair is not new. Existing work on double octics treats periods of rigid threefolds. |
| [Schoen](https://doi.org/10.1007/BF01215188), [Doran et al.](https://doi.org/10.1090/pspum/093/01572), [M. Kapustka](https://doi.org/10.1007/s00229-009-0272-5) | Fiber products and Kummer fibrations are established constructions. The printed Doran chapter spans pp. 263–287. [Kapustka's versioned text](https://arxiv.org/pdf/0802.3763v1) includes 62211 in Lemma 2.4. Theorem 2.7 involves a Beauville factor. Here both surfaces have five singular fibers. |
| [G. and M. Kapustka](https://doi.org/10.1142/S0129167X09005339), [Burek–Cynk](https://arxiv.org/abs/2609.12522) | See [Propositions 2.1 and 2.5 and case (e)](https://arxiv.org/pdf/0802.3760v1#page=14) and Theorem 7.4 of Burek–Cynk. Their sufficient criteria for projectivity omit the common nodal cubic case. This does not imply impossibility. Journal metadata was checked separately from proposition numbering where the publisher's full text could not be read. |
| [Schütt–Shioda](https://doi.org/10.2969/aspm/06010051), [Kodaira](https://doi.org/10.2307/1970131), [Huybrechts](https://doi.org/10.1017/CBO9781316594193), [Skorobogatov–Zarhin](https://doi.org/10.1515/CRELLE.2011.121) | Canonical bundle sign convention, multiplicative fibers, K3 surfaces, and the exceptional classes in the Kummer construction. The cited theorem numbers for the elliptic surface survey refer to [v3](https://arxiv.org/abs/0907.0298v3). |
| [Đonlagić](https://doi.org/10.1016/j.jalgebra.2026.06.020), [Pichon-Pharabod](https://arxiv.org/abs/2505.07685v2), [Lairez et al.](https://doi.org/10.1090/mcom/3947), [Dettweiler–Wewers](https://smf.emath.fr/node/43624) | Prior work on periods, sweeps, intersection and local coefficients. In particular see Pichon-Pharabod pp. 6, 13–14 and equation (33). Đonlagić's article was available online and assigned to volume 710 (2027), pp. 341–385. |

Of the 18 entries in G21 III, thirteen have journal, proceedings or book citations. No journal version was identified for Cecotti–Vafa, Burek–Cynk or Pichon-Pharabod. The two earlier project papers are cited by their public Hexagon versions. The [separate bibliography review for G21 II](g21-ii-bibliography.md) is for a possible revision only.

## Archive fingerprints

SHA-256 values for the files deposited or built locally are given below.

```text
7abd626277414806fe5f39fdf08523ee8ae169152311fa5e8d5b1b3035954893  graviphoton-kummer-source.zip
5e39bbb13a5609d7fe70e6ed18aeceae8470147418fa613d54cf3150df7724ab  graviphoton-kummer.tex
c2d0ea349167f61974964fba87637028e41fd72a38c07f778b4d8fe98439563c  graviphoton-kummer.pdf
fdcdf943033aadf52234530ec096db029356507b4c3d71f2effcba6769ed3815  anc/verify_g21.py
6ccaa3a69e8716ed5fb60da49dd2de5f3d4fa7aa6b748dd1eeb78d37a2a5c2a4  anc/check_elliptic_integrals.py
70ffb644034a896624284e98598a410ae149ca5c52b5a6975a9ebaacd4c5590d  anc/check_identities.py
```

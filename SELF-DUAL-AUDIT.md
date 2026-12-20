# Proof, priority and reference audit: self-dual loci

19 December 2026. Automated research audit, not peer review, formal verification, or human verification.

**Verdict:** the manuscript supports a negative answer to F03 in the algebraic flat bundle and the exact criterion over smooth connected complex algebraic curves. It does not settle semialgebraicity of the projection to the base, sharp definability in a larger structure (Grimm–Monnee Conjecture 2), or the physical Calabi–Yau tadpole conjecture.

## Proof audit

1. The algebraic connection and algebraic chart are essential; a period or flat chart is not assumed semialgebraic. In an algebraic chart choose an open Euclidean ball inside an analytic flat-frame neighborhood isolating one lattice sheet.
2. A nonconstant semialgebraic arc in a horizontal graph has a real-analytic Nash subarc. A rational local parameter t on the algebraic curve has nonzero derivative there after shrinking; its real part (after rotating by i if necessary) parametrizes the subarc. Both t and the frame coordinates are algebraic over C(r), where r is that real parameter. Since t is nonconstant, r is algebraic over C(t). The holomorphic identity theorem gives polynomial equations for the horizontal section over C(X). At a generic base point the equations have finitely many roots. Removal of finitely many points does not obstruct surjectivity on fundamental groups. The orbit is finite. This argument does not require regular singularity.
3. Legendre cycles over the real interval: the lifts of [0,lambda] and [lambda,1] are real and imaginary respectively, intersect once transversely in a square-root coordinate. Their dual classes are integral anti-conjugate eigenvectors with unimodular alternating pairing. The Weil operator swaps lines, squares to -1, and acts on the two-e two-f words by complementation with coefficient +1. Norm is 6. The invariant lattice is saturated, rank five, with anti-diagonal Gram entries (-1)^k binomial(4,k).
4. The two opposite local unipotents generate a Zariski-dense subgroup of SL2. The monodromy on cohomology is contragredient. We do not identify the group with all of Gamma(2). Every finite-index subgroup is dense because SL2 is connected. Sym^4 has no nonzero SL2-invariant, so the witness has infinite orbit, contradicting step 2.
5. Geometric refinement: inside the fourth cohomology of the product of four Legendre elliptic curves, the degree-(1,1,1,1) Kunneth summand is primitive for the product polarization; the sign in the intersection form is (-1)^6=+1. The sum of two complementary words has norm 2, is self-dual on the interval, and has nonzero image in the symmetric quotient. This proves infinite orbit in primitive cohomology. The unrestricted H^4 intersection form need not be a polarization: the manuscript uses the primitive part.
6. Curve criterion: curve selection gives the necessary semialgebraic arc. For each finite orbit, the finite etale stabilizer cover exists by Riemann existence; the fixed-part theorem makes the Hodge components of the global flat section flat, so self-duality holds throughout. Regular Riemann–Hilbert full faithfulness gives an algebraic section. The image of its graph under the finite bundle pullback map is closed algebraic and finite over the curve. Distinct orbits are disjoint and each meets a fixed fiber; finiteness of that fiber bounds their number. The remaining isolated pairs are definable by BGST, hence finite. Conversely algebraic multisections and finite point sets are semialgebraic over R.

The standard-library script check_self_dual.py checks the tensor identities and absence of joint unipotent invariants exactly over Q. It is not a formal proof of the analytic or Hodge-theoretic arguments.

## References checked

- Bakker, Grimm, Schnell, Tsimerman, *Finiteness for self-dual classes in integral variations of Hodge structure* (2023), [published record epiga:9626](https://epiga.episciences.org/11404), [arXiv:2112.06995v3](https://arxiv.org/abs/2112.06995v3). Theorem 1.1 provides definability and finite proper fibers; §1.4 asks about semialgebraicity in the algebraic bundle; Proposition 5.3 is about the universal arithmetic quotient instead. These are different assertions.
- Bochnak, Coste, Roy, *Real Algebraic Geometry*, Springer 1998, vol. 36, [DOI](https://doi.org/10.1007/978-3-662-03718-8). Chapter 2 stratification and §2.5 curve selection; Proposition 8.1.8 characterizes Nash functions. The book metadata and proposition number were corroborated with published references to this characterization.
- Carlson, Müller-Stach, Peters, *Period Mappings and Period Domains*, 2nd ed., CUP 2017, vol. 168, [DOI](https://doi.org/10.1017/9781316995846). The author-hosted text pp. 20–21 supplies the explicit Legendre monodromy calculation; only its two matrices are used.
- Cattani, Deligne, Kaplan, *On the locus of Hodge classes*, JAMS 8 (1995), 483–506, [DOI](https://doi.org/10.1090/S0894-0347-1995-1273413-2), [preprint](https://arxiv.org/abs/alg-geom/9402009). The precise DOI and pagination are corroborated by the Mathdoc bibliographic record; the IAS bibliography lists 483–505. Cited for the Hodge-class contrast.
- Deligne, *Équations différentielles à points singuliers réguliers*, LNM 163 (1970), [DOI](https://doi.org/10.1007/BFb0061194). Regular-singular Riemann–Hilbert equivalence, specifically full faithfulness, is the only algebraicity input for the finite-orbit section.
- Grimm and Monnee, *Finiteness theorems and counting conjectures for the flux landscape*, JHEP 08 (2024), 039, [DOI](https://doi.org/10.1007/JHEP08(2024)039). Conjecture 2 is expressly distinguished from F03.
- Grothendieck et al., *Revêtements étales et groupe fondamental (SGA 1)*, LNM 224 (1971), [reissue](https://arxiv.org/abs/math/0206203), Exposé XII §5: Riemann existence for finite covers.
- Schmid, *Variation of Hodge structure: the singularities of the period mapping*, Invent. Math. 22 (1973), 211–319, [DOI](https://doi.org/10.1007/BF01389674). Theorem 7.22, fixed part, checked against the original theorem.

## Priority

Targeted searches via two web search indices and arXiv full-text research search included combinations of “self-dual classes”, “self-dual locus”, “semialgebraic”, “semi-algebraic”, “Hodge”, “Legendre”, “monodromy”, the original authors, and Hexagon. The original question and the general definability theorem were located; no earlier answer to the precise bundle question or curve criterion surfaced. This is a good-faith negative search, not a guarantee of priority. OpenAlex returned HTTP 429, so its citation graph was not exhaustively traversed. The classical monodromy and Hodge results are not claimed as new. The new contribution claimed is their application to F03, the explicit norm-six and norm-two examples, and the converse criterion on curves.

## Disclosure

The manuscript is primarily AI-generated by ChatGPT under Christopher D. Long's direction. Contributor reports no human understanding of any parts. CC BY 4.0 for the manuscript deposit; repository software licensing remains unchanged. Submission is conditional on the audit; independent expert review remains pending.

## Submission

Hexagon receipt confirms submission as **2612.04655** on 20 December 2026, 03:39 UTC (19 December, 22:39 Eastern). Private PDF preview compiled successfully using the Hexagon toolchain. Final package received and queued; publication and moderator approval are separate and not yet confirmed. Contributor: Christopher D. Long. CC BY 4.0; primarily AI-generated text, human understanding: no parts. Primary math.AG, cross-listed math.MP and math.LO; MSC 14D07.

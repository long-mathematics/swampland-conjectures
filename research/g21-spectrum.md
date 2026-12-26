# G21 · Which period orders actually occur?

26 December 2026 · [Companion paper](../papers/graviphoton-spectrum.pdf) · [TeX](../papers/graviphoton-spectrum.tex) · [Hexagon source ZIP](../papers/graviphoton-spectrum-source.zip) · [Earlier case reduction](../papers/graviphoton-quotients.tex) · [General problem](g21-extension.md)

**Discriminant $-108$ occurs.** The paper gives a second result that is independent of the proposed classification. A modular rigid Calabi–Yau threefold over $\mathbb Q$ can have a Griffiths intermediate Jacobian with $\mathbb Q(j)=\mathbb Q(\sqrt[3]{2})$. Sections 1–3 suffice for this example.

**Eight of the twelve candidate values survive**, using the original G21 reduction and reality theorem. The scope is smooth projective rigid crepant resolutions of volume-preserving finite quotients of complex abelian threefolds, with $h^{1,0}=h^{2,0}=0$. The [Cecotti–Vafa conjecture](https://arxiv.org/abs/1808.03483) for arbitrary rigid threefolds is addressed in a separate [G21 III manuscript](g21-iii-audit.md).

## Bibliographic revision

[Version 2](../papers/graviphoton-spectrum-v2.pdf) · [TeX](../papers/graviphoton-spectrum-v2.tex) · [Source ZIP](../papers/graviphoton-spectrum-v2-source.zip) · [Review and checks](g21-ii-bibliography.md) · [Hexagon history](https://hexagonmath.org/2612.08246)

## Hexagon deposit of v1

Hexagon received **[2612.08246](https://hexagonmath.org/2612.08246)** on 26 December 2026 at 07:36 UTC. The receipt reported processing. The private build succeeded. [Version 1 is now public](https://hexagonmath.org/2612.08246v1). A [bibliography review](g21-ii-bibliography.md) records the changes in the revised manuscript. The deposited v1 files are unchanged.

* **Title**  ·  Eight intermediate Jacobians from abelian threefold quotients and a counterexample to Saito–Yui
* **Contributor**  ·  Christopher D. Long
* **Subjects**  ·  math.AG, cross-listed math.NT, MSC 14J32
* **License**  ·  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
* **Disclosures**  ·  Primarily AI-generated text. No parts checked and understood by a human.
* **Original G21**  ·  [2612.08092](https://hexagonmath.org/2612.08092) is a separate work. Its source was left unchanged.

The [deposited files](https://github.com/long-mathematics/swampland-conjectures/tree/1cfdaca1b740ed043c22b0b9588bef1a8fafaa24/papers) were checked by downloading the original ZIP from Hexagon after submission. The archive and all four extracted files matched the repository byte for byte. The receipt’s source-package digest and the SHA-256 of the uploaded ZIP are distinct fields.

| Object | SHA-256 |
| --- | --- |
| Source package reported by Hexagon | `c234d2b35d76e9b21f01cdd1030b025ea9e7a1c3057a178144410de3336ff5ee` |
| Uploaded ZIP, also verified on download | `975132134674b12f846951cc0af4b4e47abb8fab3897267f98f9247014c23566` |
| Main TeX file | `8d1a92aabcb4e9a3c1e450d1ff4532da734530e0834861bc2e6ab3abd070f33d` |

## Final independent review

Three fresh AI referee passes started from the [December 26 draft](https://github.com/long-mathematics/swampland-conjectures/tree/4bce5856d45f9800354323763acbd55d82cb31fe). They separately examined the field-of-definition example, the conductor exclusions and the Heisenberg cohomology calculation. The arithmetic and Heisenberg reviewers then reviewed the revised proofs. The resulting manuscript puts the descent question first.

* The explicit three-period proof replaces the local analysis for the index-24 lattice. An independent calculation using the scalar and conjugation gives the same answer.
* The classification needs the earlier reality theorem at **both** cubic discriminants. Section 6 now makes that dependency explicit. Without reality there would also be two nonreal reduced forms at each of $-108$ and $-243$.
* In the Heisenberg certificate the word equality is $s=T_d\circ t$. The code and formula used this order. The text now agrees. The sign regression from the earlier review is retained.
* All three programs were rerun from the extracted ZIP. The 24 bibliography entries are cited. The source contains explicit locators for the main theorems. The 14-page pdfLaTeX build produced no warnings or undefined references. No mathematical blocker was found. This assessment does not certify priority.

## Accounting for every value

Each realized discriminant in the table has a single real class. The reduced form $(a,b,c)$ specifies $j((-b+\sqrt D)/(2a))$.

| $D$ | Real reduced forms | Result and witness |
| ---: | --- | --- |
| $-3$ | $(1,1,1)$ | Scalar of order three, Roan |
| $-4$ | $(1,0,1)$ | Gaussian product and diagonal fourth roots |
| $-7$ | $(1,1,2)$ | Cyclic group of order seven, Roan |
| $-12$ | $(1,0,3)$ | Sum-even Eisenstein lattice, order 24 |
| $-16$ | $(1,0,4)$ | Glued Gaussian lattice, order 16 |
| $-27$ | $(1,1,7)$ | Product with scalar and three-cycle, also Heisenberg row 2 |
| $-48$ | $(1,0,12)$ and $(3,0,4)$ | Both excluded by the binary trace contradiction |
| $-64$ | $(1,0,16)$ and $(4,4,5)$ | Both excluded by an affine isogeny |
| $-108$ | $(1,0,27)$ | Sum-even Eisenstein lattice, order 72 |
| $-243$ | $(1,1,61)$ | Isolated affine Heisenberg action, row 3 |

The earlier fourteen-value suggestion also included two forms at $-36$. Section 6 rules out the required Gaussian character and odd kernel by the multiplicity of primitive twelfth roots or the order of a lift. This explains the count of twelve before the two conductor-four exclusions.

## Adversarial review

Separate AI reviewers were asked to attack the geometric period calculation, the affine exclusion, the Heisenberg obstruction and the priority claim. The independent matrix calculation uses integer matrices on the real lattice and goes through every nonidentity element, independent of the hand proof by conjugacy types. The arguments below describe what was checked and the remaining dependencies. There has been no independent human review or formal verification.

### The $-108$ example

Take $\mathcal O=\mathbb Z[\zeta_3]$, $L=\{v\in\mathcal O^3:\sum v_i\in2\mathcal O\}$, and the determinant-one signed permutations together with scalar cube roots. The following issues can each change the answer.

1. **Rigidity.** Invariant cohomology on the cover alone misses exceptional curves. On this lattice 32 nonidentity elements have isolated fixed points, 30 have one fixed curve and nine have four. For each component the test finds an element of the centralizer preserving that component and acting nontrivially on its tangent. All possible curve contributions to $h^{2,1}$ vanish. The component group is the torsion of the integral cokernel of $1-g$.
2. **Scale and index.** The coordinate volume periods are $2\mathcal O$. Divide the form by two. The saturated integral plane has pairing three, giving index $72/3=24$ over $\mathcal O$. Pairing on free integral cohomology and degree-one pushforward on the graph justify saturation. Using degree 72 as the index would be erroneous.
3. **Quarter-turn periods.** The final proof uses the real tori with tangent spaces $\mathbb R^3$ and $\{(\zeta x,y,z):x,y,z\in\mathbb R\}$. Their scaled periods are one and $2\zeta$. The quarter-turn fixing the first axis supplies $1/4$ and $\zeta/2$ on the resolution. This exhausts index eight for the axis subgroup. The matrix checker tests the same construction with the axes cyclically relabeled. As an independent check, the commuting scalar $1-\zeta_3$ gives multiplier $-3-6\zeta_3$. Inertness and the odd valuation of the index force a nonmaximal order at two. Conjugation fixes only the prime-field line modulo two.
4. **The prime three.** Index three alone allows several lines, including the ramified ideal. The invariant real torus has scaled period one. Its quotient by a pure three-cycle supplies $1/3$. To justify divisibility integrally, Section 2 uses the relative homology isomorphism obtained by collapsing the exceptional and singular loci. The obstruction lives in a free $H_2$ of exceptional surfaces over elliptic curves. It is killed by the order of the cyclic action and hence vanishes. This step uses the cyclic intermediate quotient, avoiding any assumption that the full nonabelian quotient has torsion-free exceptional homology.
5. **Exact lattice.** Enumerating all Hermite forms of $24M\subset\mathcal O$ of index 24, imposing conjugation, the multiplier and $1/3$, gives exactly the columns $(2,0),(0,12)$. Thus $M=(\mathbb Z+6\mathcal O)/12$, with $j=j(3\sqrt{-3})$.
6. **Descent.** A basis of the sum-even integral lattice makes the rotations integral on $E^3$ for $E:y^2=x^3+1$. Galois interchanges the two primitive scalars and preserves the geometric group. The reduced closure of free orbits in the Hilbert scheme descends. Smoothness and crepancy follow after base change. This argument requires stability of the group, without rationality of each automorphism.
7. **Isomorphism versus isogeny.** The primitive reduced classes at $-108$ are $(1,0,27)$ and $(4,\pm2,7)$. CM irreducibility gives degree three for the real class. A model over $\mathbb Q$ would have rational $j$. The inclusion of the order into $\mathcal O$ still gives a degree-six isogeny over $\mathbb C$ to a curve with $j=0$.

### Remaining cases

* **Gaussian construction.** For the additive glued lattice the determinant periods are $2\mathbb Z[i]$, the plane pairing is eight and the period index is two. The invariant real torus $(x,\bar x,t)$ has period $\pm4i$ before passage to the order-four quotient. This forces the line generated by $i$ and gives conductor two.
* **Conductor four.** The only possible exceptional configuration requires full two-torsion both in the projected translations and in the gluing quotient. The kernel must be quaternion of order eight. Its two binary planes are tied together by squaring the affine lifts. In the Eisenstein case a trace would have to be both odd and even. In the Gaussian case a single correction on the two-dimensional block works for every kernel element. The residual defect for a generator lies in the line torus and can be canceled there. The checker exhausts 108 compatible binary configurations including the choice of involution. The reduction to these configurations is a proof in Section 5.
* **Heisenberg obstruction.** A reviewer found a sign error in an earlier unpublished calculation. With subtraction in the second term of $J$, the corrected cocycle would have residue 2 on $(H,d_1,P)$, where $d_1$ denotes a translation. With addition the residue is zero. The paper includes the characteristic-three cancellation and the code tests both signs. The corrected formula passes 13,122 mixed triples. The calculation in the original covering coordinates checks every coefficient of the integer relation on 85 rows and 33 unknowns. The final combination of cubic residues is $-2/3$ modulo one. The obstruction forces conductor nine. In the original coordinate form, conjugation followed by translation preserves both actions and conjugates the form exactly. Taking a trace of the period $c/3$ with $c$ prime to $\varpi$ forces $1/3$ in the third lattice. The map to the second lattice and the two indices now give $3\Lambda_{X_3}=\mathbb Z+9\mathcal O$ and $3\Lambda_{X_2}=\mathbb Z+3\mathcal O$.
* **Dependencies.** The upper bound uses the case reduction of [G21 §§2–5](https://github.com/long-mathematics/swampland-conjectures/blob/8913a4834d9dc77978fb3219625dbad31c7b7fe5/papers/graviphoton-quotients.tex) and its reality theorem. The [earlier audit](referee-g21.md) covers that input. The arithmetic counterexample uses neither that classification nor any Heisenberg computation. The scripts do not prove the geometric comparison lemmas.

### The cubic field

The quotient of $y^2=x^3+1$ by $(-1,0)$ has equation $y^2=x^3-15x+22$. Among the four order-three kernels on the latter curve, degree three and reality force the real root of $r^3+3r^2-21r+25=0$. Writing $a=\sqrt[3]{2}$, the root is $-1-2a-2a^2$. Applying Vélu’s formulas gives

$$
j(3\sqrt{-3})=50337742902000+39953093016000a+31710790944000a^2.
$$

The checker works in the basis $1,a,a^2$ and verifies the formula by clearing the nonzero denominator. This calculation identifies a known singular modulus. The contribution is its realization by the actual intermediate Jacobian over a rational threefold.

## Reproduction

From the repository root, with Python 3.10 or later and assertions enabled, run the following. Only the first script needs SymPy, tested with 1.14.

~~~
python3 research/check_g21_sectors.py
python3 research/check_g21_heisenberg.py
python3 research/check_g21_spectrum.py
~~~

| Linear model | Group order | Elements with only points | Elements with curves (number of labels per element) | Plane pairing | Period index |
| --- | ---: | ---: | --- | ---: | ---: |
| Cube rotations and scalar | 72 | 32 | 30 (1), 9 (4) | 3 | 24 |
| Axis subgroup and scalar | 24 | 16 | 2 (1), 5 (4) | 3 | 8 |
| Three-cycle and scalar | 9 | 2 | 6 (1) | 3 | 3 |
| Scalar | 3 | 2 | 0 | 3 | 1 |
| Gaussian product | 16 | 6 | 6 (4), 3 (16) | 4 | 4 |
| Gaussian glued | 16 | 6 | 6 (1), 3 (4) | 8 | 2 |

The [sector checker](check_g21_sectors.py) obtains the plane from all 20 covering determinants and computes the complementary-minor cup pairing. The [Heisenberg checker](check_g21_heisenberg.py) reconstructs the word relations. The [arithmetic checker](check_g21_spectrum.py) enumerates the reduced forms, possible Eisenstein superlattices and binary maps. The [source](../papers/graviphoton-spectrum.tex) builds with pdfLaTeX. The [source ZIP](../papers/graviphoton-spectrum-source.zip) contains one TeX file plus these three programs under `anc/`. Its SHA-256 digest is `975132134674b12f846951cc0af4b4e47abb8fab3897267f98f9247014c23566`.

## Priority and attribution

Searches through 26 December 2026 covered the arXiv literature, web-indexed papers, seminar announcements and author pages, including English and Japanese searches on rigid Calabi–Yau threefolds, Griffiths Jacobians, the Saito–Yui question, the named orbifold groups and the two cubic CM discriminants. This is a bounded search. An OpenAlex query was rate limited. Priority remains provisional.

* [Saito–Yui, Question 7.1](https://arxiv.org/pdf/math/0009041#page=14) and [Yui, §5.4](https://arxiv.org/pdf/1212.4308#page=26) ask about definition over $\mathbb Q$ for the actual intermediate Jacobian. [Gouvêa–Yui, Theorem 3](https://arxiv.org/pdf/0902.1466#page=8) gives modularity. [Sutherland, Corollary 21.2](https://math.mit.edu/classes/18.783/2023/LectureNotes21.pdf#page=4) gives the CM irreducibility used here.
* [Yui’s 2001 notes, §4](https://www.fields.utoronto.ca/programs/scientific/01-02/cyms/Yui.pdf#page=4) discuss identification over the complex numbers. [Yui’s 2004 survey, Example 5.10, p. 20](https://univerlag.uni-goettingen.de/handle/3/isbn-3-930457-70-9) asserts descent for the CM case, citing work of Xarles and Yui described as in preparation. We address the statement as printed. The example contradicts that assertion even over $\mathbb Q(\sqrt{-3})$. [Cecotti and Vafa, §3](https://arxiv.org/pdf/1808.03483#page=5) discuss the same expectation immediately before their separate real-$j$ conjecture.
* [Sutherland, Theorems 5.13 and 5.15](https://math.mit.edu/classes/18.783/2023/LectureNotes5.pdf#page=7) supply the isogeny formulas. [Theorem 20.12](https://math.mit.edu/classes/18.783/2023/LectureNotes20.pdf#page=6) supplies integrality. The [SageMath reference manual](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html) tabulates the identical radical expression at conductor six.
* [Hatcher, Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf) gives the bar space in Example 1B.7, relative homology in Proposition 2.22 and universal coefficients in Theorem 3.2. [Hatcher, Spectral Sequences](https://pi.math.cornell.edu/~hatcher/SSAT/SSch1.pdf) covers the integral Serre spectral sequence in Theorem 1.3 and local coefficients on page 17. [Brown, §§1–2](https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf) connects group homology and classifying spaces.
* [Molnar](https://arxiv.org/abs/1502.02778) treats complex tori and rational models in specific families and gives counterexamples to a proposed relation of L-series. That distinction matters because a twist can change the L-series while keeping the complex isomorphism class fixed.
* [Ito's Queen's University seminar](https://www.queensu.ca/mathstat/rikuto-ito-nagoya-university-0), 22 October 2025, announces joint work with Yui on a period-map approach. This is the closest priority lead for the arithmetic question. The abstract reports steps toward a proof. I found no completed negative answer there or in the searched publications.
* [Roan, Theorem 1](https://arxiv.org/abs/math/0407193) treats orders three and seven. [Donten, §§3, 4.3, 4.6](https://arxiv.org/abs/0812.3758) studies three-dimensional Kummer constructions without the extra scalar. [Fischer, Ramos-Sánchez and Vaudrevange, Table 2](https://arxiv.org/abs/1304.7742) give orbifold Hodge data including the groups numbered $[72,42]$ and $[24,10]$. We claim no priority for the existence of these group actions or their Hodge numbers.
* [Gleißner–Kotonski, Proposition 4.18](https://arxiv.org/abs/2204.01414) supplies the classification of the two isolated Heisenberg quotients. [Gachet](https://doi.org/10.5802/jep.277) studies quotients free in codimension two. [Bridgeland–King–Reid, Theorem 1.2](https://arxiv.org/abs/math/9908027) and [Yasuda, Theorem 1.5](https://arxiv.org/abs/math/0110228) supply crepant resolution and orbifold Hodge comparison.
* A review attributed to Claude supplied the scalar conductor bounds and the order-seven simplification. ChatGPT developed the companion paper, proofs and checks. The potential contributions are the integral period calculations, the exclusions and the field-of-definition counterexample. I found no earlier exact eight-value list or computation of this $-108$ period lattice. Independent specialist review is especially valuable for the relative homology argument, the descent, the quaternion case and the Heisenberg certificate.

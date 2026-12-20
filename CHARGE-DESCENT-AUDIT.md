# Charge descent: proof, priority and citation audit

19 December 2026 · [Paper](papers/charge-descent.pdf) · [TeX](papers/charge-descent.tex) · [Checks](check_charge_descent.py) · [Catalog entry F18](README.md#f18)

The draft answers F18. Assume the projector onto the charge plane is an absolute Hodge class. Then every Galois conjugate of a rank-two attractor is rank two with the same charge discriminant $d$. The integral charge lattice and its embedding in $H^3$ are determined by $d$, so they survive too. Only the Hodge metric, which at CM points is an ideal class, can change. This audit was automated (Claude); no independent human review has been performed.

## Proof audit

| Step | Check | Verdict |
| --- | --- | --- |
| Theorem 1, transport map | Artin comparison with $\mathbb Z_\ell$ coefficients holds integrally; transport along the scheme isomorphism $X^\sigma\to X$ is compatible with cup product. On $H^6$ it is an isomorphism of free rank-one $\mathbb Z_\ell$-modules, hence a unit. The exact unit is not needed. | Correct |
| Theorem 1, rank two | The absolute Hodge hypothesis is taken in Deligne's sense, with both the de Rham and the finite-adelic components (DMOS I §2). Charles–Schnell, Remark 11, note that the two are not known to be equivalent. The transported projector is a rational idempotent of rank two, and it fixes $F^3$ because algebraic de Rham base change preserves the Hodge filtration. | Correct; hypothesis now stated precisely |
| Theorem 1, lattices | Saturation commutes with $\otimes\mathbb Z_\ell$ because $H/\Gamma$ is torsion free. The ideal $Q(\Gamma_\ell,\Gamma_\ell)=d\mathbb Z_\ell$ is invariant under unit scaling, so $v_\ell(d)$ is preserved at every $\ell$. | Correct |
| Lemma 2 | The symplectic transvection $\varphi_u$ preserves $Q$; the computation $Q(\varphi_u f_1,\varphi_u h)=Q(u,h)(1+Q(f_1,e_1))=0$ was redone by hand. Primitivity is equivalent to $\gcd(c,d)=1$. Transitivity on primitive vectors is now proved in the text instead of quoted. | Correct |
| Proposition 4 | The entropy formula $S=\pi d\,N(\lambda)/(N(\mathfrak a)\sqrt{\lvert D\rvert})$ was checked exactly on every charge in a box for 1,176 lattices. Invariance of the order follows from $\ell$-adic equality of completions. Inversion of the class when $\sigma$ conjugates $K$ is now addressed. | Correct |
| Example | The first draft asserted algebraicity of the projector without proof. Now §5 proves it: the projector is a rational polynomial in $A=\alpha\otimes1-1\otimes\alpha$, built from Shioda–Inose correspondences and CM endomorphisms. | Gap fixed |
| Corollary 5 | Algebraicity of $z$ uses Voisin's theorem as stated in Charles–Schnell, Theorem 47, together with isolation of $z$ in the Hodge locus of $e\wedge f$ (rank-two paper, §6). Galois stability of $E$ is now argued in the text. | Correct under the stated conjecture |
| Shortest-charge remark | The first draft said that counting by the shortest charge "amounts to" bounding the CM discriminant. The text now says only that such a bound would suffice at CM points. | Overstatement fixed |

## Priority

We searched alphaXiv, OpenAlex full text (2018 onward) and the Hexagon API for statements on the Galois behaviour of rank-two charge lattices or their discriminants. No prior statement of Theorem 1 was found.

- **Closest precedent.** Shimada, Trans. AMS 361 (2009), Theorem 2(T): the transcendental lattices of the conjugates of a singular K3 surface lie in one genus. The draft cites it and explains the difference. There the lattice is an orthogonal complement of the invariant Néron–Severi lattice; here the plane is cut out by a Hodge class.
- **Per-charge discriminants.** Benjamin–Kachru–Ono–Rolen and our Hexagon 2612.01942 study Moore's per-charge discriminant. That invariant does change under conjugation; the draft explains why this is consistent.
- **Hulek–Verrill splitting.** Xiao–Wu, arXiv:2612.04977, prove a rational splitting and Galois uniqueness at one point. It is not about integral lattices or discriminants.
- **Our own papers.** Hexagon 2612.01961 and 2612.01933 do not state discriminant invariance.

## References verified

All entries were checked against OpenAlex, the source PDFs or both. The statement numbers we cite were checked in the sources.

| Entry | Check |
| --- | --- |
| BKOR, Res. Math. Sci. 5 (2018) 43 | OpenAlex exact, DOI 10.1007/s40687-018-0164-y |
| Candelas–de la Ossa–Elmi–van Straten, JHEP 10 (2020) 202 | OpenAlex exact |
| Charles–Schnell, Math. Notes 49 (2014) 469–530 | OpenAlex exact. Definition (§2.2), Example 15 and Theorem 47 were read in arXiv:1101.3647v1. |
| Cox, Theorem 7.7 | Forms ↔ proper ideals and the norm form; checked against two independent restatements |
| DMOS, LNM 900 | OpenAlex exact. Part I (2.11) is the main theorem, per Springer's chapter abstract. |
| Long, Hexagon 2612.04034v1 | Theorem 2, Corollary 9 and §6 checked in source |
| Long, Hexagon 2612.01933v1, 2612.01942v1 | Published per the Hexagon API. Proposition 2.3 and Theorem 4.1 were checked from compiled labels. |
| Milne, LEC v2.21, Theorem 21.1 and §1 | Read in the PDF |
| Moore, hep-th/9807087v3, §13 and App. A | Read |
| Serre, C. R. 258 (1964) 4194–4196 | zbMATH via OpenAlex; same pages as Milne's footnote |
| Shimada, Trans. AMS 361 (2009) 909–949 | OpenAlex exact. Theorem 2(T) and §§5–6 were read in arXiv:math/0611208v2. |
| Shioda–Inose, Iwanami 1977, 119–136 | Not in OpenAlex; matches Shimada's bibliography |
| Voisin, Compositio 143 (2007) 945–958 | OpenAlex exact |

## Checks

`python3 check_charge_descent.py` runs in exact rational arithmetic. It verifies $d=m\lvert D\rvert$ on 1,176 lattices $S\times E$ over 18 discriminants with $m=1,2,3$. It reproduces the three rows 20/80/80, 23/92/23 and 47/188/423 of the Paper II table. On every charge in a box it checks the identity $\lvert\Delta\rvert\,\lvert D\rvert=(d\cdot\text{form value})^2$ of Proposition 4.

## Submission

Hexagon receipt: submission **2612.04662** (version 2612.04662v1), received 20 December 2026 at 03:55 UTC (19 December, 22:55 Eastern). Hexagon's private preview compiled to 6 pages with pdfLaTeX, and all citations resolved. The source tree is `charge-descent.tex` plus `anc/check_charge_descent.py`, with SHA-256 3d7d832b9f62d8a90e27b4306d9d77b29ff494744d06dfa1dfef03d5371d94ff. Moderator approval and publication are not yet confirmed.

Metadata: contributor Christopher D. Long, CC BY 4.0, primary math.AG, cross-listed math.NT and math.MP, MSC 14J32, 14C30, 14F20 and 11G15. Declarations: primarily AI-generated text, human understanding none, with the provenance statement as in this audit.

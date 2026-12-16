# Swampland conjectures

**Private research program · 15 December 2026**
[Full catalog](CATALOG.md) · [Research notes](NOTES.md) · [Downloadable data](catalog.csv) · [Source index](SOURCES.md) · [Offline browser](swampland.html)

Which low-energy theories can arise from quantum gravity? The catalog tracks **27 core proposals, 82 variants and 51 connected conjectures or research questions**. The most promising starting point for us is the difference between counting Hodge classes and counting the points where they occur.

## First investigations

| ID | Target | Importance | Fit | Approach | First deliverable |
|---|---|---:|---:|---:|---|
| [F20](NOTES.md#counting-pairs) | Isolated Hodge pairs | 9 | 10 | 9 | Check whether a rank-three lattice occurs over an eligible isolated point. We give a conditional obstruction. |
| [D19](NOTES.md#class-s-diameter) | Class S diameter | 9 | 9 | 8 | Compare the published prediction with a subsequent preprint using thick endpoints. D20 covers the remaining physical question. |
| [F02](NOTES.md#finite-fibers) | Effective flux counts | 9 | 10 | 8 | Give separate bounds for isolated solutions and positive-dimensional components. |
| [L04](NOTES.md#six-dimensional-bounds) | Six-dimensional anomaly bounds | 8 | 10 | 8 | Reproduce one linear-programming bound in exact arithmetic and identify the missing string constraints. |
| [F06](NOTES.md#tadpole-normalizations) | Numerical tadpole bound | 8 | 10 | 9 | Reproduce a reported violation before testing the broader linear-growth claim F04. |
| [D01](CATALOG.md#d) | Distance conjecture | 10 | 10 | 6 | In a Calabi–Yau degeneration, isolate the gap between a light charge orbit and a stable tower. |
| [F04](CATALOG.md#f) | Tadpole growth | 10 | 10 | 6 | Bound charge per stabilized modulus uniformly in one asymptotic sector. |

This ordering favors a question we can decide or narrow with a checkable argument. The first two rows involve existing claims under pressure. A successful audit has a different payoff from settling an open universal principle.

## Browse the nine areas

| Area | Rows | Key distinction |
|---|---:|---|
| [Symmetry and topology](CATALOG.md#s) | 12 | Electric, magnetic, defect and BPS completeness use different charges. |
| [Weak gravity](CATALOG.md#w) | 28 | Every site, a common sublattice and multiples depending on direction differ. |
| [Moduli geometry](CATALOG.md#g) | 22 | Marked spaces and their duality quotients can have different geometry. |
| [Distance and strings](CATALOG.md#d) | 25 | Asymptotic decay, the onset of light states and uniform rates are distinct. |
| [Emergence and species](CATALOG.md#e) | 9 | Loop scaling can survive a change of subtraction prescription. |
| [Fluxes and Calabi–Yau geometry](CATALOG.md#f) | 24 | Charge vectors, vacuum components and isolated points require different counts. |
| [String universality](CATALOG.md#l) | 7 | Spectrum bounds leave a separate realization problem. |
| [Anti-de Sitter](CATALOG.md#a) | 10 | A Kaluza–Klein gap need not be the lightest tower or the lightest modulus. |
| [Cosmology](CATALOG.md#c) | 23 | A positive maximum challenges a pure gradient bound while allowing a tachyon. |

## Scoring and evidence

Each scale runs from 1 to 10. These are research judgments, with no implied statistical precision or composite ranking.

* **Importance** estimates what a decisive resolution of the stated issue would mean. **10** is a breakthrough, 8–9 a major result, 6–7 a significant narrower result, 4–5 a useful technical step and 1–3 a limited refinement. For challenged rows we rate the underlying issue. Repeating a known calculation would earn much less.
* **Research fit** measures reuse of our work. **10** means direct overlap with an active problem or exact proof technique, 8–9 a close transfer, 6–7 adjacent mathematics, 4–5 limited overlap and 1–3 a new specialty. The strongest precedents are [Moore attractors](https://github.com/long-mathematics/moore-attractor-conjectures/tree/5f2dc75bfe1fbcf82c12adc9d2790f51b294df89), [period comparison](https://github.com/long-mathematics/research-radar/blob/fa3fa8bd83c47c01ae4ea4b8584a3d2efbbc7f2b/notes/octic.md), [exact optimization](https://github.com/long-mathematics/research-radar/blob/fa3fa8bd83c47c01ae4ea4b8584a3d2efbbc7f2b/notes/pivot.md) and [Feynman periods](https://github.com/long-mathematics/feynman-periods). We assign less credit for topics requiring new expertise in nonperturbative vacuum dynamics.
* **Approachability** rates the listed first check for our team. **10** means a decisive bounded check with all inputs in hand, 8–9 a concrete calculation or short argument, 6–7 a tractable special case with a missing ingredient, 4–5 substantial development and 1–3 a foundational barrier. A high score can coexist with a very difficult general conjecture.

**Open** means the stated target remains unresolved in the sources screened. **Partial** marks a controlled subclass, implication or conditional argument. **Debated** signals materially different formulations, assumptions or competing interpretations. **Challenged** identifies adverse evidence or an explicit counterexample to the indicated version. These are screening labels. The 160 entries include ten challenged formulations retained to prevent rediscovery. The 51 related rows include our own follow-up questions and broader mathematical conjectures. A linked paper can supply motivation without asserting our precise follow-up.

## Scope and use

This is a working inventory. It covers the original [Vafa](https://arxiv.org/abs/hep-th/0509212v2) and [Ooguri–Vafa](https://arxiv.org/abs/hep-th/0605264v1) programs, the nine numbered [compactification lecture conjectures](https://arxiv.org/abs/2102.01111v2), the main families in the [cosmology survey](https://arxiv.org/abs/2509.02632v1) and the [weak-gravity review](https://arxiv.org/abs/2201.08380v2), with targeted follow-up through 15 December. We searched arXiv and INSPIRE by family, reviewed source abstracts and inspected selected paper sections for the distinctions in the notes. We did not replay every proof. No finite list captures every proposed coefficient, model-specific application or conjecture connected through a chain of implications.

Use the HTML file locally for search, sorting and filters. It requires no server. Edit the CSV and source index, then run `python3 build.py` and `python3 check.py` with Python 3.10 or later. Keep project-specific scores and cross-links private.

## Notation

AdS and dS mean anti-de Sitter and de Sitter space. EFT means effective field theory, CFT means conformal field theory and OV refers to Ooguri and Vafa. BPS states saturate a supersymmetry mass or tension bound. In the weak gravity rows, superextremal includes equality unless strictness is specified. Rates use canonical field distance in reduced Planck units. Compare normalizations before combining statements from different sources. A tadpole budget bounds net induced charge available for fluxes and other sources.

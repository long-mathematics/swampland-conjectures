# Reading and maintaining the catalog

## Scoring and evidence

Each scale runs from 1 to 10. These are research judgments, with no implied statistical precision or composite ranking.

* **Importance** estimates what a decisive resolution of the stated issue would mean. **10** is a breakthrough, 8–9 a major result, 6–7 a significant narrower result, 4–5 a useful technical step and 1–3 a limited refinement. For challenged rows we rate the underlying issue. Repeating a known calculation would earn much less.
* **Research fit** measures reuse of our work. **10** means direct overlap with an active problem or exact proof technique, 8–9 a close transfer, 6–7 adjacent mathematics, 4–5 limited overlap and 1–3 a new specialty. The strongest precedents are [Moore attractors](https://github.com/long-mathematics/moore-attractor-conjectures/tree/5f2dc75bfe1fbcf82c12adc9d2790f51b294df89), [period comparison](https://github.com/long-mathematics/research-radar/blob/fa3fa8bd83c47c01ae4ea4b8584a3d2efbbc7f2b/notes/octic.md), [exact optimization](https://github.com/long-mathematics/research-radar/blob/fa3fa8bd83c47c01ae4ea4b8584a3d2efbbc7f2b/notes/pivot.md) and [Feynman periods](https://github.com/long-mathematics/feynman-periods). We assign less credit for topics requiring new expertise in nonperturbative vacuum dynamics.
* **Approachability** rates the listed first check for our team. **10** means a decisive bounded check with all inputs in hand, 8–9 a concrete calculation or short argument, 6–7 a tractable special case with a missing ingredient, 4–5 substantial development and 1–3 a foundational barrier. A high score can coexist with a very difficult general conjecture.

## Scope and use

This is a working inventory. It covers the original [Vafa](https://arxiv.org/abs/hep-th/0509212v2) and [Ooguri–Vafa](https://arxiv.org/abs/hep-th/0605264v1) programs, the nine numbered [compactification lecture conjectures](https://arxiv.org/abs/2102.01111v2), the main families in the [cosmology survey](https://arxiv.org/abs/2509.02632v1) and the [weak-gravity review](https://arxiv.org/abs/2201.08380v2), with targeted follow-up through 15 December and a dedicated review of F20 on 16 December. We searched arXiv and INSPIRE by family, reviewed source abstracts and inspected selected paper sections for the distinctions in the notes. We did not replay every proof. No finite list captures every proposed coefficient, model-specific application or conjecture connected through a chain of implications.

Use the HTML file locally for search, sorting and filters. It requires no server. Edit the CSV, source index, implications in `relations.tsv` or introduction in `overview.md`, then run `python3 build.py` and `python3 check.py` with Python 3.10 or later. Keep project-specific scores and cross-links private.

## Notation

AdS and dS mean anti-de Sitter and de Sitter space. EFT means effective field theory, CFT means conformal field theory and OV refers to Ooguri and Vafa. BPS states saturate a supersymmetry mass or tension bound. In the weak gravity rows, superextremal includes equality unless strictness is specified. Rates use canonical field distance in reduced Planck units. Compare normalizations before combining statements from different sources. A tadpole budget bounds net induced charge available for fluxes and other sources.

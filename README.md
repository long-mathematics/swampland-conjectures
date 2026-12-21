# Swampland conjectures

A research catalog of mathematical and physical conjectures about which low-energy theories can arise from quantum gravity. The project records precise statements, supporting literature, partial results, counterexamples, and reproducible checks.

**Explore:** [Full catalog](CATALOG.md) · [Detailed results and status register](RESULTS.md) · [Research notes](NOTES.md) · [Sources](SOURCES.md) · [Scoring guide](GUIDE.md) · [CSV](catalog.csv) · [Offline browser](swampland.html)

## Selected results

| Topic | Result and scope |
| --- | --- |
| <a name="w17"></a> **W17 — Heterotic weak gravity** | Uniform tree-level spectral bounds for all 17 conventional Abelian point-group types, strict bounds on primitive twisted cosets for the nine cyclic types. Physical monopole confinement remains open. [Hexagon 2612.05687](https://hexagonmath.org/2612.05687) (submitted) · [PDF](papers/heterotic-sublattice.pdf) · [Audit](W17-PAPER-AUDIT.md) · [Paper II draft](papers/heterotic-fivebranes.pdf) |
| <a name="w24"></a> **W24 — Heterotic positive cone** | Explicit counterexample to the perturbative massless-spectrum conjecture, with the exact charge monoid. Separate follow-up on crepant resolution and gauge rank reduction. [Original preprint](https://hexagonmath.org/2612.04725v2) · [Follow-up 2612.05677](https://hexagonmath.org/2612.05677) (submitted) · [PDF](papers/w24-resolution.pdf) · [Scope](RESULTS.md#w24) |
| <a name="f20"></a> **F20 — Hodge pair counts** | Counterexample to the isolated-pair bound in Grimm–Monnee's Conjecture 1. [Preprint](https://hexagonmath.org/2612.02809v1) · [Scope](RESULTS.md#f20) |
| <a name="f03"></a> **F03 — Self-dual loci** | Counterexample to semialgebraicity in an algebraic flat bundle and a criterion over curves. [Manuscript](papers/self-dual-semialgebraicity.pdf) · [Scope](RESULTS.md#f03) |
| <a name="f17"></a> <a name="f18"></a> **F17/F18 — Rank-two attractors** | Counting and discriminant-descent results under explicit monodromy and Hodge hypotheses. [Counting preprint](https://hexagonmath.org/2612.04034v1) · [Descent preprint](https://hexagonmath.org/2612.04662v1) · [Scope](RESULTS.md#f17) |
| <a name="f22"></a> **F22 — Hodge tadpole** | Mathematical results for generalized Hodge tadpole bounds; physical Calabi–Yau stabilization is a separate open problem. [Preprint](https://hexagonmath.org/2612.02826v1) · [Scope](RESULTS.md#f22) |
| <a name="f21"></a> **F21 — Sharp flux complexity** | Polynomial-format bounds in restricted algebraic and modular cases. [Preprint](https://hexagonmath.org/2612.03174v1) · [Scope](RESULTS.md#f21) |
| <a name="g21"></a><a name="l04"></a><a name="f23"></a> **G21/L04/F23 — Other class results** | Graviphoton theta for specified abelian quotients; six-dimensional anomaly certificates; conditional Dwork-sextic deductions. [Results](RESULTS.md) |

## Catalog

The catalog distinguishes core conjectures, variants and related questions. Each entry has a statement, its status and an initial test, with separate 1–10 scores for importance, research fit and approachability. The complete status register and implication map are in [RESULTS.md](RESULTS.md); the catalog is also available in [machine-readable form](catalog.csv).

| Assessment | Entries |
| --- | ---: |
| Unsolved | 74 |
| Debated | 37 |
| Partial | 36 |
| Disproved | 6 |
| Disproved here (draft) | 3 |
| Challenged | 1 |
| Counterexamples reported | 2 |
| Contradicted in preprint | 1 |
| **Total** | **160** |

## Reproducibility and scope

- Run `python3 build.py` to validate the catalog and regenerate the reading copies.
- See [papers/](papers/) for manuscripts, [RESULTS.md](RESULTS.md) for proof notes and exact certificates, and [SOURCES.md](SOURCES.md) for references.
- Research drafts and preprints are not peer-reviewed by virtue of being listed here. Many results are AI-assisted; internal audits and exact enumerations do not substitute for external expert review.
- A mathematical result or tree-level string-spectrum theorem is not automatically a resolution of a nonperturbative physical conjecture. The detailed register identifies these distinctions.

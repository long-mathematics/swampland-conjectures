# W24: publication-level technical and priority audit
**20 December 2026. Verdict: passes as a counterexample to the perturbative
massless-spectrum statement; external expert review and exhaustive priority
remain pending.** This is an independent computational/mathematical
re-derivation within the present research project, not an independent
human peer review.

## 1. Target and scope

Aldazabal and Ibáñez, *A note on 4D heterotic string vacua, FI-terms and the
swampland*, Phys. Lett. B 782 (2018), 375–379,
[DOI](https://doi.org/10.1016/j.physletb.2018.05.061),
[arXiv:1804.07322](https://arxiv.org/abs/1804.07322), §2, (2.1)–(2.4),
defines the positive monoid using charges of non-Abelian-singlet
holomorphic polynomials of the massless chiral fields. It asserts that this
monoid is a sublattice. Their §1 and abstract specifically motivate a
nearby vacuum restoring supersymmetry by FI cancellation; this is not
a restriction to already FI-cancelled vacua. This scope is confirmed in
the journal publication. We disprove that monoid statement (including
the stronger pure-anomalous sign reversal) at the tree-level orbifold
point. CPT-conjugate particles do not furnish independent chiral
superfields; axionic shifts and dilaton exponentials do not count as
polynomial matter generators.

## 2. Strong embedding and projection (improvement over discovery draft)

Use S0=(2,2,-2,2,2,0,2,2;5,0,2,0,-3,-2,2,-2), the original S1 and S2
in the manuscript, and V=S0/3, A_i=S_i/3. Compared with the discovery
embedding, add the lattice root (0^8;1,0,0,0,-1,0,0,0) to V.
The Gram matrix of the integer vectors is diag(78,36,36);
V^2-v^2=8, A_i^2=4, and every mixed product is zero. All local shifts
satisfy V_g^2-v^2=8+4n^2+4m^2. Thus both conventional modular conditions
and the stronger unmultiplied evenness/orthogonality conditions hold.
The actual revised embedding is tested directly: merely shifting an
embedding by a lattice vector need not universally preserve all phase
conventions in more general orbifolds.

For the standard factorizable A2^3 geometry, theta cycles one pair of
basis vectors e1->e2->-e1-e2, so its Wilson lines are the same on the two
cycles and have order dividing three. The two chosen nonzero lines and
gauge shift have order exactly three. There are 3^3 fixed points,
with three copies per pair of Wilson-line labels. The third Wilson
line is zero. Each constructing element g=(theta,t) has a fixed point.
An element h=(theta^k,u) commutes iff (1-theta)u=(1-theta^k)t.
Since theta has no invariant internal directions, h=g^k. Hence
the twisted centralizer carries no additional independent projection.
The explicit right-moving spinor and vacuum phase in the revised
manuscript give integral action for every massless twisted weight;
the second code checks the phases individually with the strong shift.
The conjugate k=2 sector supplies CPT partners. Generic invariant
torus moduli can be taken away from extra momentum-winding enhancement;
there are no uncounted charged neutral oscillator states since the
shifted lattice minima already exhaust the massless norm budget.

Sources: Ibáñez–Mas–Nilles–Quevedo, NPB 301 (1988), 157–196,
[DOI](https://doi.org/10.1016/0550-3213(88)90166-6);
Giedt, [hep-ph/0204315](https://arxiv.org/abs/hep-ph/0204315),
§§2.3–2.4, 3.3; Plöger–Ramos-Sánchez–Ratz–Vaudrevange,
[Mirage torsion, hep-th/0702176](https://arxiv.org/abs/hep-th/0702176),
Eqs. (5)–(7), (10), (12)–(14), Appendix A. The last source explicitly
distinguishes strong representatives and the required vacuum phase.

## 3. Two genuinely different exact checks

Run from the repo root (without Python -O):
    python3 check_w24.py
    python3 audit_w24_independent.py

The first uses explicit E8 root families and bounded coordinate
enumeration. The second does not import it: generates the E8 roots
by Weyl closure of a simple-root lattice basis (det Gram=1), and
minimizes shifted-block norms by prefix-sum modulo 12 dynamic
programming. In each residue class mod 12 all nearest integer
representatives are used, so the minimum and every minimizer are exact,
without assuming a norm cutoff. Both reproduce the authors'
published benchmark, including the chirality convention.
Both return independently the same gauge algebra, six A1 factors,
144 Q=2 matter weights, 153 Q=0 gauge-lattice matter weights and no
Q<0. Root transitions and weight orbits establish 72 charged doublets
(12 per SU(2)) and 153 Q-neutral non-Abelian singlets.
All 4096 Cartan cubic tensor identities and the even doublet counts
are checked; the trace vector is 18Y with Y=(1^16).
Tr Q=288, Tr Q^3=1152, k_Y=32, hence universal GS ratio 12.
This is not a proof of worldsheet consistency by anomalies alone:
the conventional orbifold construction and modular constraints
are checked separately.

## 4. Sign reversal, and new exact projected monoid result

A two-copy epsilon contraction gives a nonzero non-Abelian singlet
of Q=4, while no negative anomalous charge can occur. The central
element of each SU(2) forces even total multiplicity of its doublets;
each charged chiral field is a doublet for exactly one factor.
Thus Q(M)=4 Z_{>=0}, not a group (a stronger determination than just
nonnegative Q). The product of one bilinear for each of the 24
species before the three-copy factor has Abelian vector 6Y and
Q=96. Both codes verify the actual vector sum. The polynomial
is nonzero because each contraction uses independent fields, and
the polynomial ring is an integral domain. Global identification
by a gauge-group central quotient does not negate invariance under
the connected derived group; we only specify the gauge algebra.
This avoids the weaker objection of proposing an arbitrary charged
field with no non-Abelian-singlet operator.

At leading massless-scalar D-term order the positive FI term has the
same sign as every nonzero charge, so no massless matter VEV cancels it.
This is not an assertion that there is a stable finite-coupling
Minkowski vacuum with uncancelled D-term, nor any conclusion about
massive modes, string-loop backreaction, the dilaton runaway, the
full Kähler potential away from the orbifold point or nonperturbative
effects. No general WGC claim follows.

## 5. Priority assessment

Searches performed on 20 December 2026: broad and exact title
searches, direct arXiv identifier/DOI and citation-string searches,
arXiv full-text searches for "positive cone conjecture",
"Fayet-Iliopoulos" with "same sign"/"opposite sign"/"cannot be
canceled", and Z3 Wilson-line classification searches. Checked:
- The original 2018 publication: the authors give the hypothetical
  field-theoretic one-sign example and conjecture heterotic string
  consistency excludes it. Our model is a perturbative string
  construction, not the hypothetical two-field EFT.
- Giedt (2002), hep-ph/0204315, studies a standard-like restricted Z3
  landscape; ours has no SU(3) and is outside that phenomenological
  class. This does not exclude an equivalent embedding elsewhere.
- Kobayashi–Nakano (1996), [hep-th/9612066](https://arxiv.org/abs/hep-th/9612066),
  develops anomalous U(1) classification methods. Gmeiner et al.
  (2002), [hep-th/0208146](https://arxiv.org/abs/hep-th/0208146),
  studies local anomaly cancellation. Neither located result resolves
  this monoid conjecture.
- Cleaver–Clements–Faraggi (2002), [hep-ph/0106060](https://arxiv.org/abs/hep-ph/0106060),
  non-Abelian fields restore flat directions in the studied example.
- Cleaver–Faraggi–Manno–Timirgaziu (2008),
  [0802.0470v2](https://arxiv.org/abs/0802.0470v2), §5, analyzes
  candidate physical D-flat directions lacking stringent F-flatness.
  It does not prove absence of all D-flat directions or give this
  same-sign spectrum obstruction. This is an important precedent
  for the supersymmetry-breaking motivation and is cited in the draft.
- Type I/IIA orientifold counterexamples already discussed by
  Aldazabal–Ibáñez are not heterotic examples.
- Later literature on anomalous FI terms in nonsupersymmetric
  heterotic models (e.g. [DOI](https://doi.org/10.1140/epjc/s10052-023-12059-9))
  addresses theories without the same tree-level chiral premise.
- Direct forward citation list retrieval from OpenAlex/INSPIRE
  was unavailable (OpenAlex rate limited; direct API endpoints
  inaccessible). Therefore the priority search is substantial
  but not exhaustive. No claim of first-ever same-sign heterotic
  embedding or demonstrated inequivalence to every earlier model.

## 6. Publication decision

Recommend a short research note with exact source and both checkers,
explicitly scoped to the original perturbative spectrum statement.
The second audit removed the most plausible projection/representative
objection and obtained the exact projected monoid. Recommend asking a
heterotic-orbifold specialist (ideally the original conjecture authors)
to check the strong embedding and the one-loop interpretation before
formal journal submission. This is not external peer review. 
## 7. Final submission audit and deposit

On 20 December 2026 both independently implemented Python checks and the
repository validation suite passed again. The final five-page manuscript
uses a standalone 10-point article with one-inch margins. All eight
bibliographic records were checked, with the following foundational
references added or expanded:

- Dine–Seiberg–Witten, *Fayet–Iliopoulos terms in string theory*,
  NPB 289 (1987), 589–598,
  [DOI](https://doi.org/10.1016/0550-3213(87)90395-6), for the FI mechanism.
- Kobayashi–Nakano, *“Anomalous” U(1) symmetry in orbifold string models*,
  NPB 496 (1997), 103–131, [arXiv](https://arxiv.org/abs/hep-th/9612066),
  Eqs. (25)–(26), for Green–Schwarz universality.
- Gmeiner et al., *Localized anomalies in heterotic orbifolds*,
  NPB 648 (2003), 35–68, [arXiv](https://arxiv.org/abs/hep-th/0208146),
  distinguishing local and global anomalies.
- The Cleaver et al. journal record was confirmed as PRD 78 (2008),
  046009, [DOI](https://doi.org/10.1103/PhysRevD.78.046009). Its absence
  of simultaneous D-flat and stringent F-flat directions is not our
  all-D-flat leading-FI obstruction.

Repeated targeted priority searches did not identify an earlier resolution;
the limitations of Section 5 still apply. The locally rendered five-page
PDF was inspected and Hexagon's private pdfLaTeX preview compiled
successfully. The uploaded ZIP contains the main TeX file, both exact
scripts and their recorded outputs in the permitted anc/ directory.

**Submission:** Hexagon **2612.04725**, received 20 Dec 2026, 06:36 UTC.
Status at receipt: submitted, queued for processing and moderation
(not yet published). Contributor Christopher D. Long; CC BY 4.0;
primarily AI-generated text; human understanding: no parts; math-ph;
MSC2020 81T30. No external specialist review claimed.

[Exact uploaded source ZIP](papers/heterotic-positive-cone-source.zip):
SHA-256 `582bee02819ac51a6a041f09b9dc6baf32a5f38aa04ac1695d63afe93d980c1f`.
Hexagon receipt's **source-package** SHA-256 (server package, distinct
from the uploaded ZIP hash):
`665a7c884a4f963fa5759cf171d25ec6254fa4f723c80c4aff8fadf50965ace6`.

A Hexagon deposit is not a referee report. The scientific recommendation
remains publication as a tightly scoped preprint, with specialist review
before formal journal submission.

## 7. Strengthening and pre-publication correction (20 December 2026)

The previous findings remain valid, with the following sharpenings. The
51 distinct neutral singlet weights sum to zero before copying, so their
monoid is their rank-nine integer lattice L0. For each of six SU(2)
factors there are four species, each with three copies. Center parity
forces even degree per factor; every pair of doublets can be contracted
using distinct variables. Thus all invariant weights are generated by
the neutral weights and the 60 possible bilinear weights. The strengthened
[integer certificate](check_w24_monoid.py) independently reconstructs
these from both earlier spectrum algorithms, reduces the neutral lattice
using unimodular integer row operations, certifies equality of the two
lattices, and verifies all 59 bilinear differences in L0. The complete
monoid is L0 + N_0 b, Q(b)=4, abstractly Z^9 plus N_0. In units of six
times the charge vector, a pure anomalous vector of Q=4 would be
half-integral, whereas a concrete product of two bilinears and two
neutral singlets has vector 3Y, i.e. physical charge Y/2 of Q=8.
Consequently the pure ray is exactly N_0 (Y/2). Orthogonal projection
along Y extends L0 by index two. The real cone is the full half-space.
All three exact verification scripts pass; see their recorded outputs
in the uploaded source and the repository.

**Anomaly-free class theorem.** Suppose the projected trace vanishes
and every species admits a homogeneous H-invariant using only copies
of that species, of positive degree e_i. Multiply the trace relation
by a common multiple of e_i to obtain a positive integral relation
among the projected invariant charges e_i pi(q_i). Thus each is invertible
in the projected monoid. For any projected invariant charge u,
a common multiple e gives eu in the subgroup generated by these
invertible charges, whence -u=(e-1)u-eu also belongs to the monoid.
This proves sign symmetry and a sublattice under the stated hypotheses,
including the standard symmetric factorizable Z3 shift models with
at most two independent Wilson lines, A1-product non-Abelian algebra,
and no additional discrete projections. The general heterotic
anomaly-free positive-cone conjecture is **open**. The anomaly-free
field theory SU(5) x U(1), 10_1 + 5bar_{-3} + 1_5, is a counterexample
to deduction from anomaly cancellation alone; the SU(5) pair of
representations has constant invariant ring by a dense orbit, leaving
only the charge-five singlet. No heterotic realization is claimed.

**Perturbative tower and runaway.** The paper gives an explicit
rank-nine sublattice of nonanomalous Abelian charges using three
times the intersection of the gauge lattice with the anomaly-free
Abelian Cartan. The construction is at tree level, and does not compare
all minimal masses to finite-coupling extremality. It is compatible with
Heidenreich–Reece–Rudelius's earlier sublattice WGC result. Leading
K=-log(S+Sbar), f=kS and FI term proportional to 1/s at the matter
origin yield V proportional to s^{-3}; no finite dilaton stationary
point on that leading trajectory. No all-orders conclusion.
Massive physical antiparticles and holomorphic massless generators
are distinct; the anomalous gauge boson has a Stueckelberg coupling.

**Exploratory scan (not a proof or exhaustive classification).** The
seeded [scan](scan_w24_followup.py) sampled 1,250 two-line and 1,250
three-line modular-condition residue tuples; 1,751 were skipped for
oscillator sectors, leaving 749 ground-state-only, 722 with nonzero
trace. One one-sided candidate passes the factorized cubic tensor
test, has 12 gauge roots and weight histogram 153 neutral / 144
positive. Strong representatives, all projection rules and equivalence
to W24 remain unchecked, so no new inequivalent counterexample is
claimed. This exploratory scan is not included in the manuscript's
three exact ancillary certificates.

**Reference and priority check.** Beyond the original eight references,
the revised paper verifies the ADS chiral SU(5) field theory
(DOI 10.1016/0370-2693(84)90227-2), Shadmi–Shirman
(hep-th/9907225), Huh–Kim–Kyae (0904.1108, a related hidden-sector
construction, not a demonstrated orbifold-point counterexample),
Heidenreich–Reece–Rudelius (1606.08437, JHEP 08 (2017) 025)
and Bonnefoy–Dudas (1809.08256, leading heterotic dilaton/FI
discussion). The criterion and strengthened computed monoid are not
identified in the targeted literature search. No exhaustive priority
or independent human specialist check is claimed.

**Corrected submission receipt:** Hexagon 2612.04725, received
20 December 2026, 06:57 UTC; queued for screening at receipt.
Hexagon allowed the earlier package to be paused and corrected
before publication; identifier retained, old package preserved in
private history, not an additional public version. Seven-page
TeX manuscript and three ancillary Python scripts plus three logs
passed private pdfLaTeX compilation before the final submission.
Author Christopher D. Long; CC BY 4.0; primarily AI-generated;
human understanding: no parts; math-ph; MSC2020 81T30.
[Current exact uploaded source ZIP](papers/heterotic-positive-cone-source.zip)
SHA-256 `e25e6a3fd9b9ea922b56b88db4d072cb251d4f6daccc563989d2cf6eabc720ab`.
Hexagon's corrected server source-package SHA-256
`6e52905c5c19ede695aa6effda7dada5093c5c49ed784c2cc9b9e84432c5d6a3`.
The earlier ZIP hash and receipt in Section 6 are historical and
refer to the previous Git revision. Publication and moderation are
separate from the verified receipt. The strengthened work is suitable
as a narrowly scoped preprint, not a claim that the general
anomaly-free conjecture or WGC has been resolved.

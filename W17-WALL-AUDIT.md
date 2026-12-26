# Audit of the W24 six-insertion calculation

26 December 2026 · [Research note](W17-WALL.md) · [Previous audit](W17-II-AUDIT.md)

**Verdict.** Pass for the Borel source equation, the restriction of the smooth covering anomaly, the relative square identity, and the finite classifications. No certification of physical wall boundary conditions, a confined monopole, or a counterexample. The cross-checks below use separate derivations and implementations by the same AI investigator. External expert review is outstanding.

## Independent unit calculation

Take the free single-string multiplet of [Shimizu and Tachikawa, Table 2](https://arxiv.org/pdf/1608.05894) and the level-one $E_8$ lattice sector. All the displayed numerators are in the integral even-sum $D_8$ lattice, so the order-three action lifts to the continuous spin cover of the UV flavor symmetry. In the positive orientation the four real right-moving fermions transform as $(2,1,2)$. The $l$ doublet is trivial on the rotation and the $R$ doublet has weights $\pm 1/2$ modulo three. This gives two charged complex fermions. After orientation reversal the chiralities reverse and the tangent spin factors interchange. The weights $\pm 1\pm 1/2$ give one charged and one neutral complex fermion. Retaining the same fermion representation while just negating the anomaly gives an incorrect test.

Directly summing the two-dimensional chiral indices, the eight complex flavor fermions give $\pm s^2/2$ and each charged complex spin fermion gives $\mp 1/2$. On the walls selected by the source equation the resulting coefficients are $2-1=1$ for a positive segment and $-1+1/2=1$ modulo three for a negative segment. The opposite M5 source sign gives zero in either case and fails the required Bianchi equation. This sign test is consequential.

There is a second check from the twist of the chiral lattice and free fermions. For the lattice shift $s/3$, the minimum chiral momentum weight is $\min_{\lambda\in E_8}\|s+3\lambda\|^2/18$. For a complex NS fermion with centred twist $\pm 1/3$ it is $1/18$ relative to the untwisted ground state by bosonization. The ordinary nonchiral bosons contribute equally on both sides. This compares symmetry-dependent ground spins, with the untwisted gravitational phase removed.

| Required unit | Minimum squared numerator | Multiplicity | Left minus right shift $\Delta$ | $6\Delta$ mod 1 |
|---|---:|---:|---:|---:|
| Positive on the $D_7$ side | 4 | 1 | $2/9-2/18=1/9$ | $2/3$ |
| Negative on the $A_8$ side | 8 | 9 | $1/18-4/9=-7/18$ | $2/3$ |

The order-three coefficient is $9\Delta$ reduced in the integers localized at three. This follows termwise from the charge squares, since changing a lattice momentum changes nine times the spin by a multiple of three and the centred fermion weights give the same reduction. Six turns clear the NS sign. The table is a covering calculation. It is not a construction of a modular invariant twisted Hilbert space at the interacting singularity.

## Attempts to falsify the result

- **Wrong Dirac form.** The rank-one two-segment pairing is singular, with null vector $(1,1)$. Dropping the opposite-wall cross term makes this full string anomalous even in the pure finite test. For a stack, summing unit terms plus $\binom a2+\binom b2-ab$ reproduces the restricted anomaly.
- **Extra wall charge.** Adding $(1,1)$ at a site preserves the pure test. It changes the continuous probes by the full-string term. Subtracting it even when comparing different values of $K$ would mask a genuine distinction.
- **Changed side class.** If the tensor residue is shifted to $t+\delta$ but the covering anomaly is held fixed, its coefficient becomes $(\delta^2-t^2)/2$. No common shift cancels it everywhere. A site-dependent shift $\delta=t$ would reverse the required residue and pass the bare pure test. This is a counterexample to a shift-independent obstruction. A consistent change to the worldsheet coupling as well must be recomputed.
- **Loss of rank.** The second calculation tests all assignments against the 15 differences of coordinate units with the first unit. They are cocharacters perpendicular to $Y$ and span that hyperplane modulo three. This suffices since reduction of the even integral and half-integral lattice is ordinary coordinate reduction at the odd prime. The same four assignments survive. This does not determine the actual magnetic lattice after Higgsing.
- **Local versus diagonal.** The restriction $H^8_G(D)\to\bigoplus_f H^8(BG)$ is an isomorphism here. Summation of worldsheet classes would miss the six separate restrictions. Conversely the anomaly under a diagonal finite symmetry vanishes, so demanding six autonomous gaugings is an extra physical hypothesis.
- **Choice of inflow.** The square is a local relative identity and the inverse three-cocycle is explicit. Simply restricting differential forms to a flat finite bundle would give zero and lose the torsion. A new fixed-locus theory can change the integral refinement, and the subtraction of the full-string response must have an actual physical source. Neither the cohomological identity nor the smooth cap anomaly of Paper II proves that the singular theory realizes it.

## Reproduction

From the repository root with Python 3.10 or later and assertions on, run

~~~sh
python3 check_w17_wall.py
python3 audit_w17_wall.py
~~~

[Direct calculation](check_w17_wall.py) uses explicit roots, plane equations and the full pairing. [Separate calculation](audit_w17_wall.py) reads the numerators from the resolution manuscript, enumerates shifted lattice shells by coordinate congruences and squared length, builds planes as translates of spans, and checks neutral probes. The squared-length cutoff is sufficient because a nonempty shell is found within the cutoff in every coset and every shorter vector is included. Neither imports the other.

Observed on 26 December:

- 27 fixed sites, 54 local wall holonomies, 243 residue pairs, 2,187 mixed polynomial tests.
- 36 balanced planes and 2,304 labelled minimal assignments. 144 pass the diagonal mixed check, four per plane.
- 18 positive and 18 negative active unit choices with the spins above. The inactive blocks have minimum squared numerator six and multiplicity three.
- The exponent cocycle passes all 81 bar differentials and pairs to one before negation on $\sum_{r=0}^2[1|r|1]$. This is a cycle by cancellation of consecutive terms in the bar boundary.
- Changing the sign of the source, deleting the cross term and changing the background supplied negative controls. Stack tests through seven of each type supplement the all-integer identity.

## Priority and scope of the search

Targeted web and literature searches on 26 December 2026 covered heterotic $C^3/C_3$ walls, the $SU(9)$ and $SO(14)$ embedding, E-string worldsheet anomalies, M2/M5/M9 orbifolds, little strings, localized inflow and confined monopoles. The following are prior inputs.

1. [Ganor–Sonnenschein](https://arxiv.org/abs/hep-th/0202206), especially Appendix A, already discuss the local embeddings including the two active types up to exchange of walls. [Gmeiner et al.](https://arxiv.org/abs/hep-th/0208146) analyze localized heterotic gauge anomalies with Wilson lines. [Claussen–Kaplunovsky](https://arxiv.org/abs/1606.08081) discuss the strong-coupling fixed-plane sector, focusing on another embedding. These sources warn against treating separated endpoints as independent by default.
2. [Haghighat et al.](https://arxiv.org/abs/1406.0850) give the brane projectors and full-string picture. [Kim et al.](https://arxiv.org/abs/1411.2324) give the worldsheet theories. [Shimizu–Tachikawa](https://arxiv.org/abs/1608.05894) provide the inflow and E-string anomaly including its Euler self-term. [Kim–Lee–Park](https://arxiv.org/abs/1801.01631), equations (3.31)–(3.34), supply the two-wall pairing and full-string decomposition. [Choi–Rey](https://arxiv.org/abs/1710.07627) relate modular phases and heterotic M-theory consistency.
3. [Ohmori–Shimizu–Tachikawa](https://arxiv.org/abs/1404.3887) give the smooth anomaly polynomial. [Monnier](https://arxiv.org/abs/1310.2250) discusses the differential field and torsion constraint. [Zhang](https://doi.org/10.1007/JHEP12(2026)194) treats perturbative orbifold inflow including transverse ALE orbi-instantons. The W24 rotation also acts on the M5 tangent directions. [The cyclic cocycle](https://arxiv.org/pdf/1811.05446) is standard.
4. [Etheredge et al.](https://arxiv.org/abs/2502.14951) and [Reece–Rudelius](https://arxiv.org/abs/2603.04494) supply the confinement proposal and examples. The single-fibre six-end minimum with arbitrary signs was already in our [Paper II](papers/heterotic-fivebranes.tex).

The search did not locate the specific W24 assignment classification, the constant six-site residual class with the stated source constraint, or its fibrewise three-primary relative calculation. These are applications of existing tools. There is no priority claim for the general inflow, a new gauging prescription, or physical confinement. The search is non-exhaustive.

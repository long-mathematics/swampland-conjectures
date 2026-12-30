# D08 · Sharp Kähler distance bounds

29 December 2026 · Christopher D. Long · [Manuscript](../../papers/brane-distance.pdf) · [TeX](../../papers/brane-distance.tex) · [Review issue #63](https://github.com/long-mathematics/swampland-conjectures/issues/63)

**Partial.** The revised draft proves bounds on curve and divisor volumes. The brane distance conjecture in these directions still requires physical input. [Audit of Theorem 9 and priority review](theorem-9-audit.md) · [Audit of the December 28 draft](geometric-audit.md)

## Results and limits

- Theorem 1 uses real cone elements. Theorem 2 gives the sharp two-point constant $\sqrt{2/3}$ for suprema over D05 tower classes and prime divisors. Attainment by a physical charge is a separate question.
- Theorem 3 gives finite pointwise numerical tests on a rational polyhedral cone. Theorem 4 attains rate one on the Enriques quotient, including exact endpoint distance modulo biregular automorphisms. Proposition 5 concerns surface pairings.
- Proposition 8 gives geometric realizations assuming semiampleness. On the general bicubic no fixed D05 tower class shrinks at the genus-one end. A stable sheaf with a multiple fibre cycle does not establish a single-particle spectrum.
- Theorem 9 fixes a single numerical product on each eventually minimizing ray staying on a tail in one finitely generated rational nef cone in one marked Kähler chamber. The logarithmic decrease is $\beta s+a_0+O(e^{-cs})$ with $\beta\ge1/\sqrt3$. If $\beta<1$, a fixed square-zero divisor gives $\alpha s+b_0+O(e^{-cs})$ with $\alpha\ge1$. The estimates need no semiampleness. They do not give inequalities for derivatives of the remainders.

### Further results in the research notes

* [Derivative estimates and rigidity](rates.md) prove eventual pointwise alignment for a single numerical mass. At the critical decay rate the geodesic agrees exactly with a gradient integral curve on a tail.
* [Quotient theorem](quotient.md) and [endpoint comparisons](comparison.md) extend the estimates to the movable interior with flop walls modulo numerical pseudo-automorphisms. They assume finitely many rational effective nef charts up to the group. [The tetraquadric](wehler.md) has this property independently of recent preprints.
* Independent audit is pending. The earlier manuscript contains the fixed-cone expansion. The new notes, including the derivative argument, stand separately. Neither the identification of an entire physical tower through the walls nor fundamental-string status is concluded.

### Stable sheaves at the genus-one levels

* The [full fiber calculation](fibers.md) gives the sheaf scheme and the genus-zero and genus-one indices at every positive multiplicity in a flat genus-one fibration over a smooth surface, including reducible fibers.
* The [nonflat argument](nonflat.md) gives nonzero vanishing-cycle cohomology at every even multiple for a [specified orientation](orientation.md), with a sufficient condition for odd multiples too. [Examples and limitations](fiber-tests.md) include the Enriques quotient and a bicubic with a surface fiber.
* These are separate research drafts with independent review pending. The spectral identification and continuation through flops still require physical input.

### Surface fibers and the combined statement

The [combined statement](transport.md) gives one integral charge with nonzero oriented sheaf cohomology in every positive multiple on the adapted models of the rate theorem. On the genus-one branch there is a common complex plane of classes through changes of model, after choosing signs. On the critical branch the [surface argument](surfaces.md) uses the [sign comparison](surface-signs.md), a [relative transform](abelian.md) for abelian surfaces and [monodromy under birational comparison](families.md). See the [examples and audit questions](surface-tests.md). These are research drafts. A physical tower interpretation remains separate.

## Local reproduction

From the repository root, with Python 3, SymPy, mpmath, and a standard LaTeX installation, run

```sh
python3 research/d08/verify_d08.py
python3 research/d08/check_d08_audit.py
python3 research/d08/verify_rays.py
python3 research/d08/verify_rates.py
python3 research/d08/verify_fibers.py
python3 research/d08/verify_surfaces.py
(cd papers && latexmk -pdf -halt-on-error brane-distance.tex)
```

| Script | Scope | Recorded output |
|---|---|---|
| [verify_d08.py](verify_d08.py) | Original symbolic identities and sampled geometries | [output.txt](output.txt) |
| [check_d08_audit.py](check_d08_audit.py) | Independent checks of normalization, monomials, bicubic and comparison constants | [audit_output.txt](audit_output.txt) |
| [verify_rays.py](verify_rays.py) | Exact separation and cometric checks, high-precision comparison paths in §4 | [rays_output.txt](rays_output.txt) |
| [verify_rates.py](verify_rates.py) | Wall cubics, comparison chord, gradient estimates and critical geodesic | [rates_output.txt](rates_output.txt) |
| [verify_fibers.py](verify_fibers.py) | Chern numbers, sign and torsion identities, triple-point counts | [fibers_output.txt](fibers_output.txt) |
| [verify_surfaces.py](verify_surfaces.py) | Poincaré transform, dimensions, sign and parity tests | [surfaces_output.txt](surfaces_output.txt) |

These scripts check finite statements and examples. The limits and all-ray quantifiers depend on the proofs in the manuscript and notes. No hosted workflow is needed.

Claude (Anthropic) produced the original draft and first script. ChatGPT (OpenAI) produced the revisions, two audit passes, further research notes and additional scripts. No human verification is claimed. The separate W13 priority update in the original commit is unchanged.

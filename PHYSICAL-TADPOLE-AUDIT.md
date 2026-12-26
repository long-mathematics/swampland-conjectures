# Audit of charge and stabilization on fourfolds

16 December 2026 · Research draft · [Paper](papers/physical-tadpole.pdf) · [Verification suite](tadpole/) · [Transcript](tadpole/verified.txt)

**Disposition.** The finite certificates pass. The arguments below support the restricted results in this draft. Independent expert review is pending. The physical Tadpole Conjecture remains open. No global charge minimum or priority claim is justified by the search.

## What changed

| Question | Earlier draft | Audited revision |
| --- | --- | --- |
| Sextic, full quadratic rank | 483/4 | 447/4, three above budget |
| Sextic, charge 435/4 | Rank at least 375 | Rank exactly 415, nullity 11 |
| Sextic, isolated corank one | Charge 495/4 | Same example, exact kernel and cubic, nonzero reduced fourth derivative |
| Nodal double plane paired with six lines | Pure tensor sector | All shifted primitive fluxes excluded through four nodes |
| Five nodes | Pure sector restrictions | Every isolated solution needs total charge 5 or 6 and tensor charge above 4. The rank-two exclusion still needs the pure sector. |
| Elliptic model | Full rank by rational density | Explicit rank at least 2336 at charge 944 and full rank at 2120 |

## Sextic

1. **Geometry and shift.** Adjunction gives second Chern class 15 times the squared hyperplane. Each degree-12 surface projects by an integral subtraction. The signed plane counts for the full, budget and corank-one examples are 3, 9 and 3. The hyperplane-square coefficient after the shift is integral in all cases. A smooth sextic has Picard rank one. It tests the M-theory problem and cannot provide a smooth elliptic F-theory example.
2. **Relative signs.** A common normalization cancels out of the rank and matters for the charge. The plane square fixes it. The alternating Jacobian gives a factor of minus twice the imaginary unit on the last two rows of the type-three construction. Applying the coordinate permutation and signed cycle convention gives the formula in the paper. An independent polynomial expansion checks the equations and the Jacobians modulo 1021. The mixed terms in each square were retained.
3. **Arithmetic.** The socle contractions are −1341, −1305 and −1485. The three full-rank determinants reduce to 88, 8 and 168. The rank of the budget class is exactly 415. All its coefficients lie in the twelfth cyclotomic ring after cancellation. The conjugate identity fixes the squared coefficient norm to 1305 at all embeddings. A 416-row minor is bounded by 1305 raised to 208. The product of the 170 split primes has 2165 bits and exceeds this bound. All four roots at every prime were used. Testing one embedding alone would invalidate the divisibility argument.
4. **Local search limitation.** Lemma 2 counts arbitrary pairs of the specified moves, including intermediate fluxes of larger charge. Opposite terms that cancel reduce to a single move. Equal entries on the same side only raise the cross-term bound. The scan uses all 6124 plane differences surviving the individual cutoff, with 71206 pairs passing the sum cutoff. No two-move correction reaches budget even if rank is ignored. This says nothing about longer paths, other fluxes or the full shifted lattice.
5. **Higher derivatives.** The exact kernel for the rank-425 example is verified over the original number field. The straight-line fourth derivative alone vanishes modulo 109. The correction from solving for the complementary fields is 48, giving 61 after subtraction. The exact cubic vanishing and nonzero reduced quartic give local length three. This isolated example exceeds budget by 15.
6. **Budget kernel.** The separate diagnostic in `jet_probe.py` contracts the third and reduced fourth derivatives at the rank-415 witness. Both vanish at the displayed prime 109. This single-prime test proves neither characteristic-zero vanishing nor a flat family. It gives no isolation certificate. **25 December follow-up.** A separate [characteristic-zero proof](papers/fermat-curve.pdf) establishes a smooth curve in the Hodge germ for this class. Isolation is excluded. Its full local dimension remains undetermined.

The [Braun–Fortin–López Garcia–Villaflor Loyola paper](https://arxiv.org/abs/2401.00470) supplies the comparison example of charge 587/4. The [complete intersection formula](https://arxiv.org/abs/1812.03964) supplies the period normalization. We distinguish the large-moduli proposal in [The Tadpole Problem](https://arxiv.org/abs/2010.10519) from a numerical extrapolation to an unbudgeted nonelliptic example.

## Resolved Borcea–Voisin quotients

- **Full deformation space.** All second cohomology of the blowup center has Hodge type (1,1), since the second fixed locus consists of rational curves. The full top variation is therefore the product variation. The local period-plane description uses the invariant ample chambers. The zero-similarity case leaves a moving first plane. In the nonzero case the eigenspace condition gives both actual solutions and the tangent-space test.
- **Lattice gluing.** A projection onto the varying summand need not satisfy the shifted lattice condition by itself. The lifted first involution kills the shift after taking the difference with the identity. The doubled projection is integral, and its columns pair evenly with the first anti-invariant lattice. Saturation ensures that the parity rank is measured in the support as well as the ambient lattice. The factor from the determinant of the coefficient matrix cancels the index factor in the complementary discriminant bound. Dropping either factor breaks the proof.
- **Positivity.** Use the Hodge–Riemann relations downstairs, where the original class and the descending projection are primitive for the same Kähler class. An ample pullback across a blowup cannot simply be assumed. The tensor charge is bounded by the total charge.
- **Quantitative checks.** The Poisson certificates use exact decimal rationals, a Machin-series enclosure of pi, an interval test at the allowed lengths, and Taylor signs for the tails. The tight comparison at four nodes and rank six is 365 versus a strict lower bound above 366. The rank-two five-node enumeration uses the stronger prescribed residues only when the full pullback equals its projection. Descent and existence at charges 5 and 6 remain undecided.

The family construction is compared with [Cattaneo–Garbagnati–Penegini](https://arxiv.org/abs/1706.01689). No claim is made about all involution types.

## Elliptic model

- The resolution adds one invariant middle class. The smooth Weierstrass shift is integral by [Collinucci–Savelli](https://arxiv.org/abs/1011.6388). The two independent divisor products are handled before computing a primitive norm.
- A plane avoids the isolated quotient point. The normal bundle gives square 188, and subtracting the divisor part gives 184. As a separate check, the ordinary degree-24 cover gives the same primitive square. Its degree 96 enters once in the pairing denominator. In the Hessian the factors from the top form and the pulled-back plane account for the exponent shifts of the weighted coordinates.
- The 14 and 27 surface sums have socle coefficients −472 and −1060 in the weighted normalization. The first leaves 28 units of charge. A modular minor gives a lower bound only for this witness. The second has full quadratic rank and exceeds budget by 1148. These statements use the actual integral surface classes. The independent specialization on 5008 balanced characters checks a polynomial identity only.
- Complex structure is the only stabilization target here. The calculations do not settle extra physical conditions such as stabilization of Kähler or mobile brane fields.

## Reproduction

The revision was checked using the commands in [tadpole/README.md](tadpole/README.md). The finite tests are independently rerunnable. The analytic and geometric steps remain mathematical arguments requiring review. The optional probe is separated from the proof suite to keep finite-characteristic observations distinct from the characteristic-zero results.

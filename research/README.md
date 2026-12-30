# Swampland research review · 25–26 December 2026

[Project](../README.md) · [Results](../RESULTS.md) · [Catalog](../CATALOG.md) · [Baseline before this review](https://github.com/long-mathematics/swampland-conjectures/tree/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a)

**27 December 2026** · [Nine Hexagon submissions, revised bounds, priority review and source archives](hexagon-dec27.md)

This review covers the mathematical claims developed on December 25 and 26. The 160 catalog entries also include questions, standard reductions and suggested tests. A catalog entry is not a claim of a new theorem. The separate reports record internal AI reviews, including independent derivations and attempts to find counterexamples. They are not external peer reviews. Each report identifies prior results and limitations. No exhaustive priority or formal verification claim is made.

[Final audits and Hexagon submissions](hexagon-dec25.md) · G21 2612.08092 · F07 2612.08093 · F03 2612.08094

[Bibliography revisions and submission checks](hexagon-bibliographies.md) · G21 I, W17 I and F17

## Three principal results

### G21 III · Proposed counterexample to Cecotti–Vafa

[Paper](../papers/graviphoton-kummer.pdf) · [TeX](../papers/graviphoton-kummer.tex) · [Submitted ZIP](../papers/graviphoton-kummer-source.zip) · [Hexagon 2612.08270](https://hexagonmath.org/2612.08270) (submitted) · [Audit and receipt](g21-iii-audit.md) · [Certificate, independent implementation and logs](g21-iii/)

The proposed example is a simply connected smooth projective Kummer fibration with Hodge numbers $(30,0)$. The proof excludes real $j$ for every index-four extension of the two-cycle period lattice. Its geometry, topology and interval calculation underwent separate AI checks. Human verification remains outstanding.

### G21 II · Eight Jacobians and the Saito–Yui question

**26 December follow-up** · [Eight intermediate Jacobians for rigid abelian quotients](../papers/graviphoton-spectrum.pdf) · [Hexagon 2612.08246v1](https://hexagonmath.org/2612.08246v1) · [Bibliography review](g21-ii-bibliography.md) · [Independent AI checks, priority review and reproduction](g21-spectrum.md)

The [companion paper](../papers/graviphoton-spectrum.pdf) realizes discriminant $-108$. Its modular rigid example over $\mathbb Q$ has a Griffiths intermediate Jacobian with $\mathbb Q(j)=\mathbb Q(\sqrt[3]{2})$, giving a proposed counterexample to Saito–Yui Question 7.1. The exact eight-value list uses the earlier G21 case reduction. The example itself is independent of that reduction.

[New results, independent checks and priority review](g21-extension.md) · [Singular models and K3 products](g21-products.md) · [Schoen fiber products](g21-schoen.md) · [Integral transfer](g21-transfer.md) · [Frobenius tests](g21-arithmetic.md) · [Decision theorem](g21-decision.md)

The geometric conjecture holds if some projective klt model with trivial canonical bundle has positive augmented irregularity. It also holds for the rigid projective small resolutions in the stated reduced-fiber class. There is an exact decision procedure under an absolute endomorphism hypothesis. These earlier sufficient criteria are independent of G21 III.

### G21 · Real modular invariant for finite quotients

[Paper](../papers/graviphoton-quotients.pdf) · [TeX](../papers/graviphoton-quotients.tex) · [Web proof](geometry.md) · [Audit and prior work](referee-g21.md)

Let a finite group act holomorphically on an abelian threefold preserving a holomorphic volume form. If the quotient admits a smooth projective rigid Calabi–Yau crepant resolution, its integral period lattice gives an elliptic curve with real $j$. This includes nonabelian linear images, translations and fixed curves. The [earlier abelian result](../GRAVIPHOTON-ABELIAN.md) gives the stronger conclusion of an isomorphism of the quotient with its conjugate in that case.

The principal risk was the passage from a rational representation to the actual integral periods. The proof descends endomorphisms by degree-one pushforward, replaces a local norm calculation by an integral orbit sum and treats the residual Heisenberg cocycles by hand. The computations are checks on that proof. The third check examines all 56,632 subspaces of the six-dimensional space over $\mathbb F_3$, obtaining six normalized modules. On the four representative lattices the checks cover 378 cocycles in 60 classes.

[Roan](https://arxiv.org/abs/math/0407193) treats the special cyclic cases. [Gleißner–Kotonski](https://arxiv.org/abs/2204.01414) treat isolated singularities in their classification. The potential contribution is a uniform conclusion for these integral periods including the fixed-curve cases. A classification of orbifold Hodge numbers alone does not determine integral periods. The general question is addressed separately in [G21 III](g21-iii-audit.md).

### F03 · Projecting self-dual classes to the base

[Paper](../papers/projected-flux.pdf) · [TeX](../papers/projected-flux.tex) · [Audit and prior work](referee-f03.md)

In the full primitive integral fourth cohomology of $E_x^3\times E_y$, the projection at square two in $0<y<x<1/2$ is exactly $(\lambda(it),\lambda(it^3))$ for $t>1$. The key issue was exclusion of every other lattice sector. The graph defines global exponential. Even an open subarc cannot be defined in the real exponential field with parameters, by implicit definability and mixed Ax–Schanuel. The four-factor variant recovers the modular function on the indicated ray.

The [earlier marked paper](../papers/self-dual-semialgebraicity.pdf) left projection separate. The [BGST theorem](https://arxiv.org/abs/2112.06995) on o-minimal definability stands. The local obstruction uses earlier functional transcendence theorems. The marked closure result uses standard Nash and fixed-part arguments. No general conclusion on sharp complexity (F21) follows.

### F01 · Minimum string coupling at every charge in the untwisted orbifold problem

[Sharp bound and extremizers](f09/coupling.md) · [Small charges](f09/small.md) · [Exact checks](f09/coupling.py)

For the 16-integer problem in [Antoniadis, Guillen and Lacombe, §4](https://arxiv.org/pdf/2404.18995v3#page=28), the symmetric minimum $g_s=16/N^2$ at $N=4p$, $p\ge2$ holds with all three tori independent. We also give the exact answer for every other charge. A symmetric vacuum attains each minimum. All reduced fluxes have magnitude below $2N$ for $N>0$, even without isolation. This uses the authors' charge before orientifold conversion. Independent review is pending.

With [vanishing superpotential](f09/zero.md) the maximum inverse coupling is $N/(2\sqrt3)$ at multiples of three and $\sqrt{(N^2-4)/12}$ otherwise for $N\ge3$. We also prove the [numerical symmetric bounds](f09/symmetric.md) in [Betzler and Plauschinn, (4.13)–(4.14)](https://arxiv.org/pdf/1905.08823v1#page=37), including the refined residue dependence, and give [sharp thresholds for simultaneous large heights](f09/threshold.md). [Checks](f09/zero.py) · Independent review pending.

### Rates of numerical charges on minimizing rays

**D07 and D08 · Geometric draft.** [Further research notes](d08/rates.md) give the eventual pointwise bound $-(\log(qt))'\ge1/\sqrt3$ for a fixed numerical charge. At the critical rate the ray agrees exactly with a gradient integral curve on a tail. The [quotient theorem](d08/quotient.md) extends the result to the movable interior with flop walls under a finite effective nef covering up to symmetry. [Comparisons across models](d08/comparison.md) and [exact tetraquadric checks](d08/wehler.md) accompany the proof. Independent review and the physical tower interpretation are open.

For a genus-one fibration, a [sheaf calculation](d08/fibers.md) gives $n_{1,mF}=e(B)>0$ at every full fiber multiple when the map is flat over a smooth surface $B$. Even with surface fibers, [nonvanishing in three degrees](d08/nonflat.md) holds at every even multiple for a [specified choice of sign](d08/orientation.md). [Examples and limits](d08/fiber-tests.md) include a case with vanishing genus-zero index. These counting statements require independent review and a physical interpretation.

[Surface fibers](d08/surfaces.md) give nonzero oriented sheaf cohomology at every positive multiple of a very ample section on K3 fibers and at every eighth multiple on abelian fibers. The [combined statement](d08/transport.md) gives one integral sequence of charges on either branch of the rate theorem. On the genus-one branch a common plane can be identified through flops after sign choices. [Checks and questions for independent review](d08/surface-tests.md) · [Orientation comparison](d08/surface-signs.md) · [Abelian case](d08/abelian.md). The groups are not identified with a physical spectrum.

### Testing a logarithmic mass regulator

**G03 · Conditional counterexample, 30 December research draft.** On the [Klein bottle component](g03/README.md) Vafa's single logarithm fails if the full gap remains at least a shape-dependent positive multiple of the inverse size in eleven-dimensional units for each fixed shape. There is also a [fixed-radius test](g03/string.md) and an [area calculation for three mass scales](g03/towers.md). [Lean checks](g03/checks.md) cover the fixed-shape implication and minimization over the specified perturbative spectrum. The hypothesis on all massive excitations needs physical justification and independent review. Euclidean ball growth is compatible with this obstruction.

### Ball volumes through flop walls

**G03/G04 · 30 December research draft.** [Volume growth from intersection cubics](g04/README.md) · [Surface fibers](g04/surface.md) · [Genus-one fibers](g04/genus-one.md). Under the indicated cone covering, the threefold vector quotient has finite, linear or quadratic ball growth. The [two-term expansion](g04/leading.md) identifies the linear leading coefficient with a sum of hyperbolic volumes and the quadratic coefficient with a multiple of $\pi/6$. In finite volume with unbounded diameter the [tail is asymptotic to a single exponential](g04/tail.md). The [examples](g04/examples.md) include a movable quotient with leading volume $4\pi R$. The full scalar space, particle regulator and independent audit remain separate questions.

### Quantization on ordered cubic sectors

**D14 · Partial, independent review pending.** [Hessian ranks](d14/ranks.md) give the [Laplacian coefficients](d14/flags.md) for the indicated classical tower functions in all four ordered cubic patterns, including three different factors. [Exact checks](d14/flags.py) cover 223 orderings. On a [blown-up bicubic](d14/probes.md), changing the divisor can give fractional coefficients despite matching leading behavior. The proposed path fails the geodesic test. [Constituent projections](d14/lattice.md) give a separate sufficient condition under stronger sector hypotheses.

### Scalar Kaluza–Klein levels on Kähler rays

**D13 · Geometric theorem, independent review pending.** [Triple intersections](d13/polar.md) give weights one and two in the stated unwarped model. [Each fixed scalar level](d13/spectrum.md) has a positive limiting coefficient for positive index. A uniform estimate also controls movable string tensions. For smooth threefolds with a klt Calabi–Yau boundary the general argument assumes a recent cone theorem. [One pencil](d13/fibration.md) suffices without it. [An example without the boundary](d13/bundles.md) has fractional numerical weight $3/2$. Other possible lighter states and corrections remain open.

### Integral scaling with competing monomials

**D13 · Conditional theorem, independent review pending.** The [leading weight](d13/README.md) is one, two or three exactly through degree seven under the stated rational homogeneity, frame and constituent grid assumptions. [Lean](d13/Frames.lean) checks the finite implication. There are [51 arithmetic supports](d13/models.py), and [one-ray lattice data](d13/one_ray.py) can give weight 13/5. Five of 66 elementary candidates violate the [all-site extension](d13/lattice.md) on unrestricted grids. The physical conjecture remains open.

### F01 and F02 · One-modulus cubic approximation

[Least coupling and height thresholds](f09/cubic-extrema.md) · [Critical zeros](f09/cubic-zero.md) · [Projection counts](f02/cubic-periods.md) · [SageMath checks](f09/cubic_extrema.py) · [Prime comparison](f09/cubic_zero.py) · [Enumeration](f02/cubic_periods.py)

With the integral coefficients in [Kobayashi et al., §4](https://arxiv.org/html/2612.36249v1#S4) and spatial height at least one, the coupling and height bounds are sharp at each allowed charge. At zero superpotential, charge through 2,000 gives 1,507,859 distinct axiodilatons. Independent review and the effect of changes to the cubic periods remain open.

### F01 and F02 · First isolated fluxes on a smooth threefold family

[Integral lattice and equations](f09/threefold.md) · [Minimum and orbit count](f09/minimum.md) · [Exact certificate](f09/minimum.py)

For the resolved even-sign quotient of three elliptic curves with independent axiodilaton, the first isolated imaginary self-dual fluxes have $Q=2\int F\wedge H=6$. At this square all four elliptic moduli have $j=0$. Under separate full modular groups there are four Hodge and four other orbits. The calculation uses free integral three-forms and keeps the variables ordered.

**Global asymptotic.** In this threefold family the [marked count](f02/threefold.md) of isolated pairs and the total count of components both have leading term $2\pi^8 L^8/8!$ on the Legendre base. The [continuous volume](f02/measure.md) gives three quarters and the [integral cusp sum](f02/boundary.md) gives one quarter. [Exact symbolic checks](f02/flux_volume.py) · Independent review pending.

The [projected count](f02/projection.md) gives leading constant $\pi^8/(8!\,\zeta(16))$ for distinct points of isolated fluxes, topological isolates of the whole projection and all projected components. A uniform estimate for points supporting independent integral labels is the key step. [Algebra and sieve checks](f02/projection.py)

### F02 · Symmetric three-torus counts with vanishing superpotential

[Finite quotient and comparison](f02/torus.md) · [Asymptotics and cuts](f02/torus-asymptotic.md) · [Counts](f02/torus_counts.py) · [Direct audit](f02/torus_direct.py) · [Leading constants](f02/torus_bounds.py)

At charge cutoff $Q^0/192=10$, 108 row lattices give 53 orbits and 42 distinct period pairs. The full orbit result conflicts with [Table 1 of Ishiguro, Kobayashi and Otsuka](https://arxiv.org/pdf/2011.09154v1#page=14) and reproduces the probabilities of Table 2. The secondary term is common to the two label counts. Independent review is pending.

[Distinct period pairs](f02/period-pairs.md) · [Growth and multiplicities](f02/period-asymptotic.md) · [Constant bounds](f02/period-mass.md) · [Exact spectra](f02/period_pairs.py) · [Direct checks](f02/period_direct.py)

For a [fixed axiodilaton](f02/axiodilaton.md), the first charge is realized by one full flux orbit. We give an exact test for every later charge and a [two-term expansion](f02/axiodilaton-growth.md) for the number of distinct values. The [checks](f02/axiodilaton.py) reproduce every orientifold charge percentage in [Table 5 of Kobayashi et al.](https://arxiv.org/html/2612.36249v1#S4.T5).

### F02 · Leading constants for marked self-dual flux counts

[Symmetric fourth power](f02/README.md) · [Diagonal primitive cohomology](f02/geometric.md) · [Three copies and one](f02/pairs.md) · [Two copies each](f02/balanced.md) · [Lattice and tail checks](f02/pairs.py)

For all one- and two-parameter products of four Legendre curves the full primitive counts of isolated pairs and components have a leading term of order $L^{11}$ with error $O(L^{21/2})$. The constants distinguish the multiplicities of the factors.

At square two, the [complete locus](f02/minimum.md) for any even number of factors from four on has $3^k$ projected components and $3^k 2^{2n}$ marked ones for $k$ independent variables and $2n$ factors. [Direct enumeration](f02/minimum.py) checks the minimum at sample centers.

### F02 and F09 · Cusp heights on elliptic products

[Joint height regions](f09/regions.md) · [Hodge exponents](f09/hodge.md) · [Integer certificates](f09/escape.py) · [Vertex checks](f09/hodge.py)

In four independent Legendre variables the largest reduced imaginary part at isolated pairs in primitive fourth cohomology grows as $L^5$ for self-duality and $L^{5/2}$ for Hodge classes. The exponents are sharp in every variable. The joint height regions apply in arbitrary dimension.

### F09 · Truncated periods and certified counts

[Count certificate](f09/README.md) · [Exact algorithm](f09/effective.md) · [Losses and lower bounds](f09/crossing.md) · [Rational estimates](f09/truncation.py) · [Cubic-height example](f09/cubic.py)

For a resolved Calabi–Yau threefold family and independent Legendre products, truncating each pair of periods before tensoring gives exact isolated counts at logarithmic order with a boundary test. At square eight an isolated imaginary self-dual pair already has non-CM periods. General threefold periods remain open.

### F21 · Sharp complexity on elliptic products

[Main result](f21/README.md) · [Period arcs](f21/arcs.md) · [Compact limits](f21/limits.md) · [Remaining comparison](f21/comparison.md)

The marked result for one elliptic variable and the projected result for independent products include non-Hodge self-dual fluxes. The remaining marked product question requires a real analytic comparison matrix. [Lean](f21/Projection.lean) checks the projection identity and recursion given a dimension drop.

### F22 · Sharp Hodge tadpole bound on elliptic products

[Geometric theorem](f22/elliptic.md) · [Equality and minimum isolating squares](f22/rigidity.md) · [Weighted inequality in Lean](f22/Weighted.lean) · [Exact lattice check](f22/hexagonal.py) · [Abstract examples](f22/README.md)

For product polarizations and primitive integral Hodge classes of any even degree, codimension and first-order rank are at most two thirds of the normalized Lefschetz square. Four elliptic curves of $j$-invariant zero attain the ratio. Independent copies do so in unbounded dimension. General variations and the physical fourfold conjecture remain separate problems.

### F23 · Arithmetic restrictions and vertical surfaces

[Exceptional parameters](f23/README.md) · [Local obstruction](f23/pole.md) · [Frobenius test](f23/frobenius.md) · [Trace checks](f23/check.py) · [Interval sieve](f23/sieve.py)

The local argument produces a sphere in the analytic space at a pole. A Frobenius square-class test then leaves just three smooth non-Fermat candidates for rational $(6s)^6$ up to absolute value $10^{36}$. The statements for Hodge classes require comparison.

For every smooth nonzero Dwork sextic, the [two elliptic curves](f23/triples.md) give a description of the affine Chow group. Any surface contributing to the invariant primitive summand must dominate all ten planes of triple sums and products. [Exact checks](f23/triples.py) include the sole split correspondence.

The [ninety K3 fibrations](f23/blocksums.md) require dominance over every plane of three block sums. The normalized image at fixed generic product of block sums with the indicated powers must carry a prescribed Jacobian factor. [Checks](f23/blocksums.py) cover all three boundary graphs and the finite-field test for geometric simplicity.

The [monomial search](f23/monomial.md) rules out surface classes from arbitrary Laurent powers of one parameter at fixed generic triple sum. The coefficients may be algebraic functions of the sum. [Symbolic checks](f23/monomial.py) cover the matching discriminants.

### Dwork sextic at the physical budget

[Result and scope](f23/charge.md) · [Charge exclusions](f23/lifts.md) · [Cusp estimate](f23/cusp.md) · [Period checks](f23/periods.md) · [Noninvariant characters](f23/blocks.md)

At charge at most $435/4$ the [global invariant bound](f23/global.md) leaves $\pm F$ at Fermat for invariant shifted Hodge flux. The [mixed cover](f23/mixed.md) limits all shifted solutions over the complex pencil to at most three real values of $(6s)^6$. Exact centres follow under comparison or for algebraic projections.

### F24 · The Dwork half-shift and exceptional parameters

[Parameter bound](f24/README.md) · [Integral splitting](f24/lattice.md) · [Global marked counts](f24/counts.md) · [Exact checks](f24/check.py)

Every shifted primitive flux has nonzero invariant projection. This gives a subpolynomial bound on the number of parameters for all mixtures of Hodge fluxes. The number of shifted pairs on each large allowed shell has exponent 1749/2. Finiteness of the exceptional parameters over all charges still uses an external input.

### F17 and F18 · Finiteness and charge descent

[Orbit dimension test](f17/README.md) · [Origin of F18](f18/provenance.md) · [Integral transport](f18/README.md)

For rank two outside positive-dimensional strict special subvarieties, a conditional classification gives finiteness or analytic density according to the top-line orbit and existence of a point. It gives finiteness for non-CM planes in either case. The F18 history distinguishes the invariant of a saturated plane from the discriminants of its individual charges.

### F15 and F16 · Projected periods at attractors

[Group calculation and period fields](f16/README.md) · [Comparison hypotheses](f16/comparison.md) · [Lean check](f16/Derivations.lean)

A rank-one charge forces a full symplectic Hodge group on the simple top summand. Under the stated comparison theorem the rational rank of the projected rows determines the number of independent ratios in rank one. Imaginary quadratic values require a CM plane in rank two.

### F08 · A charge-36 cubic-sextic vacuum

[Exact reconstruction](f08/README.md) · [Lattice and ranks](f08/witness.py) · [Determinant](f08/expand.py)

One De Luca–Rajaguru example has charge 36, nonsingular 84-field Hessian and a nonzero mass for the twisted field if present, under the stated couplings. The broader physical audit and original classical question remain open.

### F07 · A non-isolated flux at the charge budget

[Paper](../papers/fermat-curve.pdf) · [TeX](../papers/fermat-curve.tex) · [Audit and prior work](referee-f07.md)

For the [specific shifted class](../papers/physical-tadpole.pdf) at $Q=435/4$ the Hessian rank is 415 of 426. On the slice $F_0+2aXY+2cYZ+2dXZ$ with $(X,Y,Z)=(x_2^3,x_3^3,x_4^3)$ the full Hodge equations give the smooth reduced germ

$$
c=d=-ia/\sqrt{1-2a}
$$

with the square root equal to one at zero. This excludes isolation even allowing higher orders. [Moving triples](f07/cubics.md), a [weighted identity](f07/toric.md) and [two additional parameters](f07/ten.md) attain dimension ten in the ambient space. A [nonzero quintic in the reduced potential](f07/README.md) gives the matching upper bound and implies nonreducedness in combination with the construction. This extension awaits independent review. Other fluxes and the general physical tadpole question remain open. The audit checks signs, normalization, characteristic-zero rank, all ambient rows, convergence and reducedness. The separate 285-dimensional invariant-class example follows from prior complete-intersection theory.

## Further results and corrections

| Scope | Finding | Evidence |
| --- | --- | --- |
| F06 · fixed Fermat point, τ = i, covering-space normalization | All supports give maximum rank per charge $90/22=45/11$. Rank 91 first occurs at 24. Minimum positive charge is nine. Independent review is pending. | [Draft](../papers/quartic-thresholds.pdf) · [LaTeX](../papers/quartic-thresholds.tex) · [All ranks and checks](f06/README.md) · [Revised budgets](f06/budgets.md) · [Three rank-90 germs](f06/critical.md) · [Unique orbit at minimum isolating charge](f06/isolation.md) · [Codimension per charge](f06/dimensions.md) · [Six terms](six-terms.md) · [Charge floor](referee-f06.md) |
| L04 · repeated family on a blown-up ruled surface | The marked-fiber identity and horizontal inequality constrain the ruling. With the prescribed curve and canonical pairings, an effective integral $D\sim-12K$ and order exactly ten on every $E_8$, one marked fiber and $n\le5$ are necessary. Here $T=11n\le55$. Attainment is open. The anomaly-only cap is unchanged. | [Original argument](vertical.md) · [Stronger bound](referee-l04.md) |
| W24 · anomaly-free projection | Products of rank-one factors allow arbitrary matter multiplicities under both trace conditions and a rational projection. The charge group need not be saturated. | [Proof](heterotic.md) · [Audit](referee-heterotic.md) |
| W17 and W03 | Sharp signed wall costs for the indicated 27 characters, a stronger classical stability test and a sharp spectral deficit threshold. These leave dynamical monopole endpoints open. | [Notes](heterotic.md) · [Stability](tube.md) · [Audit](referee-heterotic.md) |
| C05–C08, C10, C22, D03–D04, D07, D14, D16, E03–E06 | Critical slope under a finite polyhedral envelope and definability, FLRW estimates, and torus bounds with a prescribed count. The Gaussian moment inequality is prior work. The hard count does not inherit derivative control. | [Proofs](towers.md) · [Audit and counterexamples](referee-towers.md) |
| F02, F09, F11, F15, F17–F18, F20, F24 | Existing component bound, classical local tests, and conditional implications of recent arithmetic and cone announcements. The new inputs are not independently established here. The [F18 argument](f18/README.md) passes from two to all primes with additional rational linear comparison. [Lean](f18/Transfer.lean) checks the transfer of matrix identities and the local pairing ideal. | [Comparison](comparison.md) · [Audit](referee-f03.md) |

**Correction to the shared charge search.** The old lift filter could discard lattice points near the boundary of a disk by rounding the radius before squaring. The [corrected routine](../verify_tadpole.py) compares with the integer part of the squared radius. The regression includes $(1,1)$ at squared radius two. Repeating the search gave the same four-term maximum, five-term CSV and six-term exclusion. The independent matching and rational rank check includes equality.

## Reproduction

From the repository root use Python 3.10 or later, NumPy, SymPy and a C++17 compiler available as `g++`. Leave assertions enabled. The full run needs room for several million dictionary entries. The three papers can each be built with two runs of pdfLaTeX.

```sh
python3 build.py
python3 check.py
python3 research/verify.py
python3 research/verify.py --full
```

The full command includes the shorter checks. The scripts use the corrected code in this revision.

- [G21 checks](check_heisenberg.py) use exact group and lattice arithmetic. [Second implementation](check_g21_independent.py) · [Subspace and cohomology check](referee_g21.py).
- [F03 checks](audit_f03.py) test the primitive sectors and sample heights. The proof of the analytic and definability assertions is in the paper.
- [F07 checks](check_flux.py) parse the displayed class, count 49 active rows among 426 and test Taylor coefficients. The [independent calculation](referee_f07.py) also compares the earlier manuscript, verifies a rank lower bound modulo 1009 and supplies eleven exact kernel vectors. The all-orders argument is analytic.
- [W17 check](check_wall.py) · [Independent wall enumeration](referee_w17.py). These check finite multiplicities.
- [C++ search](six.cpp) reproduces [118 representatives](six.txt). [Independent residue check](verify_pass.py) · [Field ranks](six_ranks.py) · [Hall and rational ranks](audit_six.py). The [expanded search](sharp_six.py) changes the minimum-charge cutoff, verifies the witness and compares ranks on 5,856 candidates. The [low-charge test](charge_floor.py) excludes all 75 remaining binary supports. The expanded calculation shares the initial support generator. Complete independent reimplementation of that generator remains desirable.

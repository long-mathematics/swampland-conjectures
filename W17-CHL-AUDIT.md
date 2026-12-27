# W17 · Adversarial audit of the CHL electric test and magnetic interaction

27 December 2026 · [Project results](RESULTS.md#w17) · [Electric note](papers/w17-chl.pdf) · [Interaction note](papers/w17-chl-interaction.pdf)

**Verdict.** The fixed-charge counterexample to a central-quotient explanation passes this audit under the specified tree-level, single-string comparison. The order-seven magnetic calculation establishes local positional stability in a prescribed-source model. **The physical confined-monopole conjecture remains open.** This was an internal AI audit, with independent passes on the spectrum, literature and magnetic variational problem. It is not a report of external human peer review.

## What was tested

[Reece and Rudelius](https://arxiv.org/pdf/2603.04494) give a general inclusion in (55) and a further expectation near (62). The latter seeks a passing charge lattice of a central quotient. A failure at twice a root rules out the latter under the chosen test. The inclusion could still hold if a confined magnetic charge pairs nonintegrally with that root. The examples are freely acting, asymmetric prime CHL orbifolds. The conclusion does not dispute the spectra in the specific Wilson-line examples of that paper.

Take the standard lift trivial on the invariant lattice, a pure shift by $1/p$, an unmixed circle and the enhancement specified in §2 of the [electric source](papers/w17-chl.tex). The comparison is $\alpha'M^2/4\le\max(Q_L^2,Q_R^2)/2$ at an exact lattice site. Interpretations as black-hole extremality inherit the provisos in [Heidenreich, Reece and Rudelius, §3](https://arxiv.org/pdf/1606.08437). A state means a perturbative single string with the stated Cartan weight. No binding, loop, nonperturbative, absolute stability or highest-weight sufficiency claim enters.

## Attempts to defeat the electric obstruction

1. **A cheaper lift of twice the root.** At zero covering winding only the untwisted sector contributes. The average of the disjoint section roots is $r=S/p$. A lift $v$ of $2r$ cannot be fixed. Each nonidentity translate differs by a nonzero vector of the rootless coinvariant lattice. Summing the squared differences gives $v^2/2\ge (p+3)/p>1$. Evenness forces at least two. Two distinct sections attain two, their orbit survives projection, and level matching costs one unit on the right. Thus $E_{\min}=1>4/p$ for both primes. This proof uses neither the full CHL character classification nor a numerical lattice search.
2. **An independent check at the geometric plane.** A norm-two lift has zero right component and is an algebraic root on the K3 side. Riemann–Roch makes one sign effective. The nef class in §2 vanishes only on the disjoint sections. An effective sum of them has square $-2$ only for one section, whose projection is $r$, up to sign. This also excludes a hidden root giving $2r$.
3. **Projection or twisted-sector loopholes.** A nonfixed orbit of prime length supplies every eigencharacter for an order-$p$ lift. For a fixed momentum the oscillator phase matters. Away from the dual lattice the starting right excess is rounded upward from $d-1/p$. In a nonzero twist worldsheet translation generates the cyclic group, so matching implements the projection. The twisted Poisson factor cancels the invariant covolume. The untwisted coset proof in §4 uses a unitary weight-zero theta difference and an explicit representative of each norm residue. A supersymmetric trace vanishing at a nonprimitive charge would not suffice to exclude a particle.
4. **Center, multiparticle states and spectator charges.** The adjoint representation descends along every central quotient of the gauge group, including a quotient mixing factors. Its weight and twice that weight remain in the lattice. Two free massless gauge bosons are a multiparticle escape if the question is changed to total energy at fixed charge. Allowing spectator charges also changes the answer. In the aligned plane $-mF/p$ realizes the gauge weight $mr/2$ with $d=0$. At order seven the aligned condition is automatic at the stated enhancement with unmixed circle. The order-five boost in §8 excludes exactly $|m|=1,3,4$ even on the projected test. The projected coarseness there is five.
5. **Subgroup versus gauge symmetry.** For positive $d$, the only passing finite quadratic values are zero and one. Every residue in a finite-index subgroup has arbitrarily positive lifts, and doubling kills the possibility of one. Thus its image must be totally isotropic. Imposing the reflection in $r$ forces the image into $[r]^\perp$. For seven the remaining two negative lines form an anisotropic plane. Additional gauge symmetries could impose more conditions.

| Exact check | Order five | Order seven |
| --- | ---: | ---: |
| Dimension of full finite charge space | 6 | 5 |
| Number of zeros, including zero | 3225 | 2401 |
| Number of zeros perpendicular to the root | 625 | 301 |
| Maximum isotropic dimension | 3 | 2 |
| Maximum with the root reflection | 2 | 1 |
| Least passing index | 125 | 343 |
| Least with the root reflection | 625 | 2401 |

The two index questions were separated in this revision. Neither is the same as the least exponent of the quotient, which is $p$. The reflection condition is for this one root. The original fixed-charge obstruction survives these qualifications.

## Order-seven magnetic calculation

The [interaction source](papers/w17-chl-interaction.tex) keeps linear metric and six-form exchange on the contracted K3, all internal modes and a nonlinear adjoint field minimization with prescribed defects. It compares positions after subtracting common self and infrared terms. Several tests were particularly consequential.

- **Counting singular modes twice.** For different fibers the intersection on the contracted space is $\delta_{ij}/2$, obtained by orthogonal rational pullback. The bulk exchange contains the scalar heat pairing minus this intersection. For coaxial sources the magnetic and scalar terms each restore one quarter in units of $4\kappa^2 T_5^2$. Starting with the smooth intersection and adding the localized terms would create a spurious force.
- **Off-Cartan screening.** On spherical level surfaces enclosing one defect, the nontrivial adjoint clutching loop costs at least $2\pi$ in integrated curvature. Coarea on two separate Dirichlet slabs retains the regular part at the excision spheres. A parallel Cartan reduction attains the lower bound on axis. The scalar estimate uses the norm inequality and a massive infrared regulator. Off axis, groups of four remote images cover the potential loss because $4/7>1/2$. The direct term controls the finitely many remaining images.
- **Location and robustness.** Each nonzero label gives a strict local minimum in the three relative coordinates for sufficiently large period at fixed internal metric. Short-time heat distinguishes intersecting from separated curves. Consequently some opposite-label pair moves off the exact seam. Multiplying the scalar coupling by a fixed nonnegative factor leaves the wells at large period but changes the displacement from exponential to order $R^{-2}$ whenever the factor differs from one. No numerical eigenfrequency or physical value of the coupling was inferred.
- **Character closure.** For the fiber pair in §7, opposite labels recover an independent order-seven class. For rational shifted coefficients $x_j=A_j/B_j$ in lowest terms, and assuming the independent circle character, the dual passes exactly when some numerator is prime to seven. Otherwise a multiple of the root congruent to twice the root modulo seven defeats even the reflected characters. When the criterion holds the indices are $7^3B$ and $7^4B^2$ with $B$ the least common multiple of the denominators. For a single shifting pair both rational outcomes occur densely. An irrational coefficient gives an infinite-index annihilator. Treating an exponentially small shift as zero would give a false finite-lattice conclusion.
- **What could still fail.** A prescribed linking class and scalar boundary term do not construct a microscopic cap. The independently required circle defect is an assumption. A distant annulus can change the boundary holonomy at vanishing extra cost. Relative energies do not prove finite tension or lifetime. The smooth geometric area barrier need not be uniform at collapse. The heterotic weak-coupling calculation and the geometric description have no established common regime here.

The most direct next physical test is to derive the defect action and allowed linking data of one wrapped component at an $A_1$ point, including the spectator charges. Even success there would leave the circle monopole and the endpoint energies to establish.

## Priority and scope of the literature check

The search covered arXiv papers and their references, journal records and indexed Hexagon results. Queries combined CHL, prime order, level, diagonal gauge root, coarseness, central quotient, sublattice weak gravity, confined monopoles, coinvariant theta series and singular monopole interactions. This is a bounded search as of 27 December 2026. Indexing delays, unpublished work and other terminology limit any priority inference.

| Prior work | Use and attribution |
| --- | --- |
| [Etheredge et al., §§2, 3.4, 3.6](https://arxiv.org/abs/2502.14951) and [Reece–Rudelius, §4.6](https://doi.org/10.1007/JHEP11%282026%29222) | Magnetic explanation, projection, circle mechanism and central-quotient expectation. These ideas predate this calculation. |
| [Chaudhuri–Lowe](https://arxiv.org/abs/hep-th/9508144), [Garbagnati–Sarti, §§4.4 and 4.6](https://arxiv.org/abs/math/0603742), [Persson–Volpato, §4.1](https://arxiv.org/abs/1504.07260) | Models, K3 lattices and projected charge construction. Some charge conventions in the literature include extra spectator circles. |
| [Bossard–Cosnier-Horeau–Pioline, Appendix A](https://arxiv.org/abs/1702.01926) and [Möller, §3.5](https://arxiv.org/abs/1905.09629) | Prime CHL partition blocks and the related Leech coinvariant orbifold characters. Möller gives a vector-valued character description using earlier work of Scheithauer. Their leading exponents anticipate the spectral input. No priority claim for those characters. |
| [Griess–Lam, Lemma 4.12](https://arxiv.org/abs/1006.3907) | Explicit rank-sixteen order-five dual coset minima. We give a short common argument in the K3 construction. |
| [Anderson–Barrett–Lukas](https://arxiv.org/abs/hep-th/0602055), [Anderson et al.](https://arxiv.org/abs/hep-th/0606285) and [Albertini et al.](https://arxiv.org/abs/2005.12831) | Orbifold supergravity, localized gauge sector and higher-form defect setting. These references do not establish the assumed microscopic wrapped-source boundary condition. |

I found no earlier statement in the material checked of the central-quotient obstruction at these CHL sites, the sharp pair of subgroup indices, the deformed projected test or the combined order-seven well and character calculation. The defensible priority claim concerns those deductions. A new CHL spectrum, a new general confinement mechanism and a resolution of physical W17 are outside the claim.

## Reproduction

Run from the repository root with Python 3.10 or later, SymPy for the first check and Tectonic for the PDFs.

~~~sh
python3 check_w17_chl.py
python3 audit_w17_chl.py
python3 build.py
cd papers
tectonic w17-chl.tex
tectonic w17-chl-interaction.tex
~~~

[Direct enumeration](check_w17_chl.py) constructs the coinvariant lattice using the fiber components and one section difference. It enumerates all nonzero vectors of dual square at most two with rational bounds. In the following table the multiplicity counts vectors per discriminant class.

| Order | Rank | Determinant | Rank of cross-fiber characters | Square | Multiplicity | Classes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 16 | 625 | 3 | 8/5 | 5 | 120 |
| 5 | 16 | 625 | 3 | 2 | 20 | 144 |
| 7 | 18 | 343 | 2 | 12/7 | 7 | 42 |
| 7 | 18 | 343 | 2 | 2 | 21 | 48 |

[Independent checks](audit_w17_chl.py) use no lattice basis or third-party packages. They compare section lifts against the lower bound, enumerate the finite forms and projected exclusion boxes, check the witnesses and check the interaction normalization, image estimates, axial curvature and rational charge arithmetic. Both scripts passed. These finite checks support the analytic arguments and do not certify the physical assumptions.

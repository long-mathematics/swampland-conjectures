# Heterotic notes · independent mathematical review

I checked W24, the W17 signed network calculation and W03 in `heterotic.md`, and the W17 Yang–Mills argument in `tube.md`. The four arguments work in their stated mathematical models, with a rationality clarification for W24 and a scope clarification for the W17 title. No physical monopole existence, stability or general heterotic conjecture follows. The extra calculations below strengthen the tube test and the finite-radius argument.

## W24 · projected singlet charges

**Clarify the projection.** Use restriction of integral charges to a rational subtorus, or any rational linear map in charge-lattice coordinates. This is the natural interpretation of the preceding paper. If one permits arbitrary oblique projections onto a rational *image*, the assertion can fail. Four singlets of charges $\pm e_1,\pm e_2$ have zero traces but $(x,y)\mapsto(x+\sqrt2 y,0)$ gives a dense additive subgroup of the first axis. The rationality condition supplies discreteness and the rational conic combinations used in the proof.

I checked the following potential failure points.

- A nonconstant one-copy invariant is needed even on an irreducible tensor with a skew invariant pairing. The highest-plus-lowest vector works whenever $\sum m_v\ge2$. A Lie algebra generator either preserves weights or changes one weight by two. Thus its off-diagonal matrix coefficient between the extremes vanishes. Normalizing the two terms equally cancels the diagonal expectation. Polar decomposition then excludes the origin from the orbit closure. This is the usual null-cone criterion, as in [Woodward, §§4–5](https://www.numdam.org/item/10.5802/ccirm.4.pdf). A lone doublet is the sole nontrivial exception.
- With one negative doublet $X$ at a factor $v$, a second doublet there must have value at least $a=-x_X$. For another field with highest weight $m$ at $v$, pairing with $X^m$ maps onto the remaining tensor for each nonzero $X$. Composing with an invariant of degree $d$ produces multidegrees $md,d$ and the inequality $x_Y\ge ma$. In the exceptional remaining-doublet case a strictly positive $x_Y$ forces a negative summand at its other factor by the trace identity. This is a distinct doublet, so contracting it too is legitimate. A zero-valued exceptional field need satisfy no lower bound for the argument to work.
- The index is the sum of the squared weights $m,m-2,\ldots,-m$ divided by two, multiplied by the spectator dimensions. It is a positive integer on incident fields, and equals one only for a lone doublet. The trace thus forces exactly one positive partner of value $a$ at each affected factor. The gravitational trace cancels separately on all these pairs and forces the remaining singlet values to vanish. Exchanging each pair is a semisimple intertwiner, hence reverses the test functional on multihomogeneous singlets. Even a central quotient causes no problem because both representations already descend.
- Reductivity supplies finitely many multihomogeneous generators. The domain property ensures all sums of their charges occur. The closed rational cone is a vector space by separation. If $-Np$ occurs, adding $(N-1)p$ yields $-p$. No normality or saturation claim is necessary.

**Priority.** [Aldazabal–Ibáñez, §2](https://arxiv.org/abs/1804.07322) pose the positive-cone question. [Long, Theorem 3](https://hexagonmath.org/pdf/2612.04725v2#page=5) proves the own-species criterion under the gravitational trace hypothesis. The additional result here trades the own-species assumption for mixed gauge traces on products of $A_1$ factors. I found no matching isolated-doublet argument in the sources checked. Avoid describing this as stronger under identical hypotheses or as a resolution for arbitrary gauge algebras. The mixed traces alone need not imply the vanishing of every cubic anomaly.

## W17 · wall ends

[Paper II, §5](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/papers/heterotic-fivebranes.tex) already gives the product obstruction, site conservation, top-class detection and the optimum six for a single balanced fibre. Here the input is a flat signed source, so the predecessor's six-end example is a different problem. Distinguish W24 as an orbifold label in this calculation from catalog entry W24 above.

**Scope.** The formula $a+bi+cj$ ranges over the 27 specified characters, whereas the full affine space on the fixed set has 81 elements. Either qualify “every affine character” by “of the model” or add $dk$. The mathematical extension has the same construction whenever $(c,d)\ne(0,0)$ by choosing a primitive lift with coefficient $\pm1$ at $j$ or $k$. Each plane remains balanced. This extension changes no physical input about which characters actually occur.

| Source range, each fixed shift | Cost 0 | Cost 12 | Cost 18 | Cost 24 |
|---|---:|---:|---:|---:|
| $a+bi+cj$ | 1 | 22 | 2 | 2 |
| $a+bi+cj+dk$ | 1 | 76 | 2 | 2 |

A signed fibre of orientation $s$ carries the unsigned tensor equation $-j^*t_G$ in cohomology. Its point coefficients in the **oriented** Gysin basis are $-s[i-i_0]$. This is also the projected boundary convention. Multiplying by $s$ a second time in the net would lose the projection formula. Every sheet has zero degree and the signs of the two profiles realize the prescribed residue. The exceptional constant case modifies entries by a multiple of three on two planes with opposite tensor signs, preserving each sheet's total. Allowing singular intersections as separate sheets and arbitrary signed wall insertions is essential.

The Borel filtration upper bound for the kernel in degree two is $3^4$. Indeed $H^2(G;\mathbb Z_{(3)})$ has order three, the norm acts as zero on each Eisenstein summand of $H^1(A)$, and the coinvariant quotient of each has order three. The four independent affine restriction profiles realize the upper bound. In degree four on a fibre the free quotient complement has boundary and no absolute top cohomology. Boundary restrictions have image the zero-sum tuples by the oriented pair sequence. Each sphere-to-link covering multiplies the corresponding top degree by three. This proves the required detection by residues and ordinary degree. On the ambient torus the relative degree-four group instead vanishes by Thom in real codimension six, validating the correction statement with integral data fixed on the free locus.

I reran `python check_wall.py`. An independent dual certificate in `python referee_w17.py` also checks the 81-character extension at each shift. For centered residues $r_f$ put $t=\operatorname{sgn}\sum r_f$. For any integral net $z_f\equiv r_f$ modulo three,

$$
3|z_f|+tz_f\ge 3|r_f|+tr_f.
$$

It suffices to test the nearest representatives on the two sides of zero. Summing kills the signed term on the left when total boundary is zero, with any off-site ends contributing nonnegatively. The constructed nets achieve equality. This verifies optimality without a search cutoff.

[Reece–Rudelius, §§4–5](https://arxiv.org/abs/2603.04494) address heterotic monopole confinement and stability. I did not find this signed optimization there. Neither a cohomological match nor the end count identifies a physical membrane sector or establishes its energy and anomaly constraints.

## W17 · Yang–Mills stability

The component signs, cutoff limit and strict inequality check out on the smooth product cover for the specified orientation-preserving action fixing the external directions, with a positive invariant inner product on the compact gauge algebra. The Sobolev estimate must include the $L^2$ term on this product. The given $DF\in L^2$, finite action and Kato inequality suffice. The radial cutoff error in $d_A^-$ tends to zero. For a null limiting test, Cauchy–Schwarz for the nonnegative quadratic form on cutoffs against any compactly supported test gives zero polarization. Averaging the compact test over the finite group then gives the pointwise equations. This step uses invariance of the original null test, and cannot grant stability of arbitrary nonequivariant tests.

**Stronger test.** Retain the whole two-dimensional quadratic form. In the notation of `tube.md` define

$$
a=\int(\langle V,[X,Z]\rangle-\langle W,[X,Y]\rangle),\quad
b=\int(\langle V,[X,Y]\rangle+\langle W,[X,Z]\rangle),\quad
c=\int\langle U,[Y,Z]\rangle .
$$

The Hessian in the ordered pair $h_1,h_2$ is

$$
4\begin{pmatrix}a-c&-b\\-b&-a-c\end{pmatrix}.
$$

The $12$ component of the self-dual Weitzenböck equation is $D^*DX=-4[Y,Z]$. Since $F_{12}=X+U$ and $F_{34}=X-U$, integration by parts gives

$$
\|DF_{12}\|_2^2-\|DF_{34}\|_2^2=-16c\ \ge\ 16\sqrt{a^2+b^2}.
$$

**The last inequality is strict in the nonflat analytic $\mathfrak{su}(2)$ case of zero signed Pontryagin integral.** If equality held, an external rotation would make $h_1$ null. In the rotated frame put $A=(X,Y,Z)$ and $B=(U,V,W)$. The last three pointwise polarization equations are $[B_i,A_j]=[B_j,A_i]$. Wherever the $A_i$ form a basis write $B_i=\sum t_{ik}A_k$. The bracket identifies $\Lambda^2\mathfrak{su}(2)$ with $\mathfrak{su}(2)$. Comparing the wedge coefficients involving the third basis vector gives $t_{ik}=0$ for $k\ne i$, and the remaining equations give $t_{ii}=-t_{jj}$ for every pair. Hence $B=0$ there. If the basis condition holds anywhere it holds on an open set, forcing $F^-=0$ globally by analyticity. Otherwise $\langle X,[Y,Z]\rangle=0$ everywhere by alternation. Pairing the three cyclic Weitzenböck equations with $X,Y,Z$ and integrating by parts gives $DX=DY=DZ=0$. Finite action on the infinite-volume cover forces $F^+=0$. In either case the zero Pontryagin integral gives flatness. The component algebra is checked symbolically in `referee_w17.py`.

[Stern, Theorem 1.1 and the curvature-contraction argument](https://arxiv.org/pdf/0808.0667#page=1) include a noncompact extension with extra derivative bounds. It is important to mention this. The relevant distinction is the restriction to equivariant variations, which here excludes the internal constant translations. [The repository's earlier dilation test](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/W17-PHYSICAL-NEXT.md) controls curvature norms under admissible dilation. The present calculation instead uses covariant derivatives in **all four** directions of the indicated curvature components. It supplies necessary conditions for stability only.

## W03 · strict finite spectral hull

[Long, Theorem 1 and Table 1](https://hexagonmath.org/pdf/2612.05687v1) give an attained state with $\alpha'm^2/4=P^2/2-1$ for $P^2\ge8$, hence the displayed normalization is correct. This argument needs only the cited spectral input. It never asserts stability or a corrected extremality body.

The cylinder averaging is the Blichfeldt principle. At volume exactly $8D$, integer translate counts with mean eight ensure at least one count of eight or more. Every pair of distinct points is separated longitudinally by at least $1/\sqrt8$ because their squared separation is at least two and their transverse distance at most $\sqrt{15/8}$. The extreme difference has squared norm at least $49/8$, hence at least eight by evenness. Its support value is positive. The claimed radius follows, even with $R^2-2$ in place of $R^2$ in the denominator. Projection works for unchanged masses in the induced metric.

An explicit all-rank version also follows from averaging. Let $\lambda$ be the lattice minimum in length, $P_0$ the onset of the deficit hypothesis, and $n\ge2$ satisfy $(n-1)\lambda/\sqrt2\ge P_0$. Choose $R\ge\lambda$, set $\rho=\min(\lambda/\sqrt2,\sqrt{c/2}\,R^{-\beta/2})$, and require

$$
(R/2)v_{r-1}(\rho/2)^{r-1}\ge nD.
$$

This holds for all large $R$ if $\beta<2/(r-1)$. In a cylinder of length $R/2$ and radius $\rho/2$ the extreme difference now satisfies $P_0\le\|P\|\le R$. The squared support is at least $1+(c/2)R^{-2-\beta}$. Thus the exponent and a finite cutoff follow together. At the endpoint the companion matrix proof is sound. Irreducibility makes every nonzero rational vector cyclic. In the determinant expansion at most one column can come from the eigenline, and the term with none also obeys the stated bound. The endpoint example is for **nonzero** lattice sites. Its obstruction concerns the ordinary hull. The closure can contain the missing limit point.

[Heidenreich–Reece–Rudelius, §6](https://arxiv.org/pdf/1712.01868#page=24) already discuss irrational directions under Higgsing, and [the same authors, footnote 3](https://arxiv.org/pdf/1906.02206#page=6) discuss irrational points missed by the hull of rational extremal states. The approximation threshold is classical Dirichlet/Perron geometry, see [Theorem 10 in these notes](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/diophantine_0.pdf#page=11). The narrow contribution is its formulation for strict squared-mass deficits and a finite spectral certificate with an explicit cutoff. Do not claim priority for the Diophantine exponent or the general distinction between rational directions and the closed hull.

## Search limits

I compared the pinned project material with public and arXiv searches on anomaly-free singlet charge monoids, heterotic Wilson-line counterexamples, fixed-site membrane ends, equivariant stability on doubly periodic four-manifolds, and strict spectral hulls in irrational directions. I found no matching proof of the specific doublet reduction, wall table or restricted two-translation estimate. This does not exclude equivalent statements in a different language, unpublished work or missing index entries. The symbolic tests verify algebra and finite constructions. The topology, analysis and physical hypotheses still require mathematical and subject-matter review.

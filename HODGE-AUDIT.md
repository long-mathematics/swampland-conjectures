# Adversarial audit of the isolated Hodge pair count

16 December 2026 · [Frozen manuscript, commit 2e0a71a](https://github.com/long-mathematics/swampland-conjectures/blob/2e0a71afeeb4e512105c55db0d5f698f809104d6/papers/isolated-hodge.tex) · [Independent finite checks](audit_hodge.py)

**Verdict.** I found no fatal gap for the literal pair count in [Grimm and Monnee, JHEP 08 (2024) 039](https://doi.org/10.1007/JHEP08(2024)039), p. 23. The most important omission is the comparison of two tensor conventions. The argument below supplies it. Lemma 2 survives both a direct check and separate arguments for isolation and monodromy. The paper remains a draft. This is a second AI-assisted analysis of the proof, with access to the original reasoning. No external referee or formal proof checker has certified it.

| Location in the frozen source | Objection | Assessment |
|---|---|---|
| Lines 30–35, 53 | Does the algebraicity input control **all** the tensors being counted? | Add the projector argument below. |
| Lines 53–61 | A countable union of points on a curve can be dense. | The argument avoids whole projected sets of directions before restricting to the curve. Finiteness follows. |
| Lines 63–67 | General lines in the Grassmannian need not include a single line through the prescribed point. | Projection from that point works. Account explicitly for the branch locus and the based loop. |
| Lines 74–79 | Monodromy or the generic group can shrink on restriction. | There is a Hodge-generic point on the line. The connected monodromy is full by two routes. |
| Lines 82–125 | A rank or saturation error might destroy the growth estimate. | The exponent checks out. Six disjoint planes suffice for the contradiction on their own. |

## 1. What counts as an exceptional point?

[Grimm–Monnee v3](https://arxiv.org/abs/2311.09295v3), §3.2, (4.1)–(4.2) and Appendix A, use a bundle with integral vectors in each fiber. A local flat trivialization near $o$ distinguishes any two such vectors. In the universal-cover model, an element identifying two vectors over the **same chosen lift** of $o$ would have to fix that lift. A deck transformation doing this is the identity. Thus monodromy around loops gives no additional quotient of this fiber. The count fixes the norm exactly. There is no divisibility, versality, number-field or elliptic-fibration condition in Conjecture 1.

The discussion following (4.2) suggests a possible intended point count. [Baldi–Klingler–Ullmo v4](https://arxiv.org/abs/2107.08838v4) (BKU), Conjecture 3.5, concerns algebraicity of a locus **in the base**. Once one nonzero integral Hodge vector exists, its multiples already give infinitely many pairs across all norms. That observation alone says nothing about a single norm. We must prove multiplicity at fixed norm, as the draft does.

**Insert after line 30.** Grimm–Monnee allow type $(p,p)$ in every tensor construction. BKU use rational tensors of type $(0,0)$. To compare the jump loci, work in a local flat marking and take any nonzero rational tensor $t$ in a pure tensor construction $T$ of weight $2p$ that is of type $(p,p)$ at our point. With the induced flat polarization $B$, the projector

$$
e_t(x)=\frac{B(x,t)}{B(t,t)}t
$$

is defined by Hodge–Riemann positivity there. Its denominator is locally constant. It belongs to $\operatorname{End}(T)$, itself a weight-zero tensor construction. It is a Hodge endomorphism exactly when $t$ has type $(p,p)$. Indeed its image would be a rational Hodge line, necessarily of middle type by complex conjugation. Conversely the orthogonal splitting of a polarized Hodge line is a Hodge splitting. Thus each new tensor gives a new weight-zero tensor. The reverse inclusion is immediate. Clearing denominators identifies the rational and integral jump conditions. This comparison applies to **every** point of the pencil. Checking one projector at $o$ alone would not exclude accumulation from other types.

## 2. Isolation under a very general slice

**Attempted failure by accumulation.** BKU Theorem 1.1 gives countably many strict special subvarieties. Alone it would not suffice. Corollary 1.6 applies to primitive cohomology over the actual parameter space $U_{4,6}$ and controls the union $P$ of positive-period strict special subvarieties there. It is closed in $U$ and proper by countability over $\mathbb C$. Their full-locus Conjecture 3.5 is unnecessary. The zero-period union can be treated separately.

For a smooth sextic $Y$, the exact sequence for restriction from $\mathbb P^5$ gives $H^i(Y,\mathcal O_Y(k))=0$ for $0<i<4$. The restricted Euler sequence gives 35 ambient vector fields and $H^1(T_{\mathbb P^5}|_Y)=0$. Contraction with a volume form gives $H^0(T_Y)=H^{3,0}(Y)=0$ by weak Lefschetz. The normal sequence then gives rank $461-35=426$ for Kodaira–Spencer. Contraction identifies its image with the differential of the top period line in $H^{3,1}$, all primitive because $H^{2,0}=0$.

Use the **local lifted** period map. An arithmetic stabilizer at the Fermat point could make a differential on the coarse quotient misleading. On the smooth part of a constant-period subvariety the lift takes values in a discrete orbit, so is locally constant. Each zero-period $Z$ consequently has dimension at most 35, including when $o$ is singular on $Z$.

For $Z$ of zero period dimension the image of $Z\setminus\{o\}$ under projection from $o$ is constructible. Its closure has dimension at most 35 in the 460-dimensional direction space. Remove these closures individually. Taking the closure of their **union** instead could discard everything. Also remove the lines contained in $\overline P$. This is a proper closed condition, since a point outside $\overline P$ determines a line through $o$ escaping it. The remaining lines meet $\overline P$ finitely and avoid all other universal exceptional points away from $o$. Countably many proper algebraic sets cannot exhaust any nonempty open set of directions over $\mathbb C$. There is no claim that a rational direction survives.

**Independent check with a weaker input.** Only rank at least two at $o$ is needed. In the Fermat Jacobian ring $\mathbb C[x_0,\ldots,x_5]/(x_i^5)$ the two degree-six monomials $x_0^3x_1^3$ and $x_2^3x_3^3$ survive independently. Differentiating the top residue in direction $g$ gives the class of $-g$ in this degree by [Braun et al., §2.1](https://arxiv.org/abs/2401.00470v2). The locus where the algebraic Higgs map $T_U\to\operatorname{Hom}(F^4,F^3/F^4)$ has rank below two is a proper closed set $E$ missing $o$. Every line through $o$ meets $E$ only finitely. Each irreducible zero-period $Z$ meeting its complement has dimension at most $461-2=459$ at a general smooth point. Its projected closure still misses a general direction. This repeats the isolation proof without needing the global rank-426 assertion. It retains BKU's positive-period theorem.

## 3. Monodromy with the prescribed point

Let $\Delta$ be the reduced discriminant. Projection $\Delta\to\mathbb P^{460}$ from $o$ is projective and every fiber is finite because $o\notin\Delta$. Each line meets this positive-degree hypersurface. Thus the projection is finite surjective, generically étale in characteristic zero. Discard the branch locus and the image of the singular locus. On the remaining nonempty Zariski open $B$, the punctures are distinct and transverse. This proves the assertion behind “generic smoothness” in line 63, even though $\Delta$ itself is singular.

**Check of the incidence argument.** The incidence of full lines is a projective-line bundle. Locally on $B$ the punctures form disjoint sections. One can move them by isotopies supported on disjoint discs away from $o$. The complement $I_B$ is therefore a topological fiber bundle with the constant marked section $s$. For a direction $b$, fiber $C_b$ and $p=s(b)$, exactness gives

$$
\pi_1(C_b,o)\longrightarrow\pi_1(I_B,p)
\xrightarrow{r_*}\pi_1(B,b)\longrightarrow 1.
$$

For any loop class $\gamma$, the element $\gamma\,s_*(r_*\gamma)^{-1}$ lies in the image of the fiber. Evaluation kills the section, hence its whole image comes from this one fiber. No injectivity on the left is needed.

Surjectivity of evaluation is a separate issue. Choose $y\in C_b\setminus\{o\}$. Off the section evaluation is an isomorphism onto the open $W$ of points in $U\setminus\{o\}$ whose direction lies in $B$. With base point $y$, a loop in $U$ can be perturbed relative to its endpoints to miss every stratum of $U\setminus W$, all of real codimension at least two. Hence $\pi_1(W,y)\to\pi_1(U,y)$ is onto. Transport base points along a path from $o$ to $y$ **in this fiber** and its image in $U$. This gives surjectivity at $p$ even though $o\notin W$. The argument proves the claim for every $b\in B$.

**Independent topological check.** [Beauville, pp. 9–10](https://math.univ-cotedazur.fr/u/beauvill/pubs/mono.pdf) invokes Zariski surjectivity for a sufficiently general pencil. To apply it to a prescribed-point pencil, join the latter to a general line inside the connected open of transverse lines in the full Grassmannian. Pull back the family of punctured lines along this path. It trivializes over the interval, so evaluation gives a homotopy of the inclusions up to transport of the base point. Surjectivity persists. The intermediate lines need not pass through $o$.

**Independent proof of the needed connected group, bypassing both pencil arguments.** By the finiteness of the intersection proved in §2 the line meets the universal Hodge-generic set. The maximum of the fiber Mumford–Tate dimensions on $C$ therefore equals that on $U$, and the two exceptional loci agree on $C$ by BKU §4.2. Here $C$ means the punctured line, before any optional deletion. The derived generic group is $\mathrm{SO}(V,Q)$ because it contains the universal connected monodromy by BKU §9.1 and is contained in $\mathrm{SO}$ by polarization and connectedness. Compute both groups at the same generic point.

The curve's connected algebraic monodromy is normal in this simple group by [André, Theorem 1, §5](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf), applied to the geometric polarized variation. If trivial, the monodromy image would be finite. A connected finite étale cover killing it is again a compactifiable algebraic curve. By the [fixed part theorem, Peters–Steenbrink, Theorem 11](https://www-fourier.univ-grenoble-alpes.fr/~peters/Articles/PubSteen2.pdf), evaluation of global flat sections would then identify every fiber with one fixed Hodge structure. This contradicts the jump at $o$, since the universal generic standard representation has no invariant line and a primitive plane difference at $o$ supplies one. Thus the connected group is full. This proof recovers the level without proving equality of the discrete images.

## 4. Level and the source discrepancy

Beauville's Theorem 2 concerns the integral group fixing the hyperplane power for even dimension. In using BKU §9.1 one must take the **identity component of the Zariski closure** on primitive cohomology. Picard–Lefschetz reflections can have determinant $-1$. The proof does not equate the discrete image with $\mathrm{SO}$.

BKU v4 §9.1 contains a broad assertion giving level $n$ for $d\ge n+2$. Applied literally here it would give four, also suggested by the discussion after Grimm–Monnee (4.2). It conflicts in this boundary case with BKU Definitions 4.13 and 4.15. In $\mathfrak{so}(V,Q)=\bigwedge^2 V(4)$, degree four is $\bigwedge^2 V^{4,0}=0$, while degree three has dimension $1\cdot426$. There is one simple factor. **Level three is correct.** To avoid relying on that sentence altogether apply BKU Theorem 1.5 directly on $U$, with the simple adjoint group and this computation. The conclusion of Corollary 1.6 used in the draft is unaffected.

At $o$ a rational Hodge line gives an extra projector. The equality of exceptional loci proved by the common generic maximum shows that no new exceptional points arise on restriction. Deleting the finite set of others preserves a generic point and surjects on the old fundamental group. The resulting base is fixed independently of $L$.

## 5. Minimal contradiction and stronger estimates

For the six distinct roots $\alpha_j$ of $t^6=-1$, use the planes $P_j$ defined by $x_{2i}=\alpha_j x_{2i+1}$ for all three coordinate pairs. These planes are pairwise disjoint, since a point common to two would have all coordinates zero. The normal exact sequence for $P_j\subset X\subset\mathbb P^5$ gives

$$
c(N_{P_j/X})=(1+h)^3/(1+6h),\qquad P_j^2=3-18+36=21.
$$

Each plane has degree one. The three differences $P_0-P_1,P_2-P_3,P_4-P_5$ are primitive in the Lefschetz sense, integral and orthogonal, with Gram matrix $42I_3$. For coefficients in $[B,2B)\cap\mathbb Z$ there are $B^3$ distinct vectors of norm $42s$ with $3B^2\le s<12B^2$. Some $L=42s$ then has at least $B/9$ vectors. Such $L$ tend to infinity and $N(L)\gg\sqrt L$ along a sequence. Taking $\varepsilon=1/4$ contradicts (4.2). This proof uses no maximal-rank calculation, saturation assertion, 27-vector construction or four-square formula. It also supplies the plane difference used in §3.

**Checks on the larger claim.**

* The character projectors act on rational Betti cohomology after extending scalars to $\mathbb Q(\zeta_6)$. The unique nontrivial Galois action preserves the degree-12 block. The sum descends, so the lattice rank is 1,751. No choice of integral generators for the full lattice is required.
* Two planes agreeing in $m>0$ labels meet cleanly in $\mathbb P^{m-1}$. The excess bundle has virtual class $T_X-T_P-T_{P'}+T_{P\cap P'}=m\mathcal O(1)-\mathcal O(6)$ on the intersection. Its top Chern number is $(1-(-5)^m)/6$, also giving zero for the disjoint case $m=0$. For the 216 labels the matrix is $(J_{216}-(J_6-6I_6)^{\otimes3})/6$, where $J$ is all ones. On alternating cubes it acts by 36. Their coefficient vectors have disjoint supports and squared length eight, giving $288I_{27}$.
* In the lower bound, $w$ is in the integral kernel of five independent pairings. The remaining budget $m=n-a^2-288Q(w,w)$ is odd and at least $n/2$ under **both** box bounds. In a toy lattice with a unit vector in the complement, $n=1152$, $Q(w,w)=1$ and $a=21$ give the right parity but $m=423<n/2$. The draft excludes this by $|a|\le\sqrt n/2$. Each ordered signed four-square representation gives a different vector, since pairing recovers the coefficients. The powers add to $1746/2+1/2+1=1749/2$.
* In the upper bound, the data are $(y,t_1,\ldots,t_4)$ where $t_i=Q(v,d_i)$. They recover $288v$. The norm identity bounds $Q(y,y)$ by $288^2L$ and bounds the four-square target by $288L$. Counting all possible integral data can only overcount. The zero target contributes one. For positive targets the divisor bound gives $O(L\log(2L))$, hence exponent $1747/2+1=1749/2$ up to the logarithm.

Run `python3 audit_hodge.py` for the independent Chern, Hilbert series, matrix and ordered-pair calculations, including [Jacobi's formula](https://www.fq.math.ca/Scanned/41-3/ewell.pdf) through 1,024. The script checks identities conditional on the geometric formulas. It cannot establish isolation or monodromy. The original `python3 verify_hodge.py` also passed.

**Revision priority.** Add the tensor comparison, state the finite projection and based-loop steps, and cite the precise level definition. Lead with the six-plane contradiction. Retain the stronger progression as a separate result. The example gives no counterexample for counts of distinct base points, for isolation in the full deformation space, or for a count imposing additional physical conditions.

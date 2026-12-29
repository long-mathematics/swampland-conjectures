# The numerical tadpole bound for fluxes with at most four terms

16 December 2026 · F06 · [Exact checker](verify_tadpole.py) · [Catalog](README.md#f06) · [Extension to five terms](FIVE-TERM.md)

**Result under the stated model equations.** At the Fermat point of the $2^6$ Landau–Ginzburg orientifold with $\tau=i$, the maximum of $r/Q$ over quantized nonzero $(2,1)$ fluxes with at most four nonzero coefficients in the specified $\chi_\ell$ basis and $Q\le40$ is **$17/5$**. Here $Q=N_{\rm flux}$ in covering-space units and $r$ is the complex Hessian rank on 90 deformation variables and the axiodilaton. There is one maximizing support up to coordinate permutations. On its displayed representative there are 64 maximizing vectors, counting phases.

[Becker et al., v2](https://arxiv.org/abs/2407.16758v2) already found the maximizing family, equation (4.8), in a partial four-term search. Their [journal article](https://doi.org/10.1007/JHEP10%282024%29021) reports the ratio. Our contribution is an exact reconstruction and a computer-assisted upper bound over **all** supports through size four. No priority claim is made. The upper bound is an internal calculation awaiting independent replication.

## Which statement fails?

The extension $r/Q<3/2$ to this special non-geometric point fails. Even $G=\chi_{112222}/32$ gives $36/16=9/4$. The stronger witness is

$$
64G=(1+i)\chi_{111223}+(1+i)\chi_{113221}+2\chi_{221131}+i\chi_{222112}.
$$

It has $Q=20$, $r=68$, leaving 23 quadratic zero modes. The $Q=40$ example in (4.9) is different. We use (3.19)–(3.21) and Appendix A throughout. Equation (3.8) gives 20 in orientifold units. The corresponding covering-space budget is 40. Dividing charges by two requires doubling the proposed ratio cap. The witness uses half the budget, which permits ten brane-image pairs under (A.2).

This tests the quadratic version (2.12) **extended** to the Fermat point. The authors explicitly discuss the generic-point qualification below (2.12). F04 and F05 remain open here. The calculation neither tests a universal asymptotic coefficient in generic families nor establishes isolation, open-sector stabilization or the optimal ratio for unrestricted fluxes.

## Reconstructing the charge

Use labels $\ell\in\{1,2,3\}^6$ with sum 10. Put $t_\ell=\#\{j:\ell_j=2\}$, $P_\ell=\prod_j(1-i^{\ell_j})$ and $b_\ell=P_\ell A_\ell$ for $G=\sum A_\ell\chi_\ell$. Equations (3.19) and (3.21) become

$$
p_n=\sum_\ell b_\ell i^{n\cdot\ell}\in\mathbb Z[i],
\qquad Q=\sum_\ell 2^{6-t_\ell/2}|b_\ell|^2.
$$

Indeed $|P_\ell|^2=2^{6+t_\ell}$. For the displayed four labels the $P_\ell$ are $-16i,-16i,-16i,-32i$, respectively. Their contributions to $Q$ are $4,4,8,4$. The checker also reconstructs the skew intersection matrix $I$ on the first 182 ternary indices from (B.8)–(B.11). It obtains a trial inverse modulo a prime and verifies $II^{-1}=1$ **over the integers**. For each displayed witness it checks every basis period $p=N-iM$ and computes the positive charge $-N^T I^{-1}M$, agreeing with the diagonal formula.

Why can we impose the period conditions on all fourth-root phases? Expand the single-factor intersection $\delta_{xy}-\delta_{x+1,y}$ on $\mathbb Z/4$ in Fourier characters. The alternating common shift in (B.10) retains exactly the 182 labels with $\sum\ell_j\equiv2\bmod4$ and all entries nonzero. The resulting matrix for all indices is

$$
I_{nm}=4^{-5}\sum_\ell P_\ell i^{(n-m)\cdot\ell}.
$$

Writing $J$ for the first 182 indices and $E_{n\ell}=i^{n\cdot\ell}$, invertibility of $I_{JJ}$ implies $E_J$ is invertible. Hence $E_n=I_{nJ}I_{JJ}^{-1}E_J$ is an integral row combination. Testing the entire phase group therefore imposes exactly the basis conditions. This argument reconstructs the lattice used in the paper. It takes the physical quantization rule itself as input.

## Exhaustion of supports and charges

Order labels lexicographically. A support is a set of labels with nonzero coefficients. Coordinate permutations preserve the equations. A lexicographically minimal representative has minimal prefixes, since any permutation decreasing a prefix would decrease the sorted full set. The checker extends those prefixes, verifies the sum of orbit sizes and independently counts fixed subsets by the cycle formula for Burnside's lemma.

| Size | Labeled subsets | Orbits | Orbits admitting $0<Q\le40$ |
|---:|---:|---:|---:|
| 1 | 90 | 3 | 2 |
| 2 | 4,005 | 26 | 21 |
| 3 | 117,480 | 318 | 56 |
| 4 | 2,555,190 | 4,641 | 571 |

On a support $S$, remove the common phase of the first label $\ell_0$. Let $H$ be the image of $n\mapsto(n\cdot(\ell-\ell_0))_{\ell\in S}$ modulo four, of order $m$. Its coordinate characters are distinct because the labels differ. Character orthogonality gives $m b_\ell\in\mathbb Z[i]$. Thus we may enumerate $u=m b$ modulo $m$ using the real and imaginary equations

$$
\sum_{\ell\in S}i^{h_\ell}u_\ell=0\bmod m,\qquad h\in H.
$$

Unimodular row operations triangularize the system. Back substitution retains every solution even for nonunit pivots. The checker verifies the solutions in the original equations. For each residue choose the closest Gaussian representative to zero independently in each coordinate, using a vector of length $m$ for a zero residue to maintain exact support. The least cost over these choices is the true minimum $Q_{\min}$.

## Rank without approximating Gamma values

In (3.25) a nonzero deformation entry $(j,k)$ requires $j+k+\ell=(5,\ldots,5)$ componentwise. Each sum is at least three, congruent to one modulo four, and the total is 30. Hence each entry uses at most one coefficient. The mixed entry at $j$ is proportional to $\overline A_j$ because the second mixed delta would require $j+\ell=(4,\ldots,4)$, impossible by total degree. The dilaton diagonal vanishes.

A row-column vertex cover of size $R$ bounds the rank by $R$, since any nonzero minor needs a matching. The checker constructs both a matching and a cover of equal size. Discard a support if $5R<17Q_{\min}$. In all other cases, enumerate every lift of every residue with $Q\le5R/17$. The charge is integral by the period pairing. Each real and imaginary coordinate of $u_\ell$ has absolute value at most $m\sqrt{Q/2^{6-t_\ell/2}}$. Only the following supports survive, and the counts include all lifts that passed this cutoff.

| Labels | $R$ | Rank removed by pivots | Remaining nonzero block sizes | Vectors | Actual $(Q,r)$ |
|---|---:|---:|---|---:|---|
| 111223, 113221, 221113, 223111 | 64 | 40 | 8, 4, 4, 4, 4 | 32 | (16, 52) |
| 111223, 113221, 221122, 222121 | 58 | 40 | 7, 6, 6 | 64 | (16, 52) |
| 111223, 113221, 221131, 222112 | 70 | 60 | 4, 6 | 64 | (20, 68) |

A row with one off-diagonal entry and zero diagonal contributes a rank-two pivot together with its neighbor. The inverse of that pivot has zero in the neighbor's diagonal position, so the Schur complement leaves the remaining entries unchanged.

For the remaining graph, (3.25) expresses each edge as $b_\ell$ or $\overline b_\ell$ times a fixed nonzero constant depending only on the edge type (ordinary or mixed) and $t_\ell$. Indeed $j+k-1=4-\ell$ componentwise for ordinary edges, and $t_\ell$ determines the multiset of entries of $\ell$. To remove these constants rigorously, assign each type a formal unit exponent vector. Starting with zero at one vertex, propagate vertex vectors by requiring that the sum at the endpoints equal the type vector. The checker verifies every edge. Thus the constants factor into vertex scalings and can be removed by invertible diagonal congruence. All remaining blocks are bipartite. The rank is twice the Gaussian rank of the rectangular off-diagonal block after clearing $m$, computed by fraction-free elimination.

For the displayed maximizer one can also read off the last eight ranks. The four-cycle has proportional rows on one side because the first two coefficients agree, giving rank two. The six-cycle has two perfect matchings whose products coincide and enter the three-by-three determinant with the same sign, giving rank six. Hence $60+2+6=68$. The checker compares all equality cases with both branches of (4.8), including unit phases.

## Reproduction and next check

Run `python3 verify_tadpole.py` using Python 3.10 or later. The checker uses the standard library and no downloaded flux lists. The derivation assumes the cited period, tadpole and mass formulas. The calculation above was run locally and has no external certification.

A ratio strictly above $17/5$ would require $Q\le26$ since $r\le91$. The [five-term search](FIVE-TERM.md) now closes that case with the same maximum. The [all-support calculation](research/f06/README.md) gives $45/11$ for the unrestricted lattice. The sparse result depends on the chosen basis.

# A support bound and the six-term optimum at the Fermat point

Use the covering-space normalization of [Becker et al.](https://arxiv.org/abs/2407.16758v2), as in the project's [four-term](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/TADPOLE.md) and [five-term](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/FIVE-TERM.md) analyses. Work at $\tau=i$ in the $2^6$ model. Let $r$ be the rank of the complex Hessian on 90 deformations and the axiodilaton. The basis and the physical normalization are fixed.

**Computer-assisted result.** Every flux with exactly six nonzero coefficients satisfies $r/Q<17/5$. The maximum over at most six terms stays $17/5$ by the earlier results. Every possible improvement now has between seven and twenty-six terms. This calculation does not decide the optimum on that remaining range.

**Sharper result from the audit.** A [larger search and a separate low-charge proof](referee-f06.md) give a maximum of $19/6$ for exactly six terms and minimum positive charge nine on arbitrary support. The initial $17/5$ exclusion below has a smaller search space and a separate direct enumeration of competitive lifts.

## A single denominator for arbitrary support

Write $\alpha=\ell-\mathbf1$ with entries between zero and two, $|\alpha|=4$. Write $b_\alpha=P_\ell A_\ell$ as in the project. After cancelling a common unit the period conditions say that

$$
 P(x)=\sum_\alpha b_\alpha x^\alpha
$$

takes Gaussian integer values on the sixfold product of the fourth roots of unity. Put $\pi=1+i$, $w(0)=0,w(1)=1,w(2)=3$ and $w(\alpha)=\sum w(\alpha_j)$. In one coordinate the Newton polynomials

$$
 1,\qquad (x-1)/\pi,\qquad (x-1)(x-i)/\pi^3
$$

are integral on these four points. The evaluation matrix at $1,i,-1$ is triangular with diagonal units. The product evaluation matrix is therefore invertible over the Gaussian integers. In particular all coefficients in this product basis are integral. At total degree four only the leading monomial contributes, so $u_\alpha=\pi^{w(\alpha)} b_\alpha$ is a Gaussian integer. For $t=\#\{j:\ell_j=2\}$ we have $w(\alpha)=6-t/2$, hence

$$
 Q=\sum_\alpha 2^{6-t/2}|b_\alpha|^2=\sum_\alpha |u_\alpha|^2 .
$$

Thus each nonzero coordinate costs at least one. Also $8b_\alpha$ is always Gaussian integral, since $\pi^6=-8i$. The integrality of the top coefficients alone is only necessary. In the search we impose all the original phase equations. The observation applies without a sparsity hypothesis. Since $r\le91$, improvement requires $Q\le26$.

## Search certificate

Coordinate permutations act on the 90 lexicographically ordered labels. Enumerate the lexicographically least sorted support in each orbit by extending minimal prefixes. A permutation reducing a prefix reduces the sorted full support. At every size from one to six the sum of orbit sizes agrees with the binomial coefficient and the number of representatives agrees independently with Burnside's lemma. For each permutation the generating polynomial for fixed subsets is the product of $1+x^d$ over its cycles of lengths $d$.

For an ordered support remove the phase of its first label. One may set the sixth phase index to zero since equal label sums make the relative phases invariant under simultaneous translation. The remaining $4^5$ inputs yield a subset of $(\mathbb Z/4)^5$. Cache this entire subset. There were 7,406 distinct subsets over 902,367 orbits representing 622,614,630 labeled six-term supports.

Solve the real and imaginary period equations modulo eight on the twelve real coordinates of $8b$. In the current column choose an entry of least valuation, multiply the row by an odd unit to make the pivot $1,2$ or $4$, and subtract multiples to clear the other rows in that column. A zero column at this stage leaves a free variable. Test all eight values in back-substitution. The implementation also checks solution membership by direct unit rotations and the solution count by independent row and column diagonalization modulo eight. A diagonal entry with gcd $g$ against eight contributes $g$ choices. Over all distinct subsets the original enumeration gives 2,992,608 residue vectors before identifying equal coordinate costs.

Minimize each residue independently by using least absolute real and imaginary representatives, except that the zero pair must use a nonzero lift of square 64. The original weights on $|8b|^2$ are $2^{6-t/2}/64$. These choices give the true minimum on that exact support. Only 118 orbits survive.

| Minimum charge | Support orbits | Largest matching bound |
|---:|---:|---:|
| 12 | 4 | 64 |
| 16 | 2 | 50 |
| 18 | 3 | 52 |
| 24 | 109 | 81 |

A nonzero minor gives a matching in the row-column graph. Only three supports can strictly improve the record by this necessary test. Recompute their full lifts by the project's independent period denominator and use fraction-free arithmetic over $\mathbb Q(i,\sqrt2)$ with the ordinary and mixed entry normalizations in the five-term note. The only lifts possibly improving the ratio have charge 12.

| Six labels | Matching | Vectors | Actual rank |
|---|---:|---:|---:|
| 111133, 111223, 111313, 113131, 113221, 113311 | 44 | 32 | 26 |
| 111223, 112123, 121222, 122122, 131221, 132121 | 46 | 64 | 26 |
| 111223, 112222, 113221, 221113, 222112, 223111 | 64 | 64 | 36 |

Equality would require $Q$ divisible by five. Among charges 12 through 26 the possibilities are 15, 20 and 25. Charge 15 would require rank 51. On the only support with minimum below 15 and matching at least 51, the full lift search to charge 18 found only charge 12. Charge 20 requires rank 68, exceeding the matching bound for every support with minimum at most 20. At charge 25 the rank would have to be 85, again impossible. This proves strictness for six terms.

The additional check in **verify_pass.py** uses the project's integer elimination and independent binary lifting on all 69 distinct phase groups of the 118 surviving representatives. See the [reproduction instructions](README.md).

## Independent end check and rounding correction

The [separate end check](audit_six.py) imports no project arithmetic. It reconstructs all 118 patterns, certifies the matching bound by Hall deficiency, and includes equality by using the integer cap $\lfloor5R/17\rfloor$ for matching size $R$. On the remaining three supports it lists the actual coordinates of $8b$ by matching triples with opposite phase residues. Replacing multiplication in the basis $1,i,\sqrt{2},i\sqrt{2}$ by its rational four-by-four matrix gives a matrix of size 364 with four times the field rank. The independent search recovers 96 vectors of rank 26 and 64 of rank 36, all at charge 12.

The shared lift routine formerly compared $x^2+y^2$ to $\lfloor\sqrt{L}\rfloor^2$ for squared radius $L$. For instance it would exclude $(1,1)$ at $L=2$. The correct integer threshold is $\lfloor L\rfloor$, retaining the coordinate cutoff $\lfloor\sqrt L\rfloor$. After that correction, the four-term maximum, the entire five-term CSV and all three six-term rank calculations were unchanged. The C++ minimum-charge search does not use this routine.

Becker et al. already gave the ratio $68/20$ in their four-term search. The project previously established optimality through five. Our extension concerns the exact six-term exclusion and the arbitrary-support reduction. The interpolation argument is an application of integer-valued polynomial methods.

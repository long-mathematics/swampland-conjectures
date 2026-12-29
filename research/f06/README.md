# Sharp Hessian ranks in the $2^6$ period lattice

[Research draft](../../papers/quartic-thresholds.pdf) · [LaTeX](../../papers/quartic-thresholds.tex) · [Source bundle](../../papers/quartic-thresholds-source.zip)

**Computer-assisted result, independent review pending.** Fix the Fermat
point and $\tau=i$. For nonzero quantized $(2,1)$ flux in the model of
[Becker et al., v2](https://arxiv.org/abs/2407.16758v2), write $Q$ for
the covering-space charge and $r$ for the complex rank of the Hessian
on the 90 deformations and the axiodilaton. Allow every support.

* The sharp ratio is **$45/11$**. Two orbits attain it, both at
  $(Q,r)=(22,90)$, on 11 and 17 terms respectively.
* The least charge giving **rank 91 is 24**. Every integer charge
  from 24 through 40 occurs with this rank.
* The least positive charge is 9. All 2,880 vectors of that charge are
  equivalent under the actions below.

[At higher order](critical.md) the two maximizers have a smooth critical
curve. The rank-90 orbit at charge 23 is isolated with local length six
in these closed-sector equations. It is the [unique orbit at the minimum](isolation.md).
With only even charges permitted, the minimum for isolation is 24.
The [all-orders ratio](dimensions.md) has sharp maximum $45/11$ for even charges.
Five orbits of charge 21 remain in the unrestricted comparison.

The finite part of the proof is the following table, obtained by enumerating
the entire period lattice through charge 23. All omitted positive charges
below 24 have no vectors. For $Q\ge24$ the inequality
$r/Q\le91/24<45/11$ finishes the unrestricted ratio problem. The last two
columns count the maximizers at that charge.

| $Q$ | Orbits | Labelled vectors | Max $r$ | Orbits at max | Vectors at max |
|---:|---:|---:|---:|---:|---:|
|9|1|2,880|19|1|2,880|
|12|10|118,560|36|2|14,400|
|15|8|468,480|36|2|53,760|
|16|55|2,622,060|52|12|471,600|
|17|22|2,848,320|39|22|2,848,320|
|18|38|4,677,120|38|9|1,477,440|
|19|99|64,742,400|55|8|1,244,160|
|20|1,407|516,149,232|74|1|46,080|
|21|752|520,919,040|78|2|552,960|
|22|1,747|2,039,316,480|90|2|276,480|
|23|7,024|7,110,904,320|90|1|368,640|

For the smaller maximizing support, take the following labels $\ell$ in
the $\chi$ basis and the indicated normalized coefficients $u$.

$$
\begin{gathered}
111133,\ 111313,\ 113131,\ 113311,\ 131122,\ 132211,\\
311122,\ 312211,\ 112222,\ 221221,\ 222112,\\
u=(1+i)(1,1,1,-1,1,1,1,-1,-1,1,1).
\end{gathered}
$$

The conversion to the coefficients $A_\ell$ used in the paper is
$128A_\ell=-c_d u$ with $(c_0,c_1,c_2)=(2,1+i,i)$ and
$d=\#\{j:\ell_j=2\}/2$. The [complete list of maximizers below 24](best.txt)
and [full-rank witnesses at 24 through 40](full.txt) use the format below.

[Becker et al., §4](https://arxiv.org/pdf/2407.16758v2#page=17)
give $68/20$ on four terms and report 39 as the lowest full-rank charge
in their dataset. Earlier checks in this project give the exact
[maximum through six terms](../referee-f06.md) of $17/5$.
[Rajaguru, Sengupta and Wrase](https://arxiv.org/pdf/2407.16756#page=14)
also analyze higher-order obstructions. This table concerns quadratic masses
in the specified closed sector. It counts lattice vectors, including odd
charges. See [Appendix A](https://arxiv.org/pdf/2407.16758v2#page=21) for
the covering-space convention. Both sharp thresholds 22 and 24 are even.
The [revised charge budgets](budgets.md) make a difference. With a
covering-space cutoff of **20** the sharp ratio is **37/10**, the maximum
rank is **74**, and the closed solution germ has dimension at least ten
for every flux. With a cutoff of 28 or 40 there is a full-rank witness
at saturation. These comparisons keep the same lattice and equations.
Open-sector moduli, other consistency conditions and generic or
asymptotic conjectures require separate arguments.

## Model and arithmetic

Use $\alpha=\ell-\mathbf 1\in\{0,1,2\}^6$ of total degree four.
Write $\lambda=1+i$, $\zeta=\exp(2\pi i/8)$. Set
$b_\alpha=P_\ell A_\ell$, $P_\ell=-i\,2^{3+d}$,
$u_\alpha=\lambda^{6-d}b_\alpha$.
The period, charge and Hessian inputs are
[(3.19), (3.21), (3.25)](https://arxiv.org/pdf/2407.16758v2#page=12).
By the [integral intersection calculation](../../TADPOLE.md#reconstructing-the-charge),
testing all period rows is equivalent to testing the 182 basis cycles.
The quartic $\sum b_\alpha x^\alpha$ must be Gaussian integral on the grid
of fourth roots. The shift by $\mathbf 1$ changes each value by a unit.

The polynomials
$N_0=1,\ N_1=(x-1)/\lambda,\ N_2=(x-1)(x-i)/\lambda^3$ have integral values
and triangular evaluation with unit diagonal on $1,i,-1$. Their products
give integral Newton coefficients for the quartic. Distinct leading
monomials force the coefficients above total degree four to vanish. Those
of degree four are $u_\alpha$, hence Gaussian integers. Direct substitution
gives

$$
Q=\sum_\alpha |u_\alpha|^2,\qquad
\sum_\alpha i^{n\cdot\alpha}\lambda^d u_\alpha=0\pmod 8
\quad(n\in\{0,1,2,3\}^5\times\{0\}).
$$

Here $\lambda^6=-8i$ and homogeneity removes the last phase. The
[Gamma factor calculation](../../FIVE-TERM.md#exact-ranks-over-a-small-field)
rescales the Hessian to a symmetric matrix over $\mathbb Z[\zeta]$.
Indeed $2^{-d/2}\lambda^d=\zeta^d$, and the constant unit in $8b$ and its
conjugate can be absorbed by scaling the whole matrix and the
axiodilaton row and column. An ordinary entry in row $\beta$ and column
$\gamma$ equals $\zeta^d u_\alpha$ if
$\alpha+\beta+\gamma=(2,2,2,2,2,2)$, and zero otherwise.
The mixed entry at $\alpha$ is $\overline{\zeta^d u_\alpha}$, and the
last diagonal entry is zero.

The finite group used here consists of coordinate permutations and
$u_\alpha\mapsto i^{c+n\cdot\alpha}u_\alpha$ with all parameters modulo
four. The latter shifts the phase grid and preserves the norm. It scales
the Hessian by $i^{c+2\sum n_j}$ together with simultaneous row and
column factors $i^{-n\cdot\beta}$ at $\beta$ and $i^{-2c-2\sum n_j}$
at the dilaton. Hence orbits preserve all three tests. We do not count
physically inequivalent vacua.

## Exhaustive search below 24

The filter in [newton.py](newton.py) and [enumerate.cpp](enumerate.cpp)
uses necessary congruences. For sufficiency we check every surviving
orbit on the original 1,024 phase rows.

1. **Leading bit.** In $x^a=\sum_{b\le a}\lambda^{c(a,b)}N_b$ the rows
   of $c$ are $(0),(0,1),(0,2,3)$. For every $\beta$ of degree below four
   with entries at most two, form
   $e_{\alpha\beta}=\sum_j(c(\alpha_j,\alpha_j)-c(\alpha_j,\beta_j))$
   for $\alpha\ge\beta$, and $D_\beta=\max e_{\alpha\beta}$.
   The row $L_\beta$ has entries $\lambda^{D_\beta-e_{\alpha\beta}}$ there
   and zero elsewhere. Integrality implies
   $L_\beta u=0\bmod \lambda^{D_\beta}$. All 78 rows reduce modulo $\lambda$ to
   a binary system of rank 50 on $X=\Re u+\Im u\bmod 2$.
   Order the labels by $d$, then lexicographically. Blocks A, B and C have
   $d=0,1,2$ and lengths $15,60,15$. Eliminating B then A then C gives
   a basis of 16 words on B, 9 on A and B, and 15 on B and C.
   Enumerate the three spans in the order A, C, B and retain the least
   unsigned mask under the stabilizer of the previous masks. This works
   because the binary system is permutation invariant and the span
   parametrization is unique. Weight $|X|$ is a lower bound on $Q$.
   There are 11,451 permutation classes through weight 23, including zero.

2. **Second bit.** Take $Y=\Im u\bmod 2$. The odd real coordinates are
   $X\oplus Y$ and the odd imaginary ones are $Y$. Their total number is
   $o=|X|+2|Y\setminus X|$. Use 21 rows $L$, indexed by the empty set,
   the first five singletons and all fifteen pairs (as incidence vectors).
   The corresponding $D$ are 6, 4 and 3. Since $u=X+\lambda Y\bmod 2$,
   we require
   $$(\Re L+\Im L)Y=\Re(LX)\pmod 2.$$
   The imaginary equation agrees by the leading-bit check. Each pair
   row selects the four B labels having that pair of ones. Adding to
   each singleton row the incident pair rows leaves only A labels
   having a two at that singleton. The empty row selects all of A.
   Thus A has 512 choices for each right side, each B group has eight,
   and C is free. For nonempty $X$ take this product with the phase
   restrictions below, discarding branches when current cost plus the
   minimum remaining cost exceeds 23. For $X=0$ reduce $Y_A$ then
   $Y_B$ by permutations and take all $Y_C$. A nonminimal partial
   B mask is still extended. This is valid since the five singleton
   tests on A imply the sixth by summation.

3. **Phase normalization.** Select an independent set of rows
   $(1,\alpha\bmod2)$ greedily on $X$ in index order and extend it on
   $Y\setminus X$ in block order. The latter order only uses $X$ and
   $Y\setminus X$, both invariant under phases. An odd maximal minor
   gives surjectivity onto these $k$ selected quarter-turns modulo four.
   At each selected position in $X$ make the real part $1\bmod4$ and
   the imaginary part even. At each added position make both parts
   $1\bmod4$. Each rule selects exactly one quarter-turn, also for
   nonminimal lifts. Consequently we may fix $Y=0$ on the first set
   before sign enumeration. For counting, the phase factor is $4^k$.
   Indeed one may fix one turn vector for each of the $4^k$ settings,
   giving bijections with the normalized slice.

4. **Modulo four.** Start with $+1$ in the $o$ odd slots among the
   180 real coordinates and zero elsewhere. For a pair row both parts
   of $Lu$ are already even, so divisibility by $\lambda^3$ requires their
   sum to vanish modulo four. For each other row impose this sum test
   and the real-part test modulo four, giving divisibility by $\lambda^4$.
   These 27 even sums, divided by two modulo two, form the right side
   of a binary system. Flipping an odd sign or changing an even zero
   to two adds the corresponding binary column. Choose all subsets
   of at most $\lfloor(23-o)/4\rfloor$ even slots for this change.
   On the 15 pair rows each column meets at most one row. Unsatisfied
   pair rows untouched by odd columns therefore require that many
   additional even slots. Solve for all unforced signs by binary
   elimination and traversal of the kernel.

5. **Integer lifts.** For $e$ chosen even slots start at cost $o+4e$.
   Take both signs of each two. Replacing a sign $s=\pm1$ by $-3s$
   costs eight more. A zero can lift to $\pm4$ for sixteen more.
   Enumerate one or two odd replacements or one zero replacement
   within budget. No other lift fits. Finish by requiring both parts
   of the empty row to vanish modulo eight and discarding the zero
   vector.

The enumerator visits 23,918,274 second-bit choices and 276,677 normalized
modulo-four solutions, and emits 1,250,710 normalized nonzero vectors.
Their weights multiply the phase factor by the orbit size of the masks
actually reduced by permutations. They account for 10,262,768,892 labelled
vectors.

## Orbit and rank checks

[canonical.cpp](canonical.cpp) constructs the permutations separately.
It sends the support to its least sorted image and tests every permutation
doing so. On that support, eliminate the constant phase row and the six
exponent rows over $\mathbb Z/4$, from left to right. At each position the
available pivot is a unit, 2 or absent. Normalize a unit pivot to 1.
After clearing other rows keep twice a pivot of 2 as an extra generator
of the kernel. At a unit pivot place the nonzero coefficient in the
quadrant $x>0,y\ge0$. At a pivot of 2 choose $x>0$ or $x=0,y>0$.
Each choice is unique modulo the subgroup fixing that position and
all earlier ones. The least resulting vector is a canonical key.

If $h$ permutations take the support to its minimum and produce $m$
distinct phase-normalized images there, the orbit size is
$(720/h)m\prod_p(4/p)$ over the pivots $p$. Indeed there are $720/h$
supports, and at each support each of the $m$ phase orbits has that
product as its size. Every one of the 11,163 sizes agrees with the sum of
enumeration weights at that key.

[exact.cpp](exact.cpp) rebuilds the matrix and the phase grid. Each
coefficient occurs at most 38 times in the matrix, counting both mixed
entries. Under every field embedding the squared Frobenius norm is at most
$38Q$. For $Q\le23$, Hadamard's inequality and the arithmetic-geometric
mean inequality bound an $h$-rowed minor by
$(874/h)^{h/2}\le(874/91)^{91/2}<2^{150}$ in absolute value. The function
is increasing up to $874/\mathrm e>91$. The final inequality is tested
with integers.

The program computes the maximum rank over all four primitive eighth
roots in each of five distinct prime fields of order above $2^{30}$.
It tests primality by trial division and checks the fourth powers of
the roots. Any larger minor vanishes at all four roots at every prime.
Its four integer coordinates on $1,\zeta,\zeta^2,\zeta^3$ are therefore
divisible by the product $P>2^{150}$. If nonzero, division by $P$ would
give a nonzero algebraic integer with every conjugate smaller than one
in absolute value, impossible by the norm. A nonzero minor in one
reduction gives the reverse inequality. For $24\le Q\le40$ a single
nonsingular reduction suffices.

As a separate check [run.py](run.py) uses the integral inverse of the
182-cycle intersection matrix, the original periods and the diagonal
charge on all 62 maximizing orbits and the 17 additional witnesses.
It constructs the matrix pattern from the original deltas and checks
it against the complementary-label construction. It verifies ranks
by expanding field multiplication to four-dimensional rational blocks
and using integer row operations on 364 rows. The labelled five-term
histogram below 24 also agrees with the earlier complete table.

## Reproduction

Use Python 3.10+ and a C++17 compiler with GCC-compatible bit operations
and assertions enabled. From the repository root run

~~~sh
python3 research/f06/run.py --ranks ranks.txt
sha256sum -c research/f06/ranks.sha256
~~~

The optional flags are `--native` for local CPU instructions and `--sanitize`
for undefined-behavior checks. The output file contains one line per
orbit through charge 23 and one witness per charge from 24 through 40.
The fields are rank, orbit size (zero for a witness only), charge, then
nonzero signed entries in the form value:index. Indices 1 through 90
give real parts in the label order above, and 91 through 180 give
imaginary parts in the same order. The [witness input](full.txt) omits
the initial rank. The [distribution](distribution.tsv) gives counts by
charge and rank for the exhaustive part.

The proof assumes the published period lattice and physical equations.
All computations here are internal. An independent search and review of
the physical inputs would still be valuable.

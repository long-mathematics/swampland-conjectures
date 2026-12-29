# Counting fixed directions at all orders

**Partial result for F06 and F07, independent review pending.** Use the
same [model and charge](README.md) and [critical germ](critical.md)
at the Fermat point with $\tau=i$. Let $d$ be the complex dimension
of the germ cut out by the potential and all first derivatives. Set
$c=91-d$. Thus $c$ counts the local codimension, including the effect
of equations of arbitrarily high order. The rank $r$ of the Hessian
satisfies $r\le c$, with strict inequality at the [isolated point of
length six](isolation.md).

The two rank-90 examples at charge 22 attain $c/Q=45/11$.
For $Q\ge23$ the bound $c\le91$ prevents improvement, and for
$Q=22$ non-isolation gives $c\le90$. The remaining question is
$$
 d\ \ge\ 91-\lfloor45Q/11\rfloor,\qquad 0<Q<22.
$$
The certificates here prove this for **2,387 of the 2,392 orbits**
in this range. They give the following list of open checks, with
indices starting at zero as in the [isolation proof](isolation.md).

| Charge | Required dimension | Orbits still to check |
|---:|---:|---|
|21|6|3192, 3193, 3194, 3195, 3769|

These five already have positive-dimensional germs. A proof of the
displayed dimension lower bound for each would give the same sharp
constant as for the Hessian. Conversely a germ of smaller dimension
in the table would give a strictly larger ratio. No claim here depends
on the existence of a brane completion.

## Reproduction

From the repository root use the following commands.

~~~sh
python3 research/f06/run.py --ranks ranks.txt
python3 research/f06/flat.py ranks.txt
python3 research/f06/dimensions.py ranks.txt
~~~

The [last checker](dimensions.py) reads the same verified ranks file.
The assignments are disjoint.

| Method | Orbits |
|---|---:|
| Multiples of products of linear forms |1,197|
| Deformations omitting a variable |521|
| Monomial symmetry |575|
| Two-pair summand plus a symmetric problem |66|
| Two-pair summand plus omission or a single pair |5|
| One to three two-pair summands |3|
| Joint restrictions, possibly with one further pair |5|
| Alternating triples, possibly with a second factor |8|
| [Reflections and deformations of forms](reflections.md) |7|

In particular **all even charges** satisfy the bound. The optimal
ratio on the even lattice is $45/11$ at charge 22. The known
positive-dimensional germs at 21 put the unrestricted optimum
between $45/11$ and $90/21=30/7$, inclusive.

## Dimension estimates

The [paired vanishing lemma](isolation.md#a-paired-functional) permits
arbitrary quartics in the ideal of a linear subspace. A family in the
126 coefficients projects to the prescribed 90 variables. Its
differential at the base point is reduction modulo the ideal of cubes.
Thus the rank of that reduction gives a dimension lower bound by
restricting to a complementary subfamily and using the inverse function
theorem. Throughout this note a rank *lower* bound can be certified
by reduction at $\zeta=192$ modulo 1009. The linear span tests for the
flux use exact Gaussian integers.

For a product of $k$ defining linear forms use all multiples by
monomials of degree $4-k$. Reducing before multiplication discards only
terms already in the ideal of cubes. For a single pair the rank is 45.
For a two-pair summand, arbitrary quartics in the common ideal give
dimension at least 71, as in the [intersection argument](isolation.md#completing-the-census-at-the-minimum).
A flux with an index identically zero admits dimension at least 29 by
omitting that variable from the quartic. These three estimates are at
$y=0$. They combine by intersecting the germs in dimension 90.
In particular each added two-pair summand costs at most 19 dimensions.
The two moment equations and the derivative equations are additive
at fixed coordinates, including the conjugation in the second moment.

For a sharper joint estimate consider the two-pair summands with
hyperplane indices $(38,57)$ and $(41,52)$. Their four-dimensional
linear subspaces meet in dimension three. The equations in the first
are $x_2=\zeta^{-5}x_3$ and $x_4=\zeta^{-3}x_5$. In the second they
are $x_2=\zeta^{-3}x_4$ and $x_3=\zeta^{-1}x_5$. They agree on
$x_2=\zeta^{-6}x_5$ when all four are imposed. The two quartic
restrictions agree on the intersection, so the combined map has
rank at most $35+35-15=55$. Already the 36 directions $x_i^3 x_j$
have combined rank at least 23. Therefore the projection of the
kernel has dimension at least $90-55+23=58$. Intersecting with the
family for one additional pair still gives at least 13 dimensions.
This covers 7421 and the four cases 7432, 7439, 7444 and 7446.

## Monomial symmetries

Each row of [symmetries.txt](symmetries.txt) consists of an orbit
index, a permutation $s$, six phases $n$, and a phase $b$. Three
optional integers $i,j,k$ instruct us first to subtract the two-pair
summand on $i,j$ times $\mathrm i^k$ in $u$ coordinates. Here $i,j$
are hyperplane indices. Set $(s\alpha)_h=\alpha_{s_h}$. Check
$$
  u_{s\alpha}=\mathrm i^{b+n\cdot\alpha}u_\alpha,\qquad
  w=b+2\sum n_h\not\equiv0\pmod4 .
$$
The same identity holds for the scaled amplitudes. Map $z_\beta$ to
the entry at $s\beta$ with multiplier $\mathrm i^{n\cdot\beta}$, and
multiply $y$ by $\mathrm i^{w+b}$. The residue rules give
$f(gz,gy)=\mathrm i^w f(z,y)$. If $d_j$ denotes the multiplicity of
$\mathrm i^j$ in this 91-variable representation, the fixed locus
imposes at most $d_w$ derivative equations in $d_0$ variables, and
the potential vanishes there. A monomial cycle of length $l$ gives
one eigenvector for $\mathrm i^j$ precisely when the sum of its
exponents $n\cdot\beta$ equals $lj$ modulo four. The checker sums
these contributions and includes the $y$ variable.

For a subtracted summand first impose $y=0$, losing at most one
dimension. The symmetry and two-pair solutions now intersect in the
90-dimensional slice. The bound is $d_0-d_w-1-19$.

## An alternating triple

Let three active variables be $(a,b,c)$, possibly after multiplying
each by a fourth root of unity. Consider a flux with active labels
given by the permutations of $(0,1,2)$ and coefficients proportional
to their signs. Fix an inactive part of degree one. The coefficients
in the original $u$ coordinates include the factor
$\prod \rho_j^{\alpha_j}$ when the new variables are $\rho_j x_j$.
As in the [ternary argument](isolation.md#the-last-seven-cases-at-charge-22)
these phases cancel in the active weights. Alternatively conjugate the
equations by the diagonal phase action, which preserves $y=0$.

**Claim.** Every quartic $T$ divisible by $e_1=a+b+c$ works at $y=0$
for such a summand. The proof applies to either moment with all
inactive exponents fixed. Both active functionals alternate, since
complementing the active label also permutes $(0,1,2)$ and the
Gamma factors are equivariant. They can be nonzero only at active
degree $3+4k$, $k\ge0$.

Write $e_2=ab+bc+ca$, $e_3=abc$ and define
$$
 D=(b-c)\partial_a+(c-a)\partial_b+(a-b)\partial_c,\qquad
 \Delta=D e_3.
$$
Then $\Delta$ is a Vandermonde up to sign, $D e_1=D e_2=0$ and $D$
has zero divergence. The identity
$a^4+b^4+c^4=e_1^4-4e_1^2e_2+2e_2^2+4e_1e_3$
gives $D F_0=4e_1\Delta$. Integration by parts yields
$$
 4 L(e_1\Delta h)=L(Dh)=L(\Delta\,\partial h/\partial e_3)
$$
for every symmetric polynomial $h$.

In degree $3+4k$ the functional kills every multiple of $e_1^{k+1}$.
Indeed take the alternating projection, which preserves divisibility
by $e_1^{k+1}$. Every alternating polynomial is $\Delta$ times a
symmetric polynomial. The latter has weighted degree $4k$ in
$e_1,e_2,e_3$ with weights $1,2,3$. After removing $e_1^{k+1}$ its
degree in $e_3$ is at most $k-1$, with negative remaining degree
giving zero. Repeated application of the displayed identity proves
the assertion.

As in the paired lemma, for $T^n$ in both moments and $x^\beta T^n$
in the first moment with $|\beta|=4$ the active shift $k$ is at
most $n-1$ by total degree. The component of each active degree is
still divisible by $e_1^n$. This proves the claim. The checker
uses either one such factor or a product of two factors, allowing
an ordinary paired form for the other one. The projected ranks are
49 for one alternating factor and at least 20 for the products used.

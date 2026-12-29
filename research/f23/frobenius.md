# Four smooth candidates in the rational sextic quotient

Put $m=6s$, $a=m^6$ on the [sextic Dwork pencil](README.md).
This note concerns a **nonzero invariant primitive rational Hodge
class**, without any bound on its norm.

**Range theorem, pending independent review.** Suppose $a$ is rational
with $|a|\le 10^{36}$. Under the comparison hypotheses below, the
only smooth possibilities left by the test are

$$
 a=0,\quad -262144,\quad 1000000,\quad -23887872000.
$$

The first is Fermat. The other three are exactly the parameters in
rows 11–13 of [Dembélé, Panchishkin, Voight and Zudilin, Tables 2.10
and 5.2](https://jvoight.github.io/articles/hgm-asai-061920.pdf),
using $u=6^6/a$. See also the restricted search in
[Artsemyeu, § on separated substitutions](https://hexagonmath.org/2612.11169v1).
No series evaluation or Asai conjecture is assumed. Survival
does not prove the existence of any of the three lines.

For a nonzero **algebraic** class the exclusion needs no new
comparison conjecture. For Hodge classes assume the simultaneous
conjugation of the rational class in all étale realizations, for
example [Goel v2](https://hexagonmath.org/2612.01812v2) with
[Barez, Theorem C under the affine hypothesis](https://hexagonmath.org/2612.04513v1).
First, the [pole theorem](pole.md) implies integrality of $m$
by [the arithmetic argument](README.md). Thus $a$ is an ordinary
integer. Second, on the rational model below the line is Galois
stable at each coefficient prime and the action is by signs.
This follows from the one-dimensional middle Hodge grade and
preservation of the nonzero square, or from conjugation of cycles
in the algebraic case.

## 1. Rational model and determinant

For $a\ne0$ use the rational hypersurface

$$
 Y_u:\quad u y_0^6+\sum_{i=1}^5 y_i^6=6\prod_i y_i ,
 \qquad u=6^6/a.
$$

The substitution $x_0=(6/m)y_0$, $x_i=y_i$ for $i>0$, identifies
it over $\overline{\mathbb Q}$ with $X_m$ and preserves the
product-one action. Let $V$ be the $J$-invariant primitive part of
degree four, now twisted by two. Its Betti intersection
discriminant is $6$ modulo rational squares. Indeed in the
[projected lattice](../f24/lattice.md) the determinant is
$6^5/1296^5=6^{-15}$.

The determinant of the rank-five local system on the $u$-line
minus $0,1$ is the quadratic character of $1-u$. We include
details to fix the possible constant twist.

* It is a character to $\{\pm1\}$ by orthogonality. On the
  geometric $m$-line the determinant is nontrivial by
  [Katz, Theorem 8.6](https://web.math.princeton.edu/~nmk/dworkfam64.pdf#page=29)
  and comparison of monodromy. Geometric inertia at the six
  finite punctures is conjugate under coordinate scaling, so
  the sign there must be negative. Indeed otherwise the cover
  would extend over the entire affine line. Thus the sign at
  $u=1$ is negative.
* At $u=\infty$ the pullback is smooth at $m=0$. Descending by
  the sixth-root coordinate change gives as local monodromy a
  generator of the single-coordinate scaling on the Fermat
  invariant part, up to inversion. Its five eigenvalues are the
  nontrivial sixth roots, each once. Its determinant is negative.
  Therefore the geometric sign at $u=0$ is positive.
* The character is consequently that of $c(1-u)$ for a rational
  constant $c\ne0$, by quadratic Kummer theory. Pull back to $m$.
  At zero this extends with square class $-c$, since $m^6$ and
  $6^6$ are squares. Directly at Fermat the paired character
  spaces $(1,5)$ and $(2,4)$ for the coordinate scaling have
  the same determinant character, the sign of permutation
  by Galois on each pair. The cup form pairs the two eigenlines
  perfectly, so their reciprocal factors cancel. Their two signs
  cancel in the product. On the remaining eigenline the
  [plane sum $F$](../f24/README.md) has character $-1$ in
  square-class notation. The even phases have cubes $i$, and
  conjugating $i$ exchanges even and odd in all three slots.
  This negates $F$. Hence $-c$ represents $-1$ and $c$ is a square.

Thus for every $p\ge5$ with $a\not\equiv0,6^6\bmod p$ the
normalized geometric Frobenius $g$ has determinant
$\epsilon=(\frac{1-u}{p})$. We use smooth proper base change at
these primes. The partial derivatives show that the reduction
is smooth when $u\ne0,1$.

## 2. Two point counts

For $q=p^j$ let

$$
 H_q(u)=\#\{(z_0,\ldots,z_5)\in(\mathbb F_q^*)^6:
                 \sum z_i=6,\ \prod z_i=u\}.
$$

Then

$$
 t_j=\operatorname{tr}(g^j\mid V)=
       \frac{H_q(u)-((q-1)^5+1)/q}{q^2}.                 \tag{1}
$$

To see this, use the finite morphism given by the six coordinates
$Z_i=c_i y_i^6$, $(c_0,\ldots,c_5)=(u,1,\ldots,1)$, and
$T=\prod y_i$. Its image satisfies $\sum Z_i=6T$ and
$\prod Z_i=u T^6$. The equations describe the full image
geometrically by taking sixth roots and adjusting their product.
Every geometric fibre is one $J$-orbit. When a coordinate vanishes
one may use it to correct the product of the root multipliers.
Thus the target's rational étale cohomology is the invariant
cohomology, also when the roots of unity are not rational over
the residue field. Indeed finite pushforward has no higher terms,
and averaging on geometric stalks gives the constant sheaf.
Averaging commutes with Frobenius since Galois permutes the group.

On $T=1$ the count is $H_q(u)$. The boundary in the projective
hyperplane $\sum Z_i=0$ is the complement of the points with
all coordinates nonzero. There are $((q-1)^5+1)/q$ such
nonzero projective points by the additive character sum, or
by counting ordered nonzero entries with sum zero and dividing
by $q-1$. Weak Lefschetz and duality leave, besides the
invariant primitive middle piece, precisely the cohomology
of $\mathbb P^4$. The Frobenius trace formula gives (1).

Pair the four eigenvalues remaining after removing one
$\epsilon$ into reciprocal pairs. Write

$$
 \det(X-g)=(X-\epsilon)D(X),\quad
 D(X)=X^4-sX^3+bX^2-sX+1.
$$

Then $s=t_1-\epsilon$ and $b=(t_1^2-t_2)/2-\epsilon s$.
These formulas need no semisimplicity assertion.

## 3. A rational square-class test

Suppose the Hodge line exists and $v$ is a rational generator
with $Q(v,v)=R>0$. For any good $p$ put

$$
 \Delta_p=D(1)D(-1)=(2+b)^2-4s^2 .
$$

A zero gives no test. Otherwise the only possible Frobenius sign
on the line is $\epsilon$, with multiplicity one. Its orthogonal
complement $W$ carries the quartic $D$. On it, $g-g^{-1}$ is
invertible and skew adjoint. The determinant of the alternating
form $Q(\cdot,(g-g^{-1})\cdot)$ is a square. Also

$$
 \det(g-g^{-1}\mid W)
  =\det(g\mid W)^{-1}\det(g^2-1\mid W)
  =D(1)D(-1).
$$

Consequently for **each** $\ell\ne p$ the square classes satisfy

$$
 \Delta_p\sim\det(Q|_W)\sim 6/R\sim R/6
               \qquad\text{in }\mathbb Q_\ell^*/\mathbb Q_\ell^{*2}. \tag{2}
$$

In fact (2) holds over $\mathbb Q$. The product $\Delta_p$ is
positive by purity and reciprocal pairing. A positive rational
square at every $\ell\ne p$ can only have square-free part 1 or
$p$ by valuations. The latter fails at some odd prime away from
$p$. Take a positive integer congruent to 1 modulo 4 and to a
nonresidue modulo $p$, then apply quadratic reciprocity and
factor it. Thus all the **nonzero** computed square classes
must agree exactly. At the level of just one auxiliary prime
one can also use (2) locally without all-prime transport.

In particular if two tests disagree, the invariant primitive
Hodge line is excluded under comparison. Unconditionally the
nonzero projection of an algebraic cycle is excluded. The latter
statement alone would not prove algebraicity of a Hodge class.

## 4. Denominators and witnesses

Let $M$ be the invariant integral primitive lattice. For primitive
$v\in M$ the least positive denominator of the orthogonal
projector on $M$ is

$$
 B=\frac{R}{\gcd Q(v,M)}.
$$

For $\ell\ne p$, $g$ preserves $M\otimes\mathbb Z_\ell$ even
when $\ell$ divides the order of $J$. This lattice is the
intersection with the invariant rational primitive space in
integral cohomology modulo torsion. If $\Delta_p\ne0$,
Cayley–Hamilton gives $D(g)=D(\epsilon)P_v$. Hence the
$\ell$-part of $B$ divides the $\ell$-part of the integer
$p^4 D(\epsilon)$. When combining witnesses omit $p=\ell$
for that valuation. Also $\gcd Q(v,M)$ divides the exponent
1296 of $M^\vee/M$, since $v$ is primitive. Thus a bound
$B\mid B_*$ gives $R\mid1296 B_*$.

| Row | $u$ | $p$ | Untwisted traces at $p,p^2,p^3$ | Square-free part of $R/6$ | $B_*$ |
|---|---|---:|---|---:|---:|
| 11 | $-(3/4)^6$ | 7 | $-5,1187,-94247$ | 193 | 1737 |
| 12 | $(3/5)^6$ | 17 | $154,219794,-36053531$ | 19 | 684 |
| 13 | $-1/80^3$ | 13 | $-105,78365,5307015$ | 129 | 1075 |

The three lists of
$(p,p^4 D(\epsilon))$ for the denominator tests are

* 11 — $(7,12159),(23,1957599),(31,1346175)$.
* 12 — $(17,186048),(31,2120400),(59,1977444)$.
* 13 — $(13,55900),(29,3366900),(31,899775)$.

Each $B_*$ is the gcd of the listed integers. The omission
test above is checked explicitly. The witnesses restrict the
class of an actual Hodge generator. They do not prove any
generator is Hodge.

## 5. Exhausting the interval

[trace.py](trace.py) counts by products of ordered tuples with
specified sums. Use multiplicative logarithms in $\mathbb F_q^*$.
The histogram for a pair with sum one uses $x(1-x)$, and the
one for sum zero uses $-x^2$. For triples of sum one, multiply
the first histogram by the histogram of $x(1-x)^2$ under cyclic
convolution and add the exceptional first entry $x=1$ using
the second pair histogram. For sum zero convolve the first pair
histogram with that of $x^3$. Split a sextuple of sum one into
two triples with sums $s,1-s$. For ordinary $s$ the scaling of
their product is $s^3(1-s)^3$. Add separately the two exceptional
sums and rescale by $6^6$. Convolutions use integer products with
blocks large enough to preclude carries.

[sieve.py](sieve.py) assigns to a residue modulo each tested prime
its square-free part, using 0 as a wildcard when the test does
not apply. A survivor either has at most one nonzero label, or
one label appearing at two or more primes. In the former case
drop one prime and enforce 0 at all others. In the latter case
enumerate each repeated label, allowing 0 or that label at
each prime. This covers all survivors including the all-zero case.

For each of these cases split the moduli into two lists. With
$M_0$ their total product, a specified residue $x$ at $p$ contributes
$x(M_0/p)(M_0/p)^{-1}_{\bmod p}$ to the CRT sum. Each of the two
partial sums is reduced to $[0,M_0)$. The program checks
$M_0>2\cdot10^{36}$. A full sum representing an integer in
the signed interval is therefore within $10^{36}$ of one of
$0,M_0,2M_0$. Sorted interval searches with both endpoints
included give all such integers. Check every output against
the full set of primes and extra small primes. No probabilistic
primality test, floating point tolerance or untested sampling of
classes is involved.

[check.py](check.py) compares with literal enumeration at small
primes, checks the signs by Newton identities using third traces
and runs the denominator tests. The optional separate C++ program
[direct.cpp](direct.cpp) uses direct ordered triples, without
convolution. It checks all 277 distinct specified traces. These
are cross-checks by different algorithms, not an external audit.

Run from this directory with Python 3.10 or later.

~~~sh
g++ -std=c++17 -O3 direct.cpp -o /tmp/dwork-direct
python3 check.py /tmp/dwork-direct
python3 sieve.py --repeat
~~~

The first selection of primes gives 64 cases and 9513 signed
integer tests counted with multiplicity. The second selection gives
59 cases and 29779 tests. The only results in both runs are
$-23887872000,-262144,0,46656,1000000$. The value $46656$
is the singular member and is deleted. The rationality
hypothesis on $a$ is essential to this one-dimensional search.

# D13 · Which sites pair integrally?

29 December 2026. Research draft, independent adversarial audit pending.
[Leading tower theorem](README.md) · [Grid enumeration](frames.py) ·
[Projection checks](picard.py)

## The quantifier matters

[Etheredge, Herráez, Lüst and Melotti, v1, §3.5, (3.52)](https://arxiv.org/pdf/2607.22519v1#page=33)
ask for integrality on **every site** of the particle and string
lattices, including sites outside the frame. With $T$ the in-cone
candidate and $T^2=2/n$, the proposed integer is

$$
 \frac{(T/2)\cdot X}{\|T/2\|^2}=nT\cdot X.
$$

Here the grids are exactly the independent integer projection
conditions (2.4)–(2.5). The assertion with this quantifier is false.

* In the [6-frame, (3.21)–(3.22) and Figure 5](https://arxiv.org/pdf/2607.22519v1#page=19),
  the string at $P=4$ has $T=2/\sqrt6$ and $n=3$. The $P=3$
  particle is $X=1/(2\sqrt6)$, also the $P=7$ string. The proposed
  integer is $1/2$. The KK weight remains two. We use $n=3$ from
  the norm and Table 3. The nearby prose gives two in one place.
  Also the $n=12$ weight from (3.21) is four.
* In the [7-frame, (3.24)–(3.25)](https://arxiv.org/pdf/2607.22519v1#page=20),
  take the string $P=6$ with $T=2/\sqrt{14}$ and $n=7$. The
  particle $P=4$ gives $1/3$ and the string $P=8$ gives $2/3$.
  Figure 6 restricts what is drawn to M-theory branes. That restriction
  is significant.

Neither example claims that the two sites are populated in one theory.
Neither violates integral scaling of the leading tower.

## The exact defect

For a particle or string site of degree $p=1,2$, write
$z_i=p-P_i$ and $z_0=p-P_0$. The grid is

$$
 K_i\cdot X=p/2+z_i/k_i,\qquad S\cdot X=p/2+z_0/2,\qquad z_i,z_0\in\mathbb Z .
$$

Use the [frame conventions](README.md), allowing zero coefficients in
$U=nT=\sum c_i K_i+c_0 S$. The weight equals

$$
 p s_*+\sum_i(c_i/k_i)z_i+(c_0/2)z_0.
$$

For a pure frame drop the last term. Thus the exact denominator on
both grids is the least common multiple of the denominators of $s_*$,
all $c_i/k_i$ and $c_0/2$. Take the degree-one site with every $z=0$,
then subtract its value from the values at its unit neighbors.

For completeness, the elementary candidate test uses
$K_i\cdot T=a_i/k_i$ and $S\cdot T=a_0/2$, with integers $a_i,a_0$.
Write $A=s_*/n$. Positivity of the cone and Cauchy with $T^2\le2$
give $1\le a_i\le\lfloor\sqrt{k_i(k_i+2)}\rfloor=k_i$.
For pure frames $A=\sum a_i/(m+2)$ with $m=\sum k_i$. For mixed
frames $A=a_0/2$ with $a_0=1,2$. Set $t_i=a_i-k_i A$,
$t_0=2A-\sum t_i$ and require nonnegative entries, $t_0=0$ in a
pure frame. Keep exactly the cases with

$$
 n=\frac{2}{2 A^2+\sum_i t_i^2/k_i}\in\mathbb Z_{>0}.
$$

These finite bounds also cover $n>7$. Equal-label permutations are
removed. [The enumeration](frames.py) finds 44 pure and 30 mixed
frames. The range $n\le7$ gives 19 pairs in 18 pure frames and
47 pairs in the 30 mixed frames, reproducing the candidate content
of Tables 3 and 4. There are nine more pairs if the degree bound is
dropped. Every KK weight is integral. Every candidate reduces to one
oscillator or to equal-rate KK marks after zero coefficients are
removed. In the whole set of 75 pairs the only nonintegral grids are

| KK labels | Oscillator present | KK entries $a$ | $a_0$ | $n$ | $s_*$ | Denominator |
|---|:---:|---|---|---:|---:|---:|
|6|no|4|—|3|$3/2$|2|
|3,3|no|2,2|—|3|$3/2$|2|
|6|yes|4|1|3|$3/2$|2|
|3,3|yes|2,2|1|3|$3/2$|2|
|7|no|3|—|7|$7/3$|3|

In these rows the coefficient of $S$ is zero. Define
$P_{\rm eff}=p-\sum_i z_i$. The weight is respectively
$2p-P_{\rm eff}/2$ or $3p-2P_{\rm eff}/3$.
So the exact restriction restoring integrality is
$P_{\rm eff}\equiv0\pmod2$ or $0\pmod3$. In the graded lattice
where $p$ varies, these are kernels of index two or three.

Membership of $T/2$ is a separate question. For the particle grid one
needs $a_i\equiv k_i\bmod 2$, for the string grid $a_i\equiv0\bmod 2$,
and both require even $a_0$ if present. Among the 66 original pairs,
11 have membership in both, 31 in the particle grid alone, one in
the string grid alone and 23 in neither. For instance the oscillator-only
$n=4$ candidate has $S\cdot(T/2)=1/4$.

## A repair in the torus model

Take the [Picard realization](../e07/model.md) in dimension four, with
orthogonal basis $h,e_1,\ldots,e_7$ of squares $1,-1,\ldots,-1$,
$a=3h-\sum e_i$, and $a^2=2$. Write $p=ax$ for the degree of an
integral class $x$ and $\pi x=x-pa/2$. The Euclidean pairing of the
projected classes is the negative intersection form on $a^\perp$.

Use the ordered lines $e_2,\ldots,e_7,e_1$. For total KK label six
also allow replacing $e_2$ by $F-e_2$ with $F=h-e_1$. Use consecutive
blocks of sizes $k_i$ with sum of lines $B_i$ in block $i$. The
marks are $\pi B_i/k_i$ and optionally $\pi F/2$. All the required
pairings follow immediately. Let the site of $x$ be the orthogonal
projection of $\pi x$ onto the span of the marks. Then
$z_i=-B_i x$, $z_0=-Fx$, and

$$
 P_{\rm eff}=(a+\sum_i B_i)x.
$$

**Claim.** In these embeddings, if the candidate itself is the
projection of a degree-two ruling $t$ with $t^2=0$, it pairs
integrally in the proposed normalization with every projected
integral class, of any degree.

Only the five rows require a proof. At total label seven,
$a+\sum B_i=3h$. At six with the replacement,
$a+\sum B_i=4h-2e_1-2e_2$. Both give the required congruence.
At six without the replacement, a lift of the exceptional candidate
would require $\sum_{j=2}^7 e_j t=2$. Write
$t=b h-\sum m_j e_j$. Degree two forces $m_1=3b-4$. Its square gives

$$
 b^2=(3b-4)^2+\sum_{j=2}^7 m_j^2>(3b-4)^2.
$$

This requires $1<b<2$, impossible for an integer. This proves the claim.

The [finite lift check](picard.py) enumerates the 126 degree-two
null classes. Cauchy's inequality gives $(3b-2)^2\le7b^2$,
hence $1\le b\le5$. For each $b$ one needs just the integer vectors
with sum $3b-2$ and sum of squares $b^2$. All 66 candidates admit
a ruling lift in at least one stated embedding. Of the 92 combinations
with embeddings, 77 have a ruling lift and 88 pair integrally on the
entire projected lattice, also checked on a basis.

This is a statement about projected classes in specified torus frames.
It suggests a test on the allowed charges in a physical compactification.
It does not establish that every quantum gravity spectrum is of this
form or that every allowed projection is occupied.

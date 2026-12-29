# Which symmetric flux vacua have the same periods?

**F02 research theorem for the symmetric zero-superpotential model,
pending independent review.** Use the integral and modular conventions
of the [flux count](torus.md). We now forget the fluxes and count
each ordered pair $(U,\tau)$ once if it occurs at any normalized
charge $x=Q^0/192=N/3\le X$. The two modular groups act separately.
No complex conjugation or interchange of the factors is imposed.

| $X$ | Row lattices $R$ | Flux orbits $F$ | Distinct pairs $P$ | Sum of distinct pairs at each exact charge |
|---:|---:|---:|---:|---:|
| 10 | 108 | 53 | 42 | 50 |
| 100 | 11,988 | 6,245 | 4,555 | 5,626 |
| 250 | 76,156 | 40,374 | 29,586 | 36,398 |
| 500 | 310,179 | 166,755 | 121,560 | 150,106 |
| 666 | 553,034 | 298,461 | 217,275 | 268,568 |
| 1,000 | 1,255,295 | 681,337 | 495,209 | 612,728 |

At charges one to ten the successive counts of new pairs are
$1,1,1,4,4,3,3,11,4,10$. Counting all pairs at each charge gives
$1,1,2,5,4,4,4,13,6,10$. At $X=30{,}000$ there are 464,029,158
distinct pairs. The [two-term asymptotic](period-asymptotic.md)
and [constant enclosure](period-mass.md) give
$$
 0.52073<\lim_{X\to\infty}P(X)/X^2<0.52092,\qquad
 0.7247<\lim_{X\to\infty}P(X)/F(X)<0.7251 .
$$
The variance of the number of flux orbits over a uniformly chosen
pair diverges logarithmically. At $X=1000$, 424,868 pairs have
one flux orbit and the most frequent pair has 607.

[Kobayashi, Kori, Miyamoto, Nishida and Otsuka, §3.5](https://arxiv.org/html/2612.36249v1#S3.SS5)
use triangular representatives and a physical charge bound.
Their $N_{\rm flux}\le2000$ in these units gives the row $X=666$.
[Appendix F.2.1](https://arxiv.org/html/2612.36249v1#A6.SS2.SSS1)
also considers first appearances in a determinant scan at a fixed
period. Here the two middle-coefficient congruences enter first.
We describe the entire sequence of hits and multiplicities for
each target. The lattice count $\sigma_1(n)$ alone can overcount
both the orbits and the period pairs.

Forgetting $U$ as well gives [158,608 distinct axiodilatons
at $X=666$](axiodilaton.md). Each first occurs in a unique
flux orbit, and a local test decides every subsequent charge.

## 1. The order of the congruence lattice

Fix the primitive reduced quadratic $q=[A,B,C]$ of
[the first reduction](torus.md#1-from-cubic-polynomials-to-lattices).
Write $D=4AC-B^2=\delta b^2$ with $-\delta$ fundamental,
$K=\mathbb Q(\sqrt{-\delta})$, and $O_j=\mathbb Z+jO_K$. Put
$w_j=|O_j^\times|/2$, equal to three for $\delta j^2=3$, two for
$\delta j^2=4$ and one otherwise. The source period is
$U=(-B+i\sqrt D)/(2A)$. Its lattice $\Lambda=\mathbb Z U+\mathbb Z$
has multiplier order $O_b$. The allowed rows form the lattice
$$
 M=\{jU+l:Bj+Al\equiv Cj+Bl\equiv0\pmod3\}.
$$
Each index-$n$ sublattice $L$ gives $x=tn$ for
$t=D/\gcd(3,D)$. Its oriented shape is the reduced $\tau$.
Two nonzero rank-two lattices in $K$ have the same shape exactly
when one is a nonzero scalar multiple of the other in $K$.
Indeed the ratio of corresponding basis vectors lies in $K$.

We recall the quadratic lattice facts used below. After scaling,
any such lattice has basis $1,z$ with $z$ in the upper half plane.
Write its primitive equation as $az^2+hz+c=0$, $a>0$.
Then $E=4ac-h^2=\delta j^2$ for some $j$. Put
$\theta=az=(-h+\sqrt{-E})/2$. The lattice
$I=\langle a,\theta\rangle$ is an ideal in
$O_j=\mathbb Z[\theta]$, and $I\bar I=aO_j$ since
$a,h,c$ generate the unit ideal in $\mathbb Z$. Thus $I$ is
invertible and has precisely this multiplier order. The squared
absolute value on $I$ divided by the area ratio
$\operatorname{area}(I)/\operatorname{area}(O_j)=a$ gives
$[a,-h,c]$ in the indicated basis. The same normalization works
for fractional ideals. Oriented basis change gives proper
equivalence of forms, and equality of normalized forms in
oriented bases gives an oriented similarity. Hence reduced
primitive norm forms and ideal classes correspond bijectively.
Locally $I$ is principal over $O_j\otimes\mathbb Z_p$ for
every prime $p$. Indeed one of the normalized norms at
$(1,0),(0,1),(1,1)$ is a $p$-unit, and its vector generates
a principal subideal of index prime to $p$.

**Claim.** The multiplier order of $M$ is $O_f$ with
$f=b/\gcd(b,3)$. In particular
$$
 D_M=\delta f^2,\qquad t/3\le D_M\le3t .
$$
For $3\nmid D$ we have $M=3\Lambda$. Otherwise make a
unimodular substitution so $3\nmid A$, possible by primitivity
and the same three test vectors. This changes $M$ only by a
scalar, by covariance of the divisibility condition on the
cubics. Then $M=\langle U+l,3\rangle$, $l\equiv-B/A\bmod3$.
The equation for $(U+l)/3$ is $q(3T-l)=0$. The leading
coefficient is $9A$, the middle one $3(B-2Al)$ is divisible
by nine, and $4Aq(-l)=(B-2Al)^2+D$. The content is three for
$9\nmid D$ and nine otherwise, with no other primes by
invertibility of the substitution there. This gives $D_M=D$
or $D/9$ respectively. For example at $D=27$ the row lattice
has Eisenstein multiplication, even though the source stabilizer
modulo sign is trivial.

## 2. One norm form gives all charges

Choose a target shape with representative $J\subset K$ and
multiplier order $O_g$. Set
$$
 e=\gcd(f,g),\qquad m=f/e,\qquad k=g/e,\qquad
 M_e=O_e M,\quad J_e=O_e J .
$$
Then $(m,k)=1$ and
$$
 \{z\in K:zJ\subset M\}=m M_e J_e^{-1},\qquad
 [M:m\alpha J]=mk[M_e:\alpha J_e]                              \tag{1}
$$
for $0\ne\alpha\in M_e J_e^{-1}$. In fact, strip local
generators of $M,J$. At a prime where $v_p(g)\ge v_p(f)$
the scalars taking $O_g$ into $O_f$ are exactly $O_f$ locally.
Otherwise write a scalar of $O_f$ as $u+fv\theta_0$, with
$1,\theta_0$ an integral basis of $O_K$. Multiplication by
$g\theta_0$ requires precisely $v_p(u)\ge v_p(f)-v_p(g)$.
This gives $mO_e$ locally in both cases. Also
$[M_e:M]=m$ and $[J_e:J]=k$ by those generators. Taking
areas proves (1).

The index on the right is the normalized norm on the invertible
ideal $M_e J_e^{-1}$, since area ratios multiply by local
principality. Write its primitive reduced form as $Q=[a,h,c]$
of magnitude $E=\delta e^2$. Its least positive value is $a$.
Consequently the first charge for these periods is $tmka$.
Let $r_Q(r)$ count all integral representations of $r>0$,
including nonprimitive ones. At charge $tmkr$ the numbers of
row lattices and full flux orbits are respectively
$$
 \frac{r_Q(r)}{2w_g},\qquad
 \frac{r_Q(r)}{2\operatorname{lcm}(w_b,w_g)} .                  \tag{2}
$$
There are no other charges. Indeed two maps with the same
image differ by a unit of $O_g$. The remaining source action
multiplies by units of $O_b$ as in the [orbit calculation](torus.md#2-taking-the-remaining-quotient).
These roots of unity generate a cyclic group of the indicated
order and act freely on nonzero maps. In particular using
$w_f$ for the source in (2) would give a wrong answer at $D=27$.

## 3. Counting target classes

Let $\chi(p)=(-\delta/p)$ be the Kronecker symbol. For fixed
$e\mid f$ and $k$ prime to $m=f/e$, as $J$ runs over the
classes of conductor $ek$, each primitive reduced form $Q$ of
magnitude $\delta e^2$ in (1) occurs
$$
 \nu_e(k)=\frac{w_{ek}}{w_e}\, k
     \prod_{\substack{p\mid k\\p\nmid e}}
     (1-\chi(p)/p)                                             \tag{3}
$$
times. Multiplication by the class of $M_e$ and inversion
permute the classes. To check extension to $O_e$, fix an
extended lattice $J_e$. The lattices extending to it lie
between $kJ_e$ and $J_e$ and locally are unit multiples
of $O_{ek}$ after stripping a generator of $J_e$. Their
reductions are therefore lines generated by units, parametrized
by $(O_e/kO_e)^\times/(\mathbb Z/k\mathbb Z)^\times$ using
the Chinese remainder theorem. Conversely each such line
lifts to a lattice locally of the required form. For $p^d$
exactly dividing $k$, the local count is $p^d(1-\chi(p)/p)$
if $p\nmid e$, by counting units in the split, inert or
ramified quadratic algebra modulo $p$ and lifting. For
$p\mid e$ the algebra modulo $p$ is the dual numbers and the
count is $p^d$. Homotheties preserving the extension give
the action of $O_e^\times$ with stabilizer $O_{ek}^\times$.
This proves (3), including surjectivity.

Thus for one source iterate over $e\mid f$, $k$ coprime to
$m$, and reduced forms $Q$ of magnitude $\delta e^2$.
Add $\nu_e(k)$ at the first charge $tmka$ and use (2) to
track repeated hits. All sources of a given $D$ have the
same multiset of spectra. The reduced forms needed for $Q$
are already in the source list, since $\delta e^2$ divides
$D$ and its normalized charge is at most $t$.

## 4. The most frequent pair

Write $\omega=(-1+i\sqrt3)/2$ and let $I_3(V),I_2(V)$ count
nonzero Eisenstein and Gaussian integers up to norm $V$,
modulo units. For every real $X\ge3$ the unique most frequent
pair is $(\omega,\omega)$, with exactly $I_3(X)$ full flux
orbits. At $X=2$ the maximum is tied.

For $U=\omega$, (1) and (2) give $I_3(X/k)$ orbits per
target of conductor $k$. For $k\ge2$ this is strictly smaller
since there is an Eisenstein norm in $(X/2,X]$. Use
$3,4,7,9$ then the successive squares. For all other
sources $t\ge4$. If $h=0$ then $Q$ dominates $x^2+y^2$.
Otherwise it dominates $|h|(x^2+\operatorname{sgn}(h)xy+y^2)$.
Thus the total is at most
$\max(2I_2(X/4),3I_3(X/4))$. For $7\le X<400$ this is strictly
smaller by a [finite integer sum](period_direct.py) at each
integer part. For $3\le X<7$ only $D=4,12,15$ can contribute
apart from $D=3$. Here $m=k=1$ is necessary, $E=D$ and the
sole possible value of $Q$ is one. In the Gaussian case the
extra units divide out, so each such pair contributes at most
one orbit.

For $X\ge400$ disjoint disks of radius $1/2$ around the
lattice points of either norm give the upper bound
$X/2+\sqrt X$ after subtracting the origin and dividing by
two. The Eisenstein Voronoi cells have area $\sqrt3/2$ and
radius $1/\sqrt3$, by the equilateral triangle tiling. Hence
$$
 I_3(X)\ge\frac{\pi}{3\sqrt3}(\sqrt X-1/\sqrt3)^2-1/6
                > X/2+\sqrt X
$$
on that range. This completes the comparison.

## 5. Reproduction and checks

Run from the repository root with assertions enabled.

~~~sh
python3 research/f02/period_pairs.py
python3 research/f02/period_direct.py
~~~

The [formula code](period_pairs.py) groups targets by
discriminant and complete sequence of charges and row
multiplicities. The [direct check](period_direct.py) reduces
the period of each triangular sublattice independently of
(1)–(3). At $X=1000$ it compares those multisets separately
for all 10,312 sources and 1,255,295 lattices, verifies the
orbit totals per source, and checks the whole distribution
of full multiplicities. Its second raw moment sum is 3,217,823.
At $X=10$ a further comparison uses the original eight fluxes
and matches individual period and charge keys. These checks
share the conventions and some enumeration routines. An
external adversarial review remains open.

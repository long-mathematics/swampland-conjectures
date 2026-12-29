# Forgetting the spatial period in the symmetric flux count

**F02 research theorem, pending independent review.** In the
[symmetric zero-superpotential model](torus.md), fix the reduced
axiodilaton $\tau$ and allow the spatial period $U$ to vary. All
targets must be imaginary quadratic. If the primitive equation
of $\tau$ has discriminant $-\delta g^2$, with $-\delta$
fundamental, write
$$
 t_0=\delta/\gcd(3,\delta),\qquad x_0=t_0g,\qquad
 \chi(p)=(-\delta/p).
$$
Here $x=Q^0/192=N/3$ as before.

* The first charge of $\tau$ is $x_0$. Exactly one full flux
  orbit realizes it, at a source $U$ of discriminant $-\delta$.
* An exact charge occurs if and only if $x=x_0 l$ for a
  positive integer $l$ and **no inert prime $p\nmid3g$ occurs
  in $l$ to exponent exactly one**.
* All targets with the same discriminant have the same number
  of full flux orbits at every charge, given in (1) below.

Thus, for example, when $\tau=(-1+i\sqrt3)/2$ we have $x_0=1$.
Charge two is excluded, charges four and eight occur. The
extra source of conductor two is needed at eight.

## 1. Proof by varying the source

Use the [lattice and norm formula](period-pairs.md). For a
source of conductor $b$ put
$$
 D=\delta b^2,\quad t=D/\gcd(3,D),\quad f=b/\gcd(3,b),\quad
 e=\gcd(f,g),\quad m=f/e,\quad k=g/e .
$$
As $U$ varies over all classes of conductor $b$, the extended
row lattice $M_e$ ranges over all classes of conductor $e$
with the constant multiplicity $\nu_e(b/e)$ of
[the extension formula](period-pairs.md#3-counting-target-classes).
Indeed, if $3\nmid D$ then $M=3\Lambda$. If $3\mid b$,
$M$ contains $3O_f\Lambda$ by stability under $O_f$
and $3\Lambda\subset M$. Both have index three in
$\Lambda$, so they agree. In the remaining case $3$ is
ramified and prime to $b$, and $M$ is the unique index-three
$O_b$-subideal of $\Lambda$, the product by the ramified
prime. Locally this follows by stripping a generator of
$\Lambda$ and using the unique ideal of index three. This
translation of the ideal class still permutes the classes
after extension.

Let $I_e(r)$ count invertible integral $O_e$-ideals of index
$r$, including imprimitive ones. The number at exact charge
$x$ for this particular $\tau$, summed over all $U$, is
$$
 \sum_{\substack{b\ge1\\tmk\mid x}}
 \frac{w_e\,\nu_e(b/e)}{\operatorname{lcm}(w_b,w_g)}
                  I_e\left(\frac{x}{tmk}\right).              \tag{1}
$$
Indeed each norm form of conductor $e$ occurs equally often as
the source varies, by the preceding argument. Summing its
representation numbers over classes gives $2w_e I_e(r)$ by
the [norm-to-ideal correspondence](period-mass.md#1-a-uniform-ideal-bound).
The unit factors are exactly those of (2) in the period-pair
count.

Write $\rho=3$ if $3\mid b$ and $3\nmid\delta$, one otherwise.
Then
$$
 \frac{tmk}{x_0}=\frac{b^2 f}{\rho e^2}
        =\frac{\gcd(b,3)^2}{\rho} f m^2\ \in\mathbb Z_{\ge b}.
$$
The inequality follows from $e\le f$. In particular only
$b=1$ contributes at $x_0$, where $e=1$, $I_1(1)=1$ and
$\operatorname{lcm}(w_1,w_g)=w_1$. This proves both existence
and uniqueness there.

At an inert prime $p$ the index of any invertible ideal of
$O_e$ has even valuation, by local principality and the norm
in the unramified quadratic extension. For $p\nmid3g$ the
displayed factor $tmk/x_0$ has valuation $3v_p(b)$. Hence
valuation one in $l$ is impossible. Conversely assume $l$
satisfies the condition. Choose $b$ to be the product of
all inert primes of odd valuation in $l$. Each such $p\ne3$
contributes one to the valuation of $tmk/x_0$ if $p\mid g$
and three otherwise. An inert three in the product contributes
one since then $\rho=3$ and $3\nmid f$. The quotient
$r=x/(tmk)$ is integral, with even valuations at all inert
primes. Every prime of $e$ is inert. Locally realize the
desired index at each inert prime by a rational scalar,
and at split or ramified primes by ideals in the maximal
order. Combining the local choices gives $I_e(r)>0$.
This proves the criterion without any condition on the
class of $\tau$.

## 2. Counting distinct values

Let $T(X)$ count the distinct axiodilatons through $X$, and
$h_D$ denote the number of primitive reduced forms of magnitude
$D$. We have
$$
 T(X)=\sum_{\delta}\sum_{g\le X/t_0} h_{\delta g^2}
     =\sum_\delta h_\delta\sum_{g\le X/t_0}\nu_1(g),            \tag{2}
$$
where the outer sum is over fundamental discriminant magnitudes.
This follows from the first-charge theorem and the extension
formula. There is a [two-term asymptotic](axiodilaton-growth.md)
with $0.36492<\lim T(X)/X^2<0.36569$.

| $X$ | Fields | Distinct $U$ | Distinct $\tau$ | Ordered period pairs |
|---:|---:|---:|---:|---:|
| 10 | 6 | 10 | 35 | 42 |
| 100 | 47 | 312 | 3,465 | 4,555 |
| 250 | 115 | 1,257 | 22,041 | 29,586 |
| 500 | 229 | 3,603 | 89,087 | 121,560 |
| 666 | 305 | 5,549 | 158,608 | 217,275 |
| 1,000 | 455 | 10,312 | 358,387 | 495,209 |

At $N_{\rm flux}\le2000$, or $X=666$, (2) gives the following
fractions for $\mathbb Q(\sqrt{-m})$. Every entry agrees at
the published precision with the orientifold charge column of
[Kobayashi, Kori, Miyamoto, Nishida and Otsuka, Table 5](https://arxiv.org/html/2612.36249v1#S4.T5).
Their $s$ is our $\tau$. The comparison concerns this column
only.

| $m$ | Distinct $\tau$ | Percent |
|---:|---:|---:|
| 1 | 7,562 | 4.8 |
| 2 | 3,277 | 2.1 |
| 3 | 94,772 | 59.8 |
| 5 | 990 | 0.6 |
| 6 | 6,614 | 4.2 |
| 7 | 3,985 | 2.5 |
| 11 | 2,006 | 1.3 |
| 15 | 13,802 | 8.7 |
| 21 | 1,044 | 0.7 |
| 23 | 855 | 0.5 |
| 30 | 548 | 0.3 |
| 39 | 3,936 | 2.5 |
| 51 | 1,870 | 1.2 |
| 87 | 1,116 | 0.7 |

Run the [exact checks](axiodilaton.py) from the repository root.

~~~sh
python3 research/f02/axiodilaton.py
~~~

The script compares the fractions by integer inequalities. For
(1) it uses the local ideal recurrences in
[the constant calculation](period-mass.md). It checks the
support criterion and the first multiplicity, and compares
the full charge spectrum for each of 358,387 individual
targets to the direct triangular reduction at $X=1000$.
There are 3,707 target orders and 681,337 full flux orbits.

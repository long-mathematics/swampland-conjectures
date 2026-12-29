# Period enclosures on the sextic Dwork pencil

Use $m=6s$, $a=m^6$, $\eta=\exp(\pi i/6)$ and $\zeta=\eta^2$.
Write $P=\prod x_i$ and $f_m=\sum x_i^6-mP$. The integrals below
are used only in rigorous *necessary* tests. In particular, when
an interval for a period contains zero, we do not conclude that
the period vanishes.

## 1. Marking and differential equations

Use $x_5=\eta$ as affine chart. On the Fermat fibre take the
nonnegative simplex $\sum_{i=0}^4 x_i^6=1$ and apply
$\prod_{i=0}^4(1-u_i)$ where $u_i$ multiplies the $i$th
coordinate by $\zeta$. This gives the Pham cycle $e$ up to
orientation. See [Sertöz, §§4.1 and 4.3, Theorem 4.19](https://arxiv.org/abs/1803.08068v2)
and [Looijenga, Proposition 2.1 and Corollary 2.2](https://arxiv.org/abs/1005.1733v1).
Using $1-u_i$ in place of $1-u_i^{-1}$ translates the cycle
and changes the overall sign. Its group-ring intersection
polynomial is unchanged. The lattice calculations use the
coset of $F$ and are insensitive to its sign. All cycles below
are transported from zero along specified paths.

Let $\alpha_i\in\{1,\ldots,5\}$, $\sum\alpha_i=6l$. Use the
residue of $x^{\alpha-1}\Omega/f_m^l$, with $\Omega$ the usual
projective volume numerator. We need $l=1,2$. Up to a common
nonzero constant independent of $m,j$, the period on the translate
$u_0^j e$ is

$$
 \zeta^{j\alpha_0}P_\alpha(\zeta^j m),\qquad
 P_\alpha(m)=\sum_{k\ge0}\frac{(-m)^k}{k!}
 \prod_{i=0}^5 \Gamma\left(1-\frac{\alpha_i+k}{6}\right)^{-1}. \tag{1}
$$

For clarity, expand the rational form on a fixed tube around
the marked cycle near $m=0$. For $r_i=(\alpha_i+k)/6$ the
simplex beta integral contributes $\prod_{i<5}\Gamma(r_i)$
divided by $\Gamma(\sum_{i<5}r_i)$. The residue of pole order
$l+k$ differentiates the slice volume, proportional to
$t^{\sum_{i<5}r_i-1}$ at $\sum x_i^6=t$. This replaces the
denominator by $\Gamma(1-r_5)(l+k-1)!$. This is also the
higher pole factor of the cited residue formula. The binomial
coefficient cancels the factorial up to $1/(k!(l-1)!)$.
Multiply by $\prod_{i<5}(1-\zeta^{\alpha_i+k})$ from the
cycle and by $\eta^{\alpha_5-1+k}$ from the chart. Euler
reflection converts the five numerator gamma functions to
reciprocals. The exponentials leave a constant times
$\exp(\pi i k)=(-1)^k$. Zeros of a reciprocal gamma function
are taken literally. Translating the cycle adds
$\zeta^{j(\alpha_0+k)}$, proving (1).

For $\theta=m\,d/dm$, advancing the coefficient index by six gives

$$
 6^6 P_\alpha^{(6)}=\prod_{i=0}^5(\theta+\alpha_i)P_\alpha .
$$

In the all-ones case $P_1$ also satisfies

$$
 6^6 P_1^{(5)}=m(\theta+1)^5P_1 .
$$

Indeed the index-five coefficient is zero, and the reduced
recurrence follows by cancelling one factor. The scaled translates
in (1) satisfy the same equations. These identities continue
away from $m^6=6^6$.

For the invariant rank-five block, let $A$ be the group average,
$T=u_0$ at Fermat, and $b_j=AT^j e$ for $0\le j<5$. The periods
of the holomorphic form on this basis are the all-ones translates
in (1). The tests for a real middle Hodge class are the vanishing
of its period and the first derivative. They are necessary by
the Hodge filtration and transversality. They suffice because
the derivative supplies the second dimension of $F^3$ in the
invariant part. For instance the five solutions have independent
initial jets by the Vandermonde determinant. Their Wronskian
cannot vanish away from the singularities by the order-five
differential equation.

## 2. A certified continuation rule

[periods.py](periods.py) uses python-flint ball arithmetic. Here
are the details of the error test, also used by [blocks.py](blocks.py)
and [cusp.py](cusp.py). Let $d=5$ or $6$ be the differential
order in this paragraph. Write the equation as

$$
 6^6 P^{(d)}=\sum_{j=0}^d s_j m^{6-d+j}P^{(j)},\qquad s_d=1.
$$

Put $m=z+ht$ and $P(z+ht)=\sum b_n t^n$. Write
$H_{jk}=[t^k]s_j h^{d-j}(z+ht)^{6-d+j}$. Comparing
coefficients gives

$$
 (6^6-z^6)(n+d)_{\underline d} b_{n+d}
 =
 \sum_{(j,k)\ne(d,0)} H_{jk}
 (n+j-k)_{\underline j}\,b_{n+j-k}.
$$

Here $a_{\underline j}$ is a falling factorial and terms with
$k>n$ vanish. The left factorial is $(n+d)_{\underline d}$.
The recurrence uses at most the preceding six coefficients.

Compute up to $b_N$. Before accepting a step, require

$$
 \sum_{(j,k)\ne(d,0)}
 \frac{|H_{jk}|\,2^{d-j+k}}{(N-d+1)^{d-j}} < |6^6-z^6|.
$$

Otherwise bisect the step. For $n+d>N$ the ratio of the
falling factorials on the right and left is at most
$(n+1)^{-(d-j)}$. Thus induction gives
$|b_j|\le M 2^{-j}$ for the tail with
$M=\sum_{i=N-5}^N2^i |b_i|$. The Taylor series represents
the continued solution throughout the step by convergence
and uniqueness. For the derivative of order $r$ divided by $r!$
at the new center, the omitted tail before division by $h^r$ is
bounded in modulus by

$$
 M\,2^{-N-1}\binom{N+1}{r}\Big/\left(1-\frac{N+2}{2(N+2-r)}\right).
$$

This geometric majorant uses the largest ratio of consecutive
tail bounds. An interval of this radius in each real component
is added before division. No unspecified numerical ODE tolerance
is used.

## 3. The possible invariant direction

Use the [lattice notation](../f24/lattice.md). In the $b$ basis
the form is $C/1296$ and the dual-coordinate vector is
$z_i=Q(v,b_i)$. Thus $v$ has $b$ coordinates $Bz$ for
$B=1296C^{-1}$. The integral lattice $M$ consists of integer
$z$ with $z_0+z_2+z_4$ even. We give the results up to sign.
The paths in the table consist of straight segments.

| Row | Path from 0 in $m$ | Only possible primitive $z$ in $M$ | Square $R$ | $h=\gcd(Bz)$ |
|---|---|---|---:|---:|
| 11 | $8\eta$ | $(6,-20,36,-36,20)$ | 10422 | 9 |
| 12 | $4+2i,\ 7+2i,\ 10$ | $(7,-30,63,-70,42)$ | 16416 | 72 |
| 13 | $6\sqrt{80}\eta$ | $(60,-280,546,-546,280)$ | 174150 | 81 |

The phrase **only possible** has two precise meanings.

1. Assuming the [Frobenius denominator bound](frobenius.md),
   every nonzero rational invariant Hodge class is on that line,
   at any charge.
2. Without any arithmetic comparison hypotheses, every nonzero
   invariant projection of a shifted primitive Hodge flux of
   charge at most $435/4$ is on that line.

For the verification, take the two complex period equations in
$z$ coordinates. Solve the four real equations and set one
nonzero pivot coordinate to 1, checking the determinant does
not contain zero. Divide the solution by its positive norm.
Write $\ell$ for this unit vector in $z$ coordinates.

For (1), if the true primitive Hodge generator exists, its
coordinates are $\pm\sqrt{R'}\,\ell$ with $R'\le1296 B_*$
by the denominator argument. Every minor with the candidate
integer column $z$ is integral. The script verifies

$$
 \sqrt{1296B_*}\,|z_i\ell_j-z_j\ell_i|<10^{-24}
$$

for all pairs, forcing every such minor to vanish. The listed
$z$ is primitive in $M$ by the parity test and gcd in its
integral basis. For (2), $2AG$ is in the projected lattice
$K$ with square at most $870$. Its integer coordinates are
a real multiple of $B\ell$. Use the same test with
$p=Bz/h$ and upper square $870$. This establishes the
necessary direction even without (1). The argument does
not assert that $\ell$ equals the candidate direction exactly.

## 4. Budget and projection candidates

In the $b$ basis the affine projection is
$F+K$ with $F=\frac{81}{2}(1,0,1,0,1)$. Thus on the proposed
line $AG=k\,b(p)/2$ for an odd integer $k$. Here
$b(p)=\sum_i p_i b_i$. The charge of the projection is
$k^2 R/(8h^2)$.

| Row | $p$ | Charge at $k=1$ | Possible $|k|$ before testing other summands |
|---|---|---:|---|
| 11 | $(349,224,189,160,125)$ | $193/12$ | 1 |
| 12 | $(83,40,27,20,13)$ | $19/48$ | 1, 3, 5, 7, 9, 11, 13, 15 |
| 13 | $(681,512,393,288,169)$ | $1075/324$ | 1, 3, 5 |

No **purely invariant** shifted Hodge flux can occur at any of
these three fibres within budget, since $2G$ would belong to
$M$ with square at most 870, smaller than all three $R$.
Even without a budget the proposed line in row 12 misses
the purely invariant shift. Indeed $2G$ would have to be in
$2F+2M$, with all dual coordinates even and the half-vector
forming a vector outside $M$. The primitive vector in row 12
has an odd coordinate, and its even multiples lie in $2M$.
This last unlimited assertion about the actual Hodge line
uses (1). The other two listed vectors, halved, pass the
pure shift test.

The [noninvariant blocks](blocks.md) sharpen the mixed tests.
The [cusp estimate](cusp.md) handles all angles at large modulus.

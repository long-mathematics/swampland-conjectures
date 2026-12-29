# Counting symmetric flux vacua with zero superpotential

**F01 and F02 research theorem, pending independent review.**
We count the [isotropic system](../f09/symmetric.md) under the
two full modular groups. The label and the periods transform
together. At a fixed value of both periods we keep different
fluxes unless these symmetries identify them. The convention
includes the overall sign in the group. There are no weights
for the orders of the stabilizers of the final solutions.
No source cuts beyond the stated charge bound are imposed.

Set $X$ to be the upper bound on $x=Q^0/192=N/3$. The first
normalization uses fluxes divisible by eight and the second
uses the divided flux integers. Write $U$ for the common
torus period and $\tau$ for the axiodilaton. Our notation
interchanges the two modulus names used by some of the papers.

For the projections see [distinct period pairs and their
multiplicities](period-pairs.md) and [the exact charges of a
fixed axiodilaton](axiodilaton.md).

## What is being counted

* $R(X)$ reduces the torus period to a unique representative
  and divides out the axiodilaton group. It **retains** the
  action of the stabilizer of $U$ on those representatives.
  This is the divisor sum in [DeWolfe, Giryavets, Kachru and
  Taylor, (4.53)–(4.54)](https://arxiv.org/pdf/hep-th/0411061v2#page=47)
  after rescaling the charge. We call it the intermediate count.
* $F(X)$ takes orbits by that remaining action as well.
  This implements the full equivalence in [Ishiguro, Kobayashi
  and Otsuka, (72)](https://arxiv.org/pdf/2011.09154v1#page=32).
  See also their [(25)–(33)](https://arxiv.org/pdf/2011.09154v1#page=9)
  for the actual transformations. Their $\tau$ is our $U$.

The triangular reduction also appears in [Kobayashi, Kori,
Miyamoto, Nishida and Otsuka, §3.5 and Appendix F.2.1](https://arxiv.org/html/2612.36249v1#S3.SS5).
At the two elliptic periods, a triangular basis with reduced
torus period can still be related to another by a torus
stabilizer, as the index-two example in §2 illustrates.

The exact values below follow by a [short divisor calculation](torus_counts.py).
An [independent enumeration of the flux coefficients](torus_direct.py)
checks the first row. Both algorithms use standard Python.

| $X$ | $R(X)$ | $F(X)$ | Ishiguro et al., Table 1 |
|---:|---:|---:|---:|
| 10 | 108 | 53 | 312 |
| 100 | 11,988 | 6,245 | 29,218 |
| 250 | 76,156 | 40,374 | 178,191 |
| 500 | 310,179 | 166,755 | 720,710 |
| 1,000 | 1,255,295 | 681,337 | 2,896,221 |

There is a discrepancy with [Table 1 and (49)](https://arxiv.org/pdf/2011.09154v1#page=14),
also present in the [journal version](https://inspirehep.net/files/6c4b75bc38b18ff9d780f701c81b3b0a#page=13).
All five totals exceed even the upper bound $R(X)$ for the
stated quotient. We use their positive charge (34), fluxes
in $8\mathbb Z$, isotropic equations (37)–(40) and the factor
192 suppressed in (48). We do not infer a cause from the numbers.

In contrast, at $X=10$ the multiplicities by $U$ in $F$
are $33,4,4,4,3,1,1,1,1,1$. These give **all** the percentages
in [Table 2](https://arxiv.org/pdf/2011.09154v1#page=15)
at the displayed precision. In particular $33/53$ gives
$62.3\%$ at the order-three point. At $X=1000$ we get
$274765/681337$ there, or $40.3\%$, as in Table 3.
Two other displayed percentages in Table 3 differ by one
unit in the last place under nearest rounding. We get
$7.5560\ldots\%$ and $2.4385\ldots\%$ in positions two and six.

## Asymptotic results

The [proof and leading constants](torus-asymptotic.md) give
$$
 \begin{aligned}
 R(X)&=C_R X^2+B X^{3/2}+O(X^{4/3}\log(2X)),\\
 F(X)&=C_F X^2+B X^{3/2}+O(X^{4/3}\log(2X)),\\
 B&=\frac{\pi(9+12\sqrt3)}{234\zeta(3)}
                         \zeta(3/2)\zeta(1/2).
 \end{aligned}                                                    \tag{1}
$$
Here $B$ is about $-1.2691$, and
$$
 1.292487<C_R<1.292492,\qquad 0.718473<C_F<0.718478.
$$
In particular the fit $1.2501$ of [Betzler and Plauschinn,
(4.12)](https://arxiv.org/pdf/1905.08823v1#page=37)
is close to $R(1000)/10^6$ but differs from either limiting
coefficient. We do not assume which identifications were
implemented in a numerical scan.

For fixed $c\ge2$ impose $U_2,\tau_2\ge c$ in reduced
periods. The counts coincide with each other on this cut.
They are $C(c)X^2+O(X^{3/2}\log(2X))$, where $C(c)\sim27/(16\pi c^3)$
as $c\to\infty$. Examples of [certified enclosures](torus_bounds.py)
are below. These may be compared with the finite numerical
fits in [Betzler and Plauschinn, (4.16)](https://arxiv.org/pdf/1905.08823v1#page=39).

| $c$ | Lower bound for $C(c)$ | Upper bound |
|---:|---:|---:|
| 2 | 0.06065012 | 0.06065024 |
| 5 | 0.00422390 | 0.00422391 |
| 10 | 0.00053483 | 0.00053484 |

## 1. From cubic polynomials to lattices

Use [the primitive quadratic parametrization](../f09/symmetric.md#1-the-primitive-quadratic).
For clarity we recall the data. Divide each flux by eight.
The polynomials in $W=P-\tau R_0$ are
$$
 P(T)=(aT+b)q(T),\qquad R_0(T)=(rT+s)q(T),\quad
 q(T)=A T^2+B T+C,\quad D=4AC-B^2.
$$
The positive primitive $q$ is uniquely determined by the nonreal
common root. Reduce it by the torus modular group, requiring
$$
 -A<B\le A\le C,\qquad B\ge0\text{ if }A=C,\qquad
 U=(-B+i\sqrt D)/(2A).
$$
Indeed this is the ordinary half-open fundamental region.
Changing $U$ acts by determinant-one integral substitution
in the homogenized polynomials. Their middle coefficients
remain divisible by three, as is seen by reduction modulo
three, where each cubic is a sum of two cubes. A primitive
quadratic remains primitive. Thus every orbit meets the
chosen region, and two reduced representatives can be
equivalent only at the same $q$.

The two rows $(a,b)$ and $(r,s)$ belong to
$$
 M_q=\{(j,k)\in\mathbb Z^2:
             Bj+Ak\equiv Cj+Bk\equiv0\bmod3\}.
$$
Conversely this condition and positive determinant give a
solution. The axiodilaton group changes the oriented row
basis freely. After quotienting by it, we count sublattices
$L\subset M_q$ of index $n$. The index of $M_q$ in $\mathbb Z^2$
is three if $3\mid D$, nine otherwise. Therefore
$$
 x=(as-br)D/9=t_q n,\qquad t_q=D/\gcd(3,D).
$$
An index-$n$ sublattice in a rank-two lattice has
$\sigma_1(n)=\sum_{d\mid n} d$ choices by triangular normal
form. Put $S(Y)=\sum_{1\le n\le Y}\sigma_1(n)$. This proves
$$
 R(X)=\sum_q S(X/t_q).                                            \tag{2}
$$
For enumeration $D\le3X$ and $D\ge3A^2$ bound $A$ and then
$C$. At $X=10$ the complete list by $D$ is short enough
to verify by hand.

| $D$ | 3 | 4 | 7 | 8 | 12 | 15 | 24 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Number of primitive forms | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 1 |
| Contribution to (2) | 87 | 4 | 1 | 1 | 4 | 8 | 2 | 1 |

## 2. Taking the remaining quotient

Only $U=i,\omega=(-1+i\sqrt3)/2$ have nontrivial projective
stabilizers, of orders $w_q=2,3$ respectively. Else $w_q=1$.
In the complex realization $(j,k)\mapsto jU+k$, the
stabilizer acts on $M_q$ by a unit up to sign. Indeed a
substitution fixing $U$ preserves the primitive quadratic
and acts on every linear factor by multiplication of its
value at $U$ by the same denominator. At $i$ the lattice
is $3\mathbb Z[i]$, and at $\omega$ it is
$(\omega-1)\mathbb Z[\omega]$. The generators act by $i$
or a primitive cube root up to sign.

For example at $U=\omega$, use the two rows $(1,-1),(0,3)$
as basis of $M_q$. The signed substitution
$(a,b)\mapsto(b-a,-a)$ cycles the three lines modulo two
in this basis. Thus the three index-two sublattices, counted
separately in (2), give one orbit at $x=2$. Fixing the
torus period does not fix every axiodilaton orbit of labels.

For $w=2,3$ write $I_w(Y)$ for the number of nonzero ideals
of index at most $Y$ in the Gaussian or Eisenstein integers,
respectively. Exactly these lattices, after scaling $M_q$ to
the ring, are fixed by a nonidentity projective stabilizer
element. Both rings are Euclidean by nearest lattice point
division. Thus $I_w$ is the number of nonzero elements with
norm at most $Y$ divided by $2w$. The norms are $a^2+b^2$
and $a^2-ab+b^2$, respectively, and $I_w(Y)=O(Y)$ for
$Y\ge1$. Counting orbits by averaging fixed sets gives
$$
 F(X)=\sum_q\frac{S(X/t_q)}{w_q}
       +\frac23 I_3(X)+\frac12 I_2(X/4).                        \tag{3}
$$
In particular, at $X=10$ the two ideal counts are six and
two. Thus $108-(2/3)(87-6)-(1/2)(4-2)=53$.

## 3. A second check directly with the eight fluxes

The [coefficient enumeration](torus_direct.py) uses neither
divisor sums nor ideal counts. Work with $X=10$, so $N\le30$.
Choose reduced $U$ and $\tau$, including the left vertical
edge and the left half of the unit circle. Each divided
flux has magnitude at most 59 by the [linear bound](../f09/coupling.md#2-a-finite-range-with-or-without-isolation).
This reduction is simultaneous in the three identical spatial
slots. Write $U=z+iy$, $R=|U|^2$ in this section.

For a cubic $aT^3-3bT^2-3dT-e$ vanishing at $U$,
reduction modulo $T^2-2zT+R$ gives
$$
 d=a(4z^2-R)/3-2zb,\qquad e=R(3b-2za).
$$
Take leading entries $h,j$ in place of $a,b$ for the
denominator cubic $R_0$. With $V=h^2 y^2+9(hz-j)^2$,
division of the derivatives at $U$ and direct substitution
in the charge give
$$
 \tau=\frac{3(az-b)+iay}{3(hz-j)+ihy},\quad
 N=4y^2(bh-aj)=\tfrac43 y V\operatorname{Im}\tau .
$$
Since both heights are at least $\sqrt3/2$, we have
$|h|\le6$ and $|j|\le5$. If $h\ne0$, the remaining root
is rational by the common-root argument. It is $k/h$ with
$k$ integral by the rational root theorem. Thus
$z=(3j-k)/(2h)$ with $|3j-k|\le|h|$. The third flux determines
$R$ and then the fourth is tested. For $h=0$, $j\ne0$,
the two remaining entries determine $z,R$ directly.

For the numerator cubic it suffices to search
$$
 a^2 y^2+9(az-b)^2=V|\tau|^2
       \le V/4+90^2/(16 y^2 V)
$$
by the bound on $N$. The script uses rational arithmetic for
all membership tests. It applies the two groups' generators
at the elliptic points and checks that every image is again
in the enumerated set. There are 252 reduced labels including
signs, 108 after the axiodilaton identifications, 53 after
both groups, and 42 distinct pairs of reduced periods.
At charges $x=1,\ldots,10$ the individual full orbit counts
are $1,1,2,5,4,4,5,13,6,12$.

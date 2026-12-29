# A uniform three-value bound for shifted Hodge flux on the sextic pencil

**Research result, pending independent audit.** On the smooth
complex fourfolds $X_m:\sum x_i^6=m\prod x_i$, count parameters
by $a=m^6$, so $m=6s$ and $a\ne6^6$. Write $H=h^2$ for the
hyperplane square. Consider any primitive class of Hodge type
$(2,2)$ satisfying

$$
 G+\tfrac{15}{2}H\in H^4(X_m,\mathbb Z),\qquad
 Q(G,G)/2\le435/4.
$$

This includes mixtures of invariant and noninvariant classes.
No Hessian rank condition is imposed.

1. **At most three values of $a$ support such a flux. All are
   real.** Fermat works. At most one value occurs within
   $10^{-38}$ of $1000000$, and at most one within $10^{-38}$
   of $-23887872000$. These are the only possibilities. Thus
   in the original $s$ coordinate there are at most 13 parameters.
   This bound has no conjectural transport input.
2. **Under simultaneous all-prime Hodge transport** the only
   candidates are the three *centres* of this list,
   $0,1000000,-23887872000$. The exclusion also holds without
   that input when the invariant projection of $G$ is an algebraic
   class. There is no rationality restriction on $m$ or $a$.
3. No new flux is asserted to exist outside Fermat. Each
   nonzero case would have to be mixed by the
   [invariant gap](global.md). The specific remaining projections
   and multipliers are given below. The general special-locus
   and algebraicity questions F24 and F23 stay open.

**Further restrictions.** The [order-six periods and cost test](lifts.md)
leave only $|k|=3,9$ in row 12 and $|k|=1,3$ in row 13 of §1.

## 1. Reduction to a finite set of tiny disks

Use the [lattice notation](../f24/lattice.md). The product-one
average $v=AG$ belongs to $F+K$ and is a nonzero Hodge vector.
Positivity on both primitive Hodge summands gives
$Q(v,v)\le435/2$. Use coordinate rotations and conjugation to
take $0\le\arg m\le\pi/6$, with zero allowed. Mark the lattice
from zero, using the upper determination past 6, as in the
[global invariant proof](global.md#1-marking-signs-and-an-exact-period).
In the $b$ basis write

$$
 2v=k\,b(p),\qquad
 p\in\mathbb Z^5,\quad \gcd(p)=1,\quad
 p\equiv(1,0,1,0,1)\pmod2,\quad p_0>0.
$$

Here $k$ is a nonzero odd integer. Dividing out the gcd leaves the
same parity. The necessary norm bound for $p$ is
$0<p^t C p\le 870\cdot1296$.
The direction $(1,0,1,0,1)$ occurs only at Fermat by the
beta integral in the global invariant proof. Conversely the
invariant line at Fermat has this direction and $G=\pm F$
supplies the required flux.

For every other direction the cover in §§2–4 proves the
following table. It uses **only** the affine projection condition,
the two complex period equations and the budget. A point in a row
must satisfy $|m-m_*|<10^{-30}$. Here $\eta=e^{\pi i/6}$.
The last column also uses §5, which tests noninvariant components.

| Row | $m_*$ | Required $p$ | $Q(b(p)/2,b(p)/2)/2$ | Possible $|k|$ for a full flux |
|---|---|---|---:|---|
| 11 | $8\eta$ | $(349,224,189,160,125)$ | $193/12$ | none |
| 12 | $10$ | $(83,40,27,20,13)$ | $19/48$ | 3, 9, 15 |
| 13 | $6\sqrt{80}\eta$ | $(681,512,393,288,169)$ | $1075/324$ | 1, 3, 5 |

The rows use the numbering of the [arithmetic comparison](frobenius.md).
The search here is independent of the Frobenius sieve. In particular
it would also detect further directions at points of nonrational
sixth power in the covered regions. The charge column and the
budget tests follow by [exact integer arithmetic](periods.py).
Since $|m_*|<54$, the bound on $m$ and the refinement
in §5 give $|m^6-m_*^6|<6\cdot55^5\cdot10^{-50}<10^{-38}$.

## 2. Bounding the lattice on one disk

Use [mixed.py](mixed.py). On $|t|\le1$ we have two period rows
with polynomial approximations $P,G_1$ and componentwise error
bounds. Here $G_1$ denotes a derivative row, distinct from the
flux $G$. For an ordinary or exterior chart it is the derivative
in $t$. For a branch chart it is the derivative in
$x=1-m/6$. Use the equivalent rows

$$
 F_1=P-D(t)G_1,\qquad G_1,\qquad
 D(t)=t\quad\text{or}\quad x(t)-x(0)
$$

respectively. Add $\|D\|_1$ times the derivative errors to the
first errors. This uses the double zero of the period to
eliminate the linear term of the exact first row.

Form a real five-by-five matrix $A_0$ with rows the real and
imaginary parts of each constant polynomial coefficient
$F_1(0),G_1(0)$ followed by $(1,0,0,0,0)$. These are the
constants of the approximations, so any errors at the centre
are already covered. Require a determinant excluding zero. Put
$E=A_0^{-1}$, $u=A_0p$, and

$$
 X=|u_0+i u_1|,\qquad Y=|u_2+i u_3|,\qquad Z=|u_4|.
$$

For a polynomial row $f$ with absolute error bounds $\epsilon_i$
take

$$
 d_j(f)=\sum_{k\ge1}|[t^k](fE)_j|
            +\sum_i\epsilon_i |E_{ij}|.
$$

Then $a,b,c$ given by $d_0+d_1,d_2+d_3,d_4$ for $F_1$, and
$d,e,f$ given by the corresponding sums for $G_1$, satisfy

$$
 X\le aX+bY+cZ,\qquad Y\le dX+eY+fZ
$$

at any common zero of the true rows on $p$. Require $a,e<1$
and $D_0=(1-a)(1-e)-bd>0$. Inverting the two inequalities gives

$$
 X\le hZ,\quad Y\le lZ,\qquad
 h=((1-e)c+bf)/D_0,\quad l=(dc+(1-a)f)/D_0.
$$

Let $w=(h,h,l,l,1)$ and $B_0=E^t(C/1296)E$. We have

$$
 870\ge Q(b(p),b(p))\ge R_0 Z^2,\qquad
 R_0=(B_0)_{44}-
 \sum_{(i,j)\ne(4,4)} |(B_0)_{ij}|w_iw_j .
$$

Require $R_0>0$. Hence $|u_j|\le m_j$ with $m_j$ an upper
bound for $w_j\sqrt{870/R_0}$. If any required check fails,
split the disk's underlying square. Large boxes may also be
split for efficiency.

## 3. Enumeration and the common-zero test

1. Pick a unimodular matrix $U$ by reducing a rounded copy of
   $E\operatorname{diag}(m_j)$. The choice affects only runtime.
   Check $|\det U|=1$ and $UV=I$ over the integers for the
   inverse $V$. Enumerate $s=Up$ with the parity of
   $U(1,0,1,0,1)^t$ and $|s_i|\le\sum_j |(UE)_{ij}|m_j$.
   Use these bounds even if a rounded input to reduction was poor.
2. An optional integer filter for the first four rows replaces
   $L_{ij}=2^{24}(A_0 V)_{ij}/m_i$ by integers $K_{ij}$. Require
   $|\sum_j K_{ij}s_j|\le2^{24}+\sum_j |L_{ij}-K_{ij}|s_j^*$
   with $s_j^*$ the enumerated upper limit, rounding the right
   side up. Check $\gcd(s)=1$, equivalent to $\gcd(p)=1$, and
   recover $p=Vs$. Apply §1 including the exact norm test.
3. For this $p$ take scalar polynomials $f=F_1 p$, $g=G_1 p$
   and errors $e_f,e_g$ from the component errors weighted by
   $|p_i|$. A constant term larger in modulus than all higher
   absolute coefficients plus its error excludes the vector.
   Otherwise start with the complex rectangle $I=[-1,1]+i[-1,1]$.
   Discard it if the unit disk misses it, or if either
   $|f(I)|>e_f$ or $|g(I)|>e_g$ is certified everywhere.
   If $0\notin g'(I)$, intersect $I$ with
   $$
    z-\frac{g(z)+[-e_g,e_g]+i[-e_g,e_g]}{g'(I)}
   $$
   using its midpoint $z$. This keeps every possible zero.
   Indeed the difference quotient of the polynomial is the
   average derivative along the segment and belongs to its
   convex interval enclosure. We need a bound on the omitted
   value only at the prospective solution. We do not differentiate
   a value error. Repeat up to twelve times.
4. Any surviving box that is still wide forces subdivision.
   For every other survivor, convert the enclosure back to
   $m$. The program requires a listed integer $p$ and a strict
   distance below $10^{-30}$ to the associated $m_*$.
   It checks every occurrence, including overlaps. It never
   infers existence from a box containing zero.

## 4. Cover of the parameter sector

For each square of side $s_0$ use a disk centred on it with
radius $h=3s_0/4$, rescaled to radius one. The four half-size
children use substitutions $t\mapsto(\pm1\pm i)/3+t/2$.
Their disks lie inside the parent. Reuse the polynomial rows
by composition, adding discarded absolute coefficients to
the errors on truncation. When the derivative is in the
disk variable, halve this row and its error on each split.

**Ordinary region, $|m|\le10$.** Use the square $[0,16]^2$
and sector discard rules of [the compact cover](global.md#2-a-compact-cover-and-the-lattice-search).
Pass squares lying wholly inside $|m-6|\le3/32$ to the branch
argument. Otherwise continue to the disk centre as in that
cover, with the same path rules. Begin the disk approximation
when the side is at most 2 and the order-58 Taylor test
succeeds. Use the value and derivative errors of that proof.
Subsequent child truncations keep through degree 25.

**Branch region.** For $x=1-m/6$, take $w=\sqrt x$ with
$\Re w\ge0$ and $\Im w\le0$. This agrees with the chosen
continuation from $m<6$ through the upper half-plane. The
branch region maps into $|w|\le1/8$. Use the
[value and $x$-derivative polynomials](global.md#3-the-branch-disk-and-the-vanishing-cycle)
on $|w|\le1/4$. Start with the square in the fourth quadrant
of side $1/8$ at zero by substituting $(1-i)/4+3t/8$ into
the unit-disk approximations. Keep through degree 38 and
then 25 in the children. For centre $z$ and radius $h$, the
subtraction in §2 uses $D(t)=2zht+h^2t^2$. The test is valid
even on a disk containing the branch point.

**Exterior.** The [large-radius exclusion](cusp.md) already
handles $|m|\ge10^6$. For $10\le |m|\le10^6$ use
$Z=\log(m/\eta)/(2\pi)$ in
$[9/25,9/25+45/24]+i[-1/12,0]$. The endpoints are checked.
Tile the rectangle with squares of side $1/24$. On a disk
$Z=z+ht$, $h=1/32$, write the normalized period row in the
rational infinity basis using [the cusp connection](cusp.md#2-connection-and-uniform-series-error).
Its entries are the coefficients of $x^j$, $0\le j\le4$, in

$$
 b(x)e^{-i(z+ht)x}
 \sum_{n\ge0}d_n(x/(2\pi i))
       (-6^6 e^{-12\pi z})^n e^{-12\pi nht}.
$$

Here $b(x)$ has the five enclosed normalized connection
coefficients. Multiply the resulting row by $B_\infty^{-1}$
to return to the $b_j$ lattice basis. This is the period of
the holomorphic form times a nonvanishing scalar. Both its
value and its $t$-derivative must vanish on the vector.

On $|t|\le2$, $|x|\le1$, the checks give
$|z|+2h<2.4$, $\|b\|_1<2$,
$q_* = 6^6 e^{-12\pi(\Re z-2h)}<0.3$ and column sums of
absolute values of $B_\infty^{-1}$ at most 40000.
By the cusp bound $|d_n|\le1$ and Cauchy's estimate in $x$,
each resulting entry is bounded by
$2e^{2.4}\cdot40000/(1-0.3)<2\cdot10^6$. With the sum cut
at $n=N_1$, the same bound times $q_*^{N_1+1}$ applies to
the omitted part. Require $q_*^{N_1+1}<2\cdot10^{-60}$.
Cut the retained expression at degree $K_0=182$ in $t$.
By Cauchy's estimate at radius 2, on $|t|\le1$ a value error
bound is

$$
 e=2\cdot10^6(2^{-K_0}+2\cdot10^{-60}).
$$

For the derivative use $(K_0+2)e$ by summing the differentiated
tail, and $\sum_{k\ge1} k2^{-k}=2$ for the omitted $n$-sum.
For child composition keep through degree
$\max(34,50-6l)$ when the parent depth is $l$, numbering the
initial squares at depth zero.

## 5. Uniqueness, reality and the character restrictions

Continue the marked periods to each centre $m_*$ by the
[specified paths](periods.md#3-the-possible-invariant-direction).
Use ordinary continuations on the full small disks, including
across the real axis at 10. For $p$ in that row let $f_p(m)$
be its holomorphic period from (1) of [the period calculation](periods.md).
The [local check](near.py) verifies on the closed $10^{-30}$
disk that $f_p''/2$ lies in a single complex rectangle on
which the absolute value is between $10^{-3}$ and 1. It also
verifies $|f_p(m_*)|, |f_p'(m_*)|<10^{-60}$. The difference
quotient of $f_p'$ belongs to twice this rectangle by integration
on the segment. In particular $f_p'$ is injective there.

**Exactly one critical point.** On the circle of radius
$10^{-50}$ about $m_*$ the function $f_p'(m)-f_p'(m_*)$
has modulus at least $2\cdot10^{-53}$. It has just one simple
zero inside. By Rouché's theorem so does $f_p'$. Write $m_c$
for this critical point. Thus the invariant projection test for
this direction reduces to the single equality $f_p(m_c)=0$.
Integration of the derivative bound gives
$|f_p(m_c)|<2\cdot10^{-60}$. This estimate by itself cannot
settle the equality.

For the verification, use the order-18 Taylor test at each
centre with step $h=10^{-30}$. For derivative order $r=0,2$,
divided by $r!$, bound the variation from the centre by

$$
 h^{-r}\left(
  \sum_{j=r+1}^{18}\binom jr |b_j|+
  20^2 \sum_{j=13}^{18} |b_j|2^{j-18}
 \right)
$$

in the notation of [the Taylor rule](periods.md#2-a-certified-continuation-rule).
The last term bounds the tail since for both orders
$\sum_{l\ge1}2^{-l}\binom{18+l}r<400$.

The critical point is fixed by reflection in the
ray through the centre. To see this, write $P(m)$ for the row
of six holomorphic periods with $\sum_j P_j=0$, extending $p$
by a sixth entry zero. Put $\zeta=\eta^2$.

* At $8\eta$ or $6\sqrt{80}\eta$, reflection is
  $m\mapsto\zeta\bar m$. The series with real coefficients at
  zero gives $P_j(\zeta\bar m)=\zeta^{-1}\overline{P_{-1-j}(m)}$
  and the identity continues along the ray. Reversing the
  six entries of $p$ gives $-p$ modulo the constant column.
  Thus reflection preserves critical points.
* At 10 let $P^+,P^-$ be the two rows continued from above
  and below 6. Write $S b_j=b_{-j}$. Then
  $P^-(\bar m)=\overline{P^+(m)}S$ by the same series.
  The two determinations differ by the monodromy $R$ at 6.
  By [the branch computation](global.md#3-the-branch-disk-and-the-vanishing-cycle)
  it has a one-dimensional negative eigenspace spanned by
  $b_0$ and fixes the orthogonal complement. Thus
  $R p=p-(C p)_0 e_0$ in the five coordinates. Directly,
  $(C p)_0=126$ and $S p=-R p$ modulo the constant column.
  Hence $S R p=-p$ and the upper determination on $p$ again
  takes critical points to critical points by reflection.

Uniqueness now puts the critical point on the ray in either case. This
also accounts for the initial reduction by complex conjugation.
No additional value of $a$ can arise by reflecting back.

For each of the order-two and order-three character tests use
the same variation estimate at $r=0$ with its order-six equation.
Run the [verified short-relation test](blocks.md#3-integer-tests-with-verified-inequalities)
with integer scale $10^{23}$. All the results in the character
table hold on the **entire disks**, including positivity on the
real period kernels. Thus [the divisibility test](blocks.md#4-a-divisibility-obstruction)
applies without knowing the exact parameter. In rows 11 and 12
it requires $3\mid k$. This eliminates row 11, and gives the
last column of §1. This proves the unconditional bound.

## 6. Exact centres under comparison

It suffices to assume that the rational Hodge class $v=AG$
has rational Hodge conjugates compatible with conjugation at
every coefficient prime, as in [the comparison discussion](frobenius.md).
A proposed sufficient input is the combination of
[Goel v2](https://hexagonmath.org/2612.01812v2) and
[Barez, Theorem C with its affine input](https://hexagonmath.org/2612.04513v1).
These preprints are not verified here. For an algebraic class
$v$ the required compatibilities follow from conjugation of
cycle classes.

By the [local pole argument](README.md#2-local-contradiction-at-a-pole)
$m$ is then an algebraic integer. One may use just the
rank-one projector defined by $v$. Each conjugate preserves the
square and lies in the corresponding primitive invariant space.
The affine condition $v\in F+K$ also transports. Indeed it says
that $v+15H/2$ is the average of an integral middle class.
One direction follows by definition of the shift. For the other,
a preimage $y$ gives a primitive $y-15H/2$ since averaging
preserves its pairing with $H$. This equivalence concerns
lattice classes only. Integral comparison and compatibility
with the group average give the image condition locally over
every $\mathbb Z_\ell$ at the conjugate fibre. Membership in
a rational lattice is equivalent to membership at every prime,
so the condition holds integrally.

Consequently the projection search through §4 applies to every
conjugate, even without transporting the other components of $G$.
For $a\ne0$ no conjugate is zero. The three projected charge
coefficients $193/12,19/48,1075/324$ lie in distinct rational
square classes, by the primes 193, 19 and 43 respectively.
Since the charge is preserved, every conjugate must stay in
the same row, up to rotation and reflection. By §5 each row
allows at most one real value of $a$. Thus $a$ is rational.
Being integral and within $10^{-38}$ of the indicated integer,
it equals that integer. This proves the conditional assertion,
and the assertion for algebraic projections.

## 7. Reproduction and audit boundary

Run the following with assertions enabled and python-flint 0.8.0.

~~~sh
python3 cusp.py
python3 periods.py
python3 compact.py
python3 mixed.py
python3 near.py
~~~

The main cover uses 300 bits and 768 bits for the connection.
The first two columns below count accepted squares and enumerated
integer tuples. The last column counts calls to the scalar root
test. Counts can include overlap and work on subsequently
subdivided squares.

| Region | Squares | Tuples | Root tests |
|---|---:|---:|---:|
| Branch | 12 | 3,178 | 85 |
| Ordinary | 1,265 | 1,173,392 | 23,214 |
| Exterior | 1,455 | 1,607,010 | 34,505 |

A second cover used 400 bits and 992 for the connection, different
waypoints $4+3i,8+3i$, ordinary transport and disk orders 201
and 72, child order 34 in place of 25, branch order 201, cusp
transport order 285, exterior order 192 and exterior grid origin
$91/250$ in place of $9/25$. It used a rational inverse for $U$,
changed the two rounding powers from 30 and 24 to 33 and 31,
and lowered the box size and volume cutoffs to 5000 and 125.
It verified the same table of possible enclosures with 15,
1480 and 1776 accepted squares respectively. The integer inverse
routine in the first run can produce the adjugate for determinant
$-1$. The program handles this sign and checks the product
exactly. The symmetric enumeration is also unchanged by
simultaneously negating the inverse.

[near.py](near.py) uses 832 bits for the invariant derivative
and 896 bits for the other characters. The programs implement
the numerical enclosures and finite checks. The geometric
identifications, continuation choices, global inequalities,
comparison inputs and the proof itself require independent
review. In particular the small enclosures give no lower
bound on the number of non-Fermat solutions.

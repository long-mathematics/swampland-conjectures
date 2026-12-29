# The least charge for simultaneous weak coupling and large complex structure

**F01 and F09 research theorem, pending independent review.**
Use [the untwisted four-period system](coupling.md) and
$N=N_{\rm flux}$ in its 16-integer normalization. Impose
isolation and a simultaneous cut
$$
 \operatorname{Im}S\ge c,\qquad -\operatorname{Im}U_i\ge c
                      \quad(i=1,2,3).
$$
For each **positive integer** $c$, the smallest possible
charge is as follows.

| Conditions | Least $N$ |
|---|---:|
| No extra equation on $W$ | $\lceil 2\sqrt3\,c\rceil$ |
| $W=0$ | $2c^2+2$ |
| $W=0$, permutation-invariant flux and identical tori | $12c^2$ |

The first row can be attained with permutation symmetry too.
The last row gives $Q^0/192=4c^2$ in the conventions of
[Betzler and Plauschinn, Figure 10 and discussion](https://arxiv.org/pdf/1905.08823v1#page=39),
explaining the three observed thresholds $16,100,400$.
No further source, volume or other physical cuts enter.

## 1. Low words

Use $z_0=S$, $z_i=-U_i$, $z_\nu=x_\nu+i y_\nu$ and
$v=n_x a_y h=n_x u$ as in the [discriminant proof](coupling.md#4-the-discriminant-of-the-spatial-slice).
Write $P=\prod y_\nu$. The squared magnitudes in each
pair of opposite words of $h$ are equal and one per pair
sums to $N$. A nonzero empty entry therefore costs at
least $P\ge c^4$.

Suppose the empty entry vanishes. The singleton entries of
$u$ are then integers $s_\nu=v_{\{\nu\}}$ and
$h_{\{\nu\}}=s_\nu\sqrt P/y_\nu$. If all are zero then
the support at the center has only two-letter subsets,
which are fixed by common diagonal scaling. This excludes
isolation. Any two nonzero singletons cost together at least
$2|s_i s_j|P/(y_i y_j)\ge2c^2$.

With exactly one nonzero singleton, call that slot 0 by
permutation. The [four positive terms](coupling.md#5-the-zero-discriminant)
apply directly. In their notation
$$
 3c^2\le\sum_{i=1}^3 y_i^2
    \le t_0(N-t_0)\le N^2/4 .                                    \tag{1}
$$
Together these bounds give $N\ge2\sqrt3\,c$ for $c\ge2$.
For $c=1$ the [charge-three maximum](coupling.md) is below
one, and charge four works by the example there with $p=1$
(the construction and isolation apply at one).

## 2. An exact fixed-charge maximum without the extra equation

In fact at each $N\ge6$ the greatest possible minimum of the
four heights is
$$
 \sqrt{t(N-3t)},\qquad
 t^2(N-2t)=\operatorname{nearest}(N^3/54),\qquad 0<t<N/3.       \tag{2}
$$
Either nearest integer gives the same answer in a tie.
This rounding differs from the one for a single specified
period.

To prove (2), set $t=N/6+d$. Then
$$
 t^2(N-2t)-N^3/54=(N^2/6)d-2d^3,\qquad
 t(N-3t)=N^2/12-3d^2.
$$
The first expression is odd and strictly increasing on
$|d|<N/6$. At $d=1/6$ it exceeds $1/2$.
Take the nearest integer as in (2), so $|d|<1/6$ and
$t\ge1$ (at $N=6$ we have $t=1$). The [symmetric cubic
example](coupling.md#6-rounding-the-optimal-parameter)
has spatial heights $\sqrt{t(N-3t)}$ and central height
$t$ times that. The minimum $L$ thus satisfies
$$
 L^2>(N^2-1)/12,\quad L^2\ge N/2,\quad L^4>N.
$$

Any strict improvement must have just one singleton and
vanishing empty word by §1. From the height equations
$t_0t_i=(AC_i)^2 y_i^2$ we get
$\sum_i (AC_i)^2\le N^2/(4L^2)<4$, so all these integers
$AC_i$ are units. Also $|t_0-N/2|<1/2$ and
$$
 \sum_{i=1}^3(t_0t_i-L^2)\le N^2/4-3L^2<1/4 .
$$
Consequently $t_j|t_i-t_k|\le(N+1)/(4(N-1))<1$.
As in [the integral translation argument](coupling.md#6-rounding-the-optimal-parameter),
this is the magnitude of an integer. Thus all three $t_i$
are equal, and their common value has $t^2(N-2t)$ integral.
The centered cubic above makes the nearest integer optimal,
proving (2).

Now take $N=\lceil 2\sqrt3\,c\rceil$ for $c\ge2$.
Then $N\ge7$ and $N^2-12c^2$ is a positive integer, so
$L^2>(N^2-1)/12\ge c^2$. This attains the first row.

## 3. Adding the holomorphic equation

For $W=0$ at $c=1$, the [single-period bound](zero.md)
already requires $N\ge4$. Suppose $c\ge2$. A nonzero empty
entry costs at least $c^4\ge2c^2+2$. Otherwise the equation
$W=0$ in the central frame reads
$$
 \sum_\nu h_{\{\nu\}}=0,\qquad
 h_{\{0,1\}}+h_{\{0,2\}}+h_{\{0,3\}}=0.                         \tag{3}
$$
This follows by pairing complementary terms in evaluation
at $i$. There are at least two nonzero singletons. With
at least three, summing all pairwise cost bounds gives
at least $3c^2\ge2c^2+2$. If exactly two occur and either
integer has absolute value at least two, their cost is at
least $4c^2$. Thus we need only consider units in slots 0
and 1. By (3) we have $y_0=y_1$.

Let $R=y_2 y_3$. The singletons contribute $2R$. Also
$u_{\{2,3\}}=v_{\{2,3\}}$ is integral and nonzero. Otherwise
every supported word has opposite signs in slots 0 and 1,
giving a flat direction. Hence
$|h_{\{0,1\}}|=|h_{\{2,3\}}|\ge y_0/\sqrt R$.
The second relation of (3) and Cauchy–Schwarz give
$$
 N\ge 2R+\frac{3c^2}{2R}\ge 2c^2+\frac32 ,
$$
since $R\ge c^2$ and the middle expression is increasing
there. Integrality proves the lower bound.

For all $c\ge1$ the following example in the **upper**
variables attains it.
$$
 W=(z_0-z_1)(z_2z_3+c^2)+z_0z_1+z_2z_3-z_0z_3-z_1z_2,
 \qquad z_\nu=ic.
$$
All derivatives of order zero and one vanish, the Hessian
has determinant $-4c^2$, and the complementary pairing
gives charge $2c^2+2$. The periods agree, but the fluxes
distinguish the tori.

## 4. The permutation-invariant problem

Use [the symmetric parametrization](symmetric.md) with $U$
in the upper half-plane and $x=N/3$. To avoid conflict with
the height threshold, write the lower row of the integer
matrix there as $(r,s)$. The product identity is
$$
 \tau_2 U_2=\frac{9x}{4 A M},\qquad
 A M=A^2 |rU+s|^2,\qquad 3\mid M .
$$
When $AM\ge9$ this implies $x\ge4c^2$. If $r=0$, then
$AM=A^2 s^2$ and $3\mid As$, so this always applies.
For $r\ne0$ and $c\ge3$ we again have $AM\ge A^2r^2c^2\ge9$.

At $c=2$ the exception would have $AM=6$, $A=|r|=1$.
Now $s-rB/2$ is a multiple of $3/2$ by the congruence
$Br+s\equiv0\bmod3$, and its square is at most two.
It vanishes, so $U_2=\sqrt6$, $D=24$ and $\tau_2=m/\sqrt6$.
Thus $m\ge6$ by $3\mid m$, and $x=mD/9\ge16$ as required.
At $c=1$ the refined spatial maxima in (1) of the symmetric
calculation for $x=1,2,3$ are below one in height.

Finally $q(T)=T^2+c^2$ and matrix $3I$ give $U=\tau=ic$,
$x=4c^2$ and $N=12c^2$ at every positive integer $c$.

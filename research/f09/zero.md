# The exact coupling bound with vanishing superpotential

**F01 and F09 research theorem, pending independent review.**
Add $W=0$ to the [untwisted flux equations](coupling.md#1-real-tensor-form-of-the-equations)
of [Antoniadis, Guillen and Lacombe, §4](https://arxiv.org/pdf/2404.18995v3#page=28).
This is the holomorphic system $W=\partial W=0$. Equivalently
it is the Hodge condition in the [pure tensor model](threefold.md).
Keep all 16 integers, the four independently varying periods
and the same charge $N$. Require isolation at fixed flux.
We impose no additional source constraints.

At every integer $N\ge3$ there is an isolated solution and
the **greatest possible height of any specified period** is
$$
 \boxed{
 \max\operatorname{Im} S
  = \begin{cases}
      N/(2\sqrt3) & 3\mid N,\\
      \sqrt{(N^2-4)/12} & 3\nmid N .
    \end{cases}}                                                   \tag{1}
$$
Here $z_0=S$, $z_i=-U_i$ as before. The minimum coupling is
the reciprocal of (1). All four periods of every isolated
solution are imaginary quadratic. Each absolute primitive
discriminant divides a common positive integer at most $N^2$.
There are no isolated solutions below three.

A [permutation-invariant flux on the diagonal](symmetric.md)
can attain (1) exactly for multiples of three. The other
charges occur with independent tori. There is a further
difference for [simultaneously large periods](threshold.md).
See the [symbolic checks](zero.py).

## 1. A common invariant in four slots

Use the [real normalization](coupling.md#4-the-discriminant-of-the-spatial-slice)
$v=n_x a_y h$ at a solution. For each slot change to the
complex orthonormal basis $f_\pm=(1,\pm i)^t/\sqrt2$.
Write $c_T$ for the coefficients in this new basis, where
$T$ gives the locations of $f_+$. They obey
$c_{T^c}=\overline{c_T}$. At the center $(i,i,i,i)$ the
evaluation $(1,-i)$ picks out $f_+$ with multiplier $\sqrt2$.
Self-duality leaves only even $|T|$, and $W=0$ removes the
extreme pair. These statements transport under the change
of frames since the evaluating rows transform by nonzero
scalars. Put
$$
 u_i=|c_{\{0,i\}}|^2,\quad N=u_1+u_2+u_3,\qquad
 K=N^2-2(u_1^2+u_2^2+u_3^2).
$$
The norm formula gives the identity for $N$. In particular
$$
 -N^2\le K\le N^2/3.                                             \tag{2}
$$

**Isolation is equivalent to $K\ne0$.** In the normalized
frame the holomorphic Hessian of the polynomial in the four
$z_\nu$ has zero diagonal and off-diagonal entries
$-c_{\{j,k\}}$ in positions complementary to $j,k$. Indeed
the two differentiated rows each contribute $i/\sqrt2$
on $f_-$ and the other rows contribute $\sqrt2$ on $f_+$.
Its determinant is $\sum u_i^2-2\sum_{i<j}u_i u_j=-K$.
At a critical zero this Hessian tests the full differential
of $W=\partial W=0$. A kernel implies an actual deformation
by the [tangent criterion](regions.md#2-exact-tangent-test).
In detail the one-conjugate evaluations are $W$ plus a
multiple of a first derivative, so a tangent vector also
kills the differential of self-duality. Its symmetric
infinitesimal action therefore kills $h$, and exponentiation
preserves the normalized tensor, hence also the Hodge condition.

## 2. An integral square in every direction

Fix any slot $\nu$ and write the two integral slices
as $F,H$ in that slot. For a real two-by-two-by-two tensor
$L$ write $\Delta(L)$ for the discriminant of its binary
determinant pencil. For each change of basis in a slot of
$L$ this transforms by the square of the determinant.
For the pencil slot this is the binary discriminant law,
and for the other two it follows by scaling the determinant.

The following identity holds as a binary quartic in $X,Y$.
$$
 \Delta(XF+YH)
 = \frac{K}{4 y_\nu^2}
       \big((Y+x_\nu X)^2+y_\nu^2 X^2\big)^2 .                   \tag{3}
$$
To check this, the contracting row in the normalized frame
is $(X\sqrt{y_\nu},(Y+x_\nu X)/\sqrt{y_\nu})$. Denote its
squared length by $R$. In the complex basis in the other
three slots the contracted tensor has no extreme words.
The three products of opposite entries are $R u_i/2$ up
to permutation. For a cube supported there with opposite
products $P_i$, direct expansion of the discriminant gives
$\sum P_i^2-2\sum_{i<j}P_iP_j$. Returning to the real basis
contributes $(-i)^6=-1$. The remaining real frame changes
have determinant one. This proves (3).

For an isolated solution the quartic is nonzero. Comparing
the $XY^3$ and $X^2Y^2$ terms to the leading $Y^4$ coefficient
shows that $x_\nu$ and $x_\nu^2+y_\nu^2$ are rational.
Write the quadratic inside the square as
$$
 \frac{aY^2+bXY+cX^2}{a},\qquad a>0,\quad \gcd(a,b,c)=1,
 \qquad D=4ac-b^2>0 .
$$
Thus $a z_\nu^2-b z_\nu+c=0$. By primitivity the integral
quartic is $k(aY^2+bXY+cX^2)^2$ for an integer $k\ne0$
(the square is primitive by reduction modulo any prime).
Comparison in (3) gives
$$
 \Delta(H)=ka^2,\qquad 4y_\nu^2=D/a^2,\qquad K=kD.              \tag{4}
$$
In particular $K$ is integral, and the absolute primitive
discriminants all divide $|K|$.

There is a useful congruence
$$
 K\equiv -N^2\pmod4.                                             \tag{5}
$$
First $k\equiv0,1\bmod4$ since the primitive quadratic takes
some odd value at $(1,0),(0,1)$ or $(1,1)$, and every integral
pencil discriminant is a square modulo four. Modulo two the
discriminant of a cube is the square of the sum of its four
opposite products. Indeed the middle coefficient of the
binary determinant is this sum up to signs. In the cube
$XF+YH$ the mixed coefficient of this sum reduces to $N$
by the complementary pairing. Thus the $X^2Y^2$ coefficient
of the quartic gives $k b^2\equiv N^2\bmod2$. Both sides
are zero or one modulo four, proving (5) by (4).

## 3. Bounding the height

For $K>0$ we have $4y_\nu^2\le K\le N^2/3$. By (5),
$N^2-3K$ is a multiple of four, positive if $3\nmid N$.
This gives (1).

For $K<0$ we have $|\Delta(H)|\ge3$ by the discriminant
congruence. So $4y_\nu^2\le -K/3\le N^2/3$. If $3\nmid N$
and $K>-N^2$, (5) again saves at least four in the numerator.
If $K=-N^2$ with $3\nmid N$, then $\Delta(H)=-3$ would
force $k=-3$ and $3\mid K$ by (4), impossible. Hence
$4y_\nu^2\le N^2/4\le(N^2-4)/3$ for $N\ge4$.
For charges one and two the general bound $4y_\nu^2\le N^2/3$
already contradicts modular reduction, which gives
$4y_\nu^2\ge3$. Zero flux has no isolate.

## 4. Integral attainments at every charge

Take three positive integers $m_i$ summing to $N$, differing
by at most one. Set indices cyclically and write
$$
 p_i=m_{i+1},\qquad q_i=m_{i+2},\qquad
 d_i=N/2-m_i,\qquad y^2=(N^2-2\sum m_i^2)/4 .
$$
The positive $y$ is exactly the value in (1). Take
$$
 \begin{aligned}
 W&=N-\sum_i p_i U_i+\sum_i q_i U_j U_k
                 -S(1+U_1 U_2 U_3),\\
 S&=N/2+iy,\qquad U_i=(d_i-iy)/p_i .
 \end{aligned}
$$
Its charge is $N$. We have $\sum d_i=N/2$,
$\sum_{i<j}d_i d_j=y^2$, $d_i^2+y^2=p_iq_i$ and
$\prod(d_i-iy)=-\prod m_i$. Hence $\prod U_i=-1$,
$q_i/U_i=d_i+iy$. These relations immediately give
$W=\partial W=0$. For isolation,
$W_{S U_i}W_{U_j U_k}=q_i/U_i-S=-m_i$, so the determinant
of the four-by-four Hessian is $-4y^2\ne0$. This works even
when one $d_i$ vanishes. At $3\mid N$ the label is symmetric.
The same height can be attained in any specified slot by
permutation of the upper half-plane coordinates and tensor.

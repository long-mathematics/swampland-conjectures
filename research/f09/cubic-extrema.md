# Least coupling at every charge in the one-modulus cubic approximation

**F01 research theorem, pending independent review.** Use
[Kobayashi, Kori, Miyamoto, Nishida and Otsuka, (4.1)–(4.3) and (4.15)](https://arxiv.org/html/2612.36249v1#S4),
with unit intersection normalization. We impose both covariant
critical equations, allow arbitrary superpotential, and require
$h=\operatorname{Im}U\ge1$. Isolation is in the open product of
upper half-planes before the cut. The minimum coupling is
$1/Y(N)$ where $Y(N)$ is the greatest possible
$y=\operatorname{Im}\tau$ at an isolated solution of charge
$N=N_{\rm flux}$. These results concern the cubic approximation.
They do not bound errors from changing the periods.

Every positive integer charge occurs. Write $g(t)=t^2(3N-t)$,
strictly increasing on $0<t<2N$. Then

* For $1\le N\le4$, take $l=\lfloor3N/2\rfloor$. We have
  $Y(N)^4=3(2N-l)l^3$.
* At $N=5$, solve $g(t)=482$ in the indicated interval. Then
  $Y(5)=t\sqrt{3t(10-t)}/6$.
* For $N\ge6$, take $k$ nearest to $27N^3/32$ among the
  integers for even $N$ and among the odd integers for odd $N$.
  Solve $g(t)=4k$. Then
  $Y(N)=t\sqrt{3t(2N-t)}/8$.

| $N$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $Y(N)$ approximately | 1.31607 | 3 | 4.42673 | 6 | 8.12764 | 10.12494 | 13.78117 | 18 |

The exact maximum of $h$ is given in §6. For integer $c\ge2$
the least charge with $h,y\ge c$ is $\lceil 2c/\sqrt3\rceil$.
At $c=1$ it is one. See [the critical-zero problem](cubic-zero.md)
for the charge restriction and different threshold at $W=0$.

## 1. Normalizations and isolation

Write $U=u+ih$, $\tau=x+iy$. Use [the flux tuples](../f02/cubic-periods.md#1-integral-parametrization)
$F,H$ in $6\mathbb Z\oplus2\mathbb Z\oplus\mathbb Z\oplus\mathbb Z$
and $M=6N$. In particular
$$
 6W=F(U)-\tau H(U),\qquad H(T)=a-3bT+3cT^2-dT^3.
$$
The subscript $i$ on a tuple denotes its entry at degree $i$,
starting at zero. A tilde denotes translation of the polynomial
by $T\mapsto T+u$, so that
$$
 (\tilde a,\tilde b,\tilde c,d)=
 (a-3bu+3cu^2-du^3,b-2cu+du^2,c-du,d).
$$
The equations are precisely
$$
 \widetilde F=x\widetilde H+
           y(h^3d,-h\tilde c,\tilde b/h,-\tilde a/h^3),
 \quad
 M=y(h^{-3}\tilde a^2+3h^{-1}\tilde b^2+3h\tilde c^2+h^3d^2).
                                                               \tag{1}
$$
Indeed the first equation is obtained from
$F(U)-\bar\tau H(U)=0$ and
$(U-\bar U)(F'-\tau H')=3(F-\tau H)$ by comparing real and
imaginary parts at $ih$ after translation. Pair with $H$
to obtain the second.

Equivalently we have the [four-slot tensor equations](coupling.md#1-real-tensor-form-of-the-equations)
with three identical spatial slots, symmetric integer entries
and tensor charge $M$. The diagonal spatial derivative is the
sum of three equal terms, including the connection terms.
The same basis covariance applies. For isolation one can
therefore use [the real-frame argument](coupling.md#3-what-isolation-means).
In particular, a pure cubic power $H$ cannot occur at an
isolated solution, by the rank-one flattening obstruction.
One can also see this directly after sending the power to a
constant and centering the solution. The two opposite pure
words are then fixed by a nontrivial simultaneous spatial
scaling and compensating central scaling. The real-frame
argument gives at most one isolated solution for each label.

The [integer bound for reduced tensors](coupling.md#2-a-finite-range-with-or-without-isolation)
also implies finiteness here. Translate $U$ by sixes to the
strip and reduce $\tau$. For the estimate alone translate
$U$ further by an integer of magnitude at most three to the
usual region, possible since $h\ge1$. This preserves tensor
integrality even when the special coefficient lattice changes.
Every entry there has absolute value below $2M$. Translating
back multiplies the maximum by at most $4^3$, so each tuple
entry in the strip has magnitude below $768N$. This is a
linear bound even for nonisolated solutions.

## 2. A linear denominator

Suppose $H=(d_0,C,0,0)$ with $C\ne0$, in any integral frame.
Write $A=F_3$. If $A=0$ then $\tilde a=0$ in (1), and fixing
$u,x,y/h$ gives a family. Otherwise put $t=y C^2/h$.
Equation (1) reads
$$
 \begin{aligned}
  0<t<2N,\quad
  u&=(d_0+(6N-3t)/A)/(3C),\\
  h&=\frac{\sqrt{3t(2N-t)}}{|AC|},\qquad y=t h/C^2,\\
  F_2&=t/C+A u,\qquad F_1=Cx+2tu/C+A u^2,\\
  F_0&=d_0 x+3tu^2/C+A u^3 .
 \end{aligned}                                                   \tag{2}
$$
Conversely these data solve the equations. They are isolated.
Indeed $F_0-(d_0/C)F_1$ as a function of $t$ is a constant
minus $2g(t)/(A^2 C^3)$, by substitution. Hence it determines
$t$, and $F_1$ then fixes $x$. In particular
$$
 y\le\frac{9N^2}{4|A C^3|},\qquad h\le\frac{\sqrt3 N}{|AC|}.
                                                               \tag{3}
$$

In the original lattice $C$ is even. For $|A C^3|=8$ we
may take $A=1,C=2$ by overall sign and reflection
$(U,\tau)\mapsto(-\bar U,-\bar\tau)$ with
$(F(T),H(T))\mapsto(F(-T),-H(-T))$. Write $d_0=6j$.
Putting $F_1=2v$ we have
$$
 F_2=N+j,\quad u=N+j-t/2,\quad
 2x=2v-(N+j)^2+t^2/4,\quad
 F_0=6jv+(N+j)^3-3j(N+j)^2-g(t)/4 .                            \tag{4}
$$
Thus $k=g(t)/4$ must be integral and congruent modulo six
to $N+(1-3N)j$. This runs through all residues for $N$ even
and all odd residues for $N$ odd. These conditions suffice,
by choosing $j$ accordingly and taking $v=0$. Translate
back to the width-six strip if necessary.

## 3. The large-charge optimizer

For $N\ge6$ put $X=3N/2$, $t=X+D$, $r=D/X$. We have
$$
 \begin{aligned}
 g(t)-X^3 &= X^2D(1-r-r^2),\\
 X^4-3(2N-t)t^3&=X^2D^2(6+8r+3r^2).
 \end{aligned}                                                  \tag{5}
$$
By monotonicity of the objective on each side of $X$,
only the adjacent grid points for $k$ in (4) need comparison.
At either point $|g(t)-X^3|\le8$, giving $|r|<3/250$ by
substitution at the two endpoints and $X\ge9$. On that
range
$$
 5.7<\frac{6+8r+3r^2}{(1-r-r^2)^2}<6.3 .
$$
The loss in the second line of (5) is this factor times
$(g(t)-X^3)^2/X^2$. For even $N$ the nearest integer is
within $1/4$ and the other is at least $3/4$ away. For
odd $N$ these bounds are $31/32$ and $33/32$ for the odd
grid. Since $6.3\cdot31^2<5.7\cdot33^2$, the nearest
choice wins. At a grid point itself the loss is zero.

In particular $h>X\cdot0.48>1$ by (2), and
$y>0.99 X^2/8$. This exceeds the upper bound in (3)
when $|A C^3|\ge16$, the only other possibility in this
linear case. At $N\le5$ even (3) with $|A C^3|=8$ is
below the listed answers. We next exclude improvements
from the other cubic types.

## 4. A repeated finite root

Use the tensor discriminant
$$
 \mathcal D=(ad-bc)^2-4(ac-b^2)(bd-c^2).
$$
The usual discriminant of the homogenized cubic is
$-27\mathcal D$. If $\mathcal D=0$ and $H$ is neither linear
nor a pure power, the double root is rational and finite,
say $r=p/q$ in lowest terms with $q>0$. Apply an integral
spatial basis change with bottom row $(q,-p)$ sending this
root to infinity. The resulting denominator is linear and
its entries are integral. The transformed height $h'$ is
at most $1/(q^2 h)$, so (2) yields $y<2N/(q C)^2$.

All the proposed maxima exceed $13N/10$. Thus we need only
$q=|C|=1$, and $N\le7$ since the answer in §3 exceeds
$2N$ from eight onward. Use $U'=-1/(U-r)$, and by sign
take $C=1$. In the transformed frame write $H'=(d_0,1,0,0)$.
In the original frame
$$
 H(T)=3(T-r)^2+d_0(T-r)^3 .
$$
Its linear and constant coefficients are multiples of six.
The linear term forces $d_0 r^2$ even, and then the constant
forces $r$ even and $3\mid d_0r^3$. Thus $A=F(r)$ is even
and divisible by six if $3\nmid d_0$. By reflection we may
use $A>0$. Also (3) implies $A<2N$ for a competitor.

The height cut becomes $u'^2+h'^2\le h'$ with $U'=u'+ih'$.
In particular $|u'|\le1/2$, $h'\le1$ and $t>13N/10$.
By (2),
$$
 |d_0|\le3/2+h'\sqrt{(6N-3t)/t}
                 <3/2+\sqrt{21/13}<3.
$$
If $|d_0|=2$, (1) in the original frame gives $y\le3N/2$,
and (3) in the new one gives $y\le3N^2/8$ since $6\mid A$.
Together these exclude an improvement at every $N$.

It remains to test $d_0=-1,0,1$ and the above finite range
of $A$. The necessary condition is
$$
 k=F'_0-d_0 F'_1
  =\frac{8N^3}{A^2}-\frac{2Nd_0^2}{3}-\frac{2Ad_0^3}{27}
          -\frac{2g(t)}{A^2}\in\mathbb Z,                      \tag{6}
$$
where primes on tuples denote transformed coefficients.
For each integer in the open range $0<g(t)<4N^3$ the
[exact check](cubic_extrema.py) solves for $t$ and tests
the height cut. The numbers remaining at $N=1,\ldots,7$
are $0,0,0,5,4,4,15$, respectively, and none exceeds
the claimed maximum. At five equality is attained by
$A=6,d_0=0,k=1$, so $g(t)=482$. Take the original
$F=(6,-10,0,-1)$, $H=(0,0,1,0)$ and $r=0$. In the new
frame $F'=(1,0,10,6)$ and (2) gives the solution. The
height cut and original equations are checked exactly.

## 5. Nonzero discriminant

By the [exterior-square inequality](coupling.md#4-the-discriminant-of-the-spatial-slice)
we have $2y\sqrt{|\mathcal D|}\le M$. Since $a,b$ are even,
$4\mid\mathcal D$. Thus $y\le3N/2$, sufficient except at
one and three. There $y>13N/10$ forces
$|\mathcal D|=4$. If $d=0$ the discriminant is a multiple
of twelve. Take $d>0$ by sign and $-3d\le c<3d$ by translation
by sixes.

Here is the full finite reduction for the two exceptional
charges. By (1) the parenthesis in the norm equation is
below five. Thus $d\le2$, $h<2$. Center temporarily at
$c/d$ and write
$$
 a_*=a-3bc/d+2c^3/d^2,\qquad b_*=b-c^2/d,\quad w=u-c/d.
$$
In (1), $\tilde c=-dw$, $\tilde b=b_*+dw^2$.
The three terms
$$
 h^3d^2+3hd^2w^2+3(b_*+dw^2)^2/h
$$
are at least $h^3d^2/4-3hd b_*$ by completing the square.
Thus $b_*>-5/(3d)$, and if $b_*>0$ the last term gives
$b_*<\sqrt{10/3}$. In particular $|b_*|<2$,
$-2\le b\le20$. We have $\mathcal D=d^2a_*^2+4d b_*^3$,
so $|a_*|<9$ and $|a|\le126$ by
$a=a_*+3b_*c/d+c^3/d^2$. The residue and discriminant
checks give exactly
$$
 d=1,\qquad (a_*,b_*)\in\{(0,\pm1),(\pm2,0)\}.
$$
Subtract an integer multiple of $H$ from $F$ so $F_3=0$.
Now translate both by $c$ for calculation. The tuples become
$H=(a_*,b_*,0,1)$ and $F=(6N-3g b_*,j,g,0)$, $j$ even.
The shift need not preserve all the original congruences,
so these conditions give an upper search. The norm bound
gives $3w^2<5$. Also
$$
 |g|\le\sqrt{12}N,\qquad |j-2wg|\le\sqrt{12}N,\qquad |j|<14N.
$$
Indeed at $w$ weight coordinate $i$ by
$\sqrt{\binom3i}h^{i-3/2}$. By (1) the weighted lengths of
$\widetilde H$ and $\widetilde F-x\widetilde H$ multiply
to $M$. Their minors at $(2,3)$ and $(1,3)$ are bounded
by this product, with weights $\sqrt3 h^2,\sqrt3 h$.

### Checking each flux plane, including degenerate branches

Let $L_{ij}=F_i H_j-F_j H_i$ in the calculation frame.
Put $s=h^2$, $a_2=L_{23}$,
$b_2(w)=L_{13}-2w L_{23}$, and
$$
 P(w)=L_{01}-2L_{02}w+(L_{03}+3L_{12})w^2
                    -2L_{13}w^3+L_{23}w^4 .
$$
Then the two equations for $U$ are
$$
 P=a_2s^2,\qquad P'=2s b_2 .                                   \tag{7}
$$
To check equivalence, in the translated frame the minors
$01,02,13,23$ are $P,-P'/2,b_2,a_2$. The map
$J:(a,b,c,d)\mapsto(h^3d,-hc,b/h,-a/h^3)$ squares to
minus identity. Its exterior square fixes the plane bivector
exactly when (7) holds, by multiplying out. Thus $J$ preserves
the plane, and $\widetilde F=x\widetilde H+y J\widetilde H$
for unique real $x,y$ with $y>0$ by the charge. This proves
equivalence even when the cubics have a common zero.

If $b_2$ vanishes identically, (7) leaves $s$ free at any
solution. Otherwise at $b_2\ne0$ take the roots of
$4b_2^2 P-a_2(P')^2$, of degree at most three, using
$s=P'/(2b_2)$. If the polynomial vanishes identically,
such a positive solution varies on an open interval. At
$b_2=0$ test $P'=0$ and $s=\sqrt{P/a_2}$ separately.
This retains every isolated solution. The
[real algebraic calculation](cubic_extrema.py) checks 420
tuples at $N=1$ and 3,612 at $N=3$ and verifies the fourth
power bounds exactly.

For all $1\le N\le4$ take $l=\lfloor3N/2\rfloor$,
$$
 \begin{aligned}
 F&=(6N-30l,6l,-l,0),\qquad H=(-18,8,-3,1),\\
 u&=-3,\qquad h^4=3(2N-l)/l,\qquad x=0,\qquad y=l h .
 \end{aligned}
$$
At $u=-3$ the tuples in (1) are $(6N-3l,0,-l,0)$ and
$(0,-1,0,1)$. This proves the equations and the required
heights. The Jacobian of (7) is nonsingular in each case.
This completes the coupling proof.

## 6. Greatest spatial height and simultaneous threshold

For this optimization alone use the axiodilaton group to set
$H_3=0$, which preserves $h$. If $H_2\ne0$, then
$F_3\ne0$ is necessary for isolation by (1). Indeed if
both cubic terms vanish, (1) forces the translated constants
of both tuples to vanish. Their plane is then the span of
degrees one and two, invariant under $J$ for every positive
$h$. By (7) the solution varies with $h$ at fixed $u$, with
the central period determined by (1).
Otherwise the constant term of the norm and the $H_2$ term give
$$
 6N\ge h^3 F_3^2/y+3yh H_2^2\ge2\sqrt3 h^2 .
$$
If $H_2=0$, use (3), with $|AC|\ge2$. It follows that
$h^2\le\max(\sqrt3 N,3N^2/4)$. At one the example of §5
attains $\sqrt3$ for $h^2$. At two use
$F=(0,-2,0,1)$, $H=(-6,0,1,0)$ and $u=x=0$, $h^4=12$,
$y=h^3/6$. Equation (7) forces $u=0,h^4=12$ for this
pair, so it is isolated.

For $N\ge3$ the exact maximum is
$$
 h_{\max}^2=\frac34\,t(2N-t),\qquad g(t)=4k,
$$
where $k$ is nearest to $N^3/2$ in the grid of (4). Indeed
$g(N+D)=2N^3+3N^2D-D^3$ is increasing with odd deviation.
The chosen $k$ is within $1/2$ of $N^3/2$, so $|D|<1/6$
by testing those endpoints. Since $t(2N-t)=N^2-D^2$,
this choice maximizes $h$ on the grid. It beats both
$\sqrt3 N$ in squared height and the bound in (3) for
$|AC|\ge4$. Formula (4) realizes it.

For integer $c\ge2$ the bound on $h$ excludes charges one
and two. It requires $N\ge2c/\sqrt3$ for $N\ge3$.
Take $N=\lceil2c/\sqrt3\rceil$. If $c\ge3$ the spatial
optimizer has $t\ge4$ (at $N=4$, $t=4$), so $y=th/4\ge h$.
Also $3N^2-4c^2\ge1$, hence $h^2\ge c^2$ from the bound
on $D$. At $c=2,N=3$ use $k=19$ in (4), which gives
$h>2$ and $th>8$. This proves the threshold.

## Verification

The [SageMath checks](cubic_extrema.py) use exact real
algebraic roots, including the exceptional branches in (7).
They evaluate the small-charge witnesses also in the original
complex Kähler equations. Run with assertions enabled in a
Python environment with SageMath (tested with 10.9).

~~~sh
python3 research/f09/cubic_extrema.py
~~~

The exact searches are part of the proof at small charges.
Review by an independent reader remains open.

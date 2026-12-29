# D14 · A derivative obstruction on a smooth Calabi–Yau threefold

29 December 2026. Research draft. Independent review pending.

[Growth-sector theorem](flags.md) · [Checks from the full metric](probes.py)

The [table](flags.md) uses divisors in the leading triple. One cannot
replace these by arbitrary fixed nef divisors with the same leading
mass and limiting gradient, even on a smooth Calabi–Yau threefold in
a strict growth sector. This is a counterexample to that **extension**.
Two requirements for a counterexample to the physical proposal are
missing. The example does not realize an exact geodesic to the given
end, and the selected mass formula is not derived from the physical
spectrum to second derivative order.

## The threefold

Let $Y$ be the blowup of $\mathbb P^2\times\mathbb P^2$ at one point,
with pullback hyperplanes $A,B$ and exceptional divisor $E$. Put
$U=A+B-E$, so $-K_Y=3U$. The Segre linear system through the marked
point generates $U$. The map on the blowup resolves projection of
the Segre embedding from that point. It is semismall. Indeed every
positive-dimensional fiber outside the exceptional divisor comes
from a line through the center contained in the Segre variety. Those
lines lie in the two factor planes through the point by bidegree
and form two one-dimensional families. The exceptional divisor
itself is mapped by its complete linear system of hyperplanes, so
adds no larger fibers. Thus the only positive-dimensional fibers
are one-dimensional with images of dimension at most one.

A general $X\in|3U|$ is smooth by Bertini. It is connected, with
the same first and second cohomology as $Y$, by
[de Cataldo and Migliorini, v1, Remark 2.1.4 and Proposition 2.1.5](https://arxiv.org/pdf/math/0006187v1#page=4).
By adjunction $K_X$ is trivial, $h^{1,0}=h^{2,0}=0$ and
$h^{1,1}=3$. Thus we use the full three-dimensional divisor space.
The restricted classes $A,B,U$ are nef. For
$J=xA+yB-zE$, $0<z<\min(x,y)$, the class is ample. Indeed it is a
positive sum of the three classes inducing the blowdown and the
resolved projection, whose product map has finite fibers.
Using $A^2B^2=1$, $E^4=-1$ and vanishing mixed exceptional products
on $Y$ gives

$$
 F(J)=J^3/6=\tfrac12(3x^2 y+3xy^2-z^3).
$$

## A continuous family of coefficients

Let $x/y\to\infty$, $z/y\to a$ with $0<a<1$, and take $y\to\infty$.
The path with $a=3/4$ can even be taken in a strict integral nef
basis. Use

$$
 J=s_1 A+s_2(4A+4B-3E)+s_3 U,\qquad s_1\gg s_2\gg s_3\gg1 .
$$

The basis change is unimodular. The third generator does not occur
in the leading triple. Put $Q_T=\partial_TF$ and take the two mass
formulas $M_S(T)=(Q_T/F)^{1/2}$, $M_K(T)=u^{-1/2}Q_T^{-1/4}$.
For the three directions $B$, $T_a=A+B-aE$ and $U$,
all $Q_T\sim3x^2/2$. Their logarithmic gradient differences tend
to zero in metric norm. Indeed $d\log Q_T$ has squared norm tending
to four, and the projection onto $x\partial_x$ already accounts for
four, since this vector has squared norm tending to one and the
pairing tends to two. Thus the three string formulas have matching
limiting squared slope $1/2$, and all three KK formulas have $3/4$.

But $\det H_J=27 z(x^2+xy+y^2)$, so the
[full Laplacian identities](flags.md) give different answers.

| Direction | $\lim\Delta\log M_S$ | $\lim\Delta\log M_K$ |
|---|---:|---:|
| $B$ | $2$ | $3/2$ |
| $T_a$ | $1$ | $2$ |
| $U$ | $2-1/a$ | $3/2+1/(2a)$ |

Indeed $F/Q_T\sim y$, $F F_{TT}/Q_T^2\to0$, and
$y\partial_T\log|\det H_J|$ tends respectively to $0,1,1/a$.
At $a=3/4$ the last row gives $2/3$ and $13/6$. Neither twice
the first nor four times the second is integral. In the specified
basis $4T_a$ is precisely the active second direction at this
ratio. The rank theorem gives the middle row.

## Why this is not a geodesic counterexample

Suppose a geodesic of the classical metric had the indicated limits.
Take constant speed. The axion momenta of the cubic sector are
conserved. All entries of its axion block tend to zero by the
displayed cubic. Cauchy–Schwarz with the coordinate vectors forces
all these momenta to vanish. The separate $u$ factor does not affect
this conclusion. After splitting off the radial logarithm of the
cubic, the unit-volume shape path would be a geodesic of positive
constant speed since $x/y\to\infty$. Rescale it to unit speed.

Write the normalized point $J/F^{1/3}=t A+t^{-2}V$ with
$t=x/F^{1/3}\to\infty$. Then $V\to (2/3)(B-aE)$.
The kernel of $H_A$ is spanned by $E$, the restricted $H_V$ is
strictly negative there in the limit and $A^2 V$ has positive limit.
The [controlled geodesic calculation](geodesics.md) therefore forces
$V^2E\to0$. In fact the limiting value is $4a^2/3$, a contradiction.

## A check on species tables

The same [direct script](probes.py) checks the Planck-scale formulas
of [Aoufia et al., v1, (5.35) and Table 4](https://arxiv.org/pdf/2607.20603v1#page=68).
With $r=h^{1,1}$, the three functions $F^{-1/6}$,
$u^{-3/8}F^{-1/8}$ and $u^{-1/3}F^{-1/6}$ have logarithmic
Laplacians $r/3,(r+3)/4,(r+2)/3$ exactly. Their squared lengths
are $1/6,3/8,7/18$. For the rows labeled ten and eleven dimensions
this gives $1,1$ at $r=1$ and $5/4,4/3$ at $r=2$.
The corresponding displayed values in
[Table 6](https://arxiv.org/pdf/2607.20603v1#page=77) and
[Table 8](https://arxiv.org/pdf/2607.20603v1#page=79) are $1/2,1$
in each example. The difference concerns those functions and labels
in v1. It does not refute a principal-tower quantization condition.

~~~sh
python3 research/d14/probes.py
~~~

Use a Python environment with SymPy.

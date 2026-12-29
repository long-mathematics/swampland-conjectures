# D13 · Tests using just the square equation

29 December 2026. Research draft. Independent review pending.

[General statement](polar.md) · [Bundles](bundles.md) · [Spectrum](spectrum.md)

In this note $J_t$ is ample on the fixed smooth threefold on a tail
and $e$ may even be real. No cone covering or boundary is assumed.
The following table gives sufficient tests for the rows of the
[weight table](polar.md). A divisor in a test is a real numerical class.

| Test | Volume exponent $p$ for $B=J_t^3$ | Exponent $\rho$ for $I=H^2J_t$ |
|---|---:|---:|
| Some nef $D$ with $eD=0$ has $D^2\ne0$ | $1/2$ | $1/2$ |
| Some nef $D\ne0$ has $D^2=0$, and $e=2D P$ with $D P^2>0$ | $1$ | $1$ |
| $e$ is strictly positive on nonzero nef classes | $3/2$ | $1/2$ |

The middle test does not require $P$ nef. The first and last tests
are also necessary for their respective exponents. With a cover as
in the general statement and rational $e$ all three are necessary
and sufficient. Whenever $p$ is in this table, the only geometric
input needed for the two intersection limits in [the spectrum
argument](spectrum.md) is numerical semiampleness of the limiting
class. This includes the cases of the [bundle theorem](bundles.md)
with this additional hypothesis.

## Puiseux expansions without a polyhedral cone

On the ample cone the square map has nonsingular derivative by the
Hodge index theorem and is injective by the mixed intersection
inequality. Thus $J_t$ is continuous on a tail. The system of
polynomial equations $J^2=H^2+t e$ together with nonvanishing of
the determinant of the derivative has finite fibers over $t$,
since the solutions are isolated and semialgebraic. Cell decomposition
expresses it on a tail as finitely many disjoint continuous graphs.
Our continuous choice is one such graph, even if the ample cone
is not semialgebraic. In particular the coordinates admit Puiseux
expansions there.

Since $H^2$ controls the norm on the nef cone, for fixed positive
constants we have

$$
 c\sqrt t\le I\le B\le C t^{3/2}.
$$

The first bound follows from $J_t^2=H^2+t e$, the second from
$eJ_t\ge0$ and the last from $J_t^2H\ge B^{2/3}(H^3)^{1/3}$.
Write $B\sim B_0t^p$ and $I\sim I_0t^\rho$. Differentiating the
square equation gives

$$
 B'=\tfrac32 eJ_t,\qquad I/B=1-\tfrac23 t B'/B\to 1-2p/3 .
$$

In particular $\rho=p$ if $p<3/2$. The limit
$L=\lim t^{-\rho}J_t$ is nef and nonzero by the norm bound and
the Puiseux expansions.

## Face tests

If a nonzero nef $D$ annihilates $e$, normalize $D+t^{-1}H$ to
pair to one with $H^2+t e$. The normalizing factor tends to a
positive constant. Its normalized cube is at most $B^{-2}$ by the
mixed intersection inequality and is bounded below by a constant
times $t^{-2}$. If $D^2\ne0$ the lower bound improves to order
$t^{-1}$ since $D^2H>0$. Thus $p\le1$, respectively $p=1/2$.
Conversely $p=1/2$ gives $L^2=e$ and $eL=L^3=0$.

For the middle test, the form $(U,V)\mapsto D U V$ has at most
one positive direction, by approximating $D$ by ample classes.
Since $D J_t^2=D H^2>0$, we obtain

$$
 (eJ_t)^2=4(D P J_t)^2\ \ge\ 4(DP^2)(DH^2)>0 .
$$

Nonnegativity selects the positive sign. Thus $B\ge t eJ_t$
has at least linear growth. Under the cone covering, the expansion
$\beta_t=L_t+t^{-1}P_t$ in the middle case has $L_t^2=0$ since
all products of two zero-slope factors vanish. Multiplying out
$t^{-1}J_t^2$ gives precisely $e=2L P_\infty$, and the leading
volume coefficient gives $L P_\infty^2>0$.

When the last test holds, $eJ_t$ bounds the norm of $J_t$ below
up to a positive constant. Thus $B\ge c t I$, so $p=3/2$ and
$\rho=1/2$. The converse follows from the upper bound associated
to an annihilator.

This leaves **only** $1/2<p<1$ as possible exceptions to the
table. Then the annihilated nef face is a single ray with square
zero. Indeed two independent such classes would have sum of nonzero
square by Hodge index with $H$. The example in [the bundle note](bundles.md)
has $p=3/4$.

## Two intersection limits from one derivative

Let $\beta_t=t^{-\rho}J_t$, $V_t=\beta_t^3$. In each of the first
two rows $eL=0$ and

$$
 \frac{3 L\beta_t^2}{V_t}
 =\frac{3t^\rho H^2 L}{B}\longrightarrow 3-2p .
$$

This is $d=2$ or $1$, the numerical dimension of $L$ since
$L^2=e$ in the first row and $L^2=0$ in the second.
For $d=1$ the same identity gives the other ratio.
For $d=2$ use

$$
 \frac{3L^2\beta_t}{V_t}
 =\frac{3t eJ_t}{B}\longrightarrow1.
$$

In the third row $L$ is big and both limits follow from
$\beta_t\to L$. In particular if $L$ is the pullback of an ample
class in a fibration with connected fibers, then the identity
$L^d\beta_t^{3-d}=A^d v_t$ gives exactly (1) of the spectrum
argument. No bound on the speed of convergence of the individual
coordinates beyond the Puiseux expansion is required.

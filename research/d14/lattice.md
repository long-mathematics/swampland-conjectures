# D14 · From constituent projections to Laplacian quantization

29 December 2026. Research draft, independent audit pending.

[Frame calculation](../d13/README.md) · [Arithmetic check](lattice.py) ·
[Separate cubic argument](flags.md)

This is a second sufficient condition for
[Aoufia et al., v1, Proposition 4](https://arxiv.org/pdf/2607.20603v1#page=8).
It requires more projection identities than were used for the
[D13 leading weight](../d13/README.md). It needs no classification
of the instantons on the dual side.

## Trace identity

Take a Kähler metric in real coordinates $(s_i,\theta_i)$ with
identical saxion and axion blocks $g=-f''/2$ and no cross block.
The potential is $-f(s)$. A product with an independent spectator
metric is harmless. Let $M$ be a positive $C^2$ mass depending only
on the displayed saxions, with $Y=-\nabla\log M$. Suppose $f_i>0$
and put $T_i=2\partial_{s_i}/f_i$. For a $k$-dimensional KK step
put $h=k$, and for an oscillator put $h=2$.

Assume that on a connected open patch, for **every** displayed
coordinate, $a_i=h T_i\cdot Y$ is integral. Then

$$
 h\Delta\log M=\sum_i a_i .
$$

In fact $a_i$ is continuous and therefore constant. The equation
$\partial_i\log M=-a_i f_i/(2h)$ gives
$\partial_i\partial_j\log M=a_i g_{ij}/h$.
The axion directions make the full Laplacian on these functions
the contraction of the ordinary Hessian against $g^{-1}$. Taking
the trace gives the result. No rationality or homogeneity of $f$
is needed for this step.

If $a_i\ge0$ the quantization follows immediately. For the sign
one can alternatively impose the following frame conditions.

## A sign theorem

Use the homogeneous rational $P=\exp f$ and the frame hypotheses of
[D13](../d13/README.md), through degree seven. Use **all** the
displayed saxions as flowing coordinates, and take $Y$ with positive
coefficient in the decomposition of $U$ in that argument. Assume
every active mark satisfies the sector projection hypothesis.
Then each $a_i$ for $Y$ is nonnegative. In particular the log
Laplacian is a nonnegative multiple of $1/h$ and

$$
 \Delta M/M=\sum_i a_i/h+\|Y\|^2 .
$$

Here the length is the fixed frame length, so the last expression
is constant wherever that length applies.

To see the sign, group the coordinates in blocks $I$ of common
$a_I$. The identity $(a_i-a_j)f_{ij}=0$ implies

$$
 n_I=\sum_{i\in I}s_i f_i
$$

is constant by the Euler identity and its derivatives. It is a
positive integer. Indeed scaling just those coordinates by $t$
multiplies the rational function $P$ by $t^{n_I}$ locally, so
$n_I$ is its integral logarithmic order in $t$. The $n_I$ sum to
the degree $n$. From the D13 calculation, with $w=U\cdot Y$,

$$
 \sum n_I a_I=h w,\qquad \sum n_I a_I^2\le B,\qquad
 B=2h^2\|Y\|^2=
 \begin{cases}k(k+2)&\text{KK},\\4&\text{oscillator}.\end{cases}
$$

A negative block would leave total degree at most $n-1$ and
squared sum at most $B-1$ for the other blocks, with signed
sum at least $hw+1$. Cauchy–Schwarz would imply

$$
 (hw+1)^2\le (n-1)(B-1).
$$

This fails for every entry of the
[finite frame table](../d13/README.md). The smallest gap over all
165 positive-coefficient marks in the 51 splittings is three.
Run the following with the standard library.

~~~sh
python3 research/d14/lattice.py
~~~

The degree weights in the sign proof and the number of coordinates
in the trace are different quantities. An estimate purely along
the flow loses the latter. If additional scalar directions are
coupled, or if integrality holds only at a single point, the trace
calculation does not apply. For an asymptotic version one must
bound the errors in the log-mass Laplacian and squared gradient
in the actual metric. The [blowup example](probes.md) illustrates
why a vanishing error in log gradient is insufficient.

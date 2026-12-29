# D14 · Cubic growth sectors in four dimensions

29 December 2026. Research draft. Independent review pending.

[Rank and inverse proofs](ranks.md) · [Exact checks](flags.py) ·
[Five-dimensional result](README.md) · [Blowup obstruction](probes.md) ·
[Projection criterion](lattice.md)

## What the theorem decides

[Aoufia et al., v1, Propositions 3–4 and §5](https://arxiv.org/pdf/2607.20603v1)
ask about the moduli-space Laplacian of principal tower masses.
On p. 73 they single out two nonconstant expressions in a sector of
type $x^2 y$ and on p. 74 leave the sector $xyz$ for future work.
We compute the coefficients in both sectors for the classical mass
functions specified below. We also cover $x^3$ and $xy^2$. The
calculation retains **all transverse saxions and their axions**.

The coefficients are quantized for these functions at the principal
string and KK lengths. This is a statement on the full classical
Kähler and dilaton metric used in §5 of the source. It does not
identify the actual towers of a dual theory, give its instanton
spectrum, or control quantum corrections. The moduli-space Laplacian
here differs from the [internal Laplacian](../d13/spectrum.md) that
determines scalar KK levels.

## Input

On a smooth projective threefold take
$F(X)=X^3/6$ with $X$ an ample real divisor class and $r$ the dimension
of the numerical divisor space. All products inside $F$ and its
derivatives are intersections. Work on

$$
 X=\sum_{i=1}^m s_i D_i,\qquad s_i>0,\qquad
 s_{i+1}/s_i\to0.
$$

The $D_i$ are fixed nonzero nef classes with ample sum. They need not
be a basis. All differentiations are in the original **full** space,
even when there are fewer than $r$ scales. We allow any relative
rates subject to the displayed strict inequalities. Directions with
fixed relative ratios can be grouped into a single $D_i$.

Set $A_j=D_1+\dots+D_j$. Its numerical dimension $\nu_j$ is the
largest $a$ with $A_j^a$ nonzero. Write $H_U=F''(U)$, the bilinear
form $(B,C)\mapsto U B C$. Form the two lists of increments

$$
 \mu_j=\operatorname{rank} H_{A_j}-{\bf1}_{\nu_j=1},\quad
 d_i=\nu_i-\nu_{i-1},\qquad b_i=\mu_i-\mu_{i-1},\qquad
 \nu_0=\mu_0=0 .
$$

These are nonnegative integers summing to three and $r$ respectively.
The leading triple has $d_i$ copies of $D_i$. For an active index
$i$ (meaning $d_i>0$), let $B,C$ be the two factors left after
deleting a single copy of $D_i$ from this triple. Write

$$
 Q_i=\partial_{D_i}F=\tfrac12 D_i X^2,\qquad
 L_i=\partial_B\partial_C F=B C X.
$$

The positive universal saxion is $u$. Use the metric for
$K=-\log u-\log F$ with equal axion and saxion blocks
$g=\operatorname{Hess}(K)/2$. Use $\Delta=\operatorname{div}\nabla$.

## Formula for any product

For a mass $M=u^{a_0} F^a\prod Q_i^{p_i}L_i^{q_i}$ with real
exponents and the products and sums over active indices, put
$z_i=d_i(a+\sum p_j)-p_i+q_i$. Then

$$
 \begin{aligned}
 N=\lim |d\log M|^2 &= 2a_0^2+\sum_i 2z_i^2/d_i,\\
 c=\lim\Delta\log M &= -2a_0-2ra-
       2\sum_i\frac{(1+b_i)p_i+q_i}{d_i},\\
 \lim\frac{\Delta M}{M}&=N+c .
 \end{aligned}
$$

A fixed overall normalization of the mass is immaterial. The second
line generally cannot be recovered from the first line and the
leading monomial of $M$.

### Tower table

These are the functions in [§5.2, (5.26)–(5.33)](https://arxiv.org/pdf/2607.20603v1#page=65)
with the cycles constructed from the leading triple. Put $d=d_i$,
$b=b_i$. For an oscillator require $N=1/2$. For KK decompactification
by $k$ real dimensions require $N=1/2+1/k$. The last column gives
the compatible labels based on length alone.

| Mass | $N$ | $c$ | Label |
|---|---:|---:|---|
| $u^{-1/2}$ | $1/2$ | $1$ | string |
| $(Q_i/F)^{1/2}$ | $1/(2d)$ | $r-(1+b)/d$ | string for $d=1$ |
| $(u L_i)^{-1/2}$ | $1/2+1/(2d)$ | $1+1/d$ | $k=2d$ |
| $u^{-1/2}Q_i^{-1/4}$ | $1/2+(1+1/d)/8$ | $1+(1+b)/(2d)$ | $k=4$ for $d=1$, $k=6$ for $d=3$ |
| $u^{-1/2}F^{-1/6}$ | $2/3$ | $1+r/3$ | $k=6$ |
| $F^{-1/2}$ | $3/2$ | $r$ | $k=1$ |
| $L_i F^{-1/2}$ | $2/d-1/2$ | $r-2/d$ | $k=1$ for $d=1$, string length for $d=2$ |
| $(L_i/F)^{1/2}$ | $1/2+1/(2d)$ | $r-1/d$ | $k=2d$ |

For each compatible label, $2c$ for a string and $kc$ for a KK mode
are nonnegative integers. The only sign needing care is $r-1-b$
when $d=1$. If $i$ is first, $D_1^2=0$ implies
$b=\operatorname{rank}H_{D_1}-1\le r-2$. If $i$ is later and the
preceding dimension is two, $\mu_{i-1}\ge2$. If it is one, a jump
from one to two requires a rank at least two in the preceding form.
Indeed the next class is null with nonzero pairing against an ample
class for that form. Thus $\mu_{i-1}\ge1$. The remaining potential
sign $r-2$ at $d=1$ is nonnegative since $r=1$ forces sole jump three.

For a bound scale $\prod M_j^{k_j/k}$, $k=\sum k_j$, add the
coefficients with these weights. In particular $kc$ is again a
nonnegative integer for KK constituents with the stated quantization.
For this operation to describe a single $k$-dimensional principal
tower one must still test the Gram data and the physical identification.

## Derivation

The full Kähler Laplacian on an axion-independent function is the
inverse saxion block contracted with the ordinary Hessian. This is
[(5.19) in the source](https://arxiv.org/pdf/2607.20603v1#page=64),
or follows by the divergence-free cofactor identity for Hessians.
The inverse in the cubic variables is
$XX^T-2F H_X^{-1}$. The universal factor gives
$|d\log u|^2=2$, $\Delta\log u=-2$. Direct contraction gives

$$
 \begin{aligned}
 \Delta\log F&=-2r,\\
 |d\log Q_i|^2&=4-2F F_{ii}/Q_i^2,\\
 \Delta\log Q_i&=2-\frac{2F}{Q_i}\partial_{D_i}\log|\det H_X|
                        -|d\log Q_i|^2,\\
 \Delta\log L_i&=-|d\log L_i|^2 .
 \end{aligned}
$$

Here $F_{ii}=D_i^2X$. For the middle lines use $dQ_i=H_X D_i$
and $Q_i''=H_{D_i}$. The [rank calculation](ranks.md) gives

$$
 F\sim c_F\prod s_i^{d_i},\quad
 |\det H_X|\sim c_H\prod s_i^{b_i},\quad
 |d\log L_i|^2\longrightarrow 2/d_i,\qquad c_F,c_H>0.
$$

In the first two formulas each omitted monomial is smaller by a
product of adjacent ratios with nonnegative powers, at least one
strictly positive. Thus logarithmic differentiations $s_i\partial_i$
to any fixed order preserve the vanishing of the relative errors.
In particular $F F_{ii}/Q_i^2\to(d_i-1)/d_i$ and
$(F/Q_i)\partial_{D_i}\log|\det H_X|\to b_i/d_i$.
This proves the Laplacian formula.

For the norm formula the vectors $s_iD_i$ for active indices have
limiting Gram matrix $\operatorname{diag}(d_i/2)$. Pairing them
with the logarithmic differentials of $F,Q_j,L_j$ gives respectively
$d_i,d_i-\delta_{ij},\delta_{ij}$ in the limit. For each differential
the projection onto these vectors already accounts for the entire
limiting squared norm, respectively $6,2+2/d_j,2/d_j$. Thus the
residual norms tend to zero. Linear combinations give the first line.

## A repeated factor and a singleton

Suppose the leading monomial is $x^2 y$ in either order of growth.
Write $b_y$ for the increment of the singleton. The two functions
discussed after [(5.72) on p. 73](https://arxiv.org/pdf/2607.20603v1#page=74)
give

$$
 c_{(\mathrm{M\ interval}+\mathrm{M2})}=r-1,\qquad
 c_{\mathrm{divisor\ KK}}=(3+b_y)/2.
$$

The associated NS5 coefficient is $r-1-b_y$. The three coefficients
agree simultaneously with the projections of (5.72) **exactly when**
$b_y=r-2$. For example, for $x\gg y$ with no intervening or later
directions, $b_y=r-\operatorname{rank}H_{D_x}$. If $D_x$ comes from
an ample divisor on a surface base and the pullbacks from that base
have codimension one in the threefold divisor space, that rank is two.
The form vanishes on the pullback subspace paired with itself,
so has rank at most two, and $D_x^2\ne0$ forces rank at least two.
In the reverse order $y\gg x$, the criterion is
$\operatorname{rank}H_{D_y}=r-1$. These are checks on the application
of that particular instanton count. Quantization alone needs no such
rank assumptions.

For the hypersurface of multidegree $(2,2,3)$ in (5.90) use
$F=3xyz+(x+y)z^2$, $y\gg z\gg x$. The increments in this order
are $(1,2,0)$ for both lists. We get the tower coefficients
$1,2,2,2,1,3$ for F1, curve KK, divisor KK, full KK, NS5 and
interval, reproducing Table 9.

## Three distinct variables and the need for transverse data

If $F$ has leading monomial $xyz$ then each active $d_i=1$.
The three NS5 coefficients are $r-1-b_i$ and the three divisor
KK coefficients are $(3+b_i)/2$. The curve KK coefficients all
equal two. This gives the classical numbers without assuming a
description of the putative Type IIA dual of [§5.4](https://arxiv.org/pdf/2607.20603v1#page=75).

For a smooth tetraquadric hypersurface in $(\mathbb P^1)^4$, weak
Lefschetz and the ambient product give $r=4$ and, up to constant,
$F=xyz+xyw+xzw+yzw$. In the order $x\gg y\gg z\gg w$ the lists
are $(1,1,1,0)$ and $(2,1,1,0)$. The NS5 coefficients are $1,2,2$,
the divisor KK coefficients $5/2,2,2$. Compare the full KK formula
$M_X=u^{-1/2}F^{-1/6}$ to the geometric mean $M_G$ of the three
curve KK formulas. Their ratio tends to a positive constant and
$|d\log(M_X/M_G)|\to0$. Yet

$$
 \Delta\log M_X\to7/3,\qquad \Delta\log M_G\to2 .
$$

Both coefficients individually satisfy the six-dimensional step
rule. Replacing one mass by the other in a Laplacian computation
requires stronger control than the leading rate and limiting
gradient. No assertion is made that these two different classical
functions both describe the same physical tower to second order.

In fact a [smooth Calabi–Yau example](probes.md) gives continuously
varying and even nonquantized limits if the divisor in a mass formula
can be replaced by another nef divisor with the same leading scaling
and limiting gradient. The example fails the geodesic requirement.

## Reproduction

Run the following with SageMath, tested with 10.9.

~~~sh
sage -python research/d14/flags.py
~~~

The script constructs the full inverse metric independently using
the adjugate of the logarithmic Hessian. It tests 1,449 functions
across 223 orderings, including 177 with three distinct leading
factors. The arithmetic is exact. It compares **all** polynomial
terms with the predicted leading exponents under the prefix order.

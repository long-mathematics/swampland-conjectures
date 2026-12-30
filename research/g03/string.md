# G03 · The weak string calculation at all radii

30 December 2026 · Research draft awaiting independent review

[Fixed-shape argument](README.md) · [Tower cutoff](towers.md)

This is a second route to the logarithmic obstruction. It only
needs weak coupling at **fixed** string radius. A calculation for
the entire perturbative closed-string spectrum also gives the exact
leading coefficient and the finite area lost near gauge enhancement
in that model.

## 1. Coordinates

Use the asymmetric orbifold of type IIA (AOA) with left spacetime
fermion parity around the circle. Put $\alpha'=1$, denote the
radius by $r$, and write $g$ for the ten-dimensional string
coupling. The self-dual radius is $r_0=1/\sqrt2$ in
[Hellerman, §2.1](https://arxiv.org/pdf/hep-th/0512045v3#page=6).
Work with

$$
 X=\log(r/r_0)\ge0,\qquad Y=\log(g/\sqrt r).
$$

Under the dictionary of [Aharony, Komargodski and Patir,
(2.7)–(2.8) and Appendix C](https://arxiv.org/pdf/hep-th/0702195v3#page=10),
$\log r=x+y/2$ and $\log g=3y/2$ up to additive constants.
Consequently $Y=5y/4-x/2$ up to a constant and (2) of the
[fixed-shape note](README.md) becomes

$$
 d\ell^2=dX^2+\frac47 dY^2,\qquad d\mu=\frac2{\sqrt7}\,dX\,dY.
$$

Here the quotient keeps just $X\ge0$ and the dilaton coordinate
$Y$ is invariant under the reflection. Direct reduction gives
$M_9^7\propto r/g^2$ in string units. Hence the string unit of mass
in nine-dimensional Planck units is a constant times $e^{2Y/7}$.

## 2. Minimum over the free closed-string spectrum

At $X>0$, the smallest positive mass in string units is

$$
 \min\left(\frac1{2r},\,r-\frac1{2r}\right).
 \tag{1}
$$

Indeed use the sectors A–H of [Hellerman, pp. 5–8](https://arxiv.org/pdf/hep-th/0512045v3#page=6).
Denote the circle momentum by $n$ (in units of $1/r$) and winding
by $w$. In A–F the ground mass for allowed labels is
$|n|/r+|w|r$. The first nonzero momentum has $|n|=1/2$ and occurs
at $w=0$ in C and D. Any nonzero winding in these sectors costs
at least $r\ge1/(2r)$. For $n=w=0$ the first positive excitation
costs at least two. Oscillators add nonnegative multiples of four
to the ground mass squared.

In G and H, $n$ is half-integral and $w$ odd. For $nw>0$ the
ground mass is at least $r+1/(2r)$. For $nw\le-1/2$ the ground
mass squared is

$$
 \left(|n|/r+|w|r\right)^2-2
 \ge\left(r+1/(2r)\right)^2-2
 =\left(r-1/(2r)\right)^2 .
$$

Equality occurs for $|n|=1/2$, $|w|=1$ with opposite signs.
This addresses cancellations even for arbitrarily high charges.
The wall at $X=0$ has zero area. Its enhanced vectors must be
retained there, but their effect just off the wall is included.

## 3. Conditional test for the full theory

Let $m$ again denote the full positive gap in nine-dimensional
Planck units. Suppose, for example, at almost every fixed $r\ge1$,

$$
 \limsup_{g\to0}\frac{\log(1/m)}{\log(1/g)}\le p<\infty
$$

with a common positive $p$. The perturbative spectrum has rate
$2/7$ by (1). The hypothesis permits a larger exponent for other
states. Let $L=|\log\Lambda|$ and $-\log g=Lt$.
The measure becomes $(2/\sqrt7)L\,dX\,dt$. As in the [first
proof](README.md), every fixed $0<t<\eta/p$ and almost every
such $X$ eventually have $m\ge\Lambda^\eta$. Fatou gives
$\liminf V/L=+\infty$ by the infinite length of the $X$ range.
Only the limit at each fixed worldsheet radius is used.
The rate may also vary with $X$ if its positive reciprocal has
divergent integral. No claim about all nonperturbative states is
being inferred from the genus-zero mass formula.

## 4. Area for the perturbative gap

For the **free spectrum** define $T$ by requiring gap at least
$e^{-T}$ in Planck units. For instance $T=\eta L$ gives a
parametrically large separation from the regulator. Put

$$
 P=X-2Y/7,\qquad
 d(X)=\max(0,-\log(e^{2X}-1)).
$$

By (1) minus the log gap equals $P+c_P+d(X)$, with $c_P$ a
normalization constant. Cut the theory off at a fixed small
coupling $g\le g_*$, equivalently $Y\le Y_* -X/2$.
Writing $H=7(T-c_P)/2+Y_*$, its mass-separated area is

$$
 \frac2{\sqrt7}\int_0^\infty
   [H-4X-\tfrac72d(X)]_+\,dX
 =\frac{H^2}{4\sqrt7}-\frac{\sqrt7\,\pi^2}{24}
   +O(e^{-2H/7}).
$$

Indeed without the enhancement correction this is triangle area.
The integral of $d$ is supported up to $(\log2)/2$ and is
$\tfrac12\int_0^1(-\log u)/(1+u)\,du=\pi^2/24$ by the alternating
sum for $\zeta(2)$. Near zero $d(X)=-\log(2X)+O(X)$. Truncation
changes this correction only where $X=O(e^{-2H/7})$, and the
integral of the positive excess there is $O(e^{-2H/7})$ by
integrating the logarithm. In particular the leading coefficient
in $T$ is $7\sqrt7/16$. The calculation is for a specified
spectrum over the weak half-strip. The fixed-radius conditional
argument needs no claim of uniform tree-level accuracy over this
growing integration region.

# G03 · A fixed-shape test of the original mass regulator

30 December 2026 · Conditional counterexample, awaiting independent review

[Weak string calculation](string.md) · [Tower cutoff](towers.md) ·
[Checks](checks.md) · [G04 metric balls](../g04/leading.md)

[Vafa, hep-th/0509212v2, §2, pp. 2–3](https://arxiv.org/pdf/hep-th/0509212v2#page=3)
allows at most one power of $|\log\Lambda|$ in the volume of
the region where **all** integrated-out massive excitations have
masses much larger than $\Lambda$. This rate is a stronger demand
on a flat two-parameter example than the later Euclidean
[metric-ball proposal, (4.2)](https://arxiv.org/pdf/2412.03640v3#page=36).
Here is a conditional obstruction to the former. No implication
from a large ball to a large regulated region is assumed.

**Claim.** Consider the standard nine-dimensional Klein bottle
component described below, in nine-dimensional Planck units. If
the positive particle gap at fixed shape remains bounded below by
a shape-dependent positive multiple of the inverse size in
eleven-dimensional units as the size tends to infinity, then

$$
 \lim_{\Lambda\downarrow0}
 \frac{\operatorname{Vol}(B^\Lambda)}{|\log\Lambda|}=+\infty .
 \tag{1}
$$

It is enough that this holds for shapes in a subset of infinite
logarithmic measure. In fact a much weaker spectral condition works.
There is no uniformity requirement in shape. This would refute the
original logarithmic ceiling even if one lacks a full quadratic
asymptotic. The physical input about *all* particles is explicit
below. We verify it for the supergravity spectrum. It has not been
deduced here for the exact theory.

We read the ceiling as one logarithm for the full massless scalar
space. Vafa's footnote 4 also discusses a one-dimensional radius.
A bound allowing a separate log factor per scalar would be a
different assertion. The nine-dimensional Einstein scale is fixed
throughout and every geometry integrated over has finite radii.
No point at infinite size or with vanishing Newton constant is
included.

## 1. The domain and measure

[Aharony, Komargodski and Patir, §2.2 and Figure 2](https://arxiv.org/pdf/hep-th/0702195v3#page=10)
describe the component, with no continuous Wilson lines.
[Delgado et al., (3.26) and (4.31)](https://arxiv.org/pdf/2412.03640v3#page=34)
and [Gendler, van de Heisteeg and Wu, §2.2](https://arxiv.org/pdf/2612.13855v1#page=5)
already identify its flat two-dimensional geometry and quadratic
ball growth. The distinction here is the mass regulator.

Use dimensionless radii $R_9,R_{10}$ in eleven-dimensional Planck
units. Start with periods $4\pi R_9,2\pi R_{10}$ and quotient by
the free glide $(u,v)\mapsto(u+2\pi R_9,-v)$ with the prescribed
parity on the three-form and lift on fermions. Put

$$
 x=\log R_9=s+a,\qquad y=\log R_{10}=s-a.
$$

Thus $s$ changes the overall size and $a$ measures half the log
aspect ratio. The physical quotient has a self-duality reflection.
Using the string radius convention of [the weak limit](string.md),
its wall is $x+y/2=\text{constant}$. We only use the side with
both $x,y$ large. Every fixed real $a$ eventually lies there as
$s$ increases. This is the full two-scalar space of this component,
so no positive-codimension restriction is being given ambient
measure. Discrete actions trivial on the radii cannot compactify
the shape direction.

In the normalization $(M_9^7/2)\int\sqrt{-g}(R-G_{ij}\partial\phi^i
\partial\phi^j)$ the reduction of the Einstein term gives

$$
 d\ell^2=dx^2+dy^2+\frac{(dx+dy)^2}{7}
 =\frac{18}7 ds^2+2da^2,\qquad d\mu=\frac6{\sqrt7}\,ds\,da.
 \tag{2}
$$

Indeed the diagonal internal metric has entries $e^{2x},e^{2y}$.
Before rescaling, the scalar terms after integration by parts
are $(\partial(x+y))^2-(\partial x)^2-(\partial y)^2$ with the
volume factor $e^{x+y}$. Einstein rescaling contributes
$-8(\partial(x+y))^2/7$. The glide divides the overall action by
two without changing the dimensionless metric. For (1) it suffices
that the true volume density has positive constant lower limit
at each fixed $a$, with the same lower bound on that limit.
All overall constant choices of Planck units are harmless.

## 2. The spectral assumption

Let $m(s,a)$ be the infimum of the positive masses of the
integrated-out excitations in units of $M_9$. Use the massless
effective theory at generic points. Multi-particle scattering
continua formed just from fields already retained are not extra
fields integrated out. We suppose the gap and volume density are
measurable. For any fixed $0<\eta<1$ we use just the subregion

$$
 m(s,a)\ge\Lambda^\eta .
$$

Every point in this family obeys the mass separation by a factor
at least $\Lambda^{-(1-\eta)}\to\infty$. This also suffices for
any fixed large multiplicative separation. No convention on
threshold equality affects the argument.

Since $M_9^7$ is proportional to $M_{11}^7 R_9 R_{10}$, the
fixed-shape hypothesis of the claim gives

$$
 \liminf_{s\to\infty} e^{9s/7}m(s,a)>0. \tag{3}
$$

Here is the calculation in linearized eleven-dimensional
supergravity. Each squared mass in eleven-dimensional units is

$$
 \frac{n^2}{4 R_9^2}+\frac{k^2}{R_{10}^2},
 \qquad n,k\in\mathbb Z ,
$$

subject to the glide projection. Translations on the double cover
are periodic for the supersymmetric lift. A transverse graviton
with a cosine in $v$ realizes the first $k$ level at $n=0$.
A transverse external three-form polarization, odd under the
intrinsic parity, allows odd $n$ at $k=0$. Thus the positive gap
is exactly $e^{-s}\min(e^{-a}/2,e^a)$ there. This establishes
(3) in the reduced supergravity calculation.

A sufficient interpretation of the extra physical input is
convergence of the **ungraded low-energy single-particle counts**
in inverse-size units on each fixed smooth shape. For precision,
include the massless polarizations and rescale masses by
$e^s/M_{11}$ before counting. Suppose the generic massless
multiplicity is unchanged and these positive counting measures
converge against continuous compactly supported tests on
$[0,\infty)$ to the projected supergravity measure. Choose a
nonnegative test equal to one near zero, supported strictly below
the first positive supergravity mass. An additional positive level
approaching zero along any sequence would give an excess at least
one. This proves (3). Even the upper bound on this single test
per shape suffices. Convergence only away from zero, a signed index
or matching a tower of existing states does not imply (3). We do
not assume that a proof of the necessary spectral convergence
follows just from knowing the two-derivative action.

## 3. Proof by integration along fixed shapes

In fact suppose on a measurable shape set $E$ that

$$
 p(a)=\limsup_{s\to\infty}\frac{\log(1/m(s,a))}{s}
 \quad\hbox{satisfies}\quad
 \int_E \frac{da}{\max(1,p(a))}=\infty . \tag{4}
$$

Assume the envelope is measurable, or use any measurable upper
bound in place of $p$. Condition (3) gives $p\le 9/7$. Write
$L=|\log\Lambda|$. In the mass-separated volume integral change
variables $s=L t$ for $t>0$, setting the integrand to zero outside
the chosen large-radius corner. At each fixed $a$ and

$$
 0<t<\frac{\eta}{\max(1,p(a))}
$$

the point is eventually inside that corner with
$m(Lt,a)>e^{-\eta L}$. Fatou's lemma for any sequence $L\to\infty$
gives

$$
 \liminf_{L\to\infty}\frac{\operatorname{Vol}(B^{e^{-L}})}{L}
 \ \ge\ \frac{6\eta}{\sqrt7}\int_E
       \frac{da}{\max(1,p(a))}.
$$

This proves (1). In the basic case take shapes first in $[-A,A]$.
The lower bound is at least $12\eta A\sqrt7/9$ for every fixed $A$.
There is no exchange of the large-size and large-aspect limits.
Only after taking the lower limit does one send $A$ to infinity.

## 4. What would be needed to preserve the ceiling?

There is a version allowing interruptions of (3). In (2)
fix $s_0(a)=c+|a|$ with $c$ large, and choose $p_0>9/7$.
For a shape let

$$
 f(a)=\liminf_{T\to\infty}
 \frac1T\int_{s_0(a)}^{\max(s_0(a),T)}
 {\bf1}_{m(s,a)\ge e^{-p_0s}}\,ds .
$$

Taking $L=p_0T/\eta$ shows that a logarithmic ceiling
$\limsup V/L\le C$ would require

$$
 \int_{\mathbb R} f(a)\,da \le
 \frac{C p_0\sqrt7}{6\eta}.
$$

Indeed the indicated positive fraction of each size interval
passes the cutoff, and Fatou applies in $a$. Thus a few isolated
anomalously light states at exceptional shapes or exceptional sizes
cannot restore this ceiling. For each $\delta>0$ the shapes with
$f(a)>\delta$ would have to have finite measure. One should
investigate whether any mechanism could produce additional
sub-Kaluza–Klein masses this extensively.

## What is and is not resolved

* The projected free supergravity model violates the logarithmic
  ceiling already in its large-radius corner. The corresponding
  statement for the weakly coupled closed-string spectrum follows
  [independently](string.md).
* Either fixed-ray lower bound on the **full** gap suffices for a
  counterexample to the physical claim. They are alternatives.
  The surface-area calculation for [two tower scales](towers.md)
  uses stronger information if applied to the full spectrum.
* The fixed-shape argument leaves open the growth rate beyond
  superlogarithmic. It is consistent with Euclidean metric-ball
  growth. No rigorous independent audit of the physical input is
  claimed.

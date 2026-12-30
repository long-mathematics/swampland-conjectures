# G03 · A tower cutoff with a sliding Kaluza–Klein mass

30 December 2026 · Research draft awaiting independent review

[Physical gap hypothesis](README.md) · [Free spectrum](string.md)

Here we evaluate a more detailed model motivated by
[Etheredge et al., (3.13), (3.22) and the AOA discussion on
p. 32](https://arxiv.org/pdf/2306.16440v1#page=29).
Attribution matters. The gradients and asymptotic tower description
are inputs from that paper. A mass formula for every excitation
in every duality frame would be substantially stronger. The
following calculation does not ascribe such a result to them.

## 1. Three scales

Use the half-plane coordinates $(X,Y)$ of [the string calculation](string.md)
with measure $2\,dX\,dY/\sqrt7$. The two canonical fields are
$(X,2Y/\sqrt7)$, with $X$ increasing away from the duality wall
and the second field increasing towards strong coupling. In these
orientations the momentum slope is $(1,-1/\sqrt7)$ and the Type I′
slope of (3.22) is

$$
 \left(\frac12-\frac{2}{1+3 e^{2X}},\frac5{2\sqrt7}\right).
$$

Use the following model for the **negative logarithms** of the
masses, putting the first momentum and its enhancement partner
together as in the free spectrum:

$$
 \begin{aligned}
 P_* &= X-2Y/7+c_P+d(X),\\
 Q_* &= X/2+5Y/7+c_Q+h(X),\\
 d(X)&=\max(0,-\log(e^{2X}-1)),\\
 h(X)&=\log(1+e^{-2X}/3).
 \end{aligned}
$$

In particular $h'(X)=-2/(1+3e^{2X})$. The constants absorb the
choice of tower spacing, mass normalization and origin.
Taking this gradient profile as an exact interpolation is a
model choice, especially away from the region where the interval
description applies. Its bounded displacement from a linear
profile is sufficient for the leading area. Notice also that
$X-2Y/7$ and $X/2+5Y/7$ reduce to $(8x+y)/7$ and $(x+8y)/7$ up
to constants. These are precisely the slopes of the projected
momentum masses on the large Klein bottle.

## 2. The area

Require both negative log masses to be at most $T$. Put

$$
 H=\frac{49}{10}T-\frac72c_P-\frac75 c_Q,\qquad S=\frac{21}{5}.
$$

The volume with this cutoff is exactly

$$
 \frac2{\sqrt7}\int_0^\infty
 \left[H-SX-\tfrac72 d(X)-\tfrac75 h(X)\right]_+\,dX .
$$

The two slopes in $Y$ have opposite signs, so the expression in
brackets before truncation is simply the upper endpoint minus
the lower endpoint. For some $c>0$, this equals

$$
 \frac{H^2}{S\sqrt7}
 -\frac2{\sqrt7}\left[
 \frac{7\pi^2}{48}-\frac7{10}\operatorname{Li}_2(-1/3)
 \right]+O(e^{-cT}).
$$

Indeed the uncorrected area is a triangle. Both corrections are
integrable, with integrals $\pi^2/24$ for $d$ and
$-\operatorname{Li}_2(-1/3)/2$ for $h$, by the convergent log
series for the latter. Near zero the truncation error is
exponentially small as in the string calculation, since $h$ is
bounded. For $X\ge H/(2S)$ it is bounded by the integral of the
exponentially decreasing $h$ there, for large $T$. Between these
regions there is no truncation error. Thus both the sliding of
the tower and the new light states by the wall cost finite area
in this normalization.

## 3. When the same leading term follows for a full gap

Write $F=-\log m$ for another spectrum on this half-plane.
Suppose the flat measure holds and

1. $F\ge c\|(X,Y)\|-C$ with $c>0$, up to null sets, and
2. for almost every fixed direction in $X>0$,
   $$\lim_{t\to\infty} F(tX,tY)/t
       =\max(X-2Y/7, X/2+5Y/7).$$

Then

$$
 \operatorname{Vol}\{F\le T\}\sim \frac{49\sqrt7}{60}T^2 .
$$

Scale both coordinates by $T$. The first condition bounds the
rescaled domains in a fixed compact set. The second gives
almost-everywhere convergence of indicators since the limiting
threshold is a finite union of segments. The limiting triangle
has vertices $(0,-7/2),(0,7/5),(7/6,7/12)$. Its area multiplied
by $2/\sqrt7$ proves the formula. Neither uniform convergence in
angle nor differentiability of $F$ is needed. With the second
condition alone Fatou gives the same lower bound on the lower
limit after division by $T^2$.

For example, a spectrum containing the model scales above within
constant factors satisfies the first condition since the maximum
of the two linear forms is strictly positive on the closed right
unit semicircle. An additional much lighter state could still
violate the second condition. Using light towers alone as a
lower bound on the full mass gap would reverse the inequality.
This is why the [weaker test](README.md) is useful.

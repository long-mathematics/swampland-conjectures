# G03 and G04 · Examples with exact coefficients

30 December 2026 · Research draft awaiting independent review

[Ball expansion](leading.md) · [Finite tail](tail.md) ·
[Exact calculations](coefficients.py)

Use the metric on the slice as in the ball expansion. Rescaling
the cubic by a positive constant just changes the radial
identification. For the models of
[Gendler, van de Heisteeg and Wu, §5.3](https://arxiv.org/pdf/2612.13855v1#page=32)
we take the open positive sectors and, for KMV, the indicated pair
glued across the common wall. These are calculations for the named
domains, without assuming that a specified chamber exhausts all
phases. In particular a larger duality quotient might change a
coefficient. The last column gives a leading equivalent, using
the volume **outside** the ball in the finite case.

| Sector | Source | Asymptotic |
|---|---|---|
| Bicubic | $xy(x+y)$ | $2R$ |
| STU | (5.41) | $\pi R^2$ |
| KMV I and II | (5.51)–(5.54) | $\pi R^2/6$ |
| CICY 7870 | (5.46) | $\operatorname{arcosh}(2) R$ |
| CICY 4756 | (5.61) | $C_O e^{-\sqrt3 R}$ outside |
| CICY 7857 | (5.67) | $\pi R/2$ |
| Generic tetraquadric, movable quotient | [Cantat and Oguiso](https://arxiv.org/pdf/1107.5862v3#page=16) | $4\pi R$ |

For the bicubic each of the two ends contributes one. For STU
all six orders pass, recovering the exact Euclidean answer of
(5.44). In KMV I the cubic times six is

$$
 8x^3+9x^2y+3xy^2+6x^2z+6xyz .
$$

Only the order $z,y,x$ passes the two-gap test. For II subtract
$z^3$ in this normalization and then set $(x,y,z)=(a+c,b+c,-c)$.
Every variable now occurs at least quadratically in some term,
and each can be omitted from some term. This phase has finite
volume. Shortcuts through it are included in the distance analysis.

For 7870 the cubic is $x(y^2+4yz+z^2)+yz(y+z)$. Only $x$ first
contributes. The two endpoints have unit square and polar pairing
two, hence hyperbolic distance $\operatorname{arcosh}(2)$.
For 4756 the only gaps with $q_j<3$ are singleton prefixes on
the first three axes, each with $q_j=2$ and $\nu_j=2$.
For 7857 the first variables $x$ and $y$ give singular quadratics.
The last variable $w$ gives, up to scale,

$$
 Q=2xy+2xz+2yz+z^2.
$$

The axes $x,y$ are ideal vertices. At the unit vertex $z$ the
projected tangent vectors $e_x-e_z,e_y-e_z$ are orthogonal by
polarization. The area is $\pi/2$.

For the generic tetraquadric the [nef chamber](../d08/wehler.md)
is a fundamental domain for the numerical birational action.
This example uses no recent cone conjecture hypothesis. Omitting
a common constant, the cubic is the third elementary symmetric
function. Each choice of first variable gives $Q=yz+yw+zw$,
so all three vertices are ideal. There are four such triangles
and no last-variable contribution.

As a check on the normalization one can integrate two of the
densities directly. For the ternary form with matrix $B$ use
projective coordinates $(u,v,1)$. Radial normalization onto the
unit hyperboloid gives density $\sqrt{\det B}\,Q(u,v,1)^{-3/2}$.
This follows by adjoining the radial vector to the tangent basis
and taking determinants. Integrating first in $v$ on the positive
quadrant leaves respectively

$$
 \int_0^\infty \frac{du}{(1+u)\sqrt{2u+1}}=\frac\pi2,\qquad
 \int_0^\infty \frac{du}{(1+u)\sqrt u}=\pi
$$

for 7857 and one tetraquadric end.

## Checks and remaining review

Run `python research/g04/coefficients.py` with SymPy.
The script computes the three CICY cubics and the tetraquadric
from their ambient configurations. It checks the table and
subdivides a tetraquadric face, introducing a finite vertex and
recovering the same sum. A separate formal cubic has equal slow
rates for $q=1$ and $q=2$ with a faster intervening gap. This
tests the integer formula, without asserting a geometric realization
of that cubic.

The tests do not certify distances or the geometric identifications.
Independent review should check the height branch estimates at
ties and walls, the separation of the two-gap correction from the
one-gap densities and the uniform tail domination at tied rates.

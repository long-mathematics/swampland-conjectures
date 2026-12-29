# D14 and E06 · Tower Laplacians on cubic ends

29 December 2026. Research draft awaiting independent audit.
[Four-dimensional cubic sectors](flags.md) · [Rank proof](ranks.md) ·
[Projection criterion](lattice.md) · [Blowup obstruction and species tables](probes.md)

[Direct metric checks](verify.py) · [Geodesic argument](geodesics.md)

[Aoufia et al., v1, Propositions 3–4 and §4](https://arxiv.org/pdf/2607.20603v1)
predict half-integral string and integral circle coefficients in five
dimensions. Their equations (4.23) and (4.27) give the differential
operators. We use a matrix pencil to evaluate them without a generic
intersection-number hypothesis. In the circle case a correction
depending on the kernel survives on ordinary paths. The geodesic
equation eliminates it under the control below.

## Setting and results

Use a fixed smooth chamber with homogeneous cubic
$F(X)=C(X,X,X)>0$ on an open convex cone in $r$ real variables.
Assume $H_X=F''(X)=6C(X,-,-)$ has signature $(1,r-1)$.
Take $F=1$ with metric induced by $g=-\tfrac12\partial^2\log F$.
Use the positive-divergence convention $\Delta=\operatorname{div}\nabla$.
Let $D$ be a nonzero vector in the closed cone with $F(D)=0$.
Write $b=\operatorname{rank} H_D$ and $K=\ker H_D$.
Shapes $A$ below can vary in a compact subset of the open cone
unless otherwise stated. Normalize $X=tD+A$ to the slice by positive
scaling and let $t\to\infty$. We use degree-zero formulas so this
normalization need not be carried out.

| End and mass function | Limit of $\|\nabla\log m\|^2$ | Limit of $\Delta\log m$ |
|---|---|---|
| $C(D,D,-)=0$, $F_D=\partial_D F>0$, $m=\sqrt{F_D}F^{-1/3}$ | $1/3$ exactly | $(r-1-b)/2$ |
| $q=C(D,D,-)\ne0$, $m=q(X)F^{-1/3}$, controlled circle geodesic below | $4/3$ | $b-2$ |

In either row $\Delta m/m$ tends to the sum of the two entries.
Here $b\le r-1$ in the first row and $b\ge2$ in the second.
The first row applies in particular to the normalized straight ray
with fixed $A$, a minimizing geodesic up to reparametrization.
For the second row require $q(A)>0$ and $H_A|_K$ negative definite.
Both follow for interior $A$ in a nef chart with $D^2\ne0$ by positivity
and Hodge index: $K$ is orthogonal to $D$ for $H_A$ and $H_A(D,D)>0$.
For the second row write an exact unit-speed geodesic on the slice as
$$
X(s)=\lambda D+\lambda^{-2} A(s),\qquad \lambda=\ell(X)\to\infty,
$$
where $\ell(D)=1$, $\ell|_K=0$, and $A$ stays in a compact regular
shape set as specified in [the proof](geodesics.md). No radial rate,
convergence or derivative bounds on the shape are required.

These are statements about the mass functions. In a compactification
one must identify the physical principal tower and justify the mass
formula to the order required by **two** derivatives. We do not assume
that every infinite end has these rates for all transverse coordinates.
The result leaves general multi-scale paths, chamber changes and
additional scalar sectors open.

## Exact identities

The radial logarithm splits isometrically up to a constant factor
from the slice since $g_X(X,-)=d\log F/2$ and scaling is isometric.
Hence degree-zero functions can be differentiated in the ambient
metric. Direct multiplication and the determinant lemma give
$$
g^{-1}=XX^T-2F H_X^{-1},\qquad
\sqrt{\det g}={\rm const}\, |\det H_X|^{1/2} F^{-r/2}.
$$
The log gradients for the two masses are respectively
$$
V_S=X/3-(F/F_D)D,\qquad
V_C=X/3-2F Y/q(X),\qquad Y=H_X^{-1}q .
$$
They are tangent. For the first this uses $d(F_D/F)=-2g(D,-)$.
Taking the divergence, including the density, gives
$$
\Delta\log m_S=(r-2)/2-\frac{F}{2F_D}\partial_D\log|\det H_X|,
$$
where $F_{DD}=0$, and
$$
\Delta\log m_C=(r-2)/2+
\frac{F}{q(X)}\operatorname{tr}(H_X^{-1}H_Y)
+\frac{2F q(Y)}{q(X)^2}.
$$
For the latter differentiate $Y$ using $dY[U]=-H_X^{-1}H_UY$;
its ordinary divergence is minus the trace displayed. Pairing these
gradients with the log differentials gives squared lengths $1/3$
and $1/3-2Fq(Y)/q(X)^2$, respectively.

## Surface fiber and string oscillator

In this case $D\in K$ and $F(tD+A)=t F_D(A)+F(A)$.
We claim $\det H_{tD+A}$ has degree exactly $b-1$ in $t$.
Use a complement $W$ to $K$ containing $A$ (possible since
$H_D(A,A)>0$). The $W$ block grows as $t H_D|_W$.
The $K$ block is $H_A|_K$, of radical exactly $\mathbb R D$:
it lies in the orthogonal of a null vector for a Lorentz form
and contains that vector. The Schur complement on this null direction
has leading entry $-H_D(A,A)/t$ because $H_A D=H_D A$.
All off-diagonal corrections there are $O(1/t)$, and the other
$K$ directions have invertible limiting block. Multiplying determinants
proves the claim. Thus $\partial_D\log|\det H_X|=(b-1)/t+O(t^{-2})$.
The estimates are uniform over compact regular shapes by nonvanishing
of the leading coefficient. Substitution proves the first row.

For fixed $A$, the derivative of the normalized ray is proportional
to $-V_S$ with positive coefficient. The constant length of the log
gradient calibrates length along it: the difference of log masses
divided by $1/\sqrt3$ gives both a lower bound for path length in the
chamber and the length along this ray. Its length diverges.

## Genus-one fiber and circle mass

Set $a=q(A)>0$, $k=r-b$. For any shape define $P\in K$ by
$$
H_A(P,U)=H_A(A,U)\quad(U\in K).
$$
Let $J_A$ be the inverse of the restriction $H_A|_K$ acting on
covectors restricted to $K$, with image included in the full space.
The block inverse on $W\oplus K$ gives
$H_X^{-1}=J_A+O(t^{-1})$ and
$\operatorname{tr}(H_X^{-1}H_D)=b/t+O(t^{-2})$.
These estimates require only regularity of $H_A|_K$. In fact
$$
6Y=D/t-A/t^2+H_X^{-1}H_A A/t^2
=D/t-(A-P)/t^2+O(t^{-3}).
$$
The first equality follows by multiplication using $H_D D=6q$ and
$H_D A=H_A D$. Since $q$ kills $D$ and $K$, we obtain
$6 q(Y)=-a/t^2+O(t^{-3})$. Also $F=3at^2+O(t)$, so
$$
6t^2\operatorname{tr}(H_X^{-1}H_Y)=b-k+
\operatorname{tr}(J_A H_P)+O(t^{-1}).
$$
Consequently the squared slope tends to $4/3$, but the full result
for paths is
$$
\Delta\log m_C=b-2+\tfrac12\operatorname{tr}(J_A H_P)+O(t^{-1}).
$$
In particular the integer follows even off geodesics whenever
$C(K,K,K)=0$. The [geodesic equation](geodesics.md) forces $P\to0$
under the stated geodesic hypotheses. Rescaling there gives
$t=\lambda^3$.

## Species pairing

Take the [protected five-dimensional scale](../../papers/species-slope.tex)
$\Lambda=F^{1/6}L(X)^{-1/2}$ for a linear form $L$ positive on the
path. When $L(D)>0$, both rows obey the [Castellano–Ruiz–Valenzuela
pairing](https://arxiv.org/abs/2311.01501v1) even on the regular paths:
$$
\langle\nabla\log m,\nabla\log\Lambda\rangle
=-\tfrac16+
\begin{cases}
F L(D)/(2F_D L(X)) & \text{string},\\
F L(Y)/(q(X)L(X)) & \text{circle}.
\end{cases}
\ \longrightarrow\ \tfrac13 .
$$
Indeed apply $d\log\Lambda$ to the tangent gradients above. The limits
follow from the same expansions. When $L(D)=0$ the string expression
instead gives $-1/6$, but then this proposed cutoff **grows** on the
path with fixed $A$, so it cannot be assumed to measure the physical
species scale in that regime.

## Reproduction

Run `python verify.py` with SymPy. The program eliminates a coordinate
on the unit hypersurface and computes the intrinsic divergence directly
in five examples. It tests two oscillator coefficients, one circle
coefficient with invertible leading Hessian, two paths with kernel,
and the independent hyperbolic change of coordinates. It checks
the differential formulas and examples, not the compactness proof
or any spectrum identification.

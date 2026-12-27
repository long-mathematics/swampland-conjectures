# W17 · Compensating-source interaction and the interval modes

26 December 2026 · [Pair conversion](W17-CONVERSION.md) · [Constraint energy](W17-BACKREACTION.md) · [Earlier fixed-metric comparison](W17-WALL-SOURCES.md) · [Audit](W17-CONVERSION-AUDIT.md)

The compensating source has two roles, its signed magnetic charge and its stress energy. Retaining the former while discarding the latter can give an unbounded interaction in the presence of a point source. Here we use both at the unit BPS charge-to-tension ratio. The formula below applies in the product initial data of [§3 of the constraint derivation](W17-BACKREACTION.md). It determines a response to specified sources. It does not choose a microscopic source on behalf of the orbifold theory.

## 1. Which field exerts the force?

Let $\mu$ and $\nu$ be positive measures of the two signs in that model, with $G$ the positive mixed Green kernel, $b=2\kappa_{11}^2T_5$ in side units, and energies per wrapped tension. At first order for smooth prescribed densities,

$$
 E=\int d\mu+\int d\nu-2b\iint G\,d\mu\,d\nu+O(b^2).
$$

Writing $y=\mu+\nu$ and $q=\mu-\nu$, the interaction is

$$
 \frac b2\left(\langle q,Gq\rangle-\langle y,Gy\rangle\right).
$$

The first term comes from the magnetic field, the second from the attraction of gravitating tensions including the scalar in the reduced theory. A separate source with tension density $t$ and signed charge density $j$ in the same conventions contributes $b(\langle q,Gj\rangle-\langle y,Gt\rangle)$ in the cross term for parallel sources with the same stress and scalar coupling per unit tension. Charge alone does not specify the result. The exact formulas below use the matched positive sources. A change of scalar coupling or stress tensor would require a new response calculation.

## 2. Arbitrary separated compensator

At $P=(x,H)$ on the Wilson wall, broaden one positive unit by a rotationally symmetric BPST density in the four wall directions. For a clean test take a fixed radial cutoff within a small ball, equal to one near the centre, and renormalize the density $\mu_\rho$ to mass one. Assume the support of the fixed negative measure $\nu$ stays a positive distance from this ball. It can be a sum of bulk and wall sources. Assume also that the tangential gradient of the opposite potential at $P$ vanishes by symmetry. It suffices that the setup is invariant under external rotations and the order-three rotation fixing the internal centre. The test describes a spread of charge and tension. No compactly supported exactly self-dual gauge field is presumed.

Set $Z(Y)=G(P,Y)$, and let $m$ be the unique root in $(0,1]$ of

$$
 m+\int \frac{bm Z}{1+bmZ}\,d\nu=1,\qquad L(Y)=\frac1{1+bmZ(Y)}.
$$

Then the exact coefficient of the small-size interaction at any fixed positive $b$ is

$$
 E(\rho)-E(0)=
 -\frac{bm\,\rho^2}{2\left(1+b\int ZL^2\,d\nu\right)}
 \int L^2(Y)\,\Delta_{X,P}G(P,Y)\,d\nu(Y)
 + O_b(\rho^4(1+|\log\rho|)). \tag{1}
$$

Here $\Delta_X$ differentiates in all four directions tangent to the wall and normal to the wrapped object. Thus the sign is set by a weighted average, with strictly positive weights. A purely ten-dimensional harmonic kernel gives zero quadratic coefficient for separated sources.

**Proof.** Let $W_\rho=1/D$ be the positive-source weight and $M=\int W_\rho\,d\mu_\rho$. Write $v(Y)=b\int G(X',Y)W_\rho(X')\,d\mu_\rho(X')$. The exact reciprocity identity (5) of the constraint note gives

$$
 M+\int\frac{v}{1+v}\,d\nu=1,\qquad
 E=\nu(N)-1+2M.
$$

The point specialization gives the scalar equation for $m$, whose left side is strictly increasing. The smooth separated cross kernel gives uniform bounds on $W_\rho$ and any fixed number of its derivatives on the positive support. In particular $M=W_\rho(P)+O_b(\rho^2)$. The gradient condition and the centered moment identity in [the main proof](W17-CONVERSION.md) give, uniformly on the opposite support,

$$
 v(Y)= b Z(Y) M +
       \tfrac14 b\rho^2 M\,\Delta_{X,P}G(P,Y)
       +O_b(\rho^4(1+|\log\rho|)).
$$

Apply the moment identity to $(G(X',Y)-Z(Y))W_\rho(X')$. The constant vanishes, and the mixed gradient product vanishes by symmetry. Substitution first gives $M-m=O_b(\rho^2)$, since the derivative of the scalar left side is at least one. Expanding once more gives (1).

For a unit negative point at the other column on the same wall, $L=m$ and (1) gives half the size coefficient of the two-core path. For a single negative point the same coefficient follows by solving $c=\int (1+bcG(X',Y))^{-1}d\mu_\rho(X')$ for its effective mass.

## 3. Three signs in the actual product geometry

Write $Y=(y,s)$ and $P=(x,H)$. The heat representation is

$$
 G(P,Y)=\int_0^\infty K_X(t;x,y)K_N(t;H,s)\,dt,
$$

where $K_N$ here denotes the Neumann **interval** heat kernel. For disjoint supports derivatives can be taken under the integral.

| Position of opposite support | Sign of $\Delta_{X,P}G$ | Effect of broadening at $P$ under the symmetry hypothesis |
|---|---:|---|
| Same wall at a different column | Positive | Lowers energy |
| Other wall, any projection | Negative | Raises energy |
| Same projection $y=x$, any positive depth | Negative | Raises energy |

For the first case the massive Neumann expansion has positive coefficients, as in [the main theorem](W17-CONVERSION.md). Equivalently $K_N(t;H,H)$ is strictly decreasing and integration by parts gives the result because $x\ne y$. In the second case $K_N(t;H,0)=H^{-1}\vartheta_4(0,e^{-\pi^2t/H^2})$ increases strictly from zero by the Jacobi product. Thus $\int(\partial_tK_X)K_N=-\int K_X\partial_tK_N<0$. There are no endpoint terms. In the last case $\partial_t K_X(t;x,x)<0$ directly by its diagonal spectral expansion with Dirichlet side, and $K_N>0$. In particular a surviving opposite source need not sit *on* the wall to reverse the force. More general locations are governed by (1).

The signs concern spread in a wall direction. They are consistent with attraction of opposite charges in the full space. At fixed transverse separation in the interval a tangential smearing can increase the average distance. In the first case the Neumann images contribute a nonzero tangential Laplacian even though the full kernel is harmonic.

## 4. Coincident opposite point, with its tension included

For anisotropic profiles of both columns the [second-moment test](W17-CORE-MOMENTS.md) also separates the two external directions from the two internal ones. The coefficient in (1) cannot be extrapolated through collision. Put the negative unit exactly at $P$ and use the same positive density. The effective mass $c$ of either sign solves

$$
 c=\int\frac{d\mu_\rho(X')}{1+bcG(X',P)},\qquad E=2c. \tag{2}
$$

This equation has a unique positive root at each fixed size by monotonicity. It defines the point prescription by a limiting measure. To see the limit for a smooth negative unit collapsing to $P$ at fixed $\rho$, its effective mass is bounded below by $1/(1+b\|G\mu_\rho\|_\infty)$. Every weak limit of its weighted measure is a multiple of $\delta_P$. The positive weight therefore converges off the point, and dominated convergence for the positive mass and reciprocity give (2). This calculation uses the product energy, allowing a singular limit of the geometry.

In five normal dimensions the boundary pole is doubled, so locally $G(X',P)\sim 1/(4\pi^2|X'-P|^3)$. In the four-dimensional zero-mode theory it is $1/(4\pi^2|X'-P|^2)$ with coupling $b_{10}$. The results are

$$
 \begin{aligned}
 E_{11}(\rho)&\sim 2\sqrt{\frac{4\pi^2}{b}\,\frac{15\pi}{8}}\ \rho^{3/2},\\
 E_{10}(\rho)&\sim 2\sqrt{\frac{8\pi^2}{b_{10}}}\ \rho .
 \end{aligned} \tag{3}
$$

For the proof let $p=3$ or $2$ denote the pole power and $\beta=b$ or $b_{10}$. Necessarily $c/\rho^p\to\infty$. Otherwise a fixed rescaled annulus would give a lower bound independent of $\rho$ for the right side of (2) along a bounded-ratio subsequence. Multiply (2) by $c/\rho^p$ and use $X'=P+\rho Z$. The integrand against the rescaled density is dominated by $C|Z|^p$ on the fixed physical support by the lower Green bound there. Its limit is $4\pi^2|Z|^p/\beta$. The free moments are

$$
 \int_{\mathbb R^4}|Z|^p Q_1(Z)\,d^4 Z
   =6\,{\rm B}(2+p/2,2-p/2),
$$

equal to $15\pi/8$ and $2$. This proves (3).

This model has a lower bound even through collision. The [constant-subtraction pathology](W17-WALL-SOURCES.md) concerned an imposed signed current with only a fixed infinite term removed. Equations (2)–(3) include the tension and its gravitational response. The zero-energy limit does not establish the existence of a regular zero-mass particle or the microscopic law of annihilation. It is vital to distinguish this added source from the opposite column already included in the converting W17 pair.

## 5. A nonuniform ten-dimensional limit

The isolated ten-dimensional massless model admits a sharper check. In the equal-size two-column family of [the main note](W17-CONVERSION.md), use the four-dimensional Dirichlet Green kernel $G_{X,0}$, $b_{10}$, and define $m,D_0$ with these replacements. Put $P=x_+$, $Y=x_-$, and $J=\nabla^2_{X,P}G_{X,0}(P,Y)$, a Hessian. Then at fixed coupling in the product constraint family,

$$
 E_{10}(\rho)=2m+
 \frac{b_{10}^2m^5}{D_0}\|J\|_{\rm HS}^2\,\rho^4\log(1/\rho)
 + O_{b_{10}}(\rho^4). \tag{4}
$$

Here we take a sufficiently small fixed coupling for which the uniform estimates of the main proof apply. The positive logarithmic coefficient contrasts with the strictly negative quadratic term for the full interval. It occurs beyond first exchange order.

Indeed the fourth-order term in the radial moment expansion against a smooth test $v$ is
$\rho^4\log(1/\rho)\Delta_X^2v(P)/16$ up to $O(\rho^4)$. The fourth radial moment inside a fixed ball is $12\rho^4\log(1/\rho)+O(\rho^4)$, and the isotropic fourth tensor contracts with the fourth Taylor coefficient by $3/(4!\cdot4\cdot6)$. A bounded fifth derivative controls the remainder. The quadratic term is zero because the Green function is harmonic with vanishing gradient at the opposite centre. At that point the reciprocal satisfies

$$
 \Delta_X^2(1+b_{10}mG_{X,0})^{-1}=4b_{10}^2m^5\|J\|_{\rm HS}^2 .
$$

Insert this into (6) of the main proof. The error of that formula is $O_{b_{10}}(\rho^4)$ and all zeroth-moment mass changes have that order. The Hessian is nonzero since its external two-dimensional trace is the integral of the strictly negative time derivative of the diagonal disk heat kernel times the positive torus heat kernel. This verifies (4).

At fixed, nonzero $H$ the interval coefficient in (2) of the conversion note remains positive however small it is. At small $H$ it is exponentially suppressed at fixed column separation. Taking a massless truncation before the small-size limit can therefore give the wrong local sign in this family. Neither a log term extrapolated into a singular string core nor a small interval correction by itself fixes a physical lifetime.

AI-generated research note. Internal verification only.

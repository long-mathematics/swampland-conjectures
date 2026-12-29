# A mean-convex exterior for the two spin fillings

**29 December 2026.** A narrow cone poses a problem for the [Green function construction](spin-pair.md). The [south pole trapping calculation](chl-barrier.md) applies unchanged for small cone angle. On the test surface in that calculation the normal is perpendicular to the spectator, so the tangential trace of (2) in the pair construction is zero. Both outward expansions are negative.

Here we construct a different family. Work in the same classical theory with the same two phases $\beta=(H-A)/32$ and $\beta=tA$, $t$ irrational, and flat difference $\chi$. The symbol $H$ in $H-A$ denotes the hyperplane. Use $X$ for the Gross–Popescu cover. A common sufficiently large scale $B$ will work for **all** $n\ge2$ below.

* For each fixed $n$ there are pairs at unbounded separation. They have the [same two compact fillings](spin-return.md), a central cone of angle approaching $2\pi/n$ on intermediate scales, and ADM mass per physical spectator length, multiplied by the five-dimensional Newton constant, of
$$
             \mathcal M=\tfrac14(1-1/n)\,\ell+C_n+o(1).
$$
Here $\ell$ is length along the core. The constant may depend on the profiles and the choice of ends.
* The entire region exterior to a fixed cylindrical radius is foliated by strictly mean-convex cylinders. After quotienting the spectator by any period, no smooth compact weakly outer trapped boundary toward infinity, for **either** time direction, reaches that region. The earlier enclosing surface is thus absent.
* The exterior end fluxes are unchanged. In the middle, the physical radius of the circle where the limiting cone begins and the radial distance from the replacement to that circle remain bounded as $n$ grows. The inner geometry can stay fixed.

These are initial-data statements. In particular the expansion test does not decide the event horizon. We use the [cylindrical scalar curvature method](vacuum-cylinder.md) and replace a region inside its positive-curvature part by a topologically different cylinder.

## 1. A radial profile with a common inner disk

Work first without the common rescaling. Use radius $x$, azimuth $\phi$ of period $2\pi$, axial coordinate $z$, spectator $\xi$ and
$$
  g=N^2dx^2+x^2d\phi^2+dz^2+d\xi^2+g_X,\qquad y=x^2/2 .
$$
Here $y$ is just an auxiliary radial variable. The profile $N_0(x)$ will be constant $n$ beyond $x=X_n$. To construct it, start instead in arclength $r$ on the radial disk, setting $x=f_n(r)$ and
$$
 f_n(0)=0,\quad f_n'(0)=1,\qquad
             -f_n''=j_n=j_*+(1/2-1/n)j_1 .
$$
Take $j_*>0$ on $(0,1)$ with integral $1/2$, linear near zero, and vanishing as the square of a smooth flat cutoff at one. Take $j_1\ge0$ smooth of integral one supported in $(2/3,5/6)$. Both vanish beyond one. Then $f_n'>0$, $f_n'(1)=1/n$, $X_n=f_n(1)$ stays between two positive constants and $r\le 2/3$ is independent of $n$. There is a positive limit $X_\infty$ for $X_n$.

Put $N_0=1/f_n'$ and define the smooth nonnegative $u_0$ by
$$
                \partial_y\log N_0=u_0^2
                  =\frac{j_n}{f_n(f_n')^2}.
$$
Smoothness in $y$ up to zero follows from the odd analytic profile there. The square-root cutoff at one is smooth. We have $\int_0^\infty u_0^2\,dy=\log n$ and the Gauss curvature on the disk is $j_n/f_n$.

Fix $0<x_c<x_1<x_2<f_n(2/3)$ in the common region. The disk through $x_c$ will be replaced on the long middle segment. Choose a smooth $A_0(y)$ equal to zero near zero and one well before $x_c$, with derivative supported on a compact subinterval of $0<x<x_c$.

## 2. Prescribing a smooth scalar margin

Let $b_\beta$ be the chosen representative of $\beta$. Write $\vartheta=d\phi/(2\pi)$ and take
$$
      G=b_\beta\wedge d(A\vartheta),\qquad
      A=A_0 D_L(x,z)\chi_0(x/L).
$$
The flat difference $\chi$ is added to the character of $b_\beta\wedge A\vartheta$. Use the [two smooth steps and cutoff](vacuum-cylinder.md#2-the-fields-and-the-end-shape), denoting their fixed tip scale by $h$ here. More explicitly, $D_L=s((z+L)/b)-s((z-L)/b)$, with $s$ increasing from zero to one on $[-1,1]$ and $s(-v)=1-s(v)$. The width $b=b(x)$ is $h$ through $x=h$, is $x$ from $2h$ on, is comparable to $h+x$ and has bounded derivative. We can take $h\le b\le 2h$ in the transition. The smooth $\chi_0$ is one through $1/4$, zero from $1/2$ on. Take $h\gg1$, $L\gg h$.

Use a provisional lapse $N$ given by
$$
       N_y=N^2 N_{zz}+N U^2,\qquad N(0,z)=1.                       \tag{1}
$$
Its scalar curvature is
$$
              \mathcal R=2N_y/N^3-2N_{zz}/N=2U^2/N^2.
$$
We describe the smooth nonnegative compact source $U$ to control both the form energy and the square root in the constraints. Use the sum of the following three terms.

1. Use $u_0(y)F_L(z)$, where $0\le F_L\le1$ is one on $|z|\le L+h$, zero for $|z|\ge L+2h$, with fixed translated end profiles.
2. Around each $z=\pm L$ use
$$
       \frac{C n}{\sqrt{1+x^2}\sqrt{h^2+x^2}}\,
                \eta((z\mp L)/b(x))\,\rho(x/L),
$$
   where $\eta$ is one on $[-1,1]$ and zero outside $(-2,2)$, and $\rho$ is one through $1/2$ and zero from $3/4$ on.
3. Use $C n L^{-2}\zeta(x/L)\omega(z/L)$ where the cutoffs are one on $[1/4,1/2]$ and $[-2,2]$ respectively, supported in $(1/8,3/4)$ and $(-3,3)$ respectively.

Take all cutoffs smooth and nonnegative, even in the centered axial coordinate where applicable. Take $C$ a sufficiently large absolute profile constant. All coefficients are smooth in $y,z$. The last two terms together have squared $L^2(dy;L^\infty_z)$ norm bounded by
$$
                C' n^2\big((1+\log h)/h^2+1/L^2\big).
$$
Thus, choosing $h$ sufficiently large for fixed $n$, we have $\int\sup_z U^2\,dy\le\log(2n)$ by the triangle inequality. The maximum principle in (1) gives
$$
                             1\le N\le2n .
$$
These bounds give smooth existence and uniqueness by [the uniformly parabolic argument](vacuum-cylinder.md#3-existence-and-uniform-bounds-in-the-length). In more detail, first use large periodic intervals with coefficients extended through the zero region of the source. On a fixed finite radial time interval the scalar equation with bounded source and uniformly elliptic diffusion has local Hölder bounds, followed by Schauder estimates and differentiation up to arbitrary order. The initial value is smooth and constant. The bounds allow continuation and exhaustion, and the difference equation gives uniqueness by comparison on finite strips. Axis regularity follows from $N(0,z)=1$ and smooth dependence on $y$.

At points carrying magnetic energy we have
$$
       |A_x|/x+N|A_z|/x\le C_0 U                                  \tag{2}
$$
with $C_0$ independent of $n$. For the $A_0$ derivative this follows from the fixed positive $u_0$ on its support. The derivatives of the steps are bounded by a constant over $b$ near their edges, and $A_0/x\le C'/\sqrt{1+x^2}$. The outer cutoff contributes $O(L^{-2})$ after division by $x$. The support of the derivatives of $A$ is contained in the open set $U>0$ for each finite configuration. In particular the magnetic term after scaling by $B^2$ is at most a constant times $B^{-8}U^2/N^2$.

## 3. An exact product near the surgery

For $x\le X_n$ and $|z|<L-2h$, equation (1) has $U=u_0$. On this strip $N-N_0$ satisfies a linear parabolic equation with leading coefficient $N^2$ and potential $u_0^2$. The zero initial difference and the uniform bounds imply Gaussian smallness with distance to the edges. For example on either side use a constant times
$$
          \exp\big(-p d+4n^2p^2 y+\int_0^y u_0^2\,dy\big),
$$
where $p>0$ and $d$ is distance to that edge. Sum both bounds and optimize $p$. Interior and initial-time estimates give smallness with each fixed number of derivatives after leaving a further unit margin. All constants in this comparison may depend on $n$.

Choose $d_n>2h$ large enough and increase it as needed below. For $x\le x_1$ and $|z|\le L-d_n$ replace $N$ by $N_0$. Use a product cutoff supported in $x<x_2$, $|z|<L-d_n+1$, smooth in $y,z$ and with bounded derivatives. The new lapse $\widetilde N$ still equals one on the axis. In the changed region the scalar curvature is uniformly close to $2j_n/f_n$, with arbitrarily small error for large $d_n$, by the formula in §2. It has a positive lower bound independent of $n$ since the profile there is fixed. The field there is the fixed radial one. We retain (1) with the original lapse only **outside** the modification. In particular the lapse for $x\ge X_n$ and the ADM mass are unchanged.

We now have a long exact product of the inner disk with a line and $X$ (and the spectator). The following relative version of the [cap metric](spin-return.md#5-a-positive-cap-metric-with-fixed-exterior) is useful. Regard $E$ as a trace from the disk through $x_c$ times $X$ to $P$, with a cylindrical side on their common boundary. It admits positive scalar curvature, product at both ends, keeping the metric
$$
       dz^2+N_0(x)^2 dx^2+x^2d\phi^2+g_X
$$
on the side collar. Indeed we use just the surgery trace in that argument, before adding the ball. Complete the incoming disk to a positively curved sphere, keeping the disk and a slightly larger collar. This is possible by extending the strictly concave radius function to the second pole. For example, continue with positive decreasing slope until bending to slope zero, matching an even quadratic maximum, then reflect. More explicitly prescribe a smooth positive $-f''$ beyond the collar, equal to a positive constant at the final interval and of integral the incoming slope there. The outgoing inclusion is two-connected on the changing part by [the connectivity calculation](spin-return.md#4-connectivity-and-the-extra-loops). Hence the codimension-at-least-three surgery traces can be supported away from the complementary disk and a side collar, with the metric on that collar unchanged. See [Ebert and Randal-Williams, Theorem 3.1.2(i) and its proof](https://arxiv.org/pdf/1711.11363v1#page=16). Restrict back to the trace. Its side has some fixed axial length and we may insert more product length at the incoming end.

On the incoming face the cap formula uses $\Omega=d(A_0\vartheta)$, integral one. It is supported inside that disk, leaving the side flat with character $\chi+\vartheta\smile\beta$ (with $\vartheta$ denoting also its unit cohomology class). The two traces, one reversed, fit inside the exact product region at its two ends. Use $P$ times an interval between them and retain the outer collar through both traces. The form vanishes near the side, and both metrics and fields match on product collars. In the first family the return period on $\mathbb{CP}^1\times S^2$ remains of absolute value one on each inner slice. The second has zero field on the whole of $P$.

Upon filling in the asymptotic region by adding the point at infinity in the external three-space times $X$, the resulting transverse manifold is the double of $E$ with collars inserted. In fact the complementary external region after compactification is a ball times $X$ with two disk faces and an annular side. It completes the central tube to the doubled boundary collar. Thus the [pair topology and spin division](spin-pair.md#3-topology-and-field-data) persist. The two ends bound separately. The meridian on the side uses the same trivialization as on the incoming disk near its rim, so the ordinary characters glue. The exterior near infinity has only the flat difference $\chi$.

## 4. Constraints, readings and null expansions

Use a single scale $B$ for the whole family. On the two fixed inner geometries take it sufficiently large by compactness and positive scalar curvature. The same choice after a possible fixed increase works for (2) and for the small modification in §3. The form is closed, has square zero and the initial electric field vanishes. With $e$ the unit spectator covector and $g_B$ the final metric, set
$$
             \mathcal K=k(g_B-9e^2),\qquad
        k=\sqrt{(\mathcal R(g_B)-\mathcal E_B)/72},
$$
where $\mathcal E_B$ denotes the magnetic term of the scalar constraint. The root is smooth. Wherever the margin can vanish the field is zero in a neighborhood, the lapse is unmodified, and the root there is $U/(6BN)$. Everywhere else it is strictly positive. In particular the velocity has compact support for each configuration modulo translation. The [one-spectator constraint calculation](spin-pair.md#4-the-gravitational-constraints-with-one-spectator) applies without change.

For $d_n+h\ll R\ll L$ use the coordinate sphere $x^2+(z-L)^2=R^2$ or its counterpart around $-L$, punctured at $x=x_h$ on the inward side with $x_c<x_h\ll R$. Its punctured part lies in the unmodified topology. The primitive is $b_\beta\wedge\vartheta$ at the rim and zero near the other pole. Stokes gives the two opposite fluxes $\pm\int_Q b_\beta$ on taking the product with a two-cycle $Q$. The transition lies on rays from the tip when $x\gg h$ there, so $|G|=O_n(R^{-2})$ on that part of the punctured sphere. Closing the puncture with $P$ gives a separating full link.

For $x>x_c$ the unit normal pointing to larger radius is $\nu=(B\widetilde N)^{-1}\partial_x$ and the mean curvature of the full cylinder is
$$
                     H_{\rm cyl}=\frac1{B x\widetilde N}>0 .
$$
The tangential trace of $\mathcal K$ is zero for this normal. Quotient the spectator by any period to state the compact comparison. At a maximum of $x$ beyond $x_c$ on a smooth compact enclosing boundary, the side with increasing $x$ leads to infinity. The tangent plane agrees with the cylinder's. Its outward mean curvature is at least $H_{\rm cyl}$, as follows also from the intrinsic Laplacian of $x$ there. Thus both outward null expansions are strictly positive at that point. This rules out any such boundary with nonpositive outward expansion everywhere. The argument allows dependence of the test surface on all internal and spectator coordinates. It gives no test inside the replacement.

## 5. Mass

Here use the provisional lapse. With $m=1-1/N$ one has
$$
                 m_y=N_{zz}+U^2/N,\qquad N_{zz}=\partial_z(N^2 m_z).
$$
After the source stops the second identity gives uniformly parabolic divergence-form diffusion. For fixed $n,L$ the [decay and cylindrical ADM integral](vacuum-cylinder.md#4-asymptotic-flatness-and-the-mass-formula) apply verbatim. The hypotheses are the Gaussian tails from bounded radial time and uniform upper and positive lower bounds for the diffusion coefficient. For the divergence equation one may use [Aronson's Gaussian estimate for (3)](https://arxiv.org/pdf/1707.04620v1) with the coefficient frozen at the given solution. The velocity and the inner changes vanish near infinity. Thus
$$
      4\mathcal M/B=\int_{\mathbb R}m(X_n,z)\,dz+
           \int_{X_n}^\infty\!\int_{\mathbb R} U^2/N\,dz\,x\,dx .
$$
In this formula $m(X_n,z)$ means evaluation at $x=X_n$.

The first integral equals $2L(1-1/n)+c_n+o(1)$ by the Gaussian edge comparison of §3, its analog for $N-1$ beyond $|z|=L+2h$ and convergence after translation to each edge. Indeed on every bounded range of $x,z-L$ the coefficients of the provisional equation converge smoothly, giving convergence of the solutions by local estimates and uniqueness for the single step. The Gaussian bounds dominate the tails after subtracting the plateau. For the second integral use the same convergence for each fixed $x$. Above $2h$ the support in $z$ has size $O(x)$ and $U=O_n(x^{-2})$, including the outer taper since there $x\asymp L$. This gives an integrable $O_n(x^{-2})$ majorant in $dx$. The remaining bounded range causes no divergence. A line along the fixed inner $P$ has length $\ell=2BL+O_n(1)$ with a constant correction at fixed $n$. This proves the stated expansion. The expansion need not be uniform in $n$.

[Algebraic checks](checks/spin_cylinder.py) cover the profile, margin, diffusion, ADM coefficient and trapping comparison. The limiting cost approaches $1/4$ as $n$ increases. No lower bound on the cost in a fixed magnetic sector follows. The positive expansion comparison also leaves open whether the interior remains regular or can communicate with distant observers in the development.

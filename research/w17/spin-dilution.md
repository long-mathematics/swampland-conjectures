# No positive lower bound on the initial mass per length over all widths

**29 December 2026.** Fix the Ricci-flat Gross–Popescu cover $X$ at infinity, the flat difference $\chi$ and either $\beta=(H-A)/32$ or $\beta=tA$ as in the [spin fillings](spin-return.md). We work with smooth classical Cauchy data in two-derivative eleven-dimensional supergravity. One spatial translation $\xi$ is kept. Use $\mathcal M$ for the five-dimensional Newton constant times ADM mass per physical $\xi$ length.

For each sufficiently small $\epsilon>0$ we construct smooth source-free pairs of unbounded length $\ell$, with both ends separately capped, the same intermediate exterior fluxes as in [the cylindrical construction](spin-cylinder.md), and
$$
                   0<\lim_{\ell\to\infty}\mathcal M/\ell
                               \le C\epsilon .                         \tag{1}
$$
The asymptotic metric and field vacuum are fixed across all these families. In the first family the compact unit period on the arm persists. We can also keep positive outward expansion on the exterior cylinders. The transverse width at fixed $\epsilon$ stays bounded as the length grows. It can grow very rapidly as $\epsilon\to0$. In particular there is a diagonal sequence with width divided by length and mass divided by length both tending to zero.

A further feature is exact agreement with spherical comparison data off a thin slab. This permits a [causal test](spin-escape.md). We use separate fixed choices of interior scales for each $\epsilon$. Equation (1) gives no variation lowering the energy of an individual soliton, no bound on a possible metastable tension, and no vanishing theorem at fixed width.

## 1. Geometry and gauge support

Use $(x,\phi,z)$ in the three external transverse directions, $x$ cylindrical radius, and take the ends near $z=\pm L$. Write $Y=x\sin\phi$. Fix a small dimensionless number $d$ (we will use $d=1/1600$). We arrange that all departures from the spherical comparison at the level of metric, velocity and field strength lie in
$$
                      |Y|<dL,\qquad \sqrt{x^2+z^2}<5L .              \tag{2}
$$
The compact filling replaces part of the axis, well inside this set. Angles and distances used to describe (2) are coordinates on the unreplaced space.

Take $M\gg1$, an interior length scale to be fixed before $L$. In the inner disk put $s=x/M^7$. Let $A_0(s)$ be a smooth step from zero to one with derivative supported in $(1/4,1/3)$. Use the two steps $D_L(x,z)$ and radial cutoff $\chi_0$ of [the cylinder](spin-cylinder.md#2-prescribing-a-smooth-scalar-margin) with tip scale $h$ fixed much larger than $M^7$. Set $A=A_0 D_L\chi_0(x/L)$. For $x>0$ set
$$
       \Theta=\frac{d\phi}{2\pi}+d_{\rm ext}\!\left(\eta(s)w(\phi)\right).
$$
Here $d_{\rm ext}$ is the exterior derivative, $\eta$ is zero through $s=1$ and one from $s=2$ on. Choose a smooth periodic $w$ so that $d\phi/(2\pi)+dw$ is a unit-integral form supported in $|\sin\phi|<d$, for example near $\phi=0$. The angular average condition gives such a primitive. Use the ordinary character of $b_\beta\wedge A\Theta$ plus the pullback of $\chi$, where $b_\beta$ represents $\beta$. The curvature is
$$
                         G=b_\beta\wedge dA\wedge\Theta .
$$
There is no singularity at the axis. It has square zero and is unchanged from the trace prescription on the inner disk. The azimuthal integral of $\Theta$ is one on every circle. Outside $x=2M^7$ the field is therefore supported in $|Y|<dL$ since $A$ vanishes for $x\ge L/2$. All its support has $|z|\le L+b(x)\le 2L$ for large $L$. In the flat coordinate metric the norms of $dA$ and $\Theta$ on $x\ge M^7/4$ are bounded by $C_d/x$, by the step profiles and the form of $w$.

## 2. An internal size change at small radial cost

First construct a nine-metric $\bar h$ transverse to $\xi$. On the unreplaced region use
$$
     \bar h=dz^2+e^{-12\sigma}(N^2 dx^2+x^2d\phi^2)+e^{2\sigma}g_X.   \tag{3}
$$
In the region where $\sigma$ or its derivatives can be nonzero, $N$ will depend only on $x$. There
$$
 \mathcal R(\bar h)=
   \frac{e^{12\sigma}}{N^2}
        \left(\frac{2\partial_x\log N}{x}-42\sigma_x^2\right)
                     +12\sigma_{zz}-114\sigma_z^2 .                  \tag{4}
$$
For example the two-dimensional conformal change in the radial plane cancels the radial Laplacian from the six-dimensional warp. In the $z$ direction the principal rates are $-6\sigma_z$ twice and $\sigma_z$ six times. The negative sum of squared rates minus the square of their sum gives $-114\sigma_z^2$. The area element on $x$ constant is independent of $\sigma$.

Let $\sigma_0$ equal $\log M$ through $x=2M^7$ and decrease smoothly to zero, with
$$
           \int_0^\infty x(\sigma_0')^2 dx \le \epsilon .
$$
This is a one-dimensional Dirichlet integral in $\log x$. A fixed cutoff stretched to length much larger than $(\log M)^2/\epsilon$ suffices. Its outer radius $W$ is finite for each choice. Put $\sigma(x,z)=\sigma_0(x)\,a(z)$, $0\le a\le1$. Use $a=1$ through the long middle and across both replacement traces. We will taper it to zero over intervals of fixed but sufficiently large length before $|z|=2L$.

Choose $u(s)$ smooth in $s^2$, positive on $0\le s\le 3/2$ and zero for $s\ge2$. Choose $p(s)$ a smooth step from zero to one on $(3/4,1)$. Define $\gamma(0)=0$ and
$$
  \frac{\gamma'(x)}x=
      \epsilon M^{-14}u(s)^2+
      C_1 M^8 p(s)^2 x^{-4}+50(\sigma_0')^2 .                       \tag{5}
$$
The contribution to $\gamma(\infty)$ of the middle term is $O(C_1 M^{-6})$. Thus with $C_1$ sufficiently large for the fixed profiles and $M$ sufficiently large for $\epsilon,C_1$, we have $0\le\gamma\le C\epsilon$. The bound $C$ is independent of $\epsilon$. In the interior set $N=e^\gamma$.

Only the azimuthal and radial inverse metrics in (3) can increase the magnetic norm compared with the axial direction. With $\mathcal E$ the magnetic term in the scalar constraint, the fixed form bound of §1 gives
$$
            \mathcal E(\bar h)\le C_d e^{20\sigma}/x^4,\qquad
                                    x\ge M^7/4 .                    \tag{6}
$$
Indeed the two external indices cost at most $e^{24\sigma}$ together, and the two internal ones give $e^{-4\sigma}$. Below $M^7/4$ the field in the unreplaced disk vanishes.
Where $N=e^\gamma$, the first two terms of (5) in (4) more than cover (6). For $x\ge M^7$ this uses $e^{8\sigma}\le M^8$ and the choice of $C_1$. For $M^7/4\le x\le M^7$ the ratio of (6) to the first curvature term is $O(1/(\epsilon M^6))$. The last term of (5) leaves a positive derivative margin. On $0\le x\le W$ there is a strictly positive minimum of the radial margin at fixed $\epsilon,M,W$, uniformly for $0\le a\le1$. We can therefore make the last two terms of (4) harmless by a sufficiently slow axial taper, supported for instance after $|z|=L+h$ and ending before $|z|=2L$ by taking $L$ large. This proves strict scalar domination before closing the metric at large coordinate radius.

## 3. The fixed traces at each choice of width

Use $x_c=M^7/2$. For $s\le 2/3$ and $a=1$ the transverse eight-block of (3) equals
$$
        M^2\left(\exp\left(2\epsilon\int_0^s q u(q)^2\,dq\right)ds^2
                                 +s^2 d\phi^2+g_X\right).
$$
The disk inside the parentheses is smooth with strictly positive Gauss curvature $\epsilon u^2\exp(-2\gamma)$. Crucially, its unscaled shape is independent of $M$. Use [the two relative traces](spin-cylinder.md#3-an-exact-product-near-the-surgery) for this disk and the unit-integral form $d(A_0\,d\phi/(2\pi))$, with the given $\chi$. Both traces have positive scalar curvature, keep the side product and are product at the incoming and outgoing faces. Scale each full nine-dimensional trace by $M^2$, scaling its side length by $M$. Use the scaled outgoing eight-metric along a product interval with axial element $dz^2$. The traces can end at $|z|=L-2h$, enlarging $h$ if necessary. In their neighborhoods $D_L=\chi_0=1$ on the matching disk and collar.

The fields have fixed periods under this scaling. The scalar curvature on the scaled pieces is of order $M^{-2}$ and the magnetic energy is $O(M^{-8})$, with constants allowed to depend on $\epsilon$. Choose $M$ large enough also for these pieces, which are constructed before specifying the taper. This proves strict domination on the replacement. The topology, spin division, character and period follow from the same trace and double arguments. In particular the return period has not been diluted as an **integral**.

## 4. A spherical comparison outside a slab

Take smooth cutoffs in
$$
             \log N=\gamma(x)\,\eta_1(x/L)\eta_2(z/L),
$$
where $\eta_1$ is one through $d/4$ and zero from $d/2$, and $\eta_2$ is one through $|z|/L=2$ and zero from 3. Take $L$ so large that $W<dL/4$. All cutoff changes take place where $\sigma=0$. There
$$
       \mathcal R(\bar h)=2N_x/(xN^3)-2N_{zz}/N .
$$
The negative part introduced is at most $C_d\epsilon/L^2$. The only possible magnetic energy in the cutoff changes or beyond them has $x\ge dL/4$ and is $O_d(L^{-4})$.

Write $q=x/L$, $v=z/L$, $\rho=\sqrt{q^2+v^2}$. On Euclidean three-space in divided coordinates let $U(\rho)$ be the regular radial solution
$$
             -\Delta U=6w_0(\rho)^2,\qquad U(\infty)=0
$$
with $w_0$ smooth, one through 5, positive before 6 and zero from 6 on. Thus $U=C_2-\rho^2$ through 5 and $U=A_*/\rho$ beyond 6, $A_*=6\int r^2w_0(r)^2dr>0$.

Take a smooth convex nondecreasing $F(t)$ equal to a constant for $t\le d^2/4$ and equal to $t$ for $t\ge d^2$. For instance take its derivative a smooth increasing step with these endpoints and match the value at $d^2$. Then $0\le F(t)-t\le d^2$ for $t\ge0$. Take $\zeta(v)$ one through $|v|=3$, zero from 4 on, with bounded derivatives. Define
$$
             P=U(\rho)-\zeta(v)(F(q^2)-q^2),\qquad
        \Psi=1+\lambda P,\qquad \lambda=C_3\epsilon .
$$
Use a sufficiently large fixed $C_3$ depending on $d$ and the profiles. The final metric is
$$
                         d\xi^2+\Psi^{4/7}\bar h .                  \tag{7}
$$
This conformal change is made in nine dimensions. It leaves the spectator parallel. On the central product and across the side collars $P=C_2-F(0)-v^2$ when $q\le d/2$, $|v|\le3$. Continue this formula on the central replacement. On each fixed trace continue $z$ by a smooth real function with the prescribed product coordinate in its collars. Such an extension uses only a fixed shape and translation of $z$ as $L$ varies. Its derivatives are bounded at fixed width. Evaluate the same function of $v=z/L$ there.

Here are the scalar estimates for (7).
$$
   \mathcal R(\Psi^{4/7}\bar h)=
        \Psi^{-4/7}\left(\mathcal R(\bar h)
                     -\frac{32}{7}\Psi^{-1}\Delta_{\bar h}\Psi\right).
$$
* On the fixed traces the added Laplacian term is $O_{\epsilon,M}(\lambda/L)$, negligible in the strict margin. The same holds in the compact radial part of the axial taper because the derivative of its volume density is bounded. On the central product the Laplacian of $P$ is $-2/L^2$.
* Elsewhere with $q\le d/2$, $|v|\le3$ and $\sigma=0$, it is $(-2+O_d(\epsilon))/L^2$, since $N_z/N=O(\epsilon/L)$.
* Where the correction to $U$ is used outside these regions the underlying metric is the Euclidean product. In divided units the negative Laplacian is at least $2-O(d^2)$, since the radial two-dimensional Laplacian of $F(q^2)$ is $4(F'+q^2F'')\ge0$ and the axial cutoff error is bounded by $\|\zeta''\|_\infty d^2$. Take an ordinary cutoff with this error below one.
* Elsewhere the comparison is exact and the source is $6w_0^2/L^2$.

Choose $C_3$ large enough to dominate the negative cutoff error, take $\epsilon$ sufficiently small so $\Psi$ is uniformly close to one and positive, and finally take $L$ sufficiently large. The magnetic energy rescales by $\Psi^{-16/7}$ and had a spare factor in §§2–3. The scalar constraint margin is strictly positive throughout $\rho<6$ and zero beyond, with the same interpretation on the replacement. Near its outer boundary the square root is a smooth positive factor times $w_0$. This proves that [the one-spectator velocity](spin-pair.md#4-the-gravitational-constraints-with-one-spectator) solves all the constraints smoothly, with zero initial electric field. All changes to the spherical data in (7) and the velocity are supported as in (2). The comparison uses $N=1$, $\sigma=0$, $\Psi=1+\lambda U$, zero curvature for the form field and the corresponding scalar root.

## 5. Cost, readings and outward expansion

Near infinity the leading $1/r$ term for $r=L\rho$ in each of the nine scaled directions is $(4/7)\lambda A_* L/r$. The transverse ADM integral traces all nine of these, with the derivative of the normal component canceling one. Thus
$$
       \mathcal M=\frac87\lambda A_* L,\qquad
       \ell=L\int_{-1}^1(1+\lambda(C_2-F(0)-v^2))^{2/7}dv
                                      +O_{\epsilon,M}(1).
$$
The latter uses a line in the central product and drops the fixed end corrections. This proves (1). The metric in the axial direction on the unreplaced portion also gives a distance of order $L$ between the ends. A shortcut through a trace can save only a bounded axial interval at fixed width. More explicitly extend a clipped axial coordinate, constant over each trace and beyond it, along the product between them. It is Lipschitz with bound independent of $L$ by (7) and gives the corresponding distance lower bound.

For $W+h\ll R\ll L$, remove the inward polar cap of fixed sufficiently large cylindrical radius on the coordinate sphere at distance $R$ from either tip. On the rim $A=1$ and $\int\Theta=1$ in either case with the chosen azimuth. Stokes gives exactly the opposite fluxes $\pm\int_Q b_\beta$ for each two-cycle $Q$. These measurements can also have the excision radius growing with ratio to $R$ tending to zero. The local proper sizes outside the fixed region are comparable to coordinate sizes. The return field in the first family and all cap topologies are unchanged.

The full cylinder $x>x_c$ has outward mean curvature
$$
          \frac{e^{6\sigma}}{N\Psi^{2/7}}
              \left(\frac1x+\frac{16}{7}\partial_x\log\Psi\right)>0
$$
for small $\epsilon$ since $|x\partial_x P|$ is bounded. Its tangential velocity trace vanishes. Thus the [compact tangency comparison](spin-cylinder.md#4-constraints-readings-and-null-expansions) survives. The [checks](checks/spin_dilution.py) verify the scalar, warp, area and normalization identities.

The order of choices is essential. At fixed $\epsilon$ the return region, the large change of internal size, the taper length and the inner profiles are chosen before taking $L$ large. None of their sizes needs a uniform bound as $\epsilon$ decreases. In particular the small asymptotic cost does not imply small local excursions of the compact metric everywhere.

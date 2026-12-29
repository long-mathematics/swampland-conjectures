# A bent magnetic pair with an open side toward the detector

**29 December 2026.** This is a construction of smooth initial data for the [single-receiver test](bent-signal.md). Use the two [spin traces](spin-return.md), with either $\beta=(H-A)/32$ or $\beta=tA$ and a fixed flat difference $\chi$. We exhibit a common sufficiently large asymptotic compactification and arbitrarily long pairs, with the following additional properties.

1. Away from a fixed-radius tube and a sector behind it, the metric, velocity and field strength agree exactly with the [weak spherical comparison](spin-escape.md#1-the-spherical-comparison-and-its-equations). The disagreement lies in the bent sets of [the light-front bound](bent-light.md#3-a-bent-cylinder-that-stays-out-of-causal-contact).
2. In the middle at large distances small compared with the length the limiting external metric is a cone of angle strictly below $2\pi$, times flat longitudinal factors. In particular the defect in angle is present in the flight region.
3. Both ends bound separately, with the same punctured fluxes as before. The core has a fixed transverse size and the axial transition in the exterior field near each tip can be taken of order $\sqrt L$ for axial half-length parameter $L$. The ADM mass per unit spectator length grows linearly in $L$.

The geometry is smooth even though a limiting cone is used. The curvature estimates below ensure the full classical constraint equations with just one spectator. We allow an interior topology change in the spatial filling. We make no dynamical topology change.

## 1. Coordinates and constants

First work at a reference scale. Restore length $L$ in [the bent coordinates](bent-light.md#3-a-bent-cylinder-that-stays-out-of-causal-contact), writing $r$ for normal-plane radius, $z$ for arclength along the axis and
$$
                         \kappa=K_0\lambda/L .
$$
The three Euclidean coordinates are
$$
 X_1=r\sin\phi,\qquad
 Y=(\cos(\kappa z)-1)/\kappa+r\cos\phi\cos(\kappa z),\qquad
 Z=\sin(\kappa z)/\kappa+r\cos\phi\sin(\kappa z).
$$
Use this chart on $0\le r\le 2L$, $|z|\le3L$ and a neighborhood. The Euclidean axial length factor is $C=1+\kappa r\cos\phi$. All modifications are supported in the displayed range. Use the regular Euclidean metric and the spherical comparison outside. Let $\rho^2=(X_1^2+Y^2+Z^2)/L^2$.

Fix $K_0$ by the light-front bound. We will take
$$
                   \lambda=A\delta
$$
with $A$ sufficiently large and fixed, then $\delta>0$ sufficiently small. In particular $K_0\lambda$ is very small. All cutoff shapes below are fixed independently of these choices. Constants in error estimates can depend on those shapes and $K_0$. The final common scale and then $L$ can be chosen last.

Choose an even smooth angular function $J\ge0$ of average one, supported in $\cos\phi<-1/2$, nondecreasing on $[0,\pi]$. Take it positive near $\pi$ and with a flat exponential turn-on at the edge of the support, so each fixed derivative is bounded by a constant times $J^{1-\eta}$ for every fixed $\eta>0$. Put
$$
  D(z)=\delta\,\zeta(z/L),\qquad
  N(r,z)=1-D(z)\mu(r).
$$
Here $\zeta$ is one through $|z|=2L$, zero from $3L$ on, in the indicated scaled argument. The function $\mu$ decreases smoothly from 1 to 0 on $[0,1]$, with $-\mu'>0$ on $(0,1)$, $\mu=1-c r^2$ near zero for some $c>0$ and $\mu=0$ beyond one. Use a flat exponential tail near one. Thus $\mu\le C_*|\mu'|$ on $[1/2,1]$.

## 2. The exterior before the conformal factor

On $r\ge1/2$ use the nine-dimensional transverse metric
$$
       \bar h=N^2dr^2+f^2d\phi^2+C^2 dz^2+g_X,\qquad
       f=r\,a,\qquad a=1-D J(\phi)(1+B_0\kappa r)\eta_1(r/L).        \tag{1}
$$
Take $B_0=10$, and $\eta_1=1$ through $r=L$, zero from $2L$ on. These are smooth nonnegative cutoffs bounded by one. All three length factors divided by their Euclidean values are bounded above and away from zero. Where $r>1$ and $J=0$ the metric is Euclidean times $X$.

Here is a lower bound for the scalar curvature. Half the scalar is
$$
 \begin{split}
 \mathcal R(\bar h)/2={}&
     -\frac{f_{rr}}{fN^2}
     +\frac{N_r}{N^3}\left(\frac{f_r}f+\frac{C_r}C\right)
     -\frac1{fC}\left(\frac{f_r C_r}{N^2}
                          +\partial_\phi(C_\phi/f)\right)\\
 &-\frac1{C^2}\left(\frac{N_{zz}}N+\frac{f_{zz}}f+
                                      \frac{N_z f_z}{Nf}\right).    \tag{2}
 \end{split}
$$
This follows by adding the three sectional curvatures of the diagonal three-metric, using $C_{rr}=C_z=N_\phi=0$. The second line costs at most $C_*\delta/L^2$. For $r\le L$ we have $-f_{rr}=2B_0\kappa D J$ and
$$
     \frac{f_r C_r}{N^2}+\partial_\phi(C_\phi/f)=
       \kappa\left[\cos\phi\left(\frac{f_r}{N^2}-\frac1a\right)
                         +\sin\phi\,\frac{a_\phi}{a^2}\right].      \tag{3}
$$
The last term in brackets is nonpositive. On the support of $J$, $\cos\phi<0$, so the first is at most $1/a-f_r\le 4 D J$ for sufficiently small parameters. Off that support its positive part is bounded by $C_*D\mu$. The latter cost after division by $fC$ is absorbed by $N_r/(2r)$ for large $L$ by the choice of $\mu$. Also $f_r/f+C_r/C\ge 3/(4r)$ on $r\le1$. This proves, with a uniform positive $c_*$,
$$
      \mathcal R(\bar h)\ge
             c_*\left(\frac{N_r}{r}+\frac{\kappa D J}{r}\right)
                            -C_*\delta/L^2,\qquad 1/2\le r\le L .    \tag{4}
$$
For $L\le r\le2L$ the cost of all radial cutoff terms is $O(\delta/L^2)$ and we retain this lower bound with just its last term. This is why the small extra concavity in (1) is useful. Bending a pure cone without that term can give the wrong curvature sign.

## 3. Smoothness at the unreplaced axis and the inner collar

Write $\nu=1-D$ and use the angular coordinate
$$
      \theta=\frac{\phi-D\int_0^\phi J(p)\,dp}{1-D}.
$$
It has period $2\pi$ and positive derivative. The smooth polar coordinates at the axis use $\theta$. On $r\le1/4$ use
$$
          N^2 dr^2+\nu^2r^2 d\theta^2+C_i^2 dz^2+g_X .
$$
Here $C_i=1+\kappa r\,b(z/L)\cos\theta$, with $b$ zero through $|z|=3L/2$ and one from $7L/4$ on. Thus the whole middle is an exact product near the axis, and outside the end taper where $D=0$ the metric is Euclidean. Smoothness follows from $N-\nu=O(r^2)$ smoothly in $r^2,z$. At each fixed $z$ the inner two-disk has Gauss curvature $N_r/(rN^3)$, bounded below by a positive constant times $D$ through $r=1/2$.

For clarity, fix a radial smooth step $p$ from zero to one in $1/4<r<1/2$. On that annulus use
$$
   N^2dr^2+f_i^2\left(d\phi+(1-p)\frac{\theta_z}{\theta_\phi}dz\right)^2
        +\big((1-p)C_i+pC\big)^2dz^2+g_X,\qquad
        f_i=r(1-DJ(1+B_0\kappa r p)).
$$
At its inner edge the angular one-form is $d\theta/\theta_\phi$ and $f_i/\theta_\phi=r\nu$. At its outer edge this is (1).

Here and below the constants may be increased between estimates. On the unreplaced region $r\le1/2$ one has
$$
                \mathcal R(\bar h)\ \ge c_*D-C_*\delta/L^2           \tag{5}
$$
for large $L$. To verify the orders of the error terms, write the three-metric as a family of two-metrics $q$ with lapse $P$ and shift $W$ along $z$. With
$$
       S=\frac{\partial_z q-\mathcal L_W q}{2P},\qquad H=\operatorname{tr}_q S,
$$
the scalar curvature is
$$
 \mathcal R(q)-2P^{-1}\Delta_q P-|S|^2-H^2
                          -2P^{-1}(\partial_z-W)H .
$$
Here $\mathcal R(q)=2N_r/(rN^3)+O(\kappa D)$ by the explicit radial interpolation. On the inner disk the Laplacian of $r\cos\theta$ differs from its Euclidean value zero by $O(D)$ in smooth Cartesian coordinates. On the fixed annulus, where $b=1$, the planar metric differs from the Euclidean polar metric by $O(D)$ with two derivatives and $\theta-\phi=O(D)$ with the same derivatives. Where $b\ne1$ we have $D=\delta$, and even an $O(\kappa)$ error in $\Delta_q P$ is absorbed for sufficiently large $L$. The remaining terms have size $O(\delta/L^2)$ since the shift and the $z$ derivative of $q$ are $O(\delta/L)$ with their planar derivatives, and their next $z$ derivatives are $O(\delta/L^2)$. Use $\theta$ coordinates on the disk, where the shift is zero. This proves (5) including where $D$ tends to zero.

Use the fixed disk through $r_c=1/8$ and the [relative spin traces](spin-cylinder.md#3-an-exact-product-near-the-surgery) in the middle, with its smooth angle $\theta$. Take $h=\sqrt L$. The two traces can have their exterior disk faces at $z=\pm(L-2h)$ and run for fixed axial distances inward. Insert the long product of $P_{\rm core}$ with the intervening interval. In this step the inner disk has fixed positive curvature since $D=\delta>0$. Thus the replacement has a positive scalar minimum independent of $L$ before the conformal change.

## 4. Closing the curvature estimate

Use $U$ and $w_0$ of [the spherical comparison](spin-dilution.md#4-a-spherical-comparison-outside-a-slab), and set $\Psi=1+\lambda U(\rho)$ except in the inner collar and replacement. In these coordinates $\rho<5$ on the entire modified region, for small parameters. There
$$
        U=C_2-\frac{r^2+2h_0(z)/\kappa+2r h_0(z)\cos\phi}{L^2},
                \qquad h_0(z)=\frac{1-\cos(\kappa z)}{\kappa}.
$$
In particular $|h_0|\le C_*\kappa L^2$. We continue to write $U$ for the function after the modifications below.

On $1/2\le r\le L$,
$$
 \left|\Delta_{\bar h}U+\frac6{L^2}\right|
       \le C_*\left(\frac{\delta}{L^2}+
                \frac{\kappa D}{r}(\mu+J+|J'|)+\kappa N_r\right).   \tag{6}
$$
For verification, the difference from the Euclidean Laplacian on a function of the three coordinates is
$$
 \begin{split}
 &(N^{-2}-1)\big(U_{rr}+(1/r+C_r/C)U_r\big)
            +(a_r/a-N_r/N)U_r/N^2\\
 &+(a^{-2}-1)(U_{\phi\phi}+C_\phi U_\phi/C)/r^2
            -a_\phi U_\phi/(a^3r^2)+(a_z/a+N_z/N)U_z/C^2 .
 \end{split}
$$
Substitution gives (6). For the $N_r r/L^2$ term use support in $r\le1$. In $L\le r\le2L$ the error is $O(\delta/L^2)$.

The $|J'|$ term in (6) requires a little care near the angular edges. Where $J'$ is nonzero and away from $\pi$, (3) contributes a **positive** term of order $\kappa D|\sin\phi\,J'|/r$ to scalar curvature. Near $\pi$ the ratio $|J'|/J$ is bounded because $J>0$ there. Thus the angular errors in (6) times $\lambda$ can be absorbed using the retained sign in (3) and (4). The $\mu,N_r$ errors are absorbed as in §2. Only $O(\lambda\delta/L^2)$ errors remain.
On $r\le1/4$ replace $r^2+2r h_0\cos\phi$ by $b(z/L)(r^2+2r h_0\cos\theta)$ and interpolate to the original expression on the fixed annulus using $p$. Where $b=1$, the difference of $\Delta_{\bar h} U$ from $-6/L^2$ is bounded by
$$
                           C_*(\kappa D+\delta/L^2).
$$
Indeed in the inner Cartesian coordinates and on the annulus the planar metric and angular substitution have errors $O(D)$, including their planar jets. The first two planar derivatives of the nonconstant terms of $U$ are $O(L^{-2}+\kappa)$. The axial derivatives cost $O(1/L)$ and $O(1/L^2)$, with the shift and planar-metric derivative bounds of §3. Products involving first planar derivatives of the shift cost at most $O(\delta/L^2)$ when paired with an axial derivative. The same estimates follow by taking the divergence in the lapse and shift coordinates. Where $b\ne1$ all Laplacian errors are $O(\kappa+L^{-2})$ and $D=\delta$. Thus (5) absorbs these errors after multiplication by $\lambda$, apart from $O(\lambda\delta/L^2)$ where $D$ can vanish. On the replacement continue the inner function of $z$ using the product coordinate and a smooth extension of $z$ across each fixed trace. Its Laplacian is $O(1/L)$ there by fixed geometry.

Use $g=d\xi^2+\Psi^{4/7}\bar h$ before an overall scale change. The scalar is
$$
                \mathcal R(g)=\Psi^{-4/7}
                    \left(\mathcal R(\bar h)
                         -\frac{32}{7}\frac{\lambda}{\Psi}
                                      \Delta_{\bar h}U\right).
$$
Combining (4)–(6), choose $A$ large enough for the positive term proportional to $\lambda/L^2$ to dominate all $C_*\delta/L^2$ losses. Then take $\delta$ small enough for the previous absorptions, and $L$ large. In the modified region the margin is strictly positive. For $1/2\le r\le L$ it is bounded below by a constant times
$$
             N_r/r+\kappa D J/r+\lambda/L^2 .                      \tag{7}
$$
On the unchanged sphere comparison the scalar is the prescribed nonnegative multiple of $w_0^2$, so the nonnegative square root is smooth. These choices are compatible. In obtaining the $O(\delta/L^2)$ errors independent of $A$ one uses only $K_0\lambda\ll1$. The errors absorbed by taking $L$ large in the fixed inner disk may depend on the already fixed $\delta,\lambda$.

## 5. Concentrating the return field

On the replacement use the [cap fields](spin-return.md). On the remaining space use the potential $b_\beta\wedge A_m\Theta$ plus the flat difference $\chi$, with
$$
             A_m=A_0(r)D_L(r,z)\chi_0(r/L).
$$
Use the steps and taper of [the cylinder](spin-cylinder.md#2-prescribing-a-smooth-scalar-margin) with $h=\sqrt L$. Choose $A_0$ a step from zero to one on a compact subinterval of $0<r<r_c$. Use a closed angular one-form $\Theta$ of integral one. Take it equal to $d\theta/(2\pi)$ near the disk and equal, from $r=1/2$ on, to a fixed smooth multiple of $d\phi$ supported in $J\ge c_0>0$. Interpolate by the differential of a radial cutoff times the periodic primitive of the difference, in a fixed annulus between the disk and $r=1/2$. This is needed only for $|z|<2L$, where the angle change is independent of $z$. Outside the chart the magnetic potential is zero. Smoothness at the ordinary axis uses $A_0=0$ there.

The curvature $G=b_\beta\wedge d A_m\wedge\Theta$ is closed and square zero. It glues with its character and spin data as in the original traces. For $r\ge1/2$ on its support we have $r\le L/2$, $D=\delta$, $J\ge c_0$, and
$$
           |G|^2\le C_*/(L r^2),\qquad
              \mathcal R(g)\ge c_*\kappa\delta/r .
$$
The first estimate uses the step width at least a constant times $\sqrt L$ and the angular norm $O(1/r)$. At smaller radius carrying magnetic energy the fixed inner margin suffices, including both traces. Hence a single sufficiently large overall rescaling $B^2g$ gives strict scalar domination on the support for every large $L$ and both families. The scalar scales by $B^{-2}$ and magnetic energy by $B^{-8}$. Use zero initial electric field and [the one-spectator velocity](spin-pair.md#4-the-gravitational-constraints-with-one-spectator), with the same sign of the square root as the comparison. This solves the constraints, with smooth root also at the outer edge where $w_0$ vanishes.

The fixed asymptotic internal metric is $B^2g_X$. The construction is the same double of the two traces with the same spin division and ordinary character. The angular change near the axis is a smooth disk-coordinate choice, equal to the ordinary one outside the taper. It gives the product end identification by using $\theta$ near zero and interpolating the two increasing angular lifts along a radial collar. Intermediate end spheres in the tube coordinates with $\sqrt L\ll R\ll L$, punctured on the inward side at $1\ll r_{\rm hole}\ll R$, have exterior flux $\pm\int_Q b_\beta$ by Stokes. They are uniformly comparable in size to the corresponding coordinate spheres up to the fixed overall rescaling. The leading mass in the units of [the cost calculation](spin-dilution.md#5-cost-readings-and-outward-expansion) is $(8/7) B \lambda A_* L$ from the unchanged far exterior. An axial line in the product has length comparable to $BL$.

All disagreements with the spherical data are inside $r\le2L$, $|z|\le3L$ and either $r\le1$ or $\cos\phi\le-1/2$, under the exterior identification. One may enlarge the first radius slightly to include a collar. A flat three-form can differ on the common region, with no effect on the classical metric or characteristics. This is exactly the support geometry needed for [the escape test](bent-light.md).

[Checks](checks/bent_metric.py) contract the Ricci tensor, verify (2), (3), the Laplacian difference and the inner disk curvature. They do not certify the analytic estimates or physical interpretation.

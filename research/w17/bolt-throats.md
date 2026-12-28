# Two separate throats and no common initial barrier

**Vacuum construction.** The [rotating data](bolt-data.md) have isolated circle fixed points, so taking the CHL quotient directly would create singularities. A pair of explicit harmonic factors opens complete ends at the two poles. The quotient is then free in six noncompact dimensions for every odd $J$ coprime to the CHL order. For sufficiently large separation no compact weakly outer trapped surface can cross the middle on the initial slice. Small enclosing surfaces at each individual end do have negative outward expansion.

Here a compact surface means a smooth closed embedded hypersurface of the spatial data. With noncompact parallel spectators, the per-unit-volume statement uses translation-invariant surfaces and applies to the compact transverse section. One may alternatively compactify the spectators for this test, allowing all compact surfaces in the product. The outer normal is taken toward the original KK end, for surfaces bounding a region away from that end. No event-horizon conclusion is assumed.

## 1. Exact Green factors

Use $h$ and $K$ of [the rotating data](bolt-data.md#1-no-matter-fields-or-time-shift). Write
$$
  u=r-R,\qquad s_\pm=r-m\mp dx=u+d(1\mp x),\qquad
             U=1+\frac{b}{s_+}+\frac{b}{s_-},\qquad b>0 .
$$
Delete the two poles and use $\widehat h=U^2 h$, still at zero extrinsic curvature. The two-dimensional operator on invariant functions is
$$
       \Sigma\,\Delta_h f=\partial_r(\Delta f_r)+\partial_x((1-x^2)f_x).
$$
In particular
$$
      \Sigma\,\Delta_h s_\pm=2s_\mp,\qquad
      \Sigma\,|\nabla s_\pm|^2=s_+s_- .
$$
It follows that $\Delta_h U=0$ and the four-dimensional conformal formula gives $\mathcal R(\widehat h)=-6U^{-3}\Delta_h U=0$. The length ratios giving the KK connection in (1) of [the data](bolt-data.md) are unchanged.

Near a pole, writing $\theta_i=\theta$ or $\pi-\theta$ and $w^2=2u/d$, squared distance to leading order is $D(w^2+\theta_i^2)$. The corresponding $s_i$ has leading term $d(w^2+\theta_i^2)/2$. Thus $s_i\sim \rho_i^2/(2Y)$ for $h$ distance $\rho_i$ to the pole. Inverting the radial variable as $\widehat\rho_i=2bY/\rho_i$ gives a complete asymptotically Euclidean four-dimensional end on the cover. Indeed the relative errors in normal coordinates are $O(\rho_i^2)$ with corresponding differentiated bounds by the even polar expansion. Sufficiently small $\rho_i$ spheres have strictly negative mean curvature toward the original KK end, since in this end that normal points to decreasing $\widehat\rho_i$. There is one such region at each pole.

Multiply by the fixed Ricci-flat K3 and two flat spectator directions. Divide by $g$ on the K3 together with translation by $2\pi/p$ on $y$ at fixed $\phi$, for $p=5,7$ and $p\nmid J$. On the cover the only remaining nontrivial stabilizer of $K$ is of order $J$. Thus the action is free. At each opened end its angular action on $S^3$ has weights $(1,-J)$, with both prime to $p$. There is no collapse to an orbifold point. The spin lift is periodic along the original circle because $J$ is odd and the K3 lift can have order $p$. The elementary shifted four-form test with zero flux also holds. On the cover the tangent bundle is stably pulled back from K3 since $\mathbb R^2\times S^2$ is stably parallelizable. Thus $w_4=0$ there, and transfer for the odd covering degree gives $w_4=0$ downstairs. For a spin bundle this means $p_1/2$ is twice an integral class. The main end has exactly the specified CHL asymptotics. The two other ends are noncompact. This is a classical throat construction and makes no assertion of a compact microscopic core.

At the main end $U=1+2b/r+O(r^{-2})$. In reduced Newton units the mass parameter $G_4 M$ in (3) of [the data](bolt-data.md#2-length-mass-and-the-local-cone) becomes $m/2+3b$. Indeed the new $1/r$ perturbation is $4b/r$ in each of the four base directions. The external divergence minus trace gradient adds $12b\,\hat r/r^2$. For the product use the physical compact volume after quotient in the Newton constant.

Measure separation outside $s_\pm<s_0$ at fixed $s_0>0$. For fixed $b,J,Y,s_0$ it is asymptotic to $2R$. The lower bound follows from $z=rx$ as before since $U\ge1$ and $z=\pm R+O_J(s_0)$ on the two cuts. For an upper bound use the part of the bolt between the cuts. In $x$ its extra length from each term $b/s_i$ is at most
$$
     \frac{bR}{d}\int_{-1+s_0/d}^{1-s_0/d}
              \frac{dx}{(1\mp x)\sqrt{1-x^2}}=O_{J,b,s_0}(\sqrt R).
$$
Hence the limiting mass-to-length ratio is unchanged. The KK orbit radius here is at most $Y(1+2b/s_0)$.

## 2. Localization of any weakly outer trapped surface

Fix $b,J,Y$ and let $R$ grow. The following argument does not presume rotational symmetry of a putative trapped surface. Its outward mean curvature would be nonpositive since the data are time symmetric.

**First bound.** On a level $u>0$ the outward mean curvature, including the compact product directions, is
$$
   U^{-1}\sqrt{\frac{\Delta}{\Sigma}}
     \left(\frac{r}{\Sigma}+\frac{u+d}{u(u+2d)}
                                      +3\,\frac{U_r}{U}\right).
 \tag{1}
$$
Only the three tangential base dimensions are conformally scaled. Since $-U_r\le2b/u^2$ and $(u+d)/(u(u+2d))\ge1/(2u)$ this is strictly positive at $u\ge 12b$. An outer touching argument at a maximum of $u$ gives $u<12b$ throughout the surface. Here a point beyond the maximum is connected to the main end along increasing $r$.

**Second bound.** There can be no point with $x=0$. Otherwise
$$
                   f=u-64b x^2
$$
has a nonnegative maximum on the surface. This maximum must lie in $|x|<1/2$ by the first bound. We check that the trace of $\nabla^2 f$ in every hypersurface tangent plane there is strictly positive when $0\le u\le12b$ and $R$ is sufficiently large. This also covers $u=x=0$ where the ambient differential may vanish.

To see the uniform estimate, use the cover, scale lengths by $R$, and locally unwrap the noncollapsing angle $\beta=\phi-Jy$. In the metric $h/R^2$ take polar variables $w=\sqrt{2u/d},y$ at fixed $\beta$, together with $x,\beta$. The coefficients are smooth down to $w=0$ in regular Cartesian polar coordinates. In the limit $a/R\to1$, $d/R\to 1/J$, $D/R^2\to0$ the angular coefficient of $d\beta^2$ on the bolt would vanish. For this reason one must rescale the unwrapped coordinate as
$$
                          \zeta=Y\beta/(JR).
$$
Use the developed normal angle $\psi=y+\beta/J$, so $d\phi=Jd\psi$ and $d\tau=Yd\psi-Rd\zeta$. In this frame
$$
 \frac{\eta}{R}=(Y/R+(a/R)JS)d\psi-d\zeta,\qquad
 \frac{\chi}{R^2}=J(P-D)d\psi/R^2+(a/R)d\zeta .
$$
All rescaled coefficients now converge smoothly on a fixed small disk, uniformly on $|x|\le1/2$. More precisely the polar coefficient and radial coefficient agree at zero, the mixed angular terms vanish to order $w^2$, and the limiting $\zeta$ coefficient there is positive. The limit is a regular positive definite metric. On the disk $U=1+O_{C^2}(b/R)$ because $s_\pm/R$ are bounded away from zero. Also
$$
                         f/R=(d/R)w^2/2-64(b/R)x^2 .
$$
Since $u\le12b$ implies $w\to0$, the limiting Hessian of $f/R$ in the scaled metric has exactly two nonzero eigenvalues, both $1/(J(1-x^2))$ in the normal plane. All product directions add zeros. Thus the trace on a codimension-one plane is bounded below by a strictly positive constant in these units. In physical units it is bounded below by a constant times $1/R$.

At the maximum on the surface the tangential Laplacian is the ambient tangential Hessian trace minus $H\nu(f)$, where $H$ is the outward mean curvature. If $df\ne0$ then $\nu(f)>0$ since increasing $r$ at fixed $x$ exits toward the main end. At $u=0$ a nonnegative maximum here requires $x=0$ and $df=0$. In either case $H\le0$ contradicts the nonpositive tangential Laplacian. This proves the second bound. Replacing $x$ by $x-x_0$ and using a slightly wider compact band gives the same exclusion through any fixed central subinterval as $R$ grows.

In particular there is no connected compact weakly outer trapped surface joining the two sides, or enclosing the central apparatus, on this initial slice. This corrects the obstruction seen in [a different Green family](chl-barrier.md). No conclusion follows about future trapping, communication with a complete null infinity, or the physical production of these ends. The [symbolic checks](checks/bolt_data.py) include the rescaled angular identities.

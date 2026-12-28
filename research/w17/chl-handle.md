# Smooth eleven-dimensional data for the CHL readings

**Result in two-derivative supergravity.** Fix a [smooth spin core](chl-filling.md) and a finite set of [relative fluxes](chl-periods.md). There are one-ended initial data of arbitrarily large length parameter $L$ with the chosen exterior readings. They have no prescribed branes, matter regulators, boundary currents or singularities. The spatial metric and topology can be identical for every member of the finite set. Their geometrized ADM mass per spectator area is $m L+O(1)$ with $m>0$. The compactification, physical core profile in the interior and minimum transverse scale parameter are held fixed. Large compensating gravitational data are allowed in the core.

These are Lorentzian constraint data. No static solution, production process, long-time control or microscopic realization follows. In particular the absence of explicit sources is not by itself an identification of physical confined monopoles.

## 1. The exterior seed

Use two flat spectator coordinates $\xi_1,\xi_2$ along the putative magnetic ends. Write $s$ for a variable of period $2\ell$ and $\phi$ for a meridian of period $2\pi$. On an auxiliary two-sphere use $0\le\theta\le1$ from north to south. For the chosen $0<a<1/p$ let
$$
 h_3=ds^2+d\theta^2+f_o(\theta)^2d\phi^2,\qquad K=-f_o''/f_o .
$$
Set $f_o(0)=0$, $f_o'(0)=a$ and let $-f_o''$ be a smooth nonnegative interior bump of mass $1+a$ and mean $1/(1+a)$. Thus $f_o=a\theta$ near zero, $f_o=1-\theta$ near one and $f_o>0$ in between. In particular $K\ge0$ and $K$ is positive somewhere. The cone at the north pole is only an auxiliary device. Use the regular axisymmetric branch there.

Off a small north cap the spatial metric will be
$$
   g=d\xi_1^2+d\xi_2^2+u^4 h_3+g_X+Y^2(dy-A(\theta)d\phi)^2 .
 \tag{1}
$$
The K3 and circle have the mapping-torus identification of [the filling](chl-filling.md). The function $A$ is constant one near the north pole and zero near the south pole. Choose $A'$ supported in a fixed interior annulus. Use the closed four-form $F_b$ and dual seven-form $G_{7,b}$ of [the period calculation](chl-periods.md#3-the-secondary-period), both supported there. The exterior four-form is magnetic. The electric three-form on the slice is the spatial Hodge dual of the seven-form, up to the conventional sign and constant units. It has only $\xi_1,\xi_2,s$ legs. Indeed the seven-form spans the angular and internal volume, since $d\phi\wedge dy=d\phi\wedge(dy-A\,d\phi)$. Thus the momentum density vanishes by contraction with the magnetic form. The Bianchi and Gauss constraints hold pointwise.

In the conventions of [Gabella et al. (2.1)–(2.2)](https://arxiv.org/pdf/1207.3082v2#page=5), put $q_0=(2\pi\ell_{\rm P})^3$. In the scalar constraint the matter term is
$$
      {\cal E}_b=\tfrac12\left(q_0^2 |F_b|^2+q_0^4 |G_{7,b}|^2\right)
$$
with the form norm including the factorial. For example, the Einstein tensor contracted twice with the unit normal is one quarter of the sum of squared physical magnetic and electric norms. Kaluza–Klein reduction of the scalar curvature along the local circle gives
$$
 {\cal R}(g)=8u^{-5}(-\Delta_{h_3}+K/4)u
       -\tfrac12Y^2 u^{-8}|dA\wedge d\phi|_{h_3}^2 .
$$
Both $\mathcal E_b$ and the last term in absolute value are $u^{-8}$ times smooth bounded functions on the annulus, independent of $u$ and $s$. Each form has two angular legs, and the other covectors have fixed internal metric after the shear. The K3 dependence of the harmonic representatives need not disappear.

Choose a smooth nonnegative angular cutoff $B_0$ equal to one on the closed support of $A'$ and supported away from both poles. Let $\beta=M B_0^2$ with constant $M$ strictly greater than the largest of the sums
$$
          u^8{\cal E}_b+\tfrac12Y^2 |dA\wedge d\phi|_{h_3}^2
$$
over all positions and all chosen $b$. We solve, off the puncture $P=(0,1)$,
$$
    {\cal L}u:=(-\Delta_{h_3}+K/4)u=\tfrac18\beta u^{-3},
          \qquad u\sim\sqrt L/\operatorname{dist}_{h_3}(\cdot,P).
 \tag{2}
$$
This makes $\mathcal R(g)-\mathcal E_b$ nonnegative with smooth nonnegative square root. The choice of $\beta$ is common to the entire family.

## 2. Size estimates

Let $\nu^2>0$ be the first eigenvalue of the regular angular operator $-\Delta+K/4$. Positivity follows by integration since $K\ge0$ is nonzero. On invariant functions this is a smooth elliptic problem on an ordinary sphere. Near each pole $f_o$ is a constant multiple of Euclidean radius, so its logarithmic derivative is the ordinary polar one. Globally one can use a smooth round-ended reference metric of revolution with density ratio $f_o/f_{\rm ref}$, smooth and strictly positive. The ground state is positive everywhere. The Green function $G$ on the infinite cylinder, normalized to $1/r$ at $P$, satisfies
$$
  G=1/r+D+O(r)\quad(r\to0),\qquad
  G=c_1 e^{-\nu |s|}\varphi(\theta)+O(e^{-\nu_1 |s|})
       \quad(|s|\to\infty)
$$
for positive $c_1,\varphi$ and a larger exponent $\nu_1$. These follow from flatness at the pole, the maximum principle and the angular eigenfunction expansion, with any fixed number of derivatives on the distant strips.

Fix a large parameter $T$ and choose $\ell$ by $L e^{-2\nu\ell}=T$. Write $u_0=\sqrt L\sum_{j\in\mathbb Z} G(s+2j\ell,\theta)$. As in [the conical handle estimate](handle.md#2-the-two-scales), the regular correction $v=u-u_0$ exists uniquely with
$$
         0\le v\le C M T^{-3/2}e^{-\nu(\ell-|s|)}
                    \qquad (|s|\le\ell).
 \tag{3}
$$
Indeed $0$ and $\mathcal L^{-1}(\beta u_0^{-3}/8)$ bound the compact fixed point map on the regular periodic cylinder. The source is zero in a neighborhood of $P$. Uniqueness follows from the sign of the difference equation. The upper source is bounded by $C M T^{-3/2}e^{-3\nu(\ell-|s|)}\varphi$. Inverting on the ground mode gives (3) by periodic convolution. Bounds on a fixed number of derivatives on strips away from $P$ follow by the interior estimates after rescaling by the local size of $u_0$. In particular near the north axis
$$
   \lambda(s)=u(s,0)^2\asymp L e^{-2\nu |s|},\qquad
   \frac{u(s,\theta)^2}{\lambda(s)}=1+O(\theta^2).
 \tag{4}
$$
The ratios of fixed-order $s$ derivatives of $\lambda$ to $\lambda$ are uniformly bounded. The even expansion in $\theta$ has uniformly bounded smooth coefficients. We take $T^2$ large compared to $M$, and later increase $T$ by a fixed amount if necessary.

## 3. Replace the auxiliary cone

Give the $s$ circle the new parameter $\tau$ with $d\tau=\lambda(s)\,ds$, and write $R=\lambda(s)\theta$. The outer core radius variable is $r=R-c$, where $f(r)=a(r+c)$ from $r_0$ on. In a fixed collar about $R_0=r_0+c$ the $(s,\theta)$ metric and meridian coefficient in (1) are
$$
 g_2=w^2\left[d\tau^2+(dR-\gamma R\,d\tau)^2\right],
 \quad F_o=aRw,\quad
 w=u(s,\theta)^2/\lambda(s),\quad
 \gamma=\lambda'(s)/\lambda(s)^2.
$$
Here $F_o$ is a length, with metric coefficient $F_o^2$. By (4), $w=1+O(\lambda^{-2})$ and $\gamma=O(\lambda^{-1})$ with the same bounds through two derivatives in the collar coordinates. We take $T$ large so this whole collar is in the region $A=1$, $f_o=a\theta$, $\beta=0$. In particular the metric (1) is scalar flat there.

First change only the length $F_o$ to $F_o\eta(R)$, with
$$
             \eta(R)=\frac{f(R-c)}{aR}
$$
on a collar where $H=1$ in [the core metric](chl-filling.md#2-change-the-filling-slope). This is the identity for $R\ge R_0$. The circle $y-\phi$ is locally untwisted here. By the one-dimensional fiber curvature formula, with derivatives on $g_2$, the change in scalar curvature is
$$
 -\frac2\eta\left[
    |\nabla R|^2(\eta''+2\eta'/R)+
    \left(\Delta R+2\langle\nabla\log F_o,\nabla R\rangle
                         -2|\nabla R|^2/R\right)\eta'\right].
 \tag{5}
$$
The first parenthesis is $-j(R-c)/(aR)$ and its coefficient is $1+O(T^{-1})$. The second parenthesis is $O(T^{-1})$. Moreover
$$
       \eta'=\frac1{aR^2}\int_R^{R_0} t\,j(t-c)\,dt .
$$
Hence $\eta'/j$ is bounded on the inner side and extends smoothly to $R_0$ from below. For the prescribed exponential tail put $z=R_0-R$. The numerator divided by $j(R-c)$ equals
$$
    z^2\int_0^\infty e^{-v}
           \frac{R_0-z/(1+zv)}{(1+zv)^2}\,dv ,
$$
with smooth right derivatives of every order at $z=0$ by exponential domination. Thus (5) is $j$ times a smooth positive factor up to the edge from inside. Its square root extends smoothly by zero outside.

On a smaller fixed subannulus, still in $H=1$, bounded away from $r_0$ and with $j>0$, interpolate by a fixed cutoff to the exact product of $d\tau^2$ with the core and flat spectators. The two metrics are $O(T^{-1})$ close in $C^2$ there, and the product has a fixed strictly positive scalar lower bound. Hence this interpolation also has strictly positive scalar curvature for sufficiently large fixed $T$. Use the whole unchanged interior of the spin core on the inside. In particular the gluing does not replace a collapsing K3 fibration by an assumed smooth polar axis. All the lens replacements of [the filling](chl-filling.md#3-round-lens-boundaries-with-spin-fillings) occur in the unmodified product region.

The resulting spatial topology is
$$
 \mathbb R^2_\xi\times
 \left[(S^1_s\times Z)\setminus
             (\{s=0\}\times B_y\times\{\mathrm{south}\})\right] .
$$
Here and below the end count is taken transverse to the spectators. Reparametrization of the collar with $s$ just moves the seam inside product collars. Both spatial field strengths vanish in this whole operation. Their potentials glue as in the period calculation, with no $ds$ term produced since they are independent of the collar radius there.

## 4. The remaining constraints

Use the following extrinsic curvature, written as a covariant tensor on the slice.
$$
     {\cal K}_b=k_b(d\xi_1^2-d\xi_2^2),\qquad
     k_b=\sqrt{({\cal R}(g)-{\cal E}_b)/2}.
$$
Sections 1–3 prove smoothness, including across the edges of all scalar-curvature supports. It is trace free and divergence free since the spectators are parallel and $k_b$ is independent of them. Its squared norm is $2k_b^2$. Hence
$$
      {\cal R}(g)+({\rm tr}\,{\cal K}_b)^2-|{\cal K}_b|^2={\cal E}_b
$$
and the momentum constraint holds with vanishing matter momentum. This gives smooth constraint data for the bosonic theory. The finite family uses identical spatial geometry, while the extrinsic curvature can change with $b$. No time-reflection symmetry is imposed.

By reflection, the section $s=\ell$ is totally geodesic in the spatial metric. The gluing may be chosen reflection invariant by using just $R$ in the cutoffs and (4) in the changes of coordinates. The trace of $\mathcal K_b$ on that section vanishes, so both initial null expansions are zero. The section is nonseparating. This calculation does not prove stability or an event horizon. Orienting the two ends of the cylinder after cutting this section gives opposite exterior periods. They persist on every constant $s$ section away from the puncture, with an exterior meridian of fixed physical radius in the flat collar, and the net reading at the asymptotic end is zero. In the exterior the fields vanish in a whole angular neighborhood of the asymptotic pole.

## 5. A positive coefficient for a large deficit

At the asymptotic pole (1) is an exact product with the flat spectators and the vacuum compactification. Inversion at radius $r$ by $L/r$ and the three-dimensional ADM formula give, in units of the six-dimensional Newton constant times mass per spectator area,
$$
  {\cal M}=2 L D+O(T+M/T).
 \tag{6}
$$
Indeed the images in the regular part contribute $O(L e^{-2\nu\ell})$ to the mass and (3) contributes $O(M/T)$. The core replacement has changed no metric coefficient at this end. The length of a fixed interior line along the $s$ circle is
$$
      \int_{-\ell}^\ell\lambda(s)\,ds
               =L\left(\int_\mathbb R G(s,0)^2ds+o(1)\right).
$$
This follows by dominated convergence using (4). The coefficient is positive and finite. This length is an intrinsic length on the product core. Equation (6) does not give the minimum cost of fixing a pair of external particles a specified distance apart.

Small-deficit differentiation would be inadequate here. We show directly
$$
                   2D\ge \frac\pi4\log(1/a)>0 .
 \tag{7}
$$
Use the scalar-flat infinite-cylinder metric $G^4 h_3$ off its auxiliary axis. The axis contribution is related to [Gabach Clément (16)–(23)](https://arxiv.org/pdf/1201.4099v1#page=7). We give the boundary calculation as the two missing ends here have different asymptotics from regular asymptotically flat punctures.

Map the strip to $\rho>0$ by
$$
       \zeta=s+i(1-\theta),\qquad z+i\rho=-\frac\pi2\coth(\pi\zeta/2).
$$
The pole goes to infinity with leading term $-1/\zeta$. The north boundary maps to the interval $(-\pi/2,\pi/2)$, and the regular axis maps to its exterior. Put
$$
     U=\log\frac{\rho}{G^2 f_o},\qquad
     \alpha=\log\frac{\rho}{f_o|d(z+i\rho)/d\zeta|}.
$$
Then $G^4 h_3=e^{2\alpha-2U}(dz^2+d\rho^2)+\rho^2e^{-2U}d\phi^2$. Directly, $\rho/|d(z+i\rho)/d\zeta|=\sin(\pi\theta)/\pi$. Thus the trace of $\alpha$ is $\log(1/a)$ on the interval and zero on the rest of the axis. At infinity, with $R_\infty=|z+i\rho|$,
$$
      U=-2D/R_\infty+O(R_\infty^{-2}),\qquad
      \alpha=O(R_\infty^{-2})
$$
with derivative estimates. At either missing point the distance $d$ to the point is comparable to $e^{-\pi |s|}$, $\alpha$ is bounded and $U=(1-2\nu/\pi)\log d+O(1)$. Their gradients are $O(1/d)$ there by the angular estimates and the formula for $\alpha$.

With $\Delta_2$ the flat $(z,\rho)$ Laplacian and $\Delta_3=\Delta_2+\rho^{-1}\partial_\rho$, the warped circle formula gives
$$
     0=-2\Delta_2\alpha+4\Delta_3 U-2|\nabla U|^2 .
$$
Integrate against the Euclidean three-volume $dV=2\pi\rho\,d\rho\,dz$. The balls about the missing points contribute vanishing boundary terms, since the gradients are $O(1/d)$ and $\alpha$ is bounded. The regular parts of both axes give no weighted normal flux. At infinity $\int\Delta_3 U\,dV=8\pi D$. Integrating the $\rho$ weight by parts gives $\int\Delta_2\alpha\,dV=2\pi\int\alpha(0,z)\,dz$. Therefore
$$
         2D=\frac1{8\pi}\int |\nabla U|^2 dV+
                       \frac\pi4\log(1/a),
$$
as required. This identity is for the auxiliary Green problem, so no limiting positive mass theorem for singular spin metrics is needed.

## 6. Remaining risks

The large central deficit and the trace-free extrinsic curvature can drive rapid evolution. The compact handle can in principle be hidden from an asymptotic observer. The spatial integral of the form energy is only $O(1/T)$ at fixed profiles by integrating $u^{-2}$ on the angular annulus. The linear mass coefficient belongs to the geometry. A proof of a physical string tension, accessible endpoints or quantum completeness cannot be obtained by equating these two quantities.

The [symbolic checks](checks/chl_handle.py) test the collar, field scaling, momentum constraint, conformal map and mass coefficients. The claim here is confined to smooth classical data with specified boundary topology. The [period argument](chl-periods.md) separately records the extra assumptions needed to equate exterior fluxes with physical charge characters.

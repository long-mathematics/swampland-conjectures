# One asymptotic compactification for unbounded odd slopes

**Classical result.** Fix the Ricci-flat mapping torus $B_y$ of [the CHL construction](chl-filling.md), including its metric, spin lift and vanishing three-form vacuum value modulo integral shifts. For each odd $J\ge3$ coprime to $p$, and for each of the finite test shifts of [the slope argument](chl-slopes.md), there are smooth constraint data with that **same** asymptotic vacuum. The interior sizes may depend on $J$. Outside a compact region for each experiment the metric has a spherical four-dimensional description. The restoration of the internal size can have arbitrarily small mass divided by radius on every sphere of this exterior. Each outgoing radial null ray from its initial slice escapes to arbitrarily large radius with infinite affine length. The time-reversed statement holds there as well.

**Visibility warning.** For sufficiently large slopes the [inner barrier](chl-barrier.md) has strictly negative outer expansion. The theorem does not connect the central experiment to this exterior by a causal curve. It controls the asymptotic vacuum and the restoration shell alone. For related questions about large moduli excursions see [Sen](https://arxiv.org/pdf/2506.13876v2) and [Draper and Farkas](https://arxiv.org/pdf/1901.00515v1).

## 1. Expose a round vacuum exterior

Start from the [free link construction](chl-free.md). Use the chosen vacuum metric $g_B$ as reference, with any fixed $Y>0$. Positivity of the deformed two-plane cap there requires no large lower bound on $Y$. Choose $T$ large and then a fixed overall scale $H\ge1$ sufficiently large for this slope and the finite flux family. Thus the inner compact metric in the southern product region is $H^2 g_B$. Use physical flat spectator coordinates. Near the asymptotic pole the only other block of the spatial metric is three-dimensional, and both form strengths vanish. All exterior changes below occur in this region. In particular they leave both end fillings, the central development, the topology and the flux periods unchanged.

After factoring out $(HL)^2$ and inverting in normal coordinates at the pole, write the three-metric for large Euclidean radius $x$ as
$$
     g_{\rm old}=F_0^4(\delta+\gamma),\qquad
     F_0=1+D_0/x,\qquad |\partial^i\gamma|\le C_i x^{-2-i}
$$
for $i=0,1,2$. These are the differentiated Green expansion and normal-coordinate bounds of [the pair](chl-pair.md#1-a-positive-exterior-margin). The positive number $D_0$ is its regular part. Moreover $R(g_{\rm old})\ge c x^{-4}$, since away from the pole it is $6a^2\Lambda^{-2}G^{-4}$ in this normalization. The trace-free spectator velocity is determined by the positive scalar root.

Here is a direct interpolation to an exactly Schwarzschild spatial metric. Choose a large fixed $B$ and set $\bar g=\delta+\chi(x/B)\gamma$ where $\chi=1$ up to 2 and zero from 3 on. Choose a smooth nonnegative function $\zeta$ supported in $(1,4)$ and equal to one on $[2,3]$. Define $U=F_0$ before $B$ and solve radially
$$
          -8\Delta_\delta U=M B^{-4}\zeta(x/B)^2 .
$$
The constants are chosen first $M$ sufficiently large, then $B$ sufficiently large depending on $M$. On $B\le x\le4B$,
$$
       |\partial^i(U-F_0)|\le C M B^{-2-i}\qquad (i\le2).
$$
On $[B,2B]$ the numerator $R(\bar g)U-8\Delta_{\bar g}U$ for the scalar curvature of $U^4\bar g$ is the original positive numerator plus the nonnegative radial source and $O(MB^{-6})$. On $[2B,3B]$ it is bounded below by $(M-C)B^{-4}-O(M B^{-6})$ since $R(\bar g)=O(B^{-4})$. On $[3B,\infty)$ the numerator is exactly the prescribed square. Thus $U>0$ and the nonnegative scalar root is smooth, including its transition to zero. Change the spectator velocity to that root divided by $\sqrt2$ in physical units as in [the constraints](chl-handle.md#4-the-remaining-constraints). The new data still solve the constraints and are time symmetric beyond $4B$.

There $U=A_0+A_1/x$ with $A_0=1-O(M/B^2)>0$ and $A_1=D_0+O(M/B)>0$. In the isotropic coordinate $A_0^2 x$ the dimensionless mass is $2A_0 A_1$. This step uses the freedom to renormalize the asymptotic radial coordinate. The spatial metric near the overlap with the next construction is **exactly** Schwarzschild times the fixed flat spectators and $H^2 g_B$.

## 2. Change internal size with small compactness

In the new exterior use the eleven-dimensional vacuum ansatz
$$
     g_{11}=d\xi_1^2+d\xi_2^2+e^{-5\sigma}g_4+e^{2\sigma}g_B,\qquad
                        \varphi=\sqrt{35/4}\,\sigma .
$$
Here $g_4$ has Lorentz signature. Ricci flatness reduces to
$$
       {\rm Ric}(g_4)=2\,d\varphi\otimes d\varphi,\qquad
                           \square_{g_4}\varphi=0 .
$$
Indeed the internal equation is the wave equation because the conformal exponent on the four-base cancels the logarithmic volume gradient. The external Ricci tensor of the warped product is $\operatorname{Ric}(g_4)-(35/2)d\sigma\otimes d\sigma+(5/2)(\square\sigma)g_4$. The spectator equations hold identically. The reduction is valid on the smooth compact Ricci-flat mapping torus without any internal continuous symmetry assumption.

On the time-symmetric overlap $\sigma=\log H$. Thus the four-dimensional mass in the Einstein metric $g_4$ is
$$
             m_0=2A_0 A_1 H^{5/2} HL.
$$
Write $r$ for the Einstein-frame areal radius. Fix $0<\varepsilon\le1/100$ and choose $r_0$ in the exact exterior, a sufficiently large constant multiple of $H^{5/2}HL$ to have $m_0/r_0<\varepsilon$. Set both the four-dimensional second fundamental form and the scalar velocity to zero on this outer region. Use
$$
        g_{4,\rm sp}=\frac{dr^2}{1-2m(r)/r}+r^2d\Omega_2^2 .
$$
Choose $\sigma$ smoothly constant at $\log H$ near $r_0$ and zero after a finite outer radius, with $|r\varphi'(r)|\le\sqrt{2\varepsilon}$. A sufficiently long interpolation in $\log(r/r_0)$ does this for every finite $H$. The scalar constraint becomes
$$
          m'(r)=\tfrac12(1-2m(r)/r)\,r^2\varphi'(r)^2,
                      \qquad m(r_0)=m_0 .
$$
Indeed the spatial scalar curvature equals $4m'/r^2$. While $2m<r$, $0\le m'\le\varepsilon$. Integration and continuation give $0<m\le\varepsilon r$ on the entire exterior. Beyond the support of the derivative $m$ equals a finite constant $M_\infty$ and the compact metric is the common $g_B$. The eleven-dimensional initial data match the previous piece across an open product annulus. The asymptotic gauge shift still has integral periods. For fixed $J,H$ and fixed interpolation in the radius ratio, all radii scale with $L$ and $M_\infty$ is a positive constant times $L$. This coefficient can be very large. It includes the mass of the transition in moduli.

## 3. Escape from the outer region

Here is an exterior estimate using only the spherical equations. Use $g_4=-\Omega^2du\,dv+r^2d\Omega_2^2$, $\lambda=\partial_v r$, $\nu=\partial_u r$, $f=1-2m/r$. The two letters $u,v$ in this section are null coordinates. With the normalization of [Luk, Oh and Yang (1.1)–(1.2), SSESF](https://arxiv.org/pdf/1605.03893v1#page=2), the equations on the regular exterior are
$$
 \begin{split}
  \Omega^2&=-4\nu\lambda/f,\qquad
  \partial_u\lambda=\partial_v\nu=2m\nu\lambda/(fr^2),\\
  \partial_u m&=fr^2\varphi_u^2/(2\nu),\qquad
  \partial_v m=fr^2\varphi_v^2/(2\lambda),\\
  \partial_u(r\varphi_v)&=-\lambda\varphi_u,\qquad
  \partial_v(r\varphi_u)=-\nu\varphi_v .
 \end{split}
$$
Choose null parameters $u=-r$, $v=r$ on the initial slice $r\ge r_0$. Time symmetry gives $\lambda=1/2$, $\nu=-1/2$ there. Work in the future triangle $r_0\le -u\le v$. We prove
$$
       r\ge v/3,\qquad \lambda\ge \tfrac12
             \exp[-4\varepsilon/(1-6\varepsilon)]>1/3,\qquad
                           \nu\le-1/2 .
 \tag{1}
$$
Assume $r\ge v/3$, $\lambda>0$, $\nu<0$, $f>0$ up to the first possible breakdown. Monotonicity from the two initial feet gives $0<m(-u)\le m(u,v)\le m(v)\le\min(\varepsilon v,M_\infty)$, where single-argument masses are initial. Hence $f\ge1-6\varepsilon$. At fixed $v$, integrating the logarithmic equation for $\lambda$ gives
$$
       0\ge\log(2\lambda)\ge
        -\frac{2\varepsilon v}{1-6\varepsilon}
                     \left(\frac1{r(u,v)}-\frac1v\right)
             \ge-\frac{4\varepsilon}{1-6\varepsilon}.
$$
At fixed $u$, $-\nu$ increases and is bounded by
$$
       \tfrac12\exp\left(\frac{2M_\infty}{(1-6\varepsilon)(-u)}\right)
$$
by the analogous integral of $\lambda/r^2$. Finally integrate the improved lower bound for $\lambda$ from $v=-u$ to improve $r>v/3$ strictly. This proves (1) by continuity.

For clarity, there is no finite-coordinate breakdown hidden in this argument. On every finite subtriangle $r$ is bounded away from zero and $f,\lambda,-\nu$ have positive lower and finite upper bounds. The transport equations for $r\varphi_v,r\varphi_u$ are linear in this pair with bounded coefficients. Integrating from the initial feet gives bounds by Gronwall in $u+v$. Thus the mass derivatives are bounded. Differentiating the transport system for $r,\lambda,\nu,m,\varphi,r\varphi_v,r\varphi_u$ gives bounds successively for every finite derivative on the finite triangle. In detail, one may evolve $r,m,\varphi,\nu,r\varphi_u$ along $v$, and $\lambda,r\varphi_v$ along $u$, using only smooth functions of these variables on the bounded regular range. Tangential derivatives on the slice and the transport equations give the differentiated initial values. Highest derivatives satisfy linear transport with bounded coefficients and controlled lower-order terms. This gives continuation by the local characteristic equations, with the constraints propagated from the original solution. It uses no estimate near a center at $r=0$.

For fixed initial foot $-u\ge r_0$, $r$ grows without bound. The conformal coefficient $\Omega^2$ has a strictly positive lower bound. The scalar approaches its asymptotic value as well. At fixed large $v$, $\varphi(-v,v)=0$ and Cauchy–Schwarz in $u$ gives
$$
 |\varphi(u,v)|^2\le
   \frac{2M_\infty}{1-6\varepsilon}
          \int_{-v}^u\frac{-\nu}{r^2}du'
       \le \frac{4M_\infty}{(1-6\varepsilon)v}.
$$
Thus the lifted radial null ray at fixed internal and spectator point has infinite affine length, with affine differential proportional to $e^{-5\sigma}\Omega^2\,dv$. It is a null geodesic since the four-dimensional horizontal block is conformal and independent of the internal coordinates. The warped product cannot transmit faster signals in the base through motion in those coordinates. The exterior domain is therefore determined by the specified exterior initial data alone. Time reversal on that part gives the incoming rays.

## 4. Consequence and limitation

For these classical data in a **fixed asymptotic compactification**, the common annihilator of the exterior readings in the [stated probe model](chl-slopes.md#2-the-relative-phase-on-the-exterior) is zero. Indeed the kernel at slope $J$ lies in $J\Gamma$ for every odd $J$ coprime to $p$. The intersection of these sublattices is zero. The conclusion is classically stronger than a particular finite-index spectral test. The construction need only realize the different slopes in separate experiments, not in a single spacetime.

The implication for physical W17 is conditional. First, the slopes would have to be admissible magnetic sectors with the required characters. Second, the classical middle signal would need the appropriate operational meaning. In particular (1) proves escape for initial events on the **outer** annulus. A signal emitted later by the central experiment need not reach the outgoing boundary of this domain. To connect the two one needs an estimate through the intervening nonspherical spacetime. The construction also does not prove that general quantum-gravity vacua have such a circle or such charge transformations.

The [checks](checks/chl_exterior.py) test the metric transition, dimension factors, mass constraint, null inequalities and scale ratios.

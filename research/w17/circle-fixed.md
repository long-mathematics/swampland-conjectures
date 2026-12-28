# Arbitrarily long handles at fixed coupling and fixed circle radius

**Result in the regulated model.** Fix the translated circle, the profiles of the [single D4 current](circle-tensor.md#5-moving-the-noninvariant-flux-into-the-cap), a sufficiently small **nonzero** $g$ and a sufficiently large throat parameter $A$. The [weak-coupling construction](circle-geometry.md) has a variant at unbounded length parameter $L$ with all of these inputs fixed. The physical source width stays bounded above and below in the sense of comparable transverse profiles. The matter traction on the middle cut stays positive. The ADM mass per spectator length has a positive limiting coefficient of $L$. Every vector period and the relative tensor calculation are unchanged.

The previous smallness condition $g\log L\ll1$ comes from the longitudinally extended part of the circle average. Here a smoothed conical metric absorbs that average. The remaining nonconstant circle modes have a uniformly bounded inverse. A capacity estimate bounds their feedback on the mass, even if the correction to the metric on the brane itself does not tend to zero.

## 1. Put the average into the angular geometry

Keep the kinetic metric, $\lambda=\kappa^2\tau\asymp g$, $Y$ and the splitting $F=\bar p\,\omega+F_{\rm loc}$ of [the localized model](circle-geometry.md). The two parts are orthogonal, since $P$ is the orthogonal projection for an invariant kinetic metric. In the flat transverse reference metric
$$
                     dq^2+q^2d\phi^2+dy^2
$$
take exactly the same radial profiles $V(q),U_*(q)$ and circle functions as in [the localized curvature](circle-tensor.md#5-moving-the-noninvariant-flux-into-the-cap). Let $\mu_f=|b'(y)dy\wedge dV\wedge d\phi/(2\pi)|$ and $\beta_f=\tfrac12 |F_{\rm loc}|_g^2$ in this flat metric. These are smooth and compactly supported in $q$, as can be ensured by taking the radial steps away from zero. We choose $b,V$ nondecreasing. Use the normalized circle mean $\langle\cdot\rangle$ and define
$$
 \begin{aligned}
 m_f(q)&=\lambda\langle\mu_f\rangle+\tfrac12\langle\beta_f\rangle,
       & M(q)&=\int_0^q t m_f(t)\,dt ,\\
 \epsilon&=M(\infty)=\frac{\lambda}{2\pi Y}+O_Y(g^2),
       &\alpha&=1-\epsilon .
 \end{aligned}                                                       \tag{1}
$$
The first term uses the unit integral of the source on $\mathbb R^2\times S^1_Y$. The second uses that the moving flux is pure RR. Constants below may depend on $Y$, the profiles and fixed kinetic bounds.

Start with the [ideal conical handle](handle.md#2-the-two-scales) with metric $ds^2+d\vartheta^2+f(\vartheta)^2d\phi^2$ before conformal scaling. Use $f=\alpha\sin\vartheta$ near the north axis and $f=\sin\vartheta$ near the south pole with a fixed transition. The scalar elliptic equation includes only the invariant field $\bar p\,\omega$ in its inverse-cube coefficient. Its angular norm is smooth, bounded and supported in a fixed annulus. The Green estimates there apply with the constant upper bound for this coefficient, using its nonnegativity. Write $u_i$ for that solution. Choose the period $2\ell$ by $A=L e^{-2\nu\ell}$ with $\nu$ the lowest angular exponent. Use
$$
             r(s)=u_i(s,N)^2,\qquad q=r(s)\vartheta .
$$
In particular $r(s)\asymp L e^{-2\nu|s|}$ and its first two logarithmic derivatives are bounded. Use $D=\alpha/(1-M(q))$ in the metric
$$
       h_b=ds^2+D^2d\vartheta^2+f^2d\phi^2.
$$
Then $D=\alpha$ near the axis and $D=1$ outside the localized profile. The metric is smooth there. Half its scalar curvature is $K_b+\sigma$ with
$$
      \sigma=\frac{\alpha D_\vartheta}{D^3 f}
             =\frac{r(s) q\,m_f(q)}{D f}.
$$
The remaining $K_b$ is uniformly $1+O(g)$, from the [smoothed curvature formula](regularization.md#2-smooth-a-cap-of-fixed-physical-width). In particular $D_{ss}=O(g)$ and $\vartheta D_\vartheta=O(g)$. The angular cutoff is inside the conical region for large enough $A$.

Solve for $u_b$ with the same pole using the regular potential $K_b/4$ and the invariant inverse-cube term. For
$$
      \gamma=u_b^4 h_b,\qquad \beta_0=\tfrac12|\bar p\,\omega|_{\gamma,g}^2
$$
this gives
$$
          \tfrac12 R(\gamma)=S+\tfrac12\beta_0,\qquad
          S=u_b^{-4}\sigma,\qquad
          \|u_b-u_i\|_\infty\le C g/\sqrt A .                         \tag{2}
$$
For the estimate, the error of $u_i$ in the new regular equation is $O(g\sqrt r)$ on caps of area $O(r^{-2})$ in $h_b$. The large angular derivative of $D$ multiplies $\partial_\vartheta u_i=O(\vartheta\sqrt r)$. The invariant field vanishes on these caps. The squared error integrates to $O(g^2/A)$. Coercivity, the local supremum estimate and inverse-cube comparison in [the regularization proof](regularization.md#3-uniform-estimates-and-the-adm-correction) give (2). That proof only uses a comparable radius and bounded first two logarithmic derivatives for this estimate. The separate minimal-surface argument there is not used here.

## 2. A uniform relative estimate, including zeros of the density

Pull back the connection as in [the weak-coupling data](circle-geometry.md#1-geometry-and-the-brane), now using this $r(s)$. Work first in $\bar g=\gamma+dy^2$. Put $\mu=|J|_{\bar g}$ and $\beta_1=\tfrac12|F_{\rm loc}|_{\bar g,g}^2$. The needed estimate is
$$
       \left|S-\lambda\langle\mu\rangle-\tfrac12\langle\beta_1\rangle\right|
                     \le C(g+A^{-2}) S .                             \tag{3}
$$
On the cap, $u_b^2/r=1+O(\vartheta^2+g/A)$ by (2) and the axis expansion for $u_i$. Moreover $\vartheta/(D f)=1+O(g+\vartheta^2)$ and $\vartheta=O(1/A)$. Thus $S$ differs from $m_f(q)$ by a factor $1+O(g+A^{-2})$. In the metric on covectors, $dq=r\,d\vartheta+\vartheta r'\,ds$ is orthogonal to $dy$ and $d\phi$. The ratio of its squared norm to one is
$$
       \frac{r^2}{u_b^4 D^2}
           \left(1+D^2\vartheta^2(r'/r)^2\right)=1+O(g+A^{-2}).
$$
The ratio for $q\,d\phi$ is also $1+O(g+A^{-2})$. Every source form is made from these three covectors. The resulting two-sided comparison persists where a linear combination vanishes, since it compares quadratic forms on the whole span. This proves (3), including where $S=0$.
## 3. A bounded inverse on the modes with zero average

Use the full spatial metric $d\xi^2+U^2\bar g$ with the same stress and form conventions as [before](circle-geometry.md#2-solving-the-scalar-constraint). The remaining equation is
$$
 \begin{aligned}
 -3\bar\Delta U + c U &=\lambda\mu+\frac{\beta}{2U},\\
 c&=S+\tfrac12\beta_0,\qquad \beta=\beta_0+\beta_1,\qquad U\to1 .
 \end{aligned}                                                       \tag{4}
$$
Put $d=\lambda\mu+\beta/2$. Solve the linear equation
$$
            -3\bar\Delta v=d-\langle d\rangle,\qquad
                  \langle v\rangle=0,\qquad v\to0 .
$$
On mode $n\ne0$ the inverse on $X$ is one third of $(-\Delta_\gamma+(2\pi n/Y)^2)^{-1}$. Its supremum norm is bounded by $Y^2/(12\pi^2 n^2)$ by the maximum principle. For existence use Dirichlet exhaustion, with decaying barriers in the asymptotically flat end for the compactly supported source. Summation gives
$$
                       \|v\|_\infty\le C_Y g                           \tag{5}
$$
uniformly in $L$, since the invariant part drops out and the remaining densities have fixed-size bounds. Smoothness follows for each geometry from the distributional equation and elliptic regularity.

Evaluate the left minus right of (4) on $U_\pm=1+v\pm B(g+A^{-2})$. The result is
$$
         c-\langle d\rangle+c(U_\pm-1)+
                          \tfrac12\beta(1-1/U_\pm) .
$$
By (3) and (5) a fixed large $B$ makes this nonnegative for the upper choice and nonpositive for the lower one, with $1/2<U_-\le1\le U_+<2$ after fixing small $g$ and large $A$. The signs hold even in the empty exterior. On bounded exhaustions with boundary value one these barriers give a solution, for instance by monotone iteration after adding a sufficiently large positive zero-order coefficient to both sides. For each fixed $L$ the sources and $c$ vanish sufficiently far down the asymptotic end. There a decaying harmonic barrier times a constant bounds $|U-1|$ independently of the exhaustion. Taking the limit and using comparison for the monotone equation gives a unique positive solution with
$$
                          |U-1|\le C_Y(g+A^{-2}).                    \tag{6}
$$
There is no factor of $\log L$ in (6). In particular the two transverse proper scales and the total proper source length remain comparable to the fixed profile widths and to $L$, respectively. The vector reading has not changed.
## 4. The mass coefficient at fixed parameters

For the reference product with $U=1$ let $\mathcal A_\epsilon$ be the regular part of the infinite-cylinder Green function at its pole, denoted $A_\epsilon$ in [the conical mass computation](handle.md#3-exterior-energy-and-controlled-flux). In units per spectator length the reference mass is
$$
      \mathcal M_b=\frac Y{G_6}
         \left(2\mathcal A_\epsilon L+O(A+1/A)\right),\qquad
      2\mathcal A_\epsilon=\epsilon/4+O(\epsilon^2).
$$
Here the inverse-cube solution costs $O(1/A)$ in geometrized mass, and the smoothed metric changes it by $O(g/A)$ by the cap reciprocity estimate. These estimates allow the bounded angular coefficient above. The positive sign of the linear term uses the regular potential on the ideal cone with its deficit accounted for by the matter.

To see that the correction $U$ does not change the coefficient, put $w=\langle U\rangle-1$. The ADM flux formula gives
$$
          \mathcal M-\mathcal M_b=\frac{3Y}{\kappa^2}
                                    \int_X (-\Delta_\gamma w)dV_\gamma.
$$
The factor three counts the conformally scaled directions other than the radial one, including $y$. Outside the compact tube $K=\{\vartheta\le C_0/r(s)\}$ containing the entire localized profile, equation (4) gives
$$
       -3\Delta_\gamma w
           =\tfrac12\beta_0\langle 1/U-U\rangle,\qquad
       \int_X\beta_0\,dV_\gamma=O(1/A).
$$
Let $h_K$ equal one on $K$, be harmonic outside and decay at infinity. Its distributional negative Laplacian is a positive measure of total mass equal to the capacity $\operatorname{cap}_\gamma K$, defined by the infimum of the Dirichlet energy of functions at least one on $K$ and vanishing at infinity. This follows by exterior Dirichlet exhaustion and integration by parts. Test against $h_K$ and $1-h_K$ separately. Moving the Laplacian onto $h_K$ in the first integral gives
$$
 \left|\int_X(-\Delta_\gamma w)dV_\gamma\right|
       \le C(g+A^{-2})\left(\operatorname{cap}_\gamma K+1/A\right).     \tag{7}
$$
The boundary cross term at infinity vanishes since both functions in the first integral are $O(1/R)$ with derivatives $O(1/R^2)$ in the asymptotic radius $R$. The second integral uses the exterior equation.

For a small fixed $\vartheta_0$, use a trial function equal to one on $K$, zero outside $\vartheta_0$ and between them
$$
        h_{\rm trial}
           =\frac{\log(\vartheta_0/\vartheta)}
                  {\log(\vartheta_0 r(s)/C_0)} .
$$
Take $A$ large enough that the denominator is at least one. In the cap chart $u_b^2\asymp r$ and $D f\asymp\vartheta$. The angular part of the Dirichlet energy per $ds$ is at most $C r/\log r$. The longitudinal part is at most $C r/(\log r)^2$ by boundedness of $r'/r$. Integrating gives
$$
                  \operatorname{cap}_\gamma K\lesssim L/\log L .
$$
Indeed on $r\ge\sqrt L$ use $\int r\,ds=O(L)$, and on the rest integrate the exponential envelope to get $O(\sqrt L)$. At fixed parameters (7) is therefore sublinear. We obtain
$$
 \boxed{\quad \lim_{L\to\infty}\frac{\mathcal M}{L}
        =\frac{2Y\mathcal A_\epsilon}{G_6}
        =\tau(1+O_Y(g))>0 .\quad}                                    \tag{8}
$$
The last comparison uses (1) and $\kappa^2=8\pi G_6$. In particular differences over any fixed proportional increase in $L$ have this limiting slope. A pointwise derivative, a bounded end excess and an identification of $L$ with exact proper distance are stronger assertions.

At $s=0$ the transverse rescaling is stationary by reflection. The normalized brane density gives matter traction $\tau$ exactly. The tangential vector forms add $O_Y(1)+O(Y/(\kappa^2 L^2))$ by (6) and the fixed physical support of the RR profile. The interpretation as a dynamical force is still open. The [auxiliary checks](checks/circle_fixed.py) test the density calibration, barrier identity and capacity trial. This is a family of initial states for specified current and stress laws. The estimates neither establish quantum topology change nor show that the physical source stays localized.

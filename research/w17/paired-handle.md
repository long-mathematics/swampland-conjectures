# A closed pair with opposite fundamental-string currents

**Initial-data theorem.** In the six-dimensional two-derivative constraint model below, two smooth matter distributions with the stresses of the [electrically loaded sheets](electric-flux.md) can follow the long direction of a one-ended handle. Each current closes. The two-form constraint holds with opposite sources. On the prescribed relative gauge bundle the individual meridians have reading $-m$, and a sphere threaded by both sheets has exterior flux $2m$ up to cap losses. In the indicated weak-coupling limit the added ADM energy at fixed vacuum handle parameters and the axial matter traction are both dominated by the two sheets. No force supporting the pair is included.

This is a family of initial data with a specified source model. It does not construct a microscopic D-brane endpoint or prove evolution for the time in the [open-string calculation](electric-flux.md#5-a-simultaneous-hierarchy).

## 1. Geometry and conserved currents

Use the [one-ended transverse manifold](handle.md)
$$
 X=(S^1_{2\ell}\times S^2)\setminus\{p_0\},\qquad
 p_0=(0,S),\qquad h=ds^2+d\Omega^2 .
$$
Here $S,N$ are the south and north poles, $s$ is periodic, $d\Omega^2$ is the unit round metric and $d\omega$ its area form. Use the product of $u^4h$ with two flat spectator directions $y_1,y_2$. Work per unit spectator area. The two wrapped sources run along $s$ and both spectators. Set the second fundamental form, the scalar at its local origin, its normal derivative and the electric parts of the **dual** three-form and vector field strengths to zero.

Use $H=\log(1/g)$, $\gamma=g^{-1/3}H^{-5/12}$, $d=H^{21/20}$, $a=\gamma H^{2/3}$, $L=\gamma H^{5/6}$, $\ell=\log(L/a)$ and the source parameters $\rho,j,t,\lambda=\kappa_6^2\rho$ of the [two-sheet calculation](electric-flux.md). Thus $\lambda\gamma^2\asymp H^{-5/4}$. Near $N$ take fixed smooth angular coordinates $(v,w)$ orthonormal at zero. Choose normalized smooth densities $\sigma_\pm d\omega$ centered at $(\pm d/(2a),0)$ with coordinate radii $1/a$. They are translates of a fixed unit-integral bump scaled by $a$ in each direction relative to $dv\,dw$. Use the matter energy density and principal pressures
$$
 \mathcal E_{\rm br}=\rho u^{-4}(\sigma_++\sigma_-),\quad
 P_s=-\mathcal E_{\rm br},\quad
 P_{y_i}=-(t/\rho)\mathcal E_{\rm br},
$$
with zero angular pressure and zero momentum. The factor $u^{-4}$ converts the transverse angular densities to proper densities. Each distribution regularizes a single oriented sheet as a family of parallel loops. Its longitudinal string charge is $\pm j$ per spectator area. No quantization in a finite spectator volume is imposed.

Use the ungauged action of [Cvetič, Lü and Pope (5)](https://arxiv.org/pdf/hep-th/9906221v1#page=3) with the two-form in the dual convention, so the fundamental strings are magnetic sources of the three-form $\mathcal H$. Normalize the displacement so that its magnetic equation is
$$
 d\mathcal H=2\kappa_6^2 j\,dy_1\wedge dy_2\wedge
                               (\sigma_+-\sigma_-)\,d\omega .
$$
Choose
$$
 \mathcal H=2\kappa_6^2 j\,dy_1\wedge dy_2\wedge W,\qquad
 dW=(\sigma_+-\sigma_-)\,d\omega .
$$
If $\sigma_\pm d\omega=f_\pm dv\,dw$, take
$$
 W=\left(\int_{-\infty}^v (f_+(v',w)-f_-(v',w))\,dv'\right)dw .
$$
The transverse marginals in $w$ agree. Hence $W$ is supported in a strip of width $O(1/a)$ and length $O(d/a)$, with
$$
                \|W\|_\infty\lesssim a,\qquad
                \int |W|^2\,d\omega\lesssim d .                     \tag{1}
$$
This is an explicit finite-energy choice of initial flux. It does not minimize its energy. The dual convention avoids introducing a two-form electric time derivative in the written data.

Take the magnetic vector two-form $F=2m\,d\omega/(4\pi)$ in periods, with the fixed conversion to action units included when taking norms. Then $F\wedge F=0$ and $F\wedge\mathcal H=0$ since both use the same angular two-space. The Chern–Simons terms do not source either spatial Gauss constraint. The momentum constraint holds by the zero initial momentum. Conservation of the string current holds identically, including at the bridge. In a microscopic implementation the two-form, vector and RR data must have compatible global quantization.

## 2. The relative vector connection

On the sphere with the two source centers removed take a sum of two angular connections. Each has curvature $m\,d\omega/(4\pi)$ and its exceptional point at its own center. For example in polar coordinates $\theta_i,\varphi_i$ centered at that point the summand is
$$
                         -\frac m{4\pi}(1+\cos\theta_i)d\varphi_i .
$$
It is regular at its antipode. Thus any positive loop bounding a cap in the exterior reads $2m$ times the cap area fraction minus $m$ times the number of centers inside. The potential is given in turns. In particular the two nearby sheets have the same vector orientation despite their opposite two-form charges.

A full section at $s\ne0$ carries $2m$. Deleting both caps of radii $2/a$ loses $O(|m|/a^2)$, and deleting a joint cap of radius $O(d/a)$ loses $O(|m|d^2/a^2)$. The asymptotic end has zero net magnetic flux since a small sphere about $p_0$ bounds away from the sources in the compactification. This connection uses [the relative RR hypothesis](rr-link.md#4-the-physical-sphere). The period on a full section would not be allowed for an ordinary $5E$-period vector field with no defects. The metric and stress are smoothed. The connection is prescribed on the exterior, without a claim that it extends as an ordinary bundle over either matter core.

## 3. A conformal equation with a positive solution

Use form norms with the factorial included, and put $\beta=|F|_h^2/2$ in action units. It is independent of $L,a,g$ in the normalization used here. The scalar curvature is $8u^{-5}(-\Delta_h+1/4)u$. The vector and three-form terms in the scalar constraint are $\beta u^{-8}$ and $(2\kappa_6^2 j)^2 |W|_h^2 u^{-4}/2$. Together with $2\kappa_6^2\mathcal E_{\rm br}$ this gives
$$
 \begin{aligned}
 \mathcal L u&=4\pi\sqrt L\,\delta_{p_0}+V u+\tfrac\beta8 u^{-3},
                        &\mathcal L&=-\Delta_h+1/4,\\
 V&=\tfrac\lambda4(\sigma_++\sigma_-)
                    +\tfrac{(2\kappa_6^2 j)^2}{16}|W|_h^2 .           \tag{2}
 \end{aligned}
$$
The puncture specifies one asymptotically flat transverse end. Write $G_\ell(z,y)$ for the Green function normalized to $1/\mathrm{dist}(z,y)$, with $\mathcal L G_\ell=4\pi\delta_y$. It is the periodization of $[2(\cosh(s-s')-\cos\vartheta)]^{-1/2}$ with $\vartheta$ the spherical distance. Let $u_0=\sqrt L G_\ell(\cdot,p_0)$. Then
$$
 u_0\gtrsim\sqrt L e^{-|s|/2}\gtrsim\sqrt a,\qquad
 u_0\asymp\sqrt L e^{-|s|/2}\quad\text{near }N
$$
when $|s|$ denotes distance from zero on the circle. Use the weighted norm $\|f\|_*=\sup|f|/u_0$.
We claim
$$
 \|\mathcal L^{-1} V\|_{*\to *}
                 \lesssim (\lambda+\lambda^2 d)(1+\log a+\ell).       \tag{3}
$$
For circle separation at least one, $G_\ell$ decays as the exponential of minus half that separation. The ratio $u_0(y)/u_0(z)$ for $y$ in the source support grows by at most the reciprocal factor, so integration costs $O(\ell\int V\,d\omega)$. At shorter separations the ratio is bounded. Integrating the local inverse-distance kernel in the circle variable costs at most $C(1+\log^+(1/\vartheta))$. A cap of radius $1/a$ with density bounded by $C a^2$ contributes at most $C'(1+\log a)$, by rescaling the local logarithm. The strip in (1) is covered by $O(1+d)$ such caps. This proves (3).

The right side of (3) is $O(\lambda H)=o(\gamma^{-2})$. The inverse-cube term at $u_0$ has weighted inverse norm $O(\beta/a^2)$ since $\mathcal L^{-1}1=4$. Its map on $u\ge u_0$ has Lipschitz constant $O(\beta/a^2)$ in the same norm, by the pointwise derivative bound $3u_0^{-4}$. Both estimates are $o(\gamma^{-2})$. Therefore
$$
                     u\mapsto u_0+\mathcal L^{-1}(Vu+\beta u^{-3}/8)
$$
is a contraction on $u_0\le u\le2u_0$ for small enough $g$. Positivity gives a solution with
$$
                         1\le u/u_0\le1+o(\gamma^{-2}).               \tag{4}
$$
It is smooth off the puncture by local elliptic regularity. Its difference from $u_0$ is regular at the pole since $V$ vanishes there and $u^{-3}$ decays as the cube of the distance. The solution inherits the reflections at $s=0,\ell$, so the bridge at $s=\ell$ is totally geodesic. This alone is not an event horizon criterion.

## 4. Proper size, mass and traction

The angular scale near $N$ is $r(s)=u_0(s,N)^2\asymp L e^{-|s|}$. Thus the width of each smoothed distribution is comparable to $r(s)/a$ and the separation to $d r(s)/a$. The maximum width is of order $H^{1/6}$ and the minimum separation of order $H^{21/20}$. Near the middle the physical width can be larger than one string length. These are regularized sources, with all individual proper widths bounded below.

For a loop through either smoothed sheet the leading length is $L$. In fact $G_\infty(s,N;p_0)=1/(2\cosh(s/2))$ has squared integral one over the full line. Periodization adds relative $O((1+\ell)e^{-\ell})$ in the squared integral by summing the exponential tails. Angular deviations of order $d/a$ contribute relative $O(d^2/a^2)$ by smoothness and reflection at $N$. With (4) the proper brane energy is therefore $E_{\rm br}=2\rho L(1+o(1))$. The other two proper energies satisfy
$$
 E_F=\frac{\beta}{2\kappa_6^2}\int u^{-2}d{\rm vol}_h
                  \lesssim\frac{1}{\kappa_6^2 a},\qquad
 E_{\mathcal H}=\frac{(2\kappa_6^2 j)^2}{4\kappa_6^2}
             \int u^2|W|_h^2d{\rm vol}_h\lesssim\kappa_6^2\rho^2 Ld .
$$
The first estimate uses the exponential lower bound for $u_0$ and the second uses (1) and the upper bound near $N$. Hence $E_F/E_{\rm br}=O((\lambda a L)^{-1})=O(H^{-1/4})$, and $E_{\mathcal H}/E_{\rm br}=O(\lambda d)=o(1)$.

For the ADM mass per spectator area subtract the vacuum handle with the **same** $L,\ell$. The exact result is
$$
 \mathcal M-\mathcal M_0=\frac{2\sqrt L}{G_6}(u-u_0)(p_0)
          =\int \frac{u_0}{u}\,(dE_{\rm br}+dE_F+dE_{\mathcal H})
          =2\rho L(1+o(1)).                                          \tag{5}
$$
The first equality is the asymptotically flat conformal mass formula after inversion at the pole. For the second apply Green reciprocity to (2) using $\kappa_6^2=8\pi G_6$. In particular this is an energy comparison for fixed reference parameters. The vacuum mass is of order $a/G_6$ from the first periodic images and is larger than the added mass. Changing $L,\ell$ together in (5) does not compute a force at fixed mouth mass.

There is an independent mechanical measurement on $s=0$. Define positive matter traction as the integral of minus the normal pressure in orthonormal frames. The two normalized brane densities contribute exactly $2\rho$. Both magnetic forms are tangent to the section, so each contributes its positive energy density. Their integrated contributions are
$$
 \frac{\beta}{2\kappa_6^2}\int_{s=0}u^{-4}d\omega
          \asymp\frac{1}{\kappa_6^2 L^2},\qquad
 \frac{(2\kappa_6^2 j)^2}{4\kappa_6^2}\int |W|_h^2 d\omega
          \lesssim\kappa_6^2\rho^2 d .
$$
The first estimate uses the angular region near $N$ for the lower bound. The two contributions are smaller than $2\rho$ by factors of orders $H^{-5/12}$ and at most $\lambda d$, respectively. The comparison is local in time and for matter stress. There is no invariant subtraction of the mouths' gravitational attraction in this test.

## 5. Limits of the construction

The [checks](checks/paired_handle.py) test an explicit strip, the conformal powers, the ADM weights, the periodized length integral and the two meridians. The construction respects the classical constraint equations with the displayed matter data and uses a prescribed relative gauge reading. It does not determine which singular vector bundle or compensating flux is selected by microscopic branes. Nor does it control radiation of a nonminimal two-form profile, possible discharge through the bridge, or the topology of an allowed quantum state. Even a long observation window in the flat brane model would leave these issues open.

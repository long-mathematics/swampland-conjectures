# Long fractional segments on rotating vacuum data

**A second use of the Euclidean metric.** At zero extrinsic curvature, the base of [the stationary construction](bolt.md) itself solves the spatial vacuum constraint. Now its asymptotic radius can be held fixed as the separation grows with the KK orbit bounded everywhere. The ADM mass divided by distance tends to the tension inferred from the cone angle. There is no compact minimal hypersurface. The invariant segment starts to contract, with a computable acceleration.

For the use of a scalar-flat Euclidean Maxwell metric as vacuum data compare the spherical Brill–Horowitz data in [Corley and Jacobson §2](https://arxiv.org/pdf/gr-qc/9403017v1#page=3). Compare [Dowker et al.](https://arxiv.org/pdf/hep-th/9507143v2) for the interpretation of circle actions in terms of monopole pairs. All the estimates here concern a specific vacuum initial value problem. In particular the Lorentzian development is **not** the stationary lift. The causal argument for the latter does not transfer.

## 1. No matter fields or time shift

Fix $Y>0$, odd $J\ge3$ and $R>0$. Define $a\in(0,R)$ by
$$
                    R^2-a^2=aY/J,\qquad d=a/J .
$$
Use exactly the [base metric and notation](bolt.md#1-the-fields) with $B=Y$, $m=R-d$ and $Q^2=R^2+a^2-2Rd$. In particular $\tau=Y y$ and $y,\phi$ have independent periods $2\pi$. Take
$$
 \begin{split}
 h&=\Sigma\left(\frac{dr^2}{\Delta}+\frac{dx^2}{1-x^2}\right)
       +\frac{\Delta\eta^2+(1-x^2)\chi^2}{\Sigma},\\
 \mathcal K&=0 .
 \end{split}
$$
By tracing the four-dimensional Euclidean Einstein–Maxwell equation, $\mathcal R(h)=0$. This solves both vacuum constraints in five spacetime dimensions. **There is no physical Maxwell field or four-form** and no quantization of the auxiliary $Q$. Ricci-flat compact factors and flat spectators can be multiplied in. No inequality $c<1$ is needed. There is just one asymptotic end with a periodic spin circle, by [the polar calculation](bolt.md#2-the-collapsed-cycles).

Write $K=\partial_y|_\phi$, $S=1-x^2$, $D=R^2-a^2$ and $W=2mr-Q^2=D+2m(r-R)$. Its length and KK connection on the free locus are
$$
       \frac{|K|^2}{Y^2}=\frac{\Delta+a^2 S}{\Sigma}=1-W/\Sigma,\qquad
       \alpha=dy-\mathcal B_\phi d\phi,\qquad
       \mathcal B_\phi=\frac{aS W}{Y(\Delta+a^2 S)} .
 \tag{1}
$$
In particular $|K|\le Y$, with equality approached at infinity. The two poles of the bolt are fixed points. At each other point of the bolt the stabilizer has order $J$ and $\mathcal B_\phi=1/J$. On either ordinary axis $\mathcal B_\phi=0$. Sweeping a meridian between these axes in the orbit space gives opposite fluxes of magnitude $1/J$ at the two ends, as limits from the free locus. The pure KK phase is $\exp(2\pi i n/J)$ for a unit-normalized momentum label $n$, in one orientation. It cannot unwind by local smooth deformations of an invariant metric with these same collapsing cycles.

Every surface $r=\text{constant}>R$ has outward mean curvature
$$
        H_r=\sqrt{\frac{\Delta}{\Sigma}}
                    \left(\frac{r}{\Sigma}+\frac{r-m}{\Delta}\right)>0 .
 \tag{2}
$$
Indeed its volume density in $x,\tau,\phi$ is $\sqrt{\Sigma\Delta}$. No compact minimal hypersurface exists, by taking a maximum of $r$. A hypersurface cannot lie entirely in the codimension-two bolt. This obstruction to trapping works just as well with extra compact product factors or for sections per unit spectator volume. It does not locate an event horizon.

## 2. Length, mass and the local cone

The height $z=rx$ is one-Lipschitz since
$$
         |\nabla z|^2=(\Delta x^2+r^2S)/\Sigma=1-Wx^2/\Sigma.
$$
The intrinsic distance $L$ between the two fixed points and the length $L_b$ along a meridian of the bolt obey
$$
         2R\le L\le L_b=\int_0^\pi \sqrt{R^2-a^2\cos^2\theta}\,d\theta
                         =2R\,\mathbf E(a/R),
$$
where $\mathbf E$ is the complete elliptic integral of the second kind with modulus as argument. The same bounds hold for the horizontal distance in the orbit space and $L_b$ is the length of its stabilizer interval. At fixed $J,Y$ one has $R-a\to Y/(2J)$ and $L_b/(2R)\to1$ by dominated convergence.

At the asymptotic end $h_{rr}=1+2m/r+O(r^{-2})$ and $h_{\tau\tau}=1-2m/r+O(r^{-2})$. The angular corrections in an orthonormal polar frame are $O(r^{-2})$. In Cartesian components the leading external perturbation is $2m\hat r_i\hat r_j/r$, with its trace canceled by the circle perturbation. The ADM divergence is $2m\hat r_i/r^2$ to leading order. With $G_4$ the Newton constant after circle reduction, the energy is
$$
                  M=\frac{m}{2G_4},\qquad
                  \lim_{R\to\infty}\frac{M}{L}
                          =\frac{1-1/J}{4G_4}.
 \tag{3}
$$
For extra spectator directions use the corresponding mass density and reduced constant. The coefficient is the conical tension for angle $2\pi/J$. This is a limit of ratios. It is not a derivative of a minimized energy at fixed physical sources.

The local geometry explains why the fractional period is observable away from the axis at the level of the reduced connection. Near the equator put
$$
     x=Z/R,\qquad r=R+\frac{d\rho^2}{2R^2},
                \qquad \beta=\phi-Jy .
$$
On compact sets of $Z,\rho$ the smooth polar metric approaches
$$
            dZ^2+d\rho^2+\rho^2(dy+d\beta/J)^2+
                                  (Y/J)^2d\beta^2 .
 \tag{4}
$$
Here the angles $y,\beta$ have independent periods. For example in these coordinates $\eta=(Y+aJS)dy+aS\,d\beta$ and $\chi=P\,d\beta+J(P-D)dy$. Substitution gives (4), with convergence of the regular even coefficients at the polar axis. Locally one unwraps $\beta$ and uses the developed angle $y+\beta/J=\phi/J$. The deck action is a simultaneous $2\pi/J$ rotation and a translation of length $2\pi Y/J$. The total metric is smooth, and the quotient by $K$ has the indicated cone. In particular an unbounded sequence of $J$ at fixed $Y$ has a short circle in this region.

The exact initial correction is
$$
 \mathcal B_\phi-\frac1J=
 \frac{2maS(r-R)-(D/a)\Delta}{Y(\Delta+a^2S)} .
 \tag{5}
$$
In the central band $|x|\le1/2$ it is $O_J(\rho^2/(RY))$ for $\rho=o(R)$. Thus there is a meridian range $Y\ll\rho\ll\sqrt{RY}$ with vanishing phase error at any fixed charge. The stronger upper restriction compared with $\rho\ll R$ matters. The metric can be close in local norms while a connection integrated around a large loop is not.

## 3. Initial acceleration of a geometrically defined length

In unit-lapse Gaussian time, the fixed locus of the collapsing circle $\partial_y|_\beta$ evolves as a totally geodesic fixed set. In the initial slice take a meridian $\beta=\text{constant}$, including the two fixed poles of the torus. Use its normal geodesic evolution. Equivalently, reflection of both angles fixes the meridian and time symmetry gives zero first velocity. The evolution equation at time zero gives $\partial_t^2 h=-2\operatorname{Ric}(h)$, in curvature conventions where a unit sphere has positive Ricci tensor. At the bolt the $\theta$ component is
$$
      {\rm Ric}(h)^\theta{}_\theta= Q^2/(R^2-a^2\cos^2\theta)^2 .
$$
For example in the orthogonal planes $(dr,\eta)$ and $(d\theta,\chi)$ the squared amplitudes of the auxiliary Maxwell form differ, second minus first, by $Q^2/\Sigma^2$. Thus
$$
 \left.\frac{d^2 L_b}{dt^2}\right|_{0}
     =-Q^2\int_0^\pi\frac{d\theta}{(R^2-a^2\cos^2\theta)^{3/2}}
     =-\frac{2Q^2\mathbf E(a/R)}{RD}
     \ \longrightarrow\ -\frac{4(J-1)}{Y} .
 \tag{6}
$$
The elliptic identity follows by integrating the derivative of $\sin\theta\cos\theta/\sqrt{1-(a/R)^2\sin^2\theta}$. The negative sign is an actual contraction test, at the initial instant only. It does not establish a constant force or predict the subsequent lifetime.

The [checks](checks/bolt_data.py) test the connection, traces, acceleration, harmonic functions for [the punctured version](bolt-throats.md) and length asymptotics. A [separate local argument](bolt-signal.md) concerns finite propagation in the middle. These data are not a global-in-time solution or a quantum state.

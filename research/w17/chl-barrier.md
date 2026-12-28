# An outer trapped surface in the large-slope family

**Adversarial result.** The [free link construction](chl-free.md) with its chosen constant-potential Green function develops a strict outer trapped surface enclosing the entire tube for all sufficiently large $J$. This persists after [restoring the common asymptotic vacuum](chl-exterior.md) if the rounding starts sufficiently far out. The escape estimate there concerns points already outside this surface. Thus that family alone cannot justify a measurement of the central phase from infinity under the usual visibility assumptions.

The proof uses the limiting transverse geometry on the scale $a=1/J$ near the asymptotic pole. The obstruction is a property of the chosen constraint data. It does not exclude other data carrying the same periods.

## 1. Magnify the south pole

Use the reference three-metric $h=ds^2+d\theta^2+F^2d\phi^2$ and $P=(0,\pi/2)$ of [the pair](chl-pair.md#1-a-positive-exterior-margin). Keep the angular gauge profile zero in a fixed neighborhood of the south axis. Put $z=s/a$, $t=(\pi/2-\theta)/a$ and
$$
        h_a=a^{-2}h=dz^2+dt^2+f_a(t)^2d\phi^2,\qquad
        f_a(t)=\frac{\sin(at)\cos(at)}
                        {\sqrt{a^2\cos^2(at)+\sin^2(at)}} .
$$
In the pointed coordinates the metrics converge smoothly on every compact set, including the axis, to
$$
         h_* = dz^2+dt^2+\frac{t^2}{1+t^2}d\phi^2 .
$$
Indeed $\sin(at)/a$ has a smooth odd expansion with unit slope, and the remaining even factors converge with all derivatives. The limiting complete three-manifold has at most quadratic volume growth by $t/\sqrt{1+t^2}\le1$. Its distance from the center is $\rho=\sqrt{z^2+t^2}$, as for each rescaled metric on the relevant balls.

The normalized function $g_a=aG$ solves
$$
            (-\Delta_{h_a}+a^2/4)g_a=4\pi\delta_0 .
$$
It is strictly positive and has pole $1/\rho$. We will prove
$$
          g_a\longrightarrow+\infty,\qquad
          |\nabla\log g_a|\longrightarrow0
                       \quad\hbox{locally away from the pole}. \tag{1}
$$
The statement is independent of the physical length and overall metric scale.

## 2. Why the regular part builds up

On $h_*$ take cutoffs equal to one up to radius $R$, zero beyond $R^2$, and linear in $\log\rho$ in between. Their Dirichlet energy is $O(1/\log R)$ since the area of a distance sphere is at most $C\rho$. Smoothing the corners preserves this bound. A positive harmonic function on the whole limit is constant. Indeed testing with the squared cutoff divided by the function bounds the local Dirichlet integral of its logarithm by four times the cutoff energy. There is also no positive fundamental solution harmonic away from the center. The same estimate for its logarithm applies after multiplying each cutoff by a function vanishing on a radius-$\epsilon$ ball and equal to one from $2\epsilon$ on. The added cost is $O(\epsilon)$ by local three-dimensional smoothness. Let $R$ increase and $\epsilon$ decrease to conclude constancy off the center, impossible for a fundamental solution.

Fix a point away from the pole. If $g_a$ had a bounded subsequence there, interior Harnack estimates on connected compact annuli, followed by smooth local estimates and diagonal extraction, would give a nonnegative harmonic limit off the pole. The source cannot disappear. In a fixed small ball write $g_a$ as its Dirichlet Green function plus the homogeneous solution with the given boundary data. The latter is uniformly bounded by the maximum principle. The Dirichlet functions keep unit pole and have uniformly bounded regular parts there. For example subtract a cutoff of $1/\rho$, whose residual is $O(1/\rho)$ uniformly by the smooth metric bounds, and apply Dirichlet $W^{2,2}$ estimates on the ball. This proves that the limit has the required pole, contradicting the preceding paragraph. Thus the values at the fixed point diverge.

Divide $g_a$ by its value there. The same compactness and ball argument now give a positive harmonic limit across the pole, because the coefficient of the Dirichlet function tends to zero. Every subsequential limit is the constant one. Smooth convergence away from the pole follows, proving (1).

## 3. Sign of the expansion

Consider the smooth sphere $\rho=1$ times the internal manifold and the two spectators. For all small enough $a$ it is in the region where the spatial metric before rounding is a product with the transverse three-block proportional to $g_a^4 h_a$. The omitted factor is a positive constant. The side containing the tube is $\rho\ge1$, because the end is the deleted point at zero. In the rescaled metric $h_a$ the mean curvature toward **increasing** $\rho$ is
$$
           \frac1\rho+\frac t\rho\frac{f_a'(t)}{f_a(t)} .
$$
At $\rho=1$ this converges uniformly to $1+1/(1+t^2)\ge3/2$. Under multiplication of the metric by $g_a^4$ the mean curvature in that direction becomes
$$
       g_a^{-2}\left(\frac1\rho+\frac t\rho\frac{f_a'}{f_a}
                                 +4\partial_\rho\log g_a\right)>0
$$
for all sufficiently small $a$ by (1). The normal pointing to infinity is the **opposite** normal. The internal and spectator product does not change the sign. The trace of the extrinsic curvature along the surface vanishes since it contains both spectator directions. Thus the future outward expansion is strictly negative. The past outward expansion is also strictly negative. The future inward expansion is positive, so this is a one-sided trapping test.

In [the round interpolation](chl-exterior.md#1-expose-a-round-vacuum-exterior) the sphere is at inverted radius $1/a$. Choose the freely adjustable interpolation scale $B>2/a$ after fixing $a$. The whole sign test is then outside the modified region in the sense of being untouched by the gluing.

## 4. What visibility assumptions are needed?

For the compact-surface argument quotient the two flat spectator translations by any lattice. The initial enclosed region is now compact. The local expansion calculation did not require this quotient. In the usual setting of a globally hyperbolic domain of outer communications with uniform first-order Kaluza–Klein asymptotics and the null energy condition, compare [Chruściel, Galloway and Solis, Theorem 6.4 and Remark 6.5](https://arxiv.org/pdf/0808.3233v2). The boundary version in the remark is the relevant one because the inward future expansion is positive.

More explicitly, assume a first signal from the compact initial region to a distant timelike cylinder with positive future outward expansion of its time sections would be attained by an achronal null generator, with the ordinary first-contact comparison. The generator starts normally outward at the boundary. The null Raychaudhuri equation keeps its expansion strictly negative up to first contact or a focal point. A focal point before contact contradicts achronality, while first contact from inside requires expansion at least that of the outward null front from the receiver section. These signs contradict each other. This argument requires the global first-arrival and exterior hypotheses. We have not proved such hypotheses for the full maximal development. The eleven-dimensional bosonic form stress obeys the null energy condition by its squared transverse contraction.

The [checks](checks/chl_barrier.py) test the rescalings, logarithmic cutoff energy and outward sign. This obstruction precludes treating the formal trivial annihilator as evidence of asymptotically observable sectors without a different construction or a different visibility criterion.

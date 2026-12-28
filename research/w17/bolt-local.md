# Localizing the Wilson change at the two ends

**The distant shell can be removed.** For fixed $p,J,Y$ as in [the two-throat model](bolt-throats.md), there are relative four-form profiles with the same classical charge tests and no macroscopic change of the Wilson value near the probe. The horizontal K3 gauge field, the dual field and the KK connection all give their periods there in a single exterior gauge. The ADM increment relative to the vacuum data stays bounded as the separation increases. A quadratic magnetic functional has an explicit minimizer. The central modification used to simplify evolution costs $O(1/R)$ in that functional.

These results concern classical initial data and propagation in a central region. The two extra gravitational ends remain. Energy minimization below is over magnetic representatives at a fixed metric and marking. It does not minimize total gravitational energy or prove quantum confinement.

## 1. A harmonic relative field

Use $\tau=Yy$, $e_y=dy/(2\pi)$ and $\delta=R-a$. With $C,c,L,Q$ the auxiliary Euclidean quantities of [the stationary calculation](bolt.md#1-the-fields), define a smooth one-form on the base
$$
       \alpha=\frac{C}{Yc}
        =-dy+\frac{a r}{JR\Sigma}(Ydy+aS\,d\phi),\qquad
                             d\alpha=L/(Yc).
 \tag{1}
$$
No time fibration is used. The limiting value is $-dy$ at the main infinity. In the regular polar coordinates $\beta=\phi-Jy$ this one-form extends across the bolt. The curvature is harmonic for $h$ and for any conformal metric on the four-base. The following is an exact covering-space identity for the positive Hodge norm,
$$
       \int |d\alpha/(2\pi)|_h^2\,d{\rm vol}_h
                       =\frac{2Q}{Yc}=\frac{2a}{JR} .
 \tag{2}
$$
Indeed $*_h L=-M$ for the auxiliary magnetic form $M$. At the main end $C\sim-c\,d\tau$ and $M\sim-Q\,dx\wedge d\phi$ tangentially. Stokes applied to $-C\wedge M$ gives $8\pi^2Yc Q$ with outward orientation $dx\wedge d\tau\wedge d\phi$. The removed poles give zero in the limit by smoothness before the conformal change, and the Hodge star here is conformally invariant.

For any $\lambda=p b_\lambda$, $b_\lambda\in I^\vee$, take the K3 harmonic representative and use $c_3=(\alpha/(2\pi))\wedge\lambda$ for the dimensionless potential. The periods on a disk bounding the covering $y$ circle times a K3 two-cycle are those of [the shell](bolt-shell.md#3-what-is-fixed-in-the-transition), taking the boundary to infinity. The magnetic norm squared on the quotient per unit spectator area is
$$
                  \frac{2a}{pJR}\int_X|\lambda|^2\,d{\rm vol}_X .
 \tag{3}
$$
The four-form is also co-closed in the product with K3, by the two harmonic factors. Hence any exact variation by a smooth compactly supported potential adds just the nonnegative squared norm of its curvature. The same holds for smooth variations regular through the original poles whose product with the dual field gives zero boundary term at infinity. Thus (3) is the minimum for this class, with equality only for unchanged curvature. This is a particularly simple localization test for these boundary conditions.

## 2. An exactly flat gauge field in the middle

On $|x|<3/4$, $0\le r-R<R/4$, put $\alpha_0=d\beta/J$. It is smooth even at the bolt since the $\beta$ circle stays open. Use a fixed smooth cutoff $\chi_0$ in $(x,(r-R)/R)$ inside this region, equal to one near $(0,0)$, even in $x$ and with $0\le\chi_0\le1$. Replace
$$
                  \alpha\ \longmapsto\
                     A=\alpha+\chi_0(\alpha_0-\alpha) .
$$
This is a compactly supported variation on the base. Although $\alpha_0$ itself has nonvanishing physical norm at arbitrarily large $R$, the change has norm $O(1/R)$ and its derivative as a two-form has norm $O(1/R^2)$ for fixed $Y,J$. Indeed in [the unwrapped coordinates](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface) $dy=d\psi-Rd\zeta/Y$ and $\alpha_0=R d\zeta/Y$, so
$$
       \alpha-\alpha_0=-d\psi+\frac{a r}{JR\Sigma}
                             \left((Y+aJS)d\psi-Rd\zeta\right).
$$
The apparent singular $d\psi$ coefficient vanishes at $w=0$ and is smoothly divisible by $w^2$. The coefficients and their fixed-order regular derivatives in the divided metric are uniformly bounded. The unscaled support volume is $O(YR^3)$ by the determinant $\sqrt{\det h}=\Sigma$ in $(r,x,\tau,\phi)$. By (2) and orthogonality the magnetic norm increment is $O(1/R)$.

Use
$$
    c_3=(A/(2\pi))\wedge\lambda,\qquad F=dc_3,\qquad
            H=-\tfrac12 c_3\wedge F
 \tag{4}
$$
on the initial slice, with $H$ the dimensionless spatial dual seven-form. These are global forms including on the CHL quotient. We have $dH=-F\wedge F/2$, so the form constraints hold. The electric three-form obtained by spatial duality has both spectator legs and hence gives zero momentum density when contracted with $F$. The Page seven-form vanishes in this gauge. All strengths vanish on the central band where $A=\alpha_0$.

## 3. Pointwise control of the constraints without a distant source

Let $s_\pm$ be the two harmonic denominators of [the throats](bolt-throats.md#1-exact-green-factors). For a constant $B_*>0$ set
$$
       U=1+\sum_{\pm}\left(\frac{b}{s_\pm}
                                      +\frac{B_*}{s_\pm+\delta}\right),
       \qquad g=U^2h+g_X+d\xi_1^2+d\xi_2^2 .
 \tag{5}
$$
The four-dimensional scalar-curvature formula gives
$$
        \mathcal R(g)=6B_* W_*/U^3,\qquad
           W_*=\sum_{\pm}\frac{2\delta s_\mp}
                                {\Sigma(s_\pm+\delta)^3}>0 .
 \tag{6}
$$
For sufficiently large $R$ the quantity $\delta=aY/(J(R+a))$ stays bounded above and below by positive constants and $\delta\le d$. Put $t_\pm=r\mp ax$, $t_{\min}=r-a|x|$ and $t_{\max}=r+a|x|$. Then $s_\pm+\delta\le t_\pm$, $t_{\max}\le2J\max(s_+,s_-)$ and $t_{\min}t_{\max}=\Sigma$. The term with smaller $s$ therefore gives
$$
                       W_*\ge \frac{\delta}{J t_{\min}^4} .
 \tag{7}
$$
On the other hand, using the two orthogonal Maxwell amplitudes,
$$
 \begin{split}
    |d\alpha|_h^2
         &=\frac{a^2}{2J^2R^2}\left(t_+^{-4}+t_-^{-4}\right),\\
    |\alpha|_h^2
         &=\frac{1}{Y^2\Sigma}
          \left[\frac{u(r+a^2/R)^2}{u+2d}+a^2S\right]
                 \le \frac{4J+1}{Y^2}
 \end{split}
$$
for $u=r-R$, $a\ge R/2$. For the last inequality use $u\le t_{\min}$, $t_{\max}\ge r$ and $r/(u+2d)\le J$. The cutoff preserves bounds $|A|_h\le C$ and $|dA|_h\le C/t_{\min}^2$ by §2. The constants may depend on $J,Y$. The K3 forms are uniformly bounded for any fixed finite list.

In the [Hamiltonian normalization](chl-handle.md#4-the-remaining-constraints), (4) gives
$$
     \mathcal E=\tfrac12(q_0^2|F|_g^2+q_0^4|H|_g^2)
            \le C_1(U^{-4}+U^{-6})/t_{\min}^4 .
$$
Here the different powers count the two and three base legs. Thus a fixed sufficiently large $B_*$ ensures $\mathcal E<\mathcal R(g)/2$ for all large $R$, everywhere, for all test labels. Take $\mathcal K=\sqrt{(\mathcal R-\mathcal E)/2}\,(d\xi_1^2-d\xi_2^2)$. As for [the shell](bolt-shell.md#2-constraints-and-barriers) this solves the remaining constraints. The elementary shifted period check is unchanged. Near either removed pole (5) has the same leading asymptotically Euclidean end, with bounded extra regular part for that fixed metric.

At the main end $U=1+2(b+B_*)/r+O(r^{-2})$, so $G_4M=m/2+3(b+B_*)$. In particular the increment over the punctured vacuum is **independent of separation**. The length bounds, now with $b$ replaced in the upper bound by $b+B_*$, give the same limit (3) of [the rotating data](bolt-data.md#2-length-mass-and-the-local-cone). At fixed cuts the orbit radius is bounded independently of $R$. Again $-U_r\le2(b+B_*)/u^2$ and $U=1+O_{C^k}(1/R)$ in the scaled middle. The [two maximum arguments](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface) hold with $b+B_*$ in place of $b$. At either maximum with nonzero gradient the normal is in the base and the tangential trace of $\mathcal K$ is zero. At a critical point of the ambient test function its Hessian argument needs no sign for the mean curvature. Hence there is no enclosing initial weakly outer trapped surface through the middle. Small spheres at the punctures still give separate barriers.
## 4. Propagation and periods with no Wilson gradient near the apparatus

Inside the central band the initial extrinsic curvature now has spectator components, but by (6) they are independent of the K3 coordinates. Unwrap as in [the local development](bolt-signal.md#1-a-uniform-development-in-the-middle), also scaling $\xi_i=R\bar\xi_i$. The seven-dimensional spacetime data, omitting the K3, are vacuum there. After dividing lengths by $R$ the velocity components in orthonormal frames are $O_{C^k}(1/R)$ since $R^4 W_*$ has a smooth strictly positive limit in the central chart. The rescaled metrics have the same smooth polar limit. The argument by vacuum Cauchy theory and finite speed gives a common smaller scaled slab including the axis. Take the product with the fixed K3 and descend. The needed angular and $x$ reflections are preserved, and both form strengths are zero throughout this domain.

In the regular gauge use (4) with $A=\alpha_0$ and zero Page primitive in the central slab. On the free exterior use
$$
 c'_3=c_3+e_y\wedge\lambda,\qquad
 c'_6=-\tfrac12 e_y\wedge\lambda\wedge c_3
$$
in the normalization and differential convention of [the reduction](bolt-reading.md#1-reduction-of-the-dual-field). These shifts have the correct exterior derivatives on the slice and can be continued in the flat central region. Put $t_\phi=d\phi/(2\pi)$. In this region the potentials reduce exactly to
$$
             c'_3=\frac1J t_\phi\wedge\lambda,\qquad
             c'_6=\frac1{2J}t_\phi\wedge e_y\wedge\lambda\wedge\lambda .
 \tag{8}
$$
There is no local $y$ scalar in $c'_3$ in this gauge. In particular the winding period now comes directly from $c'_6$. The angular potentials have zero periods in the ordinary-axis limit in the same exterior gauge, by the smooth south or north polar expressions at $r>R$. Thus the curvature readings from one ordinary axis to the open bolt agree with (8) including the orientation of the swept meridian. The KK term has the time-dependent estimate of [the charged paths](bolt-signal.md#3-charged-trajectories), whereas the flat terms in (8) act by their exact periods.

For the classical probe convention the character on $(x,n,k/p)$ is
$$
     \frac{1}{J}\left(n-(x,\lambda)_I-
                                      \frac{k}{2p}(\lambda,\lambda)_I\right)
                    \pmod 1 .
$$
The [same basis and mixed difference](bolt-shell.md#3-what-is-fixed-in-the-transition) give kernel $J\Gamma$ and zero common kernel for unbounded coprime odd slopes. One can separately increase the physical central circle scale at any fixed $J$ by adding $V-1$ from [the radial construction](bolt-shell.md#1-the-shell) to (5), leaving (4) unchanged. The extra scalar term is nonnegative and the same radial derivative bound works. That option incurs the additional ADM cost from the radial construction. The bounded-increment assertion here uses (5) alone.

The [checks](checks/bolt_local.py) verify the harmonic norm, conformal source, pointwise estimates and Page shift. The direct exterior periods in (8) avoid the need to infer the local abelian signal solely from a distant charge relabeling. They do not fix the microscopic five-brane response, the availability of the multiple ends in one quantum sector, or the future causal boundary of the main end.

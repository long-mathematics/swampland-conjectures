# Gravity and a two-path experiment for the individual half rotations

**29 December 2026.** We add gravity to the [capped gauge tubes](quarter-flux.md) in a specified ten-dimensional classical model. A single sufficiently large choice of the six compact lengths works for all four half rotations and arbitrarily large separations $d$. There is one asymptotic end, the internal geometry is unchanged on the initial slice, and the same spatial metric works for all four readings.

* The constraints hold smoothly with zero extrinsic curvature and a nonzero scalar velocity. The physical separation is comparable to $d$. The ADM mass grows linearly up to a logarithmic error. **No closed weakly outer trapped surface enclosing a bounded region exists on the slice.**
* In a local development the two arms of a timelike experiment wind once relative to one another. Their parallel transports differ by the exact half turn. The test radius and duration can grow without bound at the fixed compactification scale. We place the experiment near one end on the scale of the separation but far from that end on the scale of the tube.
* The proof uses a small angular deficit and places the source and receiver on opposite sides of the initial time. It makes no assumption on how long the cores remain regular. It does not show that either observer communicates with infinity.

These are statements about classical fields and ideal probes. We work with a gauge contribution to the three-form Bianchi identity. We omit the torsionful gravitational connection and curvature-squared terms, so this is **not a complete truncation through first order in $\alpha'$**. Compare [Fontanella and Ortín, §2, especially (2.12)–(2.13)](https://arxiv.org/pdf/1910.08496v3#page=10). We do not infer W17 or persistence in a string vacuum from the calculation.

## 1. Field equations used and gauge data

Take the Einstein-frame model with Lagrangian density, suppressing the volume factor,
$$
 R-\tfrac12 |d\Phi|^2-\tfrac12 c_F(\Phi)|F|^2-\tfrac12 c_H(\Phi)|\mathcal H|^2,
 \qquad d\mathcal H=c\,\operatorname{tr}(F\wedge F).
$$
Use smooth positive functions $c_F,c_H$ and a fixed constant $c$, a positive invariant norm on the gauge algebra and the $1/k!$ convention on $k$-forms. Locally $\mathcal H$ has the corresponding Yang–Mills Chern–Simons term. All three-form assertions are at the differential form level.

Let the initial scalar be constant $\Phi_0$. Set the normal contractions of $F,\mathcal H$ to zero. Both form constraints for the electric data hold, including the Yang–Mills coupling to the electric three-form momentum. The magnetic constraints are the gauge Bianchi identity and the displayed four-form equation. Set the second fundamental form to zero. Momentum density vanishes since the scalar has no spatial gradient. With $n$ the unit normal and $\gamma$ the spatial metric, the remaining equation is
$$
  2R(\gamma)=(n\Phi)^2+c_F(\Phi_0)|F|_\gamma^2+c_H(\Phi_0)|\mathcal H|_\gamma^2.  \tag{1}
$$
This normalization follows by taking the normal-normal component of $G_{\mu\nu}=T_{\mu\nu}/2$.

Use the [finite-pair connection and vertical primitive](quarter-flux.md) in fixed reference units. One minor change will give **exactly flat annuli**. In the exterior frame cut the exponentially decreasing tail $a$ to zero also at $\rho=A\log d$ through $2A\log d$, using a fixed smooth rescaled cutoff. Take $A$ large enough that this costs $O(1)$ in integrated energy, by exponential decay. Keep the original interpolation radius $D$ to the two Coulomb fields. Where $2A\log d<\rho<D$ the connection is now exactly $A_0+m\,d\theta$. The angular comparison and cap bundles are unchanged. Repeat the vertical primitive for the actual curvature. It is zero on this flat region. Neither cutoff affects the limiting stationary core on fixed compact subsets as $d\to\infty$.

Below $x=(s_1,s_2,z)$, $\rho=|s|$, $r=|x|$, and
$$
 a_0=\sqrt{1+\rho^2},\qquad R_\pm=\sqrt{1+\rho^2+(z\mp d/2)^2}.
$$
The reference squared norms of the spatial form fields obey the pointwise bound
$$
 |F|^2+|\mathcal H|^2\le C\left(
       {\bf1}_{|z|\le d/2} e^{-\sigma\rho}
           + R_+^{-4}+R_-^{-4}\right)                               \tag{2}
$$
uniformly in $d$ and in the four choices. This follows from the annular bounds in the gauge construction and smooth exponential decay with internal derivatives. The vertical homotopy on the fixed compact manifold is bounded from a fixed high Sobolev norm to the supremum norm. The interpolation of the two abelian potentials has zero curvature square on the three external coordinates. Uniform local bounds in the caps follow by their fixed collar construction.

## 2. A positive scalar curvature estimate uniform in length

We give the details because solving the constraint with a Newton potential of a line of fixed density would introduce a growing logarithm at the core. Use the Brill form of an axisymmetric three-metric, as in [Khirnov and Ledvinka, (1)–(3)](https://arxiv.org/pdf/1908.06034v1#page=2),
$$
       g=u^4\left[e^{2q}(d\rho^2+dz^2)+\rho^2d\theta^2\right].
$$
With $\Delta_2=\partial_\rho^2+\partial_z^2$ and $\Delta_3=\Delta_2+\rho^{-1}\partial_\rho$,
$$
 R(g)=-8 e^{-2q}u^{-5}(\Delta_3 u+\tfrac14 u\Delta_2 q).           \tag{3}
$$
Let $\chi$ be a nonnegative smooth cutoff equal to one for $r/d\le1$ and zero for $r/d\ge2$, and $\chi_2$ equal to one up to 2 and zero from 3 on. Set
$$
 \begin{aligned}
 w(a,z)&=\pi^{-1}\left[\arctan((z+d/2)/a)-\arctan((z-d/2)/a)\right],\\
 W&=\chi(r/d)\,w(a_0,z),\quad f=\rho^2/a_0^2,\quad p=1/(4a_0^2),\\
 J&=\chi_2(r/d)a_0^{-3}(R_+^{-1}+R_-^{-1})
                     +d^2/(d^2+r^2)^2,\qquad
 U(x)=\int\frac{J(y)}{4\pi|x-y|}\,d^3y .
 \end{aligned}
$$
The seed and conformal factor are
$$
           q=\epsilon fW,\qquad
           u=1+\epsilon(pW+K U).                                    \tag{4}
$$
Choose $K$ sufficiently large, then $\epsilon>0$ sufficiently small, independently of $d$. Smoothness at the axis follows from evenness and $q=O(\rho^2)$.

**Potential bounds.** Uniformly in $d\ge 2$,
$$
           0\le U\le C,\qquad \rho|\nabla U|\le C .
$$
For the broad term its potential is $d\arctan(r/d)/(2r)$. The thin terms are dominated by translates of
$$
             (1+|s|^2)^{-3/2}(1+z^2)^{-1/2}.
$$
This is in $L^2\cap L^{6/5}(\mathbb R^3)$. Split the Newton kernel at distance one and apply Hölder with kernel exponents two nearby and six far away. The same argument by compact approximation shows these dominating potentials tend to zero at spatial infinity. For the gradient use the interior estimate on a ball of radius $\rho/2$ and the bound $\rho^2\sup J\le C$ there.

**Sign in (3).** The radial identity and the cancellation of all mixed derivatives are
$$
 \Delta_3p+f''/4=-1/(2a_0^4),\qquad p+f/4=1/4,
$$
$$
        \Delta_3(pW)+\tfrac14\Delta_2(fW)
          =-\frac{W}{2a_0^4}+\tfrac14\Delta_2W+p\,\frac{W_\rho}{\rho}. \tag{5}
$$
Before cutoff, $w$ is harmonic in $(a,z)$. Thus
$$
 \Delta_2 w(a_0,z)=-w_{aa}/a_0^2+w_a/a_0^3,\qquad
 \rho^{-1}\partial_\rho w=w_a/a_0 .
$$
The derivatives of order $j\ge1$ of $w$ at $a_0$ are $O_j(R_+^{-j}+R_-^{-j})$. Hence the last two terms of (5) are bounded by $CJ$. On the cutoff shell the new terms are $O(d^{-2})$, including $\chi_\rho/\rho$. Also
$$
       |\Delta_2(fW)|\le C(W/a_0^4+J)
$$
by $f'=2\rho/a_0^4$, $|f''|\le C/a_0^4$ and the same bounds. Since $-\Delta_3 U=J$, first taking $K$ larger than the error constant in (5), then reducing $\epsilon$, absorbs the $O_K(\epsilon^2)$ term from $(u-1)\Delta_2 q$. In particular for some constants independent of $d$,
$$
       c_0\epsilon (W/a_0^4+J)\le R(g)\le C_0\epsilon(W/a_0^4+J).     \tag{6}
$$
The weight on the right controls (2). For $r\le2d$ use $a_0\le R_\pm$. On the segment with $\rho\le d/2$ the angle $W$ is bounded below for large $d$. Beyond that transverse range the broad term suffices for the exponential, and it also controls the far Coulomb tails for $r\ge2d$.

## 3. Constraints, mass and initial visibility

Take
$$
         \gamma=L^2(g+g_M)
$$
with $g_M$ the flat internal reference metric of the gauge calculation. Take $L$ large once, choosing the physical circle radius in the required even sequence in string units. The fields in form units are unchanged. The left side of (1) scales as $L^{-2}$ while the two magnetic terms scale as $L^{-4}$ and $L^{-6}$. Equations (2) and (6) give a strictly positive remainder everywhere for one $L$ and all large $d$. Take $n\Phi$ to be its positive square root. It is smooth and decays as inverse radius squared at infinity for each $d$. This solves (1) and all the constraints of §1. The normal velocity is part of the construction and may change the subsequent evolution.

The metric is uniformly equivalent to the product at this fixed scale. The core width for a fixed fraction of the gauge energy stays bounded, and the physical separation is comparable to $Ld$. The tube has the same punctured-sphere readings as in flat space because integration of the curvature form is metric independent. For $r>3d$ the conformal factor has leading coefficient
$$
     u=1+B_d/r+O_d(r^{-2}),\qquad
     B_d=\epsilon K\left(\pi d/4+O(\log d)\right).
$$
Indeed the mass of the thin source is $O(\log d)$ by transverse integrability and axial integration, and the broad potential gives the displayed leading coefficient. With the compact volume absorbed into the four-dimensional Newton constant, the ADM mass in geometrized units is $2LB_d$. This is the mass of the chosen initial geometry, including scalar kinetic energy. It gives no lower bound on the mass of arbitrary configurations with the same holonomy.

The levels $\rho=\mathrm{constant}>0$ times the internal manifold have outward mean curvature
$$
       \frac{e^{-q}}{Lu^2}\left(\frac1\rho+q_\rho+4u_\rho/u\right)>0.       \tag{7}
$$
Indeed $\rho(|\nabla q|+|\nabla u|)\le C_K\epsilon$ by the angle and potential estimates. Reduce $\epsilon$ before fixing $L$. On any closed enclosing hypersurface take a maximum of $\rho$. The outward normal there points toward increasing $\rho$, and comparison from the inside gives mean curvature at least (7). With zero extrinsic curvature this excludes a weakly outer trapped surface. This argument uses no symmetry of the putative surface.

## 4. A two-sided measurement at fixed compactification

The sign in (7) concerns the initial slice. For a local spacetime test consider
$$
       z_*=-d/2+d^{3/4},\qquad b=d^{1/4}.
$$
Use bounded boxes in $(\rho/b,(z-z_*)/b)$ a positive distance from $\rho/b=0$. They lie in the exactly flat gauge region of §1 for sufficiently large $d$, since $D\asymp d^{1/2}$ there. In the angle frame $F=\mathcal H=0$ and the scalar velocity is independent of the compact coordinates.

On these boxes $q\to\epsilon$ and $u\to u_*$ smoothly for a positive constant $u_*$. To see the thin part of $U$ tends to zero use the translating majorants of §2. The scaled Poisson equation and interior estimates give smooth convergence since $b^2 J$ and its scaled derivatives tend to zero. The broad potential tends to $\arctan(1/2)$ and $W\to1$. In addition $b^4J\to0$ with its scaled derivatives, using $R_-\asymp d^{3/4}$, $a_0\asymp b$. From (3)–(5), $b^4 R(g)$ converges smoothly to a strictly positive function on these boxes. Indeed the leading radial coefficient before the minus sign in (3), after multiplying by $b^4$, is
$$
      -\epsilon\left(\tfrac12+\tfrac32(u_*-1)\right)(\rho/b)^{-4}.
$$
Here $f''\sim-6/\rho^4$ and the derivatives hitting the angle give $o(b^{-4})$. In particular the scaled scalar velocity $Lb\,n\Phi$ tends smoothly to zero. This last check avoids inferring differentiability of a limiting square root from a one-sided estimate.

Use the four-dimensional metric with its constant compact product and a scalar. Locally the exterior equations are
$$
        R_{\mu\nu}=\tfrac12\partial_\mu\Phi\,\partial_\nu\Phi,\qquad
        \Box\Phi=0 .
$$
Their product with the fixed flat internal manifold, flat gauge connection and zero three-form solves the specified ten-dimensional equations on the exterior region. The four-dimensional Cauchy equations are invariant under constant metric scaling. Scale external lengths down by $L b\,u_*^2 e^\epsilon$ and write $R=\rho/b$, $Z=(z-z_*)/b$. The limiting initial metric and velocity are
$$
               dR^2+dZ^2+\delta^2 R^2 d\theta^2,\qquad
               {\cal K}=0,\qquad \delta=e^{-\epsilon}<1
$$
with constant scalar and zero scalar velocity. Its exterior development is locally Minkowski with developed angle $\delta\theta$.

On compact subsets with $R>|t|$ in these scaled coordinates, the local exterior developments converge smoothly to this solution in Gaussian coordinates. Here is the domain argument. Backward or forward cones intersect time zero on compact regions avoiding the missing axis with a positive margin. Enlarge the initial region slightly, working on lifted angular patches if needed. Local continuous dependence for the wave-coordinate equations, which have metric wave principal part for both metric and scalar, gives convergence on the indicated compact sets by a finite sequence of local steps about the smooth limit. The constraints propagate by the contracted Bianchi identity and the scalar equation. Uniqueness glues overlaps. The Gaussian normal coordinates persist there by smooth dependence of the normal geodesics and invertibility in the limit. Compare the [wave-coordinate Cauchy argument of Choquet-Bruhat, §§4, 7](https://arxiv.org/pdf/1410.3490v1) and [the local gauge reduction](higgs-evolution.md). A small change of cone speeds preserves the strict domain margin. There is no claim of a solution through the excluded axis for these scaled times.

Set
$$
          s_0=\sin(\pi\delta/2),\qquad \eta=(1+s_0)/2 .
$$
Place the source at $t=-\eta,R=1,Z=0,\theta=0$ and receiver at $t=\eta,R=1,Z=0,\theta=\pi$. In the developed plane the two receiver images are at angles $\pm\pi\delta$. The flat chords have speed $s_0/\eta<1$. For $v=|t|/\eta\le1$ each satisfies
$$
 R(t)=\sqrt{1-s_0^2+s_0^2v^2}\ \ge\ 1-s_0(1-v),\qquad
 R(t)-|t|\ge1-\eta>0 .
$$
Thus every point is in the safe domain. The chords stay a positive distance from the axis even for an arbitrarily small **fixed** deficit. The endpoint map in a developed chart for each lift has invertible initial-velocity derivative. The two timelike geodesics persist by smooth convergence and the implicit function theorem. Alternatively one may keep the prescribed timelike paths. Reflection in the angular coordinate relates the two metric paths and makes their elapsed proper times equal. Their relative winding is one by continuity.

The flat gauge connection continues with the same holonomy in this product solution. Moving the loop to $t=0$ at fixed positions stays in the safe region by the strict margin. Parallel transport along the two arms therefore differs by the half rotation of §2 of the [gauge construction](quarter-flux.md), exactly. In a common Cartan frame the weight phase is $(-1)^{q_i}$. For an unframed gauge measurement one gets the conjugacy class. This is a classical comparison with ideal coherent probes, with no claim that every colored probe exists as an isolated particle. Both the radius and duration grow as $Lb$, with $L$ fixed. The source is in the past development of the exterior initial data and the receiver in the future development. This use of both signs of time removes the large deficit requirement of a [one-sided chord test](chl-probe.md).

## 5. What the estimate leaves open

The [checks](checks/quarter_gravity.py) compute the Ricci trace directly, verify the mean-curvature and angular identities, and check the comparison inequalities and relative scales. They do not test global existence of the field evolution. The gauge couplings to gravity and the scalar preclude simply carrying the flat Yang–Mills lifetime estimate over to this model. The experiment measures the phase in an exterior development even if the central fields subsequently disperse. A physical sector of confined monopoles, the global visibility of the experiment, corrections to the field equations and survival of the electric states are distinct questions.

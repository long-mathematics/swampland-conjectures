# A local energy barrier for the quarter turn

**Rigid single-photon model, 29 December 2026.** A scalar can leave an arbitrarily small neighborhood of the split orbit at a point for very little energy in three dimensions. We replace the pointwise hypothesis in [the exterior minimum](split-stability.md) by a local integral condition. The comparison changes only the scalar. In particular it preserves **every spatial Wilson loop**.

The application is to the actual nonlinear evolution with two freely evolving ends. For small fixed excess energy there are timelike paths measuring the quarter turn at a scalar value strictly inside its long tail. We also obtain a near-vacuum measurement with excess of order $1/L$. Neither estimate requires small higher derivatives.

## 1. Statements

Use the selected exterior $U_0=(\mathcal A_0,X_{\rm ref})$ of [the stability calculation](split-stability.md#3-selecting-a-stationary-exterior) for either charge, with separation $L$, $\ell=\log L$, fixed split vacuum $X_0$ and $v>0$ small, auxiliary ball radius $R$ large. Let $r$ denote distance from the first center. Use
$$
  I=\{L/8\le r\le 7L/16\},\qquad J=\{L/16<r<L/2\}.
$$
For smooth changes $U=(\mathcal A,X)$ supported in $I$ define
$$
 \begin{split}
   e(U)&=\tfrac12(|F_\mathcal A|^2+|D_\mathcal A X|^2)+V(X),\\
   M(U)&=\sup_{x\in I}\int_{B_1(x)}(e(U)+\operatorname{dist}(X,GX_0)^2),\\
   \Delta(U)&=\int_J(e(U)-e(U_0)),\qquad
   \beta=v^2+R^{-4}.
 \end{split}
$$
The integrals measure energy per unit area of the two suppressed spatial directions. For large $L$ all these balls are inside $J$.

**Energy barrier.** There are $\eta>0$ and $C<\infty$ depending only on the fixed split model such that
$$
       M(U)\le\eta\quad\Longrightarrow\quad
       \Delta(U)\ge0,\qquad M(U)\le C(\beta+\Delta(U)).              \tag{1}
$$
Take $v$ small and $R$ large so $C\beta<\eta/4$. Thus escaping the local integral bound along a continuous deformation starting below it costs a fixed positive energy. A pointwise scalar bound for $U$ is not implied.

**Evolution.** Start with the [smooth pair](split-evolution.md#3-opening-the-ends-to-free-evolution) using $U_0$, with arbitrary smooth Gauss-compatible changes to all the rigid data supported in $L/5\le r\le 3L/8$. Assume $M(U(0))<\eta$ and total Hamiltonian excess at most $a$, where $0\le a\le a_0$ for sufficiently small fixed $a_0$. For $|t|\le L/32$ in $J$, the spatial excess and the kinetic energy are both between zero and $a$, and $M(U(t))<\eta$.

Choose any base time $|t_0|\le L/64$. Let $D$ obey
$$
        D/\ell\to\infty,\qquad D/L\to0,\qquad
        aD^2/L\to0,\qquad \log D/\ell\to\alpha>0 .                   \tag{2}
$$
There are pairs of future timelike paths of duration $10D$ on a sphere of radius in $[L/4,L/3]$, with common endpoints, starting between $t_0$ and $t_0+D$. In fixed finite-dimensional unitary representations the relative transport tends, up to conjugation, to the torus element acting on weights $(Q,B)$ by
$$
                           \exp(2\pi\mathrm i Qb/4),                \tag{3}
$$
where $b=\pm1$ is the broken period and we choose the orientation of the cap. The actual scalar along both paths has distance tending uniformly to zero from the orbit of $X_0+\alpha v w$, with $w$ the chosen unit relative-charge vector. The framing of (3) can be chosen consistently with this scalar at the base point.

* For fixed $a\le a_0$, take $D=L^\alpha$ for any $0<\alpha<1/2$, or $D=\sqrt L/\ell$ for $\alpha=1/2$.
* For $a=O(1/L)$, take $D=L/\ell$. This gives $\alpha=1$, the actual vacuum orbit.

In both cases the charge-two factor tends to $-1$. Paths can depend on the data. These are probes of the solution and make no assumption about the existence of a particle of a specified mass.

## 2. Smoothing a scalar at fixed connection

On $J$ put $D_{\mathcal A}=\nabla$ for this section. Take a large fixed $\lambda$ and solve
$$
              (\nabla^*\nabla+\lambda) S=\lambda X,\qquad
                         S|_{\partial J}=X_{\rm ref}.               \tag{4}
$$
Extend $S$ by $X_{\rm ref}$ elsewhere. This linear coercive Dirichlet problem has a unique smooth solution up to each boundary from within, by the quadratic variational problem and elliptic regularity. Testing with $X-S$ gives the exact identity
$$
   \tfrac12\int_J(|\nabla X|^2-|\nabla S|^2)
             =\tfrac12\int_J|\nabla(X-S)|^2+\lambda\int_J|X-S|^2.    \tag{5}
$$

We show that $S$ lies in the fixed scalar tube required by [the minimum](split-stability.md#4-large-derivatives-in-the-discarded-components). This uses no derivative of the curvature. On every unit ball in $J$ the local integral defining $M$ is at most $C(\eta+\beta)=:\epsilon$ if $M\le\eta$. Indeed the part in $I$ has a bounded covering by unit balls centered in $I$, and the rest is the reference. On the reference $|F|\le C(v^2+R^{-2})$, the scalar distance is at most $v$, and the scalar gradient has squared integral at most $Cv^2$ per unit ball by the covariantly harmonic equation on the charged plane with a cutoff on a double ball. The reference exists on a much wider region than $J$.

### 2.1. A weighted radial gauge estimate

At an interior point $p$ of distance at least two from $\partial J$ take radial gauge on the centered unit ball. Write $s=|x-p|$. The formula for the potential along rays gives
$$
 \mathcal A_i(s\omega)=s^{-1}\int_0^s t\omega^j F_{ji}(t\omega)\,dt,\qquad
              \int_{B_1}\frac{|\mathcal A|^2}s\le C\int_{B_1}|F|^2 .
$$
In fact $s|\mathcal A(s\omega)|^2\le C\int_0^s t^2 |F(t\omega)|^2dt$. By the scalar norm bound in $L^2$, Kato's inequality and Sobolev on the ball, $\|X\|_6\le C$ when $\epsilon\le1$. Therefore
$$
       \|dX\|_{3/2}\le C(\|\nabla X\|_2+\|\mathcal A\|_2\|X\|_6)
                         \le C\sqrt\epsilon .
$$
Poincaré and Sobolev bound the $L^3$ norm of $X$ minus its mean by $C\sqrt\epsilon$. That mean is within $C\sqrt\epsilon$ of $GX_0$ by averaging the triangle inequality. Choose a constant $C_p\in GX_0$ in this gauge with
$$
           \|X-C_p\|_3\le C\sqrt\epsilon,\qquad
           \int_{B_1}\frac{|X-C_p|^2+|\nabla C_p|^2}s\le C\epsilon . \tag{6}
$$
For the scalar weight use $\operatorname{div}(\partial_s)=2/s$ with an inner cutoff equal to one on the half ball. The radial derivative of $X-C_p$ is $\nabla_{\partial_s}X$, so integration by parts costs at most $C(\|X-C_p\|_2^2+\|\nabla X\|_2^2)$. The other weight uses the estimate for $\mathcal A$.

### 2.2. Pointwise control after the replacement

Set $u=|S-C_p|^2$. For a nonnegative radial test $\phi$ supported in the unit ball, (4) tested with $\phi(S-C_p)$ gives
$$
          \int ((-\Delta_{\rm eucl}+\lambda)\phi)\,u
              \le\int\phi\,(|\nabla C_p|^2+\lambda|X-C_p|^2).       \tag{7}
$$
Here $\Delta_{\rm eucl}=\sum\partial_i^2$. The derivative of the multiplier pairs only with the radial derivative, where $C_p$ is parallel. For the other terms use $2a\cdot(a-b)\ge |a|^2-|b|^2$ twice.

Take $\phi=\chi(s)e^{-\sqrt\lambda s}/(4\pi s)$ with a smooth cutoff one on the half ball. The pole gives $u(p)$ by integration off a shrinking central ball, or by smooth radial regularization. The cutoff error is bounded by $C(1+\sqrt\lambda)e^{-\sqrt\lambda/2}$ times the local integral of $u$. With $H=\sup_J\operatorname{dist}(S,GX_0)$, (6) gives
$$
  \operatorname{dist}(S(p),GX_0)^2
    \le C(1+\lambda)\epsilon+
                 C(1+\sqrt\lambda)e^{-\sqrt\lambda/2}(1+H^2).       \tag{8}
$$

In the collars of width two the connection and input equal the reference. The reference scalar is covariantly harmonic there by the exact reduction. Thus $S-X_{\rm ref}$ solves the homogeneous screened equation with zero outer trace on $\partial J$. Its squared norm is subharmonic. At the inner edges the bound on $\operatorname{dist}(S,GX_0)$ alone would not control the difference from a particular reference orientation. Instead one uses **the same estimate (7) with the parallel-frame constant chosen as $X_0$ in the reference torus frames** at those points. Indeed throughout their unit balls $X_0$ is parallel and $|X-X_0|\le v$, so the right hand side of (8) bounds $|S(p)-X_0|^2$ there with $C(1+\lambda)v^2$ as first term. The maximum principle now bounds the distance in the collars by this square root plus $2v$.

Choose $\lambda$ large enough to absorb the $H^2$ term and make its constant contribution as small as needed. Then choose $\eta,\beta$ sufficiently small. This gives $H<\delta/2$ for the tube radius $\delta$ of the minimum. The extended $S$ is continuous and piecewise smooth. All minimum comparisons apply to it by smoothing through the matching interfaces in $H^1$ and uniformly, staying in the tube. The connection is fixed. One can also perform the comparisons directly with the weak first derivatives.

## 3. Exact lower bound and the cost of leaving

Write $\widehat U=(\mathcal A,S)$ on the stationary exterior. In its nearest split frames use
$$
        \mathcal A=A+P,\qquad S=X_0+Z+Y
$$
as in [the comparison with discarded components](split-stability.md#4-large-derivatives-in-the-discarded-components). Let $\mathcal D$ be the truncated Abelian excess $D$ of (6) there. All projected periods are unchanged, and the scalar has the required traces, since the changes to the reference are compactly supported within the exterior. Retain the same auxiliary fields in the balls.

For clarity distinguish the magnetic vectors $B_*,B$ from the projected connection $A$ from the corresponding components $\widehat B_*,\widehat B$ of the actual curvature of $\mathcal A$. They differ by at most $C|P|^2$ pointwise. Denote the actual curvature perpendicular to the torus by $F_\perp$. Use the free threshold $K_*=2\|B_{*,0}\|_\infty$, with $B_{*,0}$ the reference free field. Keep both the discarded magnetic squares in the truncation and the scalar squares from (5). The result is
$$
\begin{split}
 \Delta(U)\ \ge\ c\Big(&\mathcal D+\|P\|_2^2+\|D_A Y\|_2^2
                 +\|F_\perp\|_2^2+\|(|\widehat B|-K)_+\|_2^2\\
             &+\|(|\widehat B_*|-K_*)_+\|_2^2
                    +\|D_\mathcal A(X-S)\|_2^2+\lambda\|X-S\|_2^2
                    +\int_J V(X)\Big).                             \tag{9}
\end{split}
$$
For (9) apply (7)–(10) of the exterior minimum with **no potential term** to $\widehat U$. The argument there uses only nonnegativity of the potential and its vanishing on the reference. Keep the exact gaps $|z|^2/2-H_K(z)=(|z|-K)_+^2/2$ on the actual components before the Lipschitz estimate passing to the projected components. Finally use (5) and add back the original potential. This proves nonnegativity at once.

We need a more precise bound on the free component for flux measurements:
$$
                    \|\widehat B_*-B_{*,0}\|_2^2\le C\Delta(U).      \tag{10}
$$
The projected free magnetic truncated excess is nonnegative and bounded by $\mathcal D$, because the broken truncated problem separately has its own lower bound. Replacing the projected free curvature in it by the actual component costs at most $C K_*\|P\|_2^2$. Add the free tail square retained in (9) to recover the actual free quadratic energy excess. This bounds that excess above by $C\Delta(U)$. In expanding the squared difference in (10), the cross term against $B_*-B_{*,0}$ vanishes by whole-space gradient orthogonality, with the auxiliary fields unchanged. The remaining cross term costs at most $C\|B_{*,0}\|_\infty\|P\|_2^2$. This proves (10) without an $L^4$ estimate for $P$.

Here are the local consequences. By (9) and the magnetic thresholds, the curvature square on any unit ball centered in $I$ integrates to at most $C(\beta+\Delta(U))$. Also
$$
           \|Y\|_6^2+\|(|Z|-v)_+\|_6^2\le C\Delta(U).                \tag{11}
$$
For $Y$ use the norm derivative, extension by zero and the three-dimensional Sobolev inequality. For $Z$ project radially onto the disk of radius $v$ in the truncated Abelian problem. This saves at least half the squared $L^2$ norm of $d(|Z|-v)_+$ in energy and costs nothing in the other terms. Thus this saving is at most $\mathcal D$. The positive part vanishes off the alteration and Sobolev applies.

To control the local energy of $D_A Z$, compare in the same problem with $fZ$, where $f$ is zero on the unit ball, one outside its double and $|df|^2/(1-f^2)\le C$ where $f<1$. On the intermediate annulus $|D_A(fZ)|^2\le |D_A Z|^2+C|Z|^2$. Hence on the unit ball
$$
                 \int |D_A Z|^2 \le 2\mathcal D+C\int_{B_2}|Z|^2
                                    \le C(\Delta(U)+v^2)
$$
by (11). The norm of the full gradient of $S$ is bounded by $C(|D_A Z|+|D_A Y|+|P|)$ since $S$ is bounded. Use (9) to pass from $S$ to $X$ and to bound the original potential. The distance term follows from $|X-S|+|Y|+|Z|$. This proves (1), with constants independent of $L,v,R$ in the indicated ranges.

For later use $\int_J V(S)\le C\Delta(U)$. Where $|X-S|\le1$ this follows from the bounded derivative of the moment maps on a bounded ball, the sum of squares form of $V$ and (9). Elsewhere $V(S)$ is bounded by $C|X-S|^2$.

## 4. The time interval

Use temporal gauge and the [smooth Yang–Mills–Higgs evolution argument](k3-half.md#4-smooth-data-and-the-measured-rotation) with its nonnegative quartic potential. Here the initial velocities have compact support, so one can localize the initial fields outside the support of all momenta without changing Gauss. The unperturbed ends are time dependent. By finite propagation their influence cannot reach $J$ by time $L/32$ for large $L$, since they were modified only inside radii $L/\ell^3$. Throughout the interval the perturbation is supported strictly inside $I$, since $1/5-1/32>1/8$ and $3/8+1/32<7/16$. Hence the Hamiltonian difference in $J$ is conserved, by the local energy identity or comparison with the smooth unperturbed evolution.

The supremum $M(U(t))$ is continuous by smoothness and compactness of the centers. As long as it is at most $\eta$, (1) gives
$$
   0\le\Delta(U(t))\le a,\qquad
   \tfrac12\int_J(|\dot{\mathcal A}|^2+|\dot X|^2)\le a,\qquad
   M(U(t))\le C(\beta+a).
$$
Take $a_0$ small enough that $C(\beta+a_0)<\eta/2$. A first time at $\eta$ in either time direction is impossible. This proves the dynamical part of (1). It concerns the annulus where the excess is conserved, without placing a reflecting boundary in the hyperbolic evolution.

## 5. The transport measurement

At $t_0$ use $\widehat U$ from §2. Open the original ends as on the initial slice, leaving this comparison intact on $J$. The resulting spatial field has the near-minimal energy required by [the angular profile estimate](split-circuits.md#2-the-angular-profile-forced-by-the-energy). Indeed the initial reference pair has that energy, and (5), $\Delta\le a$ and the last bound in §3 give an increase of at most $Ca$. The split scalar condition holds everywhere outside the modified end balls, including throughout $J$. The piecewise smooth version suffices for the profile estimates, which use first weak derivatives, sphere slicing and the phase on open sets of nonzero scalar. The field is smooth on the entire range of radii used for the probes.

### 5.1. Sampling the circles and caps

Use [the common-center construction](split-circuits.md#4-several-radii-with-the-same-winding) with one circle, $T=\log(D/\ell)$ and $d_L=\log(L/\ell)$. For a subset of radii $r\in[L/4,L/3]$ of length at least $cL$, choose the corresponding center $y_r$ on the sphere. For each such $r$, a subset of chord radii $s\in[D,2D]$ of length at least $cD$ satisfies
$$
 \begin{split}
      h&=(v-\operatorname{dist}(S,GX_\infty))_+
                    =vT/d_L+O((1+\sqrt T)/\ell),\\
      \oint |P|\,ds_{\rm arc}&\le C/\ell,\qquad
      (2\pi)^{-1}\int_{\mathrm{cap}}F_{A,B}=b+O(1/T).                \tag{12}
 \end{split}
$$
The first estimate is uniform along the circle. The positive fractions follow by using a fixed multiple of each mean in the selection estimates. The choices can be measurable. For example in selecting a center by a bounded logarithmic moment use the first point of a countable dense sequence of directions meeting a slightly enlarged bound, by continuity in the center. All subsequent integral and circle tests are measurable.

Sample uniformly among those radii and then among their good chord radii. Take uniform initial angle, and an independent uniform start delay in $[0,D]$ from $t_0$. At every fixed path parameter, with angle changed by a prescribed rotation, the spatial probability density is at most
$$
                            C/(L D^2) .                             \tag{13}
$$
Indeed for each fixed $r$ the area element is exactly $s\,ds\,d\theta$. Integrating first on each sphere avoids taking any derivatives of the center with respect to $r$.

The free cap integral of the reference is $O(D^2/L^2)$ by the Coulomb formula. The mean square of the cap integral of $\widehat B_*-B_{*,0}$ is at most $CD^2a/L$ by Cauchy–Schwarz on the cap, then integrating in $r$ using (10). Passing to the projected free component changes the cap integral by at most $C\int_{\mathrm{cap}}|P|^2$, of mean at most $Ca/L$. Thus by (2) the projected free cap term tends to zero in probability. Torus Stokes on the cap, $F_{A,Q}=F_{A,*}+F_{A,B}/4$ and (12) give (3) in probability for the projected connection. For the true spatial connection at $t_0$ the error in each fixed representation is at most $C\oint|P|$ by unitarity. There is no gauge connection change in the scalar comparison.

### 5.2. Two timelike arcs

Starting at the sampled angle take opposite semicircles, each traversed in time $10D$ at constant angular speed. The spatial speed is at most $2\pi/10<1$. There is ample time by (2) inside $|t|\le L/32$. In temporal gauge the kinetic bound implies
$$
      \int_J\sup_{0\le u\le11D}
          |\mathcal A(t_0+u)-\mathcal A(t_0)|^2 \le C D^2 a .         \tag{14}
$$
The same holds for the scalar. In (14) the difference is a tensor in the common temporal trivialization. Use (13) and Cauchy–Schwarz on an arc of length at most $2\pi D$. The mean square of the line integral of the norm of the connection difference is at most $C D^2 a/L$. This tends to zero. By unitarity this controls the error in the actual two-path transport even for noncommuting fields.

We check the scalar along these paths. At the sampled start point, (13), (11), (9) and (14) show that in probability
$$
       |Y|+(|Z|-v)_++|S-X(t_{\rm start})|\ \longrightarrow\ 0 .
$$
For instance the sixth moment of $|Y|$ is at most $Ca^3/(LD^2)$ and the second moment of the last difference at most $C(1+D^2)a/(LD^2)$. Since $h\le |Z|$ and $\operatorname{dist}(S,GX_\infty)\le |Y|+||Z|-v|$, (12) implies $|Z|\to\alpha v$. Use the split frame there with phase of $Z$ fixed. This is also a frame for (3).

At fixed normalized arc time the joint spatial and temporal density is at most $C/(LD^3)$ by the random delay. The energy of the evolving solution is $O(L/\ell)$. For either path $\gamma$ parameterized by physical time the expectation satisfies
$$
      \mathbb E\left[D\int_\gamma |D_{\dot\gamma}X|^2dt\right]
        \le\frac{C D^2}{LD^3}
               \int_{t_0}^{t_0+11D}\int_J(|D_\mathcal A X|^2+|\dot X|^2)
        \le C/\ell .
$$
Thus the actual scalar, parallel transported back to the common starting point, varies by $o(1)$ uniformly on both arcs in probability. Simultaneous choices exist with all the stated errors tending to zero. The bounds preceding application of a representation are geometric, so the same choices work for each fixed probe. This proves (3) with its scalar interpretation.

The result gives an energy barrier and a timelike measurement in the classical rigid model. It leaves open a near-vacuum reading at fixed excess, interaction with disturbances from the ends after causal contact, and the status of these monopoles in the full quantum compactification. In particular the construction alone does not determine the magnetic set entering W17.

The [checks](checks/split_local_barrier.py) test the screened kernel, radial weights, energy algebra, collars and transport powers. They do not certify the analytic estimates.

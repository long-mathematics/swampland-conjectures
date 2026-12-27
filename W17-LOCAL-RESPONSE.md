# W17 · Retaining all four directions transverse to a fixed plane

26 December 2026 · [Plane energy](W17-PLANE-ENERGY.md) · [Bulk minimum](W17-MINIMUM.md) · [Audit](W17-MINIMUM-AUDIT.md)

The spectator average could have introduced an artificial interaction between three different sites. Here the six sources are localized separately. We restore nonconstant spectator modes of the magnetic four-form and a conformal gravitational degree of freedom, keeping the flat reference metric for the mean solution. The leading singular magnetic response is a **sum of six squares**. The divergence in the interaction persists even when the projected currents of the three sites of a column cancel in the average.

This calculation tests the iteration of a specified leading action. It makes no statement that a power divergence survives in the microscopic theory. We calculate a Taylor coefficient, with all sources smooth when differentiating.

**Follow-up, 27 December.** The [magnetic matching calculation](W17-SUSY-COMPLETION.md) gives a coset contact that cancels the leading coefficient below, including its pair subtraction, in one explicit matching prescription. The [audit](W17-SUSY-AUDIT.md) explains the gap between this identity and a full microscopic action.

## 1. An enlarged constraint problem

Write $X=(z_1,z_2,s)\in M$, $Y=(w,y)\in B\times B_2$, where $y$ are the spectator coordinates and $A_2$ is their flat torus area. Keep translation invariance in the three noncompact parallel spatial directions. Work per unit volume there, on the invariant cover in the energy units of the [constraint note](W17-BACKREACTION.md). An overline on a scalar denotes the normalized flat $y$ average. Use

$$
 \bar h=U^{-1/3}(dx_3^2+dy^2)+U^{2/3}(dX^2+dw^2),\quad
 U=W(X,w)^2,\qquad h=V(X,Y)^{1/2}\bar h,\qquad \overline V=1.
$$

Start at the smooth small-$b$ minimum with $V=1$, $G_0=-*_5 j_0$. Besides changes of the original $j$, allow magnetic variations $K$ which are closed four-forms in the seven coordinates $(X,Y)$, of zero $y$ average, with zero pullback on the ends. One may take the $L^2$ closure of smooth such variations. The potential constructions below are exact with compact support in the $X$ interior. No integral magnetic periods are changed by these variations. There are no electric data, and the four-form wedge square vanishes in seven dimensions.

Impose side values 1 and zero normal derivatives at the ends for $W,V$. Using the ten-spatial-dimensional conformal curvature identity, the magnetic constraint for $G=G_0+K$ becomes

$$
 -\tfrac92\Delta_{\bar h} V+R(\bar h)V
 =\tfrac12 V^{-1/2}|G|_{\bar h}^2
       +V^{1/4} S + \lambda b A_2 \sum_i c_i\chi_\delta^{(4)}(Y-Y_i) Z_i ,
 \qquad S=b r U^{-5/3}.
 \tag{1}
$$

Here $G_0$ can also be varied in the mean problem. The last term uses a smooth radial unit profile $\chi_\delta^{(4)}=\delta^{-4}\chi^{(4)}(\cdot/\delta)$, in normal **coordinate** volume, separately at each site. Take $Z_i|_{V=1}=U^{-2/3}e_i$ from [the localized calculation](W17-PLANE-ENERGY.md), extending the projection of $G$ as in §2. For definiteness one can take $Z_i=V^{-5/4}U^{-2/3}e_i$ with $e_i$ evaluated at $V=1$ for all $V$. Only the value at 1 and regularity of the extension matter to the leading power below. Smooth algebraic dependence on $V$ changes lower orders. We specify the extension because no complete localized action with intersecting ends is being assumed.

Indeed the conformal formula for $R(h)$ has factor $V^{-3/2}$ on the left. The magnetic norm squared scales by $V^{-2}$ and the proper fivebrane density by $V^{-5/4}$. The side mean curvature picks up $(9/4)\partial_n V$ at $V=1$, whose spectator average vanishes. Thus the measured side energy is still the mean $W$ energy. In the mean constraint the Laplacian term in $V$ averages to zero exactly. The conversion from the averaged equation to $-\Delta W$ multiplies by $WU^{2/3}/2$. In particular the first plane weight is again $p=W\psi$, including the adjoint. The factor $A_2$ in (1) is needed since $\overline{A_2\chi_\delta^{(4)}}$ has unit mass in $w$.

At $K=\lambda=0$ the linearization splits into the original scalar operator on the mean and, on zero-mean functions,

$$
 \mathcal A=-\tfrac92\Delta_{\bar h}
               +\tfrac34\big(|G_0|_{\bar h}^2+S\big).
$$

This follows by using $R(\bar h)=|G_0|_{\bar h}^2/2+S$. Both operators are coercive with the given boundary data. The usual implicit-function argument applies for smooth perturbations at fixed regulator. One can use data even or odd as appropriate at the ends to work on a doubled interval. A zero-mean magnetic variation has $W'=0$ and $V'=\mathcal A^{-1}\langle G_0,K\rangle_{\bar h}$. Its energy derivative vanishes. This holds at every smooth spectator-independent background solving the mean constraints. In particular there is no mean versus zero-mean block in the bulk Hessian.

## 2. Local magnetic coefficient

All profiles are fixed and smooth, $b>0$ sufficiently small. In the expansion in $\lambda$, let $\mathcal R^{\perp}_\delta$ be the coefficient of $\lambda^2$ obtained by minimizing the quadratic bulk Hessian plus the linearized localized forcing over the zero-mean $K$, as in [equation (9)](W17-PLANE-ENERGY.md). The plane fields have already been minimized at first order. In the notation there,

$$
 p=W\psi,\quad f=p/U,\quad t=p/U^2,\qquad
 L_i=4c_i f\,\frac{\varsigma_i}{2\sqrt U}
             (\Phi_i B_i+\Phi_i^2\beta_i).
$$

Signs of the four-form components can be absorbed into $\varsigma_i$ in the squared result. The leading coefficient is

$$
 \boxed{\quad\mathcal R^{\perp}_\delta
   =-\frac{b A_2\|\chi^{(4)}\|_2^2}{2\delta^4}
       \sum_i\int_M \frac{|L_i|^2}{t}
       +o(\delta^{-4}) .\quad} \tag{2}
$$

This is for variation of the full magnetic datum subject to closure in the added sector. The mean sector contributes only $O(\delta^{-2})$ for this choice of normal smearing.

**Quadratic form.** Use unnormalized flat measure $dX\,dY$. The principal quadratic cost, including the factor one half in the Taylor expansion, is

$$
 \frac1{2b A_2}\int p\,U^{2/3}|K|_{\bar h}^2 .
 \tag{3}
$$

To verify it, average (1) first. The direct term of degree two is $|K|_{\bar h}^2/2$. Multiply by $WU^{2/3}/2$ and use $2\psi/b$ for the boundary derivative. The other terms contain $V'$ and are compact bilinear corrections on $L^2$, since $\mathcal A^{-1}$ gains two derivatives. Terms linear in $V''$ average to zero. Small $b$ gives coercivity by $G_0=O(b)$ and positive bounded metric weights.

**Direct forcing.** Separate the block of $K$ having two $X$ and two $Y$ indices. In the normal two-form indices introduce the norm obtained by leaving each $dw$ unchanged and multiplying each $dy$ by $\sqrt U$. Denote this rescaling by $T$. The density in (3) on this block is $t|TK|^2$, apart from the prefactor. This follows by raising the four indices in $\bar h$. In particular the $ww$ and $yy$ weights before applying $T$ have ratio $1:U^2$. Other blocks are orthogonal.

At a site the explicit variation of the third graviphoton is proportional to

$$
 \frac1{2\sqrt U}*_3\left(K_{XXw_1w_2}\ \pm U K_{XXy_1y_2}\right).
$$

The two coefficients come from the two diagonal entries in ABL (5.21)–(5.22). Off-diagonal entries project out of this triplet component. Fix the orientation consistently on all sites. The direct forcing in the $TK$ variables is consequently represented by

$$
 \sum_i \chi_\delta^{(4)}(Y-Y_i)\,(*_3 L_i)\wedge\Omega,
 \qquad \Omega=dw_1\wedge dw_2\pm dy_1\wedge dy_2 .
 \tag{4}
$$

Its normal factor is self-dual or anti-self-dual in the rescaled Euclidean basis, with squared norm two.

Freezing smooth coefficients at $Y_i$ in (4) costs $o(\delta^{-2})$ in $L^2$. The same bound holds for the indirect force. For example the variation through $V'$ pairs an elliptic inverse of $\langle G_0,K\rangle$ with a smeared source. The profiles $\delta^2\chi_\delta^{(4)}$ times fixed tangential coefficients tend weakly to zero in $L^2$. Applying a compact operator makes this convergence strong. The cross term with the conformal response to the localized source has the adjoint arrangement of the same two operations. More explicitly in the averaged equation the products at mixed order are smooth multiples of $V'_\lambda K$, $V'_K V'_\lambda$ and $\chi_\delta^{(4)} V'_K$, besides the direct $G$ derivative. The term with a single $V''$ again vanishes under the average. Dependence of the plane fields on the perturbation drops out by first-order stationarity.

## 3. Projection onto closed forms

The closure constraint removes **exactly half** the squared norm of (4) at leading order. This factor cancels the squared norm two of $\Omega$.

Here are details allowing the weights to vary with $X$. First cut the tangential coefficients off in the interior and smooth them. The error in the force after multiplying by $\delta^2$ is controlled by their $L^2(M)$ error uniformly in $\delta$. At each site freeze weights at $Y_i$, retaining their smooth $X$ dependence. Fourier transform in the four flat torus variables, writing $\xi=(\xi_w,\xi_y)$. The modes $\xi_y=0$ have squared norm $O(\delta^2)$ in the normalized force, by integration over the spectator. Discard them.

On the other modes the closed normal two-forms in rescaled coordinates have orthogonal projector

$$
 \Pi_\xi=\frac{(T\xi)\wedge\iota_{(T\xi)^\sharp}}{|T\xi|^2},
 \qquad |\Pi_\xi\Omega|^2
       =\frac{|\iota_{(T\xi)^\sharp}\Omega|^2}{|T\xi|^2}=1 .
$$

Here $T$ on covectors uses the same $dy$ scaling. The symbol is bounded and homogeneous of degree zero, also after any fixed number of $X$ derivatives. For the normalized force the sum of squared Fourier coefficients weighted by $|\xi|^{-2}$ tends to zero. Indeed the unweighted sum is bounded and every fixed coefficient tends to zero. Thus operations costing one inverse normal frequency give $o(1)$ in $L^2$.

For the upper bound on the minimum take the negative metric dual of the normalized force in (3), projected by $\Pi_\xi$ at each site, including the factor $b A_2/t$. In original coordinates the result has a normal primitive obtained by contraction and division by $i|T\xi|^2$ with the matching rescaling. Its norm and the norm of its first $X$ derivatives are $o(1)$. Taking the **full** exterior derivative of this primitive adds an $o(1)$ block and gives an admissible exact form. To localize the trial, multiply the primitive by a cutoff near the site. This can also be done before discarding the spectator average, and one then subtracts that average from the derivative. For fixed cutoffs the cost tends to zero: the order-zero projector applied to the normalized profile tends to zero away from its centre. For an elementary verification, localize away from the diagonal in the torus convolution kernel. Repeated finite differences of its smooth homogeneous symbol of order zero have decay $O((1+|\xi|)^{-m})$ at difference order $m$, summable for $m>4$. Fourier summation by parts therefore bounds the kernel off the diagonal, while the normalized profile has $L^1$ norm $O(\delta^2)$. The discarded spectator average has vanishing norm. This also justifies freezing the metric on the projected trials and separating distinct sites by shrinking the fixed cutoff neighbourhoods after the limit.

For the lower bound, the complementary force $(1-\Pi_\xi)$ has $o(1)$ pairing, uniformly on bounded sets of closed forms. Indeed the $(2,3)$ block of $dK=0$ expresses $d_Y K_{2,2}$ as a tangential derivative of $K_{1,3}$ up to sign. The complementary projector factors through this normal exterior derivative with one inverse frequency. Integrate the tangential derivative by parts onto the smooth compact coefficient and symbol. The preceding inverse-frequency bound applies. This argument uses the dual projection in the rescaled variables with $T$ frozen at the site as a function of $X$, so derivatives of $T$ only add bounded coefficients. Equivalently the normalized trial solves the restricted multiplication-operator equation up to $o(1)$ in the dual norm. These trials are weakly zero, so the compact Hessian correction contributes $o(1)$ as well. Coercivity and completion of the square give (2). Finite rotations can be imposed throughout by averaging the primitives, since the data and the normal volume forms are invariant.

**Remaining responses.** For fixed smooth source profiles the quadratic response at fixed $G$ in (1) is lower order. The first conformal response to a smeared plane is $O(\delta^{-2})$ in supremum norm by integrating the local seven-dimensional Green bound $C\,d^{-5}$ over three tangential directions and a normalized four-ball. The mean $W$ response is $O(1+|\log\delta|)$ as in the averaged calculation. The integral of the squared conformal response is $O(\delta^{-2})$ or smaller by testing its equation and Poincaré. In the averaged equation the only second-order conformal contributions are bounded multiples of the averaged square and of the smeared first response. Pure mean terms are controlled as in the plane note. Thus no other iteration of the displayed constraints supplies a $\delta^{-4}$ term at fixed magnetic datum.

## 4. Interaction and limits of the result

For each site $|L_i|^2/t=4c_i^2 f|\Phi_i B_i+\Phi_i^2\beta_i|^2$. Apply [the subtraction calculation, §6](W17-PLANE-ENERGY.md) to each separate site. For interior unit profiles of small radius $\epsilon$, the derivative at $b=0$ of the pair-minus-isolated difference of the integral at site $i$ is

$$
 -2R_i(X_i)J_i^0+o(\epsilon^{-3}),\qquad
 J_i^0=4c_i^2\int_M P_i^2|\nabla P_i|^2\asymp\epsilon^{-3}.
$$

Here $R_i$ is the smooth potential of the distant other column. This is strictly negative for sufficiently small radii regardless of the orientation signs. Hence the magnetic part of the $\lambda^2$ interaction has a **positive** leading cutoff dependence in this model at sufficiently weak positive $b$. The smallness of $b$ depends on the fixed profiles. The factor $\delta^{-4}$ pertains to shrinking the four-dimensional transverse regulator in the Taylor coefficient. No joint limit of $b,\epsilon,\lambda,\delta$ is asserted.

An unaveraged calculation therefore still requires short-distance matching. This conclusion concerns the particular scalar metric modes and Cartan source action in (1). It neither includes every metric and tensor degree of freedom nor fixes the contact terms required by a supersymmetric completion. A finite contribution from a new vertex could cancel or change an iterated contribution. The result gives a quantitative consistency test for such a completion.

AI-generated research note. Internal checks only.

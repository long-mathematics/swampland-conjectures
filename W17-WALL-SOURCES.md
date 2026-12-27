# W17 · Three-form energy along the wall path

26 December 2026 · [Gauge field and six-site descent](W17-WALL-SPREADING.md) · [Audit](W17-SPREADING-AUDIT.md) · [Checks](check_w17_wall_spreading.py)

**Question.** Can the gauge contribution to the Bianchi identity stop the two wall lumps from spreading? The real three-form it generates on a fixed flat metric admits a sharp comparison. A separate calculation shows why identifying a compensating object and its core prescription matters.

Use $M=\mathbb R^2_z\times B$ and the field (1) of [the wall note](W17-WALL-SPREADING.md), including its units, $q=q_{\epsilon,\rho}$, $Y_\epsilon$ and $w_*(\rho)=\rho^4/(1+\rho^2)^3$. Let a dot denote $\partial_{\log\rho}$. This note considers the **change** in a real Bianchi equation after removing a fixed vacuum. Absorb the source normalization in a positive coefficient $\lambda$. Suppress gravity, dilaton variations, background cross terms, flux quantization and dynamical response of other sources. In particular this is a ten-dimensional three-form test, with no identification of its kernel with eleven-dimensional interval exchange.

**Follow-up.** The [coupled constraint calculation](W17-BACKREACTION.md) includes gravitational and dilaton response. The [opposite-source test](W17-COMPENSATOR.md) gives a bounded product model at collision when the source tension is included, and a location-dependent force at finite interval depth. The [flux variation](W17-FLUX-RELAXATION.md) prevents interpreting the product energy as a minimum.

## 1. Eliminate the real three-form

For $dH=q\,dV_M$ the least squared norm per spectator volume is

$$
 B_\epsilon(\rho)=\langle q,Gq\rangle,\qquad G=(-\Delta_M)^{-1}.
$$

Indeed $q$ is odd across each internal edge because $s_\epsilon$ is even there and the Jacobian changes sign. Its internal mean is zero at every $z$. There is a spectral gap on this subspace. The field $H=-*_{M}dGq$ solves the equation and is orthogonal to closed $L^2$ perturbations by integration by parts. For the product with $B_2$, the pure normal component of any solution must already solve the same normal equation at each spectator point. The minimizing field is equivariant and independent of the spectator. This gives the minimum allowing all spectator dependence.

On centring $T$ at $p$ write $\Omega=\mathbb R^2\times(T-p)$ and $G_D=(-\Delta_\Omega^D)^{-1}$. Uniqueness and the reflections give

$$
 B_\epsilon=2\langle q|_\Omega,G_D q|_\Omega\rangle .
$$

The reflections descend to the torus, their fixed sides give zero trace and the two triangles give equal contributions. On the first unsmoothed triangle $q=q_\rho^{\rm free}$ with

$$
 q_\rho^{\rm free}(X)=\frac{6}{\pi^2}\frac{\rho^4}{(|X|^2+\rho^2)^4}.
$$

No derivatives across creases are needed for this comparison source.

## 2. Strict descent for the bare kinetic term

**Proposition 1.** For sufficiently small fixed $\epsilon$, $\dot B_\epsilon<0$ for every size. Hence $Y_\epsilon+\lambda B_\epsilon$ strictly decreases to zero for every $\lambda\ge0$.

**Proof.** Dilation in four dimensions gives

$$
 B_0=2\rho^{-2}
 \langle q_1^{\rm free},(-\Delta^D_{\Omega/\rho})^{-1}q_1^{\rm free}\rangle .
$$

As $\rho$ increases the domains shrink. The variational formula $\sup_v(2\int q_1^{\rm free}v-\int|\nabla v|^2)$ over zero-trace functions therefore gives $\dot B_0\le-2B_0$. Differentiability follows in the fixed domain. For later use

$$
 B_0^{1/2}\ge c
 \begin{cases}\rho^{-1}&0<\rho\le1,\\ \rho^{-3}&\rho\ge1.\end{cases} \tag{1}
$$

For small sizes use the domain at size one. For large sizes test against $\psi(z/\rho)\xi(w)$ with fixed nonnegative nonzero smooth compactly supported factors, the second supported in the triangle. The pairing is at least $c\rho^{-2}$ and the gradient norm at most $C\rho$.

Put $e=(q_{\epsilon,\rho}-q_{0,\rho})|_\Omega$. The area and distance estimates for the edge collars give

$$
 \|e\|_2+\|\dot e\|_2\le
 C\sqrt\epsilon\,\frac{\rho^4}{(1+\rho^2)^{7/2}} .
$$

This follows by integrating $(r^2+c+\rho^2)^{-8}$ over the external plane and using $|\dot q|\le4|q|$. The same bound holds up to a constant in the Dirichlet dual gradient norm by the gap. By (1) it is at most $C\sqrt\epsilon\,B_0^{1/2}$. The positive Dirichlet Green kernel gives $\|\dot q_0\|_{-1,D}\le4\|q_0\|_{-1,D}$ on the first triangle. Expanding the derivative of the quadratic form yields

$$
 |\dot B_\epsilon-\dot B_0|\le C\sqrt\epsilon\, B_0 .
$$

At large size $B_\epsilon=O(\rho^{-6})$ by the same gap and direct integration of $q^2$. This proves the result. The bare energy diverges at zero size when $\lambda>0$.

## 3. What happens on subtracting two isolated self terms?

The free-space potential and kinetic norm are

$$
 u_\rho(X)=\frac{|X|^2+2\rho^2}{4\pi^2(|X|^2+\rho^2)^2},
 \qquad -\Delta u_\rho=q_\rho^{\rm free},\qquad
 \int_{\mathbb R^4}q_\rho^{\rm free}u_\rho=\frac1{5\pi^2\rho^2}.
$$

The last integral reduces to $\frac{3}{2\pi^2\rho^2}\int_0^\infty t(t+2)(1+t)^{-6}\,dt$.

**Proposition 2.** The difference

$$
 \mathcal R_\epsilon=B_\epsilon-\frac2{5\pi^2\rho^2}
$$

has a finite strictly negative limit at zero, independent of the smoothing in §2. It satisfies

$$
 |\dot{\mathcal R}_\epsilon|\le C w_*(\rho). \tag{2}
$$

Consequently $Y_\epsilon+\lambda\mathcal R_\epsilon$ decreases strictly from a finite limit to zero for all sufficiently small positive $\lambda$. Its derivative is still bounded above by $-c w_*$, so the [six charged fillings](W17-WALL-SPREADING.md) can be included at small enough amplitude.

**Proof.** In the gradient Hilbert space $\dot H^1(\mathbb R^4)$ let $\Pi$ project onto the closure of $C_c^\infty(\Omega)$ extended by zero. Then $\Pi u_\rho$ is the Dirichlet solution on $\Omega$ extended by zero. Orthogonality gives

$$
 \mathcal R_0=-2\|(1-\Pi)u_\rho\|_{\dot H^1}^2 .
$$

In the right side one can replace $u_\rho$ by $\chi u_\rho$, where $\chi$ vanishes near zero and is one outside a ball compactly contained in $\Omega$. The removed part is in the projected space. The cut-off function times the potential converges in the gradient norm to $\chi/(4\pi^2|X|^2)$, and

$$
 \dot u_\rho=-\frac{\rho^4}{\pi^2(|X|^2+\rho^2)^3}.
$$

After cutoff its gradient norm is $O(\rho^4)$ for $\rho\le1$. The limit of $\mathcal R_0$ is strictly negative since the limiting gradient is nonzero outside the domain. At large size both $u_\rho$ and $\dot u_\rho$ have gradient norm $O(\rho^{-1})$ by scaling.

For the smoothing error pair $e$ with $G_D q_0$ and itself. On the edge collars $0\le G_D q_0\le u_\rho$ and $|G_D\dot q_0|\le4u_\rho$ by positivity and domain comparison. The collar $L^2$ norm of $u_\rho$ is uniformly bounded for $\rho\le1$ since the internal distance is bounded below and only the two external directions are unbounded. Thus the difference and its derivative are $O(\sqrt\epsilon\,\rho^4)$ there. For large size use §2. This proves (2). The same bounds hold for two log derivatives by the same argument. In particular the size-dependent subtraction has no residual term of order $\rho^2$ in this model.

### The finite constant and the direction of the residual force

In fact

$$
 \mathcal R_\epsilon(0)=-\frac{\sqrt3\log 3}{2\pi},\qquad
 c w_*(\rho)\le\dot{\mathcal R}_\epsilon\le Cw_*(\rho)
 \tag{2a}
$$

for all sufficiently small fixed $\epsilon$, where the argument zero denotes the limit.

First write $h_\rho=(1-\Pi)u_\rho$. It equals $u_\rho$ off $\Omega$ and is harmonic inside, with its prescribed boundary values. The gradient limit $h_0$ is harmonic near the origin. By projection and the free Poisson equation,

$$
 \|\nabla h_0\|_2^2
 =\lim_{\rho\downarrow0}\langle\nabla u_\rho,\nabla h_0\rangle
 =\lim_{\rho\downarrow0}\int q_\rho^{\rm free}h_0=h_0(0).
$$

The last step follows from local continuity and the vanishing $L^{4/3}$ tail of the density off any ball. The difference $1/(4\pi^2|X|^2)-h_0$ in $\Omega$ is the Dirichlet Green function with pole at zero.

In uncentred coordinates this Green function is the image sum

$$
 \frac1{4\pi^2}\sum_{\ell\in\Lambda}
 \left(\frac1{|z|^2+|w-p-\ell|^2}
       -\frac1{|z|^2+|w-\bar p-\ell|^2}\right),
 \qquad\Lambda=\mathbb Z[\omega].
$$

The paired terms are $O(|\ell|^{-3})$ locally away from poles. Side reflections interchange the two centre lattices. Reindexing a circular cutoff by bounded shifts costs $O(1/R)$ at radius $R$, so the boundary values vanish. At external infinity summing the absolute differences bounds the function by $O(1/|z|)$ uniformly in the triangle, by the mean value theorem. Uniqueness follows from the maximum principle, or the Dirichlet gap. The harmonic extension $h_0$ also decays there. Indeed $0\le h_\rho\le u_\rho$ by testing the Dirichlet problem with positive and negative parts, and the bound passes to the limit away from zero.

Put $d=p-\bar p=(1+2\omega)/3$. Removing the pole gives

$$
 -4\pi^2 h_0(0)=\lim_{s\downarrow1}
 \left(\sum_{\ell\ne0}|\ell|^{-2s}
           -\sum_\ell|\ell+d|^{-2s}\right).
$$

The limit is justified by the same paired convergence. The union of $\Lambda,\Lambda+d,\Lambda-d$ is the lattice $d\Lambda$, with $|d|^2=1/3$. The two shifted sums agree. Thus the difference equals $(3-3^s)Z_\Lambda(s)/2$ where $Z_\Lambda(s)=\sum_{\ell\ne0}|\ell|^{-2s}$. Counting lattice cells in a disk gives $\pi R^2/(\sqrt3/2)+O(R+1)$, hence residue $2\pi/\sqrt3$ at one by partial summation. The difference tends to $-\sqrt3\pi\log 3$. This proves the first part of (2a).

For the second part,

$$
 \dot{\mathcal R}_0=-4\int_{\mathbb R^4}q_\rho^{\rm free}\,\dot h_\rho .
$$

Outside $\Omega$, $-\dot h_\rho=\rho^4/(\pi^2(|X|^2+\rho^2)^3)>0$. Inside it is the positive harmonic extension. For $\rho\le1$ it is bounded below on a fixed small central ball by $c\rho^4$, by comparing the boundary values to $\rho^4$ times those at size one. The ball carries a uniformly positive free mass. For $\rho\ge1$ use a fixed positive fraction of the free mass with $\rho<|X|<2\rho$ and internal distance greater than $b$ from the centre, outside the triangle. There $-\dot h_\rho\ge c\rho^{-2}$. The smoothing errors above are at most $C\sqrt\epsilon\,w_*$ for the derivative. This proves (2a).

Thus in the subtracted model the residual term always **opposes** spreading along this family. The coupling threshold for a strictly negative derivative at every size, apart from the borderline, is

$$
 \lambda_*=\inf_{\rho>0}\frac{-\dot Y_\epsilon}{\dot{\mathcal R}_\epsilon}\in(0,\infty).
$$

There is a useful check at stronger coupling. Write $y_\infty=(2/\pi)\int_B W=\sqrt3/\pi+O(\epsilon)$. The total at zero size is $2-\lambda\sqrt3\log 3/(2\pi)$ and the large-size tail is $(y_\infty-2\lambda/(5\pi^2))\rho^{-2}+O(\rho^{-4})$. For $4\pi/(\sqrt3\log 3)<\lambda<5\pi^2 y_\infty/2$ the former is negative and the tail positive. A maximum on the path is then unavoidable even without an extra source. This is a test of the subtraction convention.

The subtraction is a **specified comparison** to free-space fields at the *same size*. It changes the force and would need to be supplied by some other physical energy to be used as a cancellation in the action. Its finite limit does not compute the rest tension of a singular brane.

## 4. An opposite source can reverse the small-size force

Suppose an additional, fixed, smooth density $-J$ really remains in the reduced equation, where $J$ is odd under the reflections, rotation invariant, compactly supported in $z$ and smooth on the cover. One example is a positive radial bump of integral one at $P_+=(0,p)$ minus its mirror at $P_-=(0,\bar p)$, with small disjoint supports. Take $v=GJ$, $D_J=J(P_+)-J(P_-)$ and $C_\epsilon=\int_M q_{\epsilon,\rho}v$. Subtract the constant $\langle J,GJ\rangle$ from the energy. Then the three-form contribution is $\lambda(B_\epsilon-2C_\epsilon)$, or $\lambda(\mathcal R_\epsilon-2C_\epsilon)$ in the comparison of §3.

**Proposition 3.** For each fixed smooth $J$ and small enough $\lambda>0$ the bare total still decreases strictly along the gauge path. In the subtracted comparison with $D_J>0$, the path instead has a unique maximum at small positive size. Writing $E=Y_\epsilon+\lambda(\mathcal R_\epsilon-2C_\epsilon)$, it satisfies

$$
 \rho_{\rm max}^2=\frac{\lambda D_J}{4k_\epsilon}+O(\lambda^2|\log\lambda|),
 \qquad
 E(\rho_{\rm max})-E(0)=\frac{\lambda^2 D_J^2}{16k_\epsilon}
           +O(\lambda^3|\log\lambda|).
$$

These statements concern a one-parameter family. A maximum on it gives no lower bound on a minimax over other paths.

**Proof.** In balls around the centres Taylor-expand $v$ to third order. Odd terms integrate to zero, and for the free density $\int X_i X_j q_\rho^{\rm free}=\delta_{ij}\rho^2/2$. The fourth absolute moment on a fixed ball is $O(\rho^4(1+|\log\rho|))$. Tails outside the balls, including the smoothing, contribute $O(\rho^4)$ to the bounded test and to the errors in the constant and quadratic moments. These bounds also hold under one or two log derivatives of the remainders by differentiating the density. Hence

$$
 C_\epsilon=v(P_+)-v(P_-)-\tfrac14 D_J\rho^2+
 O(\rho^4(1+|\log\rho|)).
$$

At large size $\dot C_\epsilon=O(\rho^{-3})$ by the gap and the $L^2$ bound on $\dot q$. For the bare energy the negative term $\lambda\dot B_\epsilon\le-c\lambda\rho^{-2}$ dominates the cross derivative near zero. Elsewhere the ratio $|\dot C_\epsilon|/w_*$ is bounded. This proves the first assertion.

For the subtracted energy put $t=\rho^2$. Near zero

$$
 \dot E/t=\lambda D_J-4 k_\epsilon t+
 O\big(t^2+\lambda t(1+|\log t|)\big).
$$

The remainder has the same bound under $t\partial_t$. For fixed small $t_0$, the derivative is negative on $t\ge t_0$ at sufficiently small coupling, by (2) and the large-size estimate. Below $t_0$, the displayed expression is positive for $t\le c\lambda$ and negative for $C\lambda\le t\le t_0$ with suitable fixed $c,C$. On the intervening interval its $t$ derivative is $-4k_\epsilon+o(1)$. This proves uniqueness and the expansion of the zero. Substitution in the energy gives the height.

If $J$ vanishes in neighbourhoods of both centres, harmonic mean value on the balls gives $\dot C_\epsilon=O(\rho^4)$, without the logarithm. The weak-coupling descent of §3 then survives. The smallness threshold need not be uniform as a bump shrinks.

## 5. A point compensator with only a constant self subtraction is ill posed

There is a stronger warning for a ten-dimensional point prescription. Take $J=\delta_{P_+}-\delta_{P_-}$ on $M$ and discard **only** its infinite fixed self term. On smooth gauge fields the remaining expression

$$
 Y(A)+\lambda\big(\|q_A\|_{-1}^2-2\langle q_A,GJ\rangle\big) \tag{3}
$$

is unbounded below for every $\lambda>0$ in the same framed class. This even holds with the six site traces fixed. Here the negative norm is the minimal kinetic norm as in §1, also defined for sources admitting an $L^2$ primitive. The interaction uses the distributional Green solution, which near $P_+$ equals $1/(4\pi^2|X|^2)$ plus a smooth function.

**Proof.** Fix any smooth member of the root path and a unit Cartan generator $T_0$ orthogonal to $m$, so it centralizes the root group. On the normal four-space centred at $P_+$ choose a real one-form

$$
 \beta=f(X)(X_1dX_2-X_2dX_1+X_3dX_4-X_4dX_3),
$$

where $f$ is nonzero, smooth, invariant under the two coordinate rotations and supported in $1<|X|<2$, $|(X_3,X_4)|>1/4$. The last two coordinates are internal. With the indicated orientation,

$$
 \int |X|^{-2}d\beta\wedge d\beta
   =2\int |X|^{-3}d|X|\wedge\beta\wedge d\beta>0 .
$$

Indeed the standard contact form on the unit three-sphere has positive contact volume, and the derivative of the scalar factor drops out. Meanwhile the unweighted integral is zero by Stokes.

For small $l>0$ add $a_l T_0$ times the pullback of $\beta$ by $X\mapsto X/l$, extending by zero. This is equivariant, misses the fixed columns, does not change the bundle and has vanishing curvature cross trace with the original field. The increase in $Y$ is $O(a_l^2)$. The added density $b_l\,dV_M$ is a positive constant times $a_l^2$ times the pullback of $d\beta\wedge d\beta$. Thus

$$
 \|b_l\|_{-1}\le C a_l^2/l,\qquad
 \langle b_l,GJ\rangle=c a_l^2/l^2+O(a_l^2),\qquad c>0 .
$$

For the first bound use the explicit scaled primitive $\beta\wedge d\beta$, whose three-form norm scales as $l^{-1}$. For the second use the local Green singularity and the positive integral. Taking $a_l^2=l^{3/2}$ makes even the three-form norm of the change tend to zero while its attraction to the prescribed source diverges. Cauchy–Schwarz controls the cross term with the original smooth density. This proves the assertion.

In contrast every fixed smooth source in §4 gives a lower bound $-\lambda\langle J,GJ\rangle$ for (3) by completing the square. The point limit is not uniform. The perturbations in §5 have unbounded pointwise curvature. This exposes a failure of a proposed zero-width functional extrapolated without a cutoff. It supplies no ultraviolet instability theorem for string theory.

## Charge accounting

A wall tube with a compensating exterior, a wall field with a separate surviving source, and a bulk brane being converted into gauge charge have different Bianchi data. No additional copy of the converted charge should be inserted by default. Smooth densities here specify the **real** current only. To represent a compensating object on the compactification one also needs its opposite integral equivariant class and its defect theory. A brane at finite interval height requires a different kernel. Neither (3) nor the isolated subtraction in §3 determines that kernel or the microscopic self-force.

AI-generated research note. Internal audit only.

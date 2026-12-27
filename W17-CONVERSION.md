# W17 · From a bulk fivebrane pair to wall instantons

26 December 2026 · [Constraint derivation](W17-BACKREACTION.md) · [Compensators](W17-COMPENSATOR.md) · [Audit and literature](W17-CONVERSION-AUDIT.md) · [Checks](check_w17_conversion.py)

**Follow-up.** The [incoming minimum](W17-MINIMUM.md) separates the smooth and concentrating limits. The [seven-plane calculation](W17-PLANE-ENERGY.md) gives the first split-field correction, and the [unaveraged response](W17-LOCAL-RESPONSE.md) identifies a short-distance term that survives isolated-source subtraction. The formulas below remain trial-family results.

## What changes on including gravity?

For the Reece–Rudelius (RR) Wilson columns, a pair of opposite unit point sources has a continuous energy match to the shrinking instanton–anti-instanton pair in an explicit family of time-symmetric, gravitating initial data. At a wall, broadening the two cores together **lowers** this energy to second order in their size. The coefficient is strictly nonzero at every finite interval length. The same coefficient measures the cost of pulling the two point sources off that wall. Keeping only the ten-dimensional massless fields loses this quadratic term.

This calculation includes the magnetic four-form, gravitational constraints, interval size mode and anisotropic wall gauge stress in a two-derivative bulk model with leading Yang–Mills walls. It gives the energy of a specified family, without minimizing over gravitational data. Indeed [a charge-preserving flux variation](W17-FLUX-RELAXATION.md) strictly lowers the incoming energy with both sources fixed. The [second-moment test](W17-CORE-MOMENTS.md) gives a quantitative criterion for a localized modification to reverse the small-size sign. The calculation does not derive the short-distance Hamiltonian of the intersecting orbifold defects. In particular a match of limiting energies does not construct a transition in the microscopic Hilbert space.

## 1. Setting and energy scale

Use [the six-site Wilson field](W17-WALL-SPREADING.md) and its [finite-radius cutoff, §1](W17-WALL-CAP.md). The spectator fibre is $B_2$, and the normal internal torus is $B=\mathbb C/\mathbb Z[\omega]$ of side one, $\omega=e^{2\pi i/3}$. Write $X=D_R\times B$ for the external normal disk times the torus and $N=X\times[0,H]$. Let $x_\pm=(0,p_\pm)$ be the two centres of the equilateral triangles in that construction. The separation is $1/\sqrt3$. Wall one is at $H$. The three fixed points of the spectator in each column do not multiply the energy by three. Use units $T_5\operatorname{area}(B_2)/3$ per external longitudinal volume.

Take the positive Green kernel $G$ of $-\Delta_N$ with Dirichlet side and Neumann end faces. A wall density acts by the boundary trace of this same kernel. Use the downstairs gravitational coupling and put $b=2\kappa_{11}^2 T_5$ in units of the first side cubed. We use the unit-tension matching of the smooth isolated problem. The [derivation](W17-BACKREACTION.md) specifies precisely which terms are retained. The disk fixes the energy reference, since the net mass sources a two-dimensional zero mode even though the total signed charge vanishes.

For two distinct unit sources with opposite orientations let

$$
 g=G(P_+,P_-),\qquad
 m=m(g)=\frac{2}{1+\sqrt{1+4bg}},\qquad
 D_0=1+bgm^2=2-m .
$$

**Point-pair energy.** In the product initial data of the derivation the energy is exactly

$$
 E_{\rm pair}=2m,\qquad \frac{dE_{\rm pair}}{dg}=-\frac{2bm^3}{D_0}. \tag{1}
$$

The point notation denotes limits of regularized sources, with distinct supports in the limit. For one sign alone the isolated energy is exactly the charge magnitude, both on the wall and in the bulk. For two opposite signs the first correction to 2 is $-2bg$. There is no independent subtraction of the isolated three-form energies. The cancellation is already in the energy constraint.

## 2. A common coefficient on the two sides of the transition

Now set $P_\pm=(x_\pm,H)$ and evaluate $g,m,D_0$ there. Define

$$
 \mathcal L=\Delta_{X,+}G(P_+,P_-)
   =\frac2H\sum_{n=1}^\infty\left(\frac{n\pi}{H}\right)^2
      G_{X,n}(x_+,x_-)>0,\qquad
 A=\frac{bm^3}{D_0}\mathcal L . \tag{2}
$$

Here $G_{X,n}$ inverts $-\Delta_X+(n\pi/H)^2$ with Dirichlet side. The same Laplacian in the other argument has the same value. Every term is positive by the heat kernel, and separation of the columns gives exponential convergence. The massless term in the Neumann expansion is harmonic near the other column. In the large-disk limit the finite coefficient $\mathcal L$ can be computed from the massive image sums even though $g$ itself requires an infrared prescription.

**Theorem.** Fix $H,R$ and the wall cutoff, with the core supports strictly inside the disk. For sufficiently small $b>0$ the following hold in the specified constrained family.

* For point sources arriving at depths $h_+,h_-$ from wall one,

$$
 E_{\rm in}=2m+A(h_+^2+h_-^2)+O_b((h_++h_-)^4).
$$

* For equal gauge sizes $\rho$ on wall one,

$$
 E_{\rm out}=2m-A\rho^2-k_c\rho^4+
 O\!\left(\rho^6+b\rho^4(1+|\log\rho|)\right),\qquad k_c>0. \tag{3}
$$

The error has the same order after $\partial_{\log\rho}$, with constants uniform for $0<b\le b_0$. In particular the limits agree. For $h_+=h_-=h$, the incoming coefficient of $h^2$ is twice the magnitude of the outgoing coefficient of $\rho^2$. The sign pertains to a change of branch. There is no assertion that $h$ and $\rho$ are canonically normalized coordinates of a single smooth moduli space.

* Given any finite upper size $S$, take the side radius $R>2K\sqrt{1+S^2}$ with $K$ the cutoff constant of [the cap construction](W17-WALL-CAP.md). For all sufficiently small $b>0$ depending on this box and $S$, the outgoing path decreases strictly throughout $0<\rho\le S$. Thus for any desired positive final energy one can first choose a finite size and box and then take sufficiently weak coupling in these units. No uniform infinite-box limit at fixed coupling is asserted.

**Incoming proof.** The normal derivatives of the Green kernel vanish at each Neumann face, including the mixed first derivative between its two distinct arguments. Even reflection gives an expansion in even powers of each depth. Harmonicity in five dimensions gives $\partial_s^2G=-\Delta_XG$ off the pole. Consequently

$$
 G((x_+,H-h_+),(x_-,H-h_-))
 =g-\tfrac12\mathcal L(h_+^2+h_-^2)+O((h_++h_-)^4).
$$

Equation (1) gives the assertion. The trace of a bulk unit approaching the wall already has the Neumann image factor. Counting a second wall unit on arrival would be incorrect.

## 3. Outgoing proof including nonlinear response

Write $y,q$ for the normalized Yang–Mills energy and signed Chern densities on $X$. Put $f_\pm=(y\pm q)/2$, $\mu_\pm=f_\pm d^4x$. They are positive measures exchanged by reflection. On fixed small balls about $x_\pm$ the like-sign density is exactly

$$
 Q_\rho(Z)=\frac{6\rho^4}{\pi^2(|Z|^2+\rho^2)^4},
$$

and the other density vanishes there. Outside those balls the densities and the traceless wall stress are $O(\rho^4)$ with any fixed number of spatial derivatives and one log-size derivative. The stress vanishes identically in the balls by (anti)self-duality. These facts follow from the exact linear models of the fold and the pure gauge cutoff. The bare mass is

$$
 \mu_\pm(X)=1-\tfrac12 k_c\rho^4+O(\rho^6).
$$

Here $k_c=k_\epsilon+O(K^{-6})>0$ for sufficiently large $K$ by [the derivative estimate](W17-WALL-CAP.md). The expansion at the cutoff follows by smooth dependence on $\rho^2$ away from the centres.

For a smooth test $v$ on the relevant ball and bounded elsewhere on the support,

$$
 \int v\,d(\mu_\pm-\delta_{x_\pm})
 =(\mu_\pm(X)-1)v(x_\pm)+\tfrac14\rho^2\Delta_Xv(x_\pm)
  +O\!\left(\rho^4(1+|\log\rho|)\|v-v(x_\pm)\|_*\right). \tag{4}
$$

The norm takes four derivatives on the ball and the supremum on the remaining support. The identity uses the full-space moment $\int Z_i Z_jQ_\rho=\rho^2\delta_{ij}/2$, odd cancellation, and the truncated fourth moment $O(\rho^4(1+|\log\rho|))$. Tail errors of degree two are $O(\rho^4)$. Differentiating the density proves the same remainder bound for the log derivative, with the product rule for size-dependent tests.

First work with the flat transverse product equations of [the derivation](W17-BACKREACTION.md). Write the effective measures as $a_\pm=W_\pm\mu_\pm$, with

$$
 W_\pm(X')=\frac1{1+b\int G(X',Y')\,da_\mp(Y')},\qquad
 M=\int da_+=\int da_- .
$$

In these expressions wall points are evaluated at $s=H$. The comparison at $\rho=0$ is $W_\pm^0(X')=(1+bmG(X',P_\mp))^{-1}$. We have on a fixed neighbourhood of the respective core and in supremum norm on the remaining support

$$
 W_\pm-W_\pm^0=O(b\rho^2),\qquad \dot W_\pm=O(b\rho^2). \tag{5}
$$

The local estimate holds also with four spatial derivatives. Indeed insert the point solution in the integral map. On the two separated balls (4) applies to the smooth cross kernel times the point weights. In the remainder the sources are $O(\rho^4)$ and the boundary kernel is uniformly integrable. The map has Lipschitz constant $O(b)$ on the relevant support norms, since each opposite peak is separated, including from the support of the other density. The log derivative of the map satisfies the same operator bounds using $|\dot Q_\rho|\le4 Q_\rho$. Inverting by contraction gives (5). More details including the stress correction are in [§4 of the constraint calculation](W17-BACKREACTION.md).

Let $\delta\mu=\mu_+-\delta_{x_+}$ and use reflection for the other column. Write $G_-(x)=G((x,H),P_-)$. Expanding the inverse at the centre and using $M-m=W_+(x_+)-m+\int W_+d\delta\mu$ gives

$$
 \begin{aligned}
 D_0(M-m)
 &=\int [1-bm^2(G_--g)]W_+\,d\delta\mu +O(b^2\rho^4)\\
 &=\int (2W_+^0-m)\,d\delta\mu +O(b\rho^4).
 \end{aligned} \tag{6}
$$

For the first line use the reflected identity $\int G_-da_+-gm=g(M-m)+\int(G_--g)W_+d\delta\mu$. The error in replacing $W_+$ by $W_+^0$ follows from (4)–(5). The identity $[1-bm^2(G_--g)]W_+^0=2W_+^0-m$ uses $m+bgm^2=1$. All estimates persist with one log derivative by the preceding bounds.

The tangential gradient $\nabla_XG_-(x_+)$ vanishes by rotation of the external disk and the order-three internal rotation fixing both centres. Thus

$$
 W_+^0(x_+)=m,\qquad
 \Delta_X W_+^0(x_+)=-bm^3\mathcal L .
$$

The test in (6) varies by $O(b)$ on the support, with the local derivative bounds of (4). Inserting (4) into (6) and multiplying by $2/D_0$ yields the expansion (3), since $m/D_0=1+O(b)$. The wall stress correction changes the energy and its log derivative by $O(b\rho^4)$ by [the collar estimate](W17-BACKREACTION.md). This proves the outgoing formula for the actual anisotropic gauge stress of the trial.

**Strict derivative.** For fixed geometry $A/b$ is bounded below by a positive constant at weak coupling. On a sufficiently small size interval the log derivative of the error in (3) is dominated by $A\rho^2+2k_c\rho^4$. On any remaining compact size interval the constrained energy and its derivative converge to the bare ones with error $O(b)$. The strictly negative bare derivative there is bounded away from zero. This proves the last assertion. A bound on energy values alone would have been insufficient.

## 4. Migration and the outgoing path

For point columns let $j_R(y)$ be the convolution of the disk heat kernel at $(0,0)$, the torus heat kernel between the columns and the circle heat kernel at $y$ of circumference $2H$, integrated over positive time. Then the Neumann kernel is $j_R(u-v)+j_R(u+v)$. The disk cutoff keeps the constant mode finite. The circle kernel decreases up to its antipode. As in [the rigid minimax argument](W17-TRANSPORT.md), any rigid path from $(0,0)$ to first arrival at $H$ crosses $u+v=H$ and the diagonal attains the optimal Green minimum. Since (1) is decreasing in $g$, the precise rigid energy barrier in this family is

$$
 2m(j_R(0)+j_R(H))-2m(2j_R(0))
   =2b[j_R(0)-j_R(H)]+O_R(b^2)>0
$$

for positive $b$ (the exact difference is positive). The energy at $(H,H)$ agrees with that at $(0,0)$. Equation (3) supplies an outgoing gauge path with no further peak in this model, joined through the common point limit. In the large-disk limit the **first-order coefficient** has the finite difference of [the migration calculation](W17-TRANSPORT.md). At $H=1$ that difference is approximately $0.166206819$, while $\mathcal L$ is approximately $3.637647762$. The [checks](check_w17_conversion.py) use two representations for the latter.

This supplies a comparison for the outgoing part of hypothesis 3 in [the full transfer argument](W17-TRANSFER.md). That argument also needs a lower bound on all nearly minimal competitors. Neither the product ansatz nor a tunnel through the point-pair limit gives that bound for the microscopic theory. In particular the availability of the initial singular pair at the trivial wall is a separate hypothesis.

## 5. Which source remains?

For an exterior class $\beta(\chi_m)$, the oriented brane class needed to cancel it is $-\beta(\chi_m)$. Full conversion transfers this same compensating class to the wall. The labels $+,-$ above are by *deposited* charge. If the exterior uses the sign of the root in [the gauge note](W17-WALL-SPREADING.md), reverse the assignment for the compensating tube. The energies are invariant under simultaneous exchange. The resulting wall field carries its own opposite column. Charge conservation does not demand a second, coincident copy of the old source. Conversely it does not exclude additional neutral pairs, surviving defects, or a localized change of the tensor state. These have different energies, treated in [the compensator calculation](W17-COMPENSATOR.md).

For the smooth path at equal interval length and first torus side, the large-box derivative ratio in [the anisotropy calculation](W17-CORE-MOMENTS.md) is about 0.323511. In its matched-source model, reducing the internal second moment by more than this fraction while keeping the external moment fixed reverses the local sign. This is a sensitivity threshold. We have no measurement of that reduction in the singular theory.

A resolution of W17 would have to identify which microscopic state is permitted, compute the change of its energy at conversion and show either a long-lived confining state or an exclusion covering the alternatives. The present calculation supplies a definite gravitational contribution and a test of the required residual energy. The [audit](W17-CONVERSION-AUDIT.md) records the scale limitations.

AI-generated research note. Internal verification only.

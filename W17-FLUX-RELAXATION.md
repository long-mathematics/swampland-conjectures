# W17 · A charge-preserving variation lowers the product-pair energy

26 December 2026 · [Conversion](W17-CONVERSION.md) · [Constraint ansatz](W17-BACKREACTION.md) · [Audit](W17-CONVERSION-AUDIT.md)

**Follow-up.** The [bulk minimization](W17-MINIMUM.md) gives an exact global certificate at weak coupling, a recovery construction and the point-limit curvature obstruction. The [localized response](W17-PLANE-ENERGY.md) studies the additional plane fields.

## Why test the magnetic field separately?

The explicit product initial data solve the gravitational and magnetic constraints. This does not imply that the Brown–York energy is minimized at fixed charges. There is a strict test within the same two-derivative model. The product pair can lower its energy with both sources held fixed, even in the limit of small separated source radii.

We work with the **incoming** branch. Use two smooth positive bulk source densities $r_+,r_-$ of unit mass related by the reflection exchanging the columns, supported in disjoint small balls. For the limiting assertion let the radii tend to zero at two distinct reflected points, possibly on the same end face. A bulk approximation approaching a face carries the full unit on the interval. The face itself has no additional current in this test. Take $\hat g$ flat as a reference and keep the side radius, interval and coupling $b>0$ fixed. Use the symmetry of the RR columns and the proper order-three rotation. Hold the coordinate densities fixed, so their proper volume factors must change with the metric as in [the constraint derivation](W17-BACKREACTION.md).

## 1. A larger set of initial data

Write $W=\sqrt U$, $r=r_++r_-$. Allow a general magnetic one-form $j$ with $-\operatorname{div} j=b(r_+-r_-)$ and zero normal component on the end faces. With $h_{10}=U^{-1/3}dx_\parallel^2+U^{2/3}dY^2$ the scalar constraint becomes

$$
 -\Delta W =\frac{br}{2W}+\frac{|j|^2}{4W^3},\qquad
 W|_{\rm side}=1,\qquad \partial_n W|_{\rm faces}=0 .
$$

The equivalent scalar equation follows by inserting $U=W^2$ into (2) of the constraint note. For smooth data it has a unique positive solution. One is a subsolution and one plus the mixed Green potential of $br/2+|j|^2/4$ is a supersolution. The right side decreases in $W$, giving uniqueness by comparison. The energy in the same units is $E(j)=-(2/b)\int_{\rm side}\partial_n W$. In particular it is nonnegative. The product field $j_0=D\,dC-C\,dD$ gives $W_0=\sqrt{CD}$.

Take $j_t=j_0+t k$ where $k$ is smooth and compactly supported in a regular open subset of the interior away from the sources. Require $*k$ exact with compactly supported primitive, so this preserves the divergence, boundary flux, periods and magnetic class. The field has only normal components and remains purely magnetic, so the other Gauss and momentum constraints remain satisfied. The scalar equation adjusts the geometry at each $t$. This construction does not move either source.

Define

$$
 L=-\Delta+V,\qquad
 V=\frac{br}{2W_0^2}+\frac{3|j_0|^2}{4W_0^4},
 \qquad
 L\psi=0,\quad \psi|_{\rm side}=1,\quad \partial_n\psi|_{\rm faces}=0 .
$$

There is a unique solution with $0<\psi\le1$. Differentiating the equation for $W$ at zero gives $L W'_0=\langle j_0,k\rangle/(2W_0^3)$ with homogeneous boundary data. Green's identity yields

$$
 E'(0)=\frac1b\int_N \left\langle\frac{\psi}{W_0^3}j_0,k\right\rangle . \tag{1}
$$

The mixed problem is invertible by positivity and the Dirichlet side. The finite-difference estimates in §3 also justify differentiation directly.

## 2. A curl obstruction to stationarity

On the connected vacuum exterior of the two balls write

$$
 u=\tfrac12\log(C/D),\qquad a=\psi/W_0 .
$$

There $C,D$ are harmonic. Hence

$$
 j_0=2W_0^2 du,\quad
 \Delta W_0=-W_0|du|^2,\quad
 \operatorname{div}(W_0^2\nabla u)=0,\quad
 V=3|du|^2 .
$$

The integrand one-form in (1) is $2a\,du$. If the energy were stationary against all the allowed variations its exterior derivative would vanish, by testing on the codifferentials of smooth compactly supported two-forms. On any neighbourhood where $du\ne0$ this forces $a=F(u)$ locally. Substituting $\psi=W_0 F(u)$ into $L\psi=0$ then gives

$$
 (4F-F'') W_0 |du|^2=0 .
$$

Thus on that neighbourhood $\psi=W_0(Ae^{2u}+Be^{-2u})$ for two constants. The functions involved are real analytic on the vacuum exterior by harmonicity and analytic elliptic regularity, so the identity continues over that connected region. A regular neighbourhood exists. For instance, if $C/D$ were constant throughout the exterior it would equal one by the side data, contradicting the opposite enclosed fluxes through a surface surrounding one ball. For a boundary limit use an enclosing hemisphere and its Neumann face.

At the side $u=0$, $W_0=\psi=1$, whence $A+B=1$. At an interior point fixed by the reflection and outside the sources one also has $u=0$, while $W_0>1$ by strict Green positivity. The identity would give $\psi=W_0>1$, a contradiction. Consequently the curl is nonzero on some regular patch. One can choose $k$ as the signed codifferential of a cutoff times that curl, so (1) is strictly negative. Averaging the perturbation over the proper orbifold rotation preserves (1), exactness and admissibility. No reflection constraint on variations is needed.

This argument uses both signs. For one isolated orientation the second potential is constant one and the interior zero of $u$ used above need not exist.

## 3. The improvement need not vanish with the regulator

For the specified shrinking bulk sources at fixed distinct reflected points, the product fields converge smoothly on compact subsets off the poles to the point solution. This follows from the separated cross equations and the mixed Green representation. The corresponding adjoints have subsequential smooth limits there, with the same boundary data away from the poles and $0\le\psi\le1$. The limit is unique. To see this compare the difference of two bounded limits with plus and minus $\eta$ times the sum of the two positive mixed Green poles. Away from the poles this sum is a supersolution for $L$ since $V\ge0$. It diverges at the poles, vanishes at the side and has zero normal derivative on the unobstructed end faces. Apply comparison on a domain with small balls removed and then send $\eta$ to zero. Reflection at the Neumann faces handles boundary poles. Local estimates up to the side follow from fixed smooth data there, with even reflection at the corners.

The argument of §2 applies to this limit in the punctured domain. It supplies a single $k$ supported away from the limiting poles and a constant $d>0$ for which $E'(0)<-d$ on all sufficiently small regulators. To check that a fixed energy decrease follows, it remains to control the nonlinear remainder uniformly.

Let $V_t$ be the nonnegative divided-difference potential

$$
 V_t=\frac{br}{2W_t W_0}
   +\frac{|j_t|^2}{4}\,
       \frac{W_t^2+W_t W_0+W_0^2}{W_t^3W_0^3}.
$$

Then

$$
 (-\Delta+V_t)(W_t-W_0)
  =\frac{2t\langle j_0,k\rangle+t^2|k|^2}{4W_0^3} .
$$

The forcing is $O(|t|)$ with fixed compact support because $W_0\ge1$ and $j_0$ is uniformly bounded on that support. Domination by the ordinary mixed Green operator gives $\|W_t-W_0\|_\infty\le C|t|$. It follows that

$$
 |V_t-V|\le C|t|(V+\mathbf1_{\mathrm{supp}\,k}).
$$

Let $\psi_t$ be the adjoint with $V_t$ in place of $V$. Since $0<\psi_t\le1$ and the homogeneous-boundary inverse satisfies $L^{-1}V=1-\psi$, comparison gives $\|\psi_t-\psi\|_\infty\le C'|t|$. Pairing the finite-difference equation with $\psi_t$ proves $E(t)-E(0)=t E'(0)+O(t^2)$ with uniform constant. A fixed small positive $t$ therefore gives a strictly positive energy reduction independent of the shrinking bulk regulator.

**Consequence.** Even at fixed source positions the product-pair value $2m$ is a trial energy. Its exact height and conversion coefficients belong to that family. The leading exchange coefficient has an independent propagator derivation. This variation does not determine the coefficients of the fully minimized branch, the energy gap to a different local minimum, or the regulator cost in the actual orbifold. Nor does a lower-energy incoming field imply that the outgoing gauge family joins it without a barrier. The original path and the conditional geometric [transfer estimate](W17-TRANSFER.md) must be read with that distinction.

AI-generated research note. Internal verification only.

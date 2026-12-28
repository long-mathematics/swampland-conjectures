# Finite order-five arrays with one asymptotically flat transverse end

**Six-dimensional initial data.** The [order-five solution](rotating.md) can be cut at both tips, returned to the chosen asymptotic dilaton and completed smoothly with one asymptotically flat end in the three transverse spatial directions. The two magnetic brane directions are translation invariant. The middle retains its exact static solution for times increasing without bound. An exterior spanning surface about either tip measures $\pm m$ in magnetic units with error tending to zero. Every closed magnetic period is integral. This is a classical construction in the two-derivative bulk equations. It makes no assumption of quantum accessibility of the interior topology.

Unlike the [four-dimensional segment](segment.md), this array has no pairs of opposite charges within a period. A second sheet closes all the throats and can itself be closed off behind them. There is scalar momentum on part of that hidden sheet. No source on a throat, boundary of space or additional matter species is needed.

## 1. Retained region and estimates

Use the reduced metric, scalar $\phi$, fields $F_4=da\wedge d\varphi/\sqrt2$ and parameters $\kappa,s,D=\kappa^2+s^2$ of [the static solution](rotating.md#4-the-large-radius-end). Write $r$ for the Weyl radius and put
$$
 A=\kappa-D,\qquad B=1-\kappa,\qquad
 \lambda=(1+r^2)^{(1-A)/2}.
$$
First take the neutral size small, then the magnetic parameter small at that fixed size. Thus $0<s\ll\kappa<1/4$, $0<A<\kappa$, $\kappa+2s<1$. These parameters and the final length factor $L$ are independent of $n$. Use cell units until restoring $L$.

Cut along the surface of revolution in [the finite construction, §2](segment.md#2-cutting-a-mean-convex-sphere-with-positive-intrinsic-curvature) with tips at $z=\pm n$, $n$ a large positive integer. These are midpoints of gaps with $a=0$. The azimuthal potential $\mathcal A=a\,d\varphi/\sqrt2$ on the cut is smooth. The equatorial radius $R$ is comparable to $n$. Write $h,H,K$ for its metric, outward mean curvature and Gaussian curvature in the reduced spatial metric, $\sigma$ for Euclidean profile arclength and $\alpha$ for the upper tangent angle with tangent $(\cos\alpha,-\sin\alpha)$.

The bounds needed for a parabolic collar are
$$
 \begin{gathered}
 H\asymp\lambda^{-1},\qquad
 c\lambda^{-2}\le K-|\nabla_h\phi|^2-e^{-2\phi}|d\mathcal A|_h^2
 \le K\le C\lambda^{-2},\\
 |\nabla_h\lambda|\le C,\qquad |\Delta_h\lambda|\le C/\lambda,\qquad
 e^{-\phi}|\mathcal A|_h\ll1.                                          \tag{1}
 \end{gathered}
$$
The constants in the lower curvature bound may depend on the fixed neutral size. To verify the changed estimate use the radius $b=r e^{-U}$, proper arclength $l$ and $K=-b_{ll}/b$. For $r$ bounded away from zero the leading terms in $e^{2k-2U}(K-|\nabla_h\phi|^2)$ are
$$
 B\sin\alpha\,\dot\alpha/r+
       (BD-s^2)\cos^2\alpha/r^2,\qquad BD-s^2=\kappa A>0,                \tag{2}
$$
where a dot is differentiation in $\sigma$. This follows from $b_l=e^{-k}[(1-rU_r)\cos\alpha+r U_z\sin\alpha]$ and the three log exponents. The errors, including the weighted tangential magnetic term, have arbitrarily small exponentially decaying bounds there by the neutral rod expansion followed by the fixed-size perturbation. One can absorb the errors in half the first term, bounded below by a fixed multiple of $(1+r)^{-4}$ by the chosen taper. For $\cos\alpha\ge1/2$ retain the second term. For $\cos\alpha<1/2$ one is in the circular part with $r\asymp R$ and $\dot\alpha=1/R$. This gives the stronger lower bound in (1). Near the tips the graph stays away from the rods, is strictly curved on a fixed short interval, and the fields are small in smooth axis coordinates. The remaining estimates follow as in the finite construction with $k=D\log r+O(1)$ and $U=\kappa\log r+o(1)$. In particular the weighted potential at large radius has size $O(\epsilon r^{s-B})$.

## 2. Returning the field and scalar

In the reduced spatial metric $g=N^2dt^2+h_t$ let $t$ denote an outward collar coordinate. Take vanishing second fundamental form of the reduced spatial slice and vanishing electric field. The scalar momentum $\Pi$ is the normal derivative of $\phi$ in the four-dimensional spacetime. Require $\Pi\nabla\phi=0$. For closed $F_4=dt\wedge\alpha_1+\beta$ the remaining constraint is
$$
 \mathcal R(g)=2\left[|\nabla\phi|^2+\Pi^2+e^{-2\phi}|F_4|_g^2\right].   \tag{3}
$$
Here and on the cut the norm of a form includes the inverse factorial. In [the earlier lapse equation (2)](segment.md#3-the-constraint-equation-on-the-exterior-collar) make the replacements
$$
 |\alpha|^2\mapsto \phi_t^2+e^{-2\phi}|\alpha_1|^2,\qquad
 |\beta|^2\mapsto |\nabla_{h_t}\phi|^2+\Pi^2+e^{-2\phi}|\beta|^2 .
$$
The same positive-lapse continuation applies on a compact collar with positive trace of $\partial_t h_t/2$ and positive residual Gaussian curvature after the second subtraction.

For now take $\Pi=0$. Use the same thin transition from Gaussian layers to homothetic leaves as in that calculation, carrying both $\mathcal A$ and $\phi$ from the old leaves. The large second time derivative of the change of foliation cancels in the equation for the lapse divided by that trace. For each fixed $n$ all prescribed first derivatives remain bounded as the thickness tends to zero. Thus the layer can have total matter energy less than $1/n$ and its exit data $\hat h,\hat{\mathcal A},\hat\phi$ retain (1) with fixed slack. Its final lapse is comparable to $\lambda$. All integral bounds below on the initial cut can be retained on this leaf by decreasing its thickness for each $n$.

Restart $t$ at zero. Set $h_t=e^{2t}\hat h,\ N=e^t u,\ F_4=d(\xi(t)\hat{\mathcal A})$ and $\phi=\eta(t)\hat\phi$. Use smooth functions from one to zero with constant neighborhoods at the ends. First cut off $\xi$ over a fixed short interval while $\eta=1$. Only afterwards cut off $\eta$ over a second fixed interval. With all spatial operators on $\hat h$, the equation is
$$
 2u_t=u^2\Delta u+
 (1+\phi_t^2+e^{-2t-2\phi}(\xi')^2|\hat{\mathcal A}|^2)u
 -(\hat K-|\nabla\phi|^2-e^{-2t-2\phi}\xi^2|d\hat{\mathcal A}|^2)u^3 .    \tag{4}
$$
The order of the two cutoffs preserves the lower bound for the cubic coefficient. Throughout, a sufficiently small constant multiple of $\lambda$ is a lower barrier by (1). In the first interval one has $u\le C\lambda$ by the upper barrier $C(t)\lambda$ of the earlier construction, choosing that interval first and the magnetic amplitude small enough for $e^{-\phi}|\xi'\hat{\mathcal A}|\le1$. In the second, $\phi_t=O(1+\log R)$, and comparison at a spatial maximum gives the bound
$$
 u\le C R^{1-A}(1+\log R)
$$
using the lower bound $c R^{-2(1-A)}$ on the cubic coefficient. Existence and smoothness follow for each $n$. At the exit the initial fields, including $\phi$, vanish on an overlap. Two different continuations of this same overlap will be used.
## 3. One visible end and a smooth hidden cap

Make two copies of the region just constructed. On the first continue to the convex parallel foliation and its asymptotically flat vacuum end exactly as in [the finite construction, §5](segment.md#5-vacuum-continuation-and-mass-bound). The profile length is $O(R^{1-A})$. The reduced ADM mass obeys
$$
 0\le m_{\rm ADM}\le C R^{1-A}.
$$
The upper bound is independent of the final lapse. The lower bound uses completeness after the following step and nonnegative spatial scalar curvature.

On the second copy close the exit with a ball. Here is a construction avoiding any matching of two unequal magnetic periods.

1. With zero matter, change the homothetic foliation gradually to one with round leaves. Write the exit metric as $dl^2+b_0(l)^2d\varphi^2$, $0\le l\le d$. Interpolate $b_0$ by convex combinations to $b_1=(d/\pi)\sin(\pi l/d)$, with the metric multiplied by $e^{2t}$. The two profiles have the same pole slopes and odd smooth pole expansions. Both have strictly negative second derivatives in the interior and strictly negative cubic coefficient in distance from either pole. All interpolated leaves have positive Gaussian curvature. The rate of change can be chosen slow enough for $2+b_t/b>0$, since the ratio of the profiles extends positively to the poles. The lapse equation continues smoothly from the exact homothetic overlap.
2. On round leaves absorb the initial radius in the origin of $t$ so $g=e^{2t}(u^2dt^2+d\Omega^2)$. Keep $\phi=0$ and take $\Pi=e^{-t}c(t)$, with $c$ slowly or rapidly turned on smoothly from zero to a constant $c_*\in(0,1)$. The equation becomes
   $$
   2u_t=u^2\Delta_{S^2}u+u-(1-c(t)^2)u^3 .
   $$
   Once $c$ is constant comparison with the two positive scalar ODE solutions from the minimum and maximum gives uniform convergence to $u_*=(1-c_*^2)^{-1/2}$. Positivity and boundedness make the equation uniformly parabolic on the late slabs. Interior regularity first gives uniform Hölder bounds, then bounds on spatial and time derivatives on shortened slabs. By compactness the convergence holds with two spatial and one time derivative as well. At a sufficiently late time interpolate $u$ to $u_*$ with a smooth cutoff over one time unit. The value of $e^{2t}\mathcal R$ computed from the metric stays close to $2c_*^2>0$ there. Define $\Pi=\sqrt{\mathcal R/2}$ on the interpolation. This agrees smoothly on both overlaps and meets the momentum constraint.
3. In proper distance $x$ the last metric has radius $b$ increasing with slope $v=1/u_*<1$. At a sphere of radius $b_*>0$ continue by $b''=-f b$ where $f(x)$ rises smoothly from zero to a constant $a>0$ over a short interval and then stays constant. The quantity $J=b'^2+f b^2$ satisfies $J'=f'b^2$. Choose $a$ so $J=1$ at the end of this transition. Indeed for vanishing transition length the final value tends uniformly on compact ranges of $a$ to $v^2+a b_*^2$. Bracket $(1-v^2)/b_*^2$ by two positive values and use continuity for a sufficiently short fixed transition. The radius and slope stay positive through that interval. The remaining constant-$a$ solution is a round portion passing through a maximum and ending at a smooth pole with slope $-1$. Throughout the new region set
   $$
   \Pi^2=(1-b'^2-2bb'')/b^2=(1-J)/b^2+3f .
   $$
   The positive square root is smooth, agreeing with the prior value $c_*/b$ on the initial overlap and constant near the pole. This proves (3) through the cap.

Glue corresponding bifurcation spheres on the two copies by the identity with reversed collar coordinate and opposite sheet orientations. The fields extend by the smooth throat parity of the static solutions. There are $10n$ throats. The first connects the two sheets and each subsequent one adds a handle, so the reduced spatial manifold is a connected sum of $10n-1$ copies of $S^2\times S^1$ with one point deleted. Equivalently, the sphere classes generate with a single sum relation. This follows by Mayer–Vietoris applied to the two punctured regions, one capped and the other with the asymptotic point deleted. The periods on these classes are the specified $p_j$ up to orientation, repeated $2n$ times. Their sum is zero. Thus all periods are integral in the required lattice. The cut and the distant caps add no source for $dF_4$.
## 4. Six-dimensional lift

Use $e^\phi g+e^{-\phi}dy^2$ for the spatial metric, $\Phi=-\sqrt2\phi$ and $F=2F_4$ as in the static solution. The electric and two-form fields vanish initially. Every gauge wedge $F^i\wedge F^j$ vanishes. For a direct check of the constraints the five-dimensional spatial scalar curvature is
$$
 \mathcal R_5=e^{-\phi}(\mathcal R(g)-|\nabla\phi|^2_g).
$$
For example the base curvature contributes $e^{-\phi}(\mathcal R(g)-2\Delta\phi-|\nabla\phi|^2/2)$ and the warped two-dimensional fibre adds $e^{-\phi}(2\Delta\phi-|\nabla\phi|^2/2)$. The principal extrinsic curvatures, up to a common convention sign, are
$$
 (1,1,1,-1,-1)e^{-\phi/2}\Pi/2.
$$
They come from differentiating the two opposite warp factors. Where nonzero, $\phi=0$ and the metric is a direct spatial product. The base entries of $K^i{}_j-\delta^i{}_j\operatorname{tr} K$ vanish there and the spectator entries have no spectator derivatives. Thus its divergence vanishes, as does the momentum density. The contribution $(\operatorname{tr}K)^2-|K|^2$ is $-e^{-\phi}\Pi^2$. Substitution of (3) now gives
$$
 \mathcal R_5+(\operatorname{tr}K)^2-|K|^2
 =e^{-\phi}(|\nabla\phi|^2+\Pi^2)+2e^{-3\phi}|F_4|_g^2 ,
$$
the required energy constraint in the normalization of the [six-dimensional equations](rotating.md#2-six-dimensional-equations). The form constraints hold by closure, vanishing electric fields and vanishing gauge wedges. All lifted fields are smooth. The transverse end has constant dilaton and flat spectator metric. The hidden closure can have large volume or energy. No bound on its total scalar momentum energy uniform in $n$ is assumed.

## 5. Energy, flux and duration

The next energy estimates refer to one copy up to the exit from §2, in reduced units. The exterior vacuum on the visible copy adds zero matter energy. On the hidden copy the further cap has no Maxwell field.

* The proper Maxwell energy is $2n E_F+O(1)$ per copy. In the retained interior the taper excludes a uniformly bounded energy by the exponential tail. In the first homothetic interval it suffices to bound
  $$
  \int e^{-2\hat\phi}\left(\lambda^{-1}|\hat{\mathcal A}|^2+
                    \lambda|d\hat{\mathcal A}|^2\right)dA_{\hat h}.
  $$
  The second term has exponential decay and the first, including the area measure, is bounded for $r\ge1$ by $C r^{-2+\kappa+2s}\,d\sigma\,d\varphi$. This is integrable uniformly since $\kappa+2s<1$. At the tips use the smooth potential. The total for the joined slice is $4n E_F+O(1)$.
* The proper scalar gradient energy on the visible copy is $2n E_\phi+o(n)$, where $E_\phi$ is the per-period proper scalar energy in the static calculation. At $r\ge1$ its interior density is bounded by $C r^{-1-\kappa}dr\,dz$ in reduced coordinates. The taper and discarded tail cost $O(R^{1-\kappa})$ by the bound $P_R(r)\le C r$ on the inward tip displacement in the [cut profile](segment.md#2-cutting-a-mean-convex-sphere-with-positive-intrinsic-curvature). The radial and tangential gradient contributions of the homothetic layers are bounded by constants times
  $$
    \int \lambda^{-1}(1+\log(1+r))^2\,dA_{\hat h},
    \qquad R^{1-A}(1+\log R)\int\lambda^{-2}\,dA_{\hat h},
  $$
  respectively. Here $|\nabla\hat\phi|\le C/\lambda$. Since $dA_h$ is comparable to $r^{B-A}d\sigma\,d\varphi$ for $r\ge1$, the two bounds are $O(R^{1-\kappa}(1+\log R)^2)$ and $O(R^{1-A}(1+\log R))$. For the latter the remaining integrand has power $-1-D<-1$. These are sublinear. For all profile integrals one can use $d\sigma\le C dr$ before $R/2$ and length $O(R)$ on the remaining arc. The same pre-cap estimates hold for the second copy.

For a meridian on the cut at $1\ll r\ll R$, sweep outward at fixed collar angles to the field-free overlap and close there. The oriented integral of $F_4$ is $-2\pi a(r,z)/\sqrt2$ in one orientation. This follows by the difference of the actual smooth potentials on the exterior annulus. Restoring $F=2F_4$, $L$ and $e$, the two tip readings are
$$
 \pm m+O(e^{-\delta r})
$$
for some $\delta>0$. The return is carried by an actual field on the collar, over proper thickness comparable to $\lambda(r)$ in the reduced metric. An annulus in the original static body down to a smaller large radius replaces $r$ by that radius in the error. A different spanning surface can add only a closed integral period. The return distribution is still a choice of initial data.

Finally the visible middle $|z|,r\le cR$ away from the rods retains the exact static solution by uniqueness in the domain of dependence. The meridional optical factor in either spacetime metric is $e^{k-2U}$, since the spectator warp multiplies the four-dimensional part conformally. Travel in the spectator coordinates cannot reduce the time. As in [the four-dimensional estimate](segment.md#8-lifetime-in-the-middle), the travel time to the cut is at least a constant times
$$
 R^{1+D-2\kappa}=R^{(1-\kappa)^2+s^2}.
$$
The optical distance to the bifurcation surfaces diverges. Thus neither the exterior modification nor the hidden sheet can change the indicated region during that Killing-time interval. At $r=R^\gamma$ with $0<\gamma<1$, circuit time at fixed local subluminal speed grows as $R^{\gamma(1-2\kappa)}$. An unbounded number of circuits fits. There is no comparable conclusion about the motion of the tips.

The [checks](checks/dilaton_cap.py) cover (4), the lifted constraint terms, the cap identities, exponents and handle counts. The construction gives a sustained central reading, an exterior flux and an asymptotic vacuum. It does not give a conservation law for the fractional end charge under [rearrangement](balance.md), or establish the existence of an associated quantum sector.

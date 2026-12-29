# Changing the magnetic reading along one straight five-brane

**29 December 2026.** There is a continuous ambiguity even after fixing the ordinary fluxes, radius, tension and external angular momentum of a [straight moving-curve arm](moving-curves.md). One can put two different readings on the two halves of a single cylinder, with an arbitrarily small **excess** of the probe energy over the common straight energy. Moreover no smooth transition of the form below, constant on both tails, is an exact static probe solution when the readings differ. Its integrated longitudinal stress differs strictly from that on the two tails.

The calculation distinguishes an exterior magnetic measurement from a discrete charge label. For example, the obstruction to detaching the two-branes in the [seven-manifold torsion calculation](../../papers/w17-torsion-flux.tex) is a specified integral cohomology class. Here all the asymptotic data varied below belong to one connected family at fixed dissolved charges. The comparison does not impose a new stability condition on W17.

## 1. A connected family at the same moment

Take the regular pencil disk, the analytic map $\Phi$, the loop metric $g$ and the cap functional $P_Q$ of [the symplectic calculation](profile-form.md). Use only the following classical inputs to that map, with $I>0$ small and fixed,
$$
 v_\theta(s)=\sqrt{\frac{I}{2\pi g_0}}
       (\cos\theta\,e^{is}+\sin\theta\,e^{-is}),\qquad
 w_\theta=\Phi(v_\theta),\qquad 0\le\theta\le\pi/2.
$$
All resulting loops are smooth, with internal moment exactly $I$. The symmetry $w_{\pi/2-\theta}(s)=w_\theta(-s)$ holds. The loop in the middle retraces itself, which causes no degeneration of the external circle. In the notation $f_Q$ for the signed density on the disk,
$$
       P_Q(v_\theta)=\frac{f_Q(0)}{2g_0}I\cos(2\theta)+O_Q(I^2).       \tag{1}
$$
The quadratic term follows by oriented area. Changing the sign of the input is a shift of $s$ by $\pi$, so the expansion has only even powers of $\sqrt I$. Analyticity gives the error also in $C^1$ in $\theta$. The other endpoint has opposite reading, and the central one has exactly zero. Smooth dependence in all required spatial derivatives follows by differentiating the circle action on the input and output of $\Phi$.

Fix $c>0$, a flux integer $N>0$ and $I<N\mu c$. Use $a=1$ and either fixed sign $b$ in [the arm fields](moving-curves.md#2-a-profile-with-variable-normal-speed). Put
$$
              R^2=(N\mu c-I)/(2\pi A_C)>0 .
$$
All the members have the same radius $R$, compact period $N\mu$, longitudinal flux density $bc$, energy per unit longitudinal area $T_5(N\mu+2\pi c A_C)$ and absolute exterior spin density $2\pi T_5 A_C R^2$. The difference of two readings can be used directly between such arms on [a closed stadium](slow-turns.md) or across the interface below.

For rank $d$ choose $d$ disks with independent central densities by [the pencil argument](moving-caps.md#4-enough-disks-for-a-basis). On each take a pair of loops with angles $\theta$ and $\pi/2-\theta$. The derivative of the sum of their reading **differences** at the common midpoint has columns $-2 I f(0)/g_0+O(I^2)$, using the respective central densities and metrics. It is invertible for sufficiently small fixed $I$. Thus a neighborhood of the zero character, in the classical additive model, already comes from **fixed** values of the fluxes, spin magnitudes and energies on these straight arms.

## 2. A change along the length

Work on a single infinite arm of fixed radius in coordinates $z,u,s,C$ with $d\ell=du$. Use a smooth $\theta(u/W)$ constant outside $-1<u/W<1$. Extend with the common fixed identification over the regular disk. For each frozen profile write $P=S^1_s\times C$, let $h\,ds$ be its unit conormal to the curve fibers, and set
$$
 \beta(u)=\frac{h^2}{c}J|_P\wedge ds,\qquad
 B=\beta+du\wedge K\partial_u\beta+bc\,dz\wedge du\wedge ds .          \tag{2}
$$
Here $K$ is the fixed primitive on exact top forms of $P$ used for the [slow turns](slow-turns.md#3-a-closed-field-with-small-equation-error). Thus $B$ is closed with the same period because $\int_P\beta=N\mu$. Set the initial embedding velocity to zero and use the constitutive electric field. For any two sections the integrated magnetic Bianchi charge in between is, up to orientation,
$$
            P_Q(v_{\theta(u_2/W)})-P_Q(v_{\theta(u_1/W)}).
$$
This follows by integrating the harmonic four-form over the curve family, then applying Stokes on the parameter strip. It also gives the signed charge per unit $u$ by differentiation. In particular a fixed nonintegral total change can be spread over length $2W$ with density $O(1/W)$.

## 3. Exact energy and dilation

The following is a local calculation with the full determinant at rest. Use the slice metric on $P$. The vector along $u$ projects in the transverse space onto a tangent vector $T$ of $P$ and a normal component $V_\perp$. Subtract $T$ from the coordinate tangent along $u$. This makes the longitudinal direction orthogonal to $P$, with length $H=\sqrt{1+|V_\perp|^2}$. The unit longitudinal covector is $H\,du$. In the resulting orthogonal decomposition put
$$
  p=h/c,\quad q_0=bc/h,\qquad
  \alpha=*_{P}\left(K\partial_u\beta-\iota_T\beta\right),\qquad
  \alpha_s=\langle \alpha,h\,ds\rangle .
$$
The three-form has a slice term $p\,\mathrm{vol}_P$, a mixed term with coefficient $*_{P}\alpha/H$ relative to the unit longitudinal covector, and a term on $z$, the longitudinal direction and the unit conormal with coefficient $q_0/H$. The extra longitudinal component of $ds$ drops out of this last term.

Write $\mathcal D$ for the energy density divided by $T_5\,dz\,du\,\mathrm{vol}_P$. Then
$$
 \mathcal D^2=(1+p^2)(H^2+q_0^2)+|\alpha|^2+
                                  q_0^2\alpha_s^2/H^2.               \tag{3}
$$
Indeed for $D=*B$ in a five-dimensional orthonormal frame the determinant is $1+|D|^2+|D\wedge D/2|^2$. The dual of the mixed term shares the $z$ direction with the dual of the slice term. The other dual spans the curve plane, hence only the conormal component of $\alpha$ enters their wedge. The two resulting four-form entries are orthogonal. Multiplication by $H^2$ accounts for the volume.

Use $\xi=u/W$ and evaluate undilated quantities at $\xi$, writing $A=|V_\perp|^2$, $B_1=|\alpha|^2$, $B_2=q_0^2\alpha_s^2$ for their values at $W=1$. The functions $p,q_0$ and $\mathrm{vol}_P$ at fixed $\xi$ are independent of $W$. The transverse velocity along $u$ and $\alpha$ scale as $1/W$. Therefore the excess per unit $z$ in units of $T_5$ is the integral against $d\xi\,\mathrm{vol}_P$ of
$$
  \sqrt{W^2 D_0^2+F+B_2 W^2/(W^2+A)} - W D_0,\qquad
  D_0=\sqrt{(1+p^2)(1+q_0^2)},\quad F=(1+p^2)A+B_1 .                 \tag{4}
$$
Here $\int_P D_0\,\mathrm{vol}_P=N\mu+2\pi c A_C$ on every slice. In particular the excess is nonnegative and $O(W^{-1})$.

For different readings the leading coefficient is strictly positive. It is $\int (F+B_2)/(2D_0)\,d\xi\,\mathrm{vol}_P$. If $A$ vanishes everywhere, the transverse part of the longitudinal derivative is tangent to the slice. Its internal image is then in the span of three slice derivatives and the four-form integral vanishes. The expansion in $W^{-2}$ after factoring out $W$ is smooth uniformly on the compact varying interval. Thus increasing $W$ lowers the excess for all sufficiently large $W$.

## 4. A stronger static obstruction from longitudinal stress

There is a different variation which works at **every** width. Test the static embedding equation by changing only the ambient axial coordinate from $u$ to $u+\epsilon l(u)$, leaving all worldvolume forms fixed in their original coordinates. Here $l$ is smooth and compactly supported. Work per unit invariant length, or use a compact cutoff in $z$ and integrate out its derivative. Write $\lambda=1+\epsilon l'(u)$.

Now the only change on the right in (3) is $H^2\mapsto\lambda^2+|V_\perp|^2$. In particular the coefficient $bc$ in the coordinate expression of (2) is **held fixed** in this variation. We have
$$
 \left.\partial_\lambda\mathcal D\right|_{\lambda=1}
    =\frac{1+p^2-q_0^2\alpha_s^2/H^4}{\mathcal D}
    \ \le\ \frac{1+p^2}{D_0}=p .                                   \tag{5}
$$
The last identity uses $|p q_0|=1$ and $p>0$. Equality requires $V_\perp=\alpha=0$. The static embedding equation forces the integral of the left side over $P$ with $\mathrm{vol}_P$ to be independent of $u$, by testing against $l'$. Its value on each constant tail is $N\mu$. Since the integral of the right side is the very same $N\mu$ on **all** slices, equality must hold pointwise. This precludes a change in reading.

This proof uses the local saturated slice relation and the restriction of the part of $B$ containing $dz$ to $bc\,dz\wedge du\wedge ds$. It works with any mixed correction to the other part compatible with closure, and needs no small-derivative hypothesis. It does not exclude a static wall that leaves these restrictions, a moving interface, or a cap joining two distinct cylinders.

## 5. What the projected bulk field costs

There is also a small-energy statement for the initial **harmonic vector** fields in the linear bulk model. Use the data [with both types of sources](moving-signal.md#2-linear-bulk-data) and a fixed basis of harmonic two-forms. Fix the same straight external cylinders for all $u$ and take any unchanged companions needed to cancel net wrapped electric density, for instance the four cylinders of [the two-probe construction](slow-turns.md). Compare to the projected fields with the profile on the changing cylinder held at its left value forever. All frozen profiles on that cylinder give exactly the same projected electric density and circulating current. We will bound the quadratic norm of the difference and the cross term with the reference fields per unit $z$.

The projected electric density is unchanged even in the varying part. Testing with a potential without $dz$ uses just the fixed $dz$ term in (2) and the period of a harmonic form on $C$. The magnetic Bianchi source on the cylinder has density $O(W^{-1})$ relative to $du\,ds$, by the single longitudinal derivative in the pullback of the four-form. For the projected electric spatial current $j$ the change in axial component is $O(W^{-1})$ and in angular component is $O(W^{-2})$. Here are details of the latter improvement.

In the initial electric two-form write the part with $dz$ as $dz\wedge(e_u\,du+e_P)$. The coefficient $e_u$ is the derivative of the energy with respect to the slice flux volume coefficient $p$ with the mixed **coordinate** term fixed. Formula (3) gives $e_u=1+O(W^{-2})$, since the derivative at zero longitudinal gradient is one and $\alpha$ and its derivative with respect to $p$ are both $O(W^{-1})$. Also $e_P=O(W^{-1})$ by the mixed derivative of (3). At zero embedding velocity the electric source paired with a spatial test one-form $\gamma$ involves $\gamma$, the internal harmonic two-form $\nu$ and this electric two-form. For $\gamma$ angular, its pullback is along $ds$. The $e_u$ contribution uses only $\int_C\nu$ and the $e_P$ contribution requires a longitudinal component of $\nu$, itself $O(W^{-1})$. For $\gamma$ axial the $e_P$ bound suffices. There is no radial component. All differences are supported in $|u|\le W$.

For any such surface source $\sigma$ of size $O(W^{-1})$ the squared homogeneous $H^{-1}$ norm in the external three-space is at most
$$
 \frac{C}{W^2}
 \int_{-W}^W\!\int_{-W}^W\!\int_0^{2\pi}\!\int_0^{2\pi}
 \frac{ds\,ds'\,du\,du'}{\sqrt{(u-u')^2+4R^2\sin^2((s-s')/2)}}
                         \le C'\frac{1+\log W}{W}.                    \tag{6}
$$
This is the Newton energy bound. The singularity at coincidence is integrable in two variables, and the tail is bounded by $1/|u-u'|$. By Fourier transformation the same upper bound holds for the squared $L^2$ norm of the field difference furnished by $d^*\Delta^{-1}$ and $d\Delta^{-1}$. The projected electric field is unchanged.

The reference magnetic field is axial and independent of $u$, a finite linear combination of constant disk fields in the transverse plane. Pairing it with the magnetic gradient from the Bianchi source integrates to zero by integration in $u$, since the potential tends to zero at both ends. Pairing with the curl from the change in $j$ uses only the angular component of the latter. The absolute contribution is $O(W^{-1})$. Indeed the differentiated Newton kernel $C/|x|^2$ is integrable over the infinite solid reference cylinders with a bound uniform in source point on the changing cylinder, using local integrability in three dimensions and the integrable axial tail. This also justifies the preceding integration. Consequently the **change in energy**, defined by integrating the difference of densities, is $O((1+\log W)/W)$ in the projected bulk vector sector, including interference. Any fixed positive kinetic matrix on the finite set of vector fields gives the same order.

The smallness statements concern initial data. A distant second interface can return to the first profile with the same bounds by linearity and the triangle inequality. Even a whole interval of alternative straight readings can thus be inserted with small excess cost in the probe and projected vector energies. We have not compared the energy of the positive internal modes near a five-brane core, the gravitational energy, or quantum lifts of this degeneracy. Nor have we identified the time evolution of such an insertion with a decay process.

The [checks](checks/profile_walls.py) test the determinant in an oblique frame, the pointwise stress bound and the two different length variations.

# A one-ended geometry with a localized circle source

**Initial-data theorem in a regulated classical model.** A two-brane carrying the [integral D4 jump](circle-frame.md#3-a-primitive-jump) can close along a long handle, at a fixed location on the twisted circle. The opposite exterior readings then arise from a smooth handle with **no prescribed magnetic ends**. The only explicit source is a regulated brane of fixed physical thickness. The spatial tensor constraint admits the [relative prescription](circle-tensor.md). The excess ADM mass at fixed handle parameters is asymptotic to the brane tension times the segment length, and the central matter traction is asymptotic to the same tension. This is a joint large-size and weak-coupling limit.

Unlike the [paired construction](paired-handle.md), here the vector connection has integral parent periods on the complement of the regulated source. This construction concerns the five-dimensional theory in a large translated-circle regime. The [circle radius bound](circle-open.md) prevents an immediate inference for the original six-dimensional island.

## 1. Geometry and the brane

Use one translation-invariant spatial direction $\xi$ along the brane and quote masses per unit $\xi$. The remaining four spatial coordinates are on
$$
 X\times S^1_Y,\qquad
 X=(S^1_{2\ell}\times S^2)\setminus\{(0,S)\},\qquad
 h=ds^2+d\Omega^2 .
$$
Keep the circumference $Y$ fixed, with a nonempty interval away from the source. Use a constant scalar point invariant under the twist. For open-string separation one may take $Y$ large in string units. In the NS and RR vector units of [the jump](circle-link.md), assume a positive kinetic metric preserved by $G$ and comparable to
$$
        |(u,r)|_g^2\asymp |u|^2+g^2|r-c(u)\theta|^2 .
$$
Here $g\downarrow0$ is the weak string coupling, $\kappa^2=8\pi G_6\asymp g^2$, the tension is $\tau\asymp1/g$ and $\lambda=\kappa^2\tau\asymp g$. This is a specified charge and matter normalization. In particular $p-\bar p$ and the jump $a$ are pure RR and have squared norm $O(g^2)$.

Use the vacuum handle with length parameter $L$, throat scale $A$ and $\ell=\log(L/A)$. Take $A,L/A\to\infty$ with
$$
       g(1+\log L)\to0,\qquad g A L\to\infty .
$$
For instance $A=g^{-2/3}$ and $L=g^{-1}$ work. Let $u_0$ be the positive Green solution
$$
 (-\Delta_h+1/4)u_0=4\pi\sqrt L\,\delta_{(0,S)},\qquad
             \bar g=u_0^4 h+dy^2 .
$$
The product $\bar g$ is scalar flat off the pole. Put $r(s)=u_0(s,N)^2$. By the [periodized formula](paired-handle.md#3-a-conformal-equation-with-a-positive-solution),
$$
 r(s)\asymp L e^{-|s|}\gtrsim A,\quad |r'|\le r,\quad
 u_0(s,\Omega)^2=r(s)(1+O(\vartheta^2))\ \text{near }N,
 \qquad \int r(s)ds=L(1+o(1)),
$$
with $\vartheta$ the polar angle from $N$ and $|s|$ the circle distance from zero.

Pull back [the localized connection (3)](circle-tensor.md#5-moving-the-noninvariant-flux-into-the-cap) using angular diffeomorphisms depending on $s$. In the cap take the reference polar angle to be $r(s)\vartheta$ and preserve the azimuth. Keep the map equal to the identity on and beyond the fixed annulus supporting $\omega$. Such smooth monotone interpolations exist. For example use the inverse map on the reference angle $t$, sending it to $t/r(s)+(1-1/r(s))t\zeta(t)$ with a smooth nondecreasing cutoff $\zeta$ zero on the entire small reference cap and one before the fixed annulus. Use the full differential in the pullback, including the $ds$ terms. The flux equation is
$$
                       dF=a\,J,\qquad J=b'(y)dy\wedge v ,
$$
where $a$ is the jump, $b$ is the switch and $v$ the pulled-back unit-area form supported in the cap. The three-form $J$ is closed. Its integral over each angular section times the circle is one. The two-brane runs along $\xi$ and the loops of constant reference angles in the cap. There are no terminations there. The circle components and all spherical widths of the regulated source are bounded in proper units independently of $L,A$ at fixed profiles. The support avoids the asymptotic end.

Use zero spatial extrinsic curvature and zero initial electric fields, scalar velocities, tensor field strengths and matter momentum. The magnetic curvature has a common azimuthal leg, so every $F^i\wedge F^j$ vanishes. A differential tensor trivialization on the exterior pulls back from [the punctured product](circle-tensor.md#4-the-relative-tensor-class). On the regulator itself we model a pure $a$ current, $Q(a)=0$, without additional tensor or electric sources. This verifies the spatial differential-form constraints other than the scalar curvature equation. The smoothing is for currents and stresses. The gauge bundle is specified on the complement.

## 2. Solving the scalar constraint

Write the spatial metric as $d\xi^2+U^2\bar g$, $U\to1$ at infinity. Take $\mu=|J|_{\bar g}$ and brane energy density $\tau U^{-3}\mu$, with equal magnitude of tension along each tangent direction and zero pressure normal to the brane. This uses the transverse codimension three. Set
$$
       \beta=\tfrac12 |F|_{\bar g,g}^2 ,
$$
including factorials in form norms. The scalar curvature in the four conformally scaled dimensions is $-6U^{-3}\bar\Delta U$. The equation is
$$
             -\bar\Delta U=\frac{\lambda}{3}\mu+\frac{\beta}{6U}.
                                                                        \tag{1}
$$
In particular the vector term is inverse linear here.

There is a constant $C$ depending on the fixed profiles and $Y$ such that with $D_s=\{\vartheta\le C/r(s)\}$,
$$
 \mu\le C u_0^{-4} r(s)^2\mathbf1_{D_s},\qquad
 \beta\le C\left(u_0^{-8}+g^2u_0^{-4} r(s)^2\mathbf1_{D_s}\right).
$$
Indeed the angular components of $v$ have $h$ norm $O(r^2)$ and its mixed $s$ components have $h$ norm $O(r)$. The cap one-form $U_*\alpha$ has $h$ norm $O(r)$, with the apparent polar singularity removed by its cutoff. After conversion to $\bar g$ every localized coefficient has bounded norm. Only the fixed annulus carries the invariant field.

For a nonnegative $y$-independent upper bound $f$ the decaying Green solution of $-\bar\Delta W=f$ is
$$
       W=\frac1{u_0}(-\Delta_h+1/4)^{-1}(u_0^5 f) .
$$
This follows by conformal covariance in the three-dimensional factor. The formula is an upper barrier for arbitrary positive sources dominated by $f$, by Dirichlet exhaustion and positivity. It gives $O(A^{-2})$ in supremum for $f=u_0^{-8}$, and $O(1+\ell+\log L)$ for $f=u_0^{-4}r(s)^2\mathbf1_{D_s}$. For the latter estimate, at circle distance at least one the Green decay cancels the worst growth of $u_0$ in the ratio and the angular density has bounded integral. At shorter distance the two values of $r$ are comparable. Integrating the inverse-distance kernel first in the longitudinal separation gives a logarithmic kernel on the sphere. The integral over a cap scaled by $r$ then costs at most $C(1+\log L)$. This is the varying-width version of [the paired bound](paired-handle.md#3-a-conformal-equation-with-a-positive-solution).

The decaying inverse exists for these sources by the same barriers, which vanish at the pole in the ratio formula. The map taking $U$ to one plus the inverse applied to the right side of (1) sends $1\le U\le2$ into that interval for small $g$. Its supremum Lipschitz constant is bounded by $C(A^{-2}+g^2(1+\log L))<1$. Thus it gives a unique solution there, smooth by local regularity, with
$$
                  U=1+O(A^{-2}+g(1+\log L))=1+o(1).                 \tag{2}
$$
In particular the fixed physical width comparison survives the constraint solve.
## 3. Mass, stress and the two readings

The reference brane measure satisfies
$$
                    \int\mu\,d{\rm vol}_{\bar g}=L(1+o(1)).
$$
Indeed its disintegration is the normalized transverse distribution times the reference proper length on each loop. At fixed scaled angle $\vartheta r(s)$ that length element is $u_0^2\sqrt{1+\vartheta^2(r'/r)^2}\,ds=r(s)(1+O(r^{-2}))\,ds$. The invariant field contributes $O(Y/(\kappa^2 A))$ to the proper vector energy. Here $\int u_0^{-2}d{\rm vol}_h=O(1/A)$ by the exponential lower bound. The localized terms contribute $O(Y L g^2/\kappa^2)$ because the cap volume per unit length is bounded. Four-dimensional conformal invariance of the squared two-form integral makes these estimates independent of $U$. Both are $o(\tau L)$ by the assumed hierarchy.

The exact ADM difference from the vacuum product at the same $L,\ell,Y$ is
$$
 \begin{aligned}
 \mathcal M-\mathcal M_0
    &=\frac3{\kappa^2}\int(-\bar\Delta U)\,d{\rm vol}_{\bar g}\\
    &=\tau\int \mu\,d{\rm vol}_{\bar g}+
             \frac1{4\kappa^2}\int\frac{|F|^2_{\bar g,g}}{U}
                                                       d{\rm vol}_{\bar g}
      =\tau L(1+o(1)).
 \end{aligned}
$$
In the ADM surface integrand the perturbation has leading term $2(U-1)$ along three noncompact and one compact coordinate and zero along $\xi$. Divergence minus gradient of the trace therefore gives $-6\partial_{\rm rad}U$. Use $16\pi G_6=2\kappa^2$. Outside the sources the mean mode of $U-1$ is harmonic in the asymptotically flat three-metric and has a monopole term by the Green formula. Nonzero circle modes solve massive homogeneous equations and decay exponentially, for example by exterior radial exponential barriers of rate below the first circle mass, followed by local elliptic estimates. Only the mean enters the integrated leading surface term. The vacuum subtraction is at fixed reference parameters. It does not measure the work of moving fixed physical mouths.

At $s=0$ all $s$ derivatives of the angular rescaling vanish to first order by reflection. The source is normal to the cut in its longitudinal direction and the integral of its tensile stress is exactly $\tau$, by cancellation of the transverse volume factor against $U^{-3}$. The forms are tangent to the cut and their axial traction is positive. Its integral is $O(Y/(\kappa^2 L^2)+Yg^2/\kappa^2)=o(\tau)$. This comparison is for matter only.

On either oriented side of the handle, a section at fixed nonzero $s$ carries projected flux $\bar p$ up to orientation. Removing a cap containing the source and contained inside the fixed annulus leaves that projected flux unchanged. The caps may have fixed physical radius by construction. The exterior disk fixes the phase to $-\bar p$ for the positive cap orientation, including the complete parent vector reading modulo periods. The two sides as seen from the asymptotic end have opposite orientations, and the end has zero net charge. The periodic bridge gives no proof of trapping, a unique pair of event horizons or dynamical end species.

The [checks](checks/circle_geometry.py) test the pullback and regulator, the conformal and mass factors and the limiting powers. The brane stress and absolute kinetic scale are model inputs. A physical conclusion requires the quantum sector, a microscopic core and an evolution analysis. Even if the initial data were admissible, a uniform result at fixed nonzero coupling and unbounded separation does not follow from (2).

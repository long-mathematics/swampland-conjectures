# Two detector records that escape to arbitrarily large radius

**29 December 2026.** Use the [Einstein, scalar, gauge and three-form system](quarter-gravity.md) of the half-rotation construction. We give a family in which two records of a joint gauge experiment can be sent to unbounded areal radius on **future-complete null geodesics**, in opposite directions of the same asymptotic end. Each ray remains in a regular domain determined by the exterior initial data. The estimate holds at fixed internal scale and for arbitrarily long tubes. Neither regularity of the later interior nor a global small-data theorem is assumed.

The readout is a correlation. Under ideal coherent adjoint transport and singlet tests, the joint probability is $1/49$ times its value at trivial holonomy. Each single-detector marginal is unchanged. We prove escape of the two records separately. We have no theorem that a single observer can collect both, that the source pairs can be prepared from infinity, or that the underlying defects are quantum states.

## 1. An exterior with two spherical regions

Retain the notation, scale choices and constraints of [the gravity construction](quarter-gravity.md). Here $X,Y$ are the two transverse Cartesian coordinates, $\rho^2=X^2+Y^2$, $r^2=\rho^2+z^2$. Fix
$$
           b=1/2048,\qquad a=b/20 .
$$
Unlike the growing radius used there, $b$ denotes a **fraction of the coordinate separation** $d$. We arrange that off
$$
             |X|<a d,\qquad r<5d                                    \tag{1}
$$
the data are the product of a spherically symmetric four-dimensional Einstein–scalar data set with the flat internal manifold and vacuum gauge data. We also arrange local agreement in a large annulus through which the arms of the experiment pass, with nontrivial gauge holonomy around that annulus.

**Metric.** Write $U=U_t+U_b$ for the thin and broad potentials in §2 of the gravity construction, so $U_b=d\arctan(r/d)/(2r)$. Choose a smooth cutoff $J_0$ equal to one on $\rho\le ad/4,\ r\le 7d/2$ and zero for $\rho\ge ad/2$ or $r\ge 4d$, a product of fixed rescaled cutoffs. Use
$$
   q=\epsilon J_0 fW,\qquad
   u=1+\epsilon\left[J_0(pW+K_t U_t)+K_b U_b\right].
$$
First fix $K_t$ large enough for the thin errors in (5) of that note. On the transverse cutoff transition all functions being cut off and their first two derivatives are $O_a(1),O_a(d^{-1}),O_a(d^{-2})$, respectively. This follows from the explicit functions and interior Poisson estimates on scale comparable to $ad$ for $U_t$. On the other transition $W=0$ and the thin source lies at distance at least $d/2$, so the same bounds follow by differentiating its potential. Axis derivatives there are regular. All new errors in the first-order curvature inequality are therefore bounded by $C_a d^{-2}$ where $r\le4d$. Choose $K_b$ sufficiently large to dominate them by the broad source, then $\epsilon$ sufficiently small for the nonlinear error. This gives
$$
 R(g)\ \ge\ c_0\epsilon\left[J_0\left(W/a_0^4+
                  \chi_2 a_0^{-3}(R_+^{-1}+R_-^{-1})\right)
                   +d^2/(d^2+r^2)^2\right].                         \tag{2}
$$
The mean-curvature test remains valid by the first derivative bounds. Off the support of $J_0$ the metric is exactly spherical with conformal factor $1+\epsilon K_b U_b$. Its asymptotic mass in units of $Ld$ is $M=\pi\epsilon K_b/2$.

**Gauge data.** In the unbroken frame outside the tube, the old abelian potential is $m f_{\rm ext}d\theta$ in addition to the flat internal connection. Here $f_{\rm ext}$ includes the smoothing from one to the Coulomb profile. Use $c=1/32$ in the transition radius $D$ in [§4 of the gauge construction](quarter-flux.md). Continue cutting off the instanton tail through $2A\log d$ as in the gravity construction. In $\rho\ge ad/4$ that tail is absent for large $d$.

Choose a nonnegative smooth $2\pi$-periodic angular density $l$ of mean one supported in $|\cos\theta|<a/4$. Let $P$ be periodic with $P'=l-1$. Replace the exterior potential by
$$
      m\,\chi(r/d) f_{\rm ext}
          \big[d\theta+d\big(\sigma(\rho/d)P(\theta)\big)\big],       \tag{3}
$$
where $\chi$ is one up to 1 and zero from 2, and $\sigma$ is zero up to $a/4$ and one from $a/2$. Use the original connection at the inner gluing charts and caps. The formula agrees with it on the overlap near the tube and both ends. The bracket is closed with angular integral $2\pi$. Wherever $|X|\ge ad$ and $r\le2d$ we have $\sigma=1$ and $|\cos\theta|\ge a/2$, so the bracket vanishes. For $r\ge2d$ the potential vanishes as well. This concentrates the return field in a slab without changing the meridian. Near the ends on any scale $o(d)$ it preserves the original punctured-sphere measurements.

Terms changed by the angular cutoff at $\rho\gtrsim ad$ have curvature $O_a(d^{-2})$, using the smooth scaled profile away from the axes and end points. For the radial cutoff at $r\asymp d$ near an exterior axis one uses the quadratic axis zero of $f_{\rm ext}$. In particular the squared magnetic norms are still dominated by the weight in (2) with a constant independent of $d$. The changes occur in a purely external commuting connection with zero curvature square, so the three-form construction is unchanged there. The normal scalar velocity is chosen by the same positive root. One common large $L$ solves all constraints. Off (1) the velocity is exactly the one of the spherical data since the gauge and three-form strengths vanish.

Inside
$$
                  \rho>bd/5,\qquad r<4bd                            \tag{4}
$$
we have $D>4bd$ for large $d$, $\chi=1$, $\sigma=1$ and $f_{\rm ext}=1$. Here the fields are again the product of the spherical data with a flat connection, this time with the half rotation. The prescribed actions on the compact coordinates have not been changed.

## 2. Two sources and two receivers

Scale external lengths by $Ld$ so the reference Cartesian positions are in units of $d$. The spherical auxiliary data have conformal factor $1+\epsilon K_b\arctan(r)/(2r)$ in the new radial coordinate, constant scalar, zero extrinsic curvature, and scalar velocity given by the positive square root of twice their scalar curvature. These smooth data tend to the flat ones as $\epsilon\to0$. Here and below one fixes $\epsilon$ small **before** fixing the compactification scale and letting $d$ grow.

Use local Gaussian time $\tau$ of this spherical solution. Place two source events at $\tau=-3b/4$ and positions $(0,\pm b,0)$ and two receiver events at $\tau=3b/4$ and positions $(\pm b,0,0)$. Join each source to each receiver. In the flat limit the chords are timelike since $\sqrt2 b<3b/2$. Their union, oriented cyclically, winds once about the tube in its spatial projection. The future cones of the sources up to time zero and past cones of the receivers back to zero reach radii $\rho\ge b/4$ and $r\le7b/4$ there. The same bounds with a strict margin inside (4) hold for the data domains of all four paths by continuous dependence, for sufficiently small $\epsilon$. One can use geodesics close to the chords by the endpoint-map argument of [the two-sided experiment](quarter-gravity.md). The product solution on these cones is a valid exterior development. For each half of each arm the causal data domain stays inside the corresponding source or receiver cone by transitivity.

The flat connection can be continued as the time-independent angular connection on these patches. The paths project into the annulus with the same winding, so the loop of parallel transports has exactly the specified conjugacy class. The metric part of the local solution is spherically symmetric. The four equal travel times do not require a rotationally symmetric global distribution of gauge curvature.

**A gauge-invariant correlation.** Let the probe space be a unitary representation $V$ of dimension $n$. Each source produces the normalized invariant pair in $V\otimes V^*$, sending the two factors to different receivers. Reverse which receiver receives $V$ at the other source. At each receiver test the normalized singlet of the incident factors. Contracting the four normalized tensors gives the joint amplitude and probability
$$
           \mathcal A=\operatorname{tr}_V(U_{\rm loop})/n^2,\qquad
           p_{\rm both}=|\operatorname{tr}_V(U_{\rm loop})|^2/n^4 .
$$
Indeed three of the edge transports can be set to identity by vertex frames. The remaining contraction is a single trace. A single receiver sees a maximally mixed pair with success probability $1/n^2$, independently of the loop. For the adjoint representation the half rotation on six of eight real coordinates acts by $+1$ on $1+15$ generators and $-1$ on 12. Its trace is 4, against 28 at identity, giving the ratio $1/49$. This calculation assumes coherent test pairs whose only internal evolution is parallel transport. It measures a conjugacy invariant, without a shared choice of color basis.

## 3. Outgoing cones of the auxiliary solution

We give the exterior estimates because local propagation to every fixed distance as $\epsilon\to0$ would not suffice. Write $\mathfrak r$ for scaled areal radius and set $r_*=b/8$. Use double-null coordinates $u,v$ increasing to the future, normalized on the initial slice by $u=-\mathfrak r$, $v=\mathfrak r$ for $\mathfrak r\ge r_*$. The initial areal radius is strictly increasing in isotropic radius for small $\epsilon$. Denote
$$
 ds^2=-\Omega^2du\,dv+\mathfrak r^2d\omega^2,\qquad
 \nu=\partial_u\mathfrak r,\qquad \lambda=\partial_v\mathfrak r,\qquad
 F_*=1-\frac{2m_H}{\mathfrak r}=-4\nu\lambda/\Omega^2
$$
where $m_H$ is Hawking mass. The normalization and vanishing initial second fundamental form give $\nu=-1/2,\lambda=1/2$ initially. The scalar momentum is permitted to be nonzero.

For clarity the equations needed here, with $\varphi=\Phi/2$ and $Z=\mathfrak r\partial_u\varphi$, $\Theta=\mathfrak r\partial_v\varphi$, are
$$
 \begin{aligned}
 (m_H)_u&=F_*Z^2/(2\nu),& (m_H)_v&=F_*\Theta^2/(2\lambda),\\
 \partial_v\nu&=\partial_u\lambda=
       2m_H\nu\lambda/(\mathfrak r^2 F_*),\\
 \partial_u\Theta&=-Z\lambda/\mathfrak r,&
 \partial_v Z&=-\Theta\nu/\mathfrak r .
 \end{aligned}                                                       \tag{5}
$$
These follow from $R_{\mu\nu}=2\partial_\mu\varphi\,\partial_\nu\varphi$ and the scalar wave equation. Compare the uncharged specialization of [Dafermos, (8)–(20), (26)–(27)](https://arxiv.org/pdf/gr-qc/0307013v3#page=8). We use the equations only.

Initially $0\le m_H\le M$ by nonnegative scalar energy, regular center and the mass at infinity. Take $2M<r_*$. In the future region $u\le-r_*$, $v\ge-u$ the signs $\nu<0<\lambda$ imply $\mathfrak r\ge-u\ge r_*$. The two mass monotonicities along the characteristics to the initial line imply $0\le m_H\le M$, giving $F_*\ge1-2M/r_*>0$. Integrating the logarithmic derivative of $-\nu$ along increasing $\mathfrak r$ at fixed $u$, and of $\lambda$ along decreasing $\mathfrak r$ at fixed $v$, gives
$$
        1\le -2\nu\le e^{D_*},\qquad
        e^{-D_*}\le2\lambda\le1,\qquad
        D_*=\frac{2M}{r_*-2M}.
$$
Indeed each logarithmic variation is bounded by integrating $2M/(\mathfrak r^2(1-2M/r_*))$ from $r_*$ to infinity. These inequalities close the sign argument.

There is no finite-coordinate breakdown on this exterior triangle. On each truncation $v\le V$ the coefficients of the last two transport equations are bounded. The integral equations from the initial line bound $Z,\Theta$ by Gronwall in $u+v$. Together with the preceding bounds the first-order system stays in a compact regular range on the truncation. For example one may evolve $\mathfrak r,m_H,\nu,Z$ in $v$ and $\lambda,\Theta$ in $u$, using the other equations as propagated identities. Differentiated transport gives successive bounds by the same linear estimate. Equivalently the integral formulation with smooth locally Lipschitz right sides continues uniformly on small triangles with those bounds. This proves continuation to any $V$. Every outgoing line reaches unbounded $\mathfrak r$ since $\lambda$ has a positive lower bound.

## 4. Keeping the signals away from the interior

Use the outgoing chart $(u,\mathfrak r)$ in the auxiliary solution. Its metric is
$$
   -B^2 F_*du^2-2B\,du\,d\mathfrak r+\mathfrak r^2d\omega^2,\qquad
     B=-2\nu/F_*,\qquad 1\le B\le C=\frac{e^{D_*}}{1-2M/r_*}.
$$
In particular $C\to1$ as $\epsilon\to0$. Let $\alpha$ be angle from one outward detector direction, $+X$ or $-X$. Define
$$
                  P_*=-Cu-\mathfrak r(1-\cos\alpha).
$$
It is nonincreasing along every future causal curve. In fact, for $w=1-\cos\alpha$,
$$
        |\nabla P_*|_{\rm Lor}^2
         = -2w(C/B-1)-(1-F_*)w^2\le0 .
$$
The sign follows by evaluating the differential on the future outgoing generator and by continuity. The product with the compact factor preserves this inequality.

At either receiver $-u\to b/4$ in the flat limit by smooth dependence of the radial null intersection with the initial slice. Fix $\epsilon$ sufficiently small that $-u>b/5$ there. The outgoing radial generator from that event keeps $P_*=-Cu>b/5$ forever. Its past domain down to the initial slice is contained in $P_*>3b/20$. In this region $-u>3b/(20 C)>b/8$ for small $\epsilon$, so the exterior estimates apply without meeting the inner null boundary. On the initial slice
$$
             P_*=(C-1)\mathfrak r+\mathfrak r\cos\alpha .
$$
Within the excluded set (1), in scaled coordinates, $r\le5$ and $|X|\le a$. Here $P_*\le(1+O(\epsilon K_b))^2(5(C-1)+a)<3b/20$ for the auxiliary data. Thus the entire required initial region is already spherical with flat matter connections. The compact restriction $r<5d$ in (1) matters for this inference. Control on a half-space alone with arbitrarily large initial radius would not follow from this estimate.

Every finite portion of the signal has a compact causal past down to the initial line in the auxiliary exterior, using $v\le V$ and the strict margins. By local Cauchy uniqueness these portions occur in the development of the actual data. Their descriptions agree with the receiver patches of §2. This comparison uses domains determined by the data on which the solutions agree and requires no assumptions about the future of (1). The outgoing generator has affine length proportional to
$$
                          \int B\,d\mathfrak r=\infty ,
$$
as follows from the radial null geodesic equation. It carries an ideal outgoing record to arbitrarily large areal radius, in the same one-ended geometry for both choices of sign. A small cone of nearby orientations is possible by the strict margin, after shifting the receiving event or relaying its record locally.

The [checks](checks/quarter_signals.py) test the null-chart conversion, optical gradient, geometric margins and normalized singlet contractions. The extension and gluing arguments are analytic. The experiment does not identify the distant observers with each other or prove a global scattering result. The field models here and in the [underlying gauge calculation](quarter-flux.md) still leave open the physical definition and survival of the defect sector.

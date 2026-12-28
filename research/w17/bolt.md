# A stationary spacetime with a fractional KK reading

**Exact two-derivative solution.** A Euclidean Kerr–Newman base admits a simple timelike lift with a periodic spin structure on its asymptotic KK circle. For every odd $J\ge3$ there is a parameter range with global time, no horizon, and two points on the circle quotient with opposite KK readings $1/J$ and $-1/J$. Between them the stabilizer is cyclic of order $J$. This is a smooth eleven-dimensional solution on the **covering compactification** with internal K3 and a circle. It has an additional ordinary magnetic flux. Its usefulness for W17 is limited by the scale of the internal orbit, the global charge dictionary and singularities if one further takes the CHL quotient.

The Euclidean input is [Bobev and Ruef (2.12), (4.1)–(4.8)](https://arxiv.org/pdf/0912.0010v1#page=11) at zero NUT parameter. Related stationary lifts and causal tests appear in [Bena et al.](https://arxiv.org/pdf/0909.2559) and the choice of circle acting on a smooth rotating geometry is important in [Dowker et al.](https://arxiv.org/pdf/hep-th/9507143v2). We impose the identifications directly at zero NUT charge. The nonzero-NUT period relation cannot be specialized to this case.

The collapsing-cycle arithmetic has close precedents. Compare [Heidmann, Pani and Santos (2.18)–(2.28)](https://arxiv.org/pdf/2510.05200v2#page=11) with $k=J$, $|\ell|=1$ and vanishing net KK charge at the level of identifications. Their solution-generating seed has a NUT parameter. Here the positive term in $\Delta$ comes from the magnetic field of a Euclidean Einstein–Maxwell solution. Also compare [Bena and Lochet §§2–3](https://arxiv.org/pdf/2510.05217v1) on the asymptotic lattice and [Bianchi et al. (3.33)–(3.38)](https://arxiv.org/pdf/2504.12235v2) for a fractional angular twist at infinity. In (1) below both angles have independent periods after dividing $\tau$ by $B$. No classification or novelty claim is needed.

## 1. The fields

Let $R>a>0$, $d=a/J$, $D=R^2-a^2$, $B=D/d$, $m=R-d$ and $Q=\sqrt{R^2+a^2-2Rd}$. Define on $r\ge R$
$$
 \begin{gathered}
     P=r^2-a^2,\quad x=\cos\theta,\quad S=1-x^2,\quad
     \Sigma=r^2-a^2x^2,\qquad
     \Delta=(r-R)(r-R+2d)=P-2mr+Q^2,\\
     \eta=d\tau+a S d\phi,\qquad
     \chi=P d\phi-a\,d\tau,\qquad c=QR/D .
 \end{gathered}
$$
Here $\tau$ has period $2\pi B$, $\phi$ has period $2\pi$, and $t$ below is real and nonperiodic. Use the orientation $dr\wedge dx\wedge d\tau\wedge d\phi$. Put
$$
 \begin{split}
   h&=\Sigma\left(\frac{dr^2}{\Delta}+\frac{dx^2}{S}\right)
                 +\frac{\Delta\eta^2+S\chi^2}{\Sigma},\\
   C&=\frac{Qr}{\Sigma}\eta-c\,d\tau,\qquad
   A=-\frac{Qx}{\Sigma}\chi,\qquad M=dA,\qquad L=dC .
 \end{split} \tag{1}
$$
The displayed $A$ is a local potential. The one-form $C$ is global. The Maxwell relations and base Einstein equation are
$$
       L=-*_h M,\qquad
       {\rm Ric}(h)_{ij}=2 M_{ik} M_j{}^k-h_{ij}|M|^2 ,
 \tag{2}
$$
where the norm includes the factorial. In the convention of the source above the base two-form is $2M$, with rotation parameter $-a$, magnetic parameter $Q$ and electric and NUT parameters zero. One can check the duality directly by differentiating (1) in the orthonormal planes built from $(dr,\eta)$ and $(d\theta,\chi)$.

Take a Ricci-flat Kähler K3 $X$ with Kähler form $\omega_X$, two flat spectators $\xi_1,\xi_2$, and
$$
 \mathcal J=\omega_X+d\xi_1\wedge d\xi_2,\qquad
 g_{11}=-(dt+C)^2+h+g_X+d\xi_1^2+d\xi_2^2,\qquad
                         G_4=M\wedge\mathcal J . \tag{3}
$$
Use physical units for $G_4$ here. The orientation is $(dt+C)$ followed by the base orientation and the Kähler orientation of the six remaining directions. Then
$$
 *_{{11}}G_4=(dt+C)\wedge *_h M\wedge\mathcal J^2/2 .
$$
It follows from (2) that $dG_4=0$ and $d*_{11}G_4+G_4^2/2=0$. For the Einstein equation, use
$$
 {\rm Ric}_{AB}=\tfrac12\langle\iota_A G_4,\iota_B G_4\rangle
                              -\tfrac16 g_{AB}|G_4|^2
$$
as in [the supergravity normalization](https://arxiv.org/pdf/1207.3082v2#page=5). The Kähler norm is three and contraction of $\mathcal J$ is an isometry, so the six internal equations reduce to Ricci flatness. On the five-dimensional part the required tensor is $\tfrac32 M_{ik}M_j{}^k-\tfrac12 g_{ij}|M|^2$ with $M$ horizontal. In an orthonormal frame with time direction $\partial_t$, the Ricci tensor of the timelike fibration has
$$
     {\rm Ric}_{00}=\tfrac12 |L|^2,\quad
     {\rm Ric}_{0i}=0,\quad
     {\rm Ric}_{ij}={\rm Ric}(h)_{ij}+\tfrac12 L_{ik}L_j{}^k .
$$
These identities follow from the horizontal bracket with vertical component $-L_{ij}\partial_t$ and $d*_h L=0$. Since $L_{ik}L_j{}^k=|M|^2h_{ij}-M_{ik}M_j{}^k$, the equations agree.

## 2. The collapsed cycles

Use $y=\tau/B$ and $\beta=\phi-Jy$. In the interior of the bolt $r=R$ it is the $y$ circle at fixed $\beta$ which collapses. In these coordinates
$$
      \eta=(B+aJS)dy+aS\,d\beta,\qquad
      \chi=P\,d\beta+J(P-D)dy .
$$
At $r=R$, $B+aJS=\Sigma/d$. With $w=\sqrt{2(r-R)/d}$, the radial metric coefficient at $w=0$ is $\Sigma$, and the leading term in the collapsing angular metric is $\Sigma w^2dy^2$. The differences after dividing out the polar powers are smooth in $w^2$. All mixed terms with $dy$ vanish to order $w^2$. In particular $C(\partial_y|_\beta)=0$ at the bolt by the value of $c$. At the north and south poles the $\beta$ circle collapses with unit slope. At a corner the two cycles are independent primitive generators of the torus, and the mixed angular coefficient is divisible by $w^2\sin^2\theta$. These even polar expressions give smoothness also at the simultaneous collapses. The base is diffeomorphic to $\mathbb R^2\times S^2$ using the two polar pairs $(w,y)$ and $(\theta,\beta)$.

Both polar lifts are bounding, so the original $y$ at fixed $\phi$ has sign $(-1)^{1+J}$ and hence the periodic spin lift. The physical circle generator at fixed $\phi$ is
$$
               K=\partial_y|_\beta-J\partial_\beta .
$$
It vanishes only at the two poles of the bolt. Along the open bolt it has stabilizer $\mathbb Z/J$, and away from the bolt it acts freely. With $K$ spacelike as checked below, the spatial KK connection $\alpha=g_{11}(K,\cdot)/g_{11}(K,K)$ at fixed $t$ obeys
$$
        \alpha(\partial_\phi)=-1/J
          \quad\text{on the open bolt},\qquad
        \alpha(\partial_\phi)=0\quad\text{on either ordinary axis}.
$$
This follows from $K=-J\partial_\phi$ on the bolt. Integrate $d\alpha/(2\pi)$ over a surface swept out by the meridian along a path from one ordinary axis to the bolt, taking the limit from the free locus. Stokes gives $-1/J$ for this orientation. The two poles read oppositely with the outward orientations around the ends. The asymptotic KK magnetic charge is zero. These readings are fixed by the stabilizer and are independent of where the generating path runs on the free locus.

## 3. A global time and direct escape

Write $b=a/R$. The no-closed-causal-curve range we use is
$$
      c^2<1\quad\Longleftrightarrow\quad 3b-b^3<2/J .
 \tag{4}
$$
Let $b_*$ be the unique root of equality in $(0,1)$, so $0<b<b_*<1/J$. Direct inversion in the two angular directions gives
$$
     \frac{|C|_h^2}{c^2}=
     \frac1\Sigma\left[\frac{(r-R)(r+a^2/R)^2}{r-R+2d}
                                                    +a^2S\right].
$$
This is at most one. Indeed for $z=r-R$ subtract the first bracketed term from $P$ and multiply by $z+2d$. The result is
$$
      2dD+(4dR-3a^2-a^4/R^2)z+2(d-a^2/R)z^2 .
$$
Every coefficient is positive by $2dR^3>3a^2R^2-a^4$, which is (4). Thus $g^{tt}=-1+|C|_h^2\le -(1-c^2)<0$. In particular there is no periodic identification of time and no causal circle. At infinity the change
$$
           T=t/\sqrt{1-c^2},\qquad
           Z=\sqrt{1-c^2}\,\tau+c\,t/\sqrt{1-c^2}
$$
gives a flat time and circle with physical asymptotic radius $Y=B\sqrt{1-c^2}$.

The spacetime is globally hyperbolic. For a future causal trajectory the speed in the complete Riemannian product $h+g_X+d\xi^2$ is at most $(1-c)^{-1}$ in coordinate time, by (3). Finite time endpoints are therefore extendible, and each $t$ slice is Cauchy. Any finite spatial path can be traversed timelike by taking enough coordinate time. There are also escaping radial null geodesics. On either outer axis take $g_X,\xi_i$ coordinates constant, positive conserved energy $E=dt/ds+C(d/ds)$ and vanishing conserved $\tau$ momentum for affine parameter $s$. The axis is totally geodesic as a fixed set. On it the null equation is
$$
       (dr/ds)^2=E^2\left(\Delta/P-C_\tau^2\right).
$$
This is positive for $r>R$ by the same bound on $|C|$ and tends to $E^2(1-c^2)$. Thus an outward branch reaches arbitrarily large radius with infinite affine length. The incoming branch is available as well. A timelike path from any spatial location to an outer axis can send a signal out on such a ray. There is no event horizon shielding the bolt.

## 4. The magnetic bundle and the size of the orbit

At the two poles use $A_N=A+Q\,d\beta$ and $A_S=A-Q\,d\beta$. Each is smooth at its own pole and through the bolt in that patch. The coefficient of $dy$ at fixed $\beta$ in $A$ is proportional to $P-D$ and thus vanishes on the bolt. On either ordinary axis the $d\beta$ singularity is canceled by its patch term. The difference of the local gauge potentials is $2Qd\beta$, and $\int_{S^2}M=4\pi Q$ on the bolt with the $\theta,\beta$ orientation. There is also a magnetic flux of this size at infinity. It is not a neutral configuration for the full set of fields.

With $q_0=(2\pi\ell_{\rm P})^3$, the ordinary integral four-form condition is
$$
             \frac{4\pi Q}{q_0}[\omega_X]\in H^2(X;\mathbb Z) .
$$
Indeed the base retracts to the bolt, the spectators are noncompact, and the only other possible degree-four period is on $X$ itself where the four-form is zero. The gravitational shift has integral periods since $\int_X p_1=-48$ and the base has no fourth cohomology. At fixed $\phi$ the two asymptotic $y$ Wilson values from the patches differ by an integral class under this condition. For **zero** three-form Wilson value at infinity and odd $J$ choose the displayed class even. The individual periods are then $\mp (2\pi Q J/q_0)[\omega_X]$ modulo the integral lattice.

This quantization allows large solutions at fixed vacuum radius. Choose a Kähler class on a rational ray once and keep its metric fixed. At fixed $Y$ one has
$$
            R=\frac{Y b}{J(1-b^2)\sqrt{1-c^2}},\qquad
            Q=R\sqrt{1+b^2-2b/J}.
$$
As $b$ increases to $b_*$ both $R$ and $Q$ diverge continuously. Hence every sufficiently large allowed even multiple on that ray occurs. No claim of a quantized quantum state is made from flux quantization alone.

This large-$R$ limit has a limitation. At the equator of the bolt,
$$
         |K|=J \frac{D}{R}\sqrt{1-(Qa/D)^2}.
$$
Since $Qa/D=cb$ and $b<1/J$, this is bounded below by $J R(1-J^{-2})^{3/2}$. The length between the poles measured on the bolt along $\theta$ at fixed angles and time is between $\pi\sqrt D$ and $\pi R$. The KK orbit radius in the middle is thus at least of the order of the separation. There is no limit of this family with a uniformly small internal orbit relative to that length. The fractional connection reading follows exactly in the higher-dimensional geometry. A description by a thin, weakly perturbed defect of the lower-dimensional vacuum would require an additional argument.

## 5. Relation to the CHL test

Taking the extra quotient by $h$ combined with $1/p$ of the KK orbit produces the desired mapping torus at infinity. For $p\nmid J$ the action on the open bolt is free, but at its poles it meets fixed points on K3. The local spatial cyclic weights in the transverse directions are of type $(d,-d,1,\pm J)$ up to signs and generator convention. The [spin fillings for such links](chl-free.md#3-spin-fillings-of-the-seven-dimensional-lenses) control scalar curvature of initial data. Gluing one into an exact stationary spacetime need not preserve the field equations or stationarity. Consequently the covering solution is not an exact smooth stationary CHL pair. For $p\mid J$ there are fixed loci along the bolt as well.

The [checks](checks/bolt.py) verify the Hodge dual, the causal polynomial, the magnetic period and all components of the five-dimensional Einstein equation at four rational points by direct Christoffel differentiation. The general field-equation argument uses (2). Decay, possible quantum source restrictions, the full character on charged probes and the scale of the effective defect require independent analysis.

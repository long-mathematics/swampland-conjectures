# Smooth initial data for two opposite magnetic ends on the Gross–Popescu cover

**29 December 2026.** Work in two-derivative bosonic eleven-dimensional supergravity at the level of classical Cauchy data. Use [the separate spin caps](spin-return.md) for $(H-A)/32$ and for $tA$ with one fixed irrational $t$. The internal space at infinity is the simply connected Gross–Popescu six-manifold $X$, with the same Ricci-flat metric and any common flat three-form difference $\chi$ for both families.

After one sufficiently large overall scale choice there exist complete smooth data with a single asymptotic transverse region, no magnetic sources, zero initial electric field and the following properties.

* One noncompact spatial direction $\xi$ runs along the magnetic strings. Transverse to it, the two ends of each pair have separate compact caps. They are joined by an arm with fixed cross section in its interior and uniformly bounded transverse size. Its length tends to infinity.
* Punctured links at intermediate scales exterior to each end give opposite readings. On free curve charges $(m,n)$ these are $\pm(m-n)/32$ in one family and $\pm tn$ in the other. Both the core and the compact caps can be kept fixed as the length grows, apart from a specified metric join in a bounded radial collar.
* The ADM mass per physical string length is a positive constant times the length measured along the arm, with bounded error. The constants in the resulting estimate do not depend on separation.

Consequently the common integral kernel of these **initial** exterior measurements is $32\mathbb Z\times\{0\}$. The result concerns a common five-dimensional vacuum at infinity. It does not go through a four-dimensional duality. A physical interpretation also requires control of the evolution and of which sources and particles occur in the quantum theory.

## 1. Exterior and product ends

We adapt the [positive exterior of the CHL pair](chl-pair.md#1-a-positive-exterior-margin) with a different core, a product internal metric and product ends. Use $s\in\mathbb R$, $0\le\theta\le\pi/2$, azimuth $\phi$ of period $2\pi$ and fix $0<a<1$. Set
$$
 \Lambda=a^2\sin^2\theta+\cos^2\theta,\qquad
 F=\frac{a\sin\theta\cos\theta}{\sqrt\Lambda},\qquad
 h=ds^2+d\theta^2+F^2d\phi^2.
$$
The north pole $\theta=0$ has cone angle $2\pi a$ and will be replaced. The south pole is regular. The angular Gauss curvature is $K_0=1+3a^2/\Lambda^2$. Let $G_0$ be the positive decaying Green function of $-\Delta_h+1/4$ with pole $p$ at $s=0$ on the south axis, normalized to $1/r$ in geodesic distance $r$ from $p$. Take the regular branch at the north axis. This is the axisymmetric Green problem of the cited construction. Near the north axis one can pass to the smooth angular metric with radius function $F/a$ to obtain ordinary even regularity of invariant solutions. Separation on the compact angular space gives
$$
       G_0=b_0 e^{-|s|/2}\big(1+O(e^{-\sigma |s|})\big),
               \qquad b_0,\sigma>0 ,
$$
with derivatives, by the constant mode and the positive spectral gap. At the pole $G_0=1/r+D_0+O(r)$.

Take a large fixed $T$ and a length parameter $L$ tending to infinity. Put $S_0=\log(L b_0^2/T)$. Start with $u=\sqrt L G_0$, changing by a smooth cutoff to $\sqrt L b_0 e^{-|s|/2}$ over $S_0-2\le |s|\le S_0-1$. The relative error with two derivatives in that strip tends to zero. Use the three-metric $u^4 h$ and the unchanged internal $g_X$. Before that strip the scalar curvature is
$$
        u^{-4}(2K_0-8\Delta_h u/u)=6a^2\Lambda^{-2}u^{-4}.
$$
The interpolation leaves a positive lower bound $c u^{-4}$. At $|s|=S_0$ slow the logarithmic derivative in the outward coordinate from $-1/2$ to zero. Take it smooth, nondecreasing, with derivative at most $3a^2/8$, and constant near both ends. This costs a fixed coordinate length depending on $a$. Since $u''/u\le1/4+3a^2/8$, the scalar curvature remains at least $3a^2u^{-4}$. Retain a constant strip at each end and truncate at $|s|=S=S_0+O_a(1)$. The terminal value of $u^2$ is a fixed positive multiple of $T$.

## 2. Smoothing the sphere and installing the core

Define
$$
       \lambda(s)=u(s,0)^2,\qquad d\tau=\lambda ds,\qquad
       R=\lambda\theta,\qquad w=u(s,\theta)^2/\lambda .
$$
The letter $\lambda$ here denotes a length function. Dots are derivatives in $\tau$. In a bounded radial collar the three-metric has the exact form
$$
       w^2\left[d\tau^2+(dR-R\dot\lambda\,d\tau/\lambda)^2+
                     \big(\lambda F(R/\lambda)\big)^2d\phi^2\right]. \tag{1}
$$
Throughout, $\lambda\gtrsim_a T$, $\dot\lambda=O(1)$, $\ddot\lambda=O(1/\lambda)$, with corresponding higher derivative estimates. On a fixed collar, $w=1+O(\lambda^{-2})$ with the required derivatives. These follow from the spectral expansion, smooth evenness at the north axis and the fixed taper.

Choose a smooth positive disk profile $f(r)$ for $r>0$ with $f(0)=0$, $f'(0)=1$, $-f''=j(r)>0$ on $0<r<1$ and $f=a(r+c)$ for $r\ge1$. For example take $j$ linear near zero and decreasing to zero with a flat exponential tail at one, normalized to integral $1-a$. Then $c>0$. The Gauss curvature $j/f$ has a positive limit at the center. Put $R=r+c$ in the collar. For $r$ near one and outward replace $\lambda F(R/\lambda)$ in (1) by
$$
                         f(r)+\lambda F(R/\lambda)-aR .
$$
The change is zero for $r\ge1$. On a fixed collar $r$ bounded away from zero, the change in scalar curvature is
$$
                  \frac{2j}{f}
                  +O(\lambda^{-1})\big(|f-aR|+|f'-a|+|f''|\big).
$$
Indeed the dependence on the radial two-jet converges with its first jet derivatives to that of the product expression $-2f''/f$, with error $O(\lambda^{-1})$ by (1). Integrating the decreasing tail from one bounds the absolute differences by $Cj$ just inside one. The original positive lower bound therefore persists for large fixed $T$.

In a compact interval inside $0<r<1$ interpolate to $d\tau^2+dr^2+f^2d\phi^2$ using a fixed smooth radial cutoff. The two metrics converge to one another with two derivatives there and the product has a fixed positive scalar curvature margin. At the terminal strips $w=1$ and $\dot\lambda=0$. The resulting metric, provisionally continued to the disk center, is a line times a smooth positively curved two-sphere, independent of $L$ under the coordinate identifications. Take the same prescription at both ends.

Now use [the cap metric with fixed exterior](spin-return.md#5-a-positive-cap-metric-with-fixed-exterior) on this terminal sphere times $X$. Replace a smaller north disk strictly inside the exact $f$ region. The resulting eight-dimensional metric on the new core $P$ has a positive scalar curvature minimum and agrees on an outer collar with $g_X+dr^2+f^2d\phi^2$, taking the replacement slightly inside that collar. Use $d\tau^2+g_P$ on this part all the way along the arm. Attach the two compact nine-dimensional caps with opposite orientations on the terminal product strips. The only dependence on $L$ of the core join is in (1) and its bounded radial modifications. The auxiliary cone axis is gone.

## 3. Topology and field data

Before deleting the pole times $X$, the transverse nine-manifold is the double of the separate cap with a lengthened collar. It is simply connected by the [cap computation](spin-return.md#4-connectivity-and-the-extra-loops) and van Kampen. It has a spin structure whose spin class has an integral half, since the double is the rounded boundary of the cap times an interval and the tangent bundle is stably the restriction. Removing $\{p\}\times X$ preserves simple connectivity by general position. The result has one asymptotic $\mathbb R^3\times X$ region. For $s\ne0$ a full link separates and bounds its own compact side.

Write $\beta=(H-A)/32$ or $tA$ and take the corresponding harmonic real representative $b_\beta$. On the exterior disk choose $\Omega$ with integral one supported on a fixed angular band strictly between the poles. Use
$$
                         G=b_\beta\wedge\Omega .
$$
At all lengths this vanishes on the joining collar and in a neighborhood of the asymptotic axis. The flat difference at infinity is $\chi$ by choosing the primitive of $\Omega$ to vanish in a neighborhood of the south pole. Near the north seam the meridian class is $\chi+\theta_1\smile\beta$ modulo periods, where $\theta_1$ is the unit class of the azimuth circle. The exterior coefficient for a cycle $Q$ is
$$
          \int_{\text{exterior disk}\times Q}G=\int_Q b_\beta .
$$
The interior has the fixed compact return in the first family and zero curvature for this field in the second. Pull back all link fields on the cylinder and use the separate cap fields with the indicated boundary data. The ordinary differential character can be taken from the same cap on the double. Thus $G$ is smooth, closed, has the appropriate periods and satisfies $G\wedge G=0$ throughout. Opposite boundary orientations give opposite exterior readings.

There is no hidden degree-eight absolute torsion class in the transverse space. The compact double has $H^8=0$ by simple connectivity and duality. In the sequence for deleting $\{p\}\times X$ the next relative group is $H^6(X)=\mathbb Z$ by Thom isomorphism, and it maps isomorphically to top cohomology of the double by integration. This is an absolute group calculation. Boundary conditions on quantum fields may carry additional information.

## 4. The gravitational constraints with one spectator

Take the product with the line $\xi$ and then multiply the entire spatial metric by a common constant $B^2$. Keep the four-form in integral units. With zero initial electric field the form constraints hold by $dG=0$ and $G\wedge G=0$, including the Chern–Simons term. The matter momentum vanishes. Write $\mathcal E$ for the magnetic source in the Hamiltonian constraint, a fixed positive constant times the squared four-form norm.

At the reference scale the exterior scalar curvature has lower bound $c u^{-4}$ and $\mathcal E\le C u^{-8}$ there, since the field occupies the angular band. In the modified collar the field vanishes. On the fixed core interior and compact caps there is a uniform positive scalar curvature margin and a uniform field bound. Curvature changes by $B^{-2}$ and $\mathcal E$ by $B^{-8}$. Since $u$ is bounded below independently of separation, one fixed sufficiently large $B$ gives $\mathcal R>\mathcal E$ everywhere in both families.

Let $e$ be the parallel unit covector along the spectator and $g$ the rescaled ten-dimensional spatial metric. Use
$$
       k=\sqrt{(\mathcal R-\mathcal E)/72},\qquad
                        \mathcal K=k(g-9e\otimes e).                 \tag{2}
$$
The eigenvalues are nine copies of $k$ and one of $-8k$. Thus $\operatorname{tr}\mathcal K=k$, $|\mathcal K|^2=73k^2$ and
$$
 \mathcal R+(\operatorname{tr}\mathcal K)^2-|\mathcal K|^2=\mathcal E,
   \qquad \operatorname{div}(\mathcal K-g\operatorname{tr}\mathcal K)=0 .
$$
The second identity uses independence of $\xi$. In particular the data need only one spatial spectator. At infinity $\mathcal K$ decays as inverse radius squared and the momentum tensor has zero contraction with the asymptotic spatial normal.

## 5. Scales and mass

A line at a fixed point of the core has length
$$
       \ell=B\int_{-S}^S\lambda(s)\,ds
                   =B L C_G+O(1),\qquad
                C_G=\int_{\mathbb R}G_0(s,0)^2\,ds>0 .
$$
The truncation and taper cost $O(T)$ at the reference scale, with $T$ fixed. At scales $T\ll L e^{-|s|}\ll L$ the exterior part of a measuring link has radius of order $B L e^{-|s|}$, while the core stays bounded. Its intrinsic longitudinal scale back to its own cap is of this same intermediate order, by integration of $\lambda$. The whole angular flux remains on the punctured link.

Near $p$ the metric is exactly the reference product with $u=\sqrt L G_0$. Inverting the radial coordinate gives a complete asymptotic end, with transverse isotropic radius $B L/r$ and mass coefficient $2B L D_0$. The reference normal-coordinate errors of order $r^2$ do not affect the mass. Thus in units of the five-dimensional Newton constant times ADM mass per unit physical string length,
$$
                      \mathcal M=2B L D_0
                         =\frac{2D_0}{C_G}\ell+O(1).
$$
For positivity one can use the [strip identity for the same Green function](chl-pair.md#4-length-and-mass). There is also a direct comparison. Put $x=\pi/2-\theta$ and $f_0(x)=F(\pi/2-x)$. Since $-f_0''/f_0>1$, the Wronskian with $\sin x$ gives $f_0'/f_0<\cot x$ for $0<x<\pi/2$. The round function
$$
                       U=(2(\cosh s-\cos x))^{-1/2}
$$
has the same principal pole, zero constant term there and negative $x$ derivative. Hence $(-\Delta_h+1/4)U<0$ off the pole by comparison with its round equation. The extra source is locally integrable at the cone axis, with no boundary delta since $f_0 U_x$ tends to zero there. The positive Green operator applied to the difference gives $D_0>0$. For instance one can keep only a smooth positive subsource supported away from both axes for a strict lower bound at the pole.

## 6. Limits

[The checks](checks/spin_pair.py) verify the curvature, Green comparison, taper estimate, metric coordinate changes, constraint coefficients and mass scaling. The compactification and the local cap shapes are fixed before sending the length to infinity. The fields obey the classical constraints at one time. Linear cost for this family does not prove a tension lower bound, stationarity or stability. In particular an initial punctured flux alone can be mimicked by [a dispersing pulse](pulse.md). The first family's internal integral period distinguishes its topology but does not settle what observers see later.

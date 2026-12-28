# One-ended magnetic initial data with a closed sheet of small deficit

**Classical result and scope.** This note gives a one-ended exterior geometry realizing both the link and the flux selected by [the RR link test](rr-link.md), assuming the indicated relative sector can be filled by an ideal sheet. It works at fixed small deficit and fixed nonzero flux, with the length unbounded. The geometry solves the constraint equations with an ideal codimension-two tension. No prescribed endpoint current or imposed external force occurs. This is a conditional model. The asymmetric string background, including the source and the sum over topologies, still has to supply the sector. The construction does not by itself exhibit a state of string theory.

Charge carried by a wormhole is a classical Misner–Wheeler idea. For related time-symmetric charged data in dilaton gravity see [Ortín](https://arxiv.org/abs/hep-th/9501094). Here the dilaton initially has constant value and zero normal derivative. In particular this ansatz needs no boundary identification of two different scalar values. The scalar can accelerate in the subsequent evolution. We do not require the data to be static.

## 1. Fields and topology

Use six spacetime dimensions and two translation-invariant spectator spatial coordinates. Quote masses per spectator coordinate area at infinity. The transverse space is
$$
 X=(S^1_{2\ell}\times S^2)\setminus\{p\},\qquad p=(0,S),
$$
where $S$ is the south pole. The sheet has support $S^1\times\{N\}$ in $X$, with $N$ the north pole. In the full spatial manifold take its product with the spectators. Every two-sphere at a fixed nonzero circle coordinate $s$ intersects the sheet once. A small sphere surrounding the deleted point has zero net flux. Use the graviphoton field strength
$$
 F=m\,\omega_\epsilon,\qquad \omega_\epsilon=dA_\epsilon/\mathcal A_\epsilon ,
$$
where $dA_\epsilon$ denotes the area element of the two-dimensional reference metric below and $\mathcal A_\epsilon$ its area. The $2\pi$ in Wilson exponents is absorbed into $F$. In this note $m=(1,2,2,1)^t$ in the [charge conventions](rr-link.md), with reversal allowed.

The full vector period lattice is $5E$. The prescription is a relative sector. On the complement of the sheet a gauge potential smooth at $S$ is
$$
 A=-m\left(\int_\theta^\pi f(v)\,dv\right)\frac{d\phi}{\mathcal A_\epsilon}.
$$
Then $dA=F$, and the meridian near the north pole has value $-m$ modulo $5E$. The exterior pole readings use the opposite sign to the interior flux, up to end orientation. There is no claim of a smooth vector bundle of this period on the entire sphere. Instead the NS part defines a bundle for the perturbative vector periods $E^*$, and the proposed RR extension needs exactly one sheet as in [the RR link test](rr-link.md). The representative carries no additional localized NS flux. The actual singularity of a microscopic source could alter that prescription.

Give the spectators the flat metric, and take the transverse metric $u^4 h$ with
$$
 h=ds^2+d\theta^2+f(\theta)^2d\phi^2,\quad
 f(\theta)=\sin\theta\,(1-\epsilon\chi(\theta)).
$$
Here $\chi$ is a smooth cutoff equal to one near zero and vanishing near $\pi$. The cone deficit is $2\pi\epsilon$ at $N$. Away from $N$, $K=-f''/f$ is positive for fixed sufficiently small $\epsilon\ge0$. Smoothness in polar distance is understood on the regular angular cover in this axially symmetric construction.

Take zero second fundamental form, no electric fields, zero tensor field strength and no scalar gradients. The vector Gauss and momentum constraints vanish. The magnetic Bianchi identity holds off the core. $F\wedge F=0$ eliminates the quadratic tensor source on the slice. A primitive tension source at rest produces the scalar curvature measure $4\pi\epsilon$ per unit induced sheet volume exactly when
$$
                  \epsilon=4 G_6\mu ,
$$
where $\mu$ is its tension, and the Einstein equation uses $\kappa^2=8\pi G_6$. This follows by integrating the two-dimensional scalar curvature on the transverse cone. The regular magnetic energy has density $\beta u^{-8}/(16\pi G_6)$ with $\beta>0$ fixed by the metric on gauge charges, $m$ and the inverse squared area of the reference sphere. The regular Hamiltonian equation is exactly
$$
 L_\epsilon u:=(-\Delta_h+K/4)u=\tfrac{\beta}{8}u^{-3}
 \quad\text{on } X .\tag{1}
$$
The singular part at $N$ is entirely the tension if $u$ is regular and even there. This is the ideal source model, without a further localized tensor density or a second charge smeared over the axis.

## 2. The two scales

Let $G_\epsilon$ be the positive Green function of $L_\epsilon$ on the infinite cylinder with pole $p$, normalized to $1/r$ in geodesic radius at the pole. We use the regular (Friedrichs) axis. Write
$$
 G_\epsilon=1/r+A_\epsilon+O(r).
$$
Here the scalar $A_\epsilon$ is the regular part, distinct from the earlier area notation $dA_\epsilon$. Let $\nu^2>0$ be the lowest eigenvalue of $-\Delta_{S^2_\epsilon}+K/4$, with positive eigenfunction $\varphi$. For $|s|\ge1$ one has, uniformly in angle,
$$
 G_\epsilon(s,\theta)=c\,e^{-\nu|s|}\varphi(\theta)+O(e^{-\nu_1 |s|}),\qquad
 c>0,\quad \nu_1>\nu .
$$
Indeed the pole and coefficients are axially symmetric. On this sector the angular operator is a regular smooth-axis operator because $f'/f=\cot\theta$ near both poles. Use the positive lowest mode and the discrete spectral expansion of the angular operator, with coefficients decaying exponentially in $|s|$ after separation. The same uniform bounds hold for a fixed finite number of derivatives beyond $|s|=1$. Positivity of the angular ground state also at the poles follows from the ordinary smooth-axis maximum principle. Existence, uniqueness and the local expansion at $p$ follow from the positive uniform potential and the usual three-dimensional Green parametrix, since $p$ is smooth. The Green function and expansion are smooth in small $\epsilon$, by a resolvent perturbation supported away from the pole. At $\epsilon=0$,
$$
 G_0=\frac1{\sqrt{2(\cosh s+\cos\theta)}},\qquad \nu=1/2,\qquad A_0=0 .
$$

Choose $a>0$ and $L$ with $L/a$ large and
$$
        a=L e^{-2\nu\ell}.
$$
Set $u_0=\sqrt L\sum_{k\in\mathbb Z}G_\epsilon(s+2k\ell,\theta)$. There is one puncture with leading coefficient $\sqrt L$, producing one asymptotically flat end by the radial inversion $R=L/r$. For $|s|\le\ell$, $u_0\gtrsim\sqrt L e^{-\nu|s|}$. Away from a fixed ball at $p$ there is a matching upper bound. In particular the reflection sphere $s=\ell$ has metric length scale $a$.

**Solve (1).** On the compact periodic cylinder including $p$ define
$$
 v_0=L_\epsilon^{-1}\big(\tfrac\beta8 u_0^{-3}\big)
$$
with the right side continuously zero at $p$. Then $u_0$ and $u_0+v_0$ are lower and upper solutions. Equivalently solve for $v=u-u_0$ in $0\le v\le v_0$ by compact fixed point, since $v\mapsto L_\epsilon^{-1}(\beta(u_0+v)^{-3}/8)$ preserves this interval. All operators can be restricted to the regular axially symmetric sector. The difference equation and positivity of $L_\epsilon$ give uniqueness in this class. Reflection at $s=\ell$ is preserved. That cross-section is totally geodesic off the cone and minimal with its induced pole. Its null expansions on the regular part at the initial instant both vanish. These facts do not assert an outermost or event horizon.

The maximum principle gives $v\lesssim\beta a^{-3/2}$. A more useful bound holds with $d=\ell-|s|$,
$$
              0\le v\lesssim\beta a^{-3/2}e^{-\nu d} .\tag{2}
$$
In fact the source is bounded by a constant times $\beta a^{-3/2}e^{-3\nu d}$. Dominate its angular dependence by a constant times $\varphi$. The inverse on this mode is convolution with the periodic sum of $e^{-\nu |s|}/(2\nu)$. The triangle inequality for circular distance, followed by integration of $e^{-2\nu d}$, proves (2). In particular $v(p)\lesssim\beta/(a\sqrt L)$. We take $a^2\gg\beta$ if a weakly perturbed throat of scale $a$ is desired.

On $1\ll |s|$ with $d\gg1$ the metric scale is $r_* = L e^{-2\nu|s|}$ and $a\ll r_*\ll L$. At either end the leading conformal factor is $\sqrt{r_*}c\varphi$, with relative errors
$$
 O(e^{-(\nu_1-\nu)|s|})+
 O(a/r_*)+O(\beta/(a r_*)).
$$
The two orientations are opposite. The field has exactly one unit $m$ through each such section and norm of order $|m|/r_*^2$. For a polar cap of angular size $\delta$ the lost flux is $O(\delta^2)|m|$ independently of $L$. These are measurements on all intermediate scales. A single phase inserted on a chosen distant annulus would not give this property. The proper length along the north line is $\int_{-\ell}^{\ell}u(s,N)^2 ds$ and has leading term $L\int_\mathbb R G_\epsilon(s,N)^2 ds$. The error is $O((a+\beta/a)(1+\ell))$ under the stated smallness hypothesis, using (2) and the image sum. Thus the length is comparable to $L$, with a possible logarithmic correction to proportionality. Cutting through the reflection sphere gives the two sides of one bridge. In the asymptotically flat exterior they are two mouths joined by the long visible part of the sheet. They share one asymptotic region.


## 3. Exterior energy and controlled flux

In geometrized units $G_6$ times ADM energy per spectator area is
$$
 \mathcal M=2\sqrt L\left(\sqrt L A_\epsilon+
          \sqrt L\sum_{k\ne0}G_\epsilon(2k\ell,\pi)+v(p)\right)
          =2 L A_\epsilon+O(a+\beta/a).\tag{3}
$$
Indeed the inverted asymptotic three-metric has conformal factor $1+\mathcal M/(2R)+O(R^{-2})$ relative to a metric differing from flat space by $O(R^{-2})$. The spectator block has no derivative term. The image sum has size $e^{-2\nu\ell}$ and (2) controls the last term. The correction to $2 L A_\epsilon$ is nonnegative. At fixed $a,\beta,\epsilon$, this is a bounded excess over the infinite-cylinder coefficient in the separation parameter $L$. It is not a claim of a bounded remainder after replacing $L$ by physical proper length.

For small positive $\epsilon$ the coefficient is positive and
$$
                   2 A_\epsilon=\epsilon/4+O(\epsilon^2) .
$$
For clarity, set $\dot f=-\chi(\theta)\sin\theta$. Vary the Green identity at zero. Since $\dot f$ vanishes near the source the variation of the pole term is just $4\pi A'_0$. The negative of this variation is the derivative of the quadratic form at fixed $G=G_0$,
$$
 -4\pi A'_0=2\pi\int_{\mathbb R}\int_0^\pi
 \left[\dot f(G_s^2+G_\theta^2)-\tfrac14\dot f'' G^2\right]d\theta\,ds .
$$
This uses the regular potential $K/4$ only. The singular curvature has already canceled the tension equation. Integration by parts twice in $\theta$ gives a boundary contribution $-G(s,N)^2/4$ inside the $s$ integral since $\dot f'(0)=-1$. The remaining factor multiplying $\dot f$ equals
$$
 G_s^2+G_\theta^2-\tfrac14(G^2)_{\theta\theta}
       =-\tfrac18\partial_s\frac{\sinh s}{(\cosh s+\cos\theta)^2}.
$$
It integrates to zero on the support of $\dot f$. Finally $G(s,N)=1/(2\cosh(s/2))$ has integrated square one. This proves $A'_0=1/8$. In particular the leading small-deficit term of (3) is $G_6\mu L$, independently of the regular cutoff.

The magnetic energy is also bounded directly. Suppressing the fixed kinetic coefficient it scales as
$$
 \int_X |F|^2_{u^4h}\,d{\rm vol}_{u^4h}
          =\int_X u^{-2}|F|^2_h\,d{\rm vol}_h
          \lesssim |m|^2/a .
$$
The lower bound of the same order follows in a strip of fixed coordinate width around $s=\ell$ from $u^2\lesssim a$ there. Thus flux at the throat costs finite energy at fixed scale. The conical idealization is essential in separating the sheet action from bulk vector energy.

**Against screening by concentrating ordinary curvature.** In the same geometry, consider any other field with the same integrated flux and bounded total positive $L^2$ energy. Suppose a fixed part $\Delta$ of the flux has to be placed in a physical core of transverse radius at most $b_0$ on each section in a long regular segment where the scale is $\asymp L$. For example one may use a closed coordinate subinterval of $0<s<1$ away from the pole. The energy there is at least
$$
                   c\,|\Delta|^2 L/b_0^2
$$
in the same kinetic units, by Cauchy–Schwarz on the cap and the coarea formula with lapse $u^2\asymp L$. The same bound holds with $L$ replaced by the corresponding segment length if that condition holds on a fixed positive fraction of sections. Thus an $O(1)$ magnetic budget rules out hiding a fixed fraction of the flux in a bounded-radius tube along a macroscopic segment. A linearly growing budget with a sufficiently small coefficient also rules it out. A disjoint defect holonomy, a modified core constitutive law, or spreading the field to ever larger radii can evade this estimate. It is an estimate in a specified metric, not coercivity of the ADM functional over all geometries.

## 4. Physical boundary of the result

The constraint data solve an Einstein–Maxwell problem with two flat spectators and the stated ideal defect source. They do not implement an arbitrary RR shift as a genuine gauge transformation at the core. The sheet charge test requires the independent assumptions in [the RR link test](rr-link.md). The link test in that model is stronger than merely drawing a path in the vector gauge group. Conversely the exact conical class of metrics cannot by itself prove the relative charge law. A microscopic core could require further degrees of freedom, a different stress tensor or a forbidden sector. The algebraic zero of an obstruction does not supply even a nonzero production amplitude.

The reflection sphere supports the usual local interpretation of a time-symmetric throat. Its singular pole precludes direct invocation of smooth global trapping or cosmic-censorship theorems. Existence of the relevant Lorentzian evolution through the core, survival through the open-string instability, and interpretation of the handle topology in one quantum-gravity Hilbert space remain independent problems. An observer probing distances much larger than the string scale still needs an available, sufficiently long-lived configuration. For related observability issues see [Sen §§5–7](https://arxiv.org/abs/2512.19068). This is an initial-data result. It neither assumes nor proves absolute stability.

For regularization of the metric and stress and the stability of the reflection sphere, see [the smooth cap construction](regularization.md).

# A finite energy window for the missing order-five particle

**Conditional electric test.** In the six-dimensional theta-on island, the shortest extra charge could pass the supersymmetric particle test only at a mass $M$ with $M^2=8/25$ in $\alpha'=1$ units. There is an open interval *above* its pair threshold where the only perturbative final states of total charge zero consist of massless particles.

Suppose that production of the proposed pair by a neutral source is invisible to every order in the coupling $g$, and the crossed elastic form factor grows at most polynomially in $1/g$ on a **finite** contour specified below. A unit elastic normalization then requires at least one unit of integrated discontinuity at arbitrarily small timelike transfers. A uniform soft estimate, even with an arbitrarily small positive power, excludes the particle under these assumptions. A positive spacelike density alone does not work. Section 5 gives an explicit evasion.

The result concerns an unsigned test. It does not require a nonzero helicity supertrace, a bound on the spin, or a fixed box supporting localized charged states. It requires assumptions on a source and analytic continuation that we have **not** established in quantum gravity. It gives no upper bound on the magnetic group.

## 1. The energy interval

Use [the common charge embedding and BPS bound](electric.md), based on [Baykara, Parra De Freitas and Tarazi, §§2–3](https://arxiv.org/pdf/2502.19468v2). Write $A=A_4$, $E=A^*+\mathbb Z\rho/5$ with $\rho=(2,-2,0,4,-4)$ in zero-sum coordinates, $\Gamma=E^*/5$ and $Q=(1,1,0,-1,-1)/5$. Distinguish lattice assertions from particle assertions. With these conventions,
$$
 \min_{\Gamma\setminus 0}|q|^2=4/25,\qquad
 \min_{E\setminus 0}|q|^2=2/5 .
$$
Indeed $E^*\subset A$ excludes roots and contains $5Q$. In $E$ the number $5|q|^2/2$ is integral by evenness of $A$, the norms of its fundamental weights and $\rho\in A$. Subtracting $(0,0,0,1,-1)$ from $\rho/5$ attains the minimum.

In the free fundamental-string spectrum the right ground bound is $m^2\ge 2|q|^2$ and the right excitation adds $4N_R$, $N_R$ a nonnegative integer, by the [untwisted right oscillator rule](characters.md). Consequently a neutral massive single string costs at least $2$. Every perturbative final state with a charged particle and zero total charge costs at least $2\sqrt{4/5}$, even with unrestricted multiplicity. A qualifying particle at $Q$ must have $m=M=\sqrt{8/25}$ by the stipulated extremality prescription. With $s_*=4M^2$ we get
$$
             s_*=\frac{32}{25},\qquad
             \frac{16/5}{s_*}=\frac52 .
$$
A neutral source with total invariant mass squared in $(s_*,5s_*/2)$ thus has a clean **perturbative** window. The conclusion allows all the neutral massless multiparticle channels.

The angular parametrization used below takes just the compact band
$$
   I=\left[2s_*,\frac{2s_*}{1-\sin(\pi/18)}\right]\subset(s_*,5s_*/2).
 \tag{1}
$$
The upper endpoint is strictly below $16/5$ since $\sin(\pi/18)<1/5$. A small variation of thresholds preserving these strict margins can be accommodated by rescaling. Only the free thresholds have been derived here.

## 2. What an inclusive calculation could test

The general use of a crossed matrix element and a positive spectral sum goes back to [Boyd, Grinstein and Lebed, §3](https://arxiv.org/pdf/hep-ph/9508242v2). Subthreshold cuts in this method need special care, as in [Gopal and Gubernari](https://arxiv.org/pdf/2412.04388v2) and [Simula and Vittorio](https://arxiv.org/pdf/2509.00412v3). Here we use a contour with a slit to zero and require control on just one physical band for production. We give the analytic argument explicitly.

Consider a source whose crossed form factor $F_g$ has $F_g(0)=1$. Require it to have a positive inclusive spectral measure on $I$ such that the proposed pair contributes at least
$$
                       c\int_I |F_g(s+i0)|^2\,ds
 \tag{2}
$$
to its integrated response, with $c>0$ independent of $g$. A power loss $g^b$ with fixed $b$ in (2) is harmless for all-orders estimates. For example, a conserved unit-charge current between equal-mass scalars has the elastic structure $(p+p')_\mu F_g((p-p')^2)$ with timelike square positive. In the pair channel the spatial components have squared sum $4k^2|F_g(s)|^2$ with $k=\sqrt{s/4-M^2}$. In six spacetime dimensions the two-body phase measure is $k^3d\Omega_4/(4(2\pi)^4\sqrt s)$ by the energy delta function. Their product gives a positive lower weight on (1). For spinning particles (2) is likewise sufficient if the normalized trace crosses to a contraction with uniformly bounded dual norm in the physical polarization sum. For instance the normalized trace of a matrix after unitary changes of basis has norm at most one in Hilbert–Schmidt units. The existence of the required crossed contraction in a given theory is an input.

Let $P(g)$ be the full integrated response, and $P_n(g)$ the exclusive contribution of known neutral massless states through some finite multiplicity, summed with their exact amplitudes. A sufficient saturation condition is
$$
  \text{for every }R>0\text{ there exists }n\text{ with }
                   P(g)-P_n(g)=O(g^R).
 \tag{3}
$$
Indeed positivity bounds (2) by this difference. One way (3) would follow is if at each fixed order the inclusive and finitely many exclusive responses admit asymptotic expansions through that order with equal coefficients after the exclusive sum. The threshold calculation explains why perturbative cuts on $I$ could saturate the answer in that way. It does not prove the expansions for the full theory. In particular a vanishing charged *index* cannot replace (3).

There is a second issue in applying this to gravity. A local gauge-dependent off-shell vertex is not automatically a source with a positive physical spectral measure. One must exhibit the same normalization, analyticity and production inequality for a physical probe or justify the background source prescription. The mathematics below only needs the resulting smallness of the band norm, and even gives a finite-power alternative.

## 3. A finite contour and a necessary soft contribution

Write
$$
       s(z)=\frac{4s_*z}{(1+z)^2},\qquad f_g(z)=F_g(s(z)).
$$
On $z=e^{i\theta}$ one has $s=s_*/\cos^2(\theta/2)$. Let $A_0$ be the two arcs $\pi/2\le|\theta|\le\pi/2+\pi/18$. These map to the two edges of $I$ with Jacobian bounded above and away from zero.

Use the positively oriented contour $C$ of the following star-shaped region. Around each real semiaxis, for angles of distance less than $\pi/36$ from it, stop at radius $1/2$. Elsewhere stop at radius one. Include the four radial joining segments. This avoids both $z=1$ and $z=-1$. Cut the interior along the positive real segment $0\le x\le1/2$. In particular we do not integrate up to the pair threshold on this slit. Define
$$
 \begin{aligned}
 D_g&=\left(\int_{A_0}|f_g|^2\,d\theta/(2\pi)\right)^{1/2},\\
 B_g&=\int_{C\setminus A_0}|f_g(z)|\, |dz|/(2\pi |z|),\\
 dV_g(x)&=\frac{|f_g(x+i0)-f_g(x-i0)|}{2\pi x}\,dx .
 \end{aligned}
$$
Assume real analyticity, holomorphy in the slit region, continuous normalization at the tip $f_g(0)=1$ for each $g$, and finite $V_g$ for each $g$. Take ordinary integrable boundary traces admitting Cauchy contour deformation, for example continuous one-sided limits on the smooth pieces with at worst integrable power singularities at finitely many boundary points. Poles or anomalous cuts away from the slit would need extra terms. A simple real pole on the slit away from the endpoints can be included by adding its absolute residue divided by its position to $V_g$ and using a small indentation.

**Estimate.** For every $N>0$,
$$
  1\ \le\ \frac{e^{17N}}{\sqrt{18}}D_g
       + e^{-N/5} B_g+\int_{(0,1/2]} e^{-Nx/24}\,dV_g(x).
 \tag{4}
$$

To prove this, with $d\mu=d\theta/(2\pi)$ take the holomorphic weight
$$
 h(z)=18\int_{A_0}\frac{e^{i\theta}+z}{e^{i\theta}-z}\,d\mu,\qquad
 W_N(z)=\exp(N(h(z)-1)).
$$
At zero $h=1$. Its real part is the normalized average of the Poisson kernel. On the unit circle its boundary value in real part is 18 on the two arcs and zero elsewhere almost everywhere. On a shortened circular piece or radial join, write $r=|z|\ge1/2$. For angles $\theta$ in the arcs one has $\cos(\theta-\arg z)\le\sin(\pi/12)<3/10$. The Poisson kernel is then at most
$$
            (1-r^2)/(1+r^2-3r/5)<4/5
$$
since the numerator decreases and the denominator increases there. Hence $|W_N|\le e^{-N/5}$ on the complement of the production arcs.

On the slit $h$ is real. Averaging
$$
     1-\frac{1-x^2}{1+x^2-2x\cos\theta}
      =\frac{2x(x-\cos\theta)}{1+x^2-2x\cos\theta}
$$
gives $1-h(x)\ge x/24$. Indeed the denominator is at most four, and the average of $-\cos\theta$ is $(1-\cos(\pi/18))/(\pi/18)>1/12$ by the first two nonzero terms of the alternating expansion. Integrate $W_N f_g\,dz/(2\pi i z)$ around the slit domain, removing a small circle about zero. The inner contribution has magnitude tending to one. The two banks of the slit combine into a difference. The arc contribution is bounded by Cauchy–Schwarz using $\mu(A_0)=1/18$. The weight is bounded by $e^{17N}$ even at the angular jumps in the sense of interior bounds, so small endpoint indentations cost nothing. This proves (4).

## 4. Consequences for a family of weakly coupled particles

Consider any sequence $g\downarrow0$ of proposed particles, with matched source as in §2. Assume
$$
 D_g=O(g^R)\text{ for every }R>0,\quad
 B_g=O(g^{-b}),\qquad V_g([\epsilon,1/2])=O_\epsilon(g^{-b_\epsilon})
 \tag{5}
$$
for every fixed $0<\epsilon<1/2$, with finite nonnegative exponents. Then
$$
              \liminf_{g\downarrow0} V_g((0,\epsilon))\ \ge\ 1 .
 \tag{6}
$$
Indeed set $N=L\log(1/g)$ for fixed $L>\max(5b,24b_\epsilon/\epsilon)$. The first two terms of (4) and the part of the integral above $\epsilon$ tend to zero. In transfer units, for ordinary cuts (6) says
$$
 \liminf_{g\downarrow0}\ \frac1\pi
 \int_0^{s(\epsilon)}
 \frac{|\operatorname{Im}F_g(t+i0)|}{t\sqrt{1-t/s_*}}\,dt\ \ge\ 1 ,
 \tag{7}
$$
since $dt/t=(1-x)dx/((1+x)x)$. In particular a uniform estimate $|\operatorname{Im}F_g(t+i0)|\le C t^\nu$ on a fixed small interval, with any $\nu>0$ and no poles there, rules out the sequence. This is a signed-amplitude problem even though the production test was positive. The absolute values in (7) do not assume a sign for the cut.

Two useful weaker versions are immediate.

* With that uniform soft estimate, if $B_g=O(g^{-b})$ and $V_g$ stays uniformly bounded elsewhere, it suffices to have $D_g=O(g^R)$ for **one** $R>85b$. Choose $5b<L<R/17$. If $B_g$ is bounded and the whole family of $V_g$ has bounded mass with uniformly vanishing mass at the tip, $D_g\to0$ alone suffices, by first fixing $N$ and then increasing it.
* Suppose (5) holds and $V_g((0,1/2])\le C$. Then for every fixed $a>0$,
  $$
       \liminf_{g\downarrow0} V_g((0,a/\log(1/g)))\ge1 .
  $$
  The remaining weighted integral is at most $Ce^{-La/24}$ and $L$ can be arbitrarily large. If instead $D_g\le C e^{-d/g^\alpha}$ with $d,\alpha>0$, choose $N=d/(34g^\alpha)$. With bounded total variation this forces at least $1-Ce^{-da/816}$ in $(0,ag^\alpha)$ in the same lower-limit sense.

All estimates use one finite contour. An unspecified growth bound at arbitrarily high energies has not been invoked.

## 5. A spacelike test and a control

A stronger size consequence works even with substantial cancellations on the soft cut. In addition to (5), allow the *total* $V_g$ to grow polynomially in $1/g$. Then at every fixed $0<y\le1/32$,
$$
                 F_g\left(-\frac{4s_*y}{(1-y)^2}\right)
                   =O_y(g^R)\quad\text{for every }R>0 .
 \tag{8}
$$
Indeed $h(-y)-1\ge y/12$. Divide the formula for $h(-y)-1$ by $2y$ and bound its average below by
$$
              \frac{1/12}{1+y^2}-\frac{y}{(1-y)^2}>\frac1{24}.
$$
Cauchy's formula at $-y$ gives
$$
 |f_g(-y)|\le e^{-Ny/12}
   \left[2e^{17N}D_g/\sqrt{18}+2e^{-N/5}B_g+V_g((0,1/2])\right] .
 \tag{9}
$$
The contour ratio $|z/(z+y)|$ is at most two and on the slit it is at most one. There is no pole at the origin in this integral. Taking $N=L\log(1/g)$ with arbitrarily large fixed $L$ proves (8).

Suppose additionally that $F_g(-|k|^2)$ is the Fourier transform of a rotationally invariant probability measure on the four transverse directions, with second moment $R_g^2$. Then $1-F_g(-|k|^2)\le |k|^2R_g^2/8$ by $1-\cos v\le v^2/2$. Equation (8) requires $R_g^2\to\infty$. For **bounded** total $V_g$ we can take $y=a/\log(1/g)$ in (9), let $g\to0$ first and then $L\to\infty$, obtaining $f_g(-y)\to0$ for each $a>0$. Thus
$$
                  R_g^2/\log(1/g)\longrightarrow\infty .
$$
For exponentially small $D_g$ as in §4 and bounded variation, the same argument with $y=ag^\alpha$ and large fixed $a$ gives $R_g^2\ge c g^{-\alpha}$ for some $c>0$. For background on why positive transverse measures are an extra matching condition see [the light-front test](lightfront.md#4-what-positivity-would-imply). No positivity of a generic charge density has been assumed in (4)–(9).

**Control.** Let $p$ be a smooth nonnegative probability density supported on $[1,2]$, put $\delta=e^{-1/g}$ and set
$$
 F_g(t)=\int_1^2\frac{\delta u}{\delta u-t}p(u)\,du .
 \tag{10}
$$
This has $F_g(0)=1$, is $O(\delta)$ on every compact set bounded away from zero for sufficiently small $g$, and has a cut in $[\delta,2\delta]$. Its imaginary part on the upper edge is $\pi(t/\delta)p(t/\delta)$, so (7) tends to equality. The spacelike transform is a convex mixture of positive Gaussian transforms,
$$
 \frac{\delta u}{\delta u+|k|^2}
       =\int_0^\infty e^{-v}\exp(-v|k|^2/(\delta u))\,dv.
$$
Its transverse second moment is $8\delta^{-1}\int p(u)\,du/u$. Thus even positivity, a unit charge and analyticity across zero at each coupling allow a species to disappear from the fixed pair band. Formula (10) is an analytic control, with no claim of a corresponding spectrum or unitary scattering theory.

For a physical exclusion one promising target is the neutral massless contribution to the crossed discontinuity near zero. A bound at each fixed coupling is insufficient unless its scale or integrated size can be controlled uniformly. Even an exclusion at $Q$ would require [magnetic invisibility at the same charge](symmetry.md#2-no-bounded-denominator-hypothesis) and the other W17 premises. The [checks](checks/window.py) cover the lattice minima, band, contour constants and a cut integral for the control.

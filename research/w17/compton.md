# An on-shell test for a hidden half-BPS particle

**Conditional obstruction, six dimensions.** The [pair threshold gap at order five](window.md#1-the-energy-interval) allows a crossing argument with only *on-shell* external particles. Two incoming dilatons suffice in the soft model below. One angular measurement eliminates both a scalar contact and an arbitrary scalar pole coefficient, retaining the spin-two coupling.

In particular, suppose the perturbative channels saturate production to all orders in a fixed band. Under the analyticity and growth assumptions below, the soft normalization must be reproduced by low-energy discontinuities. If the neutral-channel cut is uniformly integrable at zero, **any fixed finite angular expansion of the crossed absorptive part, with uniformly bounded integrated coefficients, fails this test**. The expansion can include coefficients concentrating at arbitrarily small energies. There is no requirement of a common gap to excited states.

The conclusion is a necessary condition for a particular proposed electric state. We have no derivation of uniform cut bounds for a general nonperturbative species. The test does not exclude a tower of increasing spin or establish magnetic invisibility.

## 1. A family of physical crossings

Take the same mass $M$, charge $Q$ and $s_*=4M^2$ as in the [window calculation](window.md). Use signature $(+,-,\ldots,-)$ and denote the proposed particle by $X$. In the production amplitude for $\phi\phi\to X\bar X$ let the incoming momenta be $k_1,k_2$ and the outgoing ones $p_1,p_2$. Put
$$
 s=(k_1+k_2)^2,\qquad T=(k_1-p_1)^2-M^2,\qquad U=(k_2-p_1)^2-M^2 .
$$
Both initial particles are the same massless scalar. For $b\in J=[2/3,8/9]$ impose
$$
            T+U=-s,\qquad TU=\frac{M^2s}{b}.
 \tag{1}
$$
The symmetric amplitude needs only the unordered roots. A square-root change of labels in a regular symmetric amplitude creates no branch singularity.

* In production let $z_P$ be the cosine of the scattering angle. With $\tau=s/s_*$,
  $$
               z_P^2=\frac{\tau-1/b}{\tau-1}.
  $$
  Use the compact band $2/(1+\sin(\pi/18))\le\tau\le2/(1-\sin(\pi/18))$. It is strictly inside $(3/2,5/2)$. The positive $z_P$ stays in a compact subinterval of $(0,1)$ and $db/dz_P$ is bounded above and away from zero. The full band is below the first perturbative charged pair and the first massive neutral single string.
* For $s<0$ choose $T=M^2r>0$. Equation (1) gives
  $$
       s=-M^2\frac{br^2}{1+br},\qquad
       U=-M^2\frac{r}{1+br},\qquad
       z_C=1+\frac{2(M^2+T)s}{T^2}
           =1-\frac{2b(1+r)}{1+br}.
   \tag{2}
  $$
  These are physical elastic kinematics for $\phi X\to\phi X$ at energy squared $M^2+T$, with $s$ now the momentum transfer. The cosine $z_C$ tends uniformly to $1-2b$ as $r\to0$. Positive $r$ corresponds bijectively to the negative $s$ axis. The upper lip in $s$ corresponds to the lower lip in $T$.
* For $0<s<s_*$ the two roots are conjugate and nonreal. This part of the neutral cut uses analytic continuation below the $X\bar X$ threshold. No physical two-body probability bound there is presumed.

A single-variable amplitude on (1) is a restriction of the full amplitude. Complex singularities on this restriction must be checked in any application.

## 2. Spin and the soft coefficient

Write $A_g(s,b)$ for the invariant amplitude divided by $\kappa_g^2 M^2/4$, where the linear graviton coupling is $\kappa_g/2$. Choose its overall sign to give positive gravitational exchange below. We use an unpolarized *amplitude* in the elastic channel, taking the normalized trace after transporting the external spin spaces. This differs from a spin sum of probabilities.

Here is one realization for external bosons transforming as ordinary massive tensors. In elastic notation let $q=-p_2$, $p=p_1$. Identify the transverse spaces by the Lorentz transformation
$$
    R_p R_{p+q},\qquad R_a v=v-\frac{2a(a\cdot v)}{a^2}.
$$
It sends $q$ to $p$, is the identity at $p=q$ and is regular near zero transfer. Here $(p+q)^2=4M^2-s$. For real production it is still real and maps the negative-definite space perpendicular to $p_2$ isometrically to that perpendicular to $p_1$. It therefore acts by isometry on transverse tensors with their induced Euclidean norm, including irreducible tensor projections. In a covariant tensor realization with ordinary bosonic crossing, contracting with this map divided by the spin dimension $d$ costs $1/\sqrt d$ in Hilbert–Schmidt norm. Squaring the contraction is bounded by the physical polarization sum independently of $d$. The interchange of the scalars does not change this map. We require a matched contraction if a different spin convention is used. The test can use a boson of a proposed supermultiplet.

**Pointwise soft input.** At each fixed $g$, on approach to the tip, use
$$
                 A_g(0,b)=b^{-1}+\alpha_g+\beta_g b .
 \tag{3}
$$
There is no uniformity in $g$ here. The following Born calculation explains precisely what is assumed. For a canonically normalized scalar pair, write
$$
 S_{ab}=k_{1a}k_{2b}+k_{2a}k_{1b}-\eta_{ab}s/2,\qquad
 H_{ab}=p_{1a}p_{2b}+p_{2a}p_{1b}-\eta_{ab}s/2 .
$$
The de Donder contraction is
$$
    S:H-\frac{\operatorname{tr}S\operatorname{tr}H}{D-2}
      =\tfrac12(T^2+U^2-s^2)=-TU.
$$
One graviton exchange thus gives $TU/(s M^2)=1/b$ in the chosen units. A regular contact term tends to a constant. Equal simple scalar pole residues multiply $1/T+1/U=-b/M^2$. For example a mass term $-M^2e^{a\phi}\bar X X$ gives the scalar part $4a^2(b-1)/\kappa_g^2$. The angular test will not need $a$ or even this relation between the two coefficients.

The same leading terms result if the traced graviton vertex has the universal momentum coupling with terms vanishing at soft momentum, the massive poles have equal regular residues at $s=0$, and the pole-subtracted scalar remainder tends to a constant. For analytic residues one first sets the pole variable to zero, absorbing regular differences in the remainder. For background on the perturbative graviton coupling see [Sen, §§2–3](https://arxiv.org/pdf/1703.00024v3). That work does not establish (3) for a hypothetical nonperturbative particle. We require (3) as an angular limit also in the small-circle Cauchy integral, including control of any additional soft cuts at each fixed coupling.

## 3. Assumptions for the contour argument

Let $s(z)=4s_* z/(1+z)^2$. Use [the finite contour](window.md#3-a-finite-contour-and-a-necessary-soft-contribution) with radius $1/2$ in angular sectors of half-angle $\pi/36$ around each real semiaxis and radius one elsewhere. This time cut its interior on **both** segments between zero and $\pm1/2$. Let $\mathcal A$ consist of the two arcs $||\theta|-\pi/2|\le\pi/18$ on the unit circle. They have relative measure $1/9$ and map to the production band in §1. Write $f_g(z,b)=A_g(s(z),b)$.

Here are the assumptions needed, all along the same sequence $g\downarrow0$.

1. Use (3), real analyticity, holomorphy on the cut region and integrable contour traces admitting Cauchy deformation as in [the first test](window.md). Assume integrability in $b$ for the operations below. A missing pole or cut in this domain would give a further term.
2. The $L^2(d\theta\,db)$ norm of $f_g$ on $\mathcal A\times J$ is $O(g^R)$ for every $R>0$. This follows if the inclusive probability for the two incoming scalars over the band, minus the known perturbative-channel probability with exact amplitudes, obeys [the all-orders saturation condition](window.md#2-what-an-inclusive-calculation-could-test). Use the angular Jacobian in §1, the contraction bound in §2, positivity and the strictly positive two-body phase weight. It suffices that dividing by $\kappa_g^2$ costs at most a fixed power of $1/g$. With massless gravity the forward elastic cross section may itself diverge. Saturation should then be imposed on a positive restriction, for example the direct sum of the massive channels and the massless channels outside a forward angular cut, before taking any difference. The angular restriction must retain the production band used here.
3. On the remainder of the contour require an $L^1(|dz/z|\,db)$ bound polynomial in $1/g$. On the two slits require the absolute discontinuities to be integrable against $|dx/x|\,db$ at each fixed $g$ and polynomially bounded on every fixed compact part away from zero including the outer ends. Here $x$ is the real $z$ coordinate.

For a sequence satisfying just these assumptions define $h(z)$ as in the first test with factor 9 and arcs $\mathcal A$, that is,
$$
         h(z)=9\int_{\mathcal A}
             \frac{e^{i\theta}+z}{e^{i\theta}-z}\,\frac{d\theta}{2\pi}.
$$
This is an even function. On $[-1/2,1/2]$ one has
$$
               1-h(x)\ge x^2,\qquad
               1-h(x)=d_0 x^2+O(x^4),\quad d_0>0 .
 \tag{4}
$$
Indeed averaging the Poisson kernels at opposite points gives $(1-x^4)/((1+x^2)^2-4x^2\cos^2\theta)$. Its deficit from one is at least $x^2$ there since $|\cos\theta|<1/5$. The outer estimates in the first test apply unchanged except for a factor $e^{8N}$ on the arcs in place of $e^{17N}$.

## 4. The finite angular obstruction

Use the following extra low-energy bounds.

* On the positive slit the neutral discontinuity is uniformly integrable at the tip in $dx\,db/x$. Thus its integrated absolute value on $(0,\epsilon)\times J$ tends to zero uniformly as $\epsilon\to0$.
* On the negative slit consider the physical imaginary part $P_g(r,z_C)$ of the normalized traced Compton amplitude at $T=M^2r$. On some fixed small $0<r<r_0$ suppose
  $$
           P_g(r,z_C)=\sum_{j=0}^L a_{j,g}(r) z_C^j+E_g(r,b),\qquad
           \int_0^{r_0}|a_{j,g}(r)|\,\frac{dr}{r}\le K_j
   \tag{5}
  $$
  with fixed $L,K_j$. Require uniform integrability of $E_g$ at zero with measure $dr\,db/r$. The polynomial only needs to describe the angles (2). The estimate permits an infinite angular expansion in the regular remainder.

**Claim.** These two bounds are incompatible with §3. This also works with signed coefficient measures of bounded variation replacing $a_{j,g}(r)\,dr/r$ in the integrated discontinuity, provided the cut integral includes their atoms with the same Jacobian. The finite angular assumption concerns the absorptive part of the **traced** amplitude. A statement about spins of particles in a Lagrangian is not by itself (5).

**Proof.** Take $n>\max(1,L)$. On $J=[l,u]$ take the weight
$$
 w_n(b)=c_n\frac{d^n}{db^n}[(b-l)^n(u-b)^n],\qquad
             \int_J w_n(b)\,\frac{db}{b}=1 .
$$
The normalization exists by integrating by parts $n$ times, giving the positive integral of $n!(b-l)^n(u-b)^n/b^{n+1}$ before multiplication by $c_n$. All polynomials of degree less than $n$ integrate to zero against $w_n\,db$. Thus the angular integral of (3) equals one.

For each $b$ apply the slit Cauchy identity to
$$
              W(z,b)f_g(z,b),\qquad W(z,b)=e^{N_g(h(z)-1)/b^2},
$$
at the tip. Integrate with $w_n(b)db$ **after** applying the weight. Choose $N_g/\log(1/g)\to\infty$ sufficiently slowly that the band norm times $\exp(18N_g)$ still tends to zero. This is possible by assumption 2, as $8/b^2\le18$. The complementary contour and fixed parts of the cuts tend to zero by the polynomial bounds and (4). The low positive slit and the $E_g$ term tend to zero by uniform integrability. The negative-slit Jacobian used here is bounded as calculated below.

Write $-x(r,b)$ for the negative $z$ in (2), with $x>0$. Then
$$
 \frac{x}{(1-x)^2}=\frac{br^2}{16(1+br)},\qquad
         \frac{dx}{x}=J_0(r,b)\frac{dr}{r},\qquad
 J_0=\frac{1-x}{1+x}\frac{2+br}{1+br}.
$$
The top bank in $s$ has imaginary part $-P_g$. Integrating on the negative slit from $-1/2$ to zero with $dz/z$ therefore gives the physical $P_g$ with **positive** sign in the integral from small to large $r$. The necessary identity becomes
$$
  1=\frac1\pi\int_J w_n(b)\int_0^{r_0}
      W(-x(r,b),b)\,J_0(r,b)
      \sum_{j=0}^L a_{j,g}(r)\,z_C(r,b)^j
                    \frac{dr}{r}\,db+o(1).
 \tag{6}
$$
It remains to prevent energy localization of the coefficients from destroying the angular cancellation. This is the reason for the factor $1/b^2$ in the exponent. Uniformly on $J$,
$$
 \frac{1-h(x(r,b))}{b^2}=\frac{d_0}{256}r^4(1+O(r)),\quad
        J_0=2+O(r),\quad z_C=1-2b+O(r) .
$$
With $c=d_0/256$, decrease $r_0$ if necessary. For each fixed $j$ the difference
$$
 W(-x,b)\,J_0 z_C^j - 2 e^{-cN_g r^4}(1-2b)^j
$$
is bounded by $C_jr(1+N_g r^4)e^{-cN_g r^4/2}$ by the mean value theorem. Its supremum is $O_j(N_g^{-1/4})$. The second expression integrates to zero in $b$. The bounds $K_j$ therefore send the right hand side of (6) to zero, a contradiction.

## 5. Allowing growing strengths and testing the obstruction

If the production norm is $O(e^{-d/g^\alpha})$ for some $d,\alpha>0$, one can even allow $K_j=O(g^{-B})$ for any fixed $B$. Choose $N_g=d/(36g^\alpha)$ and an integer $m$ with $\alpha m>4B$. In the last estimate expand the angular factor through order $m-1$ in $r$, holding $v=N_g r^4$ fixed. Every coefficient is $e^{-cv}$ times a polynomial in $v$ and $b$. Indeed $x$ has a convergent expansion in $br^2/(16(1+br))$ starting with its first power, and $1-h$ starts with degree two. Division by $b^2r^4$ leaves polynomials in $b$ in the Taylor coefficients. The same polynomial property holds for $J_0$ and $z_C$. Derivatives through order $m$ in $r$ at fixed $v$ are bounded by $C_{j,m}(1+v)^m e^{-cv/2}$ on the smaller uniform interval. Taylor's remainder is thus uniformly $O(N_g^{-m/4})$. Choose $n$ larger than all the finitely many polynomial degrees in $b$. This kills the retained terms in (6) and the stated growth cannot compensate the remainder.

Two controls explain the scope.

1. If the low-energy remainder on either cut has an absolute bound $K r^\eta$ with $\eta>0$ in its own small variable and uniform constants, it is harmless. If the constants diverge, pointwise softness alone does not give this conclusion.
2. An angular shape $2/(1-z_C)$ tends to $1/b$ on the interval. Unlike any fixed polynomial it survives every one of the normalized tests. In (6), replacing the polynomial sum by this shape times a positive measure of mass $\pi/2$ in $dr/r$ supported at $r_g=o(N_g^{-1/4})$ reproduces one in the limit. This tests the integral step only. It does not provide a crossing-symmetric unitary amplitude.

An actual counterexample still needs the sLWGC premise and invisibility to every physical magnetic reading at this site. The new obstruction concerns the electric side only. The [checks](checks/compton.py) verify the two physical angular maps, an explicit six-dimensional graviton contraction, the polynomial cancellations and the concentrating-measure limit. They cannot decide the unitarity saturation or infrared assumptions.

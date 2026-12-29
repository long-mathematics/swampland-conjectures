# ADM mass of a confined pair on a conformally flat slice

**29 December 2026.** Couple the [abelian Higgs model with mixed photons](higgs-flux.md) minimally to four-dimensional Einstein gravity. Put two puncture ends at Euclidean separation $L$, and fix opposite nonzero broken magnetic flux. In the class specified below the infimum of the mass measured at the outer end obeys
$$
 \boxed{\displaystyle
  M_L=\frac{2\pi V_*^2 L}{\log L-\log\log L+O(1)},\qquad
  V_*=\frac{\sinh(\kappa v)}{\kappa},\qquad \kappa^2=2\pi G_N .}         \tag{1}
$$
Here $v>0$ is the total Higgs norm at outer infinity, the gradient term has coefficient one, and $G_N>0$ denotes Newton's constant. Lengths are in fixed units. We prove the lower bound in this note. The [construction with two separate horizons](higgs-horizons.md) gives the upper bound. It even has zero extrinsic curvature, vanishing scalar velocities and zero scalar potential everywhere.

The factor $V_*$ tends to $v$ at weak gravity. The lower bound applies without a uniform upper bound on the conformal factor. In particular it addresses the possibility that broken magnetic flux might cost very little in a region of large conformal factor. Separation in (1) is in the asymptotically normalized conformal coordinates. An assertion at the same precision for distance in the physical metric would require another argument.

## 1. Constraint and mass

On $\mathbb R^3$ punctured at $o_1,o_2$ consider smooth maximal initial data (trace of extrinsic curvature zero) with spatial metric $\gamma=\psi^4\delta$, $\psi>0$. At infinity suppose
$$
       \psi=1+\frac{G_N M}{2|x|}+o(|x|^{-1})
$$
and at each puncture $\psi=a_i/r_i+b_i+o(1)$, $r_i=|x-o_i|$, $a_i>0$, all with corresponding first derivative decay. We use the ADM convention in which $M$ is the outer mass. For comparison see [Sormani–Stavrov Allen, (1.1)–(1.6)](https://arxiv.org/pdf/1707.03008v2#page=1) for the harmonic-product Einstein–Maxwell data. Here the matter includes charged Higgs fields and the conformal factor satisfies a different equation.

Use $h=(h_1,\ldots,h_N)$ with charges a basis and their negative sum, $u=|h|$, $u\to v$ at outer infinity, and the nonnegative moment map potential $V$ of [the flat estimate](higgs-energy.md#1-model-and-magnetic-data). The prescribed external vacuum may be fixed up to gauge. For the flux vector $Z=(B,D)$ of spatial two-forms and positive coupling $G$ use Euclidean norms to put
$$
            H=\sum_i |D_A h_i|^2,\qquad K=\tfrac12 G(Z,Z).
$$
In particular $K\ge c\sum_{a<N}|F_a|^2$ where $F_a=2\pi B_a$ is a broken curvature. Magnetic periods of $B$ on outward spheres of the punctures are fixed opposite vectors. For at least one broken direction $a$ the period is a nonzero integer. Allow the electric components subject to Gauss, with fixed opposite limiting end fluxes if desired. The comparison below works for any fixed full end charges $p,-p$ in the integral lattice with these magnetic components. There are no other singular sources. The inner vacuum for the comparison is $h=0$, a zero of $V$. One may fix $a_1=a_2=a>0$ arbitrarily for (1), or allow the pole strengths to vary.

The scalar curvature is $-8\psi^{-5}\Delta\psi$. The physical energy density contains $\psi^{-4}H+\psi^{-8}K+V$ and the nonnegative scalar velocity term. Thus the Hamiltonian constraint gives
$$
                -\Delta\psi \ \ge\
             \kappa^2(\psi H+\psi^{-3}K+\psi^5 V).                    \tag{2}
$$
The squared extrinsic curvature on a maximal slice contributes with positive sign. All other constraints may be kept since we only enlarge the class for the lower bound. The argument also permits any additional nonnegative density that preserves the broken bundle periods and the displayed lower bounds on its listed terms.

Let $t=\log\psi$. The maximum principle gives $\psi\ge1$, and
$$
  -\Delta t\ge|\nabla t|^2+\kappa^2(H+\psi^{-4}K+\psi^4 V),
  \qquad \int_{\mathbb R^3}(-\Delta t)=\kappa^2 M .                   \tag{3}
$$
The logarithmic punctures have zero point mass, by the boundary flux on small spheres. All terms on the right are therefore integrable. On a sphere about either puncture write $\bar t_r$ for its area mean. Integrating the flux of (3) from $r$ to infinity yields
$$
                  0\le \bar t_r\le \kappa^2 M/(4\pi r).               \tag{4}
$$
One may integrate across the radius of the other puncture by continuity of the logarithmic mean.

## 2. A test of the constraint adapted to the Higgs field

For $0\le u\le v$ set
$$
 C_v=\cosh(\kappa v),\qquad
 A(u)= C_v/\cosh(\kappa u),\qquad
 z(u)= C_v\tanh(\kappa u)/\kappa .
$$
For $u\ge v$ continue $A$ by one and $z$ by $V_*$. They are Lipschitz, $A\ge1$, and on $(0,v)$
$$
     A^2-(A'/\kappa)^2=(z')^2,\qquad z(0)=0,\qquad z(v)=V_* .        \tag{5}
$$
Integrating $A^2(-\Delta t)$ by parts in (3) and completing a square gives
$$
 M\ \ge\ \int \mathcal D,\quad
 \mathcal D=A^2(H+\psi^{-4}K+\psi^4 V)
         -\kappa^{-2}|\nabla A|^2
         +\kappa^{-2}|A\nabla t-\nabla A|^2 .                         \tag{6}
$$
Indeed the boundary term at infinity is $\kappa^2 M$ since $A\to1$. At the punctures it vanishes since $A$ is bounded. The cross term is integrable by (3) and $|\nabla u|^2\le H$. Formula (5) makes $\mathcal D$ nonnegative. The square in (6) suggests matching $\psi$ to $A(u)$ throughout the long tail. This explains why using only (3) with the flat Higgs deficit would lose part of the cost.

Put $w_\epsilon(z)=\sqrt{z^2+\epsilon^2}-\epsilon$ and use the deficit
$$
 f=w_\epsilon(V_*)-w_\epsilon(z(u)),\qquad
 e=\mathcal D-|\nabla f|^2,\qquad
 \mathcal R=\int e,\quad \mathcal M=\int\psi^{-4}K .
$$
On $u>0$ write $n=h/u$. Uniformly for $0<\epsilon\le1$,
$$
 e\ \ge\ \psi^{-4}K+\psi^4 V+
 u^2 |D_A n|^2+
 c\frac{\epsilon^2}{u^2+\epsilon^2}|\nabla u|^2
 +\kappa^{-2}|A\nabla t-\nabla A|^2 .                               \tag{7}
$$
For $u<v$ this uses (5), $z'\ge1/C_v$ and $z(u)\le C_v u$. Above $v$ both scalar test functions are constant. Level sets are handled by the almost everywhere chain rule and the angular term is taken as zero at zero. In particular $\mathcal M\le\mathcal R$.

## 3. Concentrated flux and conformal distortion

Let $\ell=\log L$ and take spheres $S_r$ about either puncture with $2\le r\le L/2$. Use Euclidean surface measure and write
$$
 e_r=\int_{S_r} e,\qquad k_r=\int_{S_r}\psi^{-4}K,\qquad
 E_r=\int_{S_r}|\nabla_{\tan} t|^2.
$$
For the fixed broken index $a$ with nonzero flux let
$$
 s=C_0(\epsilon+ e_r/\epsilon),\qquad P_r=\{u\le 2s\}\cap S_r .
$$
For a sufficiently large fixed $C_0$,
$$
                 \int_{P_r}|F_a|\ge\pi,\qquad
                 \int_{P_r}\psi^4\ge c/k_r.                          \tag{8}
$$
In detail, use the [two cutoffs and doublet current](higgs-energy.md#3-detecting-low-values-on-a-sphere) $\chi(u),\xi(|n_a|),j$ in the ranges $[s,2s]$ and $[1/(4\sqrt N),1/(2\sqrt N)]$. The Stokes estimate of $\int\chi\xi F_a$ is $C(e_r/s^2+e_r/(\epsilon s))$ by the angular and radial terms in (7). Where $u\ge 2s$ but $\xi<1$, comparison of the moment map lengths gives $V\ge c s^4$. Hence the integral of $\psi^4$ on that part is at most $C e_r/s^4$. Its unsigned $F_a$ integral is at most $C\sqrt{k_r e_r}/s^2$ by Cauchy–Schwarz. Since $k_r\le e_r$, the nonzero period gives the first bound of (8). A second weighted Cauchy–Schwarz gives the other. The opposite weights on curvature and potential in (3) are important.

We need Euclidean area for the Newtonian argument. Write $S=4\pi r^2$, $P=|P_r|$. Then
$$
 \log(1+L/\sqrt P)
 \ \le\ \log(1+C L\sqrt{k_r})
          +C(1+\bar t_r+\ell E_r+k_r/\ell).                         \tag{9}
$$
Here is an elementary exponential estimate on the sphere to verify the constants that depend on $\ell$. On the unit sphere with probability measure,
$$
                \|t-\bar t\|_p\le C\sqrt p\,\|\nabla t\|_2
                          \quad (p\ge2).
$$
Indeed integrate $t(x)-t(y)$ along minimizing geodesics and average in polar coordinates around $x$. The resulting bound is an integral of $|\nabla t|$ against a kernel bounded by $C/\operatorname{dist}(x,y)$, since $\int_\theta^\pi\sin s\,ds/\sin\theta=\cot(\theta/2)$. The row and column $L^q$ norms of this kernel are $O(\sqrt p)$ for $q=2p/(p+2)$ by direct integration. Hölder gives the $L^2$ to $L^p$ estimate. Explicitly for kernel $K_0$ and input $g\ge0$ factor $K_0g$ as
$$
 (K_0^q g^2)^{1/p}(K_0^q)^{1/2}(g^2)^{1/2-1/p},
$$
apply Hölder and integrate the $p$-th power. By the exponential series and $m!\ge(m/e)^m$, the area mean of $\exp((t-\bar t_r)^2/(C E_r))$ is at most two for a sufficiently large absolute $C$. This is scale invariant in two dimensions. Constant functions need no estimate. Completing a square and applying Hölder with exponent $\ell$ gives
$$
            \int_{P_r}\psi^4
            \le P^{1-1/\ell} S^{1/\ell}
                    \exp(4\bar t_r+C\ell E_r+C/\ell).
$$
Combine with (8), use $\log S\le2\ell+C$ and divide by $1-1/\ell$. The excess multiple of $\log k_r$ in the upper bound for $\log(1/P)$ is bounded above by $C k_r/\ell$. This proves (9).

## 4. Capacity and the logarithmic correction

Use the measure $\nu$ given by uniform probability area on $P_r$ times $dr$ on both radius intervals. Its mass is $L-4$. We can assume $M\le C_*L/\ell$ with fixed $C_*>2\pi V_*^2$, as larger mass already satisfies the desired lower bound. The error terms of (9) integrate to at most $C L$ by (3), (4), $\int k_r\,dr\le\mathcal M\le M$ and $\int E_r\,dr\le\kappa^2 M$, summing both intervals. In particular even the factor $\ell$ multiplying the transverse distortion is affordable.

The Newtonian energy obeys
$$
 I(\nu)=\iint\frac{d\nu(x)d\nu(y)}{4\pi|x-y|}
       \le\frac L{2\pi}\left[\log(1+C L\sqrt{\mathcal M/L})+C\right].
                                                                         \tag{10}
$$
For a fixed shell, integrate the smaller of $C/\sqrt P$ and $1/|r-r'|$ over the radii $r'$ on the same side. The first bound follows by integrating the cap area estimate $\min(1,C b^2/P)$ against $db/b^2$. The result is at most $2\log(1+C L/\sqrt P)+C$. Use (9) and concavity, padding the intervals to total length $L$. The cross terms are bounded by integrating $1/(L-r-r')$, as in [the flat capacity calculation](higgs-energy.md#4-capacity-of-the-low-sets).

The bounded deficit $f$ tends to zero at infinity and belongs to the homogeneous Dirichlet space by positive truncation and cutoffs at the two points. Cutting at a puncture on scale $\delta$ costs $O(\delta)$ in squared cutoff-gradient norm. On the measure,
$$
 \int f\,d\nu \ge V_* L-C(1+\epsilon L+\mathcal R/\epsilon),
$$
since $z(u)\le C_v u$ and $u\le 2s$ there. Completing a square against the Newtonian potential gives
$$
 M\ \ge\ \mathcal R+\int|\nabla f|^2
          \ \ge\ \mathcal R+2\lambda\int f\,d\nu-\lambda^2 I(\nu).
$$
Take $d_L=\ell-\log\ell$, $\lambda=2\pi V_*/d_L$, $\epsilon=C_1/\ell$ for a large fixed $C_1$. Absorb the loss proportional to $\lambda\mathcal R/\epsilon$ into $\mathcal R/2$. With $x=\ell\sqrt{\mathcal M/L}$ this yields
$$
 M-\frac{2\pi V_*^2 L}{d_L}\ \ge\
 \frac L{\ell^2}
 \left[\frac{\ell^2\mathcal R}{2L}
   -\frac{2\pi V_*^2\ell^2}{d_L^2}\log(\ell/L+C x)-C'\right].           \tag{11}
$$
The positive term is at least $x^2/2$. The bracket is bounded below and tends to infinity along any sequence with $L\to\infty$ and $x\to0$ or $x\to\infty$. This proves the lower bound in (1). Moreover all data within $O(L/\ell^2)$ of the upper comparison satisfy
$$
  c L/\ell^2\le\mathcal M\le\mathcal R\le C L/\ell^2,\qquad
  \int|\nabla\log(\psi/A(u))|^2\le C L/\ell^2 .                       \tag{12}
$$
This last condition follows from the square in (7). It constrains the gravitational field and scalar magnitude together even when the other fields have no prescribed profile.

These estimates concern the initial-value constraint with the two ends retained. They do not minimize over topology change, alternative asymptotic sectors or time evolution. A proof of confinement for the quantum theory would have to address those possibilities. The [checks](checks/higgs_mass.py) verify the constraint weights, scalar test, exponential estimate exponents and capacity scaling. The matching trial and horizon analysis are [separate](higgs-horizons.md).

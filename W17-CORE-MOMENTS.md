# W17 · Which core deformations reverse the conversion force?

26 December 2026 · [Pair energy](W17-CONVERSION.md) · [Source interaction](W17-COMPENSATOR.md) · [Checks](check_w17_conversion.py)

## 1. The missing response can be expressed using second moments

A wrapped fivebrane in the smooth approximation has four tangential normal coordinates on the wall, two external $z$ and two internal $w$. A fixed-plane defect can distinguish these pairs. Having the same charge, tension and point limit does not fix the first change of interaction energy. We give a criterion that keeps the anisotropy.

Use the product constraints of [the backreaction calculation](W17-BACKREACTION.md), with two opposite *parallel*, positive-tension unit sources at the distinct wall columns. Allow each source to become a positive probability measure in a small neighbourhood of its own centre. Its stress and magnetic charge retain the same matched ratio. In particular these are form-factor tests in a specified model, without an assumption of fractional physical branes. Write $h=H-s$ for inward depth, and use local coordinates $z,w$ relative to each centre. Define

$$
 Z_\pm=\tfrac12\mathbb E_\pm |z|^2,\qquad
 W_\pm=\tfrac12\mathbb E_\pm |w|^2,\qquad
 N_\pm=\mathbb E_\pm h^2 .
$$

Assume the tangential first moments vanish, the second moments are $O(\epsilon^2)$, and the third absolute moments are $o(\epsilon^2)$. The support balls are disjoint. Rotational symmetry in the two planes suffices for the first-moment assumption. The columns are fixed by the order-three internal rotation. In the notation of [the conversion theorem](W17-CONVERSION.md) put

$$
 \alpha=-\Delta_z G(P_+,P_-)>0,\qquad
 \mathcal L=\Delta_XG(P_+,P_-)>0,\qquad
 K=\frac{bm^3}{1+bgm^2}>0 .
$$

The tangential derivatives act in the first argument. The coefficients are the same in the second by reflection.

**Moment criterion.** The change in the nonlinear product energy is

$$
 E-2m=K\sum_{\pm}
   \left[\mathcal L N_\pm+\alpha Z_\pm-(\alpha+\mathcal L)W_\pm\right]
   +o(\epsilon^2). \tag{1}
$$

The first term is positive for inward migration, the second is positive for pure external spread, and the last is negative for internal spread. The BPST moments are $Z=W=\rho^2/2$, $N=0$. They reproduce the strictly negative coefficient in the main note.

**Proof.** For $G$ evaluated between the two centres each first gradient vanishes by the symmetries and Neumann data. Each tangential Hessian is scalar on each two-plane by the independent rotations. The mixed blocks vanish. The two tangential traces are $-\alpha,\alpha+\mathcal L$ and the normal derivative of order two is $-\mathcal L$ by harmonicity. Positivity of $\alpha$ follows from the strictly negative time derivative of the external diagonal heat kernel in the heat representation. The other sign follows from the Neumann expansion.

For the nonlinear step let $a_\pm$ be the weighted measures of the constraint calculation. Their masses coincide by (5) there, say $M$. The weights and their first three derivatives are uniformly bounded on their respective balls by separation. The first moments of the weighted measures in the tangential directions are $O(\epsilon^2)$ by subtracting a constant weight. The volume of the support need not shrink uniformly. The moments and continuity still imply $M\to m$ by (5) and convergence of the cross kernel. Each weight at its own centre tends to $m$, so its weighted second moments equal $m$ times the prescribed second moments up to $o(\epsilon^2)$. This follows by Taylor expansion with the third-moment bound. A mixed normal derivative with one derivative in each argument vanishes by the two Neumann conditions. Thus

$$
 \iint G\,da_+da_-
 =g M^2+\frac{m^2}{2}\sum_\pm
  [-\alpha Z_\pm+(\alpha+\mathcal L)W_\pm-\mathcal L N_\pm]
  +o(\epsilon^2).
$$

Use $M=1-b\iint G\,da_+da_-$ and $1+2bgm=(1+bgm^2)/m$ to obtain (1). This proof uses only the cross kernel. It also applies to measures supported in lower-dimensional sets by the separated-source interpretation in the constraint note.

## 2. Threshold for loss of internal spread

For a diagnostic deformation keep $Z_\pm=\rho^2/2$ and $N_\pm=0$, and put $W_\pm=(1-f)\rho^2/2$, $0\le f\le1$. This describes a fractional reduction **in the second moment**, which can arise by compressing an ordinary radial profile in the internal directions by $\sqrt{1-f}$. It has no interpretation as a count of fixed points. Then

$$
 E-2m=K[(\alpha+\mathcal L)f-\mathcal L]\rho^2+o(\rho^2),
 \qquad
 f_*=\frac{\mathcal L}{\alpha+\mathcal L}. \tag{2}
$$

There is descent for $f<f_*$ and ascent for $f>f_*$ at small size, with no conclusion at equality. For general moments the descending side is

$$
 (\alpha+\mathcal L)\sum W_\pm >
    \alpha\sum Z_\pm+\mathcal L\sum N_\pm .
$$

If a further localized energy contributes $\delta E_{\rm loc}=c_{\rm loc}\rho^2+o(\rho^2)$ at fixed background, add $c_{\rm loc}$ to the coefficient of $\rho^2$ in (2). A finite jump must be checked separately. If a source carries different form factors for tension, magnetic charge and scalar coupling, even (1) needs the corresponding separate exchange kernels.

Two positive families on opposite sides of (2) have the same charges, isolated matched energies and point-pair limits. This shows why those data alone cannot determine the force. The compressed profiles are examples in the source model. Their realization as gauge or defect states is a separate condition. In particular the smooth unit BPST instanton is round in the tangent space. No compression parameter was inserted into its curvature calculation.

## 3. Large-disk limit and a universal upper bound

Only the derivative ratio is needed for (2). Both second derivatives have finite large-disk limits at fixed $H$. For $\mathcal L$ this follows from the massive expansion and positivity. For $\alpha$ the disk heat kernel at the origin has negative time derivative bounded by $Ct^{-2}$ uniformly in its radius, by the diagonal spectral sum and $K_{D_R}(t/2;0,0)\le C/t$. Its derivative tends to the plane value by scaling and the short-time interior kernel expansion. The separated torus kernel gives the small-time cutoff. This proves convergence without assigning a finite value to the absolute potential on the infinite plane.

Write $d=p_+-p_-=(1+2\omega)/3$ and $S_{\ell j}=|\ell+d|^2+(2jH)^2$ for $\ell\in\mathbb Z[\omega]$, $j\in\mathbb Z$. Reflection of the Neumann kernel at the wall doubles the five-dimensional free Green function. Differentiating its images gives the absolutely convergent expressions

$$
 \alpha=\frac1{4\pi^2}\sum_{\ell,j}6S_{\ell j}^{-5/2},\qquad
 \mathcal L=\frac1{4\pi^2}\sum_{\ell,j}
  \left(3S_{\ell j}^{-5/2}-15(2jH)^2S_{\ell j}^{-7/2}\right).
$$

Equivalently integrate the differentiated image heat kernel, whose termwise absolute integrals are summable. In particular

$$
 \alpha-2\mathcal L=\frac{30}{4\pi^2}
     \sum_{\ell,j}(2jH)^2S_{\ell j}^{-7/2}>0,
 \qquad 0<f_*<\tfrac13 . \tag{3}
$$

The upper bound is sharp as $H\to\infty$, since the noncentral interval images disappear by dominated convergence. For $H\downarrow0$ the massive sum for $\mathcal L$ is exponentially suppressed with exponent $\pi/(\sqrt3 H)$ up to powers of $H$, while the zero mode of $\alpha$ grows as $1/H$. Hence $f_*\to0$. This bound concerns the limiting quadratic **sign criterion**. The common factor $K$ depends on the finite-box energy reference.

For rapid numerical evaluation put $r=|\ell+d|$ and $m_n=n\pi/H$. In the large-disk limit

$$
 \begin{aligned}
 \mathcal L&=\frac2H\sum_{n\ge1,\ell}
           \frac{m_n^3 K_1(m_n r)}{4\pi^2r},\\
 \alpha&=\frac1{\pi^2H}\sum_{\ell}r^{-4}
       +\frac2H\sum_{n\ge1,\ell}\frac{2m_n^2K_2(m_n r)}{4\pi^2r^2}.
 \end{aligned}
$$

These follow by differentiating the four-dimensional massive Green kernel at zero external displacement. The first term of $\alpha$ is $4 L(2,\chi_{-3})/H$. Indeed the shifted inverse fourth-power sum is four times the unshifted Epstein sum by the index-three lattice decomposition of [the image calculation](W17-WALL-SOURCES.md). The latter sum is $6\zeta(2)L(2,\chi_{-3})$ by unique factorization in the Eisenstein integers, counting the six units and using splitting according to the prime residue modulo three.

| $H$ in first-side units | $\mathcal L$ | $\alpha$ | $f_*$ |
|---:|---:|---:|---:|
| 0.125 | 0.005629 | 25.002535 | 0.000225 |
| 0.25 | 0.724014 | 12.742396 | 0.053764 |
| 0.5 | 2.917046 | 8.367137 | 0.258507 |
| 1 | 3.637648 | 7.606625 | 0.323511 |
| 2 | 3.734279 | 7.509979 | 0.332105 |
| 4 | 3.746360 | 7.497898 | 0.333180 |

These are numerical checks of the limiting kernel, independent of $b$. They do not determine the W17 defect form factor. The [script](check_w17_conversion.py) also evaluates the heat integral by splitting it into direct and reciprocal sums.

## 4. Observable needed at a singularity

At a surviving fixed-plane degree of freedom the external and internal moments can differ. In a matching calculation the second derivatives of the normalized tension and magnetic form factors at zero tangential momentum give the negative of the corresponding second moments when the moments exist. Depth dependence can instead be probed by the interval cosine modes. The scalar and tensor couplings, the local rest-energy change and any additional anomaly-carrying state must be matched in the **same** transition. The moment test isolates precisely which part of that data would change the smooth result under the parallel matched-source hypothesis. It supplies no identification of the microscopic state.

AI-generated research note. Internal verification only.

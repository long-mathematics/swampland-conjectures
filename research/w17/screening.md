# The energy cost of hiding a relative phase

**Result for the paired constraint model.** Suppose the perturbative vector curvature extends smoothly through the two cores, the total sheet class is the proposed nonzero RR class and there are no other punctures on the section. At added ADM mass $O(\rho L)$, smooth vector flux cannot hide the **joint** phase in a core of physical area $o(1/\lambda)$ along a macroscopic band of the handle. This conclusion uses no pointwise upper bound on the conformal factor. It is sharp in scale. A smooth return flux at area of order $1/\lambda$ can hide the signal throughout a fixed band with the same mass bound.

The extension assumption is essential. The result constrains a smooth curvature response. Deciding whether a microscopic decoration changes the extension or the charge class is a separate problem.

## 1. One disk removes a flat ambiguity

Use the scales, the Newton constant convention and the geometry in [the paired construction](paired-handle.md). Take a fixed interval $I=[1,2]$ of the cylinder coordinate $s$, away from the puncture. It has length comparable to $L$ near the sheets in the reference geometry as $g$ tends to zero. On each section assume the following.

* There is a smooth closed curvature $F$ in perturbative units, with fixed integral $c\in E^*$. The kinetic norm is positive definite with fixed conversion from periods to action units.
* The [relative incidence law](rr-link.md#4-the-physical-sphere) holds for the integrated class of the two equally oriented sheets. There is no further relative source. Thus $c=2m\bmod 5E$ up to simultaneous reversal.
* On the exterior of a topological disk $K_s$ containing both cores, ordinary parallel transport of a probe $q\in\Gamma$ has curvature $\langle q,F\rangle$ in turns. There are no additional cuts or singularities in this exterior.

The exterior including its boundary is another disk. With the loop oriented as the boundary of $K_s$, Stokes' theorem fixes the phase in turns to
$$
 \phi_q(s)=-\langle q,c\rangle+
             \left\langle q,\int_{K_s}F\right\rangle\pmod1 .            \tag{1}
$$
Even a nontrivial flat connection on the twice punctured sphere cannot shift this joint reading. It can shift the two individual readings by opposite amounts. A flat prescription canceling (1) with negligible cap flux must change at least one of the above hypotheses. For example the formal [screened affine product](symmetry.md#3-what-a-pair-of-ordered-readings-would-imply) cannot simply be superimposed on these data with all three hypotheses unchanged. The argument does not identify which hypothesis applies to a specific cut prescription.

## 2. A bound with the ADM weight

Allow smooth magnetic vectors including mixed $ds$ components, subject to the constraints. Suppose the scalar equation and positive sources are as in [the paired data](paired-handle.md#3-a-conformal-equation-with-a-positive-solution), now with $\beta=|F|_h^2/2$ allowed to vary. Use $u\ge u_0$ and the same reference pole and period. Green reciprocity gives the bound on the added mass $\Delta\mathcal M$ per spectator area
$$
 4\kappa_6^2\Delta\mathcal M
   \ \ge\ \int u_0 u^{-3}|F|_h^2\,ds\,d\omega .
$$
Only positivity of the other terms and this mass inequality are needed below. For any measurable family of caps of proper areas at most $B^2$ one has
$$
 \begin{aligned}
  \left|\int_{K_s}F\right|^2
  &\le C\int_{K_s}u_0u^{-3}|F|_h^2\,d\omega
                  \int_{K_s}\frac{u^3}{u_0}\,d\omega ,\\
  \int_{K_s}\frac{u^3}{u_0}\,d\omega
  &=\int_{K_s}\frac{dA_{\rm phys}}{u u_0}
      \le C\frac{B^2}{L} ,
 \end{aligned}
$$
since $u_0\gtrsim\sqrt L$ on this band. The first factor can be bounded using the **whole** section. Consequently even the supremum over all such caps on each section is controlled by the same integrable majorant. In particular
$$
 \int_I\left|\int_{K_s}F\right|^2 ds
        \le C\frac{\kappa_6^2 B^2}{L}\Delta\mathcal M .                 \tag{2}
$$
This step avoids a possible error from treating proper energy as bounded above by ADM energy. The conformal weights in the proper area and in the mass inequality are both needed.

Take $\Delta\mathcal M\lesssim\rho L$. For fixed $q$ with $\delta_q=\operatorname{dist}(\langle q,2m\rangle,\mathbb Z)>0$, the set where **some** such joint cap has phase within $\delta_q/2$ of trivial has outer coordinate measure at most $C_q\lambda B^2$ by (1)–(2). For $q=m/5$ one has $\delta_q=2/5$. This is a positive-measure statement in $s$, with no claim for a preassigned isolated loop. At $B=o(1/\sqrt\lambda)$ the exceptional fraction tends to zero. In the prescribed paired solution the smallest joint radius needed on the band is of order $d L/a=H^{73/60}$, whereas
$$
 \frac1{\sqrt\lambda}\asymp\gamma H^{5/8}
                     =L H^{-5/24} .
$$
Thus a broad range of radii is available. For a general deformed solution the conclusion about detection requires that a disk of the stated proper area actually covers both cores.

## 3. Sharpness by a smooth annular return flux

Set $B_0=\lambda^{-1/2}$, $b=B_0/L\asymp H^{-5/24}$. Use polar coordinates around the north pole. Choose a smooth step $f$ with $f=0$ up to one and $f=1$ from two onward. Write $f_b(\theta)=f(\theta/b)$, and $f_*(\theta)=f(\theta/b_*)$ for fixed $0<b_*<1/4$. Choose a smooth circle function $\chi$ equal to one on $I$ and supported on $1/2<s<5/2$, with fixed derivatives. For sufficiently large $\ell$ this makes sense without wrapping. Take
$$
 p(s,\theta)= (1-\chi)f_*+\chi f_b,\qquad
 F=\frac{2m}{2\pi}\,dp\wedge d\varphi .                               \tag{3}
$$
The form is smooth at both axes, closed, and has integral $2m$. The potential $2m(p-1)d\varphi/(2\pi)$ works on the joint exterior. Near the cores both functions are identically zero because $d/a\ll b$. Hence the support of $F$ misses that of the strip primitive $W$. The mixed term in (3) is necessary for closure. It does not create a vector Gauss source since $F\wedge\mathcal H=0$. Also $F\wedge F=0$. A potential with individual singularities at the two centers can be obtained by moving the original joint singularity in two parts, adding closed angular differentials outside the three points with residues canceling at the north pole. Equivalently, subtract the [uniform reference curvature](paired-handle.md#2-the-relative-vector-connection) from (3). The difference on the compact product is exact since its section period vanishes. Add a smooth primitive to the original two-center connection.

On the support of $\chi$ and its derivatives the angular part has squared $h$-norm integral $O(b^{-2})$ on each sphere. The mixed part costs $O(1+|\log b|)$ because $\int_b^{2b_*}1/\sin\theta\,d\theta=O(1+|\log b|)$. On the remaining spheres the squared norm integral is bounded by a constant. For the conformal equation one can use the rough uniform bound $\beta\lesssim b^{-4}$. Then
$$
        \|\beta\|_\infty/a^2
            \lesssim \gamma^{-2} H^{5/6-4/3}
            =o(\gamma^{-2}) .
$$
The same contraction proof gives $1\le u/u_0\le1+o(\gamma^{-2})$. The vector energy now satisfies
$$
 E_F\lesssim\frac1{\kappa_6^2}
        \left(\frac1a+\frac{b^{-2}}L\right)
        \lesssim \rho L .
$$
The other mass terms retain their bounds, so $\Delta\mathcal M=O(\rho L)$. On every section of $I$ the cap $\theta\le 3b$ has proper area $O(B_0^2)$ and contains the entire vector flux. The exterior phase there vanishes. Smaller loops around both cores below the annulus retain the full relative phase. This is a smooth redistribution over a resolved distance, with no change of total class or extra flat defect.

The [checks](checks/screening.py) include a flux interpolation, the weighted inequality and the scale comparisons. Equations (1)–(3) distinguish smooth screening from a change in the allowed bundle. They are statements on an initial slice. No lifetime, localization of a general microscopic source, or admissibility of a handle in quantum gravity follows from the estimates.

# A source-free field can erase a large-distance charge reading

**29 December 2026.** There is a limitation to the [two-horizon test](higgs-horizons.md). In the same classical model a change in initial data for the surviving photons can shift the exterior flux by a finite amount, even to zero, with **vanishing change of ADM mass**. The horizon fluxes, broken curvature and scalar profiles can be kept fixed. On one and the same solution two ranges of measuring radii then give different answers, even with a nonzero condensate at both meridians. We quantify the effect, prove a stability range and [test it under time evolution](higgs-evolution.md).

This is a counterexample to inferring a unique charge from the constraints, low mass cost and one macroscopic cut alone. An arbitrarily prepared free field is not itself evidence for a new species of confined monopole. In particular we draw no counterexample to the physical W17 inclusion from it.

## 1. The additional field

Keep $p,P,U,G,\sigma$ of [the photon decomposition](higgs-flux.md#1-coupling-and-projection). Let $u\in U$ satisfy $\sigma(u,Pp)=0$. Examples include every multiple of $Pp$. Use $u$ for a **charge vector** in this note. Choose an additional length $B$ with
$$
 \frac{L}{\ell}\ll B\ll L,\qquad \ell=\log L,
$$
where $\ll$ here means the ratio tends to zero. In particular $B=L/\ell^{2/3}$ works. Use the same scaled radial mollifier $\zeta_B(x)=B^{-3}\zeta(x/B)$ as in [the horizon construction](higgs-horizons.md#1-gauge-data), supported within $B/4$. Set
$$
  S_B=B_0-T_B=B_0*\zeta_B-T*\zeta_B,\qquad
  Z_u=Z+u S_B.                                                       \tag{1}
$$
Here $B_0$ is the unit Coulomb pair and $T$ the segment current. The new form $S_B$ is smooth and closed even through the two points. All its periods vanish. The magnetic connection can be changed by a global one-form and the broken scalar covariant derivative is unchanged. The condition on $u$ keeps the full range isotropic for $\sigma$, so the momentum constraint still holds. The projected field is
$$
               PZ_u=(Pp+u)B_0-uT_B .                                 \tag{2}
$$
Use this in the three-ended construction or in [the one-ended bridge](higgs-bridge.md). In the latter case apply the same linear radial correction in fixed neighborhoods to both sets of data, including (1), to keep the interior matching exactly round. It changes $S_B$ by $O(B^{-2})$ with all fixed derivatives in those neighborhoods and sets it to zero in the inner collars. We use the same notation for these locally corrected forms when appropriate.

The construction still works, since the additional terms in the analogue of (3) of the horizon calculation are bounded by a constant times
$$
              \sum_i r_i^{-4}+ B^{-4}\mathbf 1_{d\le B}.
$$
The estimates for that tube term use $B^{-2}(1+\log(L/B))$ in place of $R^{-2}(1+\log(L/R))$, with $R=\ell$. Local limits at the ends are unchanged. In particular the separate outermost horizons persist.

## 2. Cost including gravity

Define
$$
     \zeta_\perp(y)=\int_{\mathbb R}\zeta(y,z)\,dz,\qquad
     J_\zeta=\int_{\mathbb R^2}\zeta_\perp^2>0.
$$
For fixed $u$, the two outer ADM masses satisfy
$$
          M_u-M_0=\left(\tfrac12G(u,u)J_\zeta+o(1)\right)
                                    \frac{L}{B^2}=o(1).               \tag{3}
$$
We compare the provisional puncture data if making the compact bridge, since the subsequent interior changes preserve each outer mass exactly.
Write $K,K_u$ for the electromagnetic densities in Euclidean coordinates, $\psi,\psi_u$ for the two conformal factors, and $q_0,H,\mathcal N,\mathcal T$ as in [the constraint solution](higgs-horizons.md#3-solving-the-hamiltonian-constraint). By orthogonality for $G$,
$$
      K_u-K=G(Pp,u)\,B_0\cdot S_B+\tfrac12G(u,u)|S_B|^2.               \tag{4}
$$
In the compact bridge case the local correction is applied to $B_0$ as well. The following bounds suffice,
$$
 \begin{split}
 \int |B_0||S_B|&=O(1/B),\\
 \int |S_B|^2&=J_\zeta L/B^2+O(1/B),\\
 \|\mathcal N(\psi_u^{-3}|K_u-K|)\|_\infty&\le C\ell/B^2 .
 \end{split}                                                         \tag{5}
$$
Indeed $|S_B|\le C/B^2$ throughout, and outside $d\le B$ it equals $|B_0|$. In the endpoint balls of radius $2B$ the first integral costs $O(1/B)$ by radial integration. In the remaining part of $d\le B$ the axial integral of the Coulomb bound is $O(1/B)$ and the transverse area is $O(B^2)$. Elsewhere integrate the squared Coulomb bound outside both radius-$B$ balls. For the second estimate the smeared current in the cylindrical middle equals $B^{-2}\zeta_\perp(x_\perp/B)$ in the axial direction. Its end corrections and the squared smeared Coulomb field cost $O(1/B)$, as does the absolute cross term by the first argument with the smeared bound. For the last estimate, a tube of height $B^{-4}$ costs at most $C(1+\log(L/B))/B^2$ in potential. For the mixed term inside $d\le B$ use the global majorant there
$$
                C B^{-2}\sum_i \frac{r_i}{(r_i+a)^3}
                             \mathbf 1_{r_i\le 2L}.
$$
The potential is at most $C(1+\log L)/B^2$, by the radial shell integral about each center. Outside use the $r_i^{-4}$ tails starting at $B$. This proves (5).
Put $f=\psi_u-\psi$. Subtracting the equations gives
$$
     (-\Delta-\kappa^2 H+V_1)f=\kappa^2 (K_u-K)\psi_u^{-3},\quad
     V_1=\kappa^2 K\frac{\psi_u^2+\psi_u\psi+\psi^2}{\psi_u^3\psi^3}
                    \ge0.                                          \tag{6}
$$
The optional identical shell sources cancel. We have $\int V_1\le C(1+L/R^2)$ by the pole lower bounds. The positive function
$$
       g=(1-\mathcal T)^{-1}\mathcal N(\kappa^2\psi_u^{-3}|K_u-K|)
$$
dominates $|f|$. Indeed divide the comparison equation by using $f=q_0(f/q_0)$ and similarly for $g$ to remove the negative zero-order coefficient, since $(-\Delta-\kappa^2 H)q_0=0$. The maximum principle applies with $V_1\ge0$. The pole differences are bounded and removable in this comparison. Locally $H=0$, $V_1$ bounded and the right side bounded there by (4) after weighting, with no delta mass since the pole coefficients agree. All functions being compared vanish at infinity. Hence $\|f\|_\infty\le C\ell/B^2$ by (5) and the uniform inverse bound. Integrating (6) against $q_0$ gives
$$
 M_u-M_0=\int q_0(K_u-K)\psi_u^{-3}
                            -\kappa^{-2}\int q_0 V_1 f .
$$
The last term is $O((1+L/\ell^2)\ell/B^2)=o(L/B^2)$. In the first term $q_0\psi_u^{-3}$ is bounded and tends uniformly to one on $d\ge\epsilon B$ for every fixed $\epsilon>0$. This follows from $\mathcal C=O(L/\ell)$, the equilibrium bound on $1-s$ and (11)–(12) of the horizon calculation. The part $d<\epsilon B$ contributes at most $C\epsilon^2 L/B^2+O(1/B)$ for the squared term by the pointwise bound on $S_B$. Taking $\epsilon$ small, (4)–(5) prove (3).

## 3. Two different readings of the same data

Let $S_r$ be the sphere about $o_1$ with $L/5\le r\le L/3$. Let $H_D$ be its cap of chord radius $D$ toward $o_2$, and $E_D=S_r\setminus H_D$. Uniformly in $r$ one has
$$
 \begin{array}{ll}
   \displaystyle\int_{E_D} Z_u=Pp+O(D^2/B^2+D^2/L^2),
                  & 2R\le D\ll B,\\[6pt]
   \displaystyle\int_{E_D} Z_u=Pp+u+O(D^2/L^2),
                  & 2B\le D\ll L .
 \end{array}                                                         \tag{7}
$$
For the smaller cap the integral of the smooth extra field over the whole sphere is zero, and on the cap it is bounded by $C D^2/B^2$. The broken tube of width $R$ misses the exterior. For the larger cap both tube terms miss the exterior. In both cases the Coulomb part loses only $O(D^2/L^2)$. For $u=-Pp$ the field on the second exterior is identically zero. With $u$ a different multiple one can obtain arbitrary multiples of $Pp$. This includes continuously varying nonintegral changes on tests pairing nontrivially with $Pp$. If $Pp=0$ the orthogonality restriction on $u$ is empty.

The smaller circle can be placed where the Higgs norm is bounded away from zero. Here is a useful interior estimate for the capacitary function $s$ of [the profile construction](higgs-horizons.md#2-a-scalar-profile-built-from-capacity). With $d_L=\log(L/R)$ one has
$$
 s(x)=\frac{\log(d/R)}{d_L}+O_\delta(1/d_L)
     \quad\text{if } \delta L\le z\le(1-\delta)L,\quad R\le d\le L.    \tag{8}
$$
Indeed compare $1-s$ with
$$
         V_0(x)=\frac1{2d_L}\int_0^L\frac{dz'}{|x-z'\hat z|}.
$$
On $d=R$ the absolute difference is at most $C(1+L/r_1+L/r_2)/d_L$. On the cylinder this follows by writing the integral as $\operatorname{arsinh}(z/R)+\operatorname{arsinh}((L-z)/R)$ and using $|\log y|\le C/y$ for $0<y\le2$. On the hemispheres it follows just from the endpoint bound. This harmonic majorant works on the whole exterior by comparison. In the stated central interval the same integral equals $2\log(L/d)+O_\delta(1)$, proving (8).

Thus for $D=L^\alpha$, $0<\alpha<1$, $s\to\alpha$ at the smaller meridian. The Higgs norm tends to $\kappa^{-1}\operatorname{arctanh}(\alpha\tanh(\kappa v))>0$. At $D=L/\sqrt\ell$ with $B=L/\ell^{2/3}$ the norm tends to the full vacuum value $v$. The two scales need not have the same limiting norm. In fact both norms can tend to $v$ with the different readings by taking $D=L/\ell^{5/6}$ in the first line of (7).

## 4. A stability scale

Consider an arbitrary additional closed surviving field $F$ of zero periods on these shells. With $|\cdot|_G$ the fixed charge-space norm, Cauchy–Schwarz on the cap of exact area $\pi D^2$ gives
$$
    \int_{L/5}^{L/3}\left|\int_{E_D} F\right|_G^2 dr
                        \ \le\ \pi D^2 \int_{\rm shells}|F|_G^2 dx.   \tag{9}
$$
The same bound holds componentwise. The spatial norm in the right integral is Euclidean. With the uniformly bounded conformal factors on these shells, using physical Maxwell energy only changes a constant. Therefore an order-one shift on a fixed positive fraction of these spheres costs at least $c L/D^2$ in field norm squared. If the additional field has bounded energy, then $D=o(\sqrt L)$ suffices for stability in mean square over the normalized interval. A vanishing additional energy suffices also at $D=O(\sqrt L)$. For widths $\sqrt L\ll B\ll L$, (1) already gives the opposite scaling in field norm and (7) gives shifts for $D=2B$. The sharper ADM asymptotic (3) used the narrower range $L/\ell\ll B\ll L$.

This lower bound is on the energy of the **difference field**, with no sign assertion on the ADM mass difference for arbitrary changes. The [rigid minimum](higgs-flux.md#4-the-free-part-of-the-minimizer) fixes the photon field by orthogonality. The constraints alone do not. Even with that limitation, (9) permits a measurement on radii increasing faster than the logarithmic magnetic width and slower than $\sqrt L$, in the presence of bounded additional electromagnetic energy. To make the reading intrinsic to a quantum excitation requires a prescription for the state of the photons or a corresponding independence theorem.

The [checks](checks/photon_dressing.py) cover the reciprocal-power difference, area and scale estimates, leading transverse coefficient and the two readings.

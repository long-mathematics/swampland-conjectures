# Fixed flux and the symplectic form of a moving curve

**29 December 2026.** Consider one straight [stationary M5 arm](moving-curves.md) with a loop in a smooth holomorphic pencil of curves. We compute the pullback of the probe symplectic form to a family of profiles. In local coordinates the internal part can be put into oscillator form **simultaneously for all harmonics**, with the rotation moment exactly quadratic. Two opposite internal orientations give different cap periods at the same flux, area and external angular momentum. This is input to a [specific reduced quantization](profile-levels.md).

For comparisons see [Bak, Hyakutake and Ohta, (14)–(15)](https://arxiv.org/pdf/hep-th/0404104v2) on the momentum of flat supertubes and [Cabrera Palmer and Marolf, §3](https://arxiv.org/pdf/hep-th/0403025v4) on their quantization near a round profile. We work on the moving-curve family in a fixed product metric. The longitudinal area regulator is used on the straight profile only. It does not impose periodicity on the finite joined apparatus.

## 1. Flux and the size of a level

Take both external longitudinal coordinates on a flat torus of area $\mathcal A$ for this calculation. Use the signed fields (3) of the arm construction with $a=1$, $b=\pm1$ and $c$ a positive constant. Let $Y(s)=(y(s),w(s))$ record the external transverse circle and the internal curve parameter in a disk of regular values, $s\in\mathbb R/2\pi\mathbb Z$. Use the metric
$$
        G=A_C\,dy\cdot dy+g(w)|dw|^2,\qquad
        g(w)|\dot w|^2=\int_{C_w}|V_{\dot w}|^2 J ,
$$
where $V$ is the internal normal displacement and $A_C$ the area of the curve. The normal derivative of the embedded family is complex linear by holomorphicity. It is nonzero somewhere along each curve of a regular pencil by the local projection away from the base points. Thus $g>0$. The metric and the densities $\rho_D$ from [the pencil construction](moving-caps.md#4-enough-disks-for-a-basis) are real analytic locally. Indeed the Ricci-flat metric is analytic in holomorphic charts by the analytic elliptic equation for Kähler potentials, and harmonic forms are then analytic by elliptic regularity. The fibers of the smooth holomorphic family over a small disk can be identified real analytically by lifting radial paths for an analytic horizontal distribution. Such a distribution is available using an ambient projective metric on the blown-up surface. Integration over the compact fixed fiber preserves real analyticity by locally uniform power series.

Define
$$
       I(Y)=\int_0^{2\pi}|Y'(s)|_G^2 ds
                 = I_{\rm ext}+I_{\rm int}.
$$
The compact spatial periods of the three-form, in the ordinary rule with unit $\mu$, require
$$
                  I(Y)/c=N\mu,\qquad 2\pi c\mathcal A=m\mu           \tag{1}
$$
for positive integers $N,m$, using magnitudes. These suffice on this family. The first term in the magnetic field comes from a top form on $S^1_s\times C$, the second from the longitudinal torus times $S^1_s$. Take $T_5\mu=T_2$ for conversion to dissolved M2 units and $T_5=T_2^2/(2\pi)$ as in [Schwarz, (8)](https://arxiv.org/pdf/hep-th/9510086v1). Then with $\Lambda=T_5\mathcal A$,
$$
                         \Lambda I(Y)=Nm .                           \tag{2}
$$
The product quantizes the **sum** of the two contributions. We assume these unshifted period conventions, and do not derive the allowed flux sectors of the full self-dual quantum field from them.

## 2. Pullback of the kinetic one-form

On the locus (1) with fixed $c$, the canonical one-form up to an exact differential on our family and the choice of flat tensor coordinates is
$$
      -b\Lambda\,\theta,\qquad
      \theta_Y(\delta Y)=\int_0^{2\pi}G_Y(Y',\delta Y)\,ds.           \tag{3}
$$
Here is the direct derivation. Use [Bergshoeff, Sorokin and Townsend, (18)–(22)](https://arxiv.org/pdf/hep-th/9805065v1). At zero embedding velocity the lapse term gives no embedding momentum. In an oriented orthonormal spatial frame with fifth vector the horizontal unit vector along the loop, write $B=p\,e^{345}+q\,e^{125}$ as in [the arm calculation](moving-curves.md#2-a-profile-with-variable-normal-speed). The shift term gives momentum density along the fifth vector with coefficient $-pq=-b$. Indeed $\tfrac12(\iota_5 B)\wedge B=pq\,\mathrm{vol}_5$ and the other contractions give zero. Multiplication by the volume cancels the speed in the unit vector. Integrating over the curve keeps only the normal velocities in its internal component. Integrating over the external torus gives (3).

For the tensor part choose the fixed identification of the family over the parameter disk. Relative to a reference profile at the same flux, $B-B_*$ is an exact three-form pulled back from $S^1_s\times C$. Choose its two-form potential $A_{\rm rel}$ there by a fixed linear primitive on exact forms. The tensor contribution proportional to $\int \delta A_{\rm rel}\wedge B$ is exact on this family. The variable three-form gives zero by dimension and the longitudinal factor of $B$ is fixed. Closed potential zero modes can be fixed in taking this pullback. The calculation does not select possible flat holonomies of the quantum line over a quotient of the profiles.

We extend the expression $\theta$ to unconstrained profiles for the calculation and then restrict to (2). It splits into external and internal terms. For $y(s)=R(\cos s,\sin s)$ the external term on infinitesimal phase rotation gives $I_{\rm ext}=2\pi A_C R^2$. Thus the external angular momentum around the center has magnitude $\Lambda I_{\rm ext}$. For the second arm with the circle reflected and $b$ reversed, the two sign reversals compensate in this angular momentum. We compare profiles at the same angular momentum, without assuming it cancels between the two arms.

## 3. Local coordinates for all nonconstant modes

Fix the center of the internal loop by taking the mean-zero real Hilbert space $\mathcal V=H^1_0(S^1,\mathbb C)$, where the subscript denotes zero mean in this note. Restrict to a ball about zero mapping into the parameter disk. Denote the internal part of $\theta$ by $\theta_g$ and put $g_0=g(0)$. There is a local **real analytic** change of variables $w=\Phi(v)$ tangent to the identity, commuting with rotation and with reversal of the argument, such that
$$
       \Phi^*d\theta_g=d\theta_{g_0},\qquad
       I_{\rm int}(\Phi(v))=g_0\int |v'|^2 ds .                      \tag{4}
$$
This is a statement about a slice with fixed mean in the chosen chart, not a global reduction of all five-brane modes.

Here is a proof addressing the derivative in the two-form. Interpolate $g_t=(1-t)g_0+tg$. In real coordinates and the $L^2$ pairing on mean-zero functions,
$$
    d\theta_{g_t}(h,k)=\int (D_t(w)h)\cdot k\,ds ,
$$
where $D_t(w)h$ is the mean-zero projection of
$$
  2g_t h'+(\nabla g_t\cdot w')h+
                  (\nabla g_t\cdot h)w'-(w'\cdot h)\nabla g_t .
$$
This follows by differentiation and one integration by parts. At $w=0$ this is $2g_0\partial_s$, an isomorphism from $\mathcal V$ to mean-zero $L^2$. The remaining operator has norm $O(\|w\|_{H^1})$ between these same spaces, uniformly in $t$, since $H^1$ on the circle embeds in continuous functions. Multiplication and locally convergent power series give analytic dependence on $w$. A Neumann series therefore inverts $D_t$ on a small common ball.

Solve $\iota_{Z_t}d\theta_{g_t}=-\partial_t\theta_{g_t}$ there. The right side is represented by the projection of $-(g-g_0)w'$ in $L^2$. Thus $Z_t$ is an analytic vector field in $H^1$ of size $O(\|w\|_{H^1}^2)$. Its time-one map on a smaller ball is real analytic, for example by Picard iteration on a small complexification and composition of finitely many short-time flows. Differentiation of the pulled-back two-form gives zero by the defining equation. Rotations preserve both forms in the equation and reversal negates both. Hence $\Phi$ commutes with these actions.

For smooth loops the rotation vector is $w'$ and contraction of $d\theta_g$ with it gives $-dI_{\rm int}$ by rotation invariance. Smooth input has smooth output because rotation orbits are smooth in $H^1$ for smooth functions, and conversely differentiability of the orbit to all orders gives all Sobolev derivatives by Fourier expansion. Thus equality of the moments follows on smooth inputs, with zero constant at the origin. Continuity gives (4) on the full ball.

## 4. Helicity and the cap period

Write
$$
         v(s)=\sum_{k\ge1}
             \frac{z_{k,+}e^{iks}+\overline{z_{k,-}}e^{-iks}}
                  {\sqrt{2\pi g_0 k}} .
$$
Then $\theta_{g_0}=\sum_{k,\pm}\operatorname{Im}(\bar z_{k,\pm}dz_{k,\pm})$ and the internal moment is $\sum_{k,\pm} k|z_{k,\pm}|^2$. For a fixed $Q$ let $\rho_D(Q)=f(w)\,d\operatorname{Re}w\wedge d\operatorname{Im}w$ be the real analytic density on the parameter disk. Write
$$
               P_Q(v)=\oint_{\Phi(v)}\lambda_Q,\qquad
                               d\lambda_Q=\rho_D(Q).
$$
This computes the cap reading relative to a collapsed loop, with a difference of two such functions for an actual cap. A radial primitive is real analytic, so $P_Q$ is real analytic in $H^1$. It is unchanged by rotation of $s$ and negated by its reversal.

Take just one of $z_{1,+},z_{1,-}$ nonzero with magnitude $\sqrt I$, choosing it real. Their images are reversals, have equal moment $I$, and give opposite values
$$
                     P_Q(v_\pm)=\pm \frac{f(0)}{2g_0}I+O(I^2).       \tag{5}
$$
The quadratic term is signed disk area times the central density because $\Phi$ is tangent to the identity. Single-mode phase invariance removes odd powers. In particular if $f(0)\ne0$ their difference is nonintegral for sufficiently small $I>0$. Such centers exist for each nonzero free $Q$ by the [divisor argument](moving-caps.md#4-enough-disks-for-a-basis). The two profiles allow the **same** constant $c$ and radius $R$ at fixed total moment with $I<I(Y)$. They therefore meet the [current and reflection conditions](moving-signal.md#1-matching-radii-and-reflecting-electric-densities) without tuning a nonuniform $c$. The two external orientations are as in that construction. In the same transverse frame the relation between internal and external angles changes, and the orientation of the internal loop here always refers to the coordinate $s$ in the oriented arm.

The [checks](checks/profile_form.py) test the pullback, derivative and moment normalizations. The next question is whether quantization can force the signs in (5) to become indistinguishable.

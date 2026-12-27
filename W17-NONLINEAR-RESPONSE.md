# W17 · The cubic response of a candidate interacting defect

27 December 2026 · [Parent and flux conventions](W17-BOUNDARY-WARD.md) · [Microscopic hyper check](W17-PAULI-RESPONSE.md) · [Transfer energy](W17-TRANSFER-ENERGY.md) · [Audit](W17-TRANSFER-AUDIT.md)

**Result with hypotheses.** A particular completion by anomaly descent gives the following exterior moment in the conformal parent, projected on $P_{12}=P_9\oplus P_7$,

$$
 \boxed{\qquad \mathcal M_{12}(r;t)=-\eta\,\frac{9t-t^3}{\pi^3 r^4} .\qquad}
 \tag{1}
$$

Here $t$ is flux strength, $r$ is distance from a planar monodromy defect and $\eta=\pm1$ labels the auxiliary projection. The linear coefficient agrees with the earlier two-point function. The cubic term, flux threshold and distinction between the two tensors matter. At the joint unit the matter contribution to this flavour derivative on the tensor branch vanishes at order $r^{-4}$. The entire predicted coefficient $8$ then comes from the Green–Schwarz term in this decomposition. That is precisely the term for which matching to the actual W17 defect needs additional input.

## 1. Hypotheses and normal rotation

Use the proposed $3'$ parent, before gauging and Higgsing, with the continuous flavour algebra of $SU(12)$. Normalize the exterior source by $A_\theta=tP_{12}$ in the punctured plane. The **unit** closes in the flavour quotient and lifts jointly with the colour block as in [§4 of the parent calculation](W17-BOUNDARY-WARD.md). Varying $t$ away from integers describes a monodromy on the open complement. It is not a continuous family of integral bundles on a closed flux sphere.

Assume the following on a branch of this family.

1. The planar limit is a half-supersymmetric conformal defect. Its relative anomaly is the localized descent of the ambient polynomial with the chosen lift of rotations. There is no additional localized anomaly, and no localized mixing with the four-dimensional superconformal R generator.
2. At fixed choice of defect state and extension, the logarithmic variation on a round sphere is accounted for by the exterior current integral. This excludes an extra variation from changing a core coupling, localized measure or contact prescription.
3. A supersymmetric variation of the smooth background supported on an annulus has vanishing first variation of $W$ on this branch. In four-dimensional superspace this is the Ward identity for varying a vector source with vanishing four-dimensional auxiliary component and a static chiral source with zero F component, so that the insertions are supersymmetry variations. We require an invariant state and no anomalous term on the annulus. The identity is also verified in the linear source convention by [the previous calculation](W17-BOUNDARY-WARD.md).

These assumptions are consequential. In particular an integral holonomy can admit several inequivalent defect states. The prescription below keeps the rotation lift of the smoothed flux. It makes no periodic identification of defect states at $t$ and $t+1$.

Let $n=e(N)$ be the Euler class of the oriented normal plane, $p=p_1(T_{\parallel})$, and $r_R$ the positive formal root of $SU(2)_R$. Use the Thom class $U$ normalized by the oriented fibre integral $\pi_*U=1$. Its restriction to the zero section is $n$, hence $\pi_*U^j=n^{j-1}$ for $j\ge1$. For $u=v+tU$, where $v$ is an independent background, the relative polynomial is

$$
 I_6(t;v)=\pi_*[I_8(v+tU)-I_8(v)]
 =\frac{I_8(v+tn)-I_8(v)}{n},\qquad p_1(T_6)=p+n^2 .
 \tag{2}
$$

The quotient denotes a polynomial difference. At nonintegral $t$ this is a formal continuation of the relative characteristic forms. A different rotation lift can also change which background is kept fixed. On the joint circle the wall tensor has $X_4=-u^2+(p+n^2)/4+3r_R^2$. In particular

$$
 \pi_*[X_4(v+tU)-X_4(v)]=-2tv-t^2n .
 \tag{3}
$$

The normal rotation is visible even at $v=0$. Suppressing it at the outset would erase the terms that enter the R anomaly. Setting $n=0$ recovers the ordinary flux-sphere test.

## 2. From the polynomial to the moment

Write $I_8(u)-I_8(0)=A u^4-[B(p+n^2)+C r_R^2]u^2$. Apply [Wang, Theorem 2 and equations (3.2), (4.33)](https://arxiv.org/pdf/2101.12648). With the orientation of (2), restrict to the R background $x$ by $r_R=4x/3$, $n=-2x/3$, $v=0$. In conventions $I_6=k_{RRR}x^3/6-k_R xp/24$ this gives

$$
 k_{RRR}=\frac{16}{9}[(B+4C)t^2-At^4],\qquad k_R=-16Bt^2,
$$

$$
 a_D=\frac{9k_{RRR}-3k_R}{32}=2(B+C)t^2-\frac A2 t^4,
 \qquad c_D=a_D+Bt^2 .
 \tag{4}
$$

For the parent $(A,B,C)=(1,1/2,4)$ by [the joint flux polynomial (8)](W17-BOUNDARY-WARD.md), so $a_D=9t^2-t^4/2$. In particular $(a_D,c_D)=(17/2,9)$ at the unit in this continuation. This anomaly is relative to the ambient vacuum.

Use the contravariant current $\langle J^\theta\rangle=C_\theta/r^6$, varying the covariant angular source. The sphere variation of [Bianchi et al., (2.19)–(2.25) and Appendix A](https://arxiv.org/pdf/2104.01220) gives

$$
 4\partial_t a_D=2\pi^3 C_\theta .
$$

Indeed for a unit six-sphere around a great four-sphere the angular integral is $\operatorname{vol}(S^4)2\pi\int \cos^4\alpha\,\sin^{-5}\alpha\,d\alpha$. With $z=\sin\alpha$ the logarithmic coefficient is $3/8$ from $(1-z^2)^{3/2}$. The product gives $2\pi^3$. The logarithm of $W=-\log Z$ has coefficient $4a_D$ in these conventions. For a test variation of $A_\theta$ supported away from the core, $\delta Y_3=\eta\,\partial_r\delta A_\theta/r$. The annulus Ward identity then reads

$$
 0=\int\left[r\langle J^\theta\rangle\delta A_\theta
                 +\eta\mathcal M\,\partial_r\delta A_\theta\right]dr,
 \qquad
 \mathcal M=-\frac{\eta}{2\pi^3r^4}\partial_t a_D .
 \tag{5}
$$

The integration constant is zero at infinity in the conformal vacuum. Substitution proves (1). Independently, the separated Fourier transform of $k^2\log(k^2/\mu^2)$ on the plane, with inverse measure $d^2k/(2\pi)^2$, is $4/(\pi r^4)$, by differentiating the Riesz formula. The two-point answer at flux $2\pi t P_{12}$ has coefficient $16[\tau/(1536\pi^3)](2\operatorname{tr}P_{12}^2)=9/\pi^3$ at $\tau=162$. This checks both the rotation and the current normalization at first order.

Independent flavour variations give a finer prediction if the hypotheses hold in those directions too. For fluxes $t_9P_9,t_7P_7$ write

$$
 h_2=2t_9^2+\tfrac23 t_7^2,\qquad h_4=\tfrac23 t_9^4+\tfrac29 t_7^4,\qquad
 a_D=\tfrac{27}{8}h_2-\tfrac1{16}(h_4+h_2^2).
$$

Taking half of each partial derivative at $t_9=t_7=1$ gives $6$ and $2$ respectively. Thus the model supplies a separate seven-plane moment. Differentiating the combined circle and assigning all $8$ to the seven-plane would overcount it.

## 3. What supplies the response at one unit?

In the decomposition into tensor-branch terms the **flavour** variation keeps the colour background fixed, even when the evaluation point has common strength $t$. Let colour strength be $s$, so $f_c=2s^2/3$, $h_2=8t^2/3$ and $D=(f_c-h_2)/2$. The Green–Schwarz square is $\tfrac12(D U^2+(p+n^2)/4+3r_R^2)^2$ for this insertion. Its contribution to (4) is

$$
 a_{\mathrm{GS}}(s,t)=-\tfrac{13}{2}D-\tfrac14D^2,\qquad
 \left.\tfrac12\partial_t a_{\mathrm{GS}}(s,t)\right|_{s=t}
     =\tfrac{26}{3}t-\tfrac23 t^3 .
$$

The hypermultiplet with charges $q$ in the joint circle and flavour weight $b$ contributes $\sum b(qt-(qt)^3)/24=(t-t^3)/3$ to the same derivative, since $q=0,\pm1$ and $\sum bq=8$. The colour vector has zero explicit flavour derivative. The sum is $9t-t^3$. This uses the polynomial only as a decomposition of the anomaly, without assuming the tensor-branch theory is conformal.

There are two independent checks and a limitation.

* For a single free hyper with charge $q$, $A=q^4/24$, $B=q^2/48$, $C=0$. Equations (4)–(5) give exactly [the smooth-core determinant (2)](W17-PAULI-RESPONSE.md) before the first threshold. At an integral threshold that determinant has a subleading logarithm with a profile-dependent length, inaccessible to a strict conformal one-point coefficient.
* A continuation through an integral threshold can fail. The [nine-block calculation](W17-PAULI-RESPONSE.md) gives $28/3$ at the unit in its normalization where a single cubic continuation gives $4$. The threshold is at $3/4$ on that probe.
* A prescription depending only on the exterior conjugacy class would have to identify the jointly lifted unit with zero. If it is differentiable there and agrees with the vacuum branch, it gives zero moment at the unit. In contrast (1) has nonzero limiting coefficient. Both prescriptions cannot describe the same smooth family. For example if the only correction to the derivation is an additive defect anomaly $\delta a_D$, a vacuum value and derivative at the unit require $\delta a_D(1)=-17/2$ and $\delta a_D'(1)=-16$ relative to zero at the origin. A branch change or contact variation need not take this form.

## 4. What remains to be derived

The interacting prediction is a conditional **exterior** response. The underlying wall tensor contributes through the Green–Schwarz term. This calculation does not identify its state at the small instanton transition or compute the wall functional for a finite-width, dynamical noncommuting background. The [wrapped tensor half index](W17-TENSOR-INDEX.md) tests a different chiral field. Neither its value nor (1) fixes a contact tension. The [magnetic minimization](W17-TRANSFER-ENERGY.md) explains why the cost of the actual charge-changing boundary condition must be matched separately even if the exterior coefficient is known.

AI-generated research note. Internal checks only.

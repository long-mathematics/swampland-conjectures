# W17 · A flux test outside singular fivebrane cores

26 December 2026 · [Capacity estimate](papers/w17-capacity.tex) · [Cone and junction tests](W17-CORES.md) · [Audit and prior work](W17-CORES-AUDIT.md)

A singular core can be removed along the **whole length** of a proposed tube. Its effect on the following obstruction enters through an outward flux and a bound on the cost of smoothly interpolating its *exterior* data. In particular, opposite signed fivebrane charges do not cancel the gravitational flux of the standard separated tails. We assume bounds in the exterior. No field equation, curvature estimate, topology or energy condition is imposed inside the physical holes.

## 1. The observable

Take the static system and norms in [Sections 2–3 of the capacity note](papers/w17-capacity.tex). The string metric is $-e^{2A}dt^2+g$ in ten dimensions. Write $u=2\Phi$, $f=u-A$, $d\mu=e^{-f}d\mathrm{vol}_g$, $L_f=e^f\mathrm{div}_g(e^{-f}\nabla)$, $\lambda=\alpha'/4$. Define

$$
 Y=8A-u,\qquad N_E=e^{Y/8},\qquad
 q(\Sigma)=\int_\Sigma e^{-f}\partial_\nu Y\,dS_g
 =8\int_\Sigma \partial_{\nu_E}N_E\,dS_E .
$$

The normal points from a hole into the exterior. The identity follows from $g_E=e^{-u/4}g$ on space, since the surface is eight-dimensional. Use densities if auxiliary parallel directions have been periodized. This is a static Einstein-lapse flux, proportional to a Komar integral. We never equate it to an NS5 charge.

Write $H_m,H_e,F_m,F_e$ for spatial and orthonormal electric pieces, and $\mathcal R=|R_+|$ for the positive component norm of torsionful curvature. The signed contractions in the retained equations give exactly

$$
\begin{aligned}
 L_fY={}& |H_m|^2+3|H_e|^2+\lambda(|F_m|^2+7|F_e|^2)\\
 &-\lambda\big(8Q_{00}(R_+)+|R_+|_s^2\big)+8S_{00}-s .
\end{aligned} \tag{1}
$$

For the smooth tension density example in the capacity note, with spacetime worldvolume dimension $k$ and factor $e^{-bu}$, the source coefficient is $8(1-b)/2-(k-8b)/2=(8-k)/2$. It is positive for a fivebrane of either orientation and zero for a pure codimension-two tension. The result below does not insert a delta function in this equation.

## 2. Excision estimate

The base is $\Omega\subset\mathbb R^p$, $p=2$ for a straight tube and $p=3$ for a segment. Use the flat reference product with a torus of dimension $9-p$, volume $V$ and diameter $D$. Let $\mathcal H$ be the union of holes with smooth disjoint matching surfaces on the cover, locally finite on the domain tested. Assume a smooth **auxiliary** extension on the reference product agreeing with exterior fields up to the matching surfaces. Only the part supporting our estimates has to be extended. We require the following bounds for that extension including its exterior.

* The metric is between $B^{-1}g_0$ and $Bg_0$, $|u|+|A|\le B$, and the order-three action, spectator block and invariance hypotheses of the capacity note hold. In particular no active torus tangent direction is fixed.
* In equations (1)–(3) of that note the residuals obey $|S|+|s|+|J_4|+|J_8|\le B\rho$ for a nonnegative density $\rho$, of either origin. No sign on a residual is needed.
* Bound $|\mathrm{Rm}_g|+\mathcal R+|H|^2+\lambda|F|^2+|du|^2+|dA|^2+\rho$ by $K$. Assume $D^2\|(\mathrm{Ric}_g+\nabla^2 f)_-\|_\infty\le B$ and $\epsilon=\lambda K+\lambda D^2 K^2$ sufficiently small depending on $B$.

The gauge data in the auxiliary region need only be the quadratic tensors appearing in the retained equations, with their algebraic identities and bounds. One can multiply the exterior bilinears by the square of a smooth cutoff on a collar and set them to zero farther in. No derivative of $F$ and no bundle filling theorem enters. An auxiliary interpolation of the *metric* on the stated product is a substantive hypothesis.

For a compactly supported Lipschitz base cutoff $0\le\chi\le1$ at least $10D$ from $\partial\Omega$, set $[a]_U=\int_U\chi^4a\,d\mu$. Omit the subscript for the whole auxiliary space. Define

$$
\begin{aligned}
 M&=[\rho]_{\mathcal H},\quad E=[\rho]_{\rm out},\quad
 I_j=V\int_\Omega|\partial\chi|^j,\quad I=I_2+\lambda I_4,\\
 P&=|H|^2+\lambda|F|^2,\qquad
 Q_\chi=\int_{\partial\mathcal H}\chi^4 e^{-f}\partial_\nu Y\,dS_g .
\end{aligned}
$$

**Theorem.** With constants depending only on the stated comparison bounds,

$$
 Q_\chi+[P]_{\rm out}
 \le C\left(\epsilon M+E+I+\sqrt{I_2(M+E+I)}\right). \tag{2}
$$

**Proof.** Use the unsigned-error version of the capacity argument on the **auxiliary** product. To spell out what is needed, put
$N=[|du|^2+|dA|^2+P+\lambda\mathcal R^2+\rho]+I_2$.
The time and scalar tests on the filled space give
$N\le C(M+E+I_2+\lambda[\mathcal R^2])$.
This follows by testing $L_fu,L_fA$ against $u\chi^4,A\chi^4$, then the lower bound for $L_f(4A-u)$ against $\chi^4$ and using Young's inequality. The curvature estimate **before absorption** in Sections 3.2–3.4 gives

$$
 \lambda[\mathcal R^2]\le C\epsilon N+C\lambda I_4 .
$$

For clarity, the bound on $|F|$ in that proof can be replaced here by the bound on $\lambda|F|^2$. Each occurrence in the equations and in the Hodge estimate is bounded by $C\lambda|F|^2$, and its square by $CK\lambda|F|^2$. The residuals obey the analogous estimate $\rho^2\le K\rho$. Thus the Bochner and form estimates give $[\mathcal R^2]\le C[|\mathrm{Rm}_g|^2]+CKN$. The period forms control the contractions of curvature by $C(KN+I_4)$, and the exceptional Gram set costs $CD^2K^2N$. These steps use no other gauge input. Absorption gives $N\le C(M+E+I)$ and hence $\lambda[\mathcal R^2]\le C\epsilon(M+E+I)+C\lambda I_4$.

Now integrate (1) only on the **physical exterior**. Its boundary normal on the holes is $-\nu$, so the boundary term in the integral of $L_fY$ is $-Q_\chi$. The cutoff term has absolute value at most $C\sqrt{I_2N}$. The signed curvature error costs $C\lambda[\mathcal R^2]$ and the source error costs $CE$. Substitution proves (2). The cap cost enters the curvature term multiplied by $\epsilon$ because the signed test never integrates the physical equation across a hole. $\square$

**Straight tubes.** For compact matching surfaces on the periodized product and finite total $M_\infty,E_\infty$, planar logarithmic cutoffs tending to one have $I\to0$. By Fatou,

$$
 \sum q(\Sigma)+\int_{\rm out}P\,d\mu\le
 C(\epsilon M_\infty+E_\infty).
$$

In particular a positive sum $q_*$ with $M_\infty\le C_0 q_*$ is impossible if $C\epsilon C_0<1/2$ and $CE_\infty<q_*/2$. At zero curvature coupling the conclusion for bounded $Y$ and source-free exterior follows directly as well, by testing the subharmonic equation with a positive translate of $Y$ times a cutoff when the boundary flux is pointwise nonnegative.

**Long segments.** Center the cutoff on the middle half of a segment of length $L$, away from any excluded ends. For $b=\log(L/(8w))\ge1$ use the logarithmic radial cutoff between $w$ and $L/8$ times the axial cutoff supported in $|z|\le L/4$, equal to one for $|z|\le L/8$, of slope at most $8/L$. As in the capacity note,

$$
 I\le CV\left(L/b+\lambda L/(w^2b^4)+\lambda/L\right).
$$

If $Q_\chi\ge c_0 m L$, $M\le C_0mL$ with $m>0$, $E+I=o(mL)$ and $\epsilon$ sufficiently small in terms of the fixed constants, (2) is impossible. This includes positive flux per length throughout the middle half with all surfaces inside fixed $w$, at fixed parameters and negligible exterior errors. With growing tori the condition on $I/(mL)$ must be checked afresh. This is a static obstruction. It does not presume equilibrium of a free endpoint.

## 3. Checking a tail without resolving its core

Consider a locally straight wrapped source with $n>2$ transverse coordinates, two external and $n-2$ internal. Use disjoint embedded Euclidean reference collars $R<r<2R$ normal to the parallel factors. Assume in the collars that $g-g_0,A,u$ are $O(Q/R^{n-2})$ in scaled $C^2$, $H=O(Q/R^{n-1})$ in scaled $C^1$, and $\lambda|F|^2=O(Q/R^n)$, for $Q>0$. Scale each derivative by $R$, normalize the constant background to zero, and assume $Q/R^{n-2}$ and $\lambda Q/R^n$ small. Use matching radius $2R$. Use invariant collars and cutoffs compatible with the spectator assumptions.

Interpolate to the flat product, constant weights, zero three-form and zero gauge bilinears by radius $R$. Direct differentiation gives curvature, Hessians, negative weighted Ricci part and residuals $O(Q/R^n)$. For example the curvature-square correction is $O(\lambda Q^2/R^{2n})$ and $H^2=O(Q^2/R^{2n-2})$. Thus a cap costs $O(Q)$ per parallel volume. At fixed charge in string units one may take $R=D^\gamma$ with $2/n<\gamma<1$ for large separated tori. This makes $D^2 Q/R^n$ small on the cap and leaves $R\ll D$. The exterior still has to obey the bounds independently.

Suppose in addition the Einstein metric has $g^E_{tt}=-1+c_t/r^{n-2}+o_{C^1}(Q/r^{n-2})$ in the scaled sense with $c_t\ge cQ>0$. The flux per reference parallel volume at matching is

$$
 4(n-2)|S^{n-1}| c_t+o(Q).
$$

This verifies the required comparison for separated positive tails. One sufficient explanation of the sign is a local isolated-brane asymptotic with the [Harmark–Obers mass and tension formulas](https://arxiv.org/abs/hep-th/0403103), (3.3)–(3.5). With $9-n$ parallel spatial directions, densities $\mu,\tau_a$ and $T_0=|S^{n-1}|/(16\pi G_{10})$, these give

$$
 7\mu-\sum_a\tau_a=8(n-2)T_0 c_t .
$$

Indeed $\mu/T_0=(n-1)c_t-\sum c_a$ and $\tau_a/T_0=c_t-(n-2)c_a-\sum c_j$ for parallel coefficients $c_a$. Positive mass with each $\tau_a\le\mu$ suffices for positivity, and $\mu\gtrsim T_0 Q$ then gives the comparison. An isolated asymptotic or a matching expansion is required here. No energy condition on an arbitrary string defect is inferred.

**NS5 example.** For the standard radial ansatz $A=0$, $u=\log h$, $g=g_\parallel+h g_{\perp,0}$ with four normal coordinates, the exact flux per parallel volume is

$$
 -|S^3|r^3 h'/h .
$$

For $h=1+Q/r^2$ it is $2|S^3|Q/h$. For the gauge profile $h=1+Q(r^2+2a^2)/(r^2+a^2)^2$ it is $2|S^3|Q r^4(r^2+3a^2)/(h(r^2+a^2)^3)$. See [Sasaki–Yata](https://arxiv.org/abs/1608.01436) for the radial forms, with constants absorbed into $Q$. Reversing the three-form orientation leaves these metric calculations unchanged. The inequality rules out a balanced pair with these separated positive matching tails under the exterior and error conditions. The first flux tends to zero down the throat, which is why a controlled outer matching surface matters. The argument does not superpose the single-brane solutions or identify their tail coefficients with quantized charges.

There is an elementary check for the scalar harmonic ansatz, even with unbounded $u$. If $h>0$ on the end of $\mathbb R^2\times T^2$, $\Delta_0 h\le0$ there and the outward integral of $-\partial_r h$ on one enclosing circle times $T^2$ is positive, this integral cannot decrease at larger radii. The circular and torus mean then decreases at least logarithmically and becomes negative. This check needs the sign of the *unweighted* scalar flux and that particular ansatz.

## 4. Remaining exceptions

A pure transverse cone with constant lapse has zero flux. A singular junction with no positive matching tail, an overlapping or screened system, a horizon outside the holes, a changed exterior topology, a large curvature contribution, or an exterior correction of comparable size is not excluded by the positive-flux conclusion. Nothing here proves that a physical completion has the stated collars. The [trial junctions](W17-CORES.md) use a prescribed cone with no gravitational response. They do not furnish exterior solutions of (1).

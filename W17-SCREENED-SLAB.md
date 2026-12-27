# W17 · Solving the slab with a responding wall

27 December 2026 · [Parent current response](W17-BOUNDARY-WARD.md) · [Slab and energy convention](W17-CORE.md) · [Magnetic contact](W17-SUSY-COMPLETION.md) · [Audit](W17-SUSY-AUDIT.md)

**Follow-up.** The [magnetic transfer calculation](W17-TRANSFER-ENERGY.md) minimizes the contact energy at fixed radial trace and gives a sharp bound for a quadratic wall even when the profile varies with the cutoff.

**Result.** Feeding the quadratic supersymmetric response back into the boundary condition can change the near-wall limit completely. In the model specified below there is a solution at each interior height with the noncommuting pole, the nonlinear wall moment and either unit winding. As $\ell=H-a\downarrow0$ the Wilson-wall magnetic field stays uniformly bounded and keeps its flux. The regular scalar at the source has leading image term **$+P/(4\ell)$**. With the original moment condition it was $-P/(4\ell)$. The renormalized excess with the full variational subtraction is zero in both models. In the responding model the limit still carries $2\pi P$ through a small hemisphere, with twice the interior coefficient of the surface divergence (§6).

The new input is the quadratic kernel (1) or the unshifted logarithm with a local kinetic term (10). The coefficient of its high-momentum logarithm follows from the parent if the matching in [the current calculation](W17-BOUNDARY-WARD.md) applies. Its use as an additive Gaussian response at all momenta on the Higgs background is a model choice. The result is a test of a proposed completion. Adding the entire parent response to the Higgs theory could double count low-energy modes. There is no assumption that the microscopic compact theory is Gaussian.

## 1. The source and the square

Use the conventions, trace pairing, kinetic units and singularity subtraction of [the core calculation, §§1–4](W17-CORE.md). Keep the complex moment condition $X(H)=c\mu_{\mathbb C}$. Write $B=B_s(H)$, $\varphi=\Phi(H)-c\mu_3$ and let $R$ be the positive Fourier multiplier on the two-plane

$$
 R(k)=r_0+k^2 L(k),\qquad
 L(k)=\kappa\log((k^2+M^2)/\mu^2),\qquad
 k=|p|,\qquad M>\mu>0,\quad\kappa>0,\quad r_0\ge0 .
 \tag{1}
$$

Use the upper frame and diagonal response on the Cartan on which the solution lives. A gauge-covariant version of the square uses the same spectral function of the covariant Laplacian, which acts as the ordinary one on the diagonal sector of this connection. The square argument concerns the chosen static functional. It requires no claim about a nonabelian supersymmetry transformation for that prescription.

In a triplet treatment the other two auxiliary components are zero on this ansatz, with the complex moment constraint satisfied. They contribute zero to both the value and the first variation of their quadratic terms. The auxiliary source $Y=Y_3$ implementing the original real moment constraint couples by $\langle\varphi,Y\rangle$. In these units add the quadratic source functional

$$
 \tfrac12\langle B,R B\rangle-\tfrac12\langle Y,R Y\rangle .
$$

The brackets include the two-plane integral. In fundamental trace units, if the action has the overall factor $1/g_7^2$ and the source normalization of the [Ward calculation, (4)](W17-BOUNDARY-WARD.md), one would have $\kappa=4g_7^2 K$ because $\operatorname{tr} T_a T_b=\delta_{ab}/2$. This identification is conditional. Stationarity in the auxiliary variable gives $\varphi=RY$ and produces the positive term $\tfrac12\|R^{-1/2}\varphi\|_2^2$. This elimination is a stationary evaluation, or maximum on the real continuation. For $r_0=0$ use the quadratic form domain of the inverse. There is no $L^2$ zero eigenfunction on the plane.

Before imposing the real moment condition the bulk and sigma-model square identity leaves the top term $-\langle B,\varphi\rangle$. Thus after adding the response the excess is precisely the sum of the old bulk and holomorphic wall squares and

$$
 \tfrac12\|R^{1/2}B-R^{-1/2}\varphi\|_2^2 .
 \tag{2}
$$

In particular the modified BPS equation is $\Phi(H)=c\mu_3+RB$, with $Y=B$. Evaluating the source functional at $Y=B$ before taking its derivative would miss this term. At a zero of (2) the variation of the square through the connection in a covariant $R$ also vanishes for regular variations in its domain.

**Linear check.** In the [split Cartan problem](W17-DEFECT.md) remove the pole and wall matter, take $B_{\mathrm{bulk}}=-\nabla\Phi$, impose the bottom Neumann condition and solve the scalar equation with charge $2\pi P$ at height $a$. The new top condition is $\Phi(H)+R\Phi_s(H)=0$. The exact outgoing flux is

$$
 \widehat B(p)=2\pi P
 \frac{\cosh(ka)}{\cosh(kH)+k R(k)\sinh(kH)} .
 \tag{3}
$$

This follows by Green's identity against $\cosh(ks)$. Its zero mode is unchanged. At $a=H$ the high-frequency decay is $O(1/(k^3\log k))$, sufficient for a bounded continuous flux density. The scalar trace instead has leading transform $2\pi P e^{-\ell k}/k$ at large $k$. The short-distance reflection coefficient $(kR-1)/(kR+1)$ tends to $+1$. At $R=0$ it is $-1$. These limits are nonuniform in the size of the response.

## 2. The nonlinear statement

Take the complete two-link ansatz of [the core calculation, (3)–(6)](W17-CORE.md) with
$D=\operatorname{diag}(1,0,-1)$ and $P=(2,-1,-1)/3$ or $(1,1,-2)/3$. Keep its convex potentials $V_s,W$. Explicitly, with $\alpha_1=(1,-1,0)$ and $\alpha_2=(0,1,-1)$,

$$
 V_s(h)=\frac1{2s^2}\sum_{j=1}^2(e^{2\alpha_j h}-1-2\alpha_j h),\qquad
 W(h)=\frac1{2H}\big(e^{2\alpha_1h/3}+e^{2\alpha_2h/3}\big)^{3/2}\sqrt2
       -\langle D,h\rangle/H-2/H .
$$

Both have zero minimum at zero. Put $\rho=|z|$ on the external plane, $t=H-s$ and write $h=F_\ell+w$ using the cut-off logarithm

$$
 F_\ell=\tfrac12\chi P
 \left(\operatorname{arsinh}\frac{t-\ell}{\rho}
             -\operatorname{arsinh}\frac{t+\ell}{\rho}\right),
 \qquad \phi_\ell=F_\ell(H)=-\chi(H)P\operatorname{arsinh}(\ell/\rho).
$$

Here $\chi$ is radial in $z$, equals one near the closed upper ray, vanishes near the bottom and outside a compact cylinder, and is independent of $s$ close to the top. Write $f_\ell$ for the ordinary Laplacian of $F_\ell$ off the ray, omitting the string measure. Put $v=w(H)$. The regular upper-frame magnetic flux and the equations are

$$
 \begin{aligned}
 B&=2\pi P\delta_0-\Delta_\perp(\phi_\ell+v)
       =B_\ell^0-\Delta_\perp v,\qquad
 B_\ell^0=2\pi P\delta_0-\Delta_\perp\phi_\ell ,\\
 \Delta w&=\nabla V_s(F_\ell+w)-f_\ell,\qquad w(0)=0,\\
 w_s(H)&+\nabla W(\phi_\ell+v)+RB=0 .
 \end{aligned}\tag{4}
$$

The delta term removes the distributional derivative of the angular gauge cut. For fixed $\ell>0$ the function $B_\ell^0$ is smooth, equal to $P\ell/(\rho^2+\ell^2)^{3/2}$ near zero. The bulk fields have $\Phi=D/s-h_s$ and $X$ given by the two exponentiated links. The remaining complex equations hold just as in the original ansatz.

**Proposition.** Equation (4) has a unique solution in the finite convex functional class below. For fixed positive parameters in (1) and $0<\ell\le\ell_*<H/4$, one has

$$
 \begin{aligned}
 &\|B\|_{H^{3/2}(\mathbb R^2)}\le C,\qquad
 \int\zeta(z/A)B(z)\,d^2z=2\pi P+O(A^{-1}),\\
 &\Phi(H,z)=D/H+P(\rho^2+\ell^2)^{-1/2}+O(1)
       \quad\text{near the axis},\\
 &\Phi_{\mathrm{reg}}(0,a)=D/a+P/(4\ell)+O(1).
 \end{aligned}\tag{5}
$$

Here $\zeta$ is any smooth compact cutoff equal to one near zero, $A\ge1$ and the constants are independent of $\ell$. The regular part subtracts $P/(2R_a)$ at the source, $R_a^2=\rho^2+(s-a)^2$. The magnetic field has no delta limit or loss of net flux to infinity in this cutoff sense. No positivity of the magnetic density is claimed. The action including (2) attains zero renormalized excess at each interior height with the full sphere subtraction.

## 3. Existence and uniform estimates

Fix a common cutoff for $0<\ell\le\ell_*$ supported away from the bottom. For any other interior height one can instead choose a reference width $\ell_*\ge\ell$ less than $H$ and a suitable common cutoff. Write $\phi_*=\phi_{\ell_*}$, $B_*^0=B_{\ell_*}^0$. On $H^1$ corrections with bottom trace zero minimize the following **equation-solving functional**, distinct from the physical energy,

$$
 \begin{aligned}
 \mathcal J_\ell(w)={}&
 \int_{\mathrm{slab}}(\tfrac12|\nabla w|^2+V_s(F_\ell+w)-\langle f_\ell,w\rangle)
 +\int_{\mathrm{top}}W(\phi_\ell+v)\\
 &+\tfrac12\|L^{1/2} B\|_2^2
 +\tfrac{r_0}2\|\nabla_\perp(\phi_\ell+v-\phi_*)\|_2^2
 +r_0\langle B_*^0,v\rangle .
 \end{aligned}\tag{6}
$$

Use value $+\infty$ for divergent nonnegative terms. The reference subtraction avoids an inverse planar Laplacian on nonzero total flux. The last two terms have derivative $r_0(B-B_*^0+B_*^0)=r_0 B$ in the trace, and the derivative of the preceding term is $-\Delta_\perp L B$. This gives exactly (4).

**Uniform competitor.** The cutoffs make $f_\ell$ uniformly bounded in $L^2$ and $L^\infty$. Their derivatives meet neither the ray nor its reflected singularity. The boundary profiles $\phi_\ell$ are uniformly bounded in $H^{1/2}\cap L^1$. Indeed their values are dominated by a compactly cut off logarithm and their gradients by $C(1+1/\rho)$ on a fixed disk. Use $W^{1,p}\hookrightarrow H^{1/2}$ there for $4/3<p<2$. Take $d_\ell=\phi_*-\phi_\ell$, a nonpositive multiple of $P$, and extend it by
$u_\ell=\gamma(t)e^{-t|D_z|}d_\ell$ where $|D_z|=\sqrt{-\Delta_\perp}$ and $\gamma$ is a nonnegative smooth cutoff equal to one near zero and vanishing near $H$. The Poisson kernel preserves the sign and the uniform $L^1$ bound on slices, and Fourier transformation gives a uniform $H^1$ bound. The trial $w=u_\ell$ makes $B=B_*^0$ at the wall. Since $F_\ell+u_\ell$ is a nonpositive multiple of $P$ supported away from the bottom in $s$, the active exponential is bounded by one and the other equals one. The bulk potential is bounded by a constant times $|F_\ell|+|u_\ell|$ there. The trace potential is fixed and integrable. Hence (6) is uniformly bounded above at this trial.

**Compactness.** Vertical Poincaré and the trace bound absorb both linear terms into half the gradient energy plus a constant. The nonnegative terms then bound $\|w\|_{H^1}$ and $\|B\|_2$ uniformly since $L\ge L(0)>0$. Distributional identification of $B$ under weak convergence and lower semicontinuity give the quadratic terms. Local compactness of the fields and traces and Fatou give the potential terms. Strict convexity of the gradient norm gives a unique, hence radial, minimizer. Smooth compact variations away from the bottom are admissible by domination of shifted exponentials, and yield (4). In particular with $e=v-d_\ell$,

$$
 -\Delta_\perp e=B-B_*^0,\qquad \|e\|_{H^2}\le C .
 \tag{7}
$$

The flux assertion with cutoff follows already from the first line of (4), the uniform $L^2$ bound for $\phi_\ell+v$ and $\|\Delta\zeta(\cdot/A)\|_2=O(A^{-1})$ where the derivatives act on the rescaled function.

**Separating the logarithm.** Write $w=u_\ell+b$. Its remaining top trace $e$ is uniformly bounded by (7). Convexity and the vector Kato inequality give

$$
 -\Delta |b|\le |f_\ell+\Delta u_\ell-\nabla V_s(F_\ell+u_\ell)| .
$$

This follows by testing against regularized unit vectors in the direction of $b$, initially away from the bottom. The right side is uniformly bounded in $L^2\cap L^\infty$. The Poisson extension is harmonic except where the vertical cutoff varies, a positive distance from the top. The sign and support used for the competitor bound the potential derivative in those norms. Comparison with the Dirichlet Poisson problem on the slab gives a uniform $L^\infty$ bound for $b$. For instance the Dirichlet heat semigroup on the interval sends constants to functions with integrable supremum norm in time, and the planar heat semigroup is a contraction. The comparison follows by the positive-part test with finite-energy cutoffs and the bottom trace zero.

On a fixed upper strip the actual $\Delta w$ is therefore uniformly bounded in $L^2\cap L^\infty$. For the $L^2$ estimate use the uniformly bounded derivatives of the exponentials along the segment adding the bounded $b$, and the $L^2$ estimate at $F_\ell+u_\ell$. The same reasoning gives a uniform $L^2\cap L^\infty$ bound for $\nabla W(\phi_*+e)$. Weak normal trace on the top gives $\|w_s(H)\|_{H^{-1/2}}\le C$ by integrating against an $H^1$ lifting in the strip. Thus $\|RB\|_{H^{-1/2}}\le C$. Since $R(k)\ge c k^2$ at high momentum, (7) improves to

$$
 \|B\|_{H^{3/2}}+\|e\|_{H^{7/2}}\le C .
 \tag{8}
$$

In particular two-dimensional Sobolev embedding bounds the field uniformly. The trace correction $e$ is bounded in $C^{2,\alpha}$ for each $0<\alpha<1/2$. Subtract its Poisson lift from $b$ and use odd reflection at the top for the remaining zero-trace Poisson equation with bounded right side. Local $W^{2,p}$ estimates with $p>3$ bound $b_s$ uniformly in a smaller top strip. This argument uses only bounded forcing, including near the ray.

## 4. Image term, regularity and energy

In the near-wall strip the derivative of the explicit lift is

$$
 \partial_s u_\ell=
 -P\left(\frac1{\sqrt{\rho^2+(t+\ell)^2}}
        -\frac1{\sqrt{\rho^2+(t+\ell_*)^2}}\right)+O(1).
 \tag{9}
$$

Indeed without the planar cutoff,
$d_\ell=-P\int_\ell^{\ell_*}(\rho^2+x^2)^{-1/2}dx$.
The Poisson extension replaces $x$ by $x+t$, by the Fourier transform $2\pi e^{-x k}/k$. Differentiation in $s=H-t$ gives (9). Removing the part outside the cutoff changes the derivative by a bounded amount on a smaller disk, by separation and the differentiated Poisson kernel. The bounded derivative of $b$ adds another $O(1)$. At $t=0$ this proves the second line of (5). At $t=\ell$, $w_s(0,a)=-P/(2\ell)+O(1)$. The explicit singular field has [regular part](W17-CORE.md)
$D/a-P/(4\ell)-w_s(0,a)$, proving the last line of (5).

For fixed $\ell>0$ the lift is smooth near the upper axis. The active exponential in the bulk potential has a Lipschitz zero at the source after removing the string, and is smooth across the open ray above it. Local elliptic estimates with the regular trace (8) give the same Dirac expansion and linearly vanishing winding link as in [the core calculation](W17-CORE.md). In particular at the top the active link vanishes, while the other is nonzero. The sigma-model target still reaches the singular stratum. The response norms in (2) are finite by (8), (4) and $R(k)=O(k^2\log k)$ at infinity.

Here are details concerning the ends of integration in the square identity. Near the bottom $u_\ell=F_\ell=0$ and $\Delta w=\nabla V_s(w)$. Subharmonicity of $|w|$ and comparison with the harmonic lift of the data at a small fixed height give $|w|=O(s)$ uniformly. The least eigenvalue of $s^2\nabla^2 V_s(0)$ is two. Hence for small $s$ both $|w|$ in the Kato inequality and $\|w(s)\|_2$ in the one-dimensional inequality have lower potential $3/(2s^2)$. For the norm differentiate twice and use Cauchy–Schwarz and planar integration by parts, with regularization at zero. Comparison with $s^{7/4}$ gives $O(s^{7/4})$ in both norms. Interior scaled elliptic estimates on dyadic bottom strips lose at most one power of $s$ per derivative up to order two in slice $L^2$ and supremum norm. For slice $L^2$ one may integrate the rescaled interior estimates on balls over their planar centres. The linear equation has coefficient $\int_0^1\nabla^2 V_s(\theta w)d\theta$, bounded with bounded first derivatives in rescaled units by the first interior estimate. Thus the quadratic bulk terms are integrable at the pole. The $D/s$ term pairs to zero with the bottom flux by horizontal cutoff and the rest of that surface term is $O(s^{1/2})$.

At each positive bottom cutoff the fields away from the compact core have square-integrable deviations and first derivatives as needed in the identity. This follows from the slab $H^1$ bound, the $L^2$ equation and ordinary $H^2$ estimates with the regular top trace for fixed $\ell$. Outer curls and the wall primitive can be integrated against planar cutoffs with bounded $L^2$ gradient supported on escaping annuli. Constant vacuum factors pair with $L^2$ tails tending to zero and products of two deviations have integrable tails. The upper angular pure gauge is removed in the outer frame. The small top circle has vanishing primitive by the fixed rank-one limit as in the original core proof. At the source the term to subtract is

$$
 S_\epsilon=\pi\|P\|^2/\epsilon+
               2\pi\langle P,\Phi_{\mathrm{reg}}\rangle+o(1).
$$

All the squares including (2) vanish. This proves the energy assertion with that subtraction. With just the divergent piece removed the finite scalar contribution instead has leading value $+\pi\|P\|^2/(2\ell)$, but that prescription does not cancel the regular scalar variation at the imposed defect.

## 5. Keeping the exact conformal logarithm

The infrared shift $M$ is dispensable. In particular the positive result including the square and all of (5) holds with the **unshifted** kernel

$$
 R(k)=r_0+\kappa k^2\log(k^2/\mu^2),\qquad
 r_0>\kappa\mu^2/\mathrm e .
 \tag{10}
$$

The bound is sharp for strict positivity of this function, since $x\log x$ has minimum $-1/\mathrm e$. The new constant is a local supersymmetric kinetic term, with undetermined coefficient. To use (6), choose $\varepsilon>0$ strictly below $\inf_{k>0} R(k)/k^2$, which is positive by both limits. Choose a smooth low-frequency cutoff $\theta$ equal to one near zero. Set

$$
 A(k)=\theta(k)(R(k)-\varepsilon k^2),\qquad
 L(k)=\theta(k)\varepsilon+(1-\theta(k))R(k)/k^2 .
$$

Take $0\le\theta\le1$. Then $R=A+k^2 L$, $A$ is bounded and nonnegative and $L\ge\varepsilon$. In (6) insert $A$ in place of $r_0$ in the last two pairings, using $\|A^{1/2}\nabla_\perp e\|_2^2/2$ and $\langle A B_*^0,v\rangle$. The derivative is still $RB$. All estimates and the positivity of (2) follow unchanged.

There is also an existence result for the **equations alone** with the pure conformal logarithm $r_0=M=0$. In that case a sufficient condition is

$$
 \frac{\kappa H\mu^4}{2\mathrm e}<1 .
 \tag{11}
$$

To see it, split $L=\kappa\log(k^2/\mu^2)=L_+-L_-$ into positive and negative parts and read the quadratic term in (6) as a signed form. The dangerous trace Hessian satisfies

$$
 \|L_-^{1/2}(-\Delta_\perp)v\|_2^2
 \le\frac{\kappa\mu^4}{2\mathrm e}\|v\|_2^2
 \le\frac{\kappa H\mu^4}{2\mathrm e}\|\partial_s w\|_2^2.
$$

Here $\max_{0<x<1} x^2\log(1/x)=1/(2\mathrm e)$. On $k\le\mu$ the transform of $B_\ell^0$ is uniformly bounded since $\phi_\ell$ is uniformly $L^1$ and the delta coefficient is fixed. The logarithm is locally integrable. Thus the linear and constant contributions from the negative part are bounded by $C(1+\|w\|_{H^1})$. The remaining quadratic Hessian after combination with the gradient is strictly positive by (11), hence weakly lower semicontinuous. The same trial gives an upper bound. The positive high-frequency part controls the $L^2$ norm of $B$ there, and on bounded frequencies this norm follows from the trace bound and the transform of $B_\ell^0$. The proof of (5) now applies. A signed response cannot be put into the positive inverse square (2). This last argument supplies a solution of (4) under (11), with no minimum claim for its physical energy.

### Stability of the field estimates under other moment responses

Suppose one has regular solutions of (4) with an additional term $\mathcal N$ on the left in its last line, and
$\|w\|_{H^1}+\|B\|_2\le C$ uniformly. If for every $\epsilon>0$ one has

$$
 \|\mathcal N\|_{H^{-1/2}}\le C_\epsilon+\epsilon\|B\|_{H^{3/2}},
$$

then (5) still holds. Indeed the argument through the weak normal trace estimate uses only the assumed bounds and the interior equation. In (8) absorb the last term by choosing $\epsilon$ small. For example a bounded-coefficient quadratic function of $B$ without derivatives obeys this estimate by $H^{1/2}\hookrightarrow L^4$ and
$\|B\|_{8/3}^2\le C\|B\|_2^{5/3}\|B\|_{H^{3/2}}^{1/3}$.
The estimate imposes no sign on such a perturbation. It does not by itself supply existence or either starting bound for the unknown nonlinear SCFT response.

## 6. The limit is still a magnetic defect

The wall limit can be taken in the equations. It does **not** give a smooth absorbed state in this family. Keep the projective patching of the incoming Dirac source, including the upper frame on the punctured wall. In the limit the lower frame covers the open slab and a change by $\exp(iP\theta)$ is required to use the regular wall frame. This is a limiting problem with a specified defect at the boundary.

**Limit theorem.** For (1) or (10) the fields $B_\ell$ converge in $H^s(\mathbb R^2)$ for every $s<3/2$ to a unique $B_{\mathrm{lim}}$. Use the continuous representative. Write $R_{\mathrm{dist}}=\sqrt{\rho^2+t^2}$ for distance to the boundary source. There is a single finite vector $C_*$ such that

$$
 \begin{aligned}
 \Phi_{\ell,\mathrm{reg}}(0,a)-P/(4\ell)&\longrightarrow C_* ,\\
 \Phi_\ell(H,0)-P/\ell&\longrightarrow C_* ,\\
 \Phi_{\mathrm{lim}}(s,z)&=P/R_{\mathrm{dist}}+C_*+O(R_{\mathrm{dist}}) .
 \end{aligned}\tag{12}
$$

In the last line the remainder has bounded gradient in the interior near the source. With the hemisphere normal pointing away from the source,

$$
 \lim_{\epsilon\downarrow0}\int_{S^2_{\epsilon,-}} B_{\mathrm{bulk}}\cdot n=2\pi P,\qquad
 \int_{|z|\le\epsilon} B_{\mathrm{lim}}\,d^2z=O(\epsilon^2).
 \tag{13}
$$

The first expression is in the diagonal frame of the ansatz. Thus a bounded outgoing density at the wall is compatible with an unsmoothed half-space monopole. The two fluxes in (13) measure different surfaces.

**Convergence proof.** In (6) use $w=u_\ell+b$ and $e=b(H)$ as above. Then the total wall argument is $\phi_*+e$, the flux is $B_*^0-\Delta_\perp e$, and the quadratic boundary terms in $b$ are independent of $\ell$, up to additive constants. Set $F_0=f_0=\phi_0=0$ in the notation of this note and take $u_0$ to be the cut-off Poisson extension of $\phi_*$. The limit flux is defined by the same reference formula, equivalently $2\pi P\delta_0-\Delta_\perp w_0(H)$. In particular $B^0_0$ by itself is not a trial in the form domain. The reference trial $b=0$ still works. The proof of existence and the bounds through (8) apply verbatim to the translated variable with this trial. Variations of $b$ leave the prescribed logarithmic coefficient fixed.

In fact $\phi_\ell\to0$ in $H^{1/2}$ by dominated convergence in the $W^{1,p}$ estimate. Thus $u_\ell\to u_0$ in $H^1$. Also $F_\ell\to0$ and $f_\ell\to0$ in $L^2$ by the cutoff support and the logarithmic majorant for $F_\ell$. Compare the translated functionals on the two minimizers $b_\ell,b_0$. Their difference tends to zero on both, after subtracting constants. For the nonlinear term this follows by the mean value integral and the uniform $L^2$ bound for $\nabla V_s$ along the segment between $F_\ell+u_\ell+b$ and $u_0+b$ on the support of the change. That support stays away from the bottom and both base fields are nonpositive multiples of $P$. The two remainders $b$ are uniformly bounded in $L^\infty\cap H^1$. All trace potentials are identical as functions of $e$. Uniform strict convexity now gives $b_\ell\to b_0$ in $H^1$ and $B_\ell\to B_{\mathrm{lim}}$ in $L^2$ by the positive $L$ term. For example compare the value at the midpoint to the average of the two values and use minimality. Interpolation with (8) proves the claimed convergence of the flux and $e_\ell\to e_0$ in each $H^s$ with $s<7/2$. The local estimates after (8) give $C^1$ convergence of $b_\ell$ on compact subsets up to the top by compactness and uniqueness. These arguments concern the solutions of (4), without varying the singularity class.

**Near the boundary source.** In a small half-ball the uncut lift at zero separation is

$$
 -P\int_0^{\ell_*}\frac{dx}{\sqrt{\rho^2+(t+x)^2}}
    =P\log(t+R_{\mathrm{dist}})-
      P\log\big(t+\ell_*+\sqrt{\rho^2+(t+\ell_*)^2}\big).
$$

The correction from the planar cutoff is smooth there with derivatives converging from positive separation. The active bulk exponential is a regular bounded factor times $(t+R_{\mathrm{dist}})^2$. The other root annihilates $P$. Thus the bulk forcing for the remainder is locally Hölder, and the upper trace $e_0$ is $C^{2,\alpha}$ by (8). Boundary Schauder estimates give a $C^{2,\alpha}$ remainder in $h_{\mathrm{lim}}$ after subtracting $P\log(t+R_{\mathrm{dist}})$, for some $\alpha>0$. Since $\partial_t\log(t+R_{\mathrm{dist}})=1/R_{\mathrm{dist}}$, this gives the third line of (12). At positive separation (9) contributes $P/(2\ell)$ to $-w_s(0,a)$ and $P/\ell$ to $-w_s(H,0)$ from the lower integration endpoint. The former is combined with the original $-P/(4\ell)$ in the regular scalar. The terms from the upper endpoint, the cutoff, $D/s$ and $b_s$ have the same finite limit in all three expressions. This proves (12).

The commutator term $[X,X^\dagger]/2$ stays bounded. The bulk BPS equation therefore gives a radial field of strength $P/R_{\mathrm{dist}}^2$ plus a bounded remainder. This proves (13) by integration and (8). It also gives the hemisphere surface term

$$
 S_{\epsilon,-}=\frac{2\pi\|P\|^2}{\epsilon}
                 +2\pi\langle P,C_*\rangle+o(1).
$$

Its divergent coefficient is twice the interior full-sphere coefficient. Its finite part agrees with the limit of the interior finite part **after** removing the image contribution $\pi\|P\|^2/(2\ell)$. This comparison uses the specified field and surface terms. It gives no identification of a microscopic subtraction across the change of source type.

A removal of the singularity by ordinary smooth gauge and scalar fields on the closed half-ball would have bounded gauge-invariant scalar norm and vanishing flux in this regular small-surface limit. The scalar norm in (12) already excludes such a removal by a regular gauge transformation. The limit says nothing about a transition in which other degrees of freedom take over the magnetic charge or the boundary framing changes.

## 7. Scope of the conclusion

The logarithm on an imposed concentrating test profile in [the parent calculation](W17-BOUNDARY-WARD.md) and the $1/\ell$ trace in (5) concern different fields. Solving the boundary equation changes the profile. In fact the proof uses positivity of $L$, enough high-momentum growth for (8), and sufficient regularity of the reference profile. The sign change of the image term is not specific to the numerical value of the parent anomaly coefficient.

The result supplies a zero of a static sum of squares with nonlocal wall response. There is no derivation here of the full gauged generating functional on the Higgs branch, of its nonlinear terms at unit flux, of the intrinsic tensor state, or of a finite microscopic rest energy. The imposed source still has a Dirac singularity and the zero does not describe its removal. The comparison of incoming and absorbed states and the stability of the oppositely wrapped pair remain open.

AI-generated research note. Internal checks only.

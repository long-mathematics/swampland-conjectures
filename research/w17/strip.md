# A local strip criterion for survival of the order-five phase

**29 December 2026.** The three analytic hypotheses of [the phase transport theorem](eta-flow.md#1-the-invariant) follow from a set of local spin and sewing conditions. The main point is to vary the distance between two boundaries by stretching only the bulk in the middle. The insertion then has controlled normalization even if the boundary couplings are running strongly. We give a separate argument controlling the boundary state at one fixed aspect ratio during an entire flow.

This is a conditional result for a compact internal worldsheet theory. It makes explicit the hypotheses on the spin module, bulk dilation and reflection. These must be checked for any proposed tachyon flow before applying the conclusion to it.

## 1. Bounding an evolved boundary state

Let the closed NS Hamiltonian on a circle of circumference $\beta$ be $(2\pi/\beta)(D-c/12)$ with $D=L_0+\bar L_0$ and $c$ the chiral central charge. Let $B_\beta$ denote a physical boundary state at that circumference with positive vacuum component $z(\beta)$. Consider
$$
 Z_{BB}(L,\beta)=\langle B_\beta|e^{-2\pi u(D-c/12)}|B_\beta\rangle,
 \qquad u=L/\beta,\qquad a=\pi c/6 .
$$
Assume the diagonal spin structure is an ordinary thermal trace, so $(1-\beta\partial_\beta|_L)\log Z_{BB}\ge0$. Define
$$
 A(\beta,u)=\log Z_{BB}-2\log z(\beta)-au\ge0,\qquad
 s(\beta)=(1-\beta\partial_\beta)\log z(\beta) .
$$
Assume differentiability, a uniform upper bound $s\le s_*$, and bounded $A$ near $\beta=0$ for each fixed positive $u$. A conformal ultraviolet limit and the [boundary entropy gradient formula](https://arxiv.org/abs/hep-th/0312197v2) motivate the last two hypotheses.

We use one reflection estimate
$$
                      A\le C_0+C_1\langle D\rangle,\qquad
          \psi=\frac{e^{-\pi u D}|B_\beta\rangle}
                      {\|e^{-\pi u D}|B_\beta\rangle\|},            \tag{1}
$$
where the expectation is in $\psi$. The constants are independent of $\beta,u$. We recall sufficient conditions below. In particular this does not assume a lower bound for $z$.

**Bound.** At any fixed $u_*>C_1/(2\pi)$,
$$
             \|e^{-\pi u_* (D-c/12)}|B_\beta\rangle\|
                        \le C_* z(\beta)\qquad(0<\beta<\infty).      \tag{2}
$$
Indeed $A_u=-2\pi\langle D\rangle$. Differentiating the thermal trace at fixed length gives
$$
 0\le 2s+2au+A-\partial_{\log\beta}|_u A+uA_u .
$$
For $p=2\pi u_*/C_1>1$ it follows that
$$
                  \partial_{\log\beta}|_{u_*} A
             \le 2s_*+2au_*+pC_0-(p-1) A .                        \tag{3}
$$
Here take $C_1>0$, enlarging it if necessary. Integrate from the ultraviolet. The bounded initial term dies as the starting value of $\log\beta$ tends to $-\infty$. This bounds $A$ from above and proves (2). The choice of a **strictly larger** aspect ratio than the cancellation point in (3) is what gives a uniform estimate on the norm.

**Reflection input.** The following is the part of [Kusuki, (11)–(21)](https://arxiv.org/pdf/2612.21074v1) that we need. That argument treats a bosonic bulk. Here require the indicated reflection and sewing on even NS states with compatible bounding circles. Take a fixed round pair of pants $P$ in the unit disk with two mirror holes, normalized by $P(0,0)=|0\rangle$ for vacuum inputs. Require a finite Hilbert tensor norm $K$, and that sewing against the normalized half-cylinder state gives a positive kernel by time reflection across the diameter. Thus for a unit even state $v$
$$
       |\langle\psi|P(0,v)\rangle|^2
          \le \langle\psi|0\rangle\,\langle\psi|P(\Theta v,v)\rangle
          \le e^{-A/2}K .
$$
Here $\Theta$ denotes time reflection, with phases fixed by the positive vacuum overlap. This Cauchy–Schwarz step uses the ordinary positive cut, with no spin sign on the cut. Filling one hole leaves an annulus. Choose the other local coordinate so that $P(0,v)=U e^{-\ell D}v$ for a fixed disk Möbius unitary $U$ and $\ell>0$. Take $v=U^\dagger\psi$. Rotation invariance of the boundary and the even vacuum spin structure are used here. The expectation of $UDU^\dagger$ equals $\lambda\langle D\rangle$ for fixed $\lambda>0$, since the other terms in the global conformal transformation carry nonzero angular spin. Jensen's inequality gives
$$
               e^{-2\ell\lambda\langle D\rangle}\le e^{-A/2}K .
$$
This yields (1) with $C_0=2\log K$, $C_1=4\ell\lambda$. No estimate by a particular replica surface is needed. These sufficient conditions concern only fixed bulk shapes and positivity with one physical boundary.

## 2. A trace with one unpaired fermion

Use the internal Ramond space of [the odd measurement](eta-flow.md). Its oriented module must be realized so that adjoining an auxiliary real zero mode to the probe gives a graded space with the following representation. Write $X,Y,Z$ for the Pauli matrices, in that order. Even observables act as $E\otimes1$, odd ones as $O\otimes X$, the auxiliary mode as $\chi=1\otimes Y$ and grading as $1\otimes Z$. Then
$$
       \operatorname{Tr}_{\rm or}(Oe^{-\beta H})
        =\frac1{2i}\operatorname{Str}_{\rm gr}
                       ((O\otimes X)\chi e^{-\beta H\otimes1}).     \tag{4}
$$
This is the identity $\operatorname{Tr}(ZXY)=2i$. The auxiliary mode anticommutes with odd operators. The factor of two counts the two opposite choices of irreducible Clifford representation, and the insertion takes their oriented difference. An ordinary trace of $O\otimes X$ on the doubled module would vanish. A decoupled probe zero mode and the indicated identification are part of the model. Formula (4) alone does not make a formal odd trace a physical coupling.

Assume ordinary open and closed spin sewing as follows.

* The ungraded thermal sum on the doubled space propagates in NS–NS. Self-overlap norms of the required NS caps obey (2) for $B$ and the constant analogue for the fixed conformal probe $P$.
* The supertrace in (4) propagates in RR, with the zero mode attached to the probe. Norms of RR caps after length $u_*\beta/2$ obey (2) as well, allowing a different constant. This follows if their reflected self-overlaps are open traces with parity and at most bounded zero-mode insertions in sectors bounded by the ordinary thermal trace used in (2). Indeed the absolute trace of a bounded sign insertion is bounded by its operator norm times the positive trace. At the fixed probe one only needs finiteness at this aspect ratio.
* A local insertion of the boundary part of the supercharge, with a positive closed collar, prepares a finite vector with locally bounded norm on every compact interval of positive $\beta$. This requirement has no uniformity at zero temperature.

For spin consistency and the distinction between a formal multiplicity and a free Majorana factor compare [Ebisu and Watanabe](https://arxiv.org/abs/2103.01101v2). In using the first two items all numerical normalization factors must be fixed independent of scale.

## 3. The displacement of a boundary at fixed dynamics

Let $D_L$ again denote the **open supercharge**, with no central term in $H_L=D_L^2$. Use a spatial metric $f(x)^2 dx^2$ agreeing with the original metric on both boundary collars. Vary $f$ by $\dot f$ supported in the middle and of integral one at $f=1$. Assume the bulk current is the free supercurrent of the toroidal theory, that this deformation keeps the two local boundary actions fixed in canonical variables and that the differentiated traces admit the local field calculation below. In particular no change of a boundary Wilson parameter or of the domain at an endpoint is made.

For free scalars let $\mathcal P$ be the canonical momentum density with the constant two-form term removed. The chiral derivatives are proportional to $(\mathcal P\pm\partial_x X)/f$ in orthonormal coordinates. Use fermions normalized per coordinate interval, so their orthonormal fields contribute $f^{-1/2}$. The spatial measure is $f\,dx$. Thus the bulk supercharge integrand in these variables is $f^{-1/2}\rho(x)\,dx$, with $\rho$ the original sum of chiral supercurrents. The current is a product of a boson derivative and a fermion with no singular mutual contraction. The discrete chiral action preserves this product. Hence, up to commutators from unitary changes of frame that vanish in the differentiated trace,
$$
                     \partial_L D_L=-\tfrac12\int \dot f(x)\rho(x)\,dx .       \tag{5}
$$
For the split of the supercharge into bulk and boundary terms compare [Friedan and Konechny, (2.9)–(2.20) and §2.4](https://arxiv.org/pdf/0810.0611v1). The use of canonical transport for a change of strip width is an additional local input. It is important that the full $D_L$ may have boundary terms, even when (5) has none.

The supertrace in (4) with $\rho(x)$ is independent of the Euclidean time of insertion. Equivalently average it around the temporal circle. On exchanging channels the averaged bulk operator is $\beta^{-3/2}$ times a fixed linear combination of the two Ramond supercurrent zero modes, up to coordinate normalization. Each current is chiral of weight $3/2$ and the spatial average on the closed circle retains only the zero mode. It commutes with
$$
             J=L_0+\bar L_0-c/12
$$
and has norm at most $C\sqrt E$ on a $J=E$ subspace, by the two chiral Ramond squares. Consequently the insertion is independent of its position between the caps. Assume the propagated RR spectrum has $J\ge\Delta>0$. If one uses spin-matched caps in the free order-five island, $\Delta=2/5$ works by [the gap calculation](eta-flow.md#3-which-channel-has-to-be-gapped). For boundary insertions that do not conserve angular momentum a positive smaller gap suffices. There is no RR ground of either matching spin at zero momentum in the projected theory.

For $u=L/\beta\ge u_0=u_*+1$ consume $u_*\beta/2$ at each end. The norm factor on what remains is bounded by
$$
       \sup_{E\ge\Delta}\sqrt E\,e^{-2\pi(u-u_*)E}
                        \le C_\Delta e^{-\pi\Delta(u-u_*)}.
$$
Equations (2), (4) and (5) therefore bound the width trace by $C\beta^{-3/2} z(\beta)e^{-\pi\Delta u}$. The fixed probe factor is absorbed in $C$. For the trace of $D_L$ itself there is an extra factor of $L$ on the bulk insertion, and at most two cap insertions as in §2. Each term tends to zero at large $L$ locally uniformly for positive $\beta$. In evaluating the bulk term one can place the averaged current anywhere strictly between the caps, since it commutes with propagation. Contact terms supported at an endpoint belong to the cap terms. Finally at the fixed $u_0$, the NS mixed overlap is bounded by $C z(\beta)$ by Cauchy–Schwarz and (2). These are precisely [the three phase hypotheses](eta-flow.md#1-the-invariant).

Under these assumptions a change of the internal boundary couplings under scale evolution cannot take the nonzero ultraviolet phase to an empty strip. This still allows a change to a different boundary condition of the same phase, loss of the assumed factorization with external fields or a failure of the oriented pairing itself. No physical confinement statement has been derived from a lower bound on $z$ alone. The [checks](checks/strip.py) verify the algebra of the auxiliary fermion, both metric and thermodynamic derivatives and the current norm inequality.

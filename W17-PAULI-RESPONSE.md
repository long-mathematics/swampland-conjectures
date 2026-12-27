# W17 · Nonlinear hypermultiplet response through the unit-flux threshold

27 December 2026 · [Wall spectrum](W17-BOUNDARY.md) · [Interacting parent](W17-NONLINEAR-RESPONSE.md) · [Audit](W17-TRANSFER-AUDIT.md)

**Microscopic calculation in a specified sector.** Take a free massless six-dimensional hypermultiplet in a smooth radial background preserving the four common supersymmetries. We compute its auxiliary one-point function at exterior points to all orders in the background. A fractional holonomy gives a cubic depending on the fractional flux. A nonzero integer flux instead gives a logarithmic response with a calculable core-dependent length. In particular a trivial holonomy at infinity need not give the vacuum response at finite distance.

This is the free determinant in an external field. The tensor-branch application freezes the colour connection. The Higgs-branch application uses free tangent fields and specifies the lift on the open plane. The two calculations have distinct spectra. For related methods see [Bianchi et al., §§2–4](https://arxiv.org/abs/2104.01220) on singular monodromy defects, [Borg and Pulé](https://web.ma.utexas.edu/mp_arc/c/03/03-189.pdf) on Pauli regularizations and [Kovařík](https://arxiv.org/abs/2103.08262) on the flux dependence of two-dimensional threshold resolvents.

## 1. The observable

Let $A=t a(r)d\theta$, with $a$ smooth, regular at the origin ($a=O(r^2)$), $a=1$ for $r\ge R$. No monotonicity is needed. For a weight of charge $q$ write $\alpha=|qt|$. Use the real auxiliary convention $Y_3=\eta F_{12}$, $\eta=\pm1$, of [the current note](W17-BOUNDARY-WARD.md). Allow the probe generator to have weight $b$, possibly different from $q$. Its moment is the derivative of $W=-\log Z$ with respect to that auxiliary component. At $r>R$ it is

$$
 \begin{aligned}
 H_\mp&=(-i\nabla-\alpha a\,d\theta)^2\mp\alpha a'(r)/r,\\
 \mathcal M_b(r)&=-\eta b\,\operatorname{sgn}(qt)
 \int\frac{d^4p}{(2\pi)^4}
 \left[(H_-+p^2)^{-1}-(H_++p^2)^{-1}\right](r,r).
 \end{aligned}
 \tag{1}
$$

Indeed the two complex scalars have opposite moment insertions. Conjugate the second charge so the two covariant Laplacians agree. Reversing the flux exchanges the attractive and repulsive signs, after conjugation. The fermion has no auxiliary insertion. The diagonal difference is formed before removing the point splitting. Local source counterterms have no support here. At zero flux the moment is zero.

Let $\nu=\alpha-\lfloor\alpha\rfloor$. For fixed noninteger flux,

$$
 \boxed{\quad
 \lim_{r/R\to\infty} r^4\mathcal M_b(r)
 =-\frac{\eta b\,\operatorname{sgn}(qt)}{24\pi^3}\,\nu(1-\nu^2).
 \quad}
 \tag{2}
$$

At $\alpha=N\in\mathbb Z_{>0}$ set

$$
 w(\rho)=\rho^{N-1}
 \exp\left(N\int_\rho^1 a(Rv)\frac{dv}{v}\right),\qquad
 d_*=\int_0^1 \rho w(\rho)^2\,d\rho,\qquad R_*=R e^{-d_*}.
$$

Then, with $L_*=\log(r/R_*)$,

$$
 \boxed{\quad
 r^4\mathcal M_b(r)=-\frac{\eta b\,\operatorname{sgn}(qt)}{16\pi^3}
       \left(\frac1{L_*}+O(L_*^{-3})\right).
 \quad}
 \tag{3}
$$

In particular the coefficient at second order in $1/\log(r/R)$ records the shape of the core. Taking a larger exterior matching radius $R'$ adds $\log(R'/R)$ to $d_*$ since the normalized zero mode is proportional to $1/r$ outside. Thus $R_*$ is invariant.

## 2. Matching and the fractional case

In partial wave $m\in\mathbb Z$ put $l=|m-\alpha|$, $x=|p|R$, $y=|p|r$. Let $D_\mp(x)$ be the logarithmic derivative $Rv'(R)/v(R)$ of the regular homogeneous interior solution at the matching circle for $H_\mp+p^2$. The radial Green kernel uses measure $r\,dr$. Matching to $I_l+cK_l$ and $K_l$ on the exterior gives

$$
 c_\mp(x)=\frac{x I_l'(x)-D_\mp(x)I_l(x)}
                       {D_\mp(x)K_l(x)-xK_l'(x)},\qquad
 \mathcal G(y,x)=\sum_{m\in\mathbb Z}(c_-(x)-c_+(x)) K_l(y)^2.
 \tag{4}
$$

The common $I_lK_l$ cancels. The angular density is $1/(2\pi)$ and the four-momentum radial density is $p^3dp/(8\pi^2)$. Thus $r^4\mathcal M_b$ equals $-\eta b\,\operatorname{sgn}(qt)/(16\pi^3)$ times $\int_0^\infty y^3\mathcal G(y,yR/r)\,dy$. This is also an exact exterior formula at finite $r>R$.

Normalize $v(R)=1$. Completing the radial Pauli square in the interior gives

$$
 D_\mp(x)=\pm(m-\alpha)+
 \int_0^R\left[\left|v'\mp\frac{m-\alpha a}{r}v\right|^2+
                |p|^2|v|^2\right]r\,dr ,
 \tag{5}
$$

with upper signs for $H_-$. The term at zero vanishes by regularity. In particular there is no zero Dirichlet solution, since a first-order zero mode vanishing at $R$ vanishes identically. The regular solutions depend analytically on $x^2$ near zero by the radial initial value equation after factoring out $r^{|m|}$, or by the Dirichlet resolvent. At $x=0$ equality in the lower bound in (5) holds precisely for $m\ge0$ for $H_-$ and $m\le0$ for $H_+$. In all cases $D\ge-l$.

The Wronskian shows that $c$ decreases as $D$ increases, with bounds

$$
 -I_l(x)/K_l(x)\le c(x)\le I_{l-1}(x)/K_{l-1}(x).
 \tag{6}
$$

For $l>0$ a limit other than zero requires $D(0)=-l$ and $l<1$. In that range replacing $D$ by $-l$ costs $o(1)$, since the correction in the denominator relative to $xK_{l-1}$ is $O(x^{2-2l})$. Only $H_-$ at $m=\lfloor\alpha\rfloor$ qualifies. There $I_{\nu-1}/K_{\nu-1}$ tends to $2\sin(\pi\nu)/\pi$. For $l=0,1$ both bounds in (6) tend to zero.

Here are bounds justifying passage through the sum and integral. For $b_0>0$, $I_{b_0}(x)K_{b_0}(x)\le1/(2b_0)$ by comparing the positive radial Green function to the zero-energy kernel $(r_</r_>)^{b_0}/(2b_0)$, where $r_<,r_>$ denote the smaller and larger radius. For $x\le y$,
$K_{b_0}(y)/K_{b_0}(x)\le\min((x/y)^{b_0},e^{x-y})$
by the derivative recurrence and the integral representation. For $l\ge3/2$,
$K_l(y)/K_{l-1}(y)\le1+2(l-1)/y$ by recurrence and monotonicity in the absolute order. Apply these to (6), using the product of the two ratio bounds for a squared ratio. For $r\ge2R$ the resulting bound on $|c| K_l(y)^2$ is a constant times

$$
 2^{1-l} e^{-y/2}(1+l/y)^2/(l-1).
$$

This is summable and integrable against $y^3dy$. For the finitely many lower orders use the increasing ratios in (6) at $x=y/2$ in absolute value, using $I_{-b_0}/K_{b_0}=I_{b_0}/K_{b_0}+2\sin(\pi b_0)/\pi$ for $0<b_0<1$. The small-argument and large-argument expansions give integrability. For any fixed $r>R$ use $R/r$ in place of $1/2$ in the ratio estimates. Finally

$$
 \int_0^\infty y^3K_\nu(y)^2dy
 =\frac{\Gamma(2+\nu)\Gamma(2-\nu)}{3}
 =\frac{\pi\nu(1-\nu^2)}{3\sin(\pi\nu)} .
$$

This proves (2), including the contributions of all other angular modes in the error.

## 3. Integer flux and the core length

At $m=N-1$ the regular $H_-$ zero mode is precisely $w$ in the scaled coordinate $\rho=r/R$. The radial Green identity, differentiating in $x^2$ with unit boundary value, gives $D_-=-1+d_*x^2+O(x^4)$. At $m=N$ the $H_+$ zero solution is proportional to

$$
 \frac{1}{\rho w(\rho)}\int_0^\rho v w(v)^2\,dv .
$$

Substitution in the first-order pair verifies regularity and its equation, and $(\rho w)'(1)=0$. Thus $D_+(0)=1/d_*$. These are two different angular waves of the same factorization. Write $L(x)=\log(2/x)-\gamma_{\mathrm E}$. The order-one and order-zero expansions in (4) now give, respectively,

$$
 \begin{aligned}
 (c_--c_+)_{N-1}&=\frac{1}{L(x)+d_*}+O(x^2(1+|\log x|)^2),\\
 (c_--c_+)_{N}&=\frac{1}{L(x)+d_*}+O(x^2(1+|\log x|)^2).
 \end{aligned}
$$

In the first line the singular denominator is $xK_0+d_*x^2K_1+O(x^4 K_1)$. In the second line it is the negative $c_+$ that contributes. The other $l=1$ wave has neither attractive equality at $D=-1$, giving $O(x^2)$. For $l\ge2$ retain the factor $(R/r)^{l-1}$ in the summable bound above.

Split the integral at $y=(r/R)^{1/2}$. Above the split the exponential estimates apply. Below it the denominators grow at least as half the large logarithm up to a constant. Expand their inverses through second order in $1/L_*$, with remainder bounded by a constant times $(1+|\log y|)^2/L_*^3$. The two identities needed are

$$
 \begin{aligned}
 \int_0^\infty y^3(K_1^2+K_0^2)(y)\,dy&=1,\\
 \int_0^\infty y^3(K_1^2+K_0^2)(y)
       [\log(2/y)-\gamma_{\mathrm E}]\,dy&=0 .
 \end{aligned}
$$

For the second, differentiate the squared Bessel integral in [the energy calculation, §3](W17-TRANSFER-ENERGY.md) with orders one and zero at $s=4$. Their normalized log means are $\log2-\gamma_{\mathrm E}-1/12$ and $\log2-\gamma_{\mathrm E}+1/6$, with weights $2/3,1/3$. The cancellation proves (3). Dropping either exceptional wave would give both a wrong coefficient and a wrong inferred core length.

## 4. Two W17 applications

**A. Free transverse spectrum with only the nine-block connection.** Use $b=q$ the eigenvalue of $P_9=(2,2,2,-1^6)/3$ on the hypermultiplets $2\mathbf9+\Lambda^2\mathbf9$ in [the slice calculation](W17-BOUNDARY.md). This is an open-plane probe, with no compensating centre holonomy. The absolute weights $1/3,2/3,4/3$ have multiplicities $30,21,3$. Their second and fourth sums are $18$ and $14$. For $t>0$ the coefficient of $-\eta/(24\pi^3r^4)$ is

$$
 \sum_q |q|\{|q|t\}(1-\{|q|t\}^2)
 =\begin{cases}
 18t-14t^3 & 0<t<3/4,\\
 28/3 & t=1 ,
 \end{cases}
$$

where braces indicate fractional parts. At unit strength this is $14/27$ of the linear extrapolation. Continuing the small-flux cubic to one gives $4$, which is also incorrect. Three components have crossed an integral threshold. Pairing the nine-block with a discrete lift can change the available exterior modes, so this is not the response of an arbitrary compact projective bundle.

**B. Tensor-branch hypers on the jointly lifted flux.** In [the joint circle](W17-BOUNDARY-WARD.md) take weights $q=P_c+P_{12}$ in $(\mathbf3_c,\mathbf{12})$ with $P_c=(1,1,-2)/3$ and $P_{12}=P_9\oplus P_7$. Give both connections the same smooth profile. There are eight weights of each sign of unit charge and twenty neutral weights. For the **flavour** derivative $b=P_{12}$,

$$
 \sum bq=3\operatorname{tr}_{12}P_{12}^2=8
$$

with $6$ from $P_9$ and $2$ from $P_7$. For $0<t<1$ we get $8(t-t^3)$ in the same units as A. At $t=1$ every charged component is critical and the combined response is

$$
 \boxed{\quad \mathcal M_{12}^{\mathrm{hyper}}(r)
   =-\frac{\eta}{2\pi^3 r^4}
       \left(\frac1{\log(r/R_*)}+O(\log^{-3}(r/R_*))\right).\quad}
 \tag{7}
$$

Here $d_*$ is computed with $N=1$. Neutral components vanish for the common profile. All signs reverse with winding. The response on this tensor branch has no constant $r^{-4}$ term at unit flux. The log survives despite trivial exterior holonomy for the hypers. This is a concrete failure of a uniform extrapolation from a small-source quadratic action.

For an additional check take a uniform magnetic field on the entire plane. In each charged scalar pair the spectra differ by one Landau level, so the diagonal heat-kernel difference is $|qtB|/(2\pi)$ at every proper time, where $B$ is the field at unit strength. The moment then has only the linear local term proportional to $\int d^4p/p^2$ in this free calculation. This explains why a local power of the constant field cannot reproduce the exterior response.

**Limit of the inference.** B is the matter determinant with a fixed colour flux. Integrating the colour connection, the tensor and the boundary state at strong coupling can change (7). A has a different symmetry realization. Their difference cannot be used as an interpolation between phases. The [parent calculation](W17-NONLINEAR-RESPONSE.md) identifies the extra anomaly and matching assumptions needed to turn a monodromy calculation into a statement at the interacting point.

AI-generated research note. Internal checks only.

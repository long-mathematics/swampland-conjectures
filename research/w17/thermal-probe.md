# What a charged particle can do at a dilaton neck

Use the [conventions and spherical constrained solutions](dilaton-neck.md) with $a>0$, matching in the Einstein frame. Keep the two boundary temperatures equal. Take a species whose local mass for charge $q>0$ is

$$
m_q(\phi)=\mu q\Phi_e e^{-a\phi/2},\qquad \mu>1 .
$$

At any constant asymptotic scalar it lies strictly on the heavy side of the two-derivative extremal bound. For $a^2=2/d$ it has constant mass in the string frame. The existence of this species in a quantum gravity theory is not assumed.

Three facts distinguish two possible tests.

1. A finite interval of these heavy probes passes the negative wrapped-action test on **every** classically enhanced spherical saddle of the preceding note.
2. Near the extremal comparison this effect also occurs for exact static charged dust shells, including their gravitational backreaction. The comparison keeps the central flux fixed and allows charge to enter from a reservoir.
3. At fixed total boundary charge, adding any finite number of stationary spherical shells of this type instead **raises** the action compared with the unique empty solution at the same constraint volume.

The first test adapts [Di Ubaldo, Iliesiu and Maskalaniec, (5.63)–(5.67) and footnote 26](https://arxiv.org/pdf/2611.33415v1) to a dynamical scalar. The strict interval comes from $h_c>0$ at $a>0$. The Einstein–Maxwell limit has $h_c=0$. There is no implication that the resulting grand canonical sum converges or that these shells dominate it.

## 1. A balanced pair of probes

Consider one wrapped probe in each exterior with opposite charges in the common orientation. Both increase the magnitude of the respective outward boundary flux by $q$. The flux through the middle is unchanged. Work to first order in $q/Q$ and omit kinetic motion, degeneracy factors and determinants.

Write $x=H^{-1}\in[z,1]$ on one half. The mass term per unit $\beta$ is $m_q e^U=\mu q\Phi_e x$. The electric term can be obtained without choosing the constant part of the potential. After Gauss reduction the fixed-flux electric energy density in $u$ is $Q(u)^2/(2\Omega H^2)$. Indeed the physical field is $Q e^{-a\phi}/(\Omega R^d)$ and the radial proper length is $e^U R^d|du|$. The flux is increased only from infinity to the probe. The first derivative gives the drop

$$
\frac Q\Omega\int_0^u\frac{du'}{H^2}
=\Phi_e\left(E-\frac{H'}{\lambda H}\right)
=\Phi_e\left(E-\sqrt{x^2+(h^2-1)z^2}\right),
$$

since $(H'/H)'=-\lambda^2/H^2$. Metric and scalar variations have zero first variation on the constrained saddle at fixed $\zeta,\beta,\phi_\infty$. The same linear coefficient follows for a localized source from spherical symmetry. Including the chemical work on both boundaries gives the signed cost per $2\beta q\Phi_e$,

$$
 V(x)-\frac{\Phi}{\Phi_e},\qquad
 V(x)=E+\mu x-\sqrt{x^2+(h^2-1)z^2}.
$$

In particular $V(1)=\mu$. Interior negative costs are possible even when the asymptotic cost is strictly positive.

## 2. Sharp threshold for the sign test

Call a saddle enhanced when $\Phi/\Phi_e>\mathcal A=E+K h z$, with $K=(d-\alpha)/\alpha$. At the lower endpoint of this open range a nonpositive cost somewhere is equivalent to

$$
\mu\le M(h)=\max_{z\le t\le1}
\left[\sqrt{1-(1-h^2)t^2}+Kht\right],
\qquad t=z/x .
$$

One finds

$$
 M(h)=
 \begin{cases}
 \sqrt{1+K^2 h^2/(1-h^2)} & (1+K)h^2\le 1,\\
 (1+K)h & (1+K)h^2\ge 1 .
 \end{cases}
$$

For $h<1$ the objective is strictly concave. In the first case the critical point is

$$
t_*=\frac{Kh}{\sqrt{(1-h^2)(1+(K^2-1)h^2)}} .
$$

It is above the lower endpoint. Indeed $z\le ph/\sqrt{1+(d^2-1)h^2}$, and $t_*$ increases with $K\ge p$ at fixed $h<1$. The bound follows already at $K=p$. In the second case the derivative at one is nonnegative for $h<1$, and for $h\ge1$ the objective is increasing.

Thus $M$ is continuous and strictly increasing. The sharp universal threshold is

$$
\boxed{\ \mu_c=M(h_c)>1.\ }
$$

Every $1<\mu\le\mu_c$ has a strictly negative cost somewhere for every enhanced solution. A negative cost at the joining sphere also gives negative costs strictly outside it. For $\mu>\mu_c$ choose $h$ just above $h_c$ with $M(h)<\mu$ and then $\Phi/\Phi_e$ just above $\mathcal A$. Compactness gives strictly positive costs at all radii. This is a sharp statement about the sign of the static test.

For $a^2=2/d$ the following open intervals are certified by [rational enclosures](checks/dilaton_neck.py) of the trigonometric integrals for $v,v_0$.

| $D$ | $h_c$ | $\mu_c$ |
|---|---|---|
| 4 | $(0.26967778993,0.26967778994)$ | $(1.3060896548,1.3060896549)$ |
| 5 | $(0.10771869639,0.10771869640)$ | $(1.0694902080,1.0694902081)$ |
| 6 | $(0.05774889478,0.05774889479)$ | $(1.0309375377,1.0309375378)$ |
| 10 | $(0.01338522298,0.01338522299)$ | $(1.0059233627,1.0059233628)$ |

## 3. Exactly stationary matter

For this section the matter is pressureless charged surface dust at rest. Its rest mass $m_q(\phi_s)$ is the total over a round sphere at $\phi_s$. Take a mirror pair, or a mirror stack, with all charges increasing the outward flux magnitude. Use the real static Lorentzian matching equations and the corresponding imaginary Euclidean electric field. Write $N=e^U$ and let $[\,\cdot\,]$ mean outer minus inner, both derivatives using the normal $\nu$ toward infinity. At a shell of radius $R_s$ set

$$
\kappa=\frac{8\pi G}{d\Omega},\qquad \Delta=\frac{\kappa m_q}{R_s^p}.
$$

Require $N,R,\phi$ continuous. The time and angular Israel conditions and the scalar source condition are

$$
[\partial_\nu\log R]=-\Delta/R_s,\quad
[\partial_\nu U]=p\Delta/R_s,\quad
[\partial_\nu\phi]=\frac{16\pi G\,\partial_\phi m_q}{\Omega R_s^d}
=-ad\,\Delta/R_s .
$$

Indeed $[K^i{}_j]-[K]\delta^i_j=-8\pi G S^i{}_j$ has just $S^\tau{}_\tau=-m_q/(\Omega R_s^d)$ nonzero in the static basis. The scalar condition follows by integrating the sourced scalar equation. Impose the electric jump $[\lambda]=\delta=\lambda q/Q$ when the inner flux is $Q$. The normal force equation follows from taking the difference of the normal Einstein constraints using these jumps. Equivalently it is imposed below by matching the first integrals on both sides.

Use a continuous harmonic radial coordinate with $\partial_\nu=-(N R^d)^{-1}\partial_u$. Since $f^p=N R^p$ the first two jumps give $[F_0]=0$ and hence $[C]=0$. Also

$$
[U']=-p\kappa N m_q,\quad [\phi']=ad\kappa N m_q,\quad
[J]=0,\quad [k]=0,\quad [H']=\mu\delta .
$$

For the last equality use $H N e^{-a\phi/2}=1$ and $(p\kappa/\alpha)\Phi_e=\lambda/Q$. Each bulk interval therefore uses the same $C,J,k$. The constants in $U=\alpha X-Ju$ agree by continuity and the outer normalization. The two equations $H'^2-kH^2=\lambda_{\rm local}^2$ require

$$
\frac{H'_{\rm in}}{\lambda}=
B=\frac{1-(\mu^2-1)q/(2Q)}{\mu}.
$$

For example this places the shell at a unique radius if $h<B<E$ on an empty interior continued virtually to infinity, with $0<h<1$.

The on-shell fixed-flux action still reduces to the two end terms on each half. In Hamiltonian form the rest energy and the charge current enter the Hamiltonian and Gauss constraints respectively. Static dust labels have zero velocity, and their particle numbers are fixed. Equivalently the distributional curvature term and the surface mass cancel in the Hamiltonian constraint. There is no dust entropy or additional tension term in this model.

## 4. A branch that lowers the grand action

Denote the empty functions at a given $h$ by $z_0=g(v)$, $E_0=-g'(v)$. Take $h_c<h<1$, $h<1/\mu<E_0$, and $\epsilon=q/Q>0$ small. Set $y_s$ by $-g'(y_s)=B$, so $0<y_s<v$. This is a simple root since $-g''=(1-h^2)g>0$. Construct

$$
\widetilde g(y)=
\begin{cases}
g(y)&0\le y\le y_s,\\
g(y)-\mu\epsilon S_l(y-y_s)&y_s\le y\le v ,
\end{cases}
\qquad z=\widetilde g(v),\qquad E=-\widetilde g'(v).
$$

Take $\epsilon$ small enough that $z>0$. Now $H=\widetilde g(y)/z$, $y=\lambda z(u_n-u)$, with $\lambda$ the central value. The neck and volume formulas in [§§4–5](dilaton-neck.md) hold with the new $z$. This satisfies the jumps, both first integrals and the two normalizations at infinity. In particular $E^2=(1+\epsilon)^2+(h^2-1)z^2$. The action is

$$
\frac{I_2}{2\beta E_e(Q)}=E+K h z .
$$

At fixed $\zeta$ the positive volume derivative of the empty solution gives a smooth $h(\epsilon)$ for all sufficiently small $\epsilon$. The derivative of the last display at zero is $V(x_s)$ from §1. This follows from the first variation, or directly as follows. Suppress the subscript zero on the empty $E,z$. At fixed $h$ the derivatives of $E,z$ in $\epsilon$ are $\mu C_l(v-y_s),-\mu S_l(v-y_s)$ respectively. On the empty family,

$$
\frac{d\mathcal A}{d\log\zeta}=\frac{p}{\alpha}hz .
$$

Indeed differentiating the constrained on-shell action in the prescribed volume gives minus the tension $-T=2d\,\partial_\nu\log R_n/(8\pi G)$ and $e^{U_n}R_n^d\partial_\nu\log R_n=P$. Subtracting the volume derivative times the change in $\log\zeta$ at fixed $h$ cancels the $K h$ term. The result $\mu C_l(v-y_s)$ equals $V(x_s)$, since

$$
g(y_s)=\frac{\sqrt{1-\mu^{-2}}}{\sqrt{1-h^2}},
\quad x_s=\frac{z}{g(y_s)},\qquad
V(x_s)=E+z\sqrt{(\mu^2-1)(1-h^2)}.
$$

Take

$$
1<\mu<\min\left\{1/h_c,\sqrt{1+\frac{K^2h_c^2}{1-h_c^2}}\right\}.
$$

For $h$ close enough to $h_c$ all the required strict inequalities hold and $V(x_s)<\mathcal A<\mu$. Choose $\mathcal A<\Phi/\Phi_e<\mu$. The new exact solution has strictly lower $I_2-2\beta\Phi(Q+q)$ than the original $I_2^{\rm empty}-2\beta\Phi Q$. By scaling the charges at a fixed starting $h$, small rational ratios $\epsilon$ are possible even if charges are quantized. A shell is a classical continuous density. This construction does not establish a microscopic saddle with an integer number of pointlike sources.

## 5. A strict comparison at fixed boundary charge

The comparison now uses the same $\beta,\zeta$ and **total** flux $Q_t$ at each end for the two solutions. The following argument covers any nonempty finite mirror stack at separated radii away from the neck, with positive central flux $Q$, positive increments $q_i$, and possibly different $\mu_i>1$ of the specified mass law.

Keep $h$ defined using the central $\lambda$. The base and $J$ still obey the same neck equations. Thus $v=v(h)$ and the solution has

$$
\widetilde g(y)=g(y)-\sum_{y_i<y}\frac{\mu_i q_i}{Q} S_l(y-y_i).
$$

Positivity forces $v<v_0$. Indeed through the first zero of $g$, each active correction is nonpositive because $S_l$ is positive before the first positive zero of $g$. For negative $h$ the base would already require $h^2<\alpha$. Thus as before $h>h_c$. If $h\ge1$, then $H'_{\rm in}/\lambda\ge1$ at the first shell, contradicting $B<1$. Hence $h<1$. The derivative of $H$ stays positive on the way out, by $k<0$ and the positive jumps.

Write $L=Q_t/Q>1$, $z=\widetilde g(v)$, $j=z/L$ and $\gamma=(d-\alpha)/p$. Let

$$
 W(h)=Z^{d/(2p)} e^{(1-\alpha)hv/p},\qquad
 s=\frac{\zeta}{\Omega\beta(\lambda L/p)^{d/p}} .
$$

Then $0<j<z_0(h)$ and

$$
 s=W(h) j^\gamma L^{-\alpha/p},\qquad
 A_t=\frac{I_2}{2\beta E_e(Q_t)}
 =\sqrt{1-(1-h^2)j^2}+K h j .
$$

The empty solution at this $s$ has parameter $h_v<h$ because $s_0(h)=W(h)z_0(h)^\gamma$ is strictly increasing and exceeds $s$. For $h<1$,

$$
\frac{A_t-1}{s^{1/\gamma}}
=\frac{L^{1/K}}{W(h)^{1/\gamma}}
\left[ K h-\frac{(1-h^2)j}{1+\sqrt{1-(1-h^2)j^2}}\right]
>\frac{\mathcal A(h)-1}{s_0(h)^{1/\gamma}} .
$$

The bracket decreases in $j$ and is positive even at $j=z_0(h)$ by the empty action bound. On the empty family the right hand side is strictly increasing up to $h=1$. Indeed its logarithmic-volume derivative is

$$
s_0^{-1/\gamma}\left[\frac p\alpha h z_0
-\frac{\mathcal A-1}{\gamma}\right]
=s_0^{-1/\gamma}\frac{1-E_0}{\gamma}>0 .
$$

Substituting $h_v$ proves $A_t>\mathcal A(h_v)$, the claimed global comparison. The chemical term would cancel at equal total charge too. The grand canonical gain in §4 compares different total charges. In particular that gain alone cannot show that allowing the dust removes the enhancement of the empty family from the sum.

This leaves unrestricted nonspherical saddles, other scalar laws, different constraints, and the full quantum measure open. None of these classical comparisons gives the existence or absence of a particle at an individual site of the W17 lattice.

[Shell identities and finite comparisons](checks/thermal_probe.py)

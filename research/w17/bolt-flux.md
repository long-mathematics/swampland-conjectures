# A second K3 flux and a free stationary CHL quotient

**Exact stationary family in the two-derivative theory.** The [timelike lift](bolt.md) has an extension with two independent K3 two-forms. Compactifying just one of its spectators permits a free cyclic action at both magnetic ends. The extra stationary field gives continuous control of a Wilson value in the parallel K3 three-plane and a discrete choice of how it is lifted at infinity. No moving internal modulus and no gluing in time is needed.

This is a **five-dimensional** vacuum at infinity. One noncompact spectator remains along the magnetic strings. The following calculations concern the field equations, topology and ordinary periods. See [the probe analysis](bolt-reading.md) for the additional hypothesis interpreting a relative holonomy as an electric character.

## 1. Two independent Kähler forms

Use $h,C,L=dC,A,M=dA$ and $B,c,Q,R,a,J$ of [the stationary solution](bolt.md#1-the-fields). Let $\omega_1,\omega_2,\omega_3$ be parallel self-dual two-forms on the fixed hyperkähler K3, normalized by
$$
           \omega_i\wedge\omega_j=2\delta_{ij}\Omega_X,\qquad
             V_X=\int_X\Omega_X .
$$
The triple can be rotated without changing the metric. Take one flat circle of coordinate $z$ of period $2\pi$ and radius $Z$ and one real spectator $\xi$. Put $V=Z\,dz\wedge d\xi$. For any $\rho\ge0$, let $\gamma=\sqrt{1+\rho^2}$ and set
$$
 \begin{split}
 \Theta &=dt+\gamma C,\\
 g_{11}&=-\Theta^2+h+g_X+Z^2dz^2+d\xi^2,\\
 G_4&=M\wedge(\omega_1+\gamma V)+\rho L\wedge\omega_2 .
 \end{split} \tag{1}
$$
The orientation is $\Theta$ followed by the base orientation and $\Omega_X\wedge V$. Use $\gamma c<1$.

**Equation check.** Since $*_h M=-L$, $*_h L=-M$,
$$
  *_{11}G_4=-\Theta\wedge\left[L\wedge
     (\omega_1\wedge V+\gamma\Omega_X)+\rho M\wedge\omega_2\wedge V\right].
$$
Here wedge squares $L^2=M^2$ and pointwise norms $|L|^2=|M|^2$. Differentiating the last formula gives $-G_4^2/2$, by orthogonality and $\gamma^2=1+\rho^2$. The Bianchi identity is immediate. In particular the additional electric component does not require an explicit source.

Write $T(M)_{ij}=M_{ik}M_j{}^k$ in the Euclidean base. Then $T(M)+T(L)=|M|^2h$. The full four-form has norm squared $3\gamma^2|M|^2$. The internal stress in the trace-reversed Einstein equation vanishes. For the K3 components the mixed symmetric contraction of $\omega_1,\omega_2$ is zero by the quaternion relations, and the diagonal contraction is $(1+\rho^2)|M|^2g_X$. On the spectator two-plane the analogous contraction is $\gamma^2|M|^2g_{\rm sp}$. Mixed external and internal equations vanish. The horizontal right hand side is
$$
 \tfrac12\big[(2+\gamma^2)T(M)+2\rho^2T(L)-\gamma^2|M|^2h\big]
        = {\rm Ric}(h)+\tfrac12\gamma^2 T(L).
$$
This agrees with the fibration curvature. The time-time component is $\gamma^2|M|^2/2$ and the time-space equations vanish by co-closure. Thus (1) solves the full bosonic equations in the normalization of [the lift](bolt.md#1-the-fields).

## 2. No orbifold points

Let $g$ be an order-$p$ symplectic isometry of the K3, $p=5,7$, preserving the whole parallel triple. Let $N$ be a multiple of $p$ and $s$ an integer. Divide by the action
$$
        (x_X,y,z)\longmapsto
        (g x_X,\ y+2\pi s/N,\ z+2\pi/N),\qquad y=\tau/B
 \tag{2}
$$
where $y$ shifts at fixed exterior $\phi$ and fixed $t$. The translation on $z$ is free even when both polar angles of the base collapse. Equation (1) descends. Use periodic spin on $z$ and the order-$p$ lift on K3. Because the $y$ translation has a periodic lift for odd $J$, the combined lift raised to $N$ is the identity. This works also for $N=2p$.

The function $t$ descends and is still a Cauchy time by $|\gamma C|_h\le\gamma c<1$. Both incoming and outgoing signals at each point are obtained on the cover and then projected. For instance the radial null equation on an outer axis replaces $C_\tau^2$ in [the escape calculation](bolt.md#3-a-global-time-and-direct-escape) by $\gamma^2 C_\tau^2$. In rest coordinates at infinity the circle radius in the $y$ direction is
$$
              Y=B\sqrt{1-\gamma^2 c^2}.
$$
The spatial identifications (2) are unchanged by this redefinition, since the new time is a constant multiple of $t$. Choosing $N=p$ and $s=1$ gives a diagonal shift on the two covering circles. Choosing $N=p$, $s=0$ puts the CHL shift entirely on the free spectator.

The $y$ circle at fixed $z$ retains the same period and has the same $\mathbb Z/J$ stabilizer on the open bolt. Indeed a nonidentity power of the extra quotient generator cannot return $z$ to its starting value on the cover. Reducing on the two-torus, the KK connection of the first circle has the same $-1/J$ meridional coefficient at the bolt as before. The other KK connection has none. The absence of extra fixed points here depends on the extra spectator identification. This operation does not resolve the six-dimensional vacuum without that circle.

## 3. A choice of global flux

Work at the level of ordinary differential characters with the elementary gravitational period check. Set $q_0=(2\pi\ell_{\rm P})^3$, $e_y=dy/(2\pi)$, and write
$$
 I=H^2(X;\mathbb Z)^g(-1),\qquad
 (u,v)_X=\int_X u\wedge v=-(u,v)_I
$$
on the invariant space. Use $P_X$ for the parallel three-plane, positive for the first pairing. In formulas with forms and classes together take the parallel representatives in $P_X$. Prescribe a rational Wilson value $b_\infty\in P_X$ in units of $e_y\wedge b_\infty$ for $C_3/q_0$. Our sufficient conditions are
$$
 m_X=\frac{2\pi Q}{q_0}[\omega_1]\in N I,\qquad
 e_X=\frac{2\pi Bc\rho}{q_0}[\omega_2],\qquad
            \lambda=e_X+b_\infty\in NI . \tag{3}
$$
The sign of $\omega_2$ is free. A local potential on the north patch is
$$
 C_3=A_N\wedge\omega_1+\rho C\wedge\omega_2-\gamma \xi Z\, M\wedge dz ,
            \qquad A_N=A+Qd\beta .
$$
In particular the spectator term is exact on the quotient. On the cover the only nonzero period class is
$$
                   [M/(4\pi Q)]\smile 2m_X .
$$
The first factor generates the degree-two cohomology of the base, by the polar patch transition.

For clarity, the class on the quotient can be obtained by transfer. On the cover take a degree-two differential character for the unit bolt connection with local one-forms $A_{N,S}/(4\pi Q)$, and cup with a K3 character of curvature $2m_X/N$. The covering curvature is $M\wedge\omega_1/(Nq_0)$. Sum over lifts of cycles to transfer it to the quotient. Its new curvature is $M\wedge\omega_1/q_0$, since that form is invariant. Over an asymptotic internal fiber on the cover the first connection becomes flat with $y$ period $\mp J/2$. The product is zero there as a differential character since $2m_X/N$ is even. Transfer commutes with restriction to the quotient fiber. Thus we can use a magnetic character with zero limiting internal restriction also downstairs. This avoids inferring vanishing of a possible flat value from its pullback alone.

The second term tends to $-e_y\wedge e_X$ in normalized units. The resulting value agrees with $e_y\wedge b_\infty$ since $e_y\wedge\lambda$ is integral downstairs. Indeed transfer of $e_y\wedge\lambda/N$ gives precisely this class wherever the exterior circle coordinate is regular. In the north gauge the full shift needed on the exterior is
$$
                    e_y\wedge\Lambda,\qquad \Lambda=Jm_X+\lambda.
 \tag{4}
$$
It is integral by the same test. At the south pole $Jm_X$ has opposite sign. The exterior shift is not required to extend through the degenerating circle.

For the gravitational shift in [Witten (1.2)](https://arxiv.org/pdf/hep-th/9609122v2), retract the quotient to the mapping torus over the short $z$ circle with fiber $X\times S^2$. The monodromy combines $g$ and a rotation of $\beta$. The polar radial disk contracts equivariantly. Since the fiber has $H^3=0$, restriction identifies integral $H^4$ with the invariant subgroup in fiber degree four. On the fiber the ambient tangent bundle has the K3, sphere and trivial summands. Thus $p_1/2$ restricts to $-24$ times the K3 volume generator, with its half still invariant and integral. This argument works for even $N$ as well. It checks the elementary shift, leaving any further quantum refinements of the three-form or its dual as separate questions.

## 4. One vacuum, many slopes

Suppose $P_X$ is rational. Fix $X,Y,Z,b_\infty$ and any $\lambda\in NI\cap P_X$. Take $\omega_2$ in the direction of $e_X=\lambda-b_\infty$ if this is nonzero. Choose $\omega_1$ on a rational ray in $P_X$ perpendicular to that direction. If $e_X=0$, choose the first form on any rational ray and complete the triple. Normalize each to squared norm $2V_X$ in cohomology. Thus (3) admits arbitrarily large $Q$ on the first ray. Set
$$
 E=\frac{q_0}{2\pi}\sqrt{\frac{(e_X,e_X)_X}{2V_X}} .
$$
For fixed $Q$ and odd $J\ge3$ the two remaining conditions are
$$
               B^2(1-c^2)=Y^2+E^2,\qquad \rho=E/(Bc).
 \tag{5}
$$
Indeed these imply $\gamma^2c^2=1-Y^2/B^2<1$. Set $u=a/R$ and
$$
 q(u)=\sqrt{1+u^2-2u/J},\quad
 R=Q/q(u),\qquad B=JR(1-u^2)/u,\qquad c=q(u)/(1-u^2).
$$
On $0<u<u_*$ where $3u_*-u_*^3=2/J$, the left side in (5) is continuous with limits $+\infty$ and zero. Hence the solution exists for every such $Q$. The spectator term in (1) has no compact period fixing $\gamma Q$. Keeping a real spectator is important here.

At fixed $J$ all these solutions can therefore be taken at unbounded $R$. Local base curvatures in a scaled regular frame are $O(R^{-2})$, and local four-form components are $O(R^{-1})$ at fixed $E$. The K3 metric stays fixed. Neither a uniform estimate on higher corrections in the asymptotic rest frame nor a uniform lower bound for $1-\gamma^2c^2$ follows. In particular, the size issue survives. At the equator the orbit radius is
$$
     J\frac{D}{R}\sqrt{1-\gamma^2(Qa/D)^2}
                    \ \ge\ JR(1-J^{-2})^{3/2}.
$$
The [checks](checks/bolt_flux.py) test the eleven-dimensional contractions and the form equation in a tangent frame and bracket (5) in rational arithmetic.

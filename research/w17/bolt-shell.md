# A six-dimensional family with no enclosing initial trapped surface

**Conditional six-dimensional test.** The [two-throat data](bolt-throats.md) admit a distant transition in a Wilson coordinate, with a compensating radial change of spatial metric and a small spectator velocity. At fixed order $p=5,7$ this realizes all the classical [coprime-slope characters](chl-slopes.md#2-the-relative-phase-on-the-exterior) at the same asymptotic vacuum. No initial weakly outer trapped surface surrounds the middle. The central signal and the topological relative periods survive. There are extra gravitational ends, and the signal has not been shown to communicate with infinity.

## 1. The shell

Fix the K3, its action, a covering radius $Y$, an odd $J\ge3$ prime to $p$, and a finite list of $\lambda=p b_\lambda$ for $b_\lambda\in I^\vee$. Take invariant harmonic representatives on $X$ in [the K3 lattice convention](chl-periods.md#1-integral-three-forms-on-the-mapping-torus). The exterior potential $e_y\wedge\lambda$, $e_y=dy/(2\pi)$, is integral downstairs by that calculation. Its pullback to the covering circle is integral since $p I^\vee\subset I$. Only the regular region $r>R$ is needed for this assertion.

Use a nonnegative smooth bump $\eta$ supported in $(0,1)$, bounded by one, with integral $a_0>0$. Choose $0<\epsilon<1/100$ and $T>1$. Write
$$
 \begin{aligned}
  j(r)&=\eta\left(\frac{\log(r/(4R))}{T}\right),&
  f(r)&=\frac{1}{Ta_0}\int_R^r\frac{j(t)}t\,dt,\\
  N(r)&=\epsilon\int_R^r j(t)^2\,dt,&
  V(r)&=1+\int_r^\infty \frac{N(t)}{\Delta(t)}\,dt,\\
  U&=V(r)+b/s_++b/s_- .
 \end{aligned} \tag{1}
$$
Here $b>0$ is the pole parameter of [the throats](bolt-throats.md#1-exact-green-factors). The field $f$ goes from zero to one, while $V$ is constant $V_0$ inside $4R$ and tends to one at infinity. For $r\ge4R$ we have $\Delta\ge9r^2/16$, $N(r)\le\epsilon r$ and $0\le-rV'(r)<2\epsilon$. Moreover
$$
 \epsilon T\int_0^1\eta^2\le V_0-1
 =\epsilon\int_{4R}^{4Re^T}j(t)^2\int_t^\infty\frac{ds}{\Delta(s)}\,dt
 \le 2\epsilon T\int_0^1\eta^2 .
 \tag{2}
$$
The lower bound uses $\Delta(s)\le s^2$ in this region. Consequently the central circle scale $V_0Y$ can be taken as large as required for any fixed $J$. It is independent of $\lambda$ and bounded for fixed $T$ as $R$ increases. This operation need not be inexpensive in ADM units.

Set the spatial metric on the cover and the magnetic potential in units of $q_0=(2\pi\ell_{\rm P})^3$ to
$$
   g=U^2h+g_X+d\xi_1^2+d\xi_2^2,\qquad
   c_3=- f e_y\wedge\lambda,\qquad F=dc_3 .
$$
Extend the potential by zero throughout the inner region. All these fields descend under the free CHL action. The four-form is exact, $F^2=0$ as a wedge square, and the electric field is zero. Both form constraints and the vanishing matter momentum requirement hold. The elementary spin period test is unchanged. In the fixed zero gauge at the main infinity use $c'_3=c_3+e_y\wedge\lambda$ on the free exterior.

## 2. Constraints and barriers

The scalar and physical magnetic energies in the Hamiltonian constraint are
$$
 \begin{aligned}
 \mathcal R(g)&=\frac{6\epsilon j^2}{\Sigma U^3},\\
 \mathcal E&=\tfrac12 q_0^2|F|_g^2
    =\frac{q_0^2|\lambda|_X^2}{8\pi^2Y^2}
     \frac{j^2}{T^2 a_0^2 r^2 U^4}
                   \frac{P^2+a^2(1-x^2)\Delta}{\Sigma^2}.
 \end{aligned} \tag{3}
$$
Indeed the two pole terms are harmonic and $(\Delta V')'=-\epsilon j^2$. The norm in the second line uses the inverse angular block of $h$ and a pointwise K3 norm. In the shell $(P^2+a^2(1-x^2)\Delta)/(r^2\Sigma)\le2$ by $r\ge4R$. Hence we can take $T$ so large, uniformly on the finite list, that $\mathcal E\le\mathcal R(g)/2$. The difference is $j^2$ times a positive smooth function across the support, with a smooth square root defined by zero outside.

Use the [two parallel spectator directions](chl-handle.md#4-the-remaining-constraints) to take
$$
              \mathcal K=\sqrt{\frac{\mathcal R(g)-\mathcal E}{2}}
                                  (d\xi_1^2-d\xi_2^2).
$$
This tensor is trace free and divergence free, with squared norm $\mathcal R(g)-\mathcal E$. This proves the full classical constraints. The spatial metric, the vacuum in the interior, and the main-end energy are identical for the whole list. In the units of [the mass calculation](bolt-throats.md#1-exact-green-factors) $G_4M=m/2+3b+3N(\infty)/2$. At fixed shell parameters the added term is proportional to $R$.

The first maximum argument of [the two-throat calculation](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface) works unchanged through $4R$. Beyond $4R$ the level mean curvature bracket is bounded below by
$$
        \frac{1}{2u}-\frac{6b}{u^2}-\frac{6\epsilon}{r}>0
$$
for all sufficiently large $R$. At a maximum of $r$ the tangential trace of $\mathcal K$ is zero, even if the surface is not a product, because its unit normal there is radial. Thus a compact weakly outer trapped surface cannot have $u\ge12b$ at its maximum. Throughout the remaining collar $V=V_0$. Divide the base metric by $V_0^2$ and apply the second maximum argument with effective pole parameter $b/V_0$, or keep $64b$ in the test function. Estimate (2) gives the required uniform bounds for fixed $T$. This excludes a common initial barrier crossing the middle. The [local development and probe estimates](bolt-signal.md) apply there with the constant rescaling $V_0$. The four-form strength remains zero on that domain by finite propagation.

## 3. What is fixed in the transition

Let $D_y$ be a disk or smooth singular two-chain on the cover bounding an exterior $y$ circle. Such a chain exists because the two poles removed from $\mathbb R^2\times S^2$ have codimension four. In fact the circle contracts using the two elementary polar cycles. For an integral two-cycle $A$ on K3, at fixed spectators,
$$
                    \int_{D_y\times A}F=-\int_A\lambda
 \tag{4}
$$
by Stokes when the boundary is outside the shell. These are **relative** periods. Ordinary closed periods of $F$ vanish. In a continuous family of exact curvatures with the same limiting gauge value and fixed relative chains, the periods evaluated at infinity are integers by the compact boundary gauge condition, hence are constant if the limiting periods vary continuously. A closed shift of the potential extending through the interior has zero period on that boundary. This distinguishes the examples with different $\lambda$ at a fixed exterior marking. It does not force a particular spatial profile at a later time.

On the slice the spatial Page seven-form is zero in either gauge since $c_3\wedge F=c'_3\wedge F=0$. In the disk normalization use zero six-form primitive there. In the interior region the regular three-form vanishes, and only the KK vector has a meridian period. The [horizontal reduction](bolt-reading.md#1-reduction-of-the-dual-field) in the gauge with zero vacuum value gives
$$
       \oint \mathcal B=\frac1J,\qquad
       \oint A_x=\frac{\lambda}{J},\qquad
       \oint A_w=-\frac{(\lambda,\lambda)_I}{2J}.
 \tag{5}
$$
In particular the last term comes from the scalar contribution to the vector in this gauge. Reading only the bare six-form would give zero. These are limiting periods, equivalently fluxes on the annulus swept from an ordinary axis, oriented accordingly. The abelian combination for a label $(x,n,k/p)$ is therefore
$$
 \chi_{\lambda,J}=\frac{1}{J}
             \left(n-p(x,b_\lambda)_I-\frac{kp}{2}(b_\lambda,b_\lambda)_I\right)
                      \pmod 1 .
 \tag{6}
$$
In the regular gauge the same formula is the momentum of the transformed label divided by $J$. This last description suffices for the local momentum-dependent part of the [moving probe estimate](bolt-signal.md#3-charged-trajectories). It assumes the stated relation between the asymptotic and interior charge labels.

For either prime take $\lambda=0$, $p$ times the elements of a basis of $I^\vee$, and $p$ times the sum of two basis elements from $U(p)$ with product $-1/p$. The [mixed difference calculation](chl-slopes.md#2-the-relative-phase-on-the-exterior) gives common kernel $J\Gamma$ for this fixed coprime $J$. As $J$ runs through unbounded odd integers prime to $p$ the intersection is zero. The shell controls the same marked main-end vacuum for all these configurations. The domain of validity near the center is in the larger internal metric when $V_0$ is large.

The [checks](checks/bolt_shell.py) test the form norm, shell and barrier inequalities and numerator matrices. What remains open includes the interpretation of a change of local labels in a distant Wilson profile as a physical magnetic reading, the status of multiple ends, and communication with the main infinity. A common kernel in this two-derivative model by itself does not decide W17.

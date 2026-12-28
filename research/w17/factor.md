# The finite cone anomaly factors through the worldsheet level

**28 December 2026.** The [mixed finite anomaly](lens.md) of the localized fields vanishes on backgrounds that trivialize the worldsheet level class below. This removes a candidate obstruction in a source-free model. The test can return a nonzero answer on an arbitrary bundle for the quotient torus. The distinction is visible even on a lens three-space times a sphere.

## 1. Statement

Use the [free cone](cones.md) and its [weight table](localized.md). The covering torus has cocharacter lattice $5E\oplus\mathbb Z$ with charge $Q_{(p,s)}=p\cdot r+sM$. Quotient by the lift of $h$. The new lattice is
$$
 \Lambda=(5E\oplus\mathbb Z)+\mathbb Z d,\qquad d=(-y,3/5).
$$
This choice retains the full-vacuum periods even if some transformations act trivially on the free cone. Two integer polynomials on $\Lambda$ are
$$
 X(p,s)=10s,\qquad P(p,s)=p^2/2.
$$
Modulo five $X$ detects the coefficient of $d$. Integrality of $P$ uses $y^2/2\in\mathbb Z$, $5y\cdot E\subseteq\mathbb Z$ and evenness of $5E$. For a torus bundle of class $c\in H^2(Y;\Lambda)$ use the corresponding characteristic classes $X(c),P(c)$. In particular mixed entries of the latter use the full bilinear pairing. Let $a\in H^1(Y;\mathbb Z/5)$ denote the quantum background, with holonomy $\exp(2\pi i l/5)$ at one unit on a twist-$l$ field. Write $\beta$ for the integral Bockstein and put
$$
 \mathcal K=P(c)+X(c)\smile\beta a .
$$

**Factorization.** On a closed spin five-manifold, under the photon hypotheses in [the lens calculation](lens.md), the five-primary anomaly of the free localized theory in turns is
$$
 \boxed{\displaystyle \frac{2\chi}{5}\int_Y a\smile\overline{\mathcal K}\quad\bmod 1.} \tag{1}
$$
Bars mean reduction modulo five. The mixed part of (1) requires only that the photon contribution be unchanged on adding torus flux. The purely finite part uses the duality cancellation.

In the ordinary current-algebra model the worldsheet level is $-\mathcal K$, with the sign convention of §3. In particular if the NS tensor supplies a trivialization of this class, (1) vanishes. The statement is about this pullback of the anomaly. It assumes no additional terms in the trivialized class. Magnetic sources, other bundles, the required RR background or a different higher gauge law could change the physical application.

## 2. Exact moments and the relative sign

On the helicity-$\chi/2$ fields define $A(t)=\sum l^2 Q_t$ and $B(t,t)=\sum l Q_t^2$ as in the lens calculation. Set $z_i=p\cdot b_i$, $u_i=z_i+3s$ and $t=(p,s)\in\Lambda$. The $u_i$ are integers by the $h$ projection. Summing the table gives
$$
 A(t)=-15s,\qquad
 B(t,t)=-25s^2+3 z^t Lz-10 z^t z .
$$
For the cycle Laplacian, $L^3=5L^2-5L$. Writing $p=\sum_i v_i b_i$ gives $z=Lv/5$ and hence $z^t Lz=5 z^t z-p^2$. Since $\sum_i z_i=0$,
$$
 B(t,t)=5\sum_i u_i^2-250s^2-3p^2,\qquad
 A(t)\equiv X(t),\quad B(t,t')\equiv 2p\cdot p'\pmod5 .
$$
Here $5s$ is integral. This identity works also on the additional cocharacter $d$.

Check (1) on the generating backgrounds of [§2 of the lens calculation](lens.md#2-mixed-tests). On $L^1(5)\times S^2\times S^2$ with one finite unit and torus fluxes $t,t'$, the right-hand side gives $2\chi p\cdot p'/5$. On $L^3(5)\times S^2$ with one finite unit and sphere flux $t$ it gives $2\chi X(t)/5$. Both agree with the relative eta computations. In the second calculation $\int_{L^3(5)}a\smile\overline{\beta a}=1$. To fix the sign, the holonomy-$\exp(2\pi i/5)$ flat line is the pullback of $\mathcal O(-1)$ on the Hopf base. A frame at $z$ changes by the positive fifth root along the generator, and its coefficient in the quotient changes by the inverse. Thus its first Chern class is minus the positive base generator pulled back. With a holonomy cochain $h$ normalized by $\delta\tilde h=F/(2\pi)-c_1$, the flat class has $c_1=-\beta a$. Pair the positive fiber with the positive base. On the purely finite lens tests $c=0$, and the right side vanishes as required. This proves (1) by the generation argument.

## 3. A worldsheet computation independent of the localized multiplicities

Work in the full orbifold conformal field theory before imposing the spacetime mass shell. Use the phase of $T^5$ for cyclic restrictions as in [Robbins, Sharpe and Vandermeulen §3](https://arxiv.org/pdf/2106.00693v1), and the charge shift of [Heidenreich, Reece and Rudelius (3.10)–(3.11)](https://arxiv.org/pdf/1606.08437v3). The external rotation is vectorlike. The right-moving current has the negative sign in conformal spin, so the free level on the covering torus is $-p^2/2$. Rationally this fixes the quotient level. Its integral extension on the torus alone is unique.

For the torsion part, a spatial quantum twist $v\in\mathbb Z/5$ multiplies a temporal $h^j$ insertion by $\exp(-2\pi i v j/5)$. This is the modular transform of the temporal phase on $h^l$ sectors, as in [quantum symmetry by discrete torsion, §2.1](https://arxiv.org/pdf/2107.12386v1). Thus the shifted projection keeps $h$ eigenvalue $\exp(2\pi i v/5)$. Since $y^2/2$ is integral, $Q_d$ equals $v/5$ modulo one. Consequently $Q_t$ equals $vX(t)/5$ modulo one for $t\in\Lambda$.

Now add a spatial torus twist $t/5$. Use the lift translating the **full** right charge. After modular exchange of cycles the projector acts on the pre-shift label, just as in [the cone calculation](cones.md#1-which-phases-pass-the-string-test). The change in conformal spin modulo an integer is
$$
 Q_t/5-P(t)/25 .
$$
Indeed $r\mapsto r-p/5$ in the negative right square, and the rotation adds $s M/5$. For the latter, the left and right bosonic vacuum shifts cancel, oscillator costs change by their signed spins modulo integers, and the quadratic changes of the two fermion squares cancel between chiralities. This holds when a mode crosses zero since its relabeling uses an integer. Before this extra twist five times the spin is integral. The combined fifth-power phase in turns is therefore
$$
 \frac{vX(t)-P(t)}5 .
$$
In particular the quantum generator alone has zero level. The mixed class in degree four is fixed by the term $v X(t)$ for all $t$. Indeed the only torsion summands are products of degree-two torus classes with the finite first Chern class and the square of the latter. The result is $-P(c)+X(c)c_1(a)=-\mathcal K$. Spin refinements introduce no extra five-primary term here.

The physical restriction used in §1 is that an NS tensor trivializes this anomaly in families without sources. For a geometric torus the paired Chern-class obstruction is the one in [Bunke, Rumpf and Schick, Definition 2.6](https://arxiv.org/pdf/math/0501487v6). For a related cancellation on allowed heterotic backgrounds see [Distler and Kachru §3](https://arxiv.org/pdf/hep-th/9406091). These examples motivate the test. They do not construct a full differential field theory of the asymmetric cap.

## 4. A test where both terms contribute

On $L^3(5)\times S^2$ take generator $a$ and sphere flux $d$. Add flat holonomy $k(5b_j)/5$ on the lens. Its torus Chern class is $-k(5b_j,0)\,\beta a$. The projection on $b_j$ gives $-5y\cdot b_j\equiv1\bmod5$. Thus $\mathcal K$ is $(1-k)$ times the positive sphere class times $\beta a$ modulo five. Direct evaluation of the three-dimensional eta row with finite weight $l+kQ_{(5b_j,0)}$ gives the phases
$$
 \frac{\chi}{5}(2,0,3,1,4)\qquad (k=0,1,2,3,4).
$$
Only $k=1$ trivializes this class. The two terms have opposite signs on that background. In particular the original $k=0$ witness for a mixed anomaly is inadmissible under the trivialization hypothesis. One also sees the obstruction at $k=0$ by taking the fifth-root gerbe of the normal bundle on the sphere. Its stabilizer loop dies in the total fundamental group since $X(d)=6$ is prime to five. No flat tensor gerbe can pair that loop with the lens generator by nontrivial surface holonomy.

[The check](checks/factor.py) compares exact moments and 29,400 eta evaluations, varying the flux, lens holonomy and cone shift. The polynomial proof covers general bundles in the stated model. The remaining physical issue is the realization of the cap and its RR sector, including its energy and permissible endpoints.

# A mixed finite symmetry test for the order-five cone

**28 December 2026.** Consider the [free localized fields](localized.md). Give their quantum symmetry $C_5$ an independent background, measured by twist $l$. In a spin four-dimensional theory of these fields the following tests distinguish three types of background.

* For the isolated $C_5$ symmetry the Weyl determinant is anomalous by itself. The four photons cancel its five-primary anomaly in the duality model below.
* All mixed moments vanish modulo five for independent normal spin and ordinary gauge fluxes in $5E=\Gamma^*$. Enlarging the gauge flux lattice to $E^*$ leaves a rank-one mixed term.
* A simultaneous fractional gauge and normal rotation gives a different mixed term. With one unit of this combined flux the relative phase on $L^3(5)\times S^2$ is $\exp(2\pi i\,2\chi/5)$ with the indicated orientations. This test uses only the Weyl charges if the photon theory is independent of that flux.

The [worldsheet level calculation](factor.md) explains how this nonzero phase disappears when the NS field trivializes the indicated class. These are statements about a **standalone** spectrum coupled to specified backgrounds. The actual cone may have constraints tying together these backgrounds, inflow, extra modes or broken quantum symmetry. In particular a nonzero RR cap class in [the extension theorem](cones.md#3-the-rr-test-at-the-cap) cannot be fixed by the quantum character even rationally. A nonzero relative test therefore gives a consistency condition for completing the cone. It does not exclude the cone from the vacuum.

## 1. Why the photons matter

Use $\chi=1$ throughout and reverse the phases for $\chi=-1$. The positive helicities of the [table](localized.md#1-charge-table) carry the multisets of twists
$$
 {\cal F}=6[1]+5[-1]+5[-2],\qquad {\cal V}=2[1]+2[2].
$$
The fermion sums of twists and cubes are $-9,-39$. Neither vanishes modulo five. For the fermion bordism test see [Hsieh](https://arxiv.org/abs/1808.02881).

Assume an ordinary unimodular electromagnetic lattice for the four localized photons with finite symplectic holonomy preserving the kinetic form, the indicated action on helicities and a homogeneous quadratic refinement on odd torsion. The [probe lattice calculation](walls.md#2-membranes-and-probes) finds determinant 25 for the explicit branes and six possible unimodular enlargements. Which completion, if any, occurs physically is open. Turn off higher-form sources. Use the twisted determinant formula of [Hsieh, Tachikawa and Yonekura, (8.20)–(8.25) and Appendix D](https://arxiv.org/pdf/2003.11550v3). Their one-loop calculation allows general twisted coefficients. We assume that the completed duality anomaly is an invertible spin bordism phase for this $C_5$ action. No identification of this lattice with the actual interacting RR sector is needed for the conditional test.

Let $L^{2m-1}(5)$ have all three, two or one lens weights equal to one. Write $z=\exp(2\pi i/5)$ and $\mathrm{Tr}$ for the trace from $\mathbb Q(z)$ to $\mathbb Q$. For holonomy label $q$ in the sign convention of (D.29)–(D.30), the Dirac and signature eta terms are
$$
 D_m(q)=-\frac15\mathrm{Tr}\left(z^{-q}\left(\frac{z^3}{z-1}\right)^m\right),
 \qquad
 P_m(q)=-\frac15\mathrm{Tr}\left(z^{-q}\left(\frac{z+1}{z-1}\right)^m\right).
$$
The power three in $D_m$ uses the order-five square root of $z$. In the trigonometric formula the spin choice is $s=q+5m/2$. In five dimensions and nontrivial holonomy these local systems are acyclic. The positive Weyl contribution is $-D_3$. The photon contribution from the determinant is $P_3/4$. To fix the relative sign, take the self-dual two-form to have the chirality of the symmetric square of the positive spinor. At unit Maxwell coupling $\tau=i$, (8.20) puts this form in the $i\kappa$ eigenspace of $J$. Their $V_+$ has eigenvalue $-i$ for $p=1$, hence $\kappa=-1$. The opposite eigenspace has the negative eta invariant. Equation (8.24) relates each reduced signature term to half of $P_3$.

The resulting traces are

| $q$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $5D_1$ | 0 | $-1$ | $-2$ | 2 | 1 |
| $5D_2$ | 2 | 0 | $-1$ | $-1$ | 0 |
| $5D_3$ | 0 | 1 | 1 | $-1$ | $-1$ |
| $5P_3$ | 0 | $-5$ | $-3$ | 3 | 5 |

For generator holonomy $a=1,2$ on $L^5(5)$, sum $-D_3(al)$ on $\mathcal F$ and $P_3(al)/4$ on $\mathcal V$. The two pairs are $(4/5,-4/5)$ and $(-6/5,1/5)$. Each pair sums to an integer. The torsion Gauss sum has no five-primary phase. Indeed the holonomy has no invariant vector and $1-h$ on the electromagnetic lattice has determinant 25 in absolute value. The middle cohomology torsion group is the cokernel by the cyclic resolution. A homogeneous nonsingular Gauss sum on odd torsion has fourth-root phase, by diagonalization into odd cyclic sums.

These two lens tests suffice. In the spin bordism spectral sequence at five, the only total-degree-five terms for $BC_5$ are $H_5$ with coefficient $\Omega_0$ and $H_1$ with coefficient $\Omega_4$, each of order five. On the two lens backgrounds the Weyl tests of charges 1 and 2 give a matrix, after multiplication by five, of determinant $-2$ modulo five. Thus they detect 25 elements, attaining the upper bound. In particular there can be no residual five-primary phase hidden from both tests.

## 2. Mixed tests

For any torus cocharacter $t$ let $Q_t$ be its integer charge on each of the 16 Weyl fields. The two mixed quantities are
$$
 A(t)=\sum l^2 Q_t,\qquad B(t,u)=\sum l Q_t Q_u\pmod 5 .
$$
Here is a direct bordism interpretation. On $L^3(5)\times S^2$ with one unit of $t$ on the sphere, the sphere Dirac index is $Q_t$. Nonzero eigenvalues on the sphere give paired eigenvalues on the product. Subtract the trivial finite background. By the $D_2$ row the relative anomaly in turns is $2A(t)/5$ modulo one. On $L^1(5)\times S^2\times S^2$ with one unit each of $t,u$, the four-dimensional index is $Q_tQ_u$. The $D_1$ row gives $B(t,u)/5$. This includes $u=t$. No photon correction enters these relative tests if its background and quadratic refinement are independent of the torus fluxes.

At five these tests and §1 generate the required bordism tests for an independent torus $T$ and $C_5$. In total degree five the new terms in the spectral sequence are $H_3(BC_5)\otimes H_2(BT)$ and $H_1(BC_5)\otimes H_4(BT)$ in ordinary integral homology. The products above map onto their generators. In the diagonal degree-four torus slots the two spheres give a factor two, a unit at five. The remaining filtration is covered by the pure $C_5$ tests, split by forgetting $T$.

## 3. The split circle and magnetic lattice

For $t\in E^*$ write $z_i=b_i\cdot t$, so $\sum z_i=0$. These are arbitrary integers of zero sum, since four $b_i$ form a basis. Summing the table gives $A(t)=0$, $B(t,M)=0$ and
$$
 \begin{aligned}
 B(t,t)&=2\sum_i z_i^2-3\sum_i(z_i+z_{i+1})^2\\
 &\equiv \sum_i(z_i^2-z_i z_{i+1})
 \equiv 3\left(\sum_{i=0}^4 i z_i\right)^2\pmod 5.
 \end{aligned}
$$
The last identity follows by substituting $z_4=-\sum_{i<4}z_i$. For the unit normal cocharacter of charge $M$, $A(M)=-15$ and $B(M,M)=-25$. Thus the only mixed term on the split torus factors through the discriminant $E^*/5E$. Indeed $5b_j$ gives the $j$th column of the cycle Laplacian $L$, on which the weighted sum vanishes modulo five. This sublattice has index five and the weighted sum is surjective. The radical is exactly $5E$ in the gauge direction.

## 4. A combined lift

The $h$ projection also makes
$$
 Q_d=3M/5-y\cdot r
$$
integral on the localized spectrum since $y^2/2$ is integral. This is the possible **additional** cocharacter upon quotienting the split torus by the trivially acting lift. Its global admissibility in the bulk is a separate issue. Since $\sum l^2 r=0$ exactly,
$$
 A(d)=-9\equiv1\pmod5 .
$$
Thus one such flux gives the nonzero relative phase in the introduction, for all 120 shifts. Adding an ordinary magnetic or integral normal cocharacter to $d$ cannot remove it.

For another check put $u_i=9/5-y\cdot b_i$, an integral vector of sum nine. The $Q_d$ charges of the singlet, singletons and pairs are $-3,u_i,3-u_i-u_j$. Pairing with $5b_j$ eliminates all constant terms since the gauge charges sum to zero separately on each cyclic orbit. Polarizing the first line of the formula for $B(t,t)$ then gives
$$
 B(d,5b_j)\equiv (L^2u)_j/2\equiv9/2\equiv2\pmod5 .
$$
Every entry of $L^2$ is one modulo five. The calculation uses a genuine quotient background. Multiplying $d$ by five discards the test.

## 5. Scope and reproduction

[The spectrum check](checks/localized.py) computes the fermion moments on all 120 shifts. [The lens check](checks/lens.py) evaluates cyclotomic traces and the discriminant identity exactly. Both use the free action on the states. A choice of boundary RR data can permute rather than preserve different flux sectors. Before drawing a physical conclusion one has to determine which quantum transformations, normal bundles, NS tensor trivializations and electromagnetic refinements coexist in that background. Neither the split cancellation nor the nonsplit anomaly settles endability.

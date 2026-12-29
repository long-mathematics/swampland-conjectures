# Gauge charge, the three-form tail and smooth ends on K3

**Product geometry, 29 December 2026.** Let $X$ be a smooth hyperkähler K3 surface. On the transverse plane times $X$ take a smooth connection of finite excess gauge tension $E$ as in [the local tube theorem (1)](k3-tubes.md). The first two conclusions below allow arbitrarily large departures from the internal vacuum. No field equation for the connection is assumed.

* A nonproduct Hermitian–Yang–Mills tube forces at least **logarithmic** growth of the exterior three-form energy in the fixed product Bianchi equation. The same holds if one adds effective five-brane sources preserving that calibration.
* For the [diagonal semispin background](k3-pairs.md) with a vacuum frame on the end, the full logarithmic coefficient has a topological lower bound. With compact gauge departure the bound is sharp for the real three-form equation.
* With finite exterior three-form energy and no extra source, the mixed integral class vanishes. The remaining obstruction to a smooth **gauge bundle** cap can be removed by an ordinary magnetic shift invisible on the electric lattice. Even if one fixes the meridian holonomy, this gauge sector has tension infimum zero.

The third statement concerns topology and available configurations. It does not produce a stationary tube with a dynamical end or rule out a metastable one. The distinction matters for W17.

## 1. A vector of three charges

Use the inner product of minus half the vector trace and
$$
            \lambda(F)=-\frac{1}{8\pi^2}\langle F\wedge F\rangle .
$$
It is positive on an ASD instanton on $X$. Denote by $\omega_i$ the parallel self-dual triple with $|\omega_i|^2=2$ and by $I_i$ the corresponding complex structures on one-forms by metric identification. In oriented plane coordinates write
$$
    F=B\,dy_1\wedge dy_2+dy_1\wedge M_1+dy_2\wedge M_2+F_X,
       \qquad T_i=\langle F_X,\omega_i\rangle_X .
$$
The last pairing contracts only form indices. Thus $2|F_X^+|^2=\sum |T_i|^2$. Set
$$
      e=|B|^2+|M_1|^2+|M_2|^2+\sum_i|T_i|^2,\qquad E=\int e.
$$
The three integrals $q_i=\int\lambda(F)\wedge\omega_i$ converge absolutely since
$$
       8\pi^2\lambda(F)\wedge\omega_i
         =2(\langle I_i M_1,M_2\rangle-\langle B,T_i\rangle)\,d{\rm vol}.
$$
For any unit vector $\nu$ denote the corresponding linear combinations by subscripts $\nu$. Completing squares gives
$$
 \begin{split}
 E-8\pi^2\nu\cdot q
   &=\int \left(|B+T_\nu|^2+\sum_i |T_i-\nu_iT_\nu|^2
                           +|M_2-I_\nu M_1|^2\right).
 \end{split}                                                        \tag{1}
$$
In particular $8\pi^2|q|\le E$. The right side vanishes exactly for the zero-slope Hermitian–Yang–Mills equations in the product complex structure with Kähler form $dy_1\wedge dy_2+\omega_\nu$. Indeed the second and third terms impose type $(1,1)$ and the first is the trace equation. If $E=0$, plane flatness and zero mixed curvature give a product after parallel transport on the plane.

## 2. The Bianchi equation

Subtract the pullback vacuum three-form and assume the fixed product curvature contribution cancels in that subtraction. With a fixed normalization $\kappa\ne0$ the real relative equation we study is
$$
              d\mathcal H=-\kappa\big(\lambda(F)-\lambda(F_*)+J\big), \tag{2}
$$
where $J$ is a compactly supported closed four-current, zero in the source-free case. We use the instanton-number sign for the source. Compare [Honecker (5), (21)](https://arxiv.org/pdf/hep-th/0602101v2) and the effective curve convention in [Grimm, Ha, Klemm and Klevers (2.1)](https://arxiv.org/pdf/0912.3250v2#page=5). In our geometry a positively oriented five-brane along the tube and wrapped on a compact holomorphic curve in $X$ contributes its Poincaré dual, with positive $\omega_\nu$ integral. We allow distributional fields in the core, assume the equation holds there too, and estimate only the exterior. The pullback $\lambda(F_*)$ wedges to zero with any vertical two-form.

Let $p_i=\int J\wedge\omega_i$, $V_X=\operatorname{vol}(X)$ and let $b_i(r)$ be the integral of $\mathcal H\wedge\omega_i$ on $S_r^1\times X$ with its boundary orientation. By Stokes,
$$
                       b(r)\longrightarrow -\kappa(q+p).
$$
The three pulled-back $\omega_i$ are orthogonal of squared norm $4\pi r V_X$ on this five-manifold. Projection of $\mathcal H$ to their five-dimensional Hodge duals yields
$$
  \int_{r_0<|y|<R}|\mathcal H|^2
           \ge \frac{1}{4\pi V_X}\int_{r_0}^R |b(r)|^2\,\frac{dr}{r}.
$$
Here and below the integration domain includes $X$. Consequently
$$
 \liminf_{R\to\infty}
   \frac{\int_{r_0<|y|<R}|\mathcal H|^2}{\log(R/r_0)}
               \ge \frac{\kappa^2}{4\pi V_X}|q+p|^2 .               \tag{3}
$$
If (1) is saturated and $E>0$, the component along $\nu$ on the right before squaring is at least $E/(8\pi^2)$ for aligned effective sources. For finite exterior three-form energy with $J=0$, **every** calibration defect in (1) equals the full excess tension. In particular no family with a vanishing relative defect can evade the conclusion simply by varying the complex structure.

There is a finite-distance version. If a disk encloses a reading of norm $a$ in the three components of $\int(\lambda+J)\wedge\omega_i$, and the surrounding annulus contains no further sources and gauge excess at most $8\pi^2 b$ with $b<a$, then the numerator of (3) on that annulus is at least
$\kappa^2(a-b)^2\log(R/r_0)/(4\pi V_X)$. This follows by applying (1) on subannuli. Opposite charges at a large separation can cancel at infinity while retaining this cost.

## 3. All 22 components and the cap

Now use the semispin group $G$ and the fixed ASD background with holonomy $PSO(4)$ of [the pair construction](k3-pairs.md). Write $\mathfrak h=\mathfrak{so}(8)$ for its parallel algebra. In particular $\langle\mathfrak h,F_*\rangle=0$ pointwise by the commuting semisimple factors. Assume on some exterior annulus extending to infinity that we have a smooth identification with the pullback vacuum bundle in which
$$
                A_X=A_*+a,\qquad d_*^*a=0,\qquad
                \sup_{|y|>r_0}\|a\|_4\ \text{is small}.
$$
The bound is as in [the local theorem §5](k3-tubes.md). We require a single such identification on the annulus. A separate disconnected twist of the parallel group would require another test. There is no rate requirement and the fields in the disk are unrestricted.

Use the identification to glue the disk bundle to the pullback vacuum on a second disk. Let $s$ be the positive sphere generator. On $S^2\times X$ define the sphere bit $l$ and the mixed class $\ell$ by
$$
        \widetilde w_2=t+l\bar s,\qquad
        \lambda= \lambda_* + s\ell,\qquad
        \ell\in H^2(X,\mathbb Z).
$$
The classes are independent of the cutting radius in the annulus. Here $t$ is the vacuum obstruction to vector structure. A magnetic shift of the reference path is discussed below.

**Why these are the full gauge bundle invariants.** The relevant low homotopy groups are given in [Kaidi, Tachikawa and Yonekura (2.3)–(2.4)](https://arxiv.org/pdf/2411.04344v1#page=7). In dimensions through six the classifying space has only $\pi_2=\mathbb Z/2$ and $\pi_4=\mathbb Z$ nonzero. Fix the map to $K(\mathbb Z/2,2)$, representing $\widetilde w_2$. The next stage is a fibration with fiber $K(\mathbb Z,4)$ and a degree-five obstruction. If a lift exists, the choices are a torsor for degree-four integral cohomology. The ambiguity from loops of the first-stage map vanishes since $H^1(S^2\times X,\mathbb Z/2)=0$. A change in the degree-four choice changes the rational Chern–Weil class $\lambda$ by that same class up to the generator sign. This follows by restriction to the fiber, where the normalized instanton on $S^4$ has unit absolute value. Equivalently, in degree four the translation action of the fiber adds its generator, since the fiber has no positive lower cohomology. There is no torsion in degree four.

Every $\widetilde w_2$ on this space lifts to an integral class $u$. A reference bundle exists by mapping the corresponding circle bundle through the cocharacter $(1/2)^{16}$ of $G$, representing the nonzero fundamental loop. Its normalized $\lambda$ is $-2u^2$ by the half-vector trace. This proves integrality on this space and supplies a reference for the torsor argument. Thus the glued gauge bundle extends over $B^3\times X$ precisely when
$$
                            l=0,\qquad \ell=0.                       \tag{4}
$$
Indeed a bundle on the ball product pulls back up to isomorphism from $X$, and zero relative data identify the boundary bundle with that pullback. Once the bundle extends, smooth boundary connections extend by a collar and the affine structure on connections. This assertion makes no claim about solving the equations through an end.

**Changing the comparison by an ordinary loop.** The cocharacter $(1/2,1/2,1/2,1/2)$ in the parallel $PSO(8)$ acts in four copies. Its image is $(1/2)^{16}$, so changing the frame by this loop switches $l$. All $D_4$ weights pair integrally with it. It does not change $\ell$, since the additional sphere can be formed with connection in the parallel algebra over $A_*$ and the mixed trace vanishes. This operation can add an ordinary magnetic charge to an actual exterior field. It preserves the character on the electric lattice, which is the invariant used in the W17 inclusion.

## 4. The sharp exterior coefficient

Let $j\in H^2(X,\mathbb R)$ be the class obtained by integrating $J$ over the plane, and use the Hodge norm on classes. We claim under the hypotheses of §3 that
$$
 \liminf_{R\to\infty}
   \frac{\int_{r_0<|y|<R}|\mathcal H|^2}{\log(R/r_0)}
        \ge \frac{\kappa^2}{2\pi}\|\ell+j\|_{\rm Hodge}^2.           \tag{5}
$$
The anti-self-dual components here require care. A term of the form $\langle B,F_X^-\rangle$ need not be absolutely integrable just from finite excess.

Take a smooth harmonic two-form $\eta$ on $X$. On each circle in the chosen end frame split the angular connection coefficient as $h+c$, where $h\in\mathfrak h$, $c\perp\mathfrak h$. Use the coordinate $\theta$ of period $2\pi$, without dividing by $r$. The orthogonality estimate of [the local theorem §5](k3-tubes.md) gives
$$
  \|c\|_4+\|d_*c\|_2+\|D_\theta^h a\|_2\le C\|M_\theta\|_2,
                  \qquad M_\theta=F_{\theta X}.
$$
Complete the disk connection by a collar interpolating linearly in $a,c$ to $A_*+h\,d\theta$, leaving $h$ unchanged, then extend $h\,d\theta$ over the opposite disk in the parallel algebra with a radial cutoff. The latter disk has zero mixed pairing. On the collar the vertical curvature along the interpolation is
$$
          (1-u)F_*+u F_X+(u^2-u)a\wedge a,\qquad 0\le u\le1 ,
$$
and the angular mixed component is $u M_\theta+(u^2-u)[c,a]$. The other collar components are the derivatives $a,c$ in the interpolation direction. These Chern–Weil integrals are unchanged by smoothing the collar parametrizations. Using the constant fiber instanton number to bound $\|F_X\|_2$ by $C(1+\|\Phi\|_2)$, we obtain
$$
 \left|\int_{D_r\times X}\lambda(F)\wedge\eta-\int_X\ell\wedge\eta\right|
 \le C_\eta\int_0^{2\pi}\|M_\theta\|_2(1+\|\Phi\|_2)\,d\theta.        \tag{6}
$$
In $d\theta\,dr/r$ the mixed norm on the right is square integrable by finite tension. The same holds for $\|\Phi\|_2$ on the end, where the actual energy weight is $r\,dr$. Hence the error has vanishing logarithmic mean by Cauchy–Schwarz. This argument also identifies $q_i$ exactly with $\int_X\ell\wedge\omega_i$.

For an orthonormal harmonic basis $\eta_\alpha$, the logarithmic means of the boundary integrals of $\mathcal H\wedge\eta_\alpha$ therefore converge to $-\kappa\int_X(\ell+j)\wedge\eta_\alpha$. The boundary dual forms have squared norm $2\pi r$. Project as in §2 and use Jensen's inequality in $dr/r$ on each component. The sum of the squared limiting pairings is $\kappa^2\|\ell+j\|_{\rm Hodge}^2$ because the four-dimensional Hodge star is an isometry. This proves (5).
**Sharpness for real forms.** Suppose $J$ is smooth and the departure from $A_*+h\,d\theta$ has compact support, with $h$ independent of radius outside that support. Then $S=\lambda(F)-\lambda(F_*)+J$ is compactly supported, and its class under integration over the plane is $\ell+j$. Take the harmonic representative $\alpha$ of this class and a smooth radial cutoff $\chi$ equal to zero near zero and one outside a disk. By the compact-support Thom isomorphism,
$$
         S=dC+d\left(\chi\frac{d\theta}{2\pi}\wedge\alpha\right)
$$
for a compactly supported three-form $C$. Taking $\mathcal H=-\kappa(C+\chi\,d\theta\wedge\alpha/(2\pi))$ attains the coefficient of (5) with bounded remainder. This gives a real Bianchi solution. Flux quantization, the field equation for the three-form and metric backreaction are additional requirements.

## 5. What remains when the mixed class vanishes

With $J=0$, finite exterior three-form energy implies $\ell=0$ by (5) and torsion freeness. Equation (4) then allows a bare gauge filling after at most the ordinary shift of §3. At a fixed angular connection $m\,d\theta$ in the parallel Cartan, first select a comparison with $l=0$. The relative bundle on the disk is then equivalent to the product with its prescribed framing. One way to see the relative statement is to compare the isomorphism on the glued sphere with the product on the second disk. Any discrepancy there is a bundle automorphism on that disk and extends across its reflected copy. Composing with its inverse fixes the framing.

In this class use the connection
$$
            A_*+m\,g(r/R)\,d\theta
$$
where $g$ is smooth, zero on $[0,1]$ and one on $[2,\infty)$. The exterior holonomy is fixed for every $R$. The mixed trace with $F_*$ vanishes, so the relative three-form can be zero. The excess tension is exactly
$$
      \frac{2\pi V_X |m|^2}{R^2}
                   \int_1^2\frac{|g'(s)|^2}{s}\,ds .
$$
This proves a zero infimum with no attainment for nontrivial holonomy. It is an energy comparison between admissible profiles. It gives neither a decreasing path from every stationary point nor control of tunnelling between them. Comparing fixed angular data globally also differs from holding the core width fixed.

The [finite check](checks/k3_charge.py) expands the curvature wedge and the squares on a general two-form in six dimensions, checks the ordinary loop on all weight residues, and integrates an example profile. Analytic estimates and bundle classification still need independent review. In the full theory a mixed gravitational contribution, other charges or a varying metric or coupling could modify the three-form inference. The calculation has used the specified product subtraction throughout.

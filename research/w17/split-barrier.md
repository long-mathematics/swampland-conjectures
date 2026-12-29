# The collective barrier for breaking a calibrated membrane

**A minimax result in the pure volume problem, 29 December 2026.** Consider the [60 special Lagrangian spheres](split-spheres.md) in the compact Ricci-flat smoothing $N_s$. Give them the orientations in the primitive relation and write
$$
       Z=\sum_a V_{a,s},\qquad \tau=\mathbf M(Z),\qquad
       \mu=\inf\{\mathbf M(C):\partial C=Z\}.
$$
All masses are geometric. Currents and fillings are integral throughout. Recall that $\tau\sim c s$ while $\mu$ is bounded above and below by fixed positive constants. The least filling need not lie in the specified relative class of the broken divisor. All fillings have the same quarter reading modulo integral charges.

A membrane on $Z$ has a stationary product configuration. Globally the internal cycle is null. A hole can remove its entire mass on a ball if the rim carries a filling of $Z$. The usual round-hole estimate balances area against volume, compare [Etheredge et al. §3.4, (3.17)–(3.18)](https://arxiv.org/pdf/2502.14951v1#page=27). We prove this estimate with its **leading coefficient** for the minimax over unrestricted integral currents in the product model. In particular reconnections, nonspherical holes, changes of multiplicity and diffuse motion are included subject to integrality and the path topology below.

## 1. Statement

Take $d\ge2$ and write $\omega_d$ for the volume of the Euclidean unit ball. In $\mathbb R^d\times N_s$ let $W_0$ be the product of the oriented plane and $Z$. Allow locally integral $(d+3)$-cycles $W$ agreeing with $W_0$ off a compact set. Define
$$
             \Delta(W)=\mathbf M(W\llcorner p^{-1}B)
                              -\tau\,{\rm vol}(B),
$$
where $p$ projects to the plane and $B$ is any sufficiently large ball. Let $\mathcal B_d$ be the infimum of $\sup_{t\in[0,1]}\Delta(W_t)$ over paths from $W_0$ to any configuration of strictly negative excess. Require continuity of $W_t-W_0$ for the integral flat norm
$$
                 \mathcal F_I(S)=
           \inf_{S=A+\partial B}\big(\mathbf M(A)+\mathbf M(B)\big).
$$
The decompositions use compactly supported integral currents. Additional flat transverse directions with compactly supported deformations give the same value, since orthogonal projection preserves the undeformed product, contracts mass and preserves path continuity. Lifting planar competitors gives the reverse comparison.

**Theorem.** There is a constant $C$ independent of sufficiently small $s$ such that
$$
  \omega_d(d-1)^{d-1}\frac{(\mu-C\tau)^d}{\tau^{d-1}}
       \ \le\ \mathcal B_d\ \le\
  \omega_d(d-1)^{d-1}\frac{\mu^d}{\tau^{d-1}} .                       \tag{1}
$$
The left numerator is taken with $\mu-C\tau>0$. For $d=2$ this gives a spatial barrier $\pi\mu^2/\tau$ to relative error $O(\tau)$. In the Euclidean worldvolume $d=3$ it gives $16\pi\mu^3/(3\tau^2)$ to the same relative accuracy. A common positive brane tension multiplies both costs. We do not assume a saddle exists or identify a decay exponent of the full theory.

For the upper bound choose a filling $C'$ with mass arbitrarily close to $\mu$. Delete the open ball $B_R$ times $Z$ and add the correctly oriented $\partial B_R\times C'$, equivalently subtract $(-1)^d\partial(B_R\times C')$ from $W_0$. This path is flat-continuous by using the product with the annulus as the difference filling. Its excess is
$$
      \omega_d\big(d\,\mathbf M(C') R^{d-1}-\tau R^d\big).
$$
Increase $R$ past the positive root and maximize. The rest of the proof gives the lower bound.

## 2. Low-mass slices can be filled cheaply relative to one integer

For a null three-cycle $T$ in $N_s$ denote its least filling mass by $F(T)$. It is subadditive and even. There are $m_0>0$, $A<\infty$, independent of $s$, such that
$$
       m=\mathbf M(T)<m_0\quad\Longrightarrow\quad
       \exists k\in\mathbb Z:
       \qquad m\ge |k|\tau,\qquad F(T-kZ)\le A m .                    \tag{2}
$$
Here null means bounding an integral current. This restriction is essential, since the individual spheres are nonzero homology classes.

Use disjoint fixed collars at the nodes, with a fixed interval of radial levels $r_0<r<2r_0$. Their metrics converge smoothly, up to any prescribed finite order, by [the metric estimates](split-spheres.md#3-the-uniform-inverse-and-the-correction). We use the slicing estimate and small-cycle isoperimetric inequality in [Wenger, Theorems 2.5 and 5.6](https://arxiv.org/pdf/math/0508072v1). The level manifolds and the compact exterior cut at $r_0$ are uniformly bi-Lipschitz to fixed compact smooth manifolds, allowing boundary in the latter case. Local cone inequalities there follow by straight contraction in uniformly controlled ball or half-ball charts. Thus the thresholds and constants for filling small cycles are uniform.

At a given node let $f(r)$ be the mass of $T$ in the part of that collar between $r$ and $2r_0$. For almost every $r$, the slice has mass $a(r)\le K(-f'(r))$. One can choose a regular slicing level with a two-cycle admitting a three-dimensional cap **on the level** of mass at most $f(r)/2$. Indeed small slices have cap cost at most $K'a(r)^{3/2}$. If no qualifying level existed almost everywhere, we would have $-f'\ge c_1 f^{2/3}$ wherever $f>0$, including levels with $a$ above the small-slice threshold by taking $m_0$ small. A zero tail on an interval gives qualifying levels directly. Otherwise integrate the inequality for the decreasing function $f^{1/3}$, whose singular decrease can only help. It gives $m^{1/3}\ge c_1r_0/3$, a contradiction. Choose levels with no mass of $T$ on them.

Close each inner part by its chosen cap, calling the result $T_a$. Then
$$
           \sum_a\mathbf M(T_a)\le m,\qquad
           \mathbf M(T-\textstyle\sum_a T_a)\le2m .
$$
The second current is a cycle in the fixed exterior and bounds there at cost $O(m^{4/3})$. In the first inequality the cap costs are absorbed by disjoint discarded portions of $T$. Each $T_a$ represents $k_a$ copies of its sphere in the local disk bundle. By the individual calibrations $\mathbf M(T_a)\ge |k_a|\mathbf M(V_{a,s})$. Since $T$ is null and the exterior remainder bounds, the [unique integral relation](split-nodes.md#5-the-relative-four-cycle-and-all-its-cup-products) gives $k_a=k$ for every $a$.

It remains to bound the cost of moving $T_a$ to $k V_{a,s}$. In the coordinates of [the radial strips](split-spheres.md#5-an-embedded-filling-with-uniform-mass-bounds), let $\xi=py\in T_xS^3$ and $h=|as|+|\xi|^2$, with $a$ here the nonzero local constant. The metric is uniformly comparable to
$$
                   h^{2/3}|dx|^2+h^{-1/3}|D\xi|^2 .
$$
In fact the Euclidean metric of the quadric is comparable to $h|dx|^2+|D\xi|^2$, and the Ricci-flat comparison factor is of order $h^{-1/3}$ from the scaled core and cone annuli. The homotopy $(x,\xi)\mapsto(x,t^2\xi)$ has uniformly bounded spatial Lipschitz constant for $0\le t\le1$. For the vertical directions use $t^2(h/(|as|+t^4|\xi|^2))^{1/6}\le t^{4/3}$. Its speed is bounded by $C t^{1/3}|\xi|^{2/3}$. Conjugate by the bounded scaled graph isotopy to retract to the calibrated sphere. The endpoint current is exactly $k V_{a,s}$ by constancy in top dimension. The homotopy formula now gives cost at most $C\mathbf M(T_a)$. Together with the exterior filling this proves (2).

## 3. Measuring a configuration by the filling distance of its slices

For almost every $y\in\mathbb R^d$ let $T_y$ be the internal oriented three-cycle cut by $p=y$, with product slice equal to $Z$. It is null. Indeed take almost every line parallel to a coordinate axis by slicing in the other $d-1$ variables. Projecting a strip of this four-dimensional slice to $N_s$ fills the difference of its end slices, and the slice sufficiently far out is $Z$. We use the bounded scalar
$$
                  u(y)=\min\{\mu,F(T_y-Z)\},\qquad
                  m(y)=\mathbf M(T_y).
$$
Thus $u=0$ outside a compact set, and $u=\mu$ at an empty slice.

Here are details on the estimates for $u$. Slices are measurable in the integral flat metric. This follows also by comparison along short coordinate segments using the preceding strip fillings and the usual Fubini slicing formula. On the fixed compact $N_s$ the truncated filling distance is Lipschitz for $\mathcal F_I$ on null cycles, with a possibly $s$-dependent constant. In a small flat decomposition $T-T'=A+\partial B$ the integral cycle $A$ can be filled at cost $O_s(\mathbf M(A)^{4/3})$. For large flat distances use boundedness. Slicing a flat decomposition in the product gives
$$
       \int \mathcal F_I(T_y-T'_y)\,dy\le\mathcal F_I(W-W')
$$
by coarea and commutation with boundary up to sign. In particular along every allowed path $u$ is continuous in $L^1$. These assertions only require the fixed-fiber isoperimetric constant.

Write $\nu=p_\#\|W\|$ for projected mass, and $\nu=b\,dy+\nu^\perp$ for its decomposition into absolutely continuous and singular parts. Then $u$ has bounded variation, and
$$
        b(y)\ge\sqrt{m(y)^2+|\nabla u(y)|^2}\quad\text{a.e.},
               \qquad \nu^\perp\ge |D^s u| .                        \tag{3}
$$
Here $D^s$ denotes the singular distributional derivative, with superscript unrelated to the smoothing parameter. We include the argument for several external dimensions. Compare [Rindler §§2–3](https://arxiv.org/pdf/2109.12447v4) on time slices and variation.

Decompose the oriented unit tangent multivector of $W$ orthogonally by internal and external degree. Let $j$ be the length of the component with $d$ external slots and $l$ that with $d-1$ external slots. Then $j^2+l^2\le1$. The measures $J=p_\#(j\|W\|)$ and $L=p_\#(l\|W\|)$ dominate $m\,dy$ and $|Du|$ respectively.

* For $J$ use coarea for the projection to all $d$ coordinates. The norm of contraction by their volume covector is $j$.
* For any unit external direction $e$, slice first by the $d-1$ coordinates in $e^\perp$. On each such line the change of $u$ between almost all pairs of levels is at most the mass of the strip projected to $N_s$, by the triangle inequality for $F$. Hence its one-dimensional distributional variation is bounded by the projected strip mass measure. For instance apply the interval bound to forward differences against nonnegative test functions and use Fubini. Integrating over lines and using coarea bounds $|D_e u|$ by $L$. Indeed the relevant Jacobian is the norm after contracting by the volume covector of $e^\perp$ and discarding all remaining external slots. Only the $d-1$ component contributes and this norm is at most $l$. The computation uses the ordinary area formula in product orthonormal frames.
* Apply these bounds for a countable dense set of $e$ to get $|Du|\le L$, with no dimension factor, by taking the norm of the Radon–Nikodym vector with respect to $L$. Finally the vector measure $(J,L)$ has variation at most $\nu$ by the pointwise sum of squares. This proves (3).

## 4. Keeping the sharp coefficient at all multiplicities

There is an issue with using $u$ directly to measure removed volume. A light slice can be close to a different multiple of $Z$ while having a filling distance strictly between 0 and $\mu$. We do not assume that least filling mass is homogeneous in the multiplicity.

In the interval $[0,\mu]$ mark the values
$$
        S=\{\min(\mu,F((k-1)Z)): k\in\mathbb Z\}.
$$
The set contains 0 and $\mu$. Its size is **uniformly bounded**. The cutoff form from [the lower bound for caps](split-spheres.md#5-an-embedded-filling-with-uniform-mass-bounds) gives $F((k-1)Z)\ge c_0|k-1|$, and $\mu\le C_0$. By (2), and increasing $A$ using $m\ge m_0$ for heavier slices, we get
$$
             \operatorname{dist}(u,S)\le A m
                         \quad\text{for every admissible slice}.      \tag{4}
$$
If $m<\tau<m_0$ then $k=0$ in (2), so $\mu-u\le A m$.

Set $a=A\tau$, $D(r)=\operatorname{dist}(r,S)$ and
$$
  w(r)=
  \begin{cases}
    0 & D(r)\le a,\\
    1-(a/D(r))^2& D(r)>a .
  \end{cases}
  \qquad G(r)=\int_0^r w(v)\,dv,\qquad \sigma=G(\mu).
$$
On either side of a marked point the integral lost is at most $a+\int_a^\infty(a/v)^2\,dv=2a$. Consequently
$$
                         \mu-C\tau\le\sigma\le\mu .                  \tag{5}
$$
Let $h=G(u)/\sigma$ and $p_*=d/(d-1)$. The function $h$ is compactly supported with values in $[0,1]$. It equals 1 when $m<\tau$. We claim
$$
              \Delta(W)\ge\sigma\,|Dh|(\mathbb R^d)
                                  -\tau\int h^{p_*}\,dy .           \tag{6}
$$
For $D(u)>a$, (3) and (4) give
$$
             b\ge w(u)|\nabla u|+\sqrt{1-w(u)^2}\,m
                       \ge w(u)|\nabla u|+\tau,
$$
since $\sqrt{1-w^2}\ge a/D$. For $D(u)\le a$ the absolutely continuous derivative of $G(u)$ is zero. Here either $b\ge m\ge\tau$ or $h=1$. Thus $b-\tau\ge\sigma|\nabla h|-\tau h^{p_*}$ everywhere up to null sets. The singular part costs at most $\nu^\perp$ by the bounded variation chain rule and $\operatorname{Lip}(G)\le1$. Equivalently, use the variation bound for Lipschitz compositions on open sets and the ordinary approximate derivative formula on the absolutely continuous part. This proves (6).

## 5. Crossing the barrier

Let $V=\int h^{p_*}\,dy$. By §3 and the Lipschitz maps just used, $V$ varies continuously along every admissible path. The Euclidean isoperimetric inequality and coarea give
$$
 |Dh|\ge d\,\omega_d^{1/d}\int_0^1|\{h>r\}|^{1/p_*}\,dr
           \ge d\,\omega_d^{1/d} V^{1/p_*},
$$
where the second inequality is the triangle inequality in $L^{p_*}$ applied to the level indicators. Hence
$$
            \Delta(W)\ge d\,\omega_d^{1/d}\sigma\,V^{(d-1)/d}-\tau V .
$$
At the start $V=0$. A negative excess can only occur past the positive root. Thus the path must cross the maximum at $V=\omega_d((d-1)\sigma/\tau)^d$, proving (1) by (5). The lower bound uses neither symmetry nor a choice of smooth moving parametrizations.

This also shows that, at fixed sufficiently small $s$, the infinite product is locally mass minimizing against compact perturbations in the integral flat topology. Indeed $V$ is continuous there and the right side is nonnegative for small $V$. The local assertion does not hold against arbitrary large replacements. The upper path explicitly reaches negative excess.

The [finite checks](checks/split_barrier.py) verify the multivector projections on integral frames, the scalar loss inequalities and the extrema in (1). The [metric checks](checks/split_spheres.py) separately verify the local determinant, link frame and weights. The estimates above do not include forces from bulk fields, worldvolume flux constraints or processes changing the class of allowed currents. A minimax width is also distinct from a dynamical tunnelling rate.

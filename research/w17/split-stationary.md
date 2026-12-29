# What a stationary conical tube would require

**An obstruction, 29 December 2026.** A nonzero field in [the fixed-metric evolution](split-waves.md) cannot be promoted to a smooth, strictly stationary solution of the two-derivative eleven-dimensional Einstein equation with the asymptotics below. This applies to the metric even if the form depends on time. There is a finite-radius version that uses a period in the core. Both results allow arbitrary topology in the core. There is no symmetry condition on the transverse fields.

## 1. Setting and conclusions

Take a smooth spacetime on $\mathbb R\times X$ with metric
$$
          \mathbf g=-V^2(dt+\theta)^2+h,\qquad K=\partial_t ,          \tag{1}
$$
where $V>0$, $\theta$ and the complete Riemannian metric $h$ are independent of $t$. Assume $X$ is connected, with no boundary, and $V|\theta|_h<1$ so that the chosen section is spacelike. Off a compact set take one end with model
$$
     (r_0,\infty)\times S^1\times F,\qquad
     h_0=dr^2+a^2 r^2d\phi^2+h_F,\quad a>0,
$$
where $F$ is closed and connected. For a constant $V_\infty>0$ assume
$$
    b=(h-h_0,V-V_\infty,\theta)=o(1),\qquad
                    \nabla^0 b=o(1/r)                               \tag{2}
$$
in product norms, uniformly at infinity. Two translation directions of a straight tube may be put on a torus when the metric descends with this section. The application has $F=T^2\times N^6$.

Suppose $\mathbf{Ric}(n,n)\ge0$ for every unit timelike vector. There is a complete spacelike graph with zero second fundamental form, constant positive Killing lapse and $\mathbf{Ric}(n,n)=0$ on its unit normal. In particular for the eleven-dimensional equation in [Gabella et al. (2.1)–(2.2)](https://arxiv.org/pdf/1207.3082v2#page=5), with $G$ the physical four-form and spatial decomposition $E=\iota_nG$, $B=G|_{n^\perp}$,
$$
     \mathbf{Ric}(n,n)=\tfrac1{12}
        \left(G_{nabc}G_n{}^{abc}+\tfrac1{12}G_{abcd}G^{abcd}\right)
                  =\tfrac13|E|^2+\tfrac16|B|^2 .                   \tag{3}
$$
Here the full contraction in the second term includes time, and form norms include the factorial. **The field vanishes throughout spacetime.** Also $V=V_\infty$, $\theta$ is exact and $h$ is Ricci flat. This conclusion uses neither the Chern–Simons equation nor a restriction of the electric sector. It also holds on the cover if only the metric descends under translations, by applying the geometric argument on the quotient and (3) upstairs.

We give the slice construction. In particular the assumption on a section in (1) does not presuppose a maximal section. For related maximal hypersurface questions with different asymptotics see [Chruściel and Wald](https://arxiv.org/abs/gr-qc/9304009v1).

## 2. Graphs on large truncations

Let $X_R$ be the region through $r=R$. In (1) replace $\theta$ by $s\theta$, $0\le s\le1$. The convergence condition on Ricci is needed only at $s=1$. For a graph $t=u(x)$ write
$$
    p=du+s\theta,\qquad W=(1-V^2|p|_h^2)^{1/2},\qquad
                g=h-V^2p\otimes p,\qquad N=-\mathbf g(K,n)=V/W ,
$$
using the interpolated ambient metric and future unit normal. The maximal equation is
$$
               \mathrm{div}_h(V^2p^\sharp/W)=0,\qquad
               u|_{\partial X_R}=0,\qquad W>0 .                    \tag{4}
$$
This is the first variation of $\int W\,d\mathrm{vol}_h$ since $K$ is transverse. The linearization in $u$ has divergence coefficient
$$
                V^2 W^{-1} h^{-1}+V^4 W^{-3}p^\sharp\otimes p^\sharp .
$$

We first derive estimates for every smooth solution of (4). The spacelike bound gives $|du|_h\le C$ uniformly, and $V|\theta|_h\le1-\delta$ for some fixed $\delta>0$ by (2) and compactness. Testing (4) with $u$ gives
$$
   0=\int_{X_R}\frac{V^2}{W}\langle p,p-s\theta\rangle_h,\qquad
          \int_{X_R}|du|_h^2\le C\int_{X_R}|\theta|_h^2=o(R^2) .     \tag{5}
$$
Indeed where $V|p|\ge1-\delta/2$ the integrand bounds $V^2|p|^2/W$ from below times $\delta/(2-\delta)$. Elsewhere $W$ has a positive lower bound and Young's inequality gives a lower bound $c|p|^2-C|\theta|^2$. All constants in (5) can be chosen independent of $s,R$.

It follows that $\sup_{r=R/2}|u|=o(R)$ uniformly. A value of magnitude at least $b_0R$ with fixed $b_0>0$ would, by the Lipschitz bound, imply magnitude at least $b_0R/2$ on a fixed positive angular interval times all of $F$ there for large $R$. Integrating the squared radial derivative from $R/2$ to $R$ along those rays with weight $r$, Cauchy–Schwarz and the zero outer value give a lower bound proportional to $R^2$.

For every sufficiently small fixed $\eta>0$ use the barriers
$$
                         \pm\eta R(1-r^2/R^2)
$$
on $R/2\le r\le R$. They are uniformly spacelike for large $R$. The positive one has strictly negative divergence in (4). In the product metric its Hessian is $-2\eta/R$ times the metric on the two cone directions and zero on $F$. The positive linearization coefficient is bounded above and below there. The connection change costs $o(1/R)$ and the derivatives of $V,\theta$ cost $o(1/R)$ by (2), with $\eta$ fixed. The negative barrier gives the reverse inequality. They bound $u$ on the inner boundary by the preceding height estimate. Comparison, or the second derivative test at an interior violation, bounds $u$ between them. On the outer wall tangential derivatives vanish and $|\partial_r u|\le2\eta$. In particular
$$
                   \sup_{\partial X_R}N=V_\infty+o(1).              \tag{6}
$$

## 3. Closing the continuity argument

Fix any sufficiently large $R$ so the preceding barriers give a strictly spacelike boundary estimate uniform in $s$. In this section constants may depend on $R$. The gradient bound on $u$ gives $|u|\le H_R$ by the boundary value. Let $A$ denote the second fundamental form and take the Riemannian Laplacian with sign $\mathrm{div}\nabla$ on the graph. Killing translation sends maximal graphs to maximal graphs, so normal variation gives
$$
                    \Delta_g N=(|A|_g^2+\mathbf{Ric}(n,n))N .        \tag{7}
$$
In detail, the derivative of the trace of $\nabla n$ under speed $Nn$ is $\Delta_g N-(|A|^2+\mathbf{Ric}(n,n))N$, by the normal acceleration $\nabla_g\log N$ and the Riccati equation. Tangential variation differentiates the zero trace.

We need the following bounds on this fixed compact region, uniform through the interpolation,
$$
\begin{split}
       \mathbf{Ric}(n,n)&\ge-C N^2,\qquad |\Delta_g u|\le C N^2,\\
       cN^2-C&\le|\nabla_g u|^2\le C N^2,\qquad
       |\nabla_g\log N|\le |A|+C N .                                \tag{8}
\end{split}
$$
Use a stationary orthonormal frame with timelike member $K/V$. The boost factor of $n$ is $N/V$, and $dt$ stays uniformly timelike with $dt(n)$ comparable to $N$, by $V|s\theta|\le 1-\delta$. Trace the ambient Hessian of $t$ on the graph for the Laplacian of $u$, since the graph is maximal. The squared tangential gradient is $\mathbf g^{-1}(dt,dt)+dt(n)^2$. To check the last bound differentiate $-\mathbf g(K,n)$. The normal derivative term involving $A$ costs at most $|K^\top||A|$ before dividing by $N$, with $|K^\top|\le N$. The other term involves the skew tensor $\nabla K$ on a graph unit vector and $n$. In an adapted basis one graph direction is the other unit vector of the boost plane, so its wedge with $n$ is bounded, and all other directions are unchanged by the boost. These contractions are $O(N)$ before division, sufficient for (8) since $N\ge\min V>0$.

At an interior maximum of $\log N+f(u)$,
$$
     |A|^2-|\nabla_g\log N|^2
          \ge -2C N|\nabla_g\log N|\ge -C'|f'|N^2 .
$$
Thus by (7)–(8), if $N$ there exceeds a fixed constant,
$$
      0\ge\Delta_g(\log N+f(u))
           \ge \left(c' f''-C''(1+|f'|)\right)N^2
$$
for convex $f$. Take $f(v)=\exp(L(v+H_R))$ with $L$ sufficiently large on $[-H_R,H_R]$. This rules out such a maximum. Together with (6) and bounded oscillation of $f$ it yields a uniform upper bound on $N$ for fixed $R$.

At $s=0$ take $u=0$. Openness follows by invertibility of the linearized Dirichlet problem. For closedness the bound on $N$ keeps all gradients in a compact subset of the spacelike region. The usual global gradient Hölder estimates for uniformly elliptic quasilinear divergence equations, then Schauder estimates in charts, give compactness in $C^{2,\alpha}$ for a smaller positive exponent. One can extend the flux law outside the attained range by continuing the radial potential $1-\sqrt{1-x^2}$, $x=V|p|$, with smooth uniformly positive bounded second derivative and quadratic growth, preserving uniform ellipticity. See [Gilbarg and Trudinger, chapters 6, 13 and 15](https://doi.org/10.1007/978-3-642-61798-0) for the elliptic estimates. The domains have smooth boundary and all coefficient bounds needed here are for fixed $R$. This proves existence for all $s$.

## 4. The capacity estimate

Return to $s=1$. By (7), timelike convergence and the boundary estimate,
$$
            \inf V\le N\le V_\infty+o(1) .                           \tag{9}
$$
In particular $W$ has a positive lower bound independent of $R$, so $g$ and $h$ are uniformly comparable. For fixed $r_1>r_0$ take $\chi$ equal to one through $r_1$ and to $\log(R/r)/\log(R/r_1)$ outside through $R$. Test (7) with $\chi^2 N$ and integrate by parts in $g$. Young's inequality gives
$$
 \begin{split}
   \int \chi^2N^2\left(|A|^2+\mathbf{Ric}(n,n)\right)
             +\tfrac12\int\chi^2|\nabla_g N|^2
   &\le 2\int N^2|\nabla_g\chi|^2\\
   &\le C\int_{r_1}^R \frac{dr}{r\log^2(R/r_1)}
     = \frac{C}{\log(R/r_1)} .                                       \tag{10}
 \end{split}
$$
The second inequality is where the two large transverse dimensions matter. Boundary terms vanish. Lipschitz testing follows by approximation.

Translate each graph in Killing time so it passes through a fixed point over the core. The compact gradient range, local height bounds and interior elliptic estimates as in §3 give a subsequential smooth limit on compact sets. Its metric is complete by comparison with $h$. The left side of (10) tends to zero on every fixed compact region. This proves the graph assertion in §1.

In (3) the field must now vanish everywhere on the limiting graph. Killing translation preserves the Ricci tensor, so the same test vanishes on every translate. These cover spacetime. We therefore have vacuum everywhere. For the remaining rigidity write $K=Nn+\beta$ on the limiting graph. The tangential Killing equation and $A=0$ say that $\beta$ is Killing for $g$. By (9) the constant $N$ is at most $V_\infty$, and $|\beta|^2=N^2-V^2$ implies $N=V_\infty$ and $|\beta|\to0$ on the end. The bounded vector field $\beta$ is complete. In coordinates given by translating the graph the spacetime metric is
$$
          -N^2\,dT^2+g_{ij}(dx^i+\beta^i dT)(dx^j+\beta^j dT).
$$
The flow of $-\beta$ untwists the shift, giving a product. Consequently $g$ is Ricci flat. Its Killing field satisfies $\Delta_g|\beta|^2=2|\nabla_g\beta|^2\ge0$, so decay and the maximum principle give $\beta=0$. Orthogonality to the limiting graph gives $\theta=-du$ in (1), and $h=g$.

## 5. A finite core test

One need not assume that the stationary region extends to infinity. Consider a sequence through radii $R\to\infty$ with (1), (3), $dG=0$ and the same end model and uniform estimates (2) on $r_0<r\le R$ at large $r$. Require uniform positive lower and upper bounds on $V$, a uniform gap $V|\theta|_h\le1-\delta$, a uniform volume bound in a fixed core and uniform comparison to the end model throughout the remaining annulus. The smooth interior derivative bounds of §3 may depend on the individual truncation. The final constants of (9)–(10) are uniform.

In the core through $r_1$ let $Z$ be a compact oriented four-cycle with a smooth compactly supported closed dual six-form $\rho$ there, uniformly bounded in $L^2(h)$. For example take a fixed inserted four-sphere at a point in the two spectator directions with a fixed tubular Thom form and uniformly comparable metrics on its support. The period $q=\int_Z G$ on the reference section is unchanged on the maximal graph by closedness. Thus, for some constants independent of $R$,
$$
    |q|^2=\left|\int B\wedge\rho\right|^2
          \le C\int_{X_{r_1}}|B|_g^2\,d\mathrm{vol}_g
          \le C'/\log(R/r_1).                                      \tag{11}
$$
This rules out a fixed nonzero period under these bounds. If only the metric descends on putting the translation directions on a torus, the same estimate holds using a compact dual supported in a single lifted chart of those directions. Integrate the Ricci bound in that chart, which costs at most the integral on the quotient.

This obstruction applies to the proposed smooth stationary continuation with the unit period of [the replacement](split-surgery.md). It does not constrain [the nonstationary initial data](split-pair.md) in this way. It leaves open horizons, ergoregions, degeneration or changes of asymptotics, time-dependent tubes, sources and corrections to the classical equations. It neither excludes all physical monopoles in the vacuum nor establishes a failing particle charge.

The [algebraic checks](checks/split_stationary.py) cover the graph symbol, boost, sign of every component in (3), and the capacity integral. The existence and compactness arguments above are analytic.

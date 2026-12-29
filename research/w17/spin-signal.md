# Successive free-fall readings of a spin meridian

**29 December 2026.** Use the [cylindrical pair](spin-cylinder.md) for either $\beta=(H-A)/32$ or $\beta=tA$ in the common five-dimensional vacuum. In the classical local development we can perform any finite number of successive ideal experiments, each with a common source event and a common receiver event for its two alternatives. The receiver of one experiment can be the source of the next. For an internal two-cycle $Q$ the relative ordinary gauge factor is exactly
$$
                            \exp(2\pi i\,\beta(Q))
$$
up to reversing orientation. The probes and the two alternating laboratories can all be in free fall. The azimuthal circumference, proper interval per experiment in the laboratories and proper travel time for each alternative stay between fixed positive constants. The laboratories can either start at rest increasingly far down the annulus or start at a bounded distance from the replacement with an increasing outward boost.

The number grows along a sequence with cone angle tending to zero. It is **not** a long-time comparison through the core. The experiments remain causally insulated from the initial core, and we make no assertion that the resulting signals get to infinity.

## 1. A vacuum annulus

Fix $n$ for now. Use $x>X_n$, $y=n(x-X_n)$, $z$ the axial coordinate and $T$ time, before the common length factor $B$. In this note $y$ is a distance. On compact subsets of $y>0$ for bounded $z$ the data as $L\to\infty$ have $G=0$, initial velocity zero and spatial metric divided by $B^2$ tending smoothly to
$$
        dy^2+(X_n+y/n)^2d\phi^2+dz^2+d\xi^2+g_X.
$$
The field and velocity vanish **exactly** on the subsets for large $L$. The source terms of the lapse equation vanish there and the radial gauge profile is one. To check the metric assertion apply the [edge comparison](spin-cylinder.md#3-an-exact-product-near-the-surgery) through any fixed outer radius. The central source still agrees with $u_0$, extended by zero, in an axial strip whose edges go to infinity. The unmodified parabolic lapse therefore converges to $N_0=n$ on the stated subsets.

There are local development charts in which, on compact subsets of
$$
                     y>|T|,                                        \tag{1}
$$
the metrics divided by $B^2$ converge smoothly to
$$
        -dT^2+dy^2+(X_n+y/n)^2d\phi^2+dz^2+d\xi^2+g_X .
$$
Indeed on the initial annulus the data are a vacuum three-metric with zero second fundamental form, times the spectator and the unchanging Ricci-flat $X$. Develop the three-metric in four dimensions and take the product. Vacuum uniqueness and the zero field evolution give the required local solution, including the unchanging flat character under time identification. There is no rescaling of $X$ in this convergence.

For the continuous-dependence step one can use the [wave-coordinate reduction, §3](https://arxiv.org/pdf/gr-qc/0608108v2#page=5) as in the [one-flight argument](vacuum-signal.md#1-an-exterior-vacuum-domain). The light cones of a compact subset of (1) back to time zero have a positive gap from $y=0$. Enlarge the initial set slightly within the open annulus. In wave-map gauge relative to the flat reference four-metric, local Sobolev estimates for the quasilinear wave system, applied through finitely many time slabs in the regular reference domain, give existence and convergence on the smaller set. The strict gap absorbs changes in the cones. This is for fixed $n$ and a fixed finite domain each time. The constraints propagate and rotations and reflections can be retained in the comparison gauge. Only the metric requires these symmetries. The flat character need not be reflection invariant.

## 2. Two laboratories and two paths

In the comparison metric put the laboratories at $z=\xi=0$, $\phi=0,\pi$ with
$$
        y(T)=d+vT,\qquad 0\le v<1,\qquad
        \gamma=(1-v^2)^{-1/2}.
$$
They are radial timelike geodesics. For $m$ experiments use events at $T_j=j\gamma s$, $j=0,\ldots,m$, on alternating laboratories. Here $s$ is the time interval in either laboratory before multiplication by $B$. Put
$$
     R_j=nX_n+d+vT_j,\qquad x_j=R_j/n .
$$
Develop the cone with ordinary radius $nX_n+y$ and angle $\phi/n$. Two straight chords in spacetime join each pair of successive events using angular changes $\pm\pi/n$. Their squared proper times before scaling are
$$
  \begin{aligned}
    p_j^2
       &=(\gamma s)^2-(R_{j+1}-R_j)^2
                          -4R_jR_{j+1}\sin^2(\pi/(2n))\\
       &=s^2-4R_jR_{j+1}\sin^2(\pi/(2n)).                         \tag{2}
  \end{aligned}
$$
In particular they are timelike if $\pi\sqrt{x_j x_{j+1}}<s$.

They stay strictly in (1) provided
$$
                d>(1-v)T_m,\qquad p_j^2>0 .                       \tag{3}
$$
In fact for the developed spatial chord $q(T)$ the function $|q(T)|^2-(nX_n+T)^2$ is strictly concave, with positive endpoint values by (3). This also gives a margin for the homotopy obtained by decreasing $T$ to zero along each path while keeping all spatial coordinates fixed.

## 3. Two choices of scales

Fix $s=2\pi(X_\infty+1)$ and take $n=(m+10)^6$, increasing it further for finitely many small $m$ if needed.

* At rest, take $v=0$ and $d=3(m+1)s$. The gap in (3) grows, while all $x_j$ tend uniformly to $X_\infty$.
* For a launch at bounded distance, take $d=1$ and $\gamma=(m+1)^2(1+s)$. Then
$$
          (1-v)T_m=\frac{ms}{\gamma(1+v)}<1/2 .
$$
  Again $x_j\to X_\infty$ uniformly since $\gamma m/n\to0$. The initial radial distance from $x_c$ has limit $B(1-r_c+d)$, where $f_n(r_c)=x_c$. First let $L$ grow at fixed $n$ and then choose it large enough at each step. The convergence of the radial integral follows from the same initial comparison, now also on the inner profile.

In both cases the circumference tends uniformly to $2\pi B X_\infty$, including during the flights since (1) and convexity of the norm put the angular radius between $X_n$ and the larger endpoint value. The flight times tend uniformly to $B\sqrt{s^2-\pi^2 X_\infty^2}$. The laboratory boost in the second choice is large. The individual launch energy divided by probe rest mass **in the emitting laboratory** nevertheless stays bounded. In the comparison metric it equals
$$
  \frac{\gamma(\gamma s-v(R_{j+1}\cos(\pi/n)-R_j))}{p_j}
      =\frac{s+\gamma v R_{j+1}(1-\cos(\pi/n))}{p_j}.
$$
The correction in the numerator is $O(\gamma/n)$. This calculation says nothing about the cost of preparing both moving laboratories.

## 4. Finite pairs and the gauge reading

For each chosen finite schedule take $L$ sufficiently large. Use actual free-fall laboratory curves with their corresponding initial radial velocities in orthonormal frames and mark the events by laboratory proper time. They converge to the reference ones, with rotation by $\pi$ exchanging the laboratories. Each connecting geodesic persists by the inverse function theorem for the endpoint map, since the developed metric is flat in the four external dimensions and the endpoints are nonconjugate there. Use this map in the four-dimensional factor, keeping the spectators fixed. Reflection exchanges the two alternatives for a given flight, hence their proper times agree exactly. All strict conditions and winding classes survive. Each schedule involves finitely many events and finite boosts, so errors in all the bounded quantities can be made smaller than $1/m$ by a single choice of $L$. We use no uniform lifetime theorem in $n$.

Traverse one alternative and return along the other in reverse. The resulting loop winds once around the tube. The time contraction in §2 and a deformation in the initial annulus reduce it to a meridian inside a compact comparison domain. By taking a little margin the same holds in the finite pairs. Evaluate the ordinary degree-four character on this loop times $Q$. It is flat on the swept chain. The class pulled back from $X$ gives zero on the product with the loop, and the initial angular term is $\vartheta\smile\beta$. This proves the exact relative phase. For a smooth closed stationary internal surface the product with each timelike geodesic also solves the classical test membrane area equation, since the ambient metric is a product and the field strength vanishes there. The area terms agree by reflection.

This is an ideal relative action, with the conventional flux shift already separated. The calculation assumes no quantum coherence theorem, no absence of additional phases and no classification of the probes as single-particle states. It cannot by itself exclude a [pulse interpretation](pulse.md). The nonzero compact period in the first family supplies additional topology, and also raises a separate question about how long the interior can stay regular.

[Checks of the chord, null margin, launch energy and schedules](checks/spin_signal.py)

# Outgoing signals from both receivers in the small-cost pairs

**29 December 2026.** In the [wide spin pairs](spin-dilution.md) there is an ideal two-probe test of one winding in the classical development. Two sources and two receivers have two assignments to one another. All four flights are timelike with no applied force in the appropriate probe metric. The two assignments have equal area action and relative ordinary gauge factor $\exp(2\pi i\,\beta(Q))$ for a two-cycle $Q$. Either orientation is possible. Each receiver event also emits a signal on a **future-complete null geodesic to unbounded radius**, with the internal size tending to the chosen vacuum size.

The test takes place before a signal from the core can reach either receiver, and the two outgoing signals escape separately. This controls more than the sign of an initial expansion. It does not construct a common late receiver of both records, initial preparation from infinity, quantum coherence of the apparatus or long evolution of the central filling.

## 1. The spherical comparison and its equations

Use external lengths divided by $L$ throughout, with the spectator and internal units restored in the metric below. Write $(X_1,Y,z)$ now for the divided Cartesian coordinates, $\rho$ for their radius. Use the comparison data of [§4 of the construction](spin-dilution.md#4-a-spherical-comparison-outside-a-slab), on the whole external three-space. They have
$$
   \Psi_0=1+\lambda U(\rho),\qquad
   g_{\rm sp}=L^2\Psi_0^{4/7}\delta_3+\Psi_0^{4/7}g_X+d\xi^2,
      \qquad G=0 .
$$
The velocity is $k(g_{\rm sp}-9d\xi^2)$ with $k$ the scalar root, using a convention in which the second fundamental form is half the normal metric derivative. In particular $Lk$ and its derivatives are $O(\sqrt{\lambda})$ and compactly supported. The physical and comparison data agree in metric, second fundamental form and field strength except on a set inside
$$
                          |Y|<d,\qquad \rho<5.                       \tag{1}
$$
We also use agreement on the central annulus away from the actual support in (1). A flat character is retained locally in the physical data.

Use the vacuum spacetime ansatz
$$
     \mathbf g=L^2 e^{-V}g_4+e^{2b}g_X+e^{2c}d\xi^2,
                \qquad V=6b+c,\quad w=(b,c)^t .
$$
Here $g_4$ is the divided four-dimensional Einstein metric. Substitution gives
$$
  {\rm Ric}_4=\partial w^t D\,\partial w,\qquad
  \square_4 w=0,\qquad
  D=\operatorname{diag}(6,1)+\tfrac12(6,1)^t(6,1).
$$
Indeed the two fiber Ricci equations in the horizontal metric are the vanishing of $\square b+\nabla V\cdot\nabla b$ and the same expression for $c$. The conformal change cancels both drifts. In the horizontal equation the Hessian of $V$ cancels the conformal Hessian, leaving the two individual warp squares and half the volume-gradient square. The fiber metrics need only be Ricci flat. Thus $\Phi=(D/2)^{1/2}w$ is a vector of ordinary massless scalars with $\operatorname{Ric}_4=2\,\partial\Phi^t\partial\Phi$.

The initial Einstein spatial metric is $\Psi_0^{16/7}\delta_3$. The Einstein second fundamental form is zero, since the horizontal rate $k$ plus half the volume rate $(6k-8k)/2$ vanishes. The scalar velocities need not vanish. The initial positions are $b=(2/7)\log\Psi_0$, $c=0$. In the divided metric the velocities are obtained by multiplying $(k,-8k)$ by $L e^{-V/2}$. These comparison data converge smoothly to flat data as $\lambda\to0$, independently of $L$.

## 2. The exterior triangle

Use $g_4=-\Omega^2du\,dv+r^2 d\omega^2$ with round unit sphere metric $d\omega^2$. Write $l=r_v$, $\nu=r_u$, $f=1-2m/r$. Use the [spherical equations of Luk, Oh and Yang](https://arxiv.org/pdf/1605.03893v1#page=2), with squared scalar derivatives summed over components. Explicitly
$$
 \begin{split}
       \Omega^2&=-4\nu l/f,\qquad l_u=\nu_v=2m\nu l/(fr^2),\\
       m_u&=fr^2|\Phi_u|^2/(2\nu),\qquad
       m_v=fr^2|\Phi_v|^2/(2l),\\
       (r\Phi_v)_u&=-l\Phi_u,\qquad (r\Phi_u)_v=-\nu\Phi_v .
 \end{split}                                                        \tag{2}
$$
Set $u=-r,v=r$ on the initial slice. Initially $r=\rho\Psi_0^{8/7}$ is increasing and $l=-\nu=1/2$. Also
$$
        f=(1+(8/7)\rho\partial_\rho\log\Psi_0)^2 .
$$
Thus $0\le m\le C\lambda$, $m/r\le C\lambda$ there, using the radial profile and its $1/\rho$ tail.

Fix $b_*>0$ independent of $\lambda$ and work on $v\ge-u\ge b_*$. For sufficiently small $\lambda$ this entire triangle is regular with
$$
   l=\tfrac12+O_{b_*}(\lambda),\qquad
   -\nu=\tfrac12+O_{b_*}(\lambda),\qquad
   \Omega=1+O_{b_*}(\lambda),\qquad
   r=\tfrac12(v-u)(1+O_{b_*}(\lambda)).                               \tag{3}
$$
To see this, bootstrap $r\ge v/3$, $l>0$, $\nu<0$, $f>0$. By monotonicity from the two initial feet, $0\le m\le C\lambda$, so $f$ is close to one. At fixed $v$ the integral of $|\nu|/r^2$ from the initial slice is at most $3/v$, and at fixed $u$ the integral of $l/r^2$ is at most $1/(-u)$. Apply these to the logarithmic equations for $l,-\nu$. Integration of $l$ from $v=-u$ gives the stated estimate for $r$ and a strict improvement of the bootstrap.

On compact subtriangles the last two equations of (2) are linear transport for the weighted scalar derivatives, with bounded coefficients. Gronwall bounds both, then $m_u,m_v$ are bounded. Successive differentiation of the transport system controls all finite derivatives, with highest derivatives entering linearly. This gives continuation as in [the exterior proof](chl-exterior.md#3-escape-from-the-outer-region). We have only used the vanishing Einstein second fundamental form to initialize $l,-\nu$. The same bounds in the past hold with scalar velocities reversed.

At fixed $u$, $r\to\infty$ as $v\to\infty$. Cauchy–Schwarz in $u$ at fixed $v$, using $m_u$ and the same $3/v$ bound, gives
$$
           |\Phi(u,v)-\Phi(-v,v)|^2\le C\lambda/v .
$$
The initial value on the right of the difference tends to zero. Consequently $V\to0$, and the lifted radial null line at fixed internal and spectator position has infinite affine length, with differential proportional to $e^{-V}\Omega^2\,dv$. Movement in the fibers can only narrow the projected causal cones.

## 3. A bound on angular catch-up

Consider the entire future outgoing radial line $u=-a$ at direction $\omega_0$, with $a>b_*$. Any initial foot of a causal curve to any point on this line has initial Einstein radius $R_i\ge a$, by monotonicity of $u$. The **angular** displacement from the foot satisfies
$$
       \operatorname{dist}_{S^2}(\omega_i,\omega_0)
                   \le (1+C_{b_*}\lambda)\arccos(a/R_i).             \tag{4}
$$
This is uniform out to infinite radius. In fact $u,v$ are nondecreasing on the curve and (3) gives
$$
                 |d\omega|\le (1+C_{b_*}\lambda)
                                    \frac{2\sqrt{du\,dv}}{v-u}.
$$
In the open region $u<-a$ put
$$
                   F(u,v)=\arccos\frac{v+u+2a}{v-u}.
$$
Both partials are negative and $F_u F_v=(v-u)^{-2}$. Hence $-dF$ dominates $2\sqrt{du\,dv}/(v-u)$ by the arithmetic-geometric mean inequality. Its total decrease is $\arccos(a/R_i)$, proving (4) by continuity. Once the curve has $u=-a$ no further angular motion is possible.

Take $\omega_0$ to be either of the two $Y$ directions. For a possible foot in (1), $R_i$ is bounded by 6 for small $\lambda$. Thus (4) implies
$$
           \pm Y_i=\rho_i\cos\operatorname{dist}_{S^2}(\omega_i,\omega_0)
                         \ \ge\ a-O_{b_*}(\lambda).
$$
For $a>2d$ fixed and small enough $\lambda$ this excludes **every** foot of disagreement. Consequently the whole radial line, including its affine-complete future, belongs to the domain determined by the common initial data. The bound uses compact radial support of the disagreement. A fixed angular error would not give this conclusion for unrestricted $R_i$.

## 4. The four flights

Use the comparison chart $T=(u+v)/2$, $R=(v-u)/2$, including the past triangle by the corresponding initial parametrization. The radius $R$ agrees with the Einstein radius initially. On fixed compact sets with $R-|T|>b_*$ the metrics and scalars converge smoothly to their flat values by (2) and continuous dependence, also with derivatives. The only length divided out of the four-metric is $L$. The compact internal factors are accounted for by the warp equations.

Let $R_0=1/16$, $\tau=4R_0/5$ and $d=R_0/100$. Take $b_*=R_0/20$. Use two sources on opposite $X_1$ directions at $R=R_0$, $T=-\tau$, and two receivers on opposite $Y$ directions at $R=R_0$, $T=\tau$. All are on the equatorial plane $z=0$. The four connecting chords in flat spacetime have speed squared $25/32$. Their spatial radii satisfy
$$
              R(T)^2-T^2=R_0^2/2-7T^2/32\ge 9R_0^2/25 .
$$
In fact $R(T)-|T|\ge R_0/5$ since the speed is strictly below one. Their causal cones toward time zero meet that slice only where
$$
        R_0/5\le x/L\le 9R_0/5,\qquad |z_{\rm original}|/L\le\tau
$$
in the flat limit, with $x$ here the original cylindrical radius. This follows by placing a Euclidean ball of radius $|T|$ at each point of the chord.

These sets have strict clearance inside a common initial annulus, for example $R_0/8<x/L<2R_0$, $|z_{\rm original}|/L<2R_0$. There $\Psi=\Psi_0$, the radial lapse and size modification are trivial, and $A=1$ since $x<L/4$ and the steps have not begun. Hence $G=0$ there **even inside** the angular support of $\Theta$. By continuous dependence and strict clearance the same inclusion of the causal feet holds for small $\lambda$ and nearby flights. Concretely, on these bounded comparison domains the causal speeds in Cartesian comparison coordinates differ from their flat bounds by $o(1)$, and initial Einstein and Euclidean radii agree to relative $O(\lambda)$.

For a fixed smooth stationary internal surface representing $Q$, the test membrane area along a product flight is its reference area times $L$ times the proper length in $e^{4b-V}g_4$. This follows by multiplying the area factor $e^{2b}$ with the horizontal line factor $e^{-V/2}$. The internal stationarity and the external geodesic equation are precisely the normal area equations on this product. The form force vanishes. Alternatively the factor defines the corresponding ideal particle action. In this metric each flat chord persists as a timelike geodesic between the chosen endpoints by invertibility of the flat endpoint map. Reflections in the comparison metric equate the lengths. No symmetry of the fields in the distant altered region is needed.

The direct assignment minus the crossed assignment is a closed one-cycle. Contracting time to zero gives a square of winding one up to a small deformation. The contraction stays in the common development by the same clearance test. The ordinary character is flat there. At time zero it evaluates on the square times $Q$ by the one angular period of $\Theta$ and the class of $b_\beta$. This gives the claimed gauge factor, as a relative contribution independent of any exchange sign. The flat pullback from $X$ makes no contribution.

Finally the future radial rays of both receivers have $a=R_0-\tau=R_0/5>2d$ in §3. The flights and both rays thus fit in the development determined by the same physical initial data. More explicitly, take the open agreement region including the annulus, the two outer half spaces beyond the slab and the far exterior. Restrict the comparison solution to its domain of dependence there, retaining the flat character by time transport. All the asserted comparison regions have margins from the initial disagreement. This solution can be joined to an initial neighborhood of the remaining compact data, modulo the spectator translation, by local Cauchy uniqueness. In making the join one may use nested open agreement sets with a buffer at their compact inner boundaries. Use a short common time strip there and keep the comparison beyond the strip only inside the domain of the smaller set. The causal equations are local. In wave coordinates the metric obeys the Einstein wave system and the closed form with its dual evolution has the Maxwell principal part, with the Chern–Simons term algebraic in the field strength. The zero field is therefore propagated in the common domain. No regular extension through the core for arbitrarily late time was used.

[Checks](checks/spin_escape.py) verify the scalar normalization, the radial and angular comparisons, timing and winding. The result supplies two escaping classical channels. The relative phase is a joint observable. No inference about the separate single-detector probability, or about the microscopic identity of an end, follows from these channels alone.

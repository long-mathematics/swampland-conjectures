# Many timelike readings survive linearly growing radiation energy

**29 December 2026.** Use the fixed-product, linear bulk theory of the [two-path measurement](moving-signal.md). There is a way to relax the initial field choice. Add an arbitrary smooth source-free solution, regular through the brane, invariant along the common $z$ direction and with energy per unit $z$ bounded by $C L$. For the harmonic vector reading at **one fixed radius** $r=L^{1/4}$, the fraction of experiments in the middle with phase error larger than any fixed tolerance tends to zero. Average uniformly over longitudinal position and starting time. The same holds for any finite list of charges. No isotropy, frequency cutoff or incoming radiation condition is needed for the harmonic fields.

For a prescribed internal surface this needs extra regularity at constant speed. With smooth start and finish the original energy bound suffices even on a fixed surface by §4. A single preassigned trial has no such protection. We give an explicit perturbation of cost $O(1/r)$ changing it by a fixed amount.

## 1. Starting the unperturbed experiment later

Put $u=0$ at the middle, use path speed $v\in(0,1)$, and choose
$$
        |u|\le L/16,\qquad 0\le t_0\le L/16,\qquad
        1\ll r\le L^{1/3}.
$$
Use the same mirrored semicircles at fixed $u$, starting at $t_0$. For all large $L$ the past domains for the comparisons below stay in the straight portion with room to spare. In this range the unperturbed answer is
$$
             p(Q)+O_Q\big(r^2/L+L^2 e^{-\epsilon r}\big)\pmod 1.     \tag{1}
$$
Indeed the [field comparison](moving-signal.md#4-size-of-the-errors) gives $O(L^{-1})$ errors for harmonic fields, and $O(L^{-2})$ errors for their spatial derivatives, for times up to $L/8$ in this range. Apply the same spherical means formula to derivatives on the initial ball. The positive modes still have exponentially small errors by the cutoff energy argument. The initial spatial circle reading follows by the same exterior cylinder, now with its rim at $u$.

To advance that rim in time from zero to $t_0$ integrate the electric field around the circle over the time interval, paired with the internal cycle. The infinite harmonic electric field is a gradient. The finite correction has circulation $O_Q(r^2/L^2)$ by subtracting its value at the center of the disk, since the integral of a constant one-form on a circle vanishes. This costs $O_Q(r^2/L)$ over the time interval. Positive modes on the rim cost $O_Q(Lr e^{-\epsilon r})$. The two short timelike strips now give (1) as before. This argument uses no future knowledge of the turns.

## 2. A spacetime estimate at a single radius

Let $\psi(u,t_0)$ be the extra **real** phase in turns of the two paths, for a homogeneous perturbation of a single harmonic Maxwell field. Write $\mathscr E$ for its ordinary spatial field energy in the three external spatial dimensions. Then
$$
                 \int_{\mathbb R^2} |\psi(u,t_0)|^2\,du\,dt_0
                           \le C_v r^3\mathscr E .                    \tag{2}
$$
Here the free initial perturbation is evolved as a homogeneous field on the whole product. Only its values in the middle are needed.

Work in temporal gauge and write the free spatial potential as a sum of two half-waves in the three external variables. This is legitimate in the finite-energy norm. At time zero take the transverse potential from the curl-inverse of the divergence-free magnetic field and the velocity from the electric field. There is no square-integrable zero-frequency term. For a half-wave write $\xi=(k,\zeta)$ with longitudinal frequency $k$, transverse frequency $\zeta\in\mathbb R^2$, and $\omega=(k^2+|\zeta|^2)^{1/2}$. Denote its amplitude by $a(k,\zeta)$. The sum of the integrals of $\omega^2 |a|^2$ is bounded by a constant times $\mathscr E$.

Let $y_\pm(\tau)$ be the two transverse paths on $0\le\tau\le\pi r/v$. The multiplier in the path integral, with one of the frequency signs chosen, is
$$
 K(\omega,\zeta)=
    \sum_{\pm}(\pm1)\int e^{i\zeta\cdot y_\pm(\tau)-i\omega\tau}
                                  \dot y_\pm(\tau)\,d\tau .
$$
It obeys
$$
                    |K|\le C_v r\min(1,\omega r).                   \tag{3}
$$
The two lengths give the large-frequency bound. Subtracting one from each exponential does not change the result because the endpoint displacements agree. This gives the small-frequency bound using $|\zeta|\le\omega$.
Now change polar coordinates at **fixed** $k$ from $\zeta$ to $(\omega,\theta)$. Crucially the measure is $\omega\,d\omega\,d\theta$. Plancherel in $u,t_0$ and Cauchy–Schwarz in $\theta$ bound the left side of (2) for one half-wave by a constant times
$$
    \int_{\omega>|k|}\!\!\omega^2
         \left(\int |K|^2 d\theta\right)\left(\int |a|^2 d\theta\right)
                         dk\,d\omega .
$$
The half-wave energy uses the weight $\omega^3 dk\,d\omega\,d\theta$. By (3) the ratio is bounded by
$$
        C_v\sup_{\omega>0}\frac{r^2\min(1,\omega r)^2}{\omega}
                              \le C_v r^3 .
$$
This proves (2) first for frequency truncations and then by continuity. For smooth data this gives the usual path pairing. One may smooth the potentials in space, apply the estimate and pass to the limit locally. The change of variables gives no grazing loss as $|\zeta|\to0$. Also the proof works unchanged for every mass $m\ge0$ with $\omega^2=k^2+|\zeta|^2+m^2$. The lower endpoint of integration changes but the Jacobian and estimate are identical.

## 3. What the energy controls

The sampling rectangle of §1 has area $L^2/128$. For $\mathscr E\le C L$ the mean square extra phase is at most
$$
                              C' r^3/L .                            \tag{4}
$$
At $r=L^{1/4}$ this tends to zero, as does the deterministic error in (1). In particular for fixed nonintegral $p(Q)$ write $d$ for its distance to the nearest integer. The fraction of trials within $d/2$ of an integer tends to zero. This follows by the real bound and Chebyshev's inequality on the circle. A union bound suffices for any fixed finite set. One may use any growing radius with $r^3=o(L)$ and $L^2 e^{-\epsilon r}=o(1)$.

For the full three-form perturbation assume finite field energy, still per unit $z$, and no change of either source. Use the spatial potential $d^*\Delta^{-1}\delta\mathcal B$ and initial velocity $\delta\mathcal E$ for the smooth homogeneous difference from (2) of the [signal calculation](moving-signal.md#2-linear-bulk-data). Here $\delta$ denotes a change of field. Both data are co-closed, and their free wave in temporal gauge has the prescribed field strength. This follows by the spatial Hodge identities, or in Fourier variables and internal eigenforms away from the measure-zero origin. Flat changes have zero relative coupling on the contractible external loop times a cycle. Only the potential components of bidegree $(1,2)$ in external space and $X$ enter. For these, before integrating over an internal surface, the extra path integral is a two-form $\Psi(u,t_0)$ on $X$. Summing the massive versions of (2) over an orthonormal eigenbasis gives
$$
     \int_{\mathbb R^2}\|\Psi(u,t_0)\|_{H^s(X)}^2\,du\,dt_0
                      \le C_v r^3 \mathscr E_s ,                    \tag{5}
$$
where the energy of each mode is weighted by $(1+m^2)^s$ and $m^2$ is its internal eigenvalue.

For a fixed smooth embedded representative surface use $s>2$ for the codimension-four trace. In a flattened chart Cauchy–Schwarz in the four normal Fourier frequencies suffices since $(1+|\xi|^2)^{-s}$ is integrable there. Then (4) holds with $\mathscr E_s\le C L$. There is no need for this extra regularity in the harmonic-only statement.

Alternatively take any fixed representative and move it by small ambient diffeomorphisms isotopic to the identity. Compose short flows of finitely many smooth vector fields spanning the tangent space everywhere, and sample the flow parameters uniformly in a small box. At every point of $X$ evaluation in the parameters is a submersion with uniformly bounded pushforward density. Indeed near each point six of the parameters give a nonsingular local coordinate change with determinant bounded below, uniformly on a small enough box by compactness and a finite cover. Area distortion is uniformly bounded as well. Thus the expected square of the integral of a two-form on the moved surface is bounded by a constant times its squared $L^2(X)$ norm by Cauchy–Schwarz and Fubini. Now (5) at $s=0$ gives (4) in the joint sampling. The unperturbed error is uniform in these representatives by the area bound. This concerns prescribed classical probes and does not assert that their internal deformations are quantum particle states.

## 4. Removing the internal derivative loss by changing the timing

There is an improvement if the speed profile can be chosen. Keep the two semicircles but start and finish the motion smoothly. Take smooth paths $Y_\pm(\sigma)$ on the unit circle for $0\le\sigma\le1$, reflected into each other, constant near the endpoints. Use
$$
            y_\pm(\tau)=rY_\pm(\tau/T),\qquad
            T\ge 2r\max_\pm\|Y'_\pm\|_\infty,\qquad T=o(L).
$$
The experiment is strictly timelike. In (1) the time-strip error is now $O_Q(rT/L)$ and the other terms are unchanged. The electric cancellation is pointwise under reflection with this timing too.

In addition to the endpoint cancellation the multiplier has arbitrarily fast high-frequency decay. For every fixed integer $n\ge1$,
$$
            |K|\le C_n r\min\{\omega T,(1+\omega T)^{-n}\}.          \tag{6}
$$
Indeed the normalized phase is $\zeta\cdot rY_\pm/(\omega T)-\sigma$ up to frequency sign. Its derivative has magnitude at least $1/2$ and all positive order derivatives are bounded uniformly. Integration by parts against the compactly supported amplitudes $Y_\pm'$ proves the large-frequency bound. Endpoint displacement cancellation proves the small one as before.

Consequently at $T\ge1$ the estimate (5) improves to
$$
     \int_{\mathbb R^2}\|\Psi(u,t_0)\|_{H^s(X)}^2\,du\,dt_0
                      \le C_s r^2 T\,\mathscr E_0                    \tag{7}
$$
for **any fixed** $s\ge0$. In fact the ratio in the proof is bounded by the supremum of $(1+m^2)^s |K|^2/\omega$. Put $x=\omega T$, use $m\le\omega$, and choose $n>s+1$. Then $(1+x^2)^s\min(x^2,(1+x)^{-2n})/x$ is bounded. No surface averaging or derivative assumption on the input is needed in (7). For $T$ a large fixed multiple of $r$ the original rate (4) holds now for an actual fixed smooth representative too. One can even take $T=L^{1/3}$ and $r=L^{1/4}$, for which both $r^2T/L$ and $rT/L$ go to zero.

## 5. Why the sampling matters

Fix a single position and start time with $T$ a fixed multiple of $r$. Set free Maxwell data at that time equal to the derivative of the spatial potential
$$
                   \frac{b}{2r^2}(x\,dy-y\,dx)
$$
on the ball containing the two paths and their past domains back to that time. Cut off the **potential** smoothly on a ball of twice the radius, scaling a fixed cutoff with $r$, and set the initial electric field to zero. Multiply by a harmonic internal two-form pairing to one with the test cycle. This is possible for a nonzero free charge. The data satisfy both homogeneous constraints. Their energy is $O_b(r^{-1})$ because the field is $O_b(r^{-2})$ in a volume $O(r^3)$. The uniform magnetic field persists on the required domain, changing the phase by $\pi b$ in the chosen units. Evolve backwards first if the trial starts later than time zero. This example also has squared response of order $r^2$ when integrated over a small rectangle of positions and start times of size proportional to $r$ in both directions, by the same domain argument with a margin. Thus the power $r^3$ in (2) cannot be reduced in general for fixed speed scaling.

These results concern field changes with the same prescribed sources. Changing the branes, altering their quantum state or including their interactions can change the reading by mechanisms outside the estimate. The [checks](checks/moving_radiation.py) test the multiplier, a range of frequencies and the localized control.

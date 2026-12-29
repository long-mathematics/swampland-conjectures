# Charge conservation and a growing-time measurement for moving turns

**29 December 2026.** In the [slow-turn construction](slow-turns.md), both full nonlinear probes stay smooth for $|t|\le c_*\log W$. Work in that time interval with the sourced linear bulk equations in the fixed product. We prove three properties.

* The projected charge of each end is **exactly constant**, as a real number in the chosen normalization.
* A punctured sphere outside the enlarged end measures the same charge up to a vanishing error.
* A timelike meridian measurement in the middle can be completed before the guaranteed lifetime runs out. It is possible to include free quantum bulk fluctuations with a specified energy budget.

We do not include nonlinear bulk response, self-force or a quantum theory of the sources. The radius of the bends is allowed to grow with the separation.

## 1. Conservation at a cut

Put the straight pieces at $-L/2\le u\le L/2$ and the turns outside this range. Work per unit spectator length. At every time let $M_t$ be the oriented spatial four-manifold in $\mathbb R^3\times X$ after dividing by the spectator, summed over the two probes. For an internal harmonic four-form $\eta_Q$ define
$$
                    p_-(t)=\int_{M_t\cap\{u\le0\}}\eta_Q .
$$
This is the total left projected Bianchi charge. The relative orientations are chosen so that $p_-(0)=p(Q)$, the difference of the two internal profile integrals of the first probe. The second probe contributes zero at time zero. The right value is opposite.

Cut the spacetime histories by $u\le0$ between times zero and $t$. The contribution of the cut to Stokes' theorem for the closed four-form $\eta_Q$ vanishes. Indeed both arms of each probe are exactly stationary near the cut, so their internal map there factors through three variables. It follows that
$$
                           p_-(t)=p(Q).                              \tag{1}
$$
Only smoothness of the histories and the rank condition at the cut were needed. The same proof works with any transverse cut in the stationary region. There is no bound on the acceleration of an endpoint in the conservation identity itself.

For the two probes the cut condition holds by [finite propagation](moving-evolution.md#4-what-can-propagate-into-the-middle). Moreover the projected spatial Bianchi source at each time is confined to balls of radius $C(W+|t|+1)$ about the ends. Outside them the straight portions still have internal rank at most three and the branes have bounded displacement in the [normal graph estimate](slow-turns.md#4-uniform-evolution-including-both-bends). The charge does not leak into an extended projected source along the middle.

## 2. Initial fields and the infinite comparison

Choose the data (2) of [the sourced signal calculation](moving-signal.md#2-linear-bulk-data), this time summing both probes. All the sources are evaluated on the actual evolving probes to the order of the linear calculation. They obey the required form-current conservation identities because the branes are closed and the worldvolume fields are closed. Linear evolution is understood distributionally, for example by the product wave equation with these currents and the initial constraints, which propagate by the differential identities. The regions used for comparisons below are separated from the moving bends and their signals.

Extend the four middle arms to infinite parallel stationary arms. Each stadium separately has opposite circulations of the same size on its two cylinders. The infinite projected spatial magnetic field is a sum of two pairs of opposite constant disk fields by [the current formula](moving-signal.md#3-the-infinite-straight-comparison), so its total transverse integral vanishes. The projected electric densities are equal on the two straight arms of each stadium, since $b$ is constant within the pair. Thus each pair is invariant under $x\mapsto-x$ and the net density on all four cylinders integrates to zero. The infinite electric potential is reflection even up to the irrelevant additive constant.

We will use a uniform version of [the Green kernel estimate](moving-signal.md#4-size-of-the-errors). Near a section of the straights at axial distance at least $D\gg W$ from the closest turn, the difference from the infinite fields has harmonic part
$$
               O(D^{-1}+WD^{-2})=O(D^{-1})                          \tag{2}
$$
at time zero. Each spatial derivative gains $D^{-1}$ and each fixed positive-mode derivative norm is $O(e^{-\epsilon D})$. Indeed the omitted tails have bounded strength per unit length, and the total initial source variation of each bend is $O(W)$ by its smooth bounded geometry. Initial time derivative estimates follow by the local equations. The same orders hold up to times $c_*\log W$ on smaller comparison regions by the spherical means and cutoff energy estimates there, since these times are $o(D)$. In particular (2) holds smoothly across the stationary arms after subtraction of the infinite solution. No point-source approximation for the changing fields inside the bends is required.

## 3. An exterior sphere

Take $W=L^{1/4}$ and $S=L^{1/3}$. Use the sphere of radius $S$ about the left end center at $u=-L/2$. It encloses the full projected left source by §1 and no part of the right one, so the projected spatial magnetic flux on the sphere is (1). Remove the disk-shaped patch near the straight arms where the sphere is a graph over transverse radius less than $r_h$ on the inward side. We may take $r_h\to\infty$, $r_h^2=o(S)$.

The infinite comparison field on this patch integrates to zero. The graph projects with common orientation onto a disk containing the four cylinders and the infinite projected magnetic two-form has only the transverse area component. The remainder is bounded by (2) with $D$ comparable to $S$. Thus the exterior flux at all the indicated times is
$$
                            p(Q)+O_Q(r_h^2/S).
$$
One can perform the integration with a transverse regularization and then remove it. Near the piercing arms the infinite projected solution has just bounded jumps and its difference from the finite one is smooth. In particular the current-induced magnetic field has been included when passing to the punctured sphere. This test uses a sphere much larger than the turn and much smaller than the separation.

## 4. A small timelike meridian despite the long apparatus

Use smooth reflected paths in the middle as in [the radiation estimate](moving-radiation.md#4-removing-the-internal-derivative-loss-by-changing-the-timing), now with reflection in $x$ and endpoints on the $y$-axis. The paths sample a small circle of radius $r$, with fixed arm widths $\ll r\ll S$. There is a technical issue with simply putting the small circle at the rim of the exterior filling. It would hit the wide bends, and a crude bound for positive modes on a long cylinder would cost a power of $L$ times $e^{-\epsilon r}$.

Instead at time zero take a cylinder of **large** radius $S$ from the chosen middle section $|u|\le L/16$ to $u=-L$ and close it by the outer disk there. All of this surface is far from the branes, since $W=o(S)$. The projected integral is $p(Q)+O_Q(S^2/L)$ by filling with the transverse middle disk of radius $S$ and using (2) with $D$ comparable to $L$ on that disk. Positive modes on the large exterior surface contribute at most $O_Q(L^3e^{-\epsilon S})$ to the integral against a fixed internal surface of class $Q$ by the initial Green estimate.

Reduce the rim to radius $r$ **only at the middle section** by adjoining the transverse annulus. The infinite projected magnetic field vanishes there, and the finite projected difference contributes $O_Q(S^2/L)$. Positive modes there contribute only
$$
               O_Q\left(\int_r^S e^{-\epsilon x}x\,dx
                                 +S^2 e^{-\epsilon' L}\right)
                            =O_Q(e^{-\epsilon'' r})
$$
by comparison with the infinite fields. In particular there is no factor of $L$ on this last error.
Let $H=c_*\log W$ be the guaranteed time. Start the paths at any $0\le t_0\le H/2$ and use duration $T\le H/2$, with the fixed smooth timing and $T$ at least a sufficiently large constant times $r$. To advance the small rim to $t_0$ and then traverse the two paths, the infinite projected electric contributions cancel by zero circulation and reflection respectively. The projected difference costs at most $O_Q(r H/L)$ by (2). Positive modes on the strips cost at most $O_Q(r H e^{-\epsilon r})$. Thus the total classical error in turns is bounded by a constant times
$$
       S^2/L+L^3 e^{-\epsilon S}+
                  (1+r H)e^{-\epsilon r}+r H/L                      \tag{3}
$$
after taking a common smaller $\epsilon>0$. Both trial scales suggested at the end of [the lifetime estimate](slow-turns.md) make this tend to zero.

## 5. Adding free quantum radiation in this time window

Set instead $r=H^{1/8}$ and $T=H^{1/4}$. Keep the noncompact spectator and use the [relative quantum operator](moving-quantum.md) for the same full product free radiation field. Sample $|u|,|z|\le L/16$ and $0\le t_0\le H/2$ with uniform measure. The sampling volume is now proportional to $L^2 H$. The integral bound (6) and vacuum bound (4) of that calculation are independent of the sampling interval. For a normal Fock state chosen before the trial with mean radiation energy $O(L^2)$, the mean-square quantum error is therefore
$$
                     O_Q(r^2T/H+r^2/T^3)=O_Q(H^{-1/2}).
$$
The square of (3) is smaller. Thus the relative coupling operator is within mean-square error $O_Q((\log L)^{-1/2})$ of the phase $e^{2\pi i p(Q)}$ even sampling only before the guaranteed lifetime expires. This statement averages over trials on identically prescribed data, without assuming repeated measurements on one system leave its state unchanged.

The construction gives a nonzero response to the doubled ruling in a model with mobile end regions, propagating classical branes, linear bulk fields and arbitrary energy-bounded free radiation in the stated class. The compactification metric is unchanged as $L$ varies. The growth of the end regions, the absence of interacting brane quantization and the neglect of gravitational and nonlinear bulk effects prevent a conclusion about membership in the physical magnetic group.

The [checks](checks/turn_reading.py) test the sphere removal, unequal-area control, cancellation for the two translated pairs and both sets of limiting scales.

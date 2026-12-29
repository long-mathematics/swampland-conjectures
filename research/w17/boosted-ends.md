# Long laboratory lifetime with bounded magnetic cores

**29 December 2026.** There is another way to control the ends of [the internally wound pair](wound-rulings.md) in the classical M5 probe equations. For any prescribed laboratory time $T$ there are sufficiently long closed initial branes with the same central stationary legs, smooth development through time $T$, and magnetic end regions of uniformly bounded external size. The two tips move inward with velocities approaching the speed of light. Each has precisely the same integrated magnetic reading as before. In a sequence $T\to\infty$ the initial probe energy per unit spectator length is
$$
                  2 T_5 L\big(\mu(N+\vartheta)+2\pi c A_C\big)+o(L) .
$$
Here $L$ denotes the initial separation in the laboratory. We can keep a fraction $1-o(1)$ of the straight length unboosted. Matching regions away from the tips can develop an extra signed magnetic density with arbitrarily small **total variation** and exactly zero net charge.

The gain is in laboratory lifetime. The tips have bounded guaranteed proper time, unbounded boost, and potentially large energy near the ends. This does not give a uniformly bounded excess energy, an interacting gravitational solution or a stationary end. The proof uses the uniform timelike margin of a tilted covector in the Born–Infeld equations even at a lightlike limit in the ambient metric.

## 1. A turn with a constant axial coordinate through the profile change

First use rest coordinates $(t',U,x,y)$ besides the invariant $z$. For one turn use semi-infinite legs. Orient the first leg by $d\ell=dU$, the second by $d\ell=-dU$, so $b_i=\epsilon_i$ with $\epsilon_1=1$, $\epsilon_2=-1$. We may choose the other overall orientation instead.

Modify the turn of the [embedded closure](wound-rulings.md#4-embedded-closure-in-the-product) in a fixed bounded region. From each leg make a smooth quarter bend in the $U,x$ plane, starting on the common axis and ending tangent to the positive $x$ direction when traversed from that leg. Use identical projected bends for the two legs with the internal three-manifold held fixed on each. The pieces are disjoint internally. Take external arclength on the bends and continue a short way in $x$ at constant $U$. Join the resulting parallel pieces by a turn in the auxiliary $(x,q)$ plane, still at constant $U$, where $q\in[0,1]$ crosses the strip of rulings. This is embedded by the same product argument. Orient $\ell$ along the whole path. All choices can be made with collars and with a reflected template at the opposite end.

Take the rest equations at zero embedding velocity as pointwise field data along the template, without requiring a static solution on the bends. Use the fields (2) from [the arm calculation](wound-rulings.md#3-common-flux-without-an-external-circle) wherever the internal profile is fixed on the arclength pieces, including the bends. The metric there is unchanged intrinsically, so the algebraic electric law gives the same $E$ and $dE=0$ on those pieces. Interpolate the closed spatial form and use the regular electric law as in the embedded closure only on the constant-$U$ part. Throughout the template the pointwise data satisfy
$$
                          dB=0,\qquad dU\wedge dE=0.                 \tag{1}
$$
Here $U=U_0(p)$ on the template, with $p$ a spatial parameter. In particular $B-v\,dU_0\wedge E$ is closed for any constant $v$.

## 2. Uniform evolution from tilted data

In rest graph coordinates prescribe the same pointwise embedding, first derivatives and worldvolume tensor as in §1 on the slice
$$
                             t'=-v U_0(p).
$$
This means zero first derivatives of the normal graph displacement there, with the template as reference. Its tangential derivatives are consistent with zero displacement. The actual spatial three-form on this slice is $B-v\,dU_0\wedge E$, so (1) gives the constraints. Indeed the two closed parts after splitting off $dz$ are the Born–Infeld Bianchi and displacement constraints. For $|v|<1$ the slice is also an ordinary spacelike slice in the induced geometry.

To see a **uniform** time bound as $|v|\to1$, keep the rest graph charts and use $\tau=t'+vU_0(p)$ as the time coordinate on the domain. The coefficients of the first-order system remain regular in the rest variables. On a fixed-profile piece work at a point in a horizontal frame for the curve bundle with conormal $h\,ds$. The reduced field is $F=b_i c\,d\ell\wedge ds-dt'\wedge d\ell$. The effective metric $g-Fg^{-1}F$ in the order $t',\ell,s$ is
$$
                \begin{pmatrix}
                 0&0&b_i c\\
                 0&c^2/h^2&0\\
                 b_i c&0&h^2+c^2
                \end{pmatrix}.
$$
Writing $S$ for the effective inverse, we obtain
$$
                 S(d\tau,d\tau)=-1-\frac{h^2}{c^2}
                                     (1-v^2 (U_0')^2)\le-1 ,        \tag{2}
$$
since $|U_0'|\le1$. On the changing-profile part $d\tau=dt'$, uniformly timelike by regularity and compactness.

For precision about tilted evolution use [the enlarged Maxwell reduction (5)–(7)](moving-evolution.md#2-principal-system-including-the-embedding) with the normal to $\tau$-slices in the enlarged effective metric. Equation (2) computes the required norm because the covector has no auxiliary components. The divergence constraint is now the contraction by $d\tau$, still a physical gauge constraint since $d\tau$ has no auxiliary components. The curl constraints include the graph compatibility already imposed. The same Lie transport proof preserves them. The change of domain coordinates is independent of the unknown, so its derivatives give at most extra smooth lower-order terms. The choice of time covector, the rest fields, the graph coordinates and all required jets stay in a common bounded set with a strictly positive time matrix in the symmetrized equations, by (2) and compactness including $v=\pm1$. We do not formulate this estimate using a graph over a Lorentz-contracted template.

The local symmetric hyperbolic theorem therefore gives a uniform interval $|\tau|\le\tau_0$ and uniform smooth bounds of any fixed required order after shrinking the interval. The noncompact parts consist of translates of two straight pieces with the same bounds. One can use fixed-size charts with smaller interiors and finite propagation in these coordinates. Smoothness follows by propagation of regularity from the local existence bound in a sufficiently high fixed Sobolev norm. Away from a fixed distance of the bend in **template** coordinates, the solution stays exactly the straight stationary solution, by uniform finite speed and uniqueness.
Put $\Gamma_v=(1-v^2)^{-1/2}$ and perform the ordinary ambient Lorentz transformation to the laboratory,
$$
       t=\Gamma_v(t'+vU),\qquad u=\Gamma_v(U+v t').
$$
In the actual graph write $U=U_0+\delta U$. Then
$$
         t/\Gamma_v=\tau+v\delta U,\qquad
                      \Gamma_v(u-vt)=U_0+\delta U.                   \tag{3}
$$
Initially $\delta U$ and its first derivatives vanish. Uniform estimates allow inversion of the first equality on $|t|\le c_*\Gamma_v$ for a fixed $c_*>0$. The second equality gives a bounded range of $\Gamma_v(u-vt)$ on the possibly changed part when the initial bend has been centered at zero. The other transverse coordinates remain bounded. On each time slice with the axial coordinate rescaled as in (3) this is a uniformly small $C^1$ perturbation of the embedded template, by decreasing $c_*$ if needed. It is embedded, using the positive distance between the two internal arms and bounded geometry of the fixed turn. Rescaling back preserves embeddedness. For each finite boost the spacetime solution is timelike and solves the equations by covariance of the reduced Born–Infeld theory and reconstruction of the self-dual field. This uses no background boost symmetry of a compactified $u$ direction. The physical axis is noncompact.

## 3. Matching to the original stationary middle

Choose $v>0$ with $T<c_*\Gamma_v$. Use the transformed construction at the left end with velocity $v$, and at the right with $-v$. Extend the constant-velocity legs into the apparatus through identical long plateaus. On each arm taper the rapidity smoothly from its plateau value to zero over an interval of length $W$ and use the original straight data in the middle. Choose the signed rapidity to be odd in the laboratory axial coordinate about the midpoint. Both arms have the same velocity function $V(u)$.

At $t=0$ the straight spatial three-form in laboratory coordinates is
$$
   \beta_i+b_i c\epsilon_i\Gamma_V\,dz\wedge du\wedge ds
                  - b_i V\Gamma_V\,du\wedge J|_{P_i}.                \tag{4}
$$
Indeed $dt'=-V\Gamma_V du$ and $dU=\Gamma_V du$ on the slice for a constant boost, giving (4) by substituting the local velocity. The spatial embedding is unchanged and one may take zero normal velocity, since axial motion of the straight cylinder is tangential. Equation (4) stays closed with **variable** rapidity. The varying coefficients occur only on terms containing $du$, and $J|_{P_i}$ is closed. The algebraic electric law on these data is pointwise that of the boosted stationary field.
The compact transverse period is unchanged. For the other compact three-period, around the whole stadium times a ruling, the original exact interpolation correction integrates to zero. The new straight terms without $dz$ contribute zero in total by oddness of $V\Gamma_V$. On a transformed bend the correction to $B$ is $-v_{\rm end}\,dU_0\wedge E$. It only enters on pieces with fixed profile, where the period along the ruling uses $b_i A_C$. The reflected bends have equal oriented integrals of $b_i\,dU_0$ because the incident leg of a given label is traversed oppositely relative to its tip at the two ends and the axial reflection gives a second sign. Their velocity signs are opposite. This proves cancellation also on the bends. The map to $X$ still factors through the same strip bundle and the stated shifted period rule holds on the full closed geometry.

### Smoothness of the tapers

Here constants may depend arbitrarily on $v$ and $T$. At fixed finite boost the family of straight states in (4) is compact in the regular region of the laboratory equations. The time-independent extension with rapidity a smooth function of $u/W$ has equation residual $O_{v}(W^{-1})$ with the same bound on all fixed-order spatial derivatives. This is by freezing the constant boosted solution at each point. The residual has support of length $O(W)$, giving $O_v(W^{-1/2})$ in the spatial Sobolev norms after dividing out the spectator. The energy estimate for [slowly varying probes](slow-turns.md#4-uniform-evolution-including-both-bends) gives smooth solutions through time $T$ for $W$ sufficiently large. It applies on infinite straight legs with constant tails, using a finite-energy difference from the approximate solution. The residual and the evolving difference vanish outside the tapers and their domains of influence.

Take the constant plateaus sufficiently long compared with $T$, for example of length $W$ with $W\gg T+1$. In an overlapping straight region the taper solutions and the transformed tips agree identically by finite propagation. One may use speed one in laboratory external distance, or enlarge the plateaus further at fixed $v,T$ to account for any chart margins. This glues them to one smooth solution. By taking $W$ large the taper displacements are small compared with the separation of the two internal arms. The other pieces stay embedded by §2 and the intervening exact collars.

## 4. Localization of projected magnetic charge

On every exactly straight part, including a constant-velocity boosted part, the map to $X$ uses only the three coordinates on $P_i$. The pullback of every internal four-form is zero there, including in spacetime. Thus the integral of the projected Bianchi source in each tip is constant by [Stokes at a cut](turn-reading.md#1-conservation-at-a-cut), using a fixed cut within the long plateau. Its initial value is $\pm P(V_{\rm strip})$ of [the strip calculation](wound-rulings.md#2-area-control-with-the-winding-fixed) since a change of longitudinal scale on the initial embedding leaves the internal integral unchanged. By §2 each tip source stays within bounded external distance of the corresponding moving center. Stokes also proves that the total signed charge of a taper between two unchanged cuts is zero throughout.

Here is a quantitative estimate for possible charge inside the tapers. Use a fixed straight normal graph, with laboratory axial coordinate $u$ through the graph. Its coefficients can be taken independent of $u$ by translation symmetry. Let $U_{\rm ref}$ denote the frozen stationary field with the local rapidity, $D$ the actual difference of first-order state variables from this reference, and $R$ the reference equation residual after normalizing the time matrix to the identity. For any sufficiently large fixed Sobolev order $k$, on the stated time interval
$$
 \|D\|_{H^{k+1}}=O_{v,T}(W^{-1/2}),\qquad
 \|\partial_u R\|_{H^k}=O_v(W^{-3/2}),\qquad
 \|\partial_u U_{\rm ref}\|_{C^{k+2}}=O_v(W^{-1}).
$$
The middle estimate uses that the residual is a first-order axial drift on the exact frozen family, so differentiating it costs another $1/W$ pointwise. Use charts for the internal cross section independent of $u$.

Differentiating the difference system in $u$ and applying the symmetric energy estimate gives
$$
                        \|\partial_u D\|_{H^k}
                                      =O_{v,T}(W^{-3/2}).           \tag{5}
$$
In detail, the difference equation has principal coefficients at $U_{\rm ref}+D$, a lower-order difference vanishing at $D=0$ involving $U_{\rm ref}$ and its first derivatives, and forcing $-R$. In its axial derivative all terms with $\partial_u D$ undifferentiated relative to the principal system are bounded in $H^k$ by $C_{v,T}\|\partial_u D\|_{H^k}$ using the higher norm above and the Sobolev product estimate. Terms differentiating only background coefficients are bounded by $C_{v,T} W^{-1}\|D\|_{H^{k+1}}$, since they multiply the difference or its first derivatives. With the stated bound for the differentiated forcing and zero initial difference, Gronwall gives (5). The spatial slices after removing $z$ are four-dimensional and one may use $k\ge 6$.

The reference **embedding** is independent of rapidity. Hence its internal axial derivative is zero, and that of the actual embedding is bounded in $L^2$ by (5), since the graph displacements are themselves among the state variables. All other embedding derivatives remain bounded. The projected magnetic source uses one axial derivative in pulling back a four-form to this four-dimensional spatial domain. By Cauchy–Schwarz over length $O(W+T)$ its total variation per unit $z$ is $O_{v,T}(W^{-1})$. This proves the asserted smallness in addition to exact cancellation of its integral.

## 5. Scales and energy

For each positive integer $T$ choose a finite boost as above, then $W$ large enough for existence and for the taper variation on a fixed electric basis to be at most $1/T$. At these fixed choices the outer construction has finite initial energy per unit $z$, independent of how much unboosted middle is inserted. No bound uniform in the boost has been used. Choose $L$ arbitrarily large compared with both this energy in fixed units and the total length occupied by the outer construction, for instance so each ratio to $L$ is at most $1/T$. The desired energy formula follows from the straight energy in the remaining length. This is an existence statement along a sequence and gives no power law for $T$ in $L$.

All boosts and axial tapers have been applied to **one** closed brane with the period matching of §3. This is why the two rapidity signs and the joined calculation matter. The proof cannot be applied to a tension bound requiring a uniform energy density at all positions. At large boost a wrapped electric component behaves as moving matter, and its energy on a laboratory plateau grows quadratically in $\Gamma_v$.

The [checks](checks/boosted_ends.py) test the tilted cone margin, transformation of the tensor, cancellation of periods, the axial dependence of the residual and the boost of the energy.

## 6. Reading before the guaranteed time expires

Keep the initial [linear field prescription](moving-signal.md#2-linear-bulk-data) with the laboratory currents and the fixed spacetime product. At fixed $T,v,W$ and fixed plateaus the entire outer modification is of finite length with finite total current variation per unit $z$, independent of $L$. In the unboosted middle the stationary infinite projected vector fields vanish, including the magnetic field from circulating sources, by [coincidence of the axes](wound-rulings.md#5-the-exterior-measurement-in-the-linear-theory). The comparison with these infinite fields obeys the same derivative estimates as for [slow turns](turn-reading.md#2-initial-fields-and-the-infinite-comparison). For axial distance $D$ large compared with the outer modification the omitted tails give at most $O(D^{-1})$ for the harmonic field, modified sources $O_{T,v,W}(D^{-2})$ and the positive modes of the difference exponential decay. At times up to $T$ the estimates persist on smaller regions, since $L$ is chosen last. No uniformity of the outer constants in $T$ is assumed.

Take a sphere of radius $S=L^{1/3}$ about the initial left tip for sufficiently large $L$. It encloses that tip and the left taper, with total projected charge exactly the tip reading, and no other projected sources at any time up to $T$. The inward patch of transverse radius $T^{1/8}$ about the middle legs loses a flux tending to zero as $L\to\infty$ at fixed $T$, by the comparison at $D$ comparable to $S$ after subtracting the zero infinite projected solution. The sphere can also be centered on the moving tip with the same bounds.

For a timelike meridian use the [two-stage filling](turn-reading.md#4-a-small-timelike-meridian-despite-the-long-apparatus) with large radius $S$, middle radius $R=T^{1/8}$ and smooth duration $T^{1/4}$. For fixed $T$ let $L$ grow. The cylinder and annulus errors apart from the infinite positive modes at the small rim tend to zero as before. In particular the outer changes are a distance at least $S-O_{T,v,W}(1)$ from the large cylinder and a distance comparable to $L$ from the middle. The remaining classical error is bounded by
$$
               C_Q (1+R T)e^{-\varepsilon R}+o_{L\to\infty;T}(1).
$$
The constants on the first term depend only on the fixed stationary arms, metric and test surface. One can choose $L(T)$ large enough to make the last term at most $1/T$, simultaneously for any given finite set of charges. One may also take a sequence of increasing finite sets exhausting the lattice.

As in [the quantum radiation estimate](turn-reading.md#5-adding-free-quantum-radiation-in-this-time-window), sample $|u|,|z|\le L/16$ and $0\le t_0\le T/2$. For a normal state of the free homogeneous three-form field with mean energy $O(L^2)$ above vacuum, the mean-square error in the relative coupling operator from the tip phase is
$$
          O_Q(R^2 T^{1/4}/T+R^2/T^{3/4})=O_Q(T^{-1/2})
$$
along this hierarchy. The classical error squared is smaller. This concerns prescribed classical currents and free fluctuations. In particular the high local energies at the tips and in the matching regions have not been allowed to gravitate.

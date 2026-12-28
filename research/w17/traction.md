# What stress does the magnetic array transmit?

**Classical result in four dimensions.** The [static array](periodic.md) has strictly positive integrated Maxwell tension across a gap separating its oppositely charged horizons. This tension survives the [finite construction](segment.md), including a variant in which the plane cuts the spatial manifold into two components. It gives a definite sign to an integrated instantaneous geodesic deviation. The static, gravitationally reduced stress has a different normalization and reaches $1/(4G)$ in the infinite-radius limit. The finite end cannot continue the reflection-symmetric static solution to asymptotic flatness.

These are stress and curvature results. The calculation still leaves open the work needed to separate specified end states and whether their fractional charge has any protection against a rearrangement of the ordinary magnetic constituents.

## 1. A separating plane

Use the unit-period coordinates and conventions $G=1$ of the two preceding calculations. At $z=0$ the periodic solution has a gap free of horizons, with $a(0,0)=\epsilon$. By reflection $k_z=U_z=a_z=0$ there. The field is normal to the spatial reflection plane $S$ in the magnetic vector description.

For the finite version take the following small change to the cut. Put both tips in central gaps at $z=\pm n$ with $n$ even. For fixed $f>0$ there is a fixed positive tip clearance from the rods, so the same taper and estimates apply for sufficiently small parameter choices. Use $(a-\epsilon)d\varphi$ for the smooth potential on the cut, since the new tip values agree. The oriented upper reading changes by one magnetic unit up to the vanishing errors. The phase stays the same. The return calculation needs only boundedness of the new coefficient, exponential decay of its derivatives at large radius and quadratic vanishing at either tip.

In each interval $(j,j+1)$ pair the two charged rods there by $z\mapsto 2j+1-z$. This is a symmetry since the array is even and periodic. Pair successive neutral half-integer centers on the positive side by reflection in their integer midpoints, and use the reflected pairings on the negative side. There are $3n$ handles. No identification joins the two halves across $S$. The Gaussian collar, transition functions, potential cutoff and scalar lapse may all be chosen reflection invariant. So may the convex embedding and its parallel leaves, since the induced sphere is a symmetric surface of revolution. Uniqueness of the lapse preserves this symmetry. Hence $S$ in the completed slice is a separating totally geodesic plane with one asymptotically Euclidean end. The fixed set has no extra throat from a cross-plane identification. The two-form restricts tangentially on this plane, with no mixed normal component, by reflection.

## 2. An exact stress on the static disk

On $S$ within the periodic exterior the proper metric is
$$
 h=e^{2(k-U)}d\rho^2+\rho^2 e^{-2U}d\varphi^2 .
$$
Use $D_R$ for its disk through radius $R$. Put $p=e^{2U}/\rho$ and let $\nu$ be the unit spatial normal to $S$. The flux and tensile Maxwell stress are
$$
 \int_{D_R}F=2\pi(a(R,0)-\epsilon),\qquad
 \mathcal T_{\rm M}(R)=-\int_{D_R}T^{\rm M}_{\nu\nu}\,dA_h
 =\frac1{8\pi}\int_{D_R}|\mathbf B|^2\,dA_h
 =\frac14\int_0^R e^{-k}p\,a_\rho^2\,d\rho .                           \tag{1}
$$
Indeed $|\mathbf B|^2=e^{4U-2k}a_\rho^2/\rho^2$ and $T^{\rm M}_{\nu\nu}=-|\mathbf B|^2/(8\pi)$. Under the physical scaling by $L$ in the periodic note the flux scales by $L$ and the force is unchanged. The disk flux tends to $2\pi(f-1)/e$ in physical units. The force approaches a finite **strictly positive** limit, since $a_\rho$ decays exponentially at infinity and the two end values are different. A quantitative lower bound at any fixed radius is
$$
 4\mathcal T_{\rm M}(R)\ \geq\
 \frac{|a(R,0)-\epsilon|^2}{\int_0^R \rho e^{k-2U}\,d\rho}.
$$
This is weighted Cauchy–Schwarz, and a single sufficiently large fixed radius already gives a positive lower bound independent of the number of cells.

The reduced plane metric is $\tilde h=e^{2U}h=e^{2k}d\rho^2+\rho^2d\varphi^2$. Its integrated curvature gives the static stress used in [Beig, Gibbons and Schoen, §5](https://arxiv.org/abs/0907.1193v2). Equation (2) of the [periodic calculation](periodic.md) gives
$$
 k_\rho=\rho U_\rho^2+p a_\rho^2,\qquad k(0,0)=0.
$$
Therefore
$$
 \begin{aligned}
 \mathcal T(R)&=\frac1{8\pi}\int_{D_R}K_{\tilde h}\,dA_{\tilde h}
   =\frac{1-e^{-k(R,0)}}4\\
 &=\mathcal T_{\rm M}(R)+
   \frac14\int_0^R e^{-k}\rho U_\rho^2\,d\rho .
 \end{aligned}                                                          \tag{2}
$$
For the first equality of values, the derivative of orbit radius with respect to reduced proper radial distance is $e^{-k}$. For an independent check one can use the variation of a timelike wall action in the [Brown–York prescription](https://arxiv.org/abs/gr-qc/9209012). Use the outward second fundamental form with positive trace on a flat cylinder. Specify a local subtraction whose action density is $-\sqrt{-\gamma}/(8\pi b)$, $b=\rho e^{-U}$ the azimuthal radius and $\gamma$ the induced timelike metric. This fixes a convention for variations of the axial length at fixed $b$ and lapse. The axial stress is the sum of the time and angular principal curvatures less $1/b$, all divided by $8\pi$. Since these two principal curvatures sum to $e^{U-k}/\rho$, its negative times $2\pi b$ is precisely (2). No global isometric embedding of the entire timelike boundary is assumed.

Every finite disk has $\mathcal T(R)<1/4$. In the complete periodic solution $k=\kappa^2\log R+O(1)$ and $\kappa>0$. Thus the reduced plane is complete, has nonnegative curvature and satisfies
$$
 \int_S K_{\tilde h}\,dA_{\tilde h}=2\pi,\qquad
 \mathcal T(\infty)=1/4.
$$
This example reaches the non-strict upper bound (5.7) in [Beig, Gibbons and Schoen v2](https://arxiv.org/pdf/0907.1193v2#page=10). The strict sign in their displayed (5.6) would need more than plane topology in this setting. The asymptotic orbit radius divided by proper radius tends to zero. The non-flat end matters. There is no conflict with their nonexistence argument under asymptotic flatness. The neutral seed alone already has this limiting total stress. Thus it is the positive Maxwell term in (1) that specifically tests the magnetic reading.

## 3. The finite plane

Total magnetic flux through the separating plane is zero. To see this, close off its large circle in the field-free end on one side and apply Stokes to that half of the slice. The handles identify boundaries in pairs within that half. In particular the extension must supply return flux. Its contribution to the Maxwell force tends to zero. At the equator the tangential two-form on each collar sphere vanishes by reflection, and the return on $S$ is $\xi'(t)(\hat a-\epsilon)\,dt\wedge d\varphi$ during the [homothetic stage](segment.md). Here $\hat a$ is the entry value of the original coefficient. The force in this layer is
$$
 \frac14\int \frac{(\xi')^2(\hat a-\epsilon)^2}{N b_t}\,dt
 =O\left(R^{-(1-A+B)}\right)
$$
since its lapse and orbit radius are comparable to $R^{1-A}$ and $R^B$ at the equator, respectively. The letters $A,B$ and $R\asymp n$ here refer to the length exponents and cut radius in the finite construction. The initial short collar may be taken thin enough that the integrated stress it adds to the equatorial plane is less than $1/n$. This follows from the same bounded-coefficient argument there for each fixed $n$. The later layers are field-free. Thus the force on the complete initial plane converges to $\mathcal T_{\rm M}(\infty)>0$. In the middle a fixed large disk continues to carry its exact static stress for the entire domain-of-dependence interval of the finite construction.

There is a second check that uses no timelike wall subtraction. At time symmetry let $u$ now denote the future unit normal to the spatial slice. Put $K_h$ for the intrinsic curvature of the physical plane, and define the sign of the tidal component by the geodesic deviation equation with acceleration $-R_{u\nu u\nu}$ for unit initial separation along $\nu$ and zero relative velocity. The Gauss equations and Einstein equation give
$$
 \operatorname{Ric}^{(3)}_{\nu\nu}=
 \tfrac12\mathcal R^{(3)}-K_h=|\mathbf B|^2-K_h,\qquad
 \operatorname{Ric}^{(4)}_{\nu\nu}=-|\mathbf B|^2,
$$
$$
 R_{u\nu u\nu}=\operatorname{Ric}^{(3)}_{\nu\nu}-
               \operatorname{Ric}^{(4)}_{\nu\nu}=2|\mathbf B|^2-K_h .
$$
Since $S$ is a smooth plane with an asymptotically Euclidean end, Gauss–Bonnet on an exhaustion gives $\int_S K_h\,dA_h=0$. The asymptotics of the parallel-surface extension give the limiting geodesic curvature integral $2\pi$ and integrable curvature. Therefore
$$
 \int_S (-R_{u\nu u\nu})\,dA_h=-16\pi\,\mathcal T_{{\rm M},S}<0 .
$$
This is the integral of **local instantaneous** relative accelerations. It need not have the same sign pointwise. In particular the distant gravitational contribution to $K_h$ cannot be dropped even when the distant Maxwell stress is negligible. The formula does not compare the later velocities of two remote ends.

## 4. Failure of a global static continuation

The second variation of area of this totally geodesic plane against a compactly supported scalar variation $v$ is
$$
 Q_S(v)=\int_S\left(|\nabla v|^2+(K_h-|\mathbf B|^2)v^2\right)\,dA_h .
$$
Let $v$ be one through a large radius $D$, decrease linearly in $\log r$ to zero between $D$ and $D^2$ in the flat end, and smooth the corners. Its Dirichlet term tends to zero and the curvature term tends to zero. The limit of $Q_S$ is $-8\pi\mathcal T_{{\rm M},S}$. Thus there is a compactly supported negative area variation.

In contrast in the static middle one has $\Delta_h e^U=(K_h-|\mathbf B|^2)e^U$. This follows directly by differentiating in the disk metric and using $k_\rho$ from §2. It is also the static lapse equation on a reflection plane. Were the whole plane to admit such a smooth positive lapse $V$, integration by parts would give
$$
 Q_S(v)=\int_S V^2|\nabla(v/V)|^2\,dA_h\ge0.
$$
This is impossible. In particular the completed plane cannot be the same kind of positive-lapse reflection surface in a globally static electrovacuum. The negative direction here is for the area functional. It is not a computed growth rate for a spacetime instability. The permitted motion of the ends in W17 is a separate dynamical issue.

## Checks and scope

The [symbolic check](checks/traction.py) verifies the reduced curvature identity, proper Maxwell integral, static lapse relation and chosen wall stress, and checks the pairings on both halves for the first 31 even segment lengths. No assumption of a universal maximum force or of the lifetime of the throats is needed. A positive transmitted stress supplies information missing from an energy count. It does not require two fixed end species to remain confined when constituents or magnetic flux can be rearranged.

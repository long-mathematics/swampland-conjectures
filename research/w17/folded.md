# Recovering the Ramond generator by reflection and two periods

**29 December 2026.** In [the regulated sewing limit](infrared-sewing.md), the bulk supercurrent defines an open supercurrent under the local bulk and spin assumptions below. There is a possible ambiguity in identifying the stress zero mode with the generator of strip propagation. We remove it by an exact second-moment test on the doubled annulus. With the oriented probe, the signed heat spectrum from [the limiting strip](infrared.md#5-annulus-spectra-and-the-oriented-measurement) then has a local realization.

## 1. From a circle equation to local continuation

Use a compact unitary bulk with the usual two commuting graded copies of the $N=1$ chiral algebra. Assume its current locality, energy bounds and convergent radially ordered bulk expansions with positive collars, and the sewing assumptions of [the open limit](infrared-sewing.md), also with bulk insertions in the interior. Use the standard strip frame with adjoint supercurrent modes $G_r^\dagger=G_{-r}$ under time reflection. On physical circles use
$$
 (L_n-\bar L_{-n})B_*=0,\qquad (G_r+i\eta\bar G_{-r})B_*=0.
$$
For conventions see [Nepomechie (2.1), (3.6)](https://arxiv.org/pdf/hep-th/0102010v2). For the construction starting with an analytic gluing condition see [Recknagel and Schomerus §2.2](https://arxiv.org/pdf/hep-th/9811237v2). We describe the passage from these *state* equations to analytic gluing in the particular regulated setting.

Use a cylindrical collar $w=x+i\varphi$ about a physical circle at $x=0$, bulk at $x>0$, and $u=e^w$. The cylinder stress tensor includes the shift $-c/24$. Fold a holomorphic current into the opposite chirality at the reflected point for $x<0$. In the reflected expression use argument $-w$ for the antiholomorphic cylinder variable, with factor $1$ for stress and $-i\eta$ for the supercurrent. Thus the coefficient at $u^{-r}$ becomes $-i\eta\bar G_{-r}$. The factors preserve the current poles, in particular the two odd poles in the supercurrent product. Use local spin frames for half-powers.

Here is a convergence argument for any fixed finite number of these insertions on a surface with physical circles and no open slots. Cut the rest of the surface off at a positive collar distance. Multiply the ordered product by
$$
                      \prod_{i<j}(u_i-u_j)^4                      \tag{1}
$$
and use the grading sign of each permutation from a fixed order. Increase the even exponent if other fields with higher poles are included. We only need stress and supercurrent.

* On one side of the circle the resulting formal coefficients are unchanged by permuting the radial order. This is chiral locality, since all contact commutators are killed by (1). On the reflected side the actual radial order is reversed. Opposite chiralities supercommute.
* An insertion innermost on its side can be put at the cap and exchanged for its reflected expression by the state equations, coefficient by coefficient. Reversing the reflected block gives the same grading sign as commuting the moving insertion through that block. Consequently each coefficient of the cleared series can be computed with **any** assignment to the two sides. The assertion is algebraic on finite levels. Each monomial in (1) shifts the indices by bounded amounts.
* For the coefficient of $\prod_i u_i^{-k_i}$ put $k_i>0$ on the reflected side and $k_i\le0$ on the original side. Each term then takes input of energy $E$ in the cap to output of energy at least $E+\sum_i|k_i|-C$, where $C$ depends only on (1). This uses the grading of the modes by $D=L_0+\bar L_0$. The product costs a polynomial in $1+E+\sum_i |k_i|$ in norm, by unitarity and the supercurrent anticommutator. With the cap bound $C_1 e^{C_2\sqrt{1+E}}$ on unit energy bands and the positive output collar, summing these bands gives an exponentially decaying bound in $\sum_i |k_i|$. The cylinder vacuum shifts affect only constants.

The common series therefore converges in a product of annuli about $|u_i|=1$. It agrees with the bulk ordered expressions on their initial domains by the convergent bulk expansions. Dividing out (1) gives analytic continuation at every distinct configuration, with precisely the usual current operator products at coincidence by continuation of their polar parts from the bulk. Other spectator insertions can be kept off this collar. The argument also holds on disjoint collars by cutting them at the same time.

For a tensor with open slots, test its squared norm by joining to the adjoint along all slots. For insertions on compact subarcs away from the slot ends their reflected partners in that double are separated, even when an insertion reaches a physical edge. The mixed inner products for positions on either side of the edge are the kernels just treated. This gives continuous extension in Hilbert norm at a regular crossing by the squared-distance formula. Holomorphy follows by testing against the span of the nearby vectors and using the local norm bound, or by the Hilbert-valued Cauchy formula on small disks. For several insertions first clear their poles as above. Consequently the same continuation and singular coefficients hold in matrix elements on open intervals. This argument uses the positive cut in the **slots**. It never estimates a positive norm by a parity-weighted trace.

## 2. Which operator translates along the strip?

Take the interval $0\le\sigma\le\pi$, coordinate $w=\tau+i\sigma$ in the open frame, and write $H=h-c/24$ for its propagation generator. Write $\mathcal T$ for the folded cylinder stress with period $2\pi i$ in $w$. On finite energy spaces put
$$
       Q=\frac1{2\pi}\int_0^{2\pi}\mathcal T(\tau+i\sigma)\,d\sigma .
$$
Define the insertion first with propagation on both sides, then remove those factors on finite matrix entries. By §1 and periodicity the integral is independent of the time at which it is placed between the slots. Thus it commutes with $H$. It is Hermitian by time reflection. With any positive time on each side its matrix is Hilbert–Schmidt by the compact insertion contour and the norm result of §1.

Fix an ordinary positive annulus trace at time circumference $t>0$ in this interval sector and set
$$
 Z(t)=\operatorname{Tr}e^{-tH}
     =\langle A|e^{-2\pi^2 J/t}|B\rangle,\qquad
 J=L_0+\bar L_0-c/12 .
$$
Include any constant sewing factor in the closed brackets. Use unnormalized correlations throughout and denote a closed insertion in this expression by $[\,\cdot\,]_t$. The two boundary states have spin zero. The one-point function of $\mathcal T$ is constant by holomorphy on the doubled torus. In the closed coordinate $-i(2\pi/t)w$ the stress gets the factor $-(2\pi/t)^2$. Its time average retains the closed chiral zero mode, equal to $J/2$ on spin zero. Hence with $\rho=2\pi/t$,
$$
       M=\operatorname{Tr}Q e^{-tH}=-\frac{\rho^2}{2}[J]_t=-Z'(t).       \tag{2}
$$

Now fix the second insertion strictly inside the strip. As a function of the relative coordinate $w$, let $f(w)$ be the two-point function of the folded stresses. It is elliptic with periods $t,2\pi i$ and only the coincident pole on the torus. Its coefficient at $w^{-2}$ is $2M$ by the cylinder stress product. Let $a,b$ be its averages on the real and imaginary cycles, chosen away from the pole. The single-pole residue vanishes, so sliding a cycle past that pole makes no difference. Taking the real cycle in the interior at different transverse positions and averaging the second insertion in time as well gives
$$
             a=\frac{\rho^4}{4}[J^2]_t .
$$
Indeed the real cycle projects onto the same closed zero mode and the second time average changes nothing by translation along the annulus. Those zero modes commute with propagation. The imaginary average $b$ is the correlation with the first insertion replaced by $Q$ at a different time. Integrate $w f(w)$ around a period rectangle enclosing the origin once. Opposite sides give
$$
           2\pi i\, t(b-a)=2\pi i\,(2M).
$$
This is the correction needed when converting the two-point average between the channels. It gives
$$
                    b=\frac{\rho^4}{4}[J^2]_t+\frac{2M}{t}=Z''(t).
$$
It is independent of the second point. The same computation on the reflected sheet uses the other closed chirality and gives the same answer. Average the second insertion along its imaginary cycle. By sewing at distinct times the left side becomes $\operatorname{Tr}Q^2 e^{-tH}$. There is no integration through a coincident insertion in this step.

Finally differentiate (2) to get $\operatorname{Tr}QH e^{-tH}=Z''(t)$. Positive time margins justify the differentiated trace. Therefore
$$
                       \operatorname{Tr}(Q-H)^2 e^{-tH}=0.         \tag{3}
$$
In every finite-dimensional energy space the Hermitian difference vanishes. This second-moment step excludes a traceless shift inside a degeneracy that an equality of the one-point traces would miss.

## 3. The square root and the sign

Use a Ramond interval for which the folded supercurrent $\mathcal G$ has period $2\pi i$. Define $\mathcal G_0$ by the same average as $Q$. It commutes with $H$ and is Hermitian in the chosen strip frame. Its anticommutator with itself is the difference of the two contour orderings with a fermionic sign. The cylinder supercurrent product has first-order pole $2\mathcal T$. In the plane-to-cylinder transformation the cubic central pole contributes $-c/12$ to that coefficient, giving exactly twice the shifted stress. Take the two contours at distinct times and move one past the other. By §1 there is no additional edge residue. This gives
$$
                          \mathcal G_0^2=Q=H
$$
on each energy space. The direct sum gives the self-adjoint generator. For width $L$ the supercharge is $\sqrt{\pi/L}\,\mathcal G_0$ by scaling. The same contour construction relates insertions in other regulated surfaces by deforming away from marked points.

For comparison to the **signed** spectrum impose the following spin input. The auxiliary Majorana on the fixed probe of [the strip model](strip.md#2-a-trace-with-one-unpaired-fermion) survives with its orientation and the parity insertion still gives the specified RR cap. It is a Hermitian odd involution commuting with propagation and anticommuting with odd bulk insertions. This input can for example be retained in the extraction by choosing paired bases on each finite energy space and including the probe insertion in the mixed sewings. Require the normalization of the physical current density $\rho_{\rm sc}$ to be that of the strip width variation there, with the sign fixed so its integral between the two ends is $\sqrt{\pi/L}\,\mathcal G_0$ in the folded conformal theory.

With grading $Z$ and auxiliary mode $Y$ in Pauli notation the folded odd generator has the form $D_L^{\rm or}\otimes X$ since it anticommutes with both. Thus the graded trace with the auxiliary mode and factor $1/(2i)$ computes the ordinary trace of $D_L^{\rm or}$. In that trace the density $\rho_{\rm sc}$ has constant expectation along the interval by time averaging and the closed zero-mode calculation. In particular its integral is $L$ times its expectation in the interior. The defining width insertion is $-1/2$ times this same interior density. With the notation of [equation (12)](infrared.md#5-annulus-spectra-and-the-oriented-measurement),
$$
         \operatorname{Tr}D_L^{\rm or} e^{-\beta(D_L^{\rm or})^2}
                     = -2L\,\beta^{-3/2} F_*(L/\beta).
$$
At $L=1$ this is exactly the limiting signed heat transform. The ordinary multiplicities agree by the thermal annulus, including at zero. Consequently the oriented generator obtained from the currents has the same signed spectrum and the same reduced heat eta in turns. Changing the unpaired orientation would reverse the phase. No such change is allowed when comparing the two ends of the flow.

The [checks](checks/folded.py) test the reflected pole and permutation signs, the energy estimate, both period derivatives, the vacuum shift and the width factors. This argument establishes a conditional local interpretation of the signed limiting spectrum. It gives no general existence theorem for the supersymmetric boundary dynamics required in the first place, or for a spacetime object carrying the corresponding magnetic charge.

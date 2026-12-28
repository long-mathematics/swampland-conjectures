# The electric test at the shortest fractional charge of the order-five island

**Result.** No collection of perturbative fundamental strings carries the charge $Q$ below. At finite coupling a qualifying particle there would have to be half-BPS under the stated extremality prescription. Even a vanishing spin-refined count modulo long-multiplet recombination could miss 256 polarizations. The same orbifold realizes this cancellation at another charge. A positive threshold criterion would exclude a particle at $Q$, but its required bound is open.

## The lattice and the particle convention

Use the six-dimensional type II island with nonzero order-five theta angle in [Baykara, Parra De Freitas and Tarazi, (2.21)–(2.22), Table 1, §3.2 and Tables 3–4](https://arxiv.org/pdf/2502.19468) ([published version](https://doi.org/10.1007/JHEP07(2026)249)). Use the positive Euclidean metric on the four right-moving charges. For the $A_4$ root lattice $A$ with roots of squared length two, put
$$
 \rho=(2,0,0,4)^t,\qquad m=(1,2,2,1)^t,\qquad Q=m/5
$$
in simple-root coordinates. In the zero-sum model these numerators are $(2,-2,0,4,-4)$ and $(1,1,0,-1,-1)$. Assume the perturbative particle lattice $E$ and full particle lattice $\Gamma$ have the common normalization and relative embedding
$$
 E=A^*+\mathbb Z\rho/5,\qquad
 \Gamma=E^*/5,\qquad \Gamma^*=5E .
$$
Here $*$ denotes the Euclidean dual. The untwisted right projection is $A^*$ and twist $k$ shifts it by $k\rho/5$. The discrete Ramond–Ramond background is assumed to leave the perturbative fundamental-string spectrum unchanged. The enlarged lattice uses the particle charge matching in (3.26)–(3.34) of the cited paper. Its §4 interprets the spectrum as BPS incomplete. The question here is whether a short particle can be excluded at this particular site.

Indeed $E^*=\{a\in A:a\cdot\rho=0\bmod 5\}$. It contains $m$ and no root since the five entries of $\rho$ are distinct modulo five. Evenness gives $\min_{q\in\Gamma\setminus\{0\}}q^2=Q^2=4/25$. Also $m\cdot Q=4/5$, whereas $m\cdot E\subset\mathbb Z$. Hence even a sum of perturbative charges misses $Q$. The character $q\mapsto m\cdot q\bmod 1$ has kernel exactly $E$ since the lattice volumes give $[\Gamma:E]=5$.

Take extremality to equal the supersymmetry bound $M(q)^2=2q^2/\alpha'$ in string units and require a physical one-particle state at the full charge. Thus at $Q$ only saturation qualifies, at $M=\sqrt{8/(25\alpha')}$. Two or more nonzero charged constituents have threshold at least $2M$. This leaves possible bound states and a continuum of soft neutral radiation. It gives no exclusion of a nonperturbative particle.

## Exactly what the spin test loses

For a finite spectrum of massive short multiplets, use the graded character of the six-dimensional little group $\operatorname{Spin}(5)$. Eight real supercharges act in a half-BPS multiplet, giving four creation operators in its spinor $\mathbf4$. The universal graded factor is
$$
 D=\Lambda_{-1}\mathbf4=3+\mathbf5-2\mathbf4
$$
by $\Lambda^2\mathbf4=\mathbf1+\mathbf5$. Write the short spectrum as $DF$. A long multiplet at shortening supplies a second Clifford factor, giving $D^2G$. Only spatial rotations and fermion parity enter this test. For background on helicity supertraces see [Persson and Volpato, §5.1](https://arxiv.org/pdf/1504.07260).

Restrict to $SU(2)_+\times SU(2)_-\subset\operatorname{Spin}(5)$ with doublet characters $X,Y$. The spinor and vector characters $a,b$ restrict to $X+Y,1+XY$, so $D=(2-X)(2-Y)$. After stripping the first $D$, set $X=2$ and retain the entire polynomial
$$
 I(Y)=F(2+Y,1+2Y).
$$
This realizes the additive quotient by long recombination at the character level. Indeed the representation ring is $\mathbb Z[a,b]$ by highest weights. Substitution $b=2a-3$ followed by the injective substitution $a=2+Y$ has kernel exactly $(b-2a+3)=(D)$. This algebraic statement does not assume that a protected observable computing $I$ exists in this vacuum.

At the central element $-1$, $(a,b)=(-4,5)$ and $D=16$. Spin-statistics makes the graded character there the **unsigned** number of polarizations. If $I=0$, then $F=DG$ and the dimension at this sign of charge is divisible by $16^2=256$.

**Control in the same theory.** Take the first fundamental weight $\lambda$ of $A$, with $\lambda^2=4/5$. Only the untwisted sector contains this right charge. With diagonal Narain gluing the allowed left momenta lie in $\lambda+A$. The minimum squared norm is $4/5$, attained at the five permutations of $(4,-1,-1,-1,-1)/5$. At the BPS mass no left oscillator is possible. The Coxeter rotation acts transitively and freely on those five momenta. An order-five projection therefore leaves one full ground polarization space, since a vector at one momentum determines its invariant sum. Each chiral ground has bosons $\mathbf5+3\mathbf1$ and fermions $2\mathbf4$ under the massive little group. Thus the free string has exactly 256 polarizations with character $D^2$ and $I=0$. This proves sharpness for the perturbative test. It makes no assertion about persistence at finite coupling.

## An unsigned criterion at fixed coupling

Use a positive finite-volume regulator admitting electric flux through the boundary. Let $P_Q$ project onto the exact total charge, equivalently by Fourier projection over the Wilson torus $A_{\mathbb R}/5E$. Let $f\ge0$ be a smooth energy cutoff equal to one near $M$ and supported below $2M$. With vacuum energy subtracted, define an ordinary trace
$$
 Y(\beta)=V^{-1}\operatorname{Tr}_{R} P_Q f(H)e^{-\beta(H-M)},
 \qquad R=M^{-1}(M\beta)^\gamma,\quad V=R^5,\quad 1/2<\gamma<1.
$$
Assume a one-particle pole contributes the usual box density of momentum modes with $o(1/\beta)$ energy errors uniformly for $|p|\le K\sqrt{M/\beta}$ at each fixed $K$. Then a pole with $d_Q$ polarizations implies
$$
 \liminf_{\beta\to\infty}\beta^{5/2}Y(\beta)
 \ge d_Q\left(\frac{M}{2\pi}\right)^{5/2}.
$$
Indeed the spacing is $o(\sqrt{M/\beta})$. The dispersion $\sqrt{M^2+p^2}-M=p^2/(2M)+O(|p|^4)$ gives a Gaussian Riemann sum on the indicated ball. Positivity permits discarding the remaining states and sending $K$ to infinity after taking the lower limit. Here $d_Q\ge16$, or $d_Q\ge256$ if the full reduced test vanishes.

Consequently finiteness of $\int_{\beta_0}^\infty\beta^{3/2}Y(\beta)\,d\beta$ would exclude such a pole. Divergence could also come from a continuum. Both the gravitational regulator with the stated spectral property and a finite-coupling upper bound remain to be established. A vanishing fixed-volume genus expansion is insufficient. For example $(M/\beta)^{5/2}\exp[-e^{1/g}/(M\beta)]$ vanishes to all orders as the coupling $g\downarrow0$ at fixed $\beta$, yet gives a logarithmically divergent integral at every fixed $g>0$.

For W17, even exclusion at $Q$ would require magnetic invisibility of that same charge to give a counterexample. Conversely, detecting $Q$ alone would leave the other sites to be tested.

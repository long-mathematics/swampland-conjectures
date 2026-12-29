# Confinement energy on a flat Higgs branch

**29 December 2026.** In the rigid classical abelian model below, put opposite magnetic charges in two unit balls at distance $L$. Let $E_L$ be the infimum of the exterior energy, allowing arbitrary three-dimensional fields. For every fixed nonzero broken magnetic charge, as $L\to\infty$,
$$
 \boxed{\displaystyle E_L=
   \frac{2\pi v^2 L}{\log L-\log\log L+O(1)} .}                       \tag{1}
$$
Here $v$ is the length of the full Higgs vacuum vector in the specified kinetic normalization. Lengths are in fixed units. The bounded term can depend on the charge, vacuum and couplings. The energy diverges even though the limiting energy per length is zero. The result allows rotation of every hypermultiplet and motion away from the vacuum manifold. No shape or symmetry is imposed on competitors.

[Yung, (1.3)–(1.4), (3.22)–(3.25)](https://arxiv.org/pdf/hep-th/9906243v1#page=16) derived the leading logarithmic law in a related model by matching a core to a nearly massless tail. See also [Shifman–Tallarita–Yung, §1](https://arxiv.org/pdf/1411.3927v2#page=2) on the distinction from a nonzero Fayet–Iliopoulos term. Our lower bound is a flux and Newtonian capacity argument. It also determines the order of magnetic field energy and forces a minimum area of suppressed Higgs field on most enclosing spheres.

## 1. Model and magnetic data

Consider the charge matrix of [Greene–Morrison–Vafa, (3.1)–(3.2), (3.13)–(3.17)](https://arxiv.org/pdf/hep-th/9608039v2#page=11). For $N\ge2$ the first $N-1$ doublets $h_i$ have unit charges under the respective circles of $U(1)^{N-1}$ and the last has charge $(-1,\ldots,-1)$. Each is a complex two-vector of the same charge in both components, writing one member of a hypermultiplet in conjugate variables. Let $F$ denote the vector of real curvatures, with $D=d-iA$ in a unit-charge frame. We use
$$
 \begin{split}
  \mathcal E&=K(F)+\sum_i |D h_i|^2+V(h),\qquad
                  K(F)\asymp |F|^2 ,\\
  V(h)&\asymp\sum_{i<N}|\mu(h_i)-\mu(h_N)|^2,\qquad
  \mu(a,b)=(2\operatorname{Re}(\bar a b),2\operatorname{Im}(\bar a b),
                                                       |a|^2-|b|^2).
 \end{split}                                                        \tag{2}
$$
The comparisons have fixed positive constants. One may take any positive quadratic forms on the curvatures and on these moment map differences. In particular $|\mu(h_i)|=|h_i|^2$. Set $u^2=\sum_i|h_i|^2$. At infinity take a fixed nonzero vacuum $h^\infty$ with $u\to v=|h^\infty|$. The lower bound only needs this norm condition. For the [sixteen-node example](conifold-ends.md), $N=16$ and $v^2=16|h_i^\infty|^2$.

Work on the complement $\Omega_L$ of the two open unit balls in $\mathbb R^3$. The periods of $F/(2\pi)$ on the two outward spheres about the centers are $m,-m$ for some fixed $m\in\mathbb Z^{N-1}\setminus\{0\}$. No other magnetic defects are allowed. The infimum is over smooth connections on these bundles and smooth sections with the indicated vacuum at infinity and finite energy $E=\int_{\Omega_L}\mathcal E$. Traces at the inner spheres are free. All upper bounds below use a fixed radial core field at each sphere and vanishing sections there. No prescribed physical realization of a unit ball is needed in this variational problem.

## 2. Trial fields

Let $\ell=\log L$, $R=\ell$ and $d$ be distance from the closed segment between the centers. There is a smooth gauge field with the required periods, supported in $d<R$ in curvature, of energy $O(1+L/R^2)$. To construct it identify curvature with a vector field. Convolve the oriented segment current of strength $2\pi m$ with a radial unit mollifier supported in a ball of radius $R/4$. Its divergence is the difference of the mollified endpoint masses. Add at each endpoint the difference of its Coulomb field and the mollified Coulomb field, with the corresponding sign. This correction vanishes outside radius $R/4$ by radial symmetry, has bounded energy outside the unit ball and restores the point divergences. The smeared segment has size $O(R^{-2})$ and volume of support $O(LR^2+R^3)$. The resulting closed two-forms have integral periods in the stated units and therefore are curvatures. In a neighborhood of either ball one can instead arrange an exactly radial field for fixed inner traces, by starting the segment smearing correction outside a fixed collar, as detailed below.

The exterior of the capsule $d\le R$ is simply connected, so use a parallel frame there. Take $h=0$ inside and outside use
$$
                  h=h^\infty \min\{1,\log(d/R)/\log(L/R)\}.
$$
This costs no potential. The area of the distance surface is $2\pi Ld+4\pi d^2$. The scalar gradient energy is exactly
$$
             \frac{2\pi v^2 L}{\log(L/R)}
                  +\frac{4\pi v^2(L-R)}{\log^2(L/R)} .                \tag{3}
$$
The Lipschitz cutoff is approximable in energy by smooth ones supported away from the curvature region. One may smooth the scalar factor in the parallel frame without changing its ray. This proves the upper bound in (1), with additive error $O(L/\ell^2)$ relative to the fraction with denominator $\ell-\log\ell$.

For the optional fixed traces, for a fixed collar say $1\le r\le2$ the difference of the constructed field from the point Coulomb field extends across the center as a smooth closed two-form with uniformly bounded derivatives on $r\le3$. Take its primitive there by radial contraction. For a primitive $b$ subtract $d(\eta b)$, where $\eta$ equals one on $r\le2$ and vanishes near $r=3$. This costs $O(1)$.

## 3. Detecting low values on a sphere

Here and below $C,c>0$ may change, independently of $L$. For $\epsilon>0$ put
$$
 w(u)=\sqrt{u^2+\epsilon^2}-\epsilon,\qquad
 e=\mathcal E-|\nabla w(u)|^2,\qquad
 \mathcal R=\int_{\Omega_L}e,\quad \mathcal M=\int_{\Omega_L}K(F).
$$
On $u>0$ let $n=h/u$ be the unit vector in the direct sum bundle. Then
$$
     e=K(F)+V+u^2|Dn|^2+
                    \frac{\epsilon^2}{u^2+\epsilon^2}|\nabla u|^2 .   \tag{4}
$$
The residual energy is nonnegative everywhere. On each sphere about either center of radius $2\le r\le L/2$, write $e_r=\int_{S_r}e$, $k_r=\int_{S_r}K(F)$. Choose an index $a<N$ with $m_a\ne0$.

**Sphere estimate.** For a sufficiently large fixed $C_0$ set
$$
            s=C_0(\epsilon+e_r/\epsilon),\qquad
            P_r=\{x\in S_r:u(x)\le2s\}.
$$
Then
$$
                    \int_{P_r}|F_a|\ge\pi,\qquad |P_r|\ge c/k_r .    \tag{5}
$$
In particular a change of internal direction of a doublet cannot by itself evade the estimate.

**Proof.** Let $b=1/(4\sqrt N)$. Take a scalar cutoff $\chi$ between zero and one, zero at $u\le s$, one at $u\ge2s$, with derivative bounded by $C/s$. Take a similar cutoff $\psi$ rising from zero to one as $|n_a|$ goes from $b$ to $2b$. On their common support put $y=n_a/|n_a|$ and
$$
                         j=\operatorname{Im}\langle y,Dy\rangle .
$$
This is an ordinary one-form since the phase transformations cancel. With the Hermitian product linear in the second argument,
$$
                 dj=-F_a+\operatorname{Im}\langle Dy\wedge Dy\rangle.
$$
The last term has norm at most $C|Dn|^2$ where $|n_a|\ge b$. Thus the topology is tested without assuming a nonzero scalar component gives a global gauge. Extend $\chi\psi j$ by zero. Integrating its differential gives
$$
  \left|\int_{S_r}\chi\psi F_a\right|
       \le C\left(\frac{e_r}{s^2}+\frac{e_r}{\epsilon s}\right).
$$
Indeed $|j|+|d\psi|\le C |Dn|$ wherever the respective products are used and $\int_{u\ge s}|Dn|^2\le e_r/s^2$. On $s\le u\le2s$, (4) gives $\int |d\chi|^2\le C e_r/\epsilon^2$, since $s\ge\epsilon$. This proves the mixed term by Cauchy–Schwarz.

Where $u\ge2s$ but $\psi<1$ some doublet has length at least $u/\sqrt N$ and doublet $a$ has length at most $u/(2\sqrt N)$. Their moment map lengths differ by at least $3u^2/(4N)$. The differences in (2) therefore imply $V\ge c s^4$. The area of that part is at most $C e_r/s^4$ and its unsigned $F_a$ integral is at most $C\sqrt{k_r e_r}/s^2$. Since $|\int F_a|\ge2\pi$ and $k_r\le e_r$, enlarging $C_0$ leaves at least $\pi$ of unsigned flux in $P_r$. Cauchy–Schwarz proves (5).

## 4. Capacity of the low sets

Construct a positive measure $\nu$ by taking uniform probability area on $P_r$ times $dr$, for $2\le r\le L/2$ about **each** center. The interiors of the two families of shells are disjoint. The mass is $L-4$, and
$$
                 \int u\,d\nu\le C(\epsilon L+\mathcal R/\epsilon).
                                                                         \tag{6}
$$
Use the Newtonian energy
$$
            I(\nu)=\iint\frac{d\nu(x)d\nu(y)}{4\pi|x-y|}.
$$
We claim the bound
$$
          I(\nu)\le \frac L{2\pi}
                     \left[\log(1+C L\sqrt{\mathcal M/L})+C\right].    \tag{7}
$$

On each individual sphere the probability density is at most $C k_r$ by (5). Any ball of radius $t$ cuts out at most $C t^2$ of sphere area, uniformly in both radii and centers. For example, take a point in the intersection and use the cap of chord radius $2t$ about it. By integrating $\min(1,C k_r t^2)/t^2$ from zero to infinity, the $1/|x-y|$ potential of the probability is at most $C\sqrt{k_r}$ everywhere. On another sphere with the same center it is also at most $1/|r-r'|$. Integration in $r'$ therefore gives at most
$$
                  2\log(1+C L\sqrt{k_r})+C .
$$
Integrate in $r$ for both centers and apply concavity, padding the integration intervals with zeros up to total length $L$. The integral of $k_r$ is at most $\mathcal M$. For different centers use the bound $1/(L-r-r')$, whose integral on $[0,L/2]^2$ is $L\log2$. Including both orders and the factor $1/(4\pi)$ proves (7). It does not require the low areas to lie in a connected tube.

## 5. Sharp lower comparison

On $\Omega_L$ use the bounded scalar deficit $f=(w(v)-w(u))_+$. Cut it to zero at the unit spheres, leaving it unchanged from radius two outwards, and extend by zero to $\mathbb R^3$ to get $f_0$. A cutoff $\eta$ with $|\nabla\eta|^2\le C(1-\eta^2)$ costs only a bounded additive error, since
$$
      |\nabla(\eta f)|^2\le|\nabla f|^2+
                         f^2|\nabla\eta|^2/(1-\eta^2)
$$
where $\eta<1$. Thus
$$
        \int|\nabla f_0|^2\le E-\mathcal R+C,\qquad
        \int f_0\,d\nu\ge v L-C(1+\epsilon L+\mathcal R/\epsilon).    \tag{8}
$$
The latter uses $w(v)\ge v-\epsilon$, $w(u)\le u$ and (6). The function is in the homogeneous Dirichlet space. Indeed its positive truncations $(f_0-\delta)_+$ are compactly supported by the limit at infinity and converge in gradient norm. Testing against the Newtonian potential of $\nu$ gives, for all $\lambda>0$,
$$
          \int|\nabla f_0|^2\ge2\lambda\int f_0\,d\nu-\lambda^2 I(\nu).
$$
This follows by completing the square, since the potential solves $-\Delta U=\nu$ and $\int|\nabla U|^2=I(\nu)$. For fixed smooth fields the shell measure has bounded compactly supported density by (5), so the identities also follow by regularization.

Put
$$
        d_L=\ell-\log\ell,\qquad
        \lambda=2\pi v/d_L,\qquad \epsilon=K_0/\ell ,
$$
with $K_0$ a fixed constant sufficiently large to absorb $2C\lambda\mathcal R/\epsilon$ into $\mathcal R/2$ for large $L$. Equations (7)–(8) give
$$
 E\ge \frac{\mathcal R}{2}+2\lambda vL
       -\frac{\lambda^2 L}{2\pi}
                   \log(1+C L\sqrt{\mathcal M/L})-O(L/\ell^2).        \tag{9}
$$
Write $x=\ell\sqrt{\mathcal M/L}$. The logarithm equals
$d_L+\log(\ell/L+C x)$. Using $2\lambda vL-\lambda^2 Ld_L/(2\pi)=2\pi v^2 L/d_L$, we obtain
$$
 E-\frac{2\pi v^2 L}{d_L}
 \ \ge\ \frac{L}{\ell^2}\left[
     \frac{\ell^2\mathcal R}{2L}
       -\frac{2\pi v^2\ell^2}{d_L^2}\log(\ell/L+C x)-C'\right].      \tag{10}
$$
The bracket is bounded below uniformly, since $\ell^2\mathcal R/L\ge x^2$ and the logarithm grows only logarithmically at large $x$. This proves the matching lower bound. For any fields within $O(L/\ell^2)$ of the infimum the bracket must also be bounded above. It follows that
$$
          c\frac{L}{\ell^2}\le\mathcal M\le\mathcal R
                                             \le C\frac{L}{\ell^2}.   \tag{11}
$$
Indeed $x\to0$ or $x\to\infty$ would make the bracket diverge, and with $x$ controlled so is the positive term. The additive precision in (10) and (3) is equivalent to the bounded denominator error in (1).

## 6. Width and the infinite-length limit

Fix any $\delta>0$. By (11) on all but at most $\delta L$ of the combined radius intervals one has $e_r\le C_\delta/\ell^2$. Equation (5) then gives a set on that sphere with
$$
        u\le C'_\delta/\ell,\qquad
        |P_r|\ge c_\delta\ell^2,\qquad
        \int_{P_r}|F_a|\ge\pi .
$$
This is a lower bound on the area of suppressed scalar magnitude, with significant unsigned magnetic flux there. It is not a claim of a disk-shaped core or an upper bound on its radius.

There is a useful independent check at infinite length. For the ordinary homogeneous quartic moment map potential, consider a smooth stationary straight ansatz with only transverse magnetic components and Higgs fields, approaching a nonzero vacuum at infinity. In the transverse plane the scalar equation gives
$$
                 \Delta_{\rm Eucl} u^2=2\sum |Dh_i|^2+4V
$$
by Euler homogeneity. A bounded-above subharmonic function on the whole plane is constant. This also follows by integrating the circular mean derivative, since any positive integrated Laplacian would force logarithmic growth. Therefore every doublet is parallel and nonzero, and every gauge curvature vanishes by the first $N-1$ charges. No smooth stationary localized string of this kind carries the flux.

The result concerns external magnetic sectors with fixed cores in the classical model (2). It gives confinement in the sense of unbounded separation energy. It also demonstrates a loss of positive asymptotic linear tension in that model. The [D3 probe calculation](conifold-flux.md) allows no relaxation of the ambient metric or Higgs moduli and gives a different comparison. Neither controls the dynamical creation of a pair of cores in the full quantum theory, nor proves that the effective model remains valid at all scales.

The [checks](checks/higgs_energy.py) verify the moment map and residual formulas, spherical cutoff scaling, capacity constants, logarithmic optimization and the capsule comparison.

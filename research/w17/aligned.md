# Charged thresholds and the massless exchange pole

In the six-dimensional $(1,1)$ algebra, consider massive **half-BPS** particles with central charges on the same oriented ray. The full massless gravity-multiplet exchange residue between two of them vanishes to at least quadratic order at zero relative momenta. This includes fermion exchange. A regular splitting amplitude of one such particle into two vanishes at threshold and carries a specific relative vector. Both statements concern on-shell amplitudes. We specify the extra input for a two-body kernel below.

## 1. Where the threshold can occur

Use the [order-five embedding](electric.md) and scale all electric charges by five, so $X=5q\in E^*\subset A_4$. Measure the supersymmetry bound in units in which it is $|X|$. For a decomposition into two nonzero numerators $y,z$ with $y+z=X$, put $s=(|y|+|z|)^2$. If $y,z$ are linearly independent, then
$$
 s-|X|^2=\frac{2|y\wedge z|^2}{|y||z|+y\cdot z}
                       \ \ge\ \frac{4|y\wedge z|^2}{s}\ge\frac4s .
$$
The last bound uses integer minors. In particular $s\ge (|X|^2+\sqrt{|X|^4+16})/2$. If a longer decomposition contains any summand not parallel to $X$, group all others and apply this test. For a collinear decomposition only positive multiples of the primitive ray can give equality. Hence for a primitive charge the charged threshold stays strictly above the bound. This statement concerns separated particles. A new bound state or a particle accompanied by neutral radiation needs a different test.

At $\lambda=e_3-\mathbf1/5$ in one-based ambient coordinates one has $X=(-1,-1,4,-1,-1)$, $X^2=20$. The minimum sum of norms for at least two nonzero charged summands is **$2\sqrt6$**, or $\sqrt{6/5}$ times the bound. Three summands already cost at least six by the [minimum norm](electric.md#the-lattice-and-the-particle-convention). For two, order them by $y_3\le z_3$. If $y_3\le1$, then $z^2=20+y^2-10y_3\ge14$, costing at least $2+\sqrt{14}$. Otherwise both third components are two and the zero-sum condition gives each squared norm at least six. The unique minimizing pair up to order is
$$
              (-1,-1,2,0,0),\qquad (0,0,2,-1,-1).
$$
Indeed the remaining entries must be two minus ones and two zeros in each vector, with dot product zero modulo five against $(2,-2,0,4,-4)$. These are kinematic lower bounds with equality in the lattice calculation. We do not infer that the constituents exist as BPS particles.

More generally an [ambiguous perturbative charge](characters.md) with $n=5q^2/2$ equal to 2 or 3 modulo five has $X^2=10n$. Its multiplicity $k$ on the primitive ray of $\Gamma$ is prime to five. Since $\Gamma/E$ has order five the primitive charge itself is in $E$, and its level $n/k^2$ is again a nonsquare modulo five. All possible collinear threshold charges thus belong to $E$, although their individual levels may be in different residues.

## 2. The relative vector for a two-body splitting

Use the [Clifford conventions](quadrupole.md#2-the-massless-matrix-element). Denote by $K(v)$ the **upper right eight-by-eight block** of $\sum_{i=1}^5 v_i\Sigma_i$. Thus $K(v)^t K(v)=v^2 I$. A particle of mass $m$ with central charge $+m$ has rest supercharges $\sqrt{2m}\,\gamma(\epsilon_+)$ and zero small supercharges for $\epsilon_-$, where the signs refer to $\Sigma_9$. For complex spatial momentum $v$ with $v^2=0$ the boosted small charge is
$$
                         \frac{\gamma(K(v)\epsilon_-)}{\sqrt{2m}} .
$$
This follows from the spinor boost $I+\sum v_i\Sigma_i/(2m)$.

Take incoming mass $a+b$ at rest and outgoing masses $a,b>0$ with momenta $k,-k$, $k=\tau n$, $n^2=0$. This is exact three-point kinematics. On the graded tensor product of the two outgoing representations use
$$
 \gamma_{\rm diag}=\frac{\sqrt a\,\gamma_1+\sqrt b\,\gamma_2}{\sqrt{a+b}},
 \qquad
 \gamma_{\rm rel}=\frac{\sqrt b\,\gamma_1-\sqrt a\,\gamma_2}{\sqrt{a+b}}.
$$
They generate two anticommuting Clifford systems. The large supersymmetries identify the incoming Clifford representation with the diagonal factor. For $\tau\ne0$ the small ones require
$$
       \gamma_{\rm rel}(K(n)\epsilon_-) A(k)=0
                                      \qquad\text{for every }\epsilon_- . \tag{1}
$$
A continuous amplitude at zero must therefore vanish there. Take $n=e_1+i e_2$ and its conjugate. Their two images together span the eight Clifford directions, which have no joint kernel.

For a fixed $n$, $\operatorname{im}K(n)$ is a maximal isotropic four-space. The joint annihilator on the 16 relative states is one-dimensional. It is precisely the line $n$ in the relative $\mathbf5$ of $\operatorname{Spin}(5)$. For instance, at $e_1+i e_2$ these four Clifford operators raise the 12 rotation weight by $1/2$. The vector of weight one is killed and exhausts the line. The relative module has content $\mathbf5+3\mathbf1+2\mathbf4$. All nonzero complex null vectors are rotations and scalings of this example. The [check](checks/aligned.py) constructs the vector explicitly and tests all twenty coordinate null directions.

In a differentiable holomorphic germ the linear term has the form $k\otimes L$ on the relative vector and multiplicities, with the diagonal Clifford identification understood. Indeed any linear map preserving each complex null line is scalar. Apply it to every $e_i\pm i e_j$ to see this componentwise. In particular a smooth extension of the splitting numerator to real relative momentum has no constant term if it matches this limit. In the [overlap model](continuum.md) an actual uniformly Lipschitz numerator vanishing at the threshold minimum suffices for a **finite full radius** at equality. Its derivative after division by $r^2$ is $O(r^{-2})$ in five dimensions. Matching an irreducible off-shell coupling to the splitting limit is extra input.

## 3. Crossing a complete massless multiplet

Now scatter two aligned half-BPS particles elastically. At the massless pole take transferred spatial momentum $k=\tau n$, $n=e_1+i e_2$. In the center-of-mass frame choose the first particle's momenta $\tau(b\pm n/2)$, the other particle's momenta their negatives, where $b\cdot n=0$. The energies on each line are equal. Use smooth rest spin frames. Both small charges on each line are $O(\tau)$ by shortening. Assume bounded cubic sources for the cyclic polarization below, for all left polarizations. Use the standard massless module, normalized at momentum $k$ so its charges are $\sqrt\tau$ times the dimensionless $Q_j(n)$.

Fix any transverse external vector on the left of the gravity multiplet. On the right start with $v_-=(e_0-e_9)/2$ and take the ordered descendants
$$
 u_I=\left(\prod_{j\in I}Q_j(n)\right)v_- ,
            \qquad I\subset\{8,10,12,14\}.
$$
These four operators anticommute and square to zero. Their product on $v_-$ is $2(e_0+e_9)$ by the [massless calculation](quadrupole.md#2-the-massless-matrix-element). Thus the sixteen descendants form a basis. In a putative relation, apply the product complementary to a shortest nonzero term to isolate its coefficient. For each cubic vertex the Ward equations now give
$$
                          A(u_I)=O(\tau^{|I|/2}) .                       \tag{2}
$$
Each step applies an $O(\tau)$ massive Ward action and divides by $\sqrt\tau$ or $i\sqrt\tau$ for the opposite momentum. No exchange of limits with a spin trace is needed.

Sew the two right modules with the inverse of the nondegenerate invariant pairing $B$ of momenta $k,-k$. In the chosen convention the two charge families are $Q_j$ and $iQ_j$ after removing $\sqrt\tau$. Thus
$$
 B(Q_j u,v)+(-1)^{|u|}i B(u,Q_j v)=0 .
$$
The dimensionless pairing is independent of $\tau$ with the ordinary vector metric on bosons. Moving the operators to one side shows that $B(u_I,u_J)=0$ for $|I|+|J|>4$, by repetition. Consequently the inverse has zero entries for $|I|+|J|<4$ by block triangular inversion, ordering one basis by increasing degree and the other by decreasing degree. The dimensions in complementary degrees coincide. In fact the [direct matrix check](checks/aligned.py) gives nonzero entries only on complementary subsets for both the pairing and its inverse. The left polarizations are sewn with a constant metric on the transverse quotient. By (2), **the whole exchange residue is $O(\tau^2)$**, including the terms with two fermionic external transitions.

This is a statement about the numerator of the massless pole. If it has a smooth representative in the two real relative momenta $p,u$ with the same constant and linear Taylor terms under complex continuation, those terms vanish. Indeed $p-u=\tau n$ and $p+u=2\tau b$ in this test. Take $b=0$ and vary the null direction to test the transfer term, then vary $b\perp n$ to test the average. Changes of numerator by multiples of $(p-u)^2$ do not affect these orders. Thus ordinary exchange with such a numerator meets the leading angular test of [the coupled equation](exchange.md). For example the relativistic denominator
$$
 |p-u|^2-(\sqrt{m^2+p^2}-\sqrt{m^2+u^2})^2
$$
differs from $|p-u|^2$ by a smooth angular factor tending to one after division, since the difference of energies is $(p-u)\cdot(p+u)$ divided by their sum. The result does not supply an off-shell prescription. Nonanalyticities, additional poles and singular gauge-dependent pieces must be controlled in the actual kernel.

The [higher multiplicity test](contact.md) treats regular contact amplitudes. The conclusions here presume aligned BPS legs and cannot assume that the one-particle poles whose persistence is in question already exist at nonzero coupling.

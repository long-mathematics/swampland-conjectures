# Separating the axial tension from the string load

**Two comparisons.** The [oppositely loaded pair](paired-handle.md) carries almost all of its energy as longitudinal string charge in absolute value. That leading term would be a poor diagnostic of a wrapped sheet. In the same constraint model the smaller excess above it can be isolated both in a local stress measurement and by a difference of ADM masses. The second measurement compares equal string currents and equal magnetic clutches. Both are conditional on the source model.

## 1. What dominates a complete cut?

Use the notation and scales of [the electric loading calculation](electric-flux.md#5-a-simultaneous-hierarchy). Take $j>0$ for the absolute current on **each** distribution. For fixed positive integer $n$ replace each regular orbit by a stack of $n$ copies sharing **the same total** $j$. Use additive disk actions with equal displacements $j/n$ in each stack. The per-stack tension and excess at fixed current are
$$
 \rho_n=\sqrt{j^2+n^2\tau^2},\qquad
 b_n=\rho_n-j=\frac{n^2\tau^2}{\rho_n+j}
       \sim\frac{n^2\tau}{2\gamma},\qquad
 \gamma=\rho_1/\tau .
$$
Thus $b_n/\rho_1\asymp\gamma^{-2}$. This subtraction is mechanical. It neither asserts an allowed final state after decay nor assigns an independent conserved charge to the excess.

Take $n=1\bmod 5$. The induced RR class in the [charge model](rr-link.md) and the individual exterior phases are then unchanged. In particular $nm-m\in5E$ and the aggregate clutch can stay $2m$ for both $n=1$ and $n=6$. The angular density profiles and the three-form in [the constraint data](paired-handle.md#1-geometry-and-conserved-currents) stay fixed. This comparison uses stacks with no new flux or binding contribution. It makes no stability assertion for coincident branes.

The complete central cut has vector traction of order $(\kappa_6^2 L^2)^{-1}$. It dominates $b_n$ by a factor of order $\gamma^2 H^{-5/12}$. This is part of a more general obstruction to the use of that measurement. Suppose the current varies with $g$, with $\gamma\ge1$, $g\gamma^3 H=O(1)$ for small backreaction compared to the electric detuning, and $L=O(\gamma H)$ for the tachyon window. Then
$$
 \kappa_6^2 b_n L^2\lesssim g\gamma H^2
       \lesssim g^{2/3}H^{5/3}\longrightarrow0 .
$$
The constant in this bound can depend on $n$. One cannot make this excess dominate a magnetic stress of the displayed size by adjusting the exponents under those conditions.

## 2. Resolving one stack

On a section at $s$, integrate minus the axial matter pressure in the cap of angular radius $H^{1/2}/a$ around one of the two centers. The cap contains all of that stack and none of the other. Its physical radius is comparable to $r(s)H^{1/2}/a$, with $r(s)=L e^{-|s|}$ up to constant factors. The integrated brane contribution is exactly $\rho_n$. Both field contributions are nonnegative. Their sum is $o(b_n)$, uniformly in $s$.

Indeed the vector term is bounded by $C H/(\kappa_6^2 a^2 r(s)^2)$. Even with $r(s)$ of order $a$, division by $b_n$ gives
$$
 O\left(\frac{\gamma^2 H}{\lambda a^4}\right)=O(H^{-5/12}),
 \qquad \lambda=\kappa_6^2\rho_1 .
$$
For the three-form one can bound the entire cut contribution by $C\kappa_6^2 j^2 d$ using the strip primitive. Its ratio to $b_n$ is $O(\lambda\gamma^2 d)=O(H^{-1/5})$. Consequently the local matter traction minus $j$ is $b_n(1+o(1))$. This uses knowledge of the local displacement and the given smooth vector field. A concentrated magnetic dressing could change the answer.

## 3. Comparing the nonlinear ADM masses

Keep $L,\ell$, the vector field and both signed currents fixed. Write $u_0$ for the vacuum Green solution, $u_n$ for the stack solution with $n\ge1$ and $\sigma=\sigma_++\sigma_-$. Define
$$
             \ell_*=\tfrac12\int u_0^2\sigma\,d{\rm vol}_h
                           =L(1+o(1)).
$$
This is the mean smeared length in the vacuum reference geometry. For fixed $n>k\ge1$ in the same residue class as one, the ADM masses per spectator area obey
$$
 \boxed{\quad
 \mathcal M_n-\mathcal M_k =
  2\ell_*\,\frac{(n^2-k^2)\tau^2}{\rho_n+\rho_k}
                      (1+o(\gamma^{-2})) .\quad}                       \tag{1}
$$
In particular the sign is strictly positive for small $g$. The error here is relative to the **difference**. Subtracting the leading mass asymptotics of the two individual solutions would not justify (1).

To prove the formula use [the conformal equation](paired-handle.md#3-a-conformal-equation-with-a-positive-solution), with $V_n$ denoting its coefficient for the two stacks. The contraction estimates hold uniformly on each fixed finite list of multiplicities. Define
$$
 B=\frac{\beta}{8}\left(\frac1{u_n u_k^3}+
              \frac1{u_n^2u_k^2}+\frac1{u_n^3 u_k}\right),\qquad
 P=\mathcal L-V_n+B .
$$
Taking the difference cancels the puncture and gives
$$
 P(u_n-u_k)=\frac{\kappa_6^2}{4}(\rho_n-\rho_k)\sigma u_k .
$$
Let $P\psi=4\pi\sqrt L\,\delta_{p_0}$. In the weighted norm with reference $u_0$, the inverse of $\mathcal L$ followed on its right by multiplication by $V_n-B$ has norm $o(\gamma^{-2})$. This uses $B\le3\beta/(8u_0^4)$ and the inverse-cube bound. The Neumann series therefore gives $\psi/u_0=1+o(\gamma^{-2})$ uniformly. The solution is positive. Both $\psi-u_0$ and the difference of the two stack solutions are regular at the pole.

Green reciprocity and $\kappa_6^2=8\pi G_6$ give the exact identity
$$
 \mathcal M_n-\mathcal M_k
   =\frac{2\sqrt L}{G_6}(u_n-u_k)(p_0)
   =(\rho_n-\rho_k)\int\psi u_k\sigma\,d{\rm vol}_h .
$$
Since $u_k/u_0=1+o(\gamma^{-2})$, this proves (1). The same argument applies to a formal control with the brane stress reduced to that of the pure strings and the same flux. Such a control need not satisfy the RR incidence law. The $6$ versus $1$ test avoids that change of RR class.

## 4. Interpretation

The excess is a positive term in a specified initial source stress. The ADM comparison distinguishes it despite a larger common magnetic contribution. Neither test establishes a lower energy bound in a nontrivial torsion class. For instance five added copies could disappear without changing the proposed relative charge. A proof of a physical endpoint still has to explain which charge can be discharged and which flux is seen outside the moving core.

The [checks](checks/fixed_current.py) test the finite difference rather than a derivative, including a discretized nonlinear example and the cap and obstruction exponents.

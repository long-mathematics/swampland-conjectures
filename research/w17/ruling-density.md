# A conifold limit forces two independent magnetic densities on one scroll

**29 December 2026.** Let $X$ be the very general Gross–Popescu cover with the exceptional sections, $H$ the hyperplane and $A$ the abelian surface fiber. Normalize the Ricci-flat Kähler form $j_r$ to class $H+rA$, with $r>0$. On **each** of the eight singular fibers take the [ruled normalization](scroll-index.md#1-the-possible-supports)
$$
                         D\xleftarrow{p}\Sigma\xrightarrow{\nu} X
$$
over the elliptic curve $D$ of rulings. For the harmonic four-forms dual to the two electric degrees let
$$
                  \rho_{10}=p_!\nu^*\eta_{(1,0)},\qquad
                  \rho_{01}=p_!\nu^*\eta_{(0,1)} .
$$
Outside a discrete set of $r$ in the **open** chamber the two densities on each $D$ are linearly independent. In particular the first one is nonzero even though its integral is zero. We will use this for moving five-branes with nontrivial internal winding, without any transverse external circle.

## 1. A derivative in the Kähler cone

Put $\sigma_r=p_!\nu^*j_r^2$. The normalization is immersive and the rulings are smooth. The form $\sigma_r$ is a smooth positive area form of total integral $16$ by $H^2 A=16$, $A^2=0$. It is also twice the area form of the integrated normal metric on the family of curves. Indeed on a complex surface the square of the Kähler form is twice volume, which splits into vertical area and the area orthogonal to the fiber. The complex normal direction is the orthogonal lift of the parameter direction.

For $r>0$ the Ricci-flat form is real analytic in $r$ in each finite Hölder norm with enough fixed derivatives. This follows by writing the complex Monge–Ampère equation relative to a fixed holomorphic volume form with the volume constant given by the cubic. Use smooth representatives affine in $r$ and potentials of fixed mean. At each solution the derivative of the volume form in the potential is the scalar Laplacian times a fixed multiple of the volume form, an isomorphism to top forms of integral zero. Apply the analytic implicit function theorem and uniqueness. Differentiating the same equation in $r$ gives constant trace for the closed $(1,1)$-form $a_r=\partial_r j_r$, hence it is harmonic by the Kähler identities.

Use [the harmonic duals](vanishing-spheres.md#4-transfer-and-the-factor-of-two), with $h_r=j_r-r a_r$. The Lefschetz operator preserves harmonic forms. Thus
$$
 \rho_{10}=\frac{1}{32}\partial_r\sigma_r,\qquad
 \rho_{01}=\frac{1}{16}\sigma_r-(1+2r)\rho_{10}.                    \tag{1}
$$
Their integrals are zero and one. It suffices to prove that $\sigma_r$ cannot stay fixed for all $r>0$.

## 2. At a node of the contraction

The morphism $\mu:X\to Y\subset\mathbb P^7$ contracts the 64 sections to ordinary double points of a complete intersection of four quadrics, by [Gross and Pavanelli, Theorem 1.1](https://arxiv.org/pdf/math/0512182v1). Each scroll contains the nodes in its image and they are smooth points of the scroll, away from its double curve by [the secant description](scroll-index.md#1-the-possible-supports). Near any such point $\mu\nu$ parametrizes a **smooth embedded surface** in the nodal model. The map to $D$ is a submersion there.

We use two metric results with the same normalization of the hyperplane class.

* By [Tosatti, Theorem 1.1](https://arxiv.org/pdf/0710.4579v5) the forms $j_r$ converge smoothly off the exceptional curves as $r\downarrow0$ to the singular Ricci-flat metric of the polarized nodal model. Here $H$ is big and nef, and its null locus consists precisely of the contracted curves. Indeed the top power restricted to any subvariety not dropping dimension is positive by the hyperplane degree.
* By [Hein and Sun, Theorem 1.4 and (1.2)–(1.3)](https://arxiv.org/pdf/1607.02940v2) the limiting metric is asymptotic near each node in suitable biholomorphic cone coordinates to a positive multiple of the Ricci-flat quadric cone metric with potential $(\sum |z_i|^2)^{2/3}$. The derivative estimates hold to all orders with a positive power gain in cone radius. The hypotheses hold here. Perturbing the quadrics gives a polarized smoothing by smooth complete intersections with trivial canonical bundle. The nodes are canonical Gorenstein singularities, and the quadric cone is strongly regular over $\mathbb P^1\times\mathbb P^1$ with very ample $\mathcal O(1,1)$. The constant scale accounts for the convention on $2\pi c_1$.

## 3. The cusp in the limit

Off the finitely many ruling parameters containing nodes we have smooth convergence to $\sigma_0=p_!(\mu\nu)^*j_0^2$, using the limiting metric on the regular locus of $Y$. We compute a term of this function **on the punctured disk** about any one exceptional ruling parameter $w=0$. This avoids assuming convergence of integrals through the forming singularity.

In a surface chart near the node write $(w,t)$ for the base and ruling coordinates, putting the node at the origin. In the adapted cone coordinates the surface map has expansion $L(w,t)+O(|(w,t)|^2)$ with $L$ complex linear of rank two. Indeed the biholomorphism of germs gives an isomorphism on Zariski tangent spaces, and the smooth scroll branch is embedded. The linear image lies in the cone by taking leading terms. In particular $Q=|L(w,t)|^2$ is positive definite.

Write $s=(|w|^2+|t|^2)^{1/2}$. In Euclidean area coordinates on the two complex lines the restricted limiting square has density
$$
                  C Q^{-2/3}+E,\qquad
          |E|+s|\nabla E|\le C' s^{-4/3+\delta}                    \tag{2}
$$
for some $C,\delta>0$. In fact the potential $Q^{2/3}$ on the plane has complex Hessian determinant a positive constant times $Q^{-2/3}$, by reduction to the Euclidean norm and taking radial and orthogonal eigenvalues. For the error, rescale a fixed annulus by Euclidean scale $s$. The cone radius scales by $s^{2/3}$, the metric form by $s^{4/3}$ and its square by $s^{8/3}$. The rescaled surface map differs from $L$ by $O(s)$ in every fixed derivative norm on the annulus. Its image stays in a compact part of the regular cone. Thus the scaled square has $C^1$ error $O(s^\delta)$ for $\delta=\min(1,2\lambda/3)$ with $\lambda>0$ from the conical estimate. Undoing the Euclidean volume scaling $s^4$ gives (2).

Complete the square as $Q=a|t+bw|^2+c|w|^2$ with $a,c>0$. Compute the leading integral on $|t+bw|\le R$ for small fixed $R$,
$$
  \int C Q^{-2/3}\,d^2t
    =\frac{3\pi C}{a}\left((aR^2+c|w|^2)^{1/3}
                                       -c^{1/3}|w|^{2/3}\right).     \tag{3}
$$
The change to any fixed smooth cutoff agreeing near the node is smooth in $w$ for this leading term. The error in (2) is integrable at $w=0$. Its integral changes from that value by $o(|w|^{2/3})$. Indeed one may decrease $\delta$ to lie in $(0,1/3)$. On $|t|<2|w|$ the two error integrals are each $O(|w|^{2/3+\delta})$. Farther out the derivative estimate gives the bound
$$
             C' |w|\int_{2|w|}^{R'} y^{-4/3+\delta}\,dy
                               = O(|w|^{2/3+\delta}).
$$
The cutoff region away from the node only contributes a smooth variation.

All nodes over the same parameter contribute with the **same negative sign** in (3), and the rest of the compact ruling contributes smoothly. Consequently the punctured-disk density of $\sigma_0$ is
$$
                   b_0-b_1|w|^{2/3}+o(|w|^{2/3}),\qquad b_1>0 .      \tag{4}
$$
It cannot coincide there with a function smooth on the disk.

## 4. Consequence for the two readings

If $\sigma_r$ were independent of $r>0$, its common smooth value would coincide with $\sigma_0$ off the exceptional parameters, contradicting (4). At some fixed point of $D$ its density in a fixed area coordinate must therefore vary with $r$. The derivative at this point as a function of $r$ is analytic and not identically zero, so its zero set is discrete inside $(0,\infty)$. Away from that set $\rho_{10}$ is nonzero by (1). Since it has zero integral and $\rho_{01}$ has integral one, the two are linearly independent. Take the union of the eight exceptional sets for the simultaneous result.

The proof gives neither a specified good value of $r$ nor a uniform lower bound near the contraction. The conclusion applies to fixed smooth metrics away from the exceptional set, with no singular geometry used in the measurement. The [checks](checks/ruling_density.py) cover the derivative identity, tilted tangent planes, the sign of the cusp and its power.

## W17. An additional stability test on the nonflat internal branch

Consider the [repository’s four-dimensional truncation](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/W17-PHYSICAL-NEXT.md) on the smooth flat cover $\mathbb R^2\times T^2$. Let $1,2$ denote external coordinates and $3,4$ orthonormal internal coordinates. Assume a smooth equivariant Yang–Mills connection of finite action with $DF\in L^2$, stable under all compactly supported equivariant connection variations. The finite group preserves orientation and fixes both external coordinate fields. Use the orientation $1234$.

Then
$$
\|D F_{12}\|_2^2\ \ge\ \|D F_{34}\|_2^2 .
$$
If the gauge algebra is $\mathfrak{su}(2)$, the connection is locally analytic in gauges and $\int\langle F,*F\rangle=0$, the inequality is strict unless flat. Together with the dilation identity this forces equal curvature norms but a strictly greater derivative norm for the external curvature component in any nonflat stable example satisfying these hypotheses. This is a necessary test, leaving open profiles with that strict inequality.

**Proof.** Use the curvature-contraction method of [Stern](https://arxiv.org/abs/0808.0667), keeping only external translations, which are equivariant. Write
$$
F^+_{12,13,14,23,24,34}=(X,Y,Z,Z,-Y,X),\qquad
F^-_{12,13,14,23,24,34}=(U,V,W,-W,V,-U).
$$
The notation means the six indicated components in order. For $E=\tfrac12\|F\|_2^2$ the Hessian on an admissible one-form $h$ is
$$
Q(h)=2\|d_A^-h\|_2^2+4\int\langle F^-,h\wedge h\rangle,
\qquad (h\wedge h)_{ij}=[h_i,h_j].
$$
Indeed the difference between $E$ and $\|F^-\|_2^2$ is constant under compactly supported variations by Chern–Weil transgression. For $h_j=\iota_{e_j}F^+$, $j=1,2$, covariant Cartan differentiation gives $d_A h_j=D_j F^+$ since $d_A F^+=0$. Hence $d_A^- h_j=0$. These tests are justified by external radial cutoffs with gradient $O(1/R)$. Their error in the first term tends to zero by finite action, and the cubic curvature term is integrable by the flat product Sobolev inequality for $|F|$, Kato’s inequality and interpolation between $L^2$ and $L^4$.

In components $h_1=(0,X,Y,Z)$ and $h_2=(-X,0,Z,-Y)$. Their Hessians sum to $-8\int\langle U,[Y,Z]\rangle$. The flat Weitzenböck equation for the covariantly harmonic $F^+$ reads
$$
0=D^*D F^+_{ij}+\sum_k\left([F_{ki},F^+_{kj}]-[F_{kj},F^+_{ki}]\right).
$$
In component $12$ it is $D^*D X+4[Y,Z]=0$. Integration by parts with the same cutoffs therefore gives
$$
0\le Q(h_1)+Q(h_2)
=2\int\langle DU,DX\rangle
=\tfrac12(\|DF_{12}\|_2^2-\|DF_{34}\|_2^2).
$$

Suppose equality holds. The two tests are null separately, so polarizing against arbitrary compactly supported equivariant variations gives zero mixed Hessian by nonnegativity. The conclusion also holds for unrestricted compact tests by finite group averaging, since the mixed functional is equivariant. As $d_A^-h_j=0$, this says $\sum_k[F^-_{ik},(h_j)_k]=0$ pointwise for $j=1,2$ and all $i$. Expanding gives
$$
[U,X]=[V,X]=[W,X]=[U,Y]=[U,Z]=0,
\quad [V,Z]=[W,Y],\quad [V,Y]+[W,Z]=0.
$$
If $X$ and $F^-$ are each nonzero somewhere, analyticity and connectedness give a dense open set where both are nonzero. There $U,V,W$ lie in the real line through $X$ by the centralizer property in $\mathfrak{su}(2)$. If $U\ne0$, $Y,Z$ lie there too. Otherwise write $V=vX,W=wX$. The remaining equations on $[X,Y],[X,Z]$ have determinant of absolute value $v^2+w^2>0$. Thus $[Y,Z]=0$ on that dense set and everywhere. The Weitzenböck equation makes $X$ covariantly harmonic, so the cutoff argument forces $DX=0$ and finite action on the infinite-volume cover gives $X=0$, a contradiction.

The remaining cases are $F^-=0$ or $X=0$ identically. In the latter case $[Y,Z]=0$, and the other two self-dual Weitzenböck equations reduce to $D^*D Y=D^*D Z=0$ because their brackets involve $X$. Hence $F^+=0$ by the same cutoff argument. In either case the zero signed Pontryagin integral forces flatness. This argument uses no internal translation as an admissible test, and applies only in the stated classical truncation.

The [two-direction calculation](referee-heterotic.md) retains the full Hessian on the two test forms. It strengthens the estimate and gives a separate null-case proof. The derivative norm includes all four covariant derivatives. See also the noncompact extension in [Stern](https://arxiv.org/abs/0808.0667), where the range of admissible variations is different.

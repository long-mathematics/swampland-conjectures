# Opposite readings at the same quantized profile level

**29 December 2026.** In the [reduced profile family](profile-form.md) use the analytic coordinates there and normal ordering. The entire internal oscillator system, with **no imposed Fourier cutoff**, has states at identical fixed flux and external angular momentum with different limiting magnetic readings. For any sufficiently small fixed target internal moment $I>0$, the two limiting values differ to first order by $I f(0)/g_0$ on a charge $Q$ whose pencil density is $f$. The error in norm of the approximate eigenvector construction is $O_I(n^{-1/2})$ at internal level $n$.

This tests a specific prescription. We quantize a restricted phase space of classical solutions of an isolated straight arm. We neither derive normal ordering from microscopic M-theory nor assume that quantizing this subspace is a consistent truncation of the full quantum brane.

## 1. The model

Fix the center, the external circle shape and the flat zero modes as in the [profile calculation](profile-form.md). Set $\hbar_{\rm eff}=\Lambda^{-1}$ for the scaled canonical variables. Up to complex conjugation of the coordinates for one orientation, use oscillators
$$
      z_{k,\pm}\ \mapsto\ \sqrt{\hbar_{\rm eff}}\,a_{k,\pm},\qquad
     \bar z_{k,\pm}\ \mapsto\ \sqrt{\hbar_{\rm eff}}\,a^\dagger_{k,\pm}.
$$
Indeed the real symplectic area per complex plane in (3)–(4) there has magnitude $2\Lambda\,dx\wedge dy$. Changing the overall sign exchanges the two quantization conventions by conjugation. The two helicity labels still refer to the direction of the loop in the oriented coordinate $s$.

The internal level operator is $\sum k\,a^\dagger_{k,\pm}a_{k,\pm}$ with both signs summed. On its $n$-eigenspace take $I_n=n/\Lambda$. Equivalently the common shift in parameter is reduced by taking the fixed moment sector, with the external circle carrying the remaining absolute level $Nm-n$. The latter also follows from ordinary integral quantization of its rotation momentum. At fixed $N,c$ take $m\to\infty$ by choosing the longitudinal area as in (1) of the profile calculation. The total moment $Nm/\Lambda=N\mu c$ is fixed. Take $n$ nearest $\Lambda I$ for $0<I<N\mu c$. The external radius determined by the remaining level has a positive limit. These are statements in the periodic regulator model. In particular we do not treat a cap as a periodic boundary condition.

## 2. An all-mode bound

For any real analytic real-valued rotation-invariant function $P$ near zero on the internal $H^1$ slice, write its Taylor coefficients as
$$
              c_{\alpha\beta}\bar z^\alpha z^\beta,\qquad
                     |\alpha|_w=|\beta|_w=d .
$$
Here $|\alpha|_w=\sum k\,\alpha_{k,\pm}$ and the unweighted integer is denoted $|\alpha|$. Rotation invariance gives the equality of weights. Concretely the coefficients are obtained on finite coordinate planes and agree under inclusion. There are constants $M,B$ independent of the plane with
$$
                           |c_{\alpha\beta}|\le M B^d.              \tag{1}
$$
Indeed after complexification treat the barred and unbarred variables as independent. The squared norm is equivalent to the sum of $k$ times their squared magnitudes by [the Fourier formula](profile-form.md#4-helicity-and-the-cap-period). The polydisks of radii $\delta\,2^{-k}$ for both sets lie in a common ball of analyticity and boundedness for sufficiently small fixed $\delta<1$. Cauchy's inequality gives (1), since $|\alpha|+|\beta|\le 2d$.

Define $\widehat P_n$ by normal ordering this series on level $n$. Every term with $d>n$ vanishes because all lowering operators act first. For $d\le n$ only modes through $n$ occur, and only finitely many monomials and occupation states exist. Thus this is a finite self-adjoint matrix, with no series convergence issue at fixed level. The conjugate convention exchanges the two multi-indices in this prescription.

Let $|n,e\rangle$ put every particle in a chosen weight-one mode $e$. For $\widehat P_n|n,e\rangle$, the only terms that contribute have $\beta$ concentrated there, with $\beta_e=d$. On the diagonal the entry is
$$
            \sum_{d=0}^n c_{de,de} I_n^d
                          \prod_{j=0}^{d-1}(1-j/n),                 \tag{2}
$$
where $de$ denotes $d$ copies of the selected oscillator. It differs by $O_I(n^{-1})$ from the classical value on that axis at magnitude $\sqrt{I_n}$. Indeed the product differs from one by at most $d(d-1)/(2n)$ and the omitted tail decays geometrically for $BI_n<1$ bounded away from one.

Every off-diagonal term must create at least one quantum in an initially empty mode. Each annihilation and each creation, including the scaling $\sqrt{\hbar_{\rm eff}}$, contributes a factor at most $\sqrt{I_n}$, since no intermediate level exceeds $n$. The first creation in an empty mode contributes $\sqrt{I_n/n}$. Thus the norm contributed by one monomial, with coefficient, is at most
$$
                     M B^d I_n^{(d+|\alpha|)/2}/\sqrt n .
$$
The number of choices for $\alpha$ at weight $d>0$ is at most $2\cdot3^{d-1}$. Ordered compositions with an independent one of two colors on every part already give this upper bound. For $I$ sufficiently small, $I_n<1$ and $3B\sqrt{I_n}<1$ with a uniform margin. Summing by the triangle inequality bounds the full off-diagonal norm by $O_I(n^{-1/2})$. In particular no estimate on cancellations between different Taylor orders is needed. The same bounds hold in the conjugate convention.

## 3. The paired measurement

Apply the result to the analytic cap functional $P_Q$ and the two choices $e=(1,+),(1,-)$. Its two classical values at $\sqrt{I_n}$ differ from their limits at $\sqrt I$ by $O_I(n^{-1})$. Write these limits as $p_+,p_-$. Then
$$
  \big\|(\widehat P_{Q,n}-p_\pm)|n,(1,\pm)\rangle\big\|
                              =O_I(n^{-1/2}),\qquad
                p_+-p_-=\frac{f(0)}{g_0}I+O(I^2).                  \tag{3}
$$
The spectral theorem gives actual eigenvalues within the same error. On the product of two independent arm spaces take the difference operator, using opposite internal helicities on the two factors. The product vector has the analogous norm bound for $p_+-p_-$. Its phase exponential has the same estimate up to $2\pi$, by the scalar Lipschitz bound. At $f(0)\ne0$ the limiting difference misses $\mathbb Z$ for all sufficiently small positive $I$, so the finite pair has nonintegral eigenvalues for all sufficiently large $n$.

Within this reduced model, imposing ordinary integral products of the two fluxes does not restore the invisibility of the doubled ruling. It is important that the calculation uses the *difference* of the internal cap functionals. A loop with a given exterior angular momentum need not have a fixed signed area in the curve parameter disk. The two-factor Hilbert space describes independent regulated straight arms. A dynamical quantum state on the joined geometry, any additional constraints at the turns and the physical ordering of the holonomy remain open.

The [checks](checks/profile_levels.py) include fixed-level matrices with both helicities and higher modes, nonzero mixing, diagonal falling factorials and a weighted partition count.

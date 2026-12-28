# What a fully broken instanton orbit would protect

The [Ramond parity argument](parity.md) does not control corrections sensitive to the order-five RR background. Two separate tests below use supersymmetry instead. First, an ordinary integral over all sixteen broken fermionic translations vanishes on the two- and three-point BPS configurations at issue. Second, **a regular double supercommutator transports the entire BPS kernel, even if zero is in the continuous spectrum**. The second result needs a deformation identity for an operator. The first result alone does not give that identity. A singular example shows how a kernel can disappear.

## 1. Which instantons break all supersymmetries?

The perturbative island has only the right spacetime supercharges. In a toroidal parent, the supersymmetries of a conventional Euclidean D-brane form the graph of an invertible left-right spinor gluing map. See [Green and Gutperle, (16)–(18)](https://arxiv.org/pdf/hep-th/9604091v1). Over the complex numbers this graph has zero intersection with the right charges alone. A regular orbit of such boundary conditions with separately distinguishable image components and diagonal action of the surviving charges therefore breaks all sixteen. A cancellation of variations between indistinguishable components would require a further check. This argument is about conventional boundary conditions. It is not a classification of all finite-action configurations at discrete theta.

For an example of generating the dependence on fermionic collective coordinates by acting with sums of broken charges see [Green, Kovacs and Sinha, (2.34)–(2.36)](https://arxiv.org/pdf/hep-th/0503077v3). Their plane-wave system has different supersymmetry and computes nonzero mass-matrix elements. We use the following explicit hypothesis for a term in the island. After fixing all other moduli its orbit integral on external states has the form
$$
         \int d^{16}\eta\,\exp\left(\sum_{a=1}^{16}\eta_a W_a\right)
                            \mathcal B ,
$$
where $W_a$ are the total supersymmetry actions on the external legs and $\mathcal B$ is regular on the kinematics used. Total momentum and charge conservation give $\{W_a,W_b\}=0$. Thus the answer is the product of all sixteen actions up to the sign of the measure. This also holds for a sum of terms with the property after integration over the remaining data, provided those operations commute and introduce no surface terms.

In particular one cannot integrate disconnected pieces over independent copies of a common fermionic coordinate. [Sen, §2](https://arxiv.org/pdf/2407.06278v2#page=5) discusses this issue for the D-instanton effective action and the role of target-space connected contributions. See also [Sen on the treatment of open-string zero modes](https://arxiv.org/abs/2002.04043v2). Gauge invariance of that construction does not by itself prove the orbit hypothesis here.

## 2. Vanishing at separated on-shell insertions

If a nonzero linear combination of the sixteen $W_a$ vanishes as an operator on the external representations, the product vanishes. This is stronger than its annihilation of a particular invariant amplitude.

* For two opposite BPS legs at equal momentum, all eight small directions act by zero in the common rest frame.
* With two equal-mass BPS legs at momenta $\pm k/2$ in the static frame and a massless leg at $k=\tau(e_1+i e_2)$, the common zero directions are the intersection of the negative $\Sigma_9$ space and $\ker C(k)$ in the [Clifford conventions](quadrupole.md#2-the-massless-matrix-element). The intersection has complex dimension four. The massive boost corrections vanish there. On the massless module the two maps vanish as well, by transversality and the Clifford relation. The conclusion includes gravitino polarizations.
* For a massive BPS splitting into two aligned massive BPS legs at $\pm k$ the same four directions work by [the relative charge formula](aligned.md#2-the-relative-vector-for-a-two-body-splitting).

This proves a zero for regular on-shell terms of the indicated type, including any regular common-orbit integral of several sources. The argument does not divide by a kinematic zero. A singular limit of off-shell amplitudes, a boundary of collective-coordinate space or a repeated insertion with an intermediate propagator cannot simply be set to zero using this test.

## 3. A deformation theorem with no spectral gap

Here is a separate Hilbert-space criterion for an exact interpolation. Fix a charge sector in a common rest-frame Hilbert space. Write $H(t)\ge0$ for the energy **above the supersymmetry bound** at deformation parameter $t$. Its zero eigenspace counts normalizable BPS states. Assume on a compact parameter interval that the bounded transform
$$
                  A=H(1+H)^{-1},\qquad R=I-A
$$
has a strongly measurable integrable norm derivative $\dot A$ and is recovered by integrating it. For a fixed finite $\Lambda>0$ use $P=\mathbf1_{[0,\Lambda]}(H)$. No continuity of $P$ is required. All following operators are measurable and the equations are assumed almost everywhere. On $P$ let $S,T$ be two real small supercharges normalized by
$$
                      S^2=T^2=H,\qquad ST+TS=0 .
$$
They are bounded on this subspace and commute with its energy. Restrict $H,A,R$ to $P$ when working on this block. Suppose
$$
 P\dot A P= i R\{S,[T,X]\}R + A Y+Y^\dagger A + C_0,\qquad
                  -c_0 A\le C_0\le c_0 A ,                            \tag{1}
$$
with $X=X^\dagger$ even and $\|X\|,\|Y\|,c_0$ integrable. A summable family of such double variations with different charge pairs is allowed. The $Y$ term allows, for example, a regular unitary change of spin frame or a total-time derivative represented by a commutator. The hypothesis is on the low-energy block only. It need not be trace class or finite rank.

**Conclusion.** There are bounded invertible operators $U(t)$ with $U(t_0)=I$ carrying $\ker H(t_0)$ onto $\ker H(t)$. The bounds persist if the parameter endpoint is included by norm continuity with the stated integrability up to it.

To prove this, on the low block set $J=iST/H$ at positive energy and zero on the kernel. This quotient is a bounded self-adjoint contraction by the charge relations. Equivalently take the product of the two charges normalized by $\sqrt H$ on the positive subspace. Then
$$
 i R\{S,[T,X]\}R=A B+B^\dagger A+C,\quad
 B=J X R,\qquad C=i R(T X S-S X T) R .
$$
In fact the two outer products are $i R(ST X-X TS)R$. The middle terms satisfy
$$
            |\langle v,C v\rangle|\le2\|X\|\langle v,A v\rangle
$$
because $\|SRv\|^2=\|TRv\|^2=\langle v,H R^2 v\rangle\le\langle v,A v\rangle$. This controls mixing even when the positive energy accumulates at zero.

Extend these low-block coefficients by zero. The remaining blocks of the derivative are exactly $A F+F^\dagger A$ for
$$
                 F=(A|_{I-P})^{-1}(I-P)\dot A(I+P)/2 ,
$$
where the inverse on the high subspace is bounded by $(1+\Lambda)/\Lambda$. It follows that
$$
 \dot A=A G+G^\dagger A+C_1,\qquad
 G=B+Y+F,\qquad -c A\le C_1\le c A
$$
with integrable bounds. Solve $\dot U=-G U$ by the convergent integral series and the inverse equation by right multiplication. Then $\partial_t(U^\dagger A U)=U^\dagger C_1 U$. The scalar Gronwall inequalities in either direction give
$$
    e^{-\int c} A(t_0)\ \le\ U(t)^\dagger A(t)U(t)
                              \ \le\ e^{\int c} A(t_0),                \tag{2}
$$
where the integrals use the unoriented parameter segment. Positive operators with these inequalities have the same kernel. Since $\ker A=\ker H$, the claim follows.

## 4. What a collective-coordinate calculation would have to show

An exact identity for a marked insertion on a Euclidean time interval would suffice. For example suppose the low block of $-\partial_t e^{-\ell H}$ is the low block of
$$
       \int_0^\ell e^{-(\ell-s)H}\, i\{S,[T,X]\}\,e^{-s H}\,ds
$$
plus terms that yield allowed remainders in (1). Laplace integration against $e^{-\ell}$ gives (1) when differentiation, compression and the integrals are justified, since $R=\int_0^\infty e^{-\ell}e^{-\ell H}d\ell$. The projection here is applied **after** differentiation. An endpoint difference giving $[A,Y]$ with $Y$ anti-Hermitian fits the transport equation. A general boundary contribution need not have this form.

In particular if all eight distinct small charges occur in succession as graded commutators, the other six give a candidate $X$ after extracting two and taking the Hermitian part with the appropriate phase. A bounded precursor on $P$ costs at most $(2\sqrt\Lambda)^6$ times its norm for the six steps. The other eight massive charges, if present, are bounded on the same fixed-charge block for a bounded central charge. The estimate is independent of the smallest positive eigenvalue. Moving the supercharges through an interacting Euclidean amplitude to obtain that form, including possible endpoint and contact terms, is substantive extra input.

The requirement that (1) be integrable is real. On a sixteen-state graded Clifford space take eight small charges $S_j=t\gamma_j$ and $H=t^2 I$, $0\le t\le1$. The gap opens immediately. For positive $t$ take
$$
                      W(t)=\frac{\gamma_1\cdots\gamma_8}{128\,t^7}.
$$
Acting successively by the graded commutators with $S_1,\ldots,S_8$ gives $2tI=\dot H$. The first six operations leave a coefficient of order $1/t$ in the double variation. The bound fails exactly at the missing endpoint. This example passes a pointwise eight-charge test and even has $\dot H(0)=0$.

The [matrix checks](checks/instantons.py) test the shared annihilators, both derivative decompositions with mixing and the singular example. A physical use would require a supersymmetric interpolation from a sector with known BPS kernel, with control of every contribution in (1). A discrete theta angle is not a continuous scalar modulus. A formal instanton counting parameter need not define an actual unitary interpolating family. No such physical path or classification of all saddles is asserted here.

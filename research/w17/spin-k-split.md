# Splitting the torsion extension for the point sign

**29 December 2026.** In using the [point-sector test](point-orientation.md) on translation quotients there is a possible obstruction. A prescribed sign on a loop of points has to extend to the topological $K$-group, and the quotient of the point subgroup may itself have two-torsion. Here is a splitting argument which includes this case.

**Result.** Let $Y$ be a closed connected smooth spin six-manifold with $b_1=0$. Use untwisted complex topological $K$-theory and integral cohomology unless coefficients are given. Write $T$ for torsion. Both sequences
$$
 \begin{array}{rcccccl}
 0&\to&T H^4(Y)&\to&T K^0(Y)&\longrightarrow&T H^2(Y)\to0,\\
 0&\to&H^5(Y)&\to&T K^1(Y)&\longrightarrow&T H^3(Y)\to0
 \end{array}                                                        \tag{1}
$$
split as abelian groups. There is no choice of natural splitting asserted. For a smooth projective Calabi–Yau threefold with these hypotheses this gives
$$
                  T K^1(Y)\simeq H_1(Y)\oplus\operatorname{Br}(Y).
$$
In particular the abstract direct sum is a derived invariant by [Addington, Proposition and (1)](https://arxiv.org/pdf/1306.6538v4#page=3). Neither summand need be individually invariant.

The conclusions about these groups for Calabi–Yau threefolds appear in [Doran and Morgan, Corollaries 4.3 and 4.5](https://arxiv.org/pdf/math/0605074v1#page=35). Addington's footnote 1 records objections to the proof, including the lack of additivity of the Chern class tuple. Here we work with the multiplicative filtration, prove a divisibility statement with finite coefficients and lift cyclic generators separately. We do not assume a section of the extension, or the disputed identity of their Lemma 4.2.

## 1. The square of a torsion class

Let $t\in H^2(Y)$ be killed by an even $n$. Then
$$
                         (n/2)t^2\in n H^4(Y).                       \tag{2}
$$
First take $z\in H^2(Y;\mathbb Z/n)$ and write $t_n$ for reduction. Let $\partial$ be the Bockstein on mod-$n$ cohomology from the middle coefficient group $\mathbb Z/n^2$. It is the integral Bockstein followed by reduction, as seen by lifting a cocycle to integer cochains and dividing its coboundary by $n$. This description also proves the graded product rule. Choose $a\in H^1(Y;\mathbb Z/n)$ with integral Bockstein $t$. Now $\partial(a z^2)=0$ because $H^6(Y)$ is torsion-free. Hence
$$
                         t_n z^2=2 a z\,\partial z .
$$
On further reduction modulo two we have $\bar t\,\bar z^2=0$. The spin Wu class $v_2=w_2+w_1^2$ vanishes. The Cartan formula and the integral lift of $\bar t$ therefore give
$$
 0=\langle\mathrm{Sq}^2(\bar t\,\bar z),[Y]\rangle
   =\langle\bar t^2\bar z+\bar t\,\bar z^2,[Y]\rangle
   =\langle\bar t^2\bar z,[Y]\rangle .
$$
In particular $\langle t_n^2 z,[Y]\rangle$ is even in $\mathbb Z/n$. Multiplication by $n/2$ kills it. All homomorphisms $H_2(Y)\to\mathbb Z/n$ are represented by such $z$ by the universal coefficient sequence. They detect $H_2(Y)/nH_2(Y)$ by cyclic decomposition. Apply this to the integral Poincaré dual of $(n/2)t^2$ to prove (2).

For $n=2$ this agrees with the [independent two-torsion lift used for genus-one fibers](../d08/orientation.md#3-a-lift-of-two-torsion-in-topological-k-theory), which uses a rank-three bundle construction. For $n>2$ it matters that we test reductions of classes modulo **$n$**. We need no assertion that $t^2$ is divisible by two in integral cohomology for every even-order $t$.

## 2. The even group

The Atiyah–Hirzebruch filtration degenerates at ordinary cohomology here, as in [Addington's proof](https://arxiv.org/pdf/1306.6538v4#page=3). Indeed the unit survives, degree one is zero, all degree-two classes are realized by line differences, and the possible differential from degree three to degree six vanishes rationally with torsion-free target. The other positive differentials either have zero coefficient group or are out of range.

On $K^0$ remove rank. The remaining filtration $F^2\supset F^4\supset F^6$ has quotients $H^2,H^4,H^6$ in order. The top term splits off by spin pushforward to a point. A generator is the $K$-theory pushforward of a point in a coordinate ball, by the Bott class on that ball, and its index is one by composition. Thus projection identifies $T F^4$ **isomorphically** with $T H^4$. Every torsion $t\in H^2$ lifts to a torsion element $x=[L]-1$ with $c_1(L)=t$, since its Chern character is zero rationally. This proves exactness on the first line of (1).

Let $n$ be the order of $t$. The element $x^3$ is zero since it is torsion in $F^6$. The projection of $x^2$ in $H^4$ is $t^2$ by multiplicativity of the filtration with the Bott generator convention. As $L^n$ is trivial,
$$
                         n x=-\binom n2 x^2 .                        \tag{3}
$$
For odd $n$ the right side is zero since $n t^2=0$. For even $n$ it projects to a multiple of $n$ by (2). Any integral class whose $n$-fold multiple is torsion is itself torsion. The isomorphism on $T F^4$ therefore gives $y\in T F^4$ with $n y=n x$. Now $x-y$ lifts $t$ and has exactly its order, using $y=0$ in the odd case. Choose these lifts on cyclic generators. Their sum defines a section of the first line.

## 3. The odd group and signs

The odd filtration is
$$
                0\to H^5(Y)\to K^1(Y)\to H^3(Y)\to0.
$$
The first term is finite since it is $H_1(Y)$, giving the second line of (1) on torsion. Spin $K$-Poincaré duality in even dimension and the universal coefficient sequence identify $T K^1$ with the Pontryagin dual of $T K^0$. Indeed the torsion of $K$-homology in degree one is the $\operatorname{Ext}^1_{\mathbb Z}(K^0,\mathbb Z)$ term, with free quotient. Ordinary duality and universal coefficients likewise identify $T H^2$ and $T H^4$ with the duals of $H_1$ and $T H^3$ respectively. Thus the **middle group** of the second line is abstractly isomorphic to the direct sum of its outer groups.

Here that fact suffices to split the specific sequence. For finite abelian groups $0\to A\to B\to C\to0$ with $B\simeq A\oplus C$, the number of elements killed by any $n$ in $B$ is $|A[n]|\,|C[n]|$. Hence $B[n]\to C[n]$ is surjective for every $n$. Lift cyclic generators with their original orders. The free part of $H^3$ also lifts, so $H^5$ is a direct summand of the full $K^1$.

In particular **every sign on points extends** for smooth projective Calabi–Yau threefolds with $b_1=0$. A family of point sheaves along a loop gives precisely its dual in $H^5\subset K^1$, by the graph Thom-class calculation of [the point-sector construction](point-orientation.md#2-realizing-the-four-choices-simultaneously-on-the-stack). Extend the chosen sign to $K^1$ and use the same multiplicative sign bundle on the realized stack, with [Joyce and Upmeier, Proposition 4.3, Theorem 4.4 and Proposition 5.12](https://arxiv.org/abs/2001.00113v2). Starting with any global orientation datum one can in particular cancel the entire point sign. We use their ordinary compatibility with exact sequences. We impose no higher associativity condition and do not determine the canonical orientation or any physical sign in this argument.

## 4. Testing the spin hypothesis

Begin with $\mathbb{RP}^5\times S^1$ and do surgery along $\{p\}\times S^1$ with the product framing. The resulting oriented closed six-manifold is
$$
      ((\mathbb{RP}^5\setminus\mathring D^5)\times S^1)
                   \ \cup_{S^4\times S^1}\ (S^4\times D^2).
$$
Its fundamental group is $\mathbb Z/2$. The punctured projective space retracts onto $\mathbb{RP}^4$. Mayer–Vietoris gives $H^2=H^4=\mathbb Z/2$ by restriction to the first piece. In degree two the preceding map to $H^1(S^4\times S^1)$ is onto, and in degree four the added piece maps isomorphically to the intersection in that degree. The nonzero $t$ in degree two reduces on $\mathbb{RP}^4$ to the square of the mod-two generator. Its square reduces to the nonzero fourth power, violating (2) for $n=2$. The tangent $w_2$ is that same nonzero square on the first piece, from $(1+a)^6$. It has the integral lift $t$, so the manifold is spin$^c$ and the top index splitting still works. Equation (3) forces $2x=-x^2\ne0$, giving order four in $T K^0$. The even extension genuinely fails here.

[Checks](checks/spin_k_split.py) exercise the finite-coefficient divisibility criterion, generator orders and nonsplit control. They do not replace the duality or cohomology arguments.

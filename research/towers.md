# Towers, species and positive potentials

These results concern specified metrics, spectra and potentials. The first theorem uses a bound on an actual tower gap. The second fixes a prescription for counting Kaluza–Klein modes. Deriving either input in arbitrary quantum gravity remains a separate problem. Throughout, $d>2$, $k=d-2$ and the reduced $d$-dimensional Planck mass equals one.

## 1. A uniform obstruction to scale separation at the critical slope

**Theorem (C05, C06, C10, C22 under a tower hypothesis).** Let $x$ range over a closed convex polyhedral cone $K$ in a finite dimensional Euclidean space, and $z$ over a bounded set of auxiliary coordinates. The norm on $x$ can come from any fixed positive definite form. Assume the positive definite field space metric on the region under study obeys

$$
 ds \le |dx|+B|dz|
$$

for a constant $B$. In one o-minimal expansion of the reals containing the exponential, assume the region, the metric and a positive $C^1$ potential $V$ are definable. Use the full metric gradient, with definable extensions to a neighborhood at a boundary. Both $m$ and $M$ below are positive. Suppose an available light tower has characteristic mass bounded above by

$$
 m \le M e^{-h(x)},\qquad h(x)=\max_{1\le j\le J} b_j\cdot x,\qquad h(x)\ge a|x|\quad(x\in K),\qquad a>0 .
$$

The light tower may change from point to point. Its mass need not be definable. Then for every fixed $C\ge0$ and $\delta>0$ there is a constant $c>0$ such that throughout the region

$$
 \|\nabla\log V\|\le 2a+C(1+|x|)^{-1-\delta}
 \quad\Longrightarrow\quad
 V\ge c\,e^{-2h(x)}\ge (c/M^2)m^2 .
$$

Thus at $a=1/\sqrt{k}$, no sequence of points meeting the critical slope bound can have $V/m^2\to0$. The constant can depend on all the data of the fixed theory. The conclusion also holds in a finite union of such charts. It makes no sign assumption on terms in a representation of $V$.

**Proof.** Suppose the infimum of $Ve^{2h}$ on the displayed sublevel set is zero. Definable choice gives a definable curve of points in this set with $Ve^{2h}\to0$. By the one-variable monotonicity and cell decomposition theorems we can take it $C^1$ on a terminal interval, and each bounded coordinate has finite variation there. If $x$ is bounded, the path has finite length and the imposed gradient bound keeps $\log V$ bounded below, a contradiction.

Otherwise $r=|x|\to\infty$ and $x/r\to u\in K$ for a unit vector $u$. Reparametrize eventually by $t=x\cdot u\to\infty$, and write $x=tu+y(t)$ with $y\perp u$ and $|y|=o(t)$. Each component of $y'$ has a limit in the extended reals by definability. Sublinearity forces every limit to be zero. Eventual monotonicity of the components gives
$\int_{t_0}^t |y'|\,ds=O(1+|y(t)|)$. Since $\sqrt{1+|y'|^2}\le1+|y'|^2/2$, for every $\eta>0$ the path length from a fixed initial point satisfies

$$
 L(t)\le t+\eta |y(t)|+O_\eta(1).
$$

Here the bounded $z$ coordinates contribute finite length. Also $\int (1+r)^{-1-\delta}\,ds_{\mathrm{metric}}<\infty$, since $r\ge t$, the $x$ speed is bounded and $z$ has finite variation. Integrating the gradient inequality gives $-\log V\le2aL(t)+O(1)$.

If $h(u)>a$ then $h(x)=t h(u)+o(t)$, which already contradicts $Ve^{2h}\to0$. Suppose $h(u)=a$. Put $I=\{j:b_j\cdot u=a\}$. For each unit $w\perp u$ in the tangent cone of $K$ at $u$, the segment $u+\varepsilon w$ lies in $K$ for small positive $\varepsilon$ by polyhedrality. For sufficiently small $\varepsilon$,

$$
 a+\varepsilon\max_{j\in I} b_j\cdot w
 =h(u+\varepsilon w)\ge a\sqrt{1+\varepsilon^2}>a.
$$

The feasible unit transverse vectors form a compact set. Consequently the maximum on the left has a positive lower bound $\gamma$ there. If the set is empty then $y=0$. Otherwise $y/|y|$, whenever defined, is feasible by convexity, so $h(x)\ge at+\gamma |y|$. Taking $\eta<\gamma/a$ yields $-\log V\le2h(x)+O(1)$, again a contradiction. This proves the uniform bound.

**Sharpness and limits.** In one canonical field $x>1$, take $m=e^{-ax}$ and $V=e^{-2ax}/x$. Then $V/m^2\to0$ at slope $2a+1/x$. Hence a nonintegrable excess of order $1/x$ cannot generally be allowed. If only $m\le M e^{-a|x|}$ is assumed, the path argument still excludes any fixed slope deficit $2a-\epsilon$ but can fail at the endpoint. In Euclidean coordinates $x>1,y>0$ set

$$
 m=e^{-a\sqrt{x^2+y^2}},\qquad f=x+\tfrac1{16}\log x+\tfrac12(y/\sqrt{x}-1),\qquad V=e^{-2af}.
$$

On $y=\sqrt{x}$, $|\nabla f|^2=1-1/(8x)+9/(256x^2)<1$ and $V/m^2\to0$. This definable example shows why a radial exponential bound alone is insufficient for the exact implication. It carries no assertion of ultraviolet completion.

**Dynamics (C07, C08).** In flat expanding FLRW with Einstein gravity and only positive-metric scalars, let $N=\log a_{\mathrm{FLRW}}$ and $\epsilon=-d\log H/dN$. The Einstein equations give $ds/dN=\sqrt{k\epsilon}$ and $V=k(d-1-\epsilon)H^2/2$. On an accelerating interval $0\le\epsilon<1$, if $m\le M e^{-r/\sqrt{k}}$ with $r=|x|$, integration gives

$$
 \log(H/m)\ \ge\ \log(H_0/M)
 +\int_{N_0}^{N}(\sqrt{\epsilon}-\epsilon)\,dN
 -\frac{L-r}{\sqrt{k}} .
$$

In particular, bounded $L-r$ prevents $H/m\to0$, even as $\epsilon\to1$. If $\epsilon\le1-\delta$ for fixed $0<\delta<1$, $L\to\infty$ and $L-r=o(L)$, then $H/m\to\infty$. This follows from $\sqrt{\epsilon}-\epsilon\ge(1-\sqrt{1-\delta})\sqrt{\epsilon}$. Trajectories with large accumulated turning remain possible in this argument. The inequality supplies no higher-dimensional vacuum or stability test.

## 2. Sharp finite-scale bounds for a torus

**Setup (E03–E06).** Let $A$ be a basis matrix of the $n$-dimensional internal lattice, with $\det A>0$, and $S=\log\det A$. Use the Einstein-frame metric on torus sizes and shapes given on symmetric strains $A\mapsto e^{sH}A$ by

$$
 g(H,J)=\operatorname{tr}(HJ)+\operatorname{tr}H\operatorname{tr}J/k .
$$

Rotations are quotiented out. A Kaluza–Klein (KK) momentum $q\in\mathbb Z^n$ has mass $m_q=e^{-S/k}|A^{-T}q|$. Count one complete KK lattice, including its zero mode, with a Gaussian regulator. Define the cutoff $\Lambda>0$ by

$$
 \Lambda^k \sum_q e^{-\pi m_q^2/\Lambda^2}=1 .
$$

The left side increases strictly from zero to infinity. Gaussian convergence on compact sets justifies smooth differentiation and the implicit function theorem. Denote $Z=-\nabla\log\Lambda$ and $\zeta_q=-\nabla\log m_q$ for $q\ne0$. Put

$$
 b(\rho)=-\rho\frac{d}{d\rho}\log\sum_{j\in\mathbb Z}e^{-\pi\rho^2j^2}.
$$

**Theorem.** For every torus, every nonzero momentum, and $\rho=m_q/\Lambda$,

$$
 |Z|^2\le \frac{n}{k(k+n)},\qquad
 0\le\frac1k-\langle\zeta_q,Z\rangle
 \le \frac{1-b(\rho)}{k+b(\rho)} .
$$

The last bound is attained for a primitive momentum on a circle. Its numerator is asymptotic to $4\pi\rho^{-2}e^{-\pi/\rho^2}$ as $\rho\to0$. In particular, the tower–species relation holds uniformly whenever $m_q/\Lambda\to0$, even for changing labels. For fixed $n$ this includes every limit in which the shortest nonzero mass goes to zero, using any minimizing label. One takes the gradient of the branch, since the minimum may be nonsmooth at a tie.

**Proof.** Let $D=e^{-S/k}A^{-T}\mathbb Z^n/\Lambda$. For any Euclidean lattice $D$ use Gaussian probability proportional to $e^{-\pi |v|^2}$ and write

$$
 B_D=2\pi\mathbb E_D[vv^T],\qquad B=B_D,\qquad T=\operatorname{tr}B.
$$

Poisson summation gives $\Theta(D)=\Theta(D^*)/\operatorname{covol}(D)$ where $\Theta$ is Gaussian mass and $D^*$ is the Euclidean dual. Differentiating under $D\mapsto e^{sH}D$ yields $B+B_{D^*}=I$, hence $0\le B\le I$. Identifying gradients with symmetric matrices using $g$ and writing $u=A^{-T}q/|A^{-T}q|$, differentiation gives

$$
 (k+T)\,d\log\Lambda[H]=-\operatorname{tr}(BH)-T\operatorname{tr}(H)/k,\qquad
 Z=\frac{B}{k+T},\qquad \zeta_q=uu^T .
$$

Consequently

$$
 |Z|^2=\frac{\operatorname{tr}(B^2)+T^2/k}{(k+T)^2}
 \le\frac{T}{k(k+T)}\le\frac{n}{k(k+n)},\qquad
 \frac1k-\langle\zeta_q,Z\rangle=\frac{1-u^TBu}{k+T}.
$$

The next moment comparison follows from [Regev and Stephens-Davidowitz, Corollary 3.2 and Proposition 4.3](https://arxiv.org/pdf/1502.04796#page=5). For clarity we give the one-dimensional product argument used here. To control the deficit, partition $D$ into cosets of $\mathbb Z\rho u$, allowing nonprimitive $q$. On one coset, the longitudinal Gaussian second moment multiplied by $2\pi$ equals $-\rho\partial_\rho\log F_\rho(s)$, holding the offset fraction $s$ fixed, where $F_\rho(s)=\sum_j e^{-\pi\rho^2(j+s)^2}$. One-dimensional Poisson summation and Jacobi's triple product give

$$
 \frac{F_\rho(s)}{F_\rho(0)}
 =\prod_{\ell\ge1}
 \left[1-\sin^2(\pi s)\operatorname{sech}^2\!\left(\frac{\pi(2\ell-1)}{2\rho^2}\right)\right].
$$

Each positive factor is nonincreasing in $\rho$. Thus the moment is at least $b(\rho)$ on every coset. Averaging gives $T\ge u^TBu\ge b(\rho)$, proving the claimed bound. In one dimension at a primitive label both inequalities are equalities. Poisson summation gives $1-b(\rho)=b(1/\rho)$, proving the stated asymptotic. Finally, if the shortest mass $m_*$ goes to zero but $m_*/\Lambda\ge\epsilon>0$ along a subsequence, the $\epsilon$-separated lattice $D$ has bounded Gaussian mass by disjoint ball packing. The cutoff equation would then bound $\Lambda$ away from zero, a contradiction.

**Further consequences.** Since $|\zeta_q|^2=1+1/k$, the limiting lower bound $\liminf |Z|\ge 1/\sqrt{k(k+1)}$ follows by Cauchy–Schwarz whenever $m_*\to0$. This bounds a norm. A directional derivative requires additional control. The upper bound is sharp as all radii increase together, when the dual nonzero modes in $D^*$ decouple, as also follows from the chamber estimate below. Positive finite-measure mixtures of Gaussian regulators $e^{-\pi s |v|^2}$ with $s$ in a fixed compact subset of $(0,\infty)$ obey the same upper bound and the deficit estimate with $b(\rho)$ replaced by $\inf_s b(\sqrt{s}\rho)$. Indeed $B$ is then the average of $B_{\sqrt{s}D}$ with weights proportional to the corresponding Gaussian masses times the mixing measure. No assertion about regulator independence of physical loop matching follows.

**Comparison with a hard species count.** Write $N(R)=\#(D\cap\overline B_R)$, including zero. Then $e^{-\pi}N(1)\le\Theta(D)\le C_n N(1)$. To see the upper estimate, cover $\overline B_R$ by at most $(1+4R)^n$ balls of radius $1/2$ using a maximal separated set. Each contains at most $N(1)$ points by taking differences against one of them. Sum over unit annuli with Gaussian weights. Applying this comparison at every trial cutoff and using monotonicity shows that the first hard threshold $\lambda$ for which $\lambda^k\#\{q:m_q\le\lambda\}\ge1$ is comparable to $\Lambda$ up to constants depending only on $n,k$. Comparability of scale values alone does not transfer a derivative estimate.

## 3. An expanding torus chamber covering all relative rates

Consider $A=\operatorname{diag}(e^{x_i})U$ with $0\le x_1\le\cdots\le x_n$, $U$ bounded upper unitriangular. Write $S=\sum x_i$, $r^2=\sum x_i^2+S^2/k$. The strain of a path is the symmetric part of $A'A^{-1}$. Its diagonal is $x'$ and the off-diagonal contribution has norm at most $C|U'|$ because the factors $e^{x_i-x_j}$ for $i<j$ are at most one and $U^{-1}$ stays bounded. Thus the metric assumption of Section 1 holds with $z=U$ and the indicated constant norm on the $x$ coordinates.

The shortest mass is exactly $e^{-h}$, with $h=x_n+S/k$. Indeed $q=e_n$ gives equality, while the first nonzero coordinate of $U^{-T}q$ for any integral nonzero $q$ is a nonzero integer. Since $r^2\le S h$ and $h\ge(1/n+1/k)S$,

$$
 h\ge\sqrt{1/k+1/n}\ r .
$$

This yields D03, D04, D07 and D16 in the indicated scope of straight radial geodesics with fixed $U$ and a fixed marking, and a pointwise estimate for arbitrary paths in the chamber. In particular the argument of Section 1 applies here without a conjectural tower bound. A definable positive potential with $\|\nabla\log V\|\le2\sqrt{1/k+1/n}$ cannot have $V/m_*^2\to0$ in this chamber. The result concerns a fixed potential and controlled metric. Infinite changes of flux data or a running field outside the chamber require further analysis.

For E05 put $Y=e^{S/k}\Lambda$. Poisson summation rewrites the cutoff equation as

$$
 1=Y^{k+n}\Theta(YA\mathbb Z^n).
$$

Hence $Y\le1$. The smallest singular value of $A$ is bounded below by a uniform $c>0$ because $U^{-1}$ is bounded. Thus $\Theta(YA\mathbb Z^n)\le\Theta(cY\mathbb Z^n)\le C Y^{-n}$ by Poisson summation for $0<Y\le1$. This proves $Y\asymp1$. Therefore $-\log\Lambda=S/k+O(1)$ and the exponential rate divided by $r$ lies, up to $O(1/r)$, in

$$
 \left[\frac1{\sqrt{k(k+1)}},\ \sqrt{\frac{n}{k(k+n)}}\right].
$$

The endpoints occur when one radius grows and when all radii grow equally. This comparison uses $S^2/n\le\sum x_i^2\le S^2$.

**Laplacian check (D14).** On the full torus metric above, with $\Delta=\operatorname{div}\nabla$, each labeled momentum satisfies $\Delta m_q=(n+1/k)m_q$. Along a strain geodesic rotate the unit momentum to $e_1$. Twice differentiating $\log m_q$ gives $2\sum_{j>1}H_{1j}^2$. The trace over an orthonormal strain basis is $n-1$, as each normalized off-diagonal basis element has entries $1/\sqrt2$. Add $|\nabla\log m_q|^2=1+1/k$. This computation concerns individual smooth branches on the marked space. It does not justify applying a classical Laplacian to their minimum across a tie. The $d=9,n=2$ value $15/7$ already appears via (3.16)–(3.17) in Aoufia et al. For running decompactifications, Ying reports failures for warped neutral spin-two masses and level spacings. Whether those examples fall under a particular restricted lightest-tower formulation requires checking its hypotheses.

## Literature and scope

The physical proposals and the leading torus exponents have substantial prior literature. The arguments above address the exact critical-slope implication in a tame chamber and the quantitative finite-scale error for a particular counting convention. No priority claim is made.

- [Lanza et al., Tameness, Strings, and the Distance Conjecture](https://arxiv.org/abs/2206.00697) and [Baines et al., The Boundary of Symmetric Moduli Spaces and the Swampland Distance Conjecture](https://arxiv.org/abs/2508.18401).
- [Álvarez-García et al., Scale-separated quasi-dS and the Swampland](https://arxiv.org/abs/2611.10116), [No Asymptotic Acceleration without Higher-Dimensional de Sitter Vacua](https://arxiv.org/abs/2306.17213), and [Cosmic Acceleration and Turns in the Swampland](https://arxiv.org/abs/2306.17217).
- [van de Heisteeg, Vafa and Wiesner on the species gradient](https://arxiv.org/abs/2303.13580), [Calderón-Infante et al. on the species distance bounds](https://arxiv.org/abs/2306.16450), [Castellano, Ruiz and Valenzuela on the tower–species pattern](https://arxiv.org/abs/2311.01501), [Etheredge et al. on the taxonomy](https://arxiv.org/abs/2405.20332), and [Michinobu on scheme dependence](https://arxiv.org/abs/2607.04602).
- [Aoufia et al., Moduli-Space Laplacians, Asymptotic Geometry, and the Emergent String Conjecture](https://arxiv.org/abs/2607.20603) and [Ying, Moduli-space Laplacians of warped Kaluza-Klein towers](https://arxiv.org/abs/2612.20445).
- [Jacobi product, NIST DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9). For o-minimal selection and monotonicity see L. van den Dries, *Tame Topology and o-minimal Structures*, Cambridge University Press (1998).

The [audit](referee-towers.md) gives a quantitative version involving the excess of the envelope over the radial lower bound, sharpness at each fixed dimension, and a counterexample to passing derivative control to the hard count.

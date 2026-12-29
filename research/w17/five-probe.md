# A probe for the missing order-five boundary label

**29 December 2026.** A simple two-torus in the parent four-torus detects the proposed sheet charge in the [five-primary link model](rr-link.md). Under transport it changes by **five copies** of the same sum of two integral brane charges. A Clifford transform gives a detector in the other parity. In an open index model the corresponding invariant is spectral flow modulo five. We give a continuity test using only bands away from zero, including when states of zero energy are present at both ends.

The algebraic calculation is independent of constructing an interpolating probe in string theory. For use with [limits of boundary data](sewing.md) the probe must also have an appropriate signed observable. We give sufficient conditions and a control where the unsigned traces agree but the two invariants differ.

## 1. Two explicit detectors

Use $L^0,L^1,S,J,w,x,t,k,p,b$ of [the link calculation, §2](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). In particular $b$ is the indicated degree-one form representing the sheet, $p$ is the degree-two form and $c(x)p=-b$. Put
$$
 (u,z)=\int_{T^4}\operatorname{rev}(u)\wedge z,\qquad
 D=1-S,\qquad Q^i=L^i/DL^i .
$$
The form reversal multiplies degree $a$ by $(-1)^{a(a-1)/2}$. The pairing is integral, unimodular on each parity and preserved by $S$. For a probe $u\in L^i$ with $Du=0\bmod 5$ the functional
$$
                        [z]\longmapsto (u,z)\bmod5                 \tag{1}
$$
is well defined on $Q^i$, since $(u,Dv)=((1-S^{-1})u,v)$. The two groups $Q^i$ each have order 25. We need only the order-five image of the restriction $r_j$ from the corresponding island group to $Q^{j-1}$.

Write $e_i=dy^i$, $e_{ij}=e_i\wedge e_j$ and $\omega=e_{1234}$. Take
$$
 u=(e_1+3e_2+2e_4)\wedge(-2e_2+e_3-e_4),\qquad
 F=e_{23}-e_{14}+e_{24},\qquad U=c(J e_1).
$$
In $J e_1$ use the first simple-coordinate column. The two defining rows of $u$ have a unit minor on columns 1 and 3. Thus $u$ is Poincaré dual to a connected flat two-torus. Directly,
$$
 \begin{aligned}
 u^2&=0,\qquad F^2/2=-\omega,\qquad u\wedge F=-5\omega,\\
 Su&=u+5(e^{-F}+\omega),\qquad SU=US,\qquad U^2=-1.                 \tag{2}
 \end{aligned}
$$
Here the squares of forms denote wedge products. The two summands in parentheses are the Chern characters of a line bundle and a point. Apply $U$ to (2) for the odd probe. The [integral check](checks/five_probe.py) gives

| Island representative | Probe | Pairing on $c(w)$ times the seed | Pairing on the simpler restriction | Residue |
|---|---|---:|---:|---:|
| $\operatorname{Ind} b$ | $u$ | $24$ | $(u,c(x)k)=-6$ | $-1$ |
| $\operatorname{Ind} p$ | $Uu$ | $36$ | $(Uu,k)=-4$ | $1$ |

We use the sign of the restriction in [equation (4) of the link test](rr-link.md#3-regular-transfer-and-the-assumptions-behind-it). Its opposite reverses the readings. Under the hypotheses there the first line detects the full five-primary sheet group and the second detects the five-primary group containing the theta characteristic. In particular no full reconstruction of the two-dimensional coinvariants is needed.

There is also a bundle description of the right side of (2). Project the torus by the two integral rows defining $u$. Pull back a rank-five bundle of degree one on the resulting two-torus and tensor with the line of first Chern class $-F$. The character is
$$
                    (5+u)e^{-F}=5+u-5F=Su.
$$
For the first bundle one can take the direct sum of a degree-one line and four trivial lines. The last equality in (2) involving $Su$ is integral in torus K-theory since the integral exterior basis consists of products of circle generators and there is no torsion. Neither equality of characters nor a stable bundle identification specifies a path of conformal branes.

## 2. Why a count modulo five would measure (1)

Here are the hypotheses of a family index implementation. They isolate the additional content beyond the matrix computation. Geometric models of indices with finite coefficients are discussed by [Deeley](https://arxiv.org/abs/1101.0703v2). For flat RR fields and torsion see [Moore and Witten](https://arxiv.org/abs/hep-th/9912279v1). These references do not give a realization for the nongeometric monodromy here.

* Use a two-periodic parent charge space with monodromy inducing $S$, in which the restricted boundary $X$ is a path $X(s)$ with its ends identified by that monodromy. Its charge in each individual fiber vanishes. Trivialize the endpoints compatibly up to homotopy, obtaining a based loop, of class $z\in L^{j-1}$ defined modulo $DL^{j-1}$. This is the mapping-torus description of $r_j X$. Indeed a change of the endpoint trivialization by a loop $v$ contributes the difference between $v$ and its translate $Sv$. The affine shift must be retained in computing the original family, as in the link calculation.
* Take a probe path from a representative of $u$ to its translate together with five copies of the negative of the correction in (2), using the odd transform if required. This is consistent in the charge group. Require an additive open family of self-adjoint Fredholm operators with compact resolvent, continuous in the gap topology for this pairing and its homotopies. In particular allow stabilization, use opposite spectral orientation for a subtraction and identify simultaneous monodromy on the two arguments by unitaries. Require trivial pairing with the empty boundary. The endpoint multisets of signed eigenvalues then agree **modulo five in multiplicity**, after any common stabilization. We use the same endpoint property through the based-loop homotopy.
* For a based loop of class $z$ paired against the fixed parent probe $u$, normalize the ordinary integer spectral flow to the parent index $(u,z)$. We assume homotopy compatibility with moving the loop along the parameter interval and deforming the probe path with its endpoints fixed.

Then the open spectral flow reduces to (1) modulo five. To prove this, first deform $X$ to the based-loop representative. In a homotopy the difference of flows is the signed sum of the two endpoint flows, divisible by five. The proof with zero endpoints is given below. Compress the loop into a short interval at the beginning, leaving the empty boundary afterwards, and reparametrize the probe to stay at $u$ until the loop is over. Only the fixed-probe integer index remains. The ambiguity of the chosen based loop disappears by (1). This also shows why specifying only the charge of the probe in one fiber, without the endpoint relation on the operators, would be insufficient.

## 3. A continuity test requiring no uniform gap at zero

For a path $D_s$ let $\nu_s$ count signed eigenvalues on the real line with their ordinary nonnegative multiplicities. In this paragraph $D_s$ is an operator, distinct from the matrix $D$ in §1. Use the convention that an eigenvalue moving from negative to positive contributes one. For the projection formula and homotopy property see [Booss–Bavnbek, Lesch and Phillips, Definitions 2.2 and 2.12 and Proposition 2.16](https://arxiv.org/pdf/math/0108014v3).

Choose a partition $0=s_0<\cdots<s_n=1$ and positive numbers $a_i$ off the spectrum throughout the respective intervals $[s_{i-1},s_i]$. For a continuous compact-resolvent path these choices exist locally by continuity of spectral windows away from their endpoints and then by compactness. We can take both $\pm a_i$ off the spectrum. Write $N_s(a)=\nu_s([0,a))$. The spectral flow is
$$
              \sum_{i=1}^n [N_{s_i}(a_i)-N_{s_{i-1}}(a_i)] .      \tag{3}
$$
Independence of choices follows by refinement and constancy of the count between two admissible positive cuts. For a homotopy, cover its parameter square by sufficiently small rectangles with such cuts. The sums around each rectangle vanish, so the two endpoint paths account for the difference. Their counts agree modulo five at each parameter value under the endpoint condition, giving the assertion in §2.

Choose one additional positive threshold $a_*$ off both endpoint spectra. Put $a_0=a_{n+1}=a_*$. Regrouping (3) gives, modulo five,
$$
                    \sum_{i=0}^n [N_{s_i}(a_i)-N_{s_i}(a_{i+1})]. \tag{4}
$$
The omitted endpoint difference at $a_*$ is a multiple of five. Every summand in (4) uses only a band strictly away from zero. In particular it involves no choice about the fate of an endpoint zero mode.

**Heat trace criterion.** Suppose a sequence of such paths has
$$
 Z_n(s,\beta)=\operatorname{Tr} e^{-\beta D_{n,s}^2},\qquad
 Y_n(s,\beta)=\operatorname{Tr} D_{n,s} e^{-\beta D_{n,s}^2}
$$
finite and continuous in $s$, converging uniformly in $s$ for every fixed $\beta>0$. Then the residues (4) are eventually constant. They agree with the corresponding count on the limiting spectral measures. This conclusion does not require eigenvectors to converge.

To see this, the uniform bound on $Z_n(s,\beta)$ bounds the number of eigenvalues in every bounded interval. From any $n_l\to\infty$, $s_l\to s$ pass to a subsequence with locally weak convergence of the point measures. The limit is locally finite with nonnegative integer multiplicities, since on a larger compact interval one has a bounded finite list of points. Gaussian tails in both trace tests are uniformly small by the bound at $\beta/2$. The limiting measures are unique. The first transform determines the pushforward by $\lambda\mapsto\lambda^2$. The second determines the pushforward after multiplication by $\lambda$. For example, weight the two pushforwards by $e^{-u}$ for $u=\lambda^2$ and push forward again by $e^{-u}$ to $[0,1]$. The traces at positive integer $\beta$ give all polynomial moments of the finite measures, determining them by density. For $u>0$ the resulting sum and weighted difference separate both signs, and the first transform counts zero. Thus the limit depends continuously on $s$ and the convergence against each continuous compactly supported test is uniform in $s$ by the same subsequence argument.

The endpoint congruence passes to the limiting measures by counting in intervals with regular endpoints. For each fixed $s$ choose small empty neighborhoods of two regular cuts $\pm a$. Continuity keeps smaller neighborhoods empty on a parameter neighborhood, by integrality and a bump test. The same cuts work on a finite partition for all sufficiently late paths. Every band in (4) then has its limiting integer count eventually. This proves the criterion, even if exact eigenvalues were to approach zero nonuniformly in $s$.

**Control.** On a circle take the two diagonal families with eigenvalues $j+s$ and $j-s$ for $j\in\mathbb Z$. Each endpoint is unitarily equivalent to its start. The unsigned heat traces are identical at every parameter by reversing the mode number, whereas (3) gives $+1$ and $-1$. Adding five copies of a level moving from $-1/2$ to $1/2$ changes the integer flow by five. The [finite checks](checks/five_probe.py) verify (3)–(4) in windows large enough for these examples. Multiplicity modulo five is needed only at the two ends.

## 4. What remains to connect to a physical sheet

A positive annulus measuring only $D_s^2$ cannot provide the second heat trace, as the control shows. If the relevant Ramond operator has a grading anticommuting with it, the signed trace on the full graded space vanishes. An appropriate odd index pairing must specify the actual module being measured. The [sewing estimates](sewing.md) would give continuity for traces represented by bounded positive-collar insertions with uniform control over a compact probe path. They have not supplied such a path, especially if it uses off-shell condensates, or shown that this index maps to a dynamical magnetic end in the vacuum. These are separate limitations of the application.

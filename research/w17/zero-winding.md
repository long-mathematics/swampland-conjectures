# A screened braid with zero winding after five turns

**29 December 2026.** The [total flux test](total-clutch.md) specifies a **simultaneous** system of meridians in boundary order. Here we keep a single frame, the local powers, the nonzero induced label at rank one and the corresponding total NS flux. We change how the basing paths meet. We get zero exterior reading at **every** rank, even in a family over a free parameter three-sphere with no fivefold coincidence.

This is a counterexample to replacing the simultaneous assumption by individually based meridians in this affine model. We have no physical realization of either choice of paths as a microscopic junction rule.

## 1. Two bases and one boundary word

Use the [cyclic braid conventions](braided-orbits.md#1-a-closed-configuration-without-a-raw-interchange). Write $x_0,\ldots,x_4$ for geometric meridians with boundary word $p=x_0x_1x_2x_3x_4$. A geometric system uses nonintersecting cuts from a boundary basepoint, in the indicated order. Introduce a free basis $y_i$ by
$$
                x_i=u_i^{-1}y_i u_i,\qquad
                u_i=\prod_{j=\max(0,i-2)}^{i-1}y_j                 \tag{1}
$$
in increasing order. This change is triangular, so it can also be solved for the $y_i$ successively. Each $y_i$ is a positively oriented meridian with a chosen access path. Their product in order is **not** $p$, even in the free quotient of nilpotency class two, in which commutators are central. With $[a,b]=aba^{-1}b^{-1}$, in this quotient
$$
                 p=\left(\prod_i y_i\right)
                           \prod_{1\le i-j\le2}[y_i,y_j].            \tag{2}
$$
The last product uses ordinary indices from zero through four, without wrapping.

Use the braid $\beta_0$ acting by $x_i\mapsto x_{i+1}$ for $i<4$ and $x_4\mapsto p^{-1}x_0p$. Let $A_{ij}$ be a positive full twist of the pair, conjugated from an adjacent pair by moving the labels along arcs. Put
$$
                 \beta_* = A_{01}^{-1} A_{02}^{-1}\beta_0 ,
$$
with composition of automorphisms, rightmost first. Its fifth power has zero winding of **every** pair. Indeed $\beta_0^5$ gives one on every pair. The two negative twists and their translates subtract one on each of the two orbits of pairs.

In the class-two quotient $\beta_*$ sends $y_i$ to $y_{i+1}$ cyclically. Here are details. In that quotient an inverse full twist at $0,j$ multiplies $x_0$ by $[x_0,x_j]^{-1}$ and $x_j$ by $[x_j,x_0]^{-1}$. Thus for $i=0,1$ the image of $x_i$ is $x_{i+1}[x_{i+1},x_0]^{-1}$, while $x_2,x_3$ simply advance. At $x_4$ the two negative twists remove the terms from $1,2$ in the conjugation by the boundary word, leaving $x_0[x_0,x_3][x_0,x_4]$. These are exactly the results of cyclically advancing the $y$ labels in (1). The [script](checks/zero_winding.py) also checks this directly by Artin substitution and collection in the free class-two group.

## 2. The exterior reading and the total flux

Set $H=(z,u;T_h)$ with integral odd $h$ and arbitrary translation. Assign the values
$$
               Y_i=g^i H g^{-i}\quad\text{to the }y_i .
$$
The meridian group has class at most two since each commutator is a pure RR translation. Thus the class-two action just verified supplies a representation of the mapping torus with boundary longitude $g$. Write $N=\sum_i R^i$ and $S=S_+$ on even forms in the following calculation. Set $Z_\pm=(1-S_\pm)^{-1}$ and identify central translations with their RR vectors. Then
$$
 C_{ij}=[Y_i,Y_j]=c(R^j z)S_-^i h-c(R^i z)S_-^j h,\qquad C_k=C_{0k}.
$$
Use real lifts in this formula. We have $C_{i,i+k}=S^i C_k$, with indices here cyclic. The correction in (2) is
$$
\begin{aligned}
   -\sum_{k=1}^2\sum_{a=0}^{4-k} S^a C_k
    &=\sum_{k=1}^2\sum_{a=1}^k S^{-a} C_k\\
    &=-Z_+\sum_{k=1}^2(1-S^{-k})C_k\\
    &=-Z_+\sum_{j=1}^4 C_{0j}
     =-c(Nz)Z_-h .
\end{aligned}
$$
The first equality uses $\sum_{a=0}^4 S^a=0$, the third uses $C_{5-k}=-S^{-k}C_k$, and the last uses the vanishing orbit sum of $h$. Adding to the [ordered product of the $Y_i$](total-clutch.md#2-the-relative-class-of-the-two-disks) gives the actual boundary reading
$$
                      \boxed{P=\iota(Nz)+(0,c(w)Z_-h).}             \tag{3}
$$
In particular it is fixed by $g$ for every $z$.

Take $h=b$ and $z=-Jm/5$ with zero RR displacement. Replace $H$ by $H^r$ in the **same** basis $y_i$ at each rank $r$. The translation in the NS directions and the shear both scale by $r$. Equation (3) gives
$$
                    P_r=\iota(-rJm)+r[m]=0 .
$$
The real NS periods are unchanged by conjugating access paths, so the [extended northern bundle](total-clutch.md#1-real-periods-around-the-strands) has flux $-rJm$. Choose zero southern flux. The oriented total flux is therefore $rm$ in the convention of the total flux test. In particular the rank-one result has both the proposed induced label and the proposed nonordinary total flux. The screening is through the allowed NS flux in the filled disk. No small-energy or size bound has been imposed.

Two checks matter here.

* The same shear and NS displacement in the **geometric** cyclic tuple give a different boundary value already at rank one, with coordinates $-Dm=(2,4)^t$ modulo five. Changing the RR translation does not affect this. No ordinary change of the geometric cuts by a braid can supply the desired cyclic tuple, since braids fix $p$.
* In this construction one repeats the $y$ values by ordinary powers. Taking powers of the geometric $x$ values gives a different prescription. Indeed the commutator correction in (1) scales as $r^2$ when powering the $y$ values, and as $r$ when powering the whole $x_i$ value. For the displayed example powering the $x_i$ values gives a nontrivial boundary product at rank two.

## 3. An extension without a fivefold collision

Here is an explicit family for which (3) applies over the free sphere $S^3\subset\mathbb C^2$, with generator $s\mapsto\zeta s$, $\zeta=\exp(2\pi i/5)$. Start with the real positions
$$
           a_i=\tfrac14\operatorname{Re}(\zeta^i s_1+\zeta^{2i}s_2^2)
$$
of the [line construction](chamber-braids.md#2-an-explicit-family-which-screens). Their directions give the sphere of real sum-zero five-tuples. For each pair set
$$
    F_{ij}=\prod_{\{l,h\}\ne\{i,j\}}(a_l-a_h)^2,\qquad
    \epsilon_{ij}=\begin{cases}1&j-i=1,2\bmod5,\\ -1&j-i=3,4\bmod5.\end{cases}
$$
The product uses the other nine unordered pairs. For any sufficiently small fixed $\tau>0$ put
$$
                   p_i=a_i+i_{\mathbb C}\tau\sum_{j\ne i}\epsilon_{ij}F_{ij}
$$
with $i_{\mathbb C}=\sqrt{-1}$. The points stay in the disk and $p_i(\zeta s)=p_{i+1}(s)$.

At a single real tie the tied labels separate vertically with sign $\epsilon_{ij}$, since only $F_{ij}$ is nonzero. At two or more real ties all imaginary parts vanish. The irregular locus is therefore exactly the multiple-tie locus. It has no fivefold point since the real positions never all agree.

In the real direction sphere the multiple ties form a finite graph of great circles, since two distinct equalities give independent linear equations. The map to directions is two-to-one off $s_2=0$, with the local branching of the complex square there. This follows from the explicit inverse up to square root in the line construction. The branch circle has only finitely many ties, since at $s_2=0$ even one tie specifies a real line in the first complex coefficient. The inverse image graph thus has smooth open edges and finitely many vertices. The regular set $U$ is connected.

On $U$ every difference $p_i-p_j$ avoids one imaginary ray, the one of opposite sign to $\epsilon_{ij}$. It therefore has a continuous argument. In particular all pure loops upstairs have winding **zero over the integers** for all pairs.

### Transport over the regular set

Take a path in $U$ to the translate of its starting point. With the boundary orientation implementing $g$, the corresponding braid $\beta$ projects to the same five-cycle as $\beta_0$, and $\beta^5$ has zero pair winding. Any such braid is conjugate to $\beta_*$ by a pure braid **modulo pure braids with zero pair winding**. In fact write $\beta=\alpha\beta_0$ with $\alpha$ pure. The winding vector of $\alpha$ has sum $-1$ on each of the two cyclic orbits of pairs, by the fifth-power calculation. The same is true for the pure factor of $\beta_*$. The difference of the two vectors equals $(1-\sigma)l$ for some integral vector $l$, where $\sigma$ cycles the labels, by successive summation on each orbit. Realize $l$ by a product of full twists. Conjugation by that pure braid gives the assertion.

Pure braids with zero winding act trivially on the class-two quotient, since full pair twists generate the pure braid group and act by the commuting central corrections of §1. Thus choose the geometric cuts at the initial fiber by this pure conjugation so the action is that of $\beta_*$ in class two. Every loop in $U/C_5$ differs from a power of the chosen loop by a loop lifting closed upstairs, whose action is trivial there. Give the parameter loops at the disk basepoint the corresponding powers of $g$. The punctured-disk bundle has this basepoint section, so its fundamental group is a semidirect product of the fiber group with the parameter group. The relations verified above give the flat transport over the regular set for every rank.

### Filling the singular parameter fibers

Within the complement of the moving points, the part over an open edge of the irregular graph has codimension two. The part over a vertex has codimension three. Adding these fibers back quotients the fundamental group by the normal closure of meridians about the open-edge pieces. Indeed loops can be perturbed off the pieces, and compact filling disks can be perturbed off the vertices and transverse to the open-edge pieces. The same argument works downstairs by the free action.

Each such meridian can be moved to the disk boundary. At a point of the edge take a path in the disk avoiding the finite set of positions there and going to the basepoint. By compactness the path also avoids the positions over a sufficiently small neighborhood. At the boundary the meridian is a small parameter loop lifting closed upstairs, with identity holonomy. Thus the transport descends through all the added fibers.

For the NS extension at rank $r$ one can also use the closed angular form of [the total flux argument](total-clutch.md#1-real-periods-around-the-strands) for **all** parameters. The weights here are all $-rJm/5$, so the sum is invariant and defined off the graphs even where points agree. The bundle extends with the same NS frame. A smooth invariant cutoff near the graphs leaves the boundary connection unchanged. The boundary product is the identity, allowing the trivial return connection with the original cyclic longitude.

This family meets the positional hypotheses of the [missing-label theorem](missing-label.md). It evades that theorem exactly at the initial simultaneous tuple. On the quotient circuit the fifth power has zero winding here, whereas the specified geometric tuple in that theorem would force full-twist winding modulo five in the screened case. The example leaves open the physical admissibility of a core carrying the required flux and the relation of this basing to the physical RR transfer.

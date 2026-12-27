# W17 · First contact and transfer of a complete sheet

26 December 2026 · [Seven-plane test](W17-DEFECT.md) · [Area theorem](W17-AREA.md) · [Graph calculation and conventions](W17-TRANSPORT.md)

**Result.** In a volume-plus-exchange model the leading barrier for the *loss of a wrapped sheet* is the rigid diagonal barrier, even allowing thin spikes, holes, reconnection, boundaries anywhere on wall one and boundaries along the fixed lines. The model puts no thickness bound on paths. Contact itself still has zero infimum barrier. The distinction matters since a point of contact can carry very little projected area.

**Follow-up.** A [backreacted product family](W17-CONVERSION.md) recovers the leading rigid barrier and joins to an outgoing gauge trajectory through common limiting energies. The [flux variation](W17-FLUX-RELAXATION.md) lowers its incoming energy at fixed positions. A lower bound for all relaxed competitors and the cost of the singular transition still require separate inputs.

## Setting

Normalize the internal lengths to fixed shape. Let $X=(T_1\times T_2)/G$ as in the area note, and take surfaces in $X\times[0,H]$. Write $Z=T_1/G$, $Q=T_2/G$, $Y=Z\times[0,H]$, and $B=\operatorname{area}Q$. Use the product quotient metric and let $\Omega$ be the oriented area form pulled back from $Q$ on its regular part. Let $p$ project to $Y$.

Use finite integral oriented piecewise regular surfaces $S$ with multiplicity, of area $M$. Allow boundaries on $s=H$ and on the nine fixed lines $\{(i,j)\}\times[0,H]$ only. In particular generic points at wall two cannot absorb open boundaries in this theorem. Use ordinary coarea, Stokes and integer chain projection, with finite arcs and loops on almost every cut (piecewise analytic chains suffice). Integrals below have zero contribution on pieces projecting to marked points of $Q$. Define the signed measure on $Y$ and tilt by
$$
 \mu_S(\phi)=\int_S(\phi\circ p)\Omega,\qquad E=M-\int_S|\Omega|.
$$
Only its restriction to $Y^\circ=Z\times[0,H)$ is used. A path is continuous when tested against continuous functions supported away from $H$. Discarding any part already on wall one is allowed. The initial fibre pair has measure $B(\delta_{(+,0)}-\delta_{(-,0)})$. A discharge of one sheet must at least lose its signed mass near its original column, away from wall one. We formulate this via cutoffs below. The statement does not detect a change of an internal quantum label on a surface left in place.

### Short cuts

For a 1-Lipschitz function on $Y$, cut the surface by its levels. In a band of width $w$ of area $m$ there is a regular cut of total length
$$
 l\le \min(m,\sqrt{2mE})/w.
$$
The tangential gradient has norm at most $\sqrt{1-J^2}$ where $J$ is the absolute horizontal area density. Indeed the projection to the second torus of a unit vector of maximal slope has norm at most the square root of one minus squared slope. Apply coarea and Cauchy–Schwarz.

Whenever the region inside the cut misses wall one, project its boundary to $Q$. Any original boundary on the fixed lines projects to points. An arc of sufficiently small length with endpoints among the three marked points closes after projection, since distinct marked points have positive separation. Thus if $l<l_0$ one can cap the projected cut with total area at most $C_0 l^2$, where $l_0,C_0$ depend only on the flat compact cone surface. To see this, take a finite cover by bi-Lipschitz disk charts including cones (multiply the angle by three), shrink to interior subdisks, and cone the small loops in a chart. Sum the squared lengths. The resulting closed chain has integral degree. Consequently the signed area in this region is within $C_0l^2$ of $B\mathbb Z$. For regions over a simply connected regular disk in $Z$ the fibration trivializes with second factor $T_2$, there are no fixed-line ends, and the same assertion holds with $3B\mathbb Z$ by projecting to $T_2$ itself. Enlarge $C_0$ and decrease $l_0$ if needed.

## Local lower bound without a conserved absolute class

Choose continuous cutoffs $0\le f_\pm\le1$ supported in disjoint neighbourhoods of their columns, missing the other marked columns and wall one, equal to one at the initial sheets. Write $F_\pm=\pm\mu_S(f_\pm)$. The neighbourhoods may extend arbitrarily close to wall one while remaining a fixed positive distance away. Choose $w>0$ so that the closed $w$-enlargements of the supports are disjoint and still miss the forbidden sets.

**Lemma.** For all sufficiently small $\epsilon>0$,
$$
 F_\pm\ge B-\epsilon,\qquad M\le 2B+\epsilon
 \quad\Longrightarrow\quad M\ge2B+E/2.
$$

**Proof.** The defect $M-F_+-F_-$ is nonnegative and at most $3\epsilon$. It bounds the area in the outer collars. Cut both supports at a common distance in $(0,w)$ using distance to their union. The total length satisfies $l\le3\epsilon/w$ and $l^2\le6\epsilon E/w^2$. The signed integral, with reference sign, inside each enlarged support differs from its $F_\pm$ by at most $3\epsilon$, since $1-f_\pm$ times the absolute horizontal density there is dominated by the defect density. Each $F_\pm$ is at most $B+2\epsilon$ by the lower bound on the other. Both capped degrees are therefore one with the reference signs for small $\epsilon$. This gives
$$
 2B\le M-E+C_0 l^2.
$$
For example require $3\epsilon/w<l_0$, $5\epsilon+9C_0\epsilon^2/w^2<B/2$, and $6C_0\epsilon/w^2<1/2$. No absolute homology or graph condition entered the proof.

**Rigidity in the limit.** If $F_\pm\ge B-\epsilon$ and $M\le2B+o(1)$, some subsequence satisfies
$$
 \mu_S\longrightarrow B(\delta_{(+,u)}-\delta_{(-,v)}),\qquad 0\le u,v<H,\qquad M\to2B.
$$
The convergence holds against all continuous functions on compact $Y$, after taking the measures with zero mass on wall one.

Indeed $E\to0$ by the lemma. Take weak limits $\mu$ of the signed measures and $\nu$ of the projected positive area measures on compact $Y$, so $|\mu|\le\nu$. Fix any centre in $Y^\circ$. For balls missing wall one the limiting mass $\mu$ of a ball lies in $B\mathbb Z$ for almost every radius. To prove this, pass to a further subsequence with summable $\sqrt E$. The integral of slice lengths is at most $\sqrt{2ME}$, so lengths tend to zero almost everywhere. Use short cuts and convergence on balls with $\nu$-null boundary. The subsequence may depend on the centre because the limit was fixed first. For small balls over regular points of $Z$ the period is $3B$.

For clarity, this discreteness excludes even a signed diffuse remainder. At each centre let good radii decrease to zero to see that every atom has integer weight in units of $B$. On any compact set away from wall one and these finitely many atoms, sufficiently small balls have total variation less than $B$ uniformly, by compactness and absence of atoms there. Their signed masses vanish at almost every small radius. One can conclude locally by radial approximate identities, or as follows. In each regular Euclidean chart, integrate continuous radial bumps by layers of balls, extending by zero outside the chart. This gives zero convolution at interior points for all small scales, hence zero measure. The only possible remainder lies on the marked vertical lines and on $s=0$. In the regular part of that boundary use the same ball argument on the plane $s=0$ after removing the interior. On each marked line it reduces to intervals, and isolated leftover points would be atoms. This proves the assertion in $Y^\circ$.

No regular atom is possible since $3B>2B$. The two cutoffs each require at least one atom of the prescribed sign. They use up all available mass, with no room for cancellation, diffuse area, a third column, or wall-one mass. This also implies $\nu=|\mu|$. In particular a vanishing-area spike can reach the wall without moving either limiting height.

**Full spatial measures.** In fact the limiting area on each of these two fibres is uniform. Surround one limiting atom by a small ball in $Y^\circ$ excluding the other, and pass to a good cut with vanishing boundary length as above. After capping, its projection to $Q$ is exactly a signed fundamental cycle as a current: a top-dimensional cycle has constant signed multiplicity on the connected regular part, and the total integral determines the integer. The caps have area tending to zero. Inside the cut the original area tends to $B$ and the signed area with reference sign tends to $B$, so the difference of these measures tends to zero in total variation there. This proves uniformity on $Q$. Over the limiting marked column and height, the map to $Q$ is one-to-one. Shrinking the cut or taking weak limits in $X\times[0,H]$ proves the claim. Tilt going to zero also fixes the oriented tangent bivectors in measure off the marked points. Thus a bounded continuous exchange kernel between disjoint tubular neighbourhoods can use the full spatial measures, without first averaging over $Q$. A singular self kernel at a spike is outside this argument.

## Leading transfer barrier

Use normalized energies
$$
 \mathcal E_t=M+t\,W_t,\qquad t\downarrow0.
$$
Here $t$ is the exchange scale relative to the volume term. Let $V(u,v)=-C[g(u-v)+g(u+v)]$ with $C>0$ and the even periodic kernel of [the migration note](W17-TRANSPORT.md). The kernel $g$ is strictly decreasing on $[0,H]$. Assume:

1. $W_t$ is bounded below uniformly on the configurations considered. The initial correction tends to $V(0,0)$.
2. Along a sequence as in the rigidity assertion with limiting pair $(u,v)$, $\liminf W_t\ge V(u,v)$. This is a lower bound, including any wall or defect energy, only on nearly minimal pairs.
3. For a matching upper bound allow the rigid diagonal path to wall one with $W_t\le V(u,u)+o(1)$ uniformly along it. To count a further conversion after arrival, require that it does not raise the peak.

For instance a bounded continuous bilinear pair kernel on the full spatial measures cut off to the two separated columns satisfies the convergence requirement if it agrees with $V$ on rigid pairs and remaining terms are nonnegative or uniformly $o(1)$ near them. No assertion that the full M-theory energy has this property is implicit.

**Theorem.** For paths from the initial pair to complete loss of either signed column in $Y^\circ$ (in particular to the empty configuration), the lower limit of peak excess divided by $t$ is at least
$$
 V(H/2,H/2)-V(0,0)=C[g(0)-g(H)].
$$
Here complete loss means that all nonnegative tests supported sufficiently near that column and away from wall one have nonpositive integral with the reference sign. Use a fixed lateral neighbourhood for the initial and final configurations. With the matching upper assumption this is the asymptotically sharp infimum. The lower bound requires only assumptions 1 and 2.

**Proof.** Restrict to paths with peak excess $O(t)$, so $M\le2B+O(t)$ everywhere. Fix $0<b<H/2$ and choose the cutoffs to equal one on their respective marked lines through height $H-b$, tapering to zero by $H-b/2$. Use the lemma with $\epsilon$ small for these cutoffs. Stop at first exit, when one marker reaches $B-\epsilon$. Rigidity along exit configurations shows that the corresponding limiting height exceeds $H-b$. Both heights lie on the portions where their cutoff is at least $1-\epsilon/B$.

Make a continuous sum-of-heights test by integrating $s/B$ times a signed cutoff which is $+1,-1$ on the respective parts of the supports where $f_\pm\ge1-\epsilon/B$, and vanishes near wall one. Initially its value is zero. At exits its lower limit is at least $H-b$. Somewhere before exit its value is $H-2b$. Take a convergent subsequence there. By rigidity the limiting heights sum to $H-2b$. The lemma gives $M\ge2B$ **at each of those configurations**, so an $o(1)$ loss in mass cannot overwhelm the smaller scale $t$. Assumption 2 now gives the normalized lower bound $C[g(0)-g(H-2b)]$. Let $b$ decrease to zero after taking the lower limit. Assumption 3 gives the upper bound on the diagonal.

**Failure modes.** One may reassign cost from volume to microscopic degrees of freedom, break the sheets along bulk curves away from the allowed boundary set, absorb patches on wall two, or release order-$t$ binding energy near a defect. The theorem does not exclude such phenomena. In particular it controls removal of a geometric carrier, not a phase change on a surviving sheet. The competing self term in the earlier note violates assumption 2 after normalization. Exclusion of thin-contact escape in this model does not assume first contact itself costs energy.

AI-generated research note. Independent checks within the same session, no external review.

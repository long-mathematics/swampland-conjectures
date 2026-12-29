# E07 · Exact rank-two input and change of frame

[All-rank theorem](section-theorem.md) · [First four dimensions of the enumeration](rank3.md)

The unconstrained column uses the fixed frame rules and dimension
caps only, as in [Taxonomy, v1, §4.1](https://arxiv.org/pdf/2405.20332v1).
The two right columns impose the KK pair conditions and then all
pair conditions of the [section criterion](section-theorem.md).
These counts identify cyclic rotations and reversals.

| $d$ | Unconstrained | KK pairs | All pairs |
|---:|---:|---:|---:|
|9|1|1|1|
|8|2|2|2|
|7|2|2|2|
|6|11|4|4|
|5|25|6|5|
|4|93|9|9|
|3|397|11|11|
|Total|531|35|34|

The extra KK-only case in dimension five is the alternating word
03030303, where 0 means oscillator. Opposite oscillators have
$q=2/3$ so $4q$ fails. The geometric classification is finite
without integrality. In particular, the larger counts do not
predict new theories.

## Two exhaustive angle counts

For an admissible consecutive pair $x,y$ set $m=d-2$. Put
$(p,q)=(xy,m(m+x+y))$ for two KK marks, and $(p,q)=(x+y,m)$
for a mixed pair. Here $q$ is only a radicand. The angle $\theta$
is the argument of $\sqrt p+i\sqrt q$. Write $pq=k s^2$ with $k$
squarefree. The factor
$$
z=\exp(2i\theta)=\frac{p-q+2s\sqrt{-k}}{p+q}
$$
belongs to an imaginary quadratic field.

**Grouping.** For any closed polygon, $\prod z=1$. Group these
factors by $k$ into products $z_k$. In the multiquadratic
compositum, each automorphism acts on $z_k$ by leaving it fixed
or taking its inverse, with sign character $\chi_k$. The characters
are distinct. Apply each automorphism to the product identity, raise
the result to $\chi_j$ of that automorphism and multiply. Character
orthogonality gives $z_j^{|G|}=1$. As $|G|$ is a power of two, the
possible values in an imaginary quadratic field are $\pm1$, with
$\pm i$ available only for $k=1$. Thus each group's angle sum is
a multiple of $\pi/4$.

[lower.py](lower.py) enumerates multisets within each field until
the angle sum reaches or exceeds $2\pi$. It tracks integer
coefficients of $1,\sqrt{-k}$ ignoring positive denominators.
Double angles are strictly between zero and $\pi$, so crossing
the positive real axis is detected by the imaginary coefficient
going from negative to nonnegative. It keeps only exact multiples
as above and combines groups with eight quarter-$\pi$ units in
total. A closed walk requires every label to have even degree.
Enumerating all Euler circuits in the resulting edge multisets,
starting at a smallest label, completes the list. No field grouping
claim about sufficiency is needed since the total angle is tested.

**Separate dyadic audit.** [angle_check.py](angle_check.py) does
not impose the field grouping. It computes the integer weights
$\lfloor 2^{14}\theta/(2\pi)\rfloor$ by repeated squaring of $z$.
The first bit is zero. The remaining bits are given by which half
of the circle contains each power, assigning the negative real
axis to the second half. The minimum positive weight bounds the
word length by $2^{14}$ divided by that weight. A word of length
$L$ with sum $2\pi$ has integer weight strictly above $2^{14}-L$
and at most $2^{14}$. For each minimum label, the script computes
all reachable sums of a given path length ending back there, then
enumerates every compatible path. A final test multiplies the
original half-angle-of-$z$ factors $\sqrt p+i\sqrt q$ using
[exact square-root arithmetic](links.py). A positive real result
in this narrow interval forces precisely one turn. For $d=3$ the
interval test alone admits 7,845 words, of which 397 close.
Both searches give exactly the same words in every dimension.

## Two different arithmetic filters

[pairing.py](pairing.py) multiplies the edge factors along the
path from $i$ to $j$. To obtain the actual dot product, divide the
real part by
$$
m\sqrt{a_i a_j}\prod_{i<k<j,\ x_k>0}(m+x_k),\qquad
a_i=\begin{cases}x_i& x_i>0,\\1& x_i=0.\end{cases}
$$
Indeed each angle normalization has one factor
$\sqrt{m+x_k}$ per incident KK mark, and the endpoint lengths
cancel their corresponding factors. The unit test on a pairing
is then a rational divisibility test.

[direct.py](direct.py) independently generates just the lattice
polygons. In a basis of two consecutive marks start at $(1,0)$
and $(0,1)$. If $A,B$ have labels $x,y$, the next ray of label
$z$ lies opposite $A$ across $B$ and has vector
$$
C=-\lambda A+\frac{(1+\lambda)c}{s_y}B,\qquad
\lambda=\sqrt{\frac{s_zs_y-c^2}{s_xs_y-c^2}},\qquad
s_n=c+1/n,\quad s_0=c.
$$
All pairwise products must be rational, so $\lambda$ is rational
by invertibility of the basis Gram matrix. Try every admissible
next label giving a rational square root, and test the new vector
against all earlier marks. Positive consecutive angles give a
strictly increasing argument. Terminate at the first return or
crossing of the positive initial ray, checking the initial label
and length on return. This separate computation recovers the same
34 words.

## Three dimensions and the two frames of an octagon

[Etheredge, v2, §4.4 and Table 34](https://arxiv.org/pdf/2505.10615v2#page=97)
classifies theories under further brane assumptions and lists twelve
rows for rank two in three spacetime dimensions. Our eleven marked
polygons can be reconciled with the frame labels. The $(1,6)$ and
$(2,6)$ rows give the same marked polygon when its starting frame
is forgotten. This comparison is restricted to the displayed tower
data.

Use $c=1$ and the cyclic word $1,6,2,6,1,6,2,6$. The first three
marks $A,B,C$ obey $C=-3A/4+3B/2$ by the recurrence above. In the
particle coordinates $P_X(V)=1+n_X(1-\langle X,V\rangle)$ the
change from $(A,B)$ to $(C,B)$ is
$$
(P_A,P_B)\longmapsto ((5-3P_A+P_B)/2,\ P_B).
$$
[frame_change.py](frame_change.py) computes the coordinates from
the polygon independently in both frames and checks this map at
all eight points. The resulting sets agree with the two rows of
Table 34. This is a change of basis for the tower geometry. Equality
of full physical theories would require more data.

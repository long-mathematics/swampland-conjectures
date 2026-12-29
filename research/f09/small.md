# Charges below eight without a flux scan

This proves the small-charge part of the
[minimum coupling theorem](coupling.md). Use the notation
of its §§1–5. We rule out $N=1,2$ and prove the sharp bound
$$
 y^2\le L_N=\tfrac14\sqrt{(N-2)^3(N+6)}\qquad(3\le N\le7).
                                                                    \tag{1}
$$
The three tori are allowed to vary independently.

Reduce the central modulus, which can only increase its
height. If $N=1,2$ use $y^2\ge3/4$. For $N=3$ it suffices
to exclude $y^2>3/4$. For $4\le N\le7$ consider $y^2\ge L_N$.
The zero discriminant bound $N^2/16$ on $y$ and the bound
$N/(2\sqrt3)$ for $|\Delta|\ge3$ exclude both of those cases.
For $N=1$ even $\Delta=1$ is impossible. We are left with
$2\le N\le7$ and $\Delta=1$.

## 1. Two pure words

By determinant-one integral changes in the spatial slots
we may take
$$
 H=e_{+++}+e_{---}.
$$
In fact the pencil has two distinct rational roots. Put a
primitive one first in an oriented basis. The determinant
becomes $\pm XY+cY^2$, so an integral shear kills $c$.
The two rank-one matrices now pair to $\pm1$ for $B\otimes B$.
Writing each as an integer multiple of a primitive pure
tensor shows the multipliers are units and the factors
give bases in both slots, by taking the product of the two
determinants. Arrange the pairing to be $+1$ by a signed
swap of the two slices if needed. Choose the two first
factors in the bases to give the first slice, completing
each with the signed second factor for determinant one.
The positive pairing makes their product the second slice.

Translate $S$ by an integer so $F_{---}=0$. By charge,
$F_{+++}=N$. Put $F_{\{j,k\}}=-p_i$, $F_{\{i\}}=q_i$ and
$r_i=p_iq_i$. Write
$$
 G_i=\begin{pmatrix}a_i&b_i\\ b_i&c_i\end{pmatrix},
 \qquad a_i c_i=1+b_i^2,\quad a_i,c_i>0 .
$$
Use $\mathcal A=\prod a_i$, $\mathcal B=\prod b_i$,
$\mathcal C=\prod c_i$. Equation (3) of the main proof is
equivalent to
$$
 \begin{aligned}
 N&=y(\mathcal A+\mathcal C+2\mathcal B),&
 x_0&=y(\mathcal A+\mathcal B),\\
 p_i&=y(a_i b_j b_k+b_i c_j c_k),&
 q_i&=y(c_i b_j b_k+b_i a_j a_k).
 \end{aligned}                                                       \tag{2}
$$

## 2. Three integral products and one common shift

Use $Y=y^2$, $h_i=Y b_i^2$, $E=y(\mathcal A-\mathcal C)/2$
and $T=N^2/4-Y$. Define
$$
 \kappa=Y\left(\sum_{i<j}b_i^2 b_j^2+\frac Ny\mathcal B\right).
$$
Multiplication in (2) gives the following identities.
$$
 \begin{aligned}
 r_i&=h_i+\kappa,\\
 T&=\sum h_i+\kappa+E^2=\sum r_i-2\kappa+E^2,\\
 \prod p_i-\prod q_i&=-2E\kappa,\\
 Y\kappa&=\sum_{i<j}h_i h_j
             +N\,\operatorname{sgn}(\mathcal B)\sqrt{h_1h_2h_3}.
 \end{aligned}                                                       \tag{3}
$$
For the second identity use
$\mathcal A\mathcal C=\prod(1+b_i^2)$. For the third,
expand $\prod p_i/y^3$ and subtract its version with $a,c$
interchanged. The terms with two factors $a_i b_j b_k$
cancel. The other three groups give
$(\mathcal A-\mathcal C)$ times
$\mathcal B^2-(\mathcal A+\mathcal C)\mathcal B
-\sum_i(1+b_i^2)b_j^2 b_k^2$.

In our range the following rational bounds follow by squaring
(1) or using $Y\ge3/4$.
$$
  T<109/50,\quad T<2\ \text{if }N\le5,\quad
  Y>N^4/256,\quad Y>N^2/12 .
$$
In the last inequality at $N=3$ we are excluding a strict
improvement. At $N=2$ also $T\le1/4$, and at $N=6,7$
we have $Y>6$.

Set $w=(h_1h_2h_3)^{1/6}$. The last identity gives
$Y\kappa\ge3w^4-Nw^3\ge-N^4/256$ by minimization at $N/4$.
In particular $\kappa>-1$. The $r_i$ are therefore
**nonnegative integers**. If $\kappa=0$, at least one
$h_i=r_i$ vanishes since $T<3$. Then at least two vanish
by the last line of (3), say $h_j=h_k=0$. Formula (2)
gives $p_j=p_k=q_j=q_k=0$. The letters in slots $j,k$
are equal on the entire tensor support, so opposite
diagonal scalings in these slots fix the tensor and move
the periods. This contradicts isolation.

## 3. A negative shift cannot compete

Suppose $\kappa=-k<0$. Some $r_i$ is zero by the bound on $T$.
Order them as $(0,u,v)$ with $0\le u\le v$ and $u+v\le2$.
Then $\mathcal B<0$. If $u=v=0$ the last line of (3)
gives $Y=N\sqrt k-3k\le N^2/12$, impossible.

Otherwise $2k+E^2=T-u-v<59/50$. Hence
$$
 |2k E| \le 2(59/150)^{3/2}<1 .
$$
This follows by maximizing $(59/50-E^2)|E|$. The left side
is an integer by (3), so $E=0$. Substituting
$Y=N^2/4-u-v-2k$ and $h=(k,k+u,k+v)$ in the last line
of (3) gives a perfect square, hence
$$
  (k+u)(k+v)/k=N^2/4.
$$
If $u=0$ this requires $k=N^2/4-v$. At $N=2$ the bound
$T\le1/4$ already excludes $v\ge1$. At $N=3$ we have $v=1$
and at $N\ge4$ we have $v\le2$, in either case contradicting
$2k<59/50$. The only remaining case is $u=v=1$. Then
$k<9/100$, so $(1+k)^2/k>(1.09)^2/0.09>49/4$.
This too is impossible.

## 4. The positive shift forces symmetry

Suppose $\kappa>0$. All $r_i\ge1$ and
$T\ge\sum r_i-2\min r_i\ge\max r_i$. This excludes $N=2$.
The only sorted triples are $(1,1,1)$, $(1,1,2)$ and
$(2,2,2)$. The last two require $N\ge6$ and
$\kappa\ge(4-T)/2>91/100$. Thus
$\sum h_i\le T-\kappa<4/3$. Arithmetic-geometric mean
and the elementary symmetric sum bound on three numbers give
$$
 Y\kappa\le (4/3)^2/3+7(4/9)^{3/2}=8/3,
$$
contrary to $Y>6$.

It follows that $p_i=q_i=\pm1$ and all $|b_i|$ equal some
$b>0$. The product $\mathcal B$ must be positive, since
otherwise $\kappa=Yb^3(3b-N/y)<0$ by $yb=\sqrt{1-\kappa}<1$.
Now $p_i=q_i$ implies
$$
 a_i\left(b+\frac{\mathcal C}{1+b^2}\right)
 =c_i\left(b+\frac{\mathcal A}{1+b^2}\right).
$$
The ratios and products of $a_i,c_i$ are independent of $i$,
so $a_i=a$, $c_i=c$. Thus $(a-c)(b-a-c)=0$, giving $a=c$.
Set $t=a/b>1$. We have
$$
 1=y a b(a+b),\qquad N=2(t+t^{-1}-1).
$$
These determine $t$ uniquely, and
$$
 y^2=\frac{(t-1)^3(t+1)}{t^2}
     =\tfrac14\sqrt{(N-2)^3(N+6)} .
$$
This proves the bound.

## 5. Equality is attained

For each $3\le N\le7$ take this $t$ and
$b=1/\sqrt{t^2-1}$, $a=c=tb$. Set all $b_i=b$,
$a_i=c_i=a$, so $z_i=(-b+i)/a$. Set $S=N/2+iy$ with $y$
as above. Equation (2) holds with $p_i=q_i=1$, corresponding
to
$$
 W=N-\sum_i U_i+\sum_{j<k}U_jU_k-S(1+U_1 U_2 U_3).
$$
These solutions are isolated. In any nearby solution with
the same label, all $b_i$ stay positive. The identities
$r_i=h_i+\kappa=1$ give the common $b_i$ again. The ratio
argument and the two equations determining $t,y$ force
the same metrics and (2) fixes $x_0$. This local argument
also applies at $N=3$, independently of the strict inequality
used when proving the upper bound.

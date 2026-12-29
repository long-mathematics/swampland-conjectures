# Boundary losses and sharp truncation order

**F09 research theorem, pending independent review.** Use the
[period approximation and counting conventions](README.md) in
the smooth threefold model. Truncate one geometric variable at
$\lambda=0$, leaving the other two and the axiodilaton exact.
Put $n=N+1$. The proof separates three statements.

* A concrete isolated Hodge pair of square 96 is lost at order
  one and recovered at order two in the same fixed open region.
* For every fixed height cutoff $Y>3$, preserving **all individual
  labels** at the given boundary can require order proportional
  to $\log L$. This includes the cutoff $\sqrt{16+\sqrt2}$
  for which the [upper result](README.md#3-certified-counts)
  needs no boundary displacement.
* At that last cutoff a specified sequence of angular windows
  also has sharp logarithmic order for the **total** number of
  isolated pairs and their distinct images. The window width is
  proportional to $1/(N+1)$, and is the same in the exact and
  truncated comparisons at each order.

## 1. The direction of motion on the imaginary axis

For $z=iY$ write $\lambda_Y=\lambda(iY)>0$.
By (2) of the [truncation proof](README.md#1-the-two-periods-and-the-approximation),
$f_N(iY)=i(Y+\eta_N(Y))$, where
$$
 \eta_N(Y)=\frac{1}{\pi A(\lambda_Y)}
    \sum_{j\ge n} c_j\lambda_Y^j
                 \left(b_j-\frac{B_N(\lambda_Y)}{A_N(\lambda_Y)}\right).
$$
For $j\ge1$ we have $b_j\ge2$ by bounding the $j$ summands
of $H_{2j}-H_j$ below by $1/(2j)$. Since $B_N/A_N\le4/5$
by the general estimates,
$$
 \frac{6/5}{\pi(7/6)}c_n\lambda_Y^n
       \ \le\ \eta_N(Y)\ \le\ 3\lambda_Y^n .               \tag{1}
$$
The coefficient $c_n$ is at least $(2n+1)^{-2}$ by the central
binomial maximum. The map on the imaginary axis is increasing
by the derivative bound. By uniqueness of inverses and reflection
$f_N(-\bar z)=-\overline{f_N(z)}$, an imaginary target has a
purely imaginary inverse. Thus an exact solution with selected
period $it$ and
$$
 Y<t\le Y+\eta_N(Y)
$$
is lost from the open region $y>Y$ by truncation. This is a
loss for the corresponding lifted label, and the statement
descends for its translation orbit by periodicity.

## 2. A square-96 loss and recovery

Take the [symmetric Hodge tensor](threefold.md#3-how-far-can-isolated-solutions-go)
with word coefficients $(3,0,1,0,3)$ and move one period
to $4i$, multiplying its plus-letter coefficients by four
and leaving its minus-letter coefficients unchanged. The
other three periods stay at $i$. The integral class has
square 96 and cuts out a simple isolated pair. Use
$$
 Y=4-10^{-10}.
$$
The [rational certificate](truncation.py) gives
$1/20000<\lambda_Y<1/16000$. Then (1) with $c_2=9/64$
gives $\eta_1(Y)>10^{-10}$ while
$\eta_2(Y)\le3/16000^3<10^{-10}$. This proves loss at
order one and recovery at order two. In particular an error
bound on the period values alone, without a boundary test,
cannot certify even a simple isolated label.

## 3. A necessary order for individual labels

Fix $Y>3$. For large $L$ put
$$
 b=\left\lfloor\sqrt{\frac{L}{24(Y+1)}}\right\rfloor,\qquad
 a=\lfloor bY\rfloor+1.
$$
Transport the same symmetric tensor by multiplying the selected
plus and minus coefficients by $a,b$, respectively. It has
square $24ab\le L$ and isolates $i a/b$ in that variable.
The height excess above $Y$ is positive and at most $1/b$.
By (1), for any fixed
$$
 0<c<\frac1{2\log(1/\lambda_Y)}
$$
and all $n\le c\log L$ with $N\ge1$, we have
$\eta_N(Y)>1/b$ for every sufficiently large $L$.
Indeed $L^{-c\log(1/\lambda_Y)}/(2c\log L+1)^2$
dominates $L^{-1/2}$ asymptotically. Thus this label is
lost. In particular the logarithmic order in the upper
theorem cannot be replaced by a sublogarithmic order for
uniform label preservation with the same boundary.

## 4. Preventing cancellation in total counts

Take $Y=\sqrt{16+\sqrt2}$ and put
$$
 W_n=\frac{\sqrt[4]{2}}{10n},\qquad
 \mathcal B_n=\{z:\ \operatorname{Im}z>Y,\
                           |\operatorname{Re}z|<W_n\}.
$$
The cusp patch is injective in this strip. We show that
$f_N(\mathcal B_n)\subseteq\mathcal B_n$. No inward crossings
can replace a lost point. Thus the example of §3 forces a
strict loss in the total count at every indicated low order,
both for marked isolated pairs and for their distinct images.
This works with or without imposing Hodge type.

Write $\lambda=16q\exp D(q)$ by the modular product, with
$D(0)=0$. For $y\ge Y>4$ one has $|q|<1/150000$,
$|\lambda|<1/1000$ and
$$
 |qD'(q)|\le 8|q|/(1-|q|)^3<1/1000.
$$
The derivative bound follows by summing the differentiated
logarithms. Integrating horizontally from $x=0$ gives
$|\arg\lambda-\pi x|\le\pi |x|/1000$ with a continuous
argument. Factor the correction as
$$
 \frac BA-\frac{B_N}{A_N}=c_n b_n\lambda^n F_n(\lambda),
 \qquad
 F_n=\frac{T-(B_N/A_N) S}{A},
$$
where
$$
 T=\sum_{j\ge0}\frac{c_{n+j}b_{n+j}}{c_n b_n}\lambda^j,\qquad
 S=\sum_{j\ge0}\frac{c_{n+j}}{c_n b_n}\lambda^j.
$$
The $c_j$ decrease. Since $2\le b_j\le4$ for $j>0$,
the coefficients of $T,S$ are bounded by $2,1/2$ respectively,
and $T(0)=1$. Summing geometric series gives
$|F_n-1|<1/100$ in the indicated disk, so $|\arg F_n|<1/50$.

Throughout the closed horizontal interval the absolute
argument of $\lambda^n F_n$ is less than $1/2$ radian, and
at the right endpoint its argument is strictly positive.
Indeed $n\pi W_n=\pi\sqrt[4]2/10$ lies between $0.35$ and
$0.38$. Therefore $\operatorname{Im} f_N(z)>y$ throughout
and $\operatorname{Re} f_N(z)<W_n$ at the right endpoint,
by the sign of $i\lambda^n F_n$. Reflection handles the
left endpoint. At fixed $y$, $\operatorname{Re} f_N$ increases
strictly with $x$ by the derivative estimate. This proves
the claimed inclusion.

## 5. The upper order on the same windows

The height separation is already proved. For the vertical
edges we give a companion horizontal separation. In the notation
of [the degree-three argument](effective.md#3-threefold-model-and-a-height-of-degree-at-most-three)
the matrix $rC$ has algebraic integer entries. Indeed with
$F=f_-(D)$, Cayley–Hamilton on the positive plane gives
$$
 F((\operatorname{tr}F)I-F)=r\Pi.
$$
The matrix $F$ kills the other plane. This proves the claim
since $C=2\Pi-I$. For a reduced period in the pair write
$x=B_0/A_0$, using $A_0=rG_{00}$ and $B_0$ the negative
corresponding off-diagonal entry of $rG$ (index zero denotes
the first word). These are algebraic integers in a joint field
of degree at most six by the ordered choice of the positive
pair. Their ratio has degree at most three since changing
the sign of $C$ leaves it unchanged.

All conjugates of $A_0,B_0$ have magnitude at most
$4L^4/3$. Indeed $G^\sigma=G(CC^\sigma)$ as above.
Use Cauchy–Schwarz on the two coordinate vectors.
For the off-diagonal entry the resulting bound before the
factor $L^4$ is
$\sqrt{1+x^2/y^2}/y_{\rm other}\le4/3$ in a reduced frame.
For the diagonal entry use $1/(y_1 y_2)\le4/3$.

Since $\sqrt[4]2$ has degree four, the algebraic integers
$10n B_0\pm\sqrt[4]2 A_0$ are nonzero. Their degrees are
at most 24 and all conjugates have absolute value at most
$16nL^4$. The integral norm and division by $10n|A_0|$ give
$$
 |x\pm W_n|\ge (16nL^4)^{-24}.
$$
Near these vertical edges at the relevant heights the cusp
coordinate is already in the reduced horizontal range.
For every order satisfying
$$
 \varepsilon_N=3\cdot16000^{-n}<\min\{(16nL^4)^{-24},
                    (16\cdot25^5 L^{24})^{-1}\}
$$
both forward and inverse displacements preserve membership
for isolated solutions. To apply the inverse bound one only
needs targets in the window. Their height separation keeps the smaller inverse disk above four. For the forward test on a
truncated solution its exact image has height above three
and horizontal coordinate within $1/2$, as required.
Such orders exist with $N=O(\log(2+L))$ since the exponential
beats any fixed power of $n$. Together with §§3–4 this proves
sharp logarithmic order for the stated window comparison.

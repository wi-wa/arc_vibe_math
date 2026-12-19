# STATEMENT

**Theorem 39.** Let $U=(N\sqrt q)^{-1}\sum_{i,j,h} B_{ij}X_{jh}Z_{ih}$ for the independent uniform signs of [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]], where $\sqrt N\le q\le N$.

There is an absolute $\epsilon>0$ such that for any set $S$ of at most $N^{2+\epsilon}$ parity characters of these signs and any real coefficients,
$$
 \boxed{\quad
 \left|\mathbb E U\operatorname{sgn}\left(c_0+\sum_{s\in S}c_s\chi_s\right)\right|
 =O(N^{-\epsilon}).\quad} \tag{1}
$$
Either fixed convention at zero is allowed. In particular the precision, magnitude and separation of the coefficients are unrestricted. The threshold and the choice of parities need no uniform description.

The conclusion extends to the product of any fixed number of such thresholds, with the same exponent. It therefore applies to any bounded function of a fixed number of such thresholds by Fourier expansion. This is a restricted circuit result toward [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]]. The general circuit case remains open.

# PROOF

## Integer representation

For a single threshold first make the inequalities strict by a tiny shift of the constant, using the specified convention at zero. Include the constant character in the support and merge repetitions. Write $s$ for the resulting cardinality and $Y(x)$ for the length-$s$ sign vector of character values on input $x$. The specified sign $f$ admits an integer coefficient vector $c$ such that
$$
 P(x)=\langle c,Y(x)\rangle,\qquad
 f(x) P(x)\ge1,\qquad \max_i |c_i|\le s^{s/2}. \tag{2}
$$
Indeed the inequalities $f(x)\langle c,Y(x)\rangle\ge1$ are feasible by scaling. Their normal vectors span $\mathbb R^s$ by orthogonality of the distinct characters. One can make $s$ independent inequalities tight. If the tight normals fail to span, move along a nonzero direction perpendicular to them, choosing a sign which decreases at least one of the other left sides, until a further independent inequality is tight. At the end solve the independent system by Cramer's rule and multiply the solution by the modulus of the nonzero integer determinant. The determinant bound for matrices with sign entries gives (2).

## Conditioning and the choice of scale

Use the absolute $\gamma\in(0,1/100)$ of [[PARITY_SUM_ANTICONCENTRATION|Lemma 65]] and take $\epsilon=\gamma/256$. In the frequency space of all the input signs choose a subspace $V$ with
$$
 \dim V\le s/\lceil N^\gamma\rceil
$$
so that after projecting the labels of $P$ to the quotient by $V$, merging repetitions and discarding zero, property (1) of Lemma 65 holds for $t=\lceil N^\gamma\rceil$. The greedy quotient construction there gives such a $V$.

Condition on all parity values in $V$, denoting their joint value by $v$. This leaves the uniform law on an affine space whose dual labels are the quotient frequencies. Choose an original representative $r$ for each distinct nonzero quotient label. The polynomial $P$ on that coset has the form
$$
 P=b(v)+\sum_r d_r(v)\chi_r .
$$
The coefficients are integer signed sums of the coefficients in (2), hence have modulus at most $s^{1+s/2}$. Identifying the affine space with a binary vector space changes only fixed signs in this expression.

Let $a=\lceil N^{2-\gamma}\rceil$. If fewer than $a$ nonconstant coefficients are nonzero, $f$ is already determined by $v$ and fewer than $a$ additional parities chosen using $v$. In the other case choose a positive dyadic integer $w=w(v)$ such that the $a$-th largest $|d_r(v)|$ is in $[w,2w)$. There are at most $O(s\log(2s))$ possible scales by (2). By (2) of [[PARITY_SUM_ANTICONCENTRATION|Lemma 65]],
$$
 \mathbb P\{|P|\le w\mid v\}\le C N^{-\gamma}. \tag{3}
$$
The support bound required there holds since $s\le N^{2+\epsilon}+1$.

For this choice of $w$, write
$$
 H=b(v)+\sum_{r:\ |d_r(v)|\ge 2w} d_r(v)\chi_r,\qquad T=P-H .
$$
The sum in $H$ uses fewer than $a$ parities. Also $|T|\le2s w$. Let $H'$ be $H$ clipped to $[-4s w,4s w]$. Then $P'=T+H'$ has the same sign as $P$, $|P'|\le6s w$, and $|P'|>w$ whenever $|P|>w$.

## Fourier approximation with a polynomial list of scales

On the circle $\mathbb R/\mathbb Z$ use the function $l(u)=\operatorname{sgn}(\sin(2\pi u))$, with arbitrary values of modulus at most one at its discontinuities. Let $l_J$ be its convolution with the Fejér kernel of order $J=\lceil N^{10}\rceil$,
$$
 F_J(u)=\frac1J\left|\sum_{j=0}^{J-1}e^{2\pi i j u}\right|^2.
$$
This kernel is nonnegative of integral one and at distance $z>0$ from the nearest integer is bounded by $C/(J z^2)$. Thus $|l_J|\le1$, and the error at distance at least $\delta$ from the discontinuities is at most $C/(J\delta)$. The polynomial $l_J=\sum_{|k|<J}b_k e^{2\pi iku}$ satisfies
$$
 \sum_k |b_k|\le C\ln(2J)
$$
by integrating the two constant pieces of $l$ to bound its nonzero Fourier coefficients by $C/|k|$ and using the kernel's coefficients of modulus at most one.

Define $f'$ to be the original $f$ when fewer than $a$ coefficients are nonzero, and otherwise
$$
 f'=l_J(P'/(16s w)).
$$
Here $|P'|/(16s w)\le3/8$, and the distance from any discontinuity is at least $1/(16s)$ if $|P|>w$. Thus $|f'|\le1$ and (3) gives
$$
 \|f'-f\|_2\le O(N^{-\gamma/2}+s/J). \tag{4}
$$
There is a special symbol $*$ for the branch with fewer than $a$ nonzero coefficients. In the other branches the expansion is
$$
 f'=\sum_{|k|<J} b_k\,
 \exp\left(\frac{2\pi i k P}{16s w}\right)
 \exp\left(\frac{2\pi i k(H'-H)}{16s w}\right). \tag{5}
$$
For each fixed $w,k$ the first phase is a sparse parity phase on the original fixed support. The second factor is an arbitrary bounded function of $v$ and fewer than $a$ further parities selected by $v$. The special branch has the latter form with first phase one. Formula (5) only uses the list for the scale selected on the current coset.

## Applying the conditional moment bound

Let $V_B$ be the projection of $V$ to the frequency space of $B$. Choose a pivot set for $V_B$ and let $F$ be the complementary coordinates of $B$. As in [[ADAPTIVE_PARITY_PHASE|Lemma 66]], take as independent data $Y_0$ all of $X,Z$ and the values of a basis of the $B$ parities in $V_B$. These data determine $v$ and the choice of scale. The free bits $B_F$ are uniform independently of $Y_0$. We have
$$
 \|U-U_F\|_2=\sqrt{1-|F|/N^2}\le \sqrt{(\dim V)/N^2}
 =O(N^{-(\gamma-\epsilon)/2}).
$$

For every $w,k$ define $G_{w,k}(Y_0)$ to be the conditional expectation given $Y_0$ of $U_F$ times the two exponential factors in (5). Set the second factor to zero on data for which this scale is not chosen. The definition of $G_*$ uses $U_F$ times $f$ on the special branch and zero otherwise. The list of these functions has polynomial size. The fixed support of each first phase has cardinality at most $N^{2+\gamma/16}$ for large $N$, and all its labels remain parities after substitution for pivot coordinates. For fixed $Y_0$ the second factor depends on at most $a\le2N^{2-\gamma}$ parities of the free bits, with analogous dependence in the special branch. By (1) of [[ADAPTIVE_PARITY_PHASE|Lemma 66]] and its polynomial-list consequence,
$$
 \mathbb E_{Y_0} \max_{w,k,*} |G_{w,k}(Y_0)|=O(N^{-\gamma/128}).
$$
At each value of $Y_0$ only one scale is used. Hence the sum of absolute Fourier coefficients for that scale gives
$$
 |\mathbb E U_F f'|\le O(\ln(2J) N^{-\gamma/128}).
$$
Combining with (4), $\|U\|_2=1$ and the omitted-coordinate error proves (1).

## Products of a fixed number of thresholds

For $m_0$ thresholds with $m_0$ fixed, take the union of their supports, still of size at most $m_0(N^{2+\epsilon}+1)$. Choose $V$ for this union, and perform the scale selection and approximation separately on each polynomial using this common quotient. Property (1) of [[PARITY_SUM_ANTICONCENTRATION|Lemma 65]] passes to subsets. In this version choose the heavy count $a=\lceil N^{2-\gamma}\rceil$ in each polynomial as before. The combined masks need at most $m_0a$ free-bit parities. Lemma 66 permits this with $C_0=2m_0$. The product of the fixed phases is a single phase on the union of supports. The joint list of scales and frequencies still has polynomial size. The new Fourier cost is $O_{m_0}((\ln N)^{m_0})$ and the approximation error is at most the sum of the individual errors by telescoping the bounded factors. The same proof gives (1) with an implied constant depending on $m_0$.

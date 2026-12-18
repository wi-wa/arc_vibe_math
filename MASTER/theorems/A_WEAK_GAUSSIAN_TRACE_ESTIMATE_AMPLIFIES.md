# STATEMENT

**Theorem 27.** Let $q(N)\to\infty$ with $q(N)\le N$. Write $\ell=\lceil\log_2(N+1)\rceil$, so $b=\ell^2$, and $M=N^2q$. For arrays $B$ of shape $N\times N$ and $X,Z$ of shape $N\times q$ put

$$
T(B,X,Z)=M^{-1/2}\sum_{i,j=1}^N\sum_{h=1}^qB_{ij}X_{jh}Z_{ih},
$$

so the target of the [[GAUSSIAN_TRACE_PROBLEM|Gaussian trace problem]] is $R=T(B,X,Z)$. Let $s=(s_B,s_X,s_Z)$ have independent uniform entries in $\{\pm1\}$ and $U=T(s)$, the normalised signed triangle sum. Call a program near-quadratic if for some $K$ and all large $N$, on input $N$ it prints within $N^2(1+\ln N)^K$ steps a circuit of cost at most $N^2(1+\ln N)^K$. The following are equivalent.

1. **(i)** For some near-quadratic algorithm for the trace problem and $C>0$, $\mathbb ER^2-\mathbb E(\widehat R-R)^2\ge\ell^{-C}$ for infinitely many $N$.
2. **(ii)** For some near-quadratic program printing circuits that read $s$ and private random bits and return $f\in\{\pm1\}$, and some $C>0$, $\mathbb E[fU]\ge\ell^{-C}$ for infinitely many $N$.
3. **(iii)** There is an infinite set $\mathcal N$ such that for every $A>0$ some near-quadratic algorithm for the trace problem has $\mathbb E(\widehat R-R)^2\le\ell^{-A}$ for all large $N\in\mathcal N$.
4. **(iv)** For some program as in (ii) and $\delta>0$, $\Pr(f=\operatorname{sgn}U)\ge1/2+\delta$ for infinitely many $N$, where $\operatorname{sgn}0=1$.

In particular, for this $q$ the conclusion of [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] holds if and only if (i)–(iv) all fail.

# PROOF

Call an error negligible if it is $O_s(N^{-s})$ for every $s$, and the sizes where an assumed condition holds good. Regard entries as edges of the complete tripartite graph with parts $I,J,H$ of sizes $N,N,q$: $B_{ij}$ is the edge $ij$, $X_{jh}$ the edge $jh$ and $Z_{ih}$ the edge $ih$. The characters $\chi_F(s)=\prod_{e\in F}s_e$ of edge sets $F$ form an orthonormal basis, and $U=M^{-1/2}\sum_\tau\chi_\tau$ over the $M$ triangles $\tau$.

## Gaussian entries and signs

The law $\gamma_b$ is symmetric up to ties at rounding boundaries, of probability $O(2^{-2b})$ per entry, which we neglect. Its values have magnitude at most $\Phi^{-1}(1-2^{-4b-1})+2^{-b}\le3\ell$ for large $N$, and the coupling to $\Phi^{-1}$ of a uniform variable shows that fixed moments converge to Gaussian ones. Distinct triangles give orthogonal products, so $\mathbb EU^2=1$ and $\mathbb ER^2=(\mathbb EG_e^2)^3\to1$. For independent centred $G_i$ with bounded fourth moments and coefficients $a_i$ independent of them, $\|\sum_ia_iG_i\|_4^2\le C\sum_i\|a_i\|_4^2$. Expand the fourth moment for fixed coefficients, then use the triangle inequality for $\|\sum_ia_i^2\|_2$. Applying this to $Z$ and then to $X$ gives $\|R\|_4=O(1)$.

Let $L$ be a power of two in $[4\ell,8\ell]$. Given $s$, draw independent magnitudes $\varrho_e$ with the law of $|\gamma_b|$ and signs $\xi_e$ with $\mathbb E[\xi_e\mid\varrho_e]=\varrho_e/L$, and put $G_e=s_e\xi_e\varrho_e$. Then $G$ has independent $\gamma_b$ entries and $\mathbb E[s_e\mid G_e]=G_e/L$. Independence gives

$$
\mathbb E[U\mid G]=R/L^3.\tag{1}
$$

## (i) implies (ii)

At good sizes, expanding the square gives $\mathbb E[\widehat RR]\ge\ell^{-C}/2$ and $\|\widehat R\|_2\le2\|R\|_2=O(1)$. Let $\kappa$ be a power of two of order $\ell^{2\lceil C\rceil+2}$. By Hölder, clipping $\widehat R$ to $[-\kappa,\kappa]$ changes $\mathbb E[\widehat RR]$ by at most $\|\widehat R\|_2\|R\|_4\Pr(|\widehat R|>\kappa)^{1/4}=O(\kappa^{-1/2})$. Generate $G$ from $s$ as above, run the algorithm on $G$ and return a sign with conditional mean $\operatorname{clip}(\widehat R)/\kappa$. By (1), $\mathbb E[fU]=\mathbb E[\operatorname{clip}(\widehat R)R]/(\kappa L^3)\ge\ell^{-C}/(4\kappa L^3)$ for large good $N$, which is (ii) with a larger $C$.

## (ii) implies (iii)

Let $F(s)=\mathbb E[f\mid s]$ and $c=\mathbb E[FU]\ge a=\ell^{-C}$ at good sizes, with $C$ an integer.

**Isolate the triangles.** Let $g$ be a uniform random symmetry: it permutes vertices within each part and multiplies the entry on each edge $uv$ by $\vartheta_u\vartheta_v$ for independent fair vertex signs $\vartheta$. With a fresh fair sign $r$ and independent edge signs $w_e$ of mean $t\in[-1/2,1/2]$, put $V_t=rf(r\,g(s\odot w))$. Averaging over $\vartheta$ removes characters with an odd vertex degree, averaging over $r$ removes even sizes, and noise multiplies size $j$ by $t^j$. No edge set of size one has even degrees, and one of size three with even degrees is a triangle. Permutations act transitively on triangles and fix $U$, and the triangle coefficients of $F$ sum to $M^{1/2}c$. Averaging contracts $L^2$, so

$$
\mathbb E[V_t\mid s]=t^3cU+\sum_{j\ge5}t^jh_j,\qquad\sum_{j\ge5}\|h_j\|_2^2\le1,
$$

with $h_j$ of degree $j$.

**Extract the cubic coefficient.** Take a power of two $n\in[b,2b)$, nodes $t_j=j/(2n)$ for $|j|\le n$, and let $\lambda_j$ be the coefficient of $t^3$ in the $j$th Lagrange basis polynomial $\mathcal L_j$. Put $V=\sum_j\lambda_jV_{t_j}$ with independent coins and $\Lambda=\max(1,\sum_j|\lambda_j|)$. Interpolation is exact through degree $2n$ and $|t_j|\le1/2$, so

$$
|V|\le\Lambda,\qquad\|\mathbb E[V\mid s]-cU\|_2\le\Lambda2^{-2n}.
$$

The central basis polynomial is even. For $j\ne0$ and $x=2nt$,

$$
\mathcal L_j(t)=\frac xj\prod_{m\ne0,j}\frac{1-x/m}{1-j/m},\qquad
\prod_{m\ne0,j}|1-j/m|^{-1}=\frac{(n!)^2}{(n+j)!(n-j)!}\le1.
$$

The coefficient of $x^2$ in $\prod_{m\ne0,j}(1-x/m)$ is at most $(\sum_{m\ne0}1/|m|)^2\le4(1+\ln n)^2$ in magnitude. So $|\lambda_j|\le4(2n)^3(1+\ln n)^2/|j|$ and $\Lambda=O(n^3(1+\ln n)^3)$.

**Learn the scale.** On fresh uniform signs run two copies of $V$ with independent coins. Their product lies in $[-\Lambda^2,\Lambda^2]$ and has mean $\|\mathbb E[V\mid s]\|_2^2=c^2+O(\Lambda2^{-2b})$. Average $\lceil256b\Lambda^4/a^4\rceil$ independent products and clip to $[0,4]$ to obtain $Y$. Hoeffding's inequality bounds the probability of a deviation above $a^2/4$ by $2e^{-8b}$, and smaller deviations keep the average in $[a^2/2,2]$, where clipping is inactive. So $v=\mathbb EY=c^2$ up to negligible error, and $v\ge a^2/2$. With independent copies $Y_1,Y_2,\ldots$ form

$$
S=\frac12\sum_{k=0}^{m_0}\binom{2k}k4^{-k}\prod_{i=1}^k(1-Y_i/4),\qquad m_0=\lceil32b/a^2\rceil.
$$

Then $0\le S\le(m_0+1)/2$. By independence $\mathbb ES$ is the binomial series for $v^{-1/2}$ truncated with tail at most $(2/v)e^{-(m_0+1)v/4}$. Since $v\ge a^2/2$, $\mathbb ES=1/c$ up to negligible error. With $S$ independent of the main run, $\widetilde U=SV$ has $\|\mathbb E[\widetilde U\mid s]-U\|_2$ negligible and $|\widetilde U|\le\ell^{C_1}$ for a fixed $C_1$.

**Return to the trace.** Given the input $G$, draw $s$ with independent entries of conditional mean $G_e/L$, the reverse of the coupling, and compute $L^3\widetilde U$. By (1) its conditional mean is $R$ plus $L^3\,\mathbb E[\mathbb E[\widetilde U\mid s]-U\mid G]$, which is negligible in $L^2$ since conditional expectation contracts. Average $\lceil\ell^{2C_1+7+A}\rceil$ independent runs given $G$ and round to $b$ bits. Since $|L^3\widetilde U|\le8^3\ell^{3+C_1}$, the variance is at most $8^6\ell^{-A-1}\le\ell^{-A}/2$ for large $N$, so $\mathbb E(\widehat R-R)^2\le\ell^{-A}$ at large good sizes. This is (iii) with $\mathcal N$ the good sizes.

**Cost.** Uniform permutations come from sorting $b$-bit random keys, with ties of probability $O(N^22^{-b})$, and a bitonic network routes entries to their new addresses. The coupling and the noise use dyadic thresholds. Repetition counts and the bit lengths of all rational sums and products are polynomial in $\ell$. So printing and circuit cost stay within $N^2\ell^{O(1)}$.

## (iii) implies (i), and Conjecture 5

Since $\mathbb ER^2\to1$, (iii) gives a gain of at least $1/2$ at large $N\in\mathcal N$. If the conclusion of Conjecture 5 fails for $q$, some near-quadratic algorithm has $\mathbb E(\widehat R-R)^2\le1-\varepsilon$ infinitely often for some $\varepsilon>0$, which gives (i). Conversely (iii) gives error tending to zero along $\mathcal N$, so the conclusion fails.

## Signs of the triangle sum

For an ordered tuple of $d$ vertex-disjoint triangles take the product of their characters. Let $D_d$ be $M^{-d/2}$ times the sum of these products, and $D_0=1$. For a standard normal $Z_0$ and fixed $d$,

$$
U\Rightarrow Z_0,\qquad\|D_d-\mathrm{He}_d(U)\|_2=o(1).\tag{2}
$$

In $\mathbb E[D_dU^k]$ every edge occurs an even number of times, so every used vertex lies in at least two of the $p=d+k$ triangles. Patterns using $v_i\le p/2$ vertices in part $i$ contribute $O_{d,k}(N^{v_1+v_2-p}q^{v_3-p/2})$. As $q\to\infty$ only $v_1=v_2=v_3=p/2$ survives. Then each vertex lies in exactly two triangles, and the second repeats both edges at that vertex, so triangles pair identically. Distinct pairs are vertex-disjoint and none pairs within the first $d$. Each pairing contributes $1+o(1)$. There are $k!/(2^jj!)$ pairings if $k-d=2j\ge0$ and none otherwise, which is $\mathbb E[\mathrm{He}_d(Z_0)Z_0^k]$ by the generating function $e^{tx-t^2/2}$. At $d=0$ the moments give $U\Rightarrow Z_0$. Also $\mathbb ED_d^2\to d!$ by reordering a tuple, and expanding the square proves (2).

**(ii) implies (iv).** Averaging $\ell^{2C_1+1}$ runs of $\widetilde U$ on $s$ gives $U_*$ with $\mathbb E(U_*-U)^2\to0$ along the good sizes. Predict $\operatorname{sgn}U_*$. For $\theta>0$ the error probability is at most $\Pr(|U|\le\theta)+\mathbb E(U_*-U)^2/\theta^2$, which tends to $\Pr(|Z_0|\le\theta)$. Letting $\theta\downarrow0$, the success probability tends to one along the good sizes.

**(iv) implies (ii).** Let $F(s)=\mathbb E[f\mid s]$, so $\mathbb E[F\operatorname{sgn}U]\ge2\delta$ at good sizes. By density of polynomials and odd symmetrisation, choose an odd polynomial $Q$ within $\delta/2$ of $\operatorname{sgn}$ in $L^2$ of the standard normal law. By (2) and since $Z_0$ has no atom at zero, $\|Q(U)-\operatorname{sgn}U\|_2<\delta$ eventually, so $|\mathbb E[FQ(U)]|\ge\delta$. Expanding $Q$ in Hermite polynomials and using (2) gives $|\mathbb E[FD_d]|\ge c_*>0$ for a fixed odd $d$ on an infinite set of good sizes.

From $d$ independent uniform sign arrays $s^1,\ldots,s^d$ form $\tilde s$ by copying at each edge the entry of an array chosen independently and uniformly. With $U_i=T(s^i)$,

$$
c_d=\mathbb E\Big[F(\tilde s)\prod_iU_i\Big]=d^{-3d}\,\mathbb E[FD_d]+o(1).
$$

Indeed the terms of $\prod_iU_i$ from tuples of triangles sharing a vertex have total squared norm $O_d(1/N+1/q)$, by orthogonality across tuples. For a vertex-disjoint tuple only the character of its union in $\tilde s$ contributes, and each of its $3d$ edges must copy its own array, with probability $d^{-3d}$.

Apply the symmetry and noise above separately to each array, with its own sign $r_i$, before mixing. Multiply the output by $\prod_ir_i$ and by $t^{-3d}$ for a small fixed dyadic $t>0$, and call the result $\Psi(s^1,\ldots,s^d)$. Each array keeps only characters of odd size and even degrees, of size at least three, and the symmetries act transitively on tuples of triangles. Every other surviving term has total size at least $3d+2$. Hence

$$
\mathbb E[\Psi\mid s^1,\ldots,s^d]=c_d\prod_iU_i+\Delta,\qquad\|\Delta\|_2\le t^2.
$$

For $d=2k+1$ draw lists $\mathsf A,\mathsf B,\mathsf C$ of $k,k,k+1$ fresh arrays. Evaluate $\Psi$ with fresh coins on $(s,\mathsf A,\mathsf B)$, $(\mathsf A,\mathsf C)$ and $(\mathsf B,\mathsf C)$, and let $\Theta$ be the product of the three outputs. For functions of this form, Cauchy–Schwarz in $s$ and $\mathsf C$, then in $(\mathsf A,\mathsf B)$, gives

$$
\big|\mathbb E[U(s)\Theta_1(s,\mathsf A,\mathsf B)\Theta_2(\mathsf A,\mathsf C)\Theta_3(\mathsf B,\mathsf C)]\big|\le\|\Theta_1\|_2\|\Theta_2\|_2\|\Theta_3\|_2.
$$

The main terms pair every array and give $c_d^3$. The conditional means of the three outputs have norm at most $2$. Replacing them by their main terms one at a time costs at most $12t^2$. Since $|c_d|\ge d^{-3d}c_*/2$ eventually on that set, choose $t$ with $12t^2\le d^{-9d}c_*^3/16$. On an infinite subset the sign of $c_d$ is constant. Return a sign with conditional mean $\pm t^{9d}\Theta$ with that sign, so $\mathbb E[fU]\ge t^{9d}|c_d|^3/2$, a positive constant. Mixing chooses among $d$ arrays with $b$ random bits per edge at error $O_d(2^{-b})$, so the cost stays within $N^2\ell^{O(1)}$. This proves (ii).

# RELATION TO MOTIVATION

[[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] is all or nothing. Refuting it needs only an inverse-polylogarithmic gain at infinitely many sizes, or constant advantage in predicting the sign of the Boolean triangle sum $U$. Proving it means ruling out vanishing error along every infinite sequence of sizes. The equivalence uses only $q\to\infty$; the condition $\beta>1/2$ of the conjecture enters through the exponent of exact rectangular multiplication. Symmetries isolate the triangle sum inside a weak predictor, and pairs of runs on shared inputs reveal its scale. Conjecture 5 bears on order zero for the selection of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] through [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]]. By this theorem it is a statement about Boolean circuits on uniform signs. [[FULL_MATRIX-MULTIPLICATION_RANK_DOES_NOT_GIVE_CORRELATION|Theorem 28]] shows that tensor rank alone cannot supply the lower bound.

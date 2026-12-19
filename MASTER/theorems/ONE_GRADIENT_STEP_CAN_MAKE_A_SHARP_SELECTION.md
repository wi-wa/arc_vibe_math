# STATEMENT

**Theorem 12.** For integer $p\ge0$, let $A_{{\rm sel},p}$ be a one-step [[GRADIENT_ARCHITECTURE|gradient architecture]]. Its weights are vectors $z,r,u$, a square matrix $M$ and square matrices $A_\ell,B_\ell,C_\ell$ for $0\le\ell\le p$, all at width $N$. The data are drawn but unused. The loss is $\operatorname{mean}((z\odot z)/2)$ and $\eta=N-\lfloor\sqrt N\rfloor$. In real arithmetic this sends $z$ to $(\lfloor\sqrt N\rfloor/N)z$ and fixes all other weights.

Using trained $z$ and fresh vectors $x_0,\ldots,x_p$, compute entrywise

$$
\begin{aligned}
t&=\min(1,|z|), &v&=(t^2-|r|)_+,\\
D&=\bar Mv, &G&=\bar M(v\odot x_0),\\
h_0&=(D^2\odot t^3-(G-u\odot D)^2)_+, &h_\ell&=x_\ell\quad(1\le\ell\le p),\\
S&=\operatorname{mean}\left(1+\prod_{\ell=0}^p\big((\bar B_\ell\bar A_\ell h_\ell)\odot(\bar C_\ell h_\ell)\big)\right).
\end{aligned}
$$

**(a)** $A_{{\rm sel},p}\in\mathcal A^\circ_{\rm gd}$, $V_N=\Theta(N^{-41/2})$ and $\mathbb E(\mu_N-1)^2=\Theta(V_N/N^{p+3/4})$.

**(b)** With probability tending to $\lambda e^{-\lambda}\simeq0.359$, $\lambda=\sqrt{2/\pi}$, exactly one $v_j$ is nonzero. Then in real arithmetic $G=x_{0j}D$ and $h_{0i}=D_i^2(t_i^3-(x_{0j}-u_i)^2)_+$. One fresh number reaches every coordinate with typical half-width $N^{-3/4}$.

**(c)** An advice-free estimator attains each order $k\ge1$. The constant $1$ attains every order $k<p$.

**(d)** For some $c>0$ and all large $N$, every [[FORWARD-PASS_FORM|forward-pass form]] with at most $cN^{p+3/4}$ passes has error at least $c\mathbb E(\mu_N-1)^2$, ruling out order $p$ at that pass count. For $p=0$ coefficients are arbitrary. For $p\ge1$ assume $\sum_{r=1}^R|c_r|\le N^C$ almost surely for fixed $C$. The unrestricted case remains open.

# PROOF

Use $z$ for the initial draw and $z^+$ for its trained value in this proof. The derivative $z/N$ gives the stated update, with rate zero allowed at $N=1$. Absolute value and minimum expand into maxima and rational operations. No scalar variable is read in inference or loss.

## Selection and the conditional mean

First take independent standard normal entries and real arithmetic. Write $K=\#\{i:v_i>0\}$. Since $Nt_i^2\le z_i^2$ and $Nt_i^2\to z_i^2$ for fixed $z_i$, dominated convergence gives $N\Pr(v_i>0)\to\sqrt{2/\pi}$. Independence yields (b). On the single active index event substitution gives the displayed formula. At an inactive coordinate $\sqrt N t_i$ converges in distribution to the absolute standard normal even conditioning on another specified active index, giving the half-width.

Write the unclamped output as $1+T$. Condition on $z,r,u,M$ and put $H=\mathbb E_{x_0}h_0h_0^\top$, $H_0=H$, $H_\ell=I$ for $\ell\ge1$. Branch independence gives

$$
\mathbb E_x T=\frac1N\sum_{j=1}^N\prod_{\ell=0}^p
(\bar C_\ell H_\ell\bar A_\ell^\top\bar B_\ell^\top)_{jj}.
$$

For inputs $x,x'$ sharing weights, independent $C_\ell$ rows eliminate unequal final row indices in the product. Each surviving branch contributes $(h_\ell^\top h_\ell'/N)^2$, once from $C_\ell$ and once from $B_\ell,A_\ell$ since $\mathbb E\bar A_\ell^\top\bar A_\ell=I$. The row average supplies $N^{-1}$. Using $\mathbb E\|x_\ell\|^4=N(N+2)$ and $\mathbb E(x_\ell^\top x_\ell')^2=N$ on ordinary branches,

$$
\mathbb ET^2=N^{-3}(1+2/N)^p\mathbb E\|h_0\|^4,\qquad
\mathbb E(\mathbb E_x T)^2=N^{-3-p}\mathbb E\|H\|_F^2.
$$

## Upper bounds for all supports

Write $h=h_0$. All fixed moments of $K$ and $R_v=\sum_j Nv_j$ are bounded. Indeed $Nv_j\le z_j^2$ and activation needs $|r_j|\le z_j^2/N$, so $\mathbb E(Nv_j)^a=O_a(1/N)$ for integers $a\ge1$. Expand powers by distinct indices and use independence, also for $K$. Given $v$, $N^{3/2}D_i$ is Gaussian of standard deviation at most $R_v$. Thus

$$
0\le h_i\le N^{-9/2}F_i,\qquad F_i=|z_i|^3(N^{3/2}D_i)^2
$$

with bounded fixed moments. Given $z,r,M,x_0$, distinct active indices require independent $u_i$ in intervals of length $2t_i^{3/2}$, with probability $\le CN^{-3/4}|z_i|^{3/2}$ each. When $D_i=0$ activation is impossible. In $\sum_{i,j}h_i^2h_j^2$ terms with $a=1,2$ distinct indices cost $O(N^{-18-3a/4})$ by Hölder. Summing $O(N^a)$ terms yields $O(N^{-35/2})$.

For $\|H\|_F^2=\mathbb E_{x_0,x_0'}(h^\top h')^2$, simultaneous activation at one index requires $|G_i(x_0)-G_i(x'_0)|\le2|D_i|t_i^{3/2}$. Given upstream variables the difference has variance $2N^{-1}\sum_j M_{ij}^2v_j^2\ge2D_i^2/K$ by Cauchy–Schwarz for $K>0$. After bounding the $u$ intervals uniformly, this adds a factor at most $C\sqrt K t_i^{3/2}$. The amplitudes are independent of both draws conditional on upstream weights. Terms are $O(N^{-18-3(a+1)/4})$, yielding $O(N^{-73/4})$.

Condition on all $h_\ell,A_\ell$. Final row products are independent and centred over the other matrices. In moment $2a$, only tuples with at most $a$ distinct rows contribute. Gaussian moments followed by averaging $A_\ell$ give

$$
\mathbb E|T|^{2a}\le C_{a,p}N^{-a}\prod_\ell\mathbb E(\|h_\ell\|/\sqrt N)^{4a}=O_{a,p}(N^{-a}).
$$

Taking arbitrarily large $a$ on $|T|\ge1$ makes clamping negligible in $L^2$.

## Disjoint groups and lower bounds

With positive probability bounded away from zero a unique active $j_*$ has $c/N\le v_{j_*}\le C/N$. Require $1\le|z_{j_*}|\le2$, $|r_{j_*}|\le1/(8N)$ and all others inactive, then sum over $j_*$. Other indices remain independently conditioned on inactivity.

Put $\epsilon=N^{-3/4}$. In $[-1,1]$ choose $J=\lfloor c_1N^{3/4}\rfloor$ centres separated by $6\epsilon$ for small $c_1$. At centre $b_g$ take indices $i\ne j_*$ with

$$
\epsilon\le t_i^{3/2}\le2\epsilon,\qquad
1\le|M_{ij_*}|\le2,\qquad |u_i-b_g|\le\epsilon/4.
$$

Each success probability is at least $c_3\epsilon$. Binomial tails and a union bound give every group size at least $c_2N^{1/4}$ with high probability. Within $\epsilon/4$ of a centre the common draw makes all its $h_i\ge c_4N^{-9/2}$. The union of inner intervals has probability bounded below, giving the matching fourth-moment bound. Distinct groups have disjoint full supports. Compress $H$ to their normalised indicators. Its compression is diagonal with entries at least

$$
c_5N^{1/4}(N^{-9/2})^2N^{-3/4}=c_5N^{-19/2}=\lambda_*.
$$

Thus $J$ eigenvalues reach this scale, giving the matching Frobenius bound. The identities above yield $\mathbb ET^2=\Theta(N^{-41/2})$ and $S_p=\mathbb E(\mu_N-1)^2=\Theta(N^{-85/4-p})$ after transfer. Subtract the smaller term to obtain $V_N$. The order-$p$ allowance divided by $S_p$ is $O((1+\log N)^cN^{-1/4})$. Below order $p$, returning one suffices.

## Transfer and regularity

Couple all entries as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Gaussian tails up to a grid shift and a cell give uniformly bounded fixed moments. On success all inputs are $O(\sqrt b)$ and the polynomial training derivative and fixed-depth instructions amplify errors by only $N^{O(1)}$. No intermediate clamp is reached for large $N$. On failure use Hölder with polynomial moments. Exact and discrete quantities agree in each fixed $L^a$ up to every inverse power. Jensen transfers conditional means by integrating coupled fresh inputs at fixed training inputs. For support changes $|r_i|$ must lie negligibly close to $t_i^2$, controlled by its bounded density conditional on $z_i$.

The same bounds control every written scalar and vector entry. For normalised matrix products condition on $h_\ell$ and use moments of $\|h_\ell\|/\sqrt N$, then branch independence. Dense templates cost at least quadratic size and print linearly.

To check positive noise at finite widths use initial $z_i=3$ for $N\ge2$, $z_1=1$ for $N=1$, $r=u=0$, all matrices and ordinary inputs ones. These have positive mass. Midpoint indices $8,13$ give $0,1$ at $b=1$, and $32768,55138,65447$ give $0,1,3$ at $b=4$. For $b\ge9$ the intervals contain many midpoints.

Square before multiplying by $1/2$. Downward rounding gives gradient at most $3/N$, hence $t_i\ge\min(1,3\lfloor\sqrt N\rfloor/N)$ for $N\ge2$. All-one $x_0$ gives $G=D$, $h_0=0$ and output at most one. For zero $x_0$ the rounded $t$ equals one through width six and normalised all-one products reach one. At width seven $t_i=0.890625$, $v_i>0.72$, $D_i>1.8$ and both downstream factors exceed one. Ordinary branches cannot decrease the witness.

For $N\ge8$ write $\xi=2^{-b}\le N^{-4}$. Then $t_i\ge2/\sqrt N$, $v_i\ge15/(4N)$. At the small lower bounds a normalised all-one product on constant $a\ge0$ gives at least $(7/8)\sqrt N a-N\xi$, allowing for scale and product rounding. Hence $D_i\ge2/\sqrt N$. Rounding $D_i^2t_i^3$ loses at most $4\xi$ there, giving $h_{0i}\ge30N^{-5/2}$, $(\bar C_0h_0)_i\ge25N^{-2}$ and $(\bar B_0\bar A_0h_0)_i\ge20N^{-3/2}$. Their product exceeds $400N^{-7/2}$ after rounding. The final mean exceeds one since $2N\xi<400N^{-7/2}$, using $\xi\le N^{-5}$ from width sixteen onward. Monotonicity permits lower-bound tests even with larger saturated values. Hence $V_N>0$ at every width.

## Computing the mean at positive orders

Form the Gram matrix of rows $w_i$ of $\bar M\operatorname{diag}(v)$ by one square product. For independent standard normals $Z,Z'$ represent $(G_i,G_j)=(\sigma Z,\tau Z+\nu Z')$ where $\sigma=\|w_i\|$, $\tau=\langle w_i,w_j\rangle/\sigma$ and $\nu=\sqrt{\|w_j\|^2-\tau^2}$. For $\sigma=0$ set $H_{ij}=0$. Otherwise with $b_i=u_iD_i$, $l_i=|D_i|t_i^{3/2}$ integrate

$$
(l_i^2-(\sigma Z-b_i)^2)_+(l_j^2-(\tau Z+\nu Z'-b_j)^2)_+
$$

against the normal density. Truncate to $[-R,R]^2$ with $R=\lceil C\sqrt{1+\log N}\rceil$. Polynomial amplitude bounds and Gaussian tails give arbitrary fixed inverse-polynomial precision. Exact dyadic model values give rational Gram entries with polylogarithmic bit lengths. Nonzero denominators and radicands are at least $2^{-\operatorname{polylog}N}$, permitting exact zero tests and bisection.

Round coefficients to fine dyadics before finding intersections. Uniform integrand error is polynomial times coefficient error regardless of intersection angles. Intersect the square with four half-planes, handling zero slopes, empty and lower-dimensional cases directly. Compute vertices rationally and triangulate. Use the degree-$O_C(1+\log N)$ Taylor polynomial in $-(Z^2+Z'^2)/2$ for the density. Affine substitution reduces integration to $\int_{x,y\ge0,\ x+y\le1}x^iy^j\,dx\,dy=i!j!/(i+j+2)!$.

All $N^2$ integrals cost $\widetilde O(N^2)$ after the Gram product. The mean contraction uses constantly many square products. Choose inverse-polynomial accuracy for the requested order including amplification, then clamp and encode. Print the bounded geometric cases as Boolean branches. The product algorithm of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] with slack $\delta/2$ yields total $O_{p,\delta}(N^{9/4+\delta})$ time and size. Take $\delta<3/4$ since $t_I=\Omega(N^2)$ and use [[SAMPLING_THEN_ENUMERATION|Theorem 5]] below threshold.

## Rank bound and rounding

Use the real unclamped conditional shift on the actual discrete model with continuous fresh Gaussians as target, incurring negligible $L^2$ error. Fix upstream training and write $s=p+1$. For each downstream block $A,B,C$ take orthonormal products of one centred standardised entry from each of its $s$ matrices. Project onto products across blocks. Bessel bounds coefficient energy by conditional second moment. Projection acts separately on the blocks.

The group event persists with constant probability by negligible Frobenius perturbation of $H$. Project the first input indices in $A,C$ onto $J$ eigenvectors with $\lambda_j\ge\lambda_*$. Multiply one side by $\lambda_*/\lambda_j$, a contraction. Writing $\sigma_b$ for the standard deviation of $\gamma_b$, the transformed tensor is

$$
\alpha\sum_{i=1}^{N^s}\sum_{j=1}^N\sum_{h=1}^{N^pJ}
e^A_{ih}\otimes e^B_{ij}\otimes e^C_{jh},
\qquad \alpha=N^{-1-3s/2}\sigma_b^{3s}\lambda_*.
$$

Here $i$ lists intermediate rows, $j$ the output row and $h$ restricted inputs. Across $A$ versus $(B,C)$ distinct rows have disjoint supports of $N$ entries. The $N^{s+p}J$ singular values equal $\sqrt N|\alpha|$ and have squared sum $\Theta(S_p)$ since $\sigma_b\to1$.

A real unclamped pass minus one is

$$
N^{-1-3s/2}\sum_{i_0,\ldots,i_p}
\left(\prod_\ell(A_\ell h_\ell)_{i_\ell}\right)
\sum_{j=1}^N\left(\prod_\ell(B_\ell)_{ji_\ell}\right)
\left(\prod_\ell(C_\ell h_\ell)_j\right).
$$

Each tuple separates the blocks. Rank is at most $N^s$ after projection and the constant vanishes. Fix the independent coins. For $R\le N^pJ/2$ the total rank is at most half the target rank. Eckart–Young leaves at least half the energy. Average over the event and coins.

For fixed fresh bit strings the Gaussian values are $O(\sqrt b)$. [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] gives uniform pre-clamp error $N^{O(1)}2^{-b}$. Repeat the even-moment argument with deterministic ordinary inputs of normalised norm $O(\sqrt b)$ and $h_{0i}\le D_i^2t_i^3$. Then $\mathbb E|T|^{2a}\le C_{a,p}N^{-a}b^{2ap}$, also up to negligible transfer errors on discrete weights. Arbitrarily large $a$ controls the clamp. The triangle inequality gives negligible error for the combination when $\sum_r|c_r|\le N^C$. This proves the stated lower bound there. Rounding can change rank, so the argument leaves unbounded coefficients unresolved for $p\ge1$.

For $p=0$ use the groups directly on the discrete model with slack. A selected value farther than $5\epsilon/2$ from $b_g$ gives $D_i^2(t_i^3-(x_{0j_*}-u_i)^2)\le-c'N^{-9/2}$ on that group. Rounding is smaller than the margin, so its printed activations are exactly zero. Enlarged intervals are disjoint and one pass uses columns from at most one group. With upstream weights and coins fixed, the prediction is independent of $A_0$ columns in every missed group. Those coefficients vanish regardless of pass coefficients. Compress $H$ to missed group indicators. For $R\le J/2$ the target energy there is at least $N^{-5}\sigma_b^6N^2(J-R)\lambda_*^2=\Omega(S_0)$. Average and absorb only the target error.

# RELATION TO MOTIVATION

At $p\ge1$ this family attains every order. The pass lower bound alone allows batching. Square batches give dense-product exponent $p+2$, and one rectangular batch gives $p+7/4+1/(4p+3)<p+2$ by [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular multiplication]]. For $p=0$ see [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]]. [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] separates order $k$ from forward passes at every order with one dense layer.

The tuned rate is not needed for the small scale. One step at the plain rate $N$ makes a small vector and single-coordinate selection, and its scale carries a common random factor ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). Here $z^+$ has the deterministic factor $\lfloor\sqrt N\rfloor/N$, so the number of effective values of the fresh number concentrates.

For $p=0$ the reported simulations put $N^{3/4}\mathbb E[\|H\|_F^2\mid K=1]/\mathbb E[\|h_0\|^4\mid K=1]$ between $3.28$ and $3.52$ for widths $256$ to $65{,}536$. In 400 trials per width at $256,1024$ the frequency of $K=1$ was $0.33$ to $0.36$. The ratio checks only single-coordinate selection.

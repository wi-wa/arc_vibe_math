# STATEMENT

**Theorem 13.** **(a)** Suppose that at $q(N)=N$ an algorithm for the [[GAUSSIAN_TRACE_PROBLEM|Gaussian trace problem]] costs at most $N^2(1+\ln N)^K$ and has error at most $K(1+\ln N)^KN^{-1/2}$ for all sufficiently large $N$. Then $A_{{\rm sel},0}$ from [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] has an advice-free estimator mechanistic to order zero.

**(b)** If this architecture has a pair mechanistic to order zero, then for $q(N)=\max(1,\lfloor\lceil N^{3/4}\rceil/8\rfloor)$ there are $K$ and a trace algorithm with, for all sufficiently large $N$, cost at most $N^2(1+\ln N)^K$ and error at most $K(1+\ln N)^K N^{-1/4}$.

# PROOF

Use [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] at $p=0$ and drop branch subscripts. Write $K$ locally for the active count, $\epsilon=N^{-3/4}$ and $\widetilde O$ for powers of $1+\log N$. Trace bounds apply for sufficiently large $N$. The signed target $R_q=\operatorname{tr}(BXZ^\top)/(N\sqrt q)$ has second moment $1+o(1)$. Clip estimates to $[-N^5,N^5]$ before rescaling, which covers the discrete target for large $N$.

## Only one active coordinate matters

Changing the mean to $1+\mathbf1_{\{K=1\}}\mathbb E_xT$ costs $\widetilde O(V_N/N)$ in squared error. By the moment identity in [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] it suffices to bound $\mathbb E[\mathbf1_{\{K\ge2\}}\|H\|_F^2]$ by $\widetilde O(N^{-37/2})$, since $K=0$ gives zero. Diagonal terms already cost $O(N\cdot N^{-18-6/4})$. For distinct $i,j$ restrict $K$ and absolute Gaussian weights to $(1+\log N)^2$, losing negligible tails by binomial and Gaussian bounds and the moment estimates. Four amplitudes cost $\widetilde O(N^{-18})$ and two independent $u$ intervals cost $\widetilde O(\epsilon^2)$ conditional on both draws.

Put $q_a=Nv_a$, $L_i(x)=\sum_a M_{ia}q_a x_a$, $D_i'=L_i(\mathbf1)$. Both rows $l=i,j$ require

$$
|L_l(x-x')|\le2t_l^{3/2}|D_l'|.
$$

One row costs $\widetilde O(\epsilon)$. Let $\alpha,\beta$ index the two largest $q_a$, breaking ties by index. Except with probability $O(N^{-1/4})$ on $K\ge2$,

$$
q_\beta\ge N^{-1/4},\qquad
|M_{i\alpha}M_{j\beta}-M_{i\beta}M_{j\alpha}|\ge N^{-1/4}.
$$

For the first exception condition on $z$ and union-bound $0<q_a<N^{-1/4}$ by the bounded density of $|r_a|$. For the second, conditional on one two-dimensional Gaussian row the determinant is normal with standard deviation its length, whose reciprocal has finite mean. These exceptions precede $x,x',u$, so one row still costs $\widetilde O(\epsilon)$ there.

Elsewhere condition on differences outside $\alpha,\beta$. The allowed parallelogram has probability at most $\widetilde O(\epsilon^2 q_\alpha^2/(q_\alpha q_\beta N^{-1/4}))=\widetilde O(N^{-1})$ since $|D_l'|\le\widetilde O(q_\alpha)$. The exceptional contribution is also $\widetilde O(\epsilon N^{-1/4})$. Summing gives $\widetilde O(N^{2-18-3/2-1})$ as claimed. The coupling in [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] transfers the indicator and target.

## From the square trace to the selector

Return one when $K\ne1$. When $K=1$, $h_i(x)=D_i^2(t_i^3-(x-u_i)^2)_+$ and the target shift is $N^{-5/2}\operatorname{tr}(BAHC^\top)$. With negligible failure $\|H\|_{\rm op}\le L/2$ for $L=N^{-19/2}(1+\lceil\log_2N\rceil)^c$ with large fixed $c$. Heights are $\widetilde O(N^{-9/2})$, half-widths $\widetilde O(N^{-3/4})$, and each interval meets at most $\widetilde O(N^{1/4})$ others by conditioning on its centre and using binomial tails. Entries are $\widetilde O(N^{-9-3/4})$. Bound by the maximum absolute row sum. The coupled grid allows negligible enlargement. Compute all $N^2$ integrals with slack and reject large sums so $P=H/L$ has norm at most $3/4$ on acceptance.

To multiply a row $a$ by $H$ in $\widetilde O(N)$, sort the $2N$ endpoints and maintain the three coefficients of $g(x)=\sum_i a_i h_i(x)$ by adding and removing quadratics. Accumulate $\int_{-\infty}^y x^j g(x)\phi(x)\,dx$ at endpoints for $j=0,1,2$. Subtract endpoint values and combine with each bump’s coefficients. Gaussian moments through degree four follow by integration by parts.

With independent standard Gaussian matrices form $A_\pm=G\sqrt{I-P^2}\pm AP$. Given upstream variables each is standard Gaussian independent of $B,C$ since $(I-P^2)+P^2=I$. The half-difference of square trace targets multiplied by $L/N$ equals the shift. Its rescaled error is

$$
(L/N)^2\widetilde O(N^{-1/2})=\widetilde O(N^{-43/2})=\widetilde O(V_N/N).
$$

Rejections cost negligible error by the moment bounds. The square-root series converges geometrically for $0\le z\le9/16$. Apply $O(b)$ powers of $P$ by the scan for any fixed exponential precision in $b$, at $\widetilde O(N^2)$ total cost. Add one, clamp and switch at the order threshold as in [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]].

## From a pair to the rectangular trace

At the order-zero threshold training, advice, inference and estimation together cost $\widetilde O(N^2)$. Generate upstream weights and disjoint groups as in [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]. Let $Q$ contain their normalised indicators, $P=QQ^\top$ and $Q^\top HQ=\operatorname{diag}(\lambda_j)$ with $\lambda_j\ge\lambda_*=c_5N^{-19/2}$. Use discrete upstream weights and continuous fresh inputs. For standard Gaussian auxiliaries $G_A,G_C$ of shape $N\times N$ and $U$ of shape $N\times J$, take $D=\operatorname{diag}(\lambda_*/\lambda_j)$ and signs $s,t=\pm1$. Form

$$
A_s=G_A(I-P)+sXQ^\top,\qquad
C_t=G_C(I-P)+(U\sqrt{I-D^2}+tZD)Q^\top.
$$

For each sign pair $A_s,B,C_t$ are independent standard Gaussian matrices by orthogonality. Reuse auxiliaries across all four runs. Weight the four real proxy means by $st/4$. Only the term containing both $X,Z$ survives. Since $Q^\top HQD=\lambda_*I$, it equals

$$
N^{-5/2}\lambda_*\operatorname{tr}(BXZ^\top)=N^{-3/2}\lambda_*\sqrt J\,R_J.
$$

The squared multiplier is $\Theta(N^{-85/4})$. Cauchy–Schwarz bounds the signed average error by the average of the errors. Conditioning on successful selection costs a constant. Division converts $\widetilde O(N^{-43/2})$ to $\widetilde O(N^{-1/4})$.

## Implementing both reductions on bits

Use $L_0=\lceil N^{3/4}\rceil$, $J=\max(1,\lfloor L_0/8\rfloor)$ and centres $8j/L_0$. Use the group tests of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] including $c/N\le v_{j_*}\le C/N$ with fixed rational slack. Choose exactly $\lfloor c_2N^{1/4}\rfloor$ indices per group for sufficiently small $c_2$. Clear rational powers by integer powers of nonnegative quantities. Narrower real intervals preserve constant success probability. Use the first success among $O(\log N)$ independent upstream tapes, giving the conditional law independently of benchmark inputs. Return zero on failure of probability $O(N^{-10})$.

Compute $H_{ij}$ by integrating two quadratics on their common interval, then $\lambda_j$ by dividing within-group sums by group size. This costs $\widetilde O(N^2)$. Take $\lambda_*$ at most half the guaranteed bound. Multiplication by $Q,Q^\top$ takes $\widetilde O(N)$ per row via sorting, segmented summation and copying back. Bitonic networks also implement endpoint scans and grouping.

For potentially discontinuous bit predictors, perturb each transformed $\gamma_b$ entry by independent uniform noise within half a grid step. The result differs from a standard normal by $O(2^{-b})$ in total variation. Cell averaging a genuine normal costs at most the mesh times $\int|\phi'|$ in $L^1$ plus tails. Midpoint sampling changes each mass by at most $2\cdot2^{-4b}$ over $O(2^{2b})$ cells. Couple to exact normals and use $20b$ random digits for noise, leaving error below $2^{-19b}$ on success. Do the same for auxiliaries.

Use guard bits for $2^{-10b}$ absolute transformation error on the Gaussian bounds. Endpoint perturbations cost at most polynomial amplification and contraction powers accumulate errors additively. Evaluate normal CDFs on $O(\sqrt b)$ intervals with $O(b)$ series terms as in [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]]. Recover the tape $\lfloor2^{4b}\Phi(a)\rfloor$ of each resulting normal. Ideal tapes are uniform and boundary crossing costs $O(2^{-6b})$ per entry apart from coupling failures. Feed tapes to the square sampler in (a) and to the original training and explainer circuits in (b), restoring all intermediate training nodes.

A union bound makes mismatches negligible. On success inputs agree exactly and polynomial targets change negligibly. On failure rescaled outputs are polynomially bounded and targets have polynomial fourth moments. Only correct marginals are required by Cauchy–Schwarz. The discrete and continuous traces agree up to negligible $L^2$ error. Printing and evaluation both cost $\widetilde O(N^2)$.

# RELATION TO MOTIVATION

The reductions differ in dimension and accuracy. Exact arithmetic exponents are $9/4$ for the square case and $25/12$ for $q\asymp N^{3/4}$ by [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|square]] and [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular multiplication]]. [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] concerns approximation.

**The margin in (b).** The proof of (b) turns a pair at the order-zero budget with error $a_N$ into a trace algorithm at dimension $q$ with error at most $a_N/\theta_N$ plus a negligible term. Here $\theta_N$ is the success probability of the selection times the squared multiplier, and $\theta_N\asymp\mathbb E(\mu_N-1)^2\asymp N^{-85/4}$. By [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]], a pair with $a_N\le(1-(1+\ln N)^{-C})\theta_N$ for infinitely many $N$, with $C$ fixed, already refutes Conjecture 5. Amplification reaches only inverse-polylogarithmic accuracy and keeps $q$ fixed. So the gap between accuracy $N^{-1/2}$ at $q=N$ in (a) and $N^{-1/4}$ at $q\asymp N^{3/4}$ in (b) remains.

**Open variant without training.** With a scalar operand, $a=\operatorname{mean}(u\odot u)-1$ has scale $N^{-1/2}$. A wide program can compare a fresh scalar $s$ with weights $u'$ through windows of that width. Two weight matrices and a cube may behave like an average of $\sqrt N$ unrelated passes. The narrower choice $(|a|^3-(s-u')^2)_+$ and the selector readout might reproduce [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] and these reductions without training. This remains heuristic. Width $N^{-1/2}$ would leave about $\sqrt N$ groups and arithmetic exponent two.

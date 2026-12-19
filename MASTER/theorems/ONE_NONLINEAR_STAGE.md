# STATEMENT

**Theorem 40.** Consider $A\in\mathcal A_{\rm gd}$ and the subprogram consisting of all live square products in inference and all their ancestors. Suppose that, with the trained weights held fixed, this subprogram can be computed as follows.

1. Compute polynomial expressions in the fresh entries by the operations of [[WIDE_ARCHITECTURE|Definition 16]] with all maxima at this stage depending on model data only.
2. Form any fixed number of vector or scalar quantities whose individual entries are fixed-size expressions in entries from stage 1, allowing sums, products and maxima. Each such expression uses at most a fixed number of individual stage 1 entries.
3. Continue by polynomial computations as in stage 1, also using stage 2 outputs. This includes arbitrary reuse of earlier data.

The rest of the inference program is unrestricted. Then $A$ satisfies [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] without advice.

The hypothesis is on the computations before and including the live square products. It permits, for example, two dense layers acting on a fresh Gaussian vector, with an arbitrary clipped ReLU between them, followed by arbitrary nonlinear operations without further live square products. The first matrix may be fresh, trained or used again in the second layer. The preactivation of each maximum can involve all the fresh variables. Multiple polynomial dense layers are allowed on either side.

The same conclusion holds with an arbitrary number of scalar maxima anywhere in the fixed inference program. The structural hypothesis is imposed after replacing every scalar maximum by a choice of one of its operands. In testing the hypothesis, include all square products of the original live subprogram and the ancestors needed to compute the operands of each replaced maximum. It suffices that every such choice satisfies the hypothesis, even with different stage decompositions for different choices.

# PROOF

## A general grid estimator

Assume there is a live square product, so $t_I\gtrsim_A N^2$ by [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Otherwise use [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]]. Throughout, $W$ is the model actually obtained by training. Let $d=O_A(N^2)$ be the number of fresh Gaussian entries. Use a real surrogate $F_W(x)$ with $x$ standard Gaussian in $\mathbb R^d$, real inference operations and the same output clamp as the circuit. By [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]], its mean differs from the true conditional mean by a negligible amount in $L^2$, and
$$
\mathbb E_W\operatorname{Var}_x F_W\le 2V_N
$$
at all large widths. All negligible errors here are smaller than every inverse polynomial. Missing model bits can be treated as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Only inference is changed.

Let $d_0\ge1$ bound the total degree in the fresh entries of all stage 1 expressions. It depends only on the program. Set $r=2d_0+1$ and
$$
n=2^{\lceil (k+1)\log_2(N)/r\rceil},\qquad L=n^r\asymp_{r} N^{k+1}.
$$
The ceiling is computable by integer comparisons. Apply [[GAUSSIAN_GRID_CUBATURE|Lemma 67]] with this $r$ and $D=\lceil C_r(1+\log_2 n)\rceil$ large enough for (4) there. Use its independent Gaussian tables $U_e$ on pairs of indices. Denote all its coefficient vectors, including all sign choices, by $\rho$ and their weights by $w_\rho$. Thus $\sum_\rho w_\rho=1$, $\sum_\rho |w_\rho|\le\mathrm{polylog}(2N)$ and $\|\rho\|_2=1$. For a function $f$ set
$$
B(f)=L^{-1}\sum_{a\in[n]^r}\sum_\rho w_\rho f(x_{a,\rho}),\qquad
x_{a,\rho}=\sum_{e\in E}\rho_e U_e(a|_e).
$$
Each $x_{a,\rho}$ is a standard Gaussian vector.

Let $p$ be as in the cubature lemma. Write $P$ for the nonconstant Hermite degrees through $2p$ of $F_W$, using orthonormal multivariate Hermites $H_\alpha$. There are $h\le N^{C_A}$ coefficients. From an independent batch of $M$ standard Gaussian vectors estimate each coefficient by the sample average of $H_\alpha(x) F_W(x)$, giving a polynomial $\widehat P$ of mean zero. The boundedness of $F_W$ gives
$$
\mathbb E\|\widehat P-P\|_2^2\le 4h/M.
$$
Take $M=\lceil n^{r-2} N^{C_1}\rceil$ with $C_1$ fixed so that $4h/M\le V_N n^{2-r}$, by [[REGULAR|Definition 18]]. It costs $n^{r-2}N^{O_A(1)}$ up to logarithms to form all these estimates even by direct computation.

The ideal answer is $B(F_W)-B(\widehat P)$. For $R=F_W-\mathbb E_xF_W-P$, the final estimate of [[GAUSSIAN_GRID_CUBATURE|Lemma 67]] gives
$$
\mathbb E B(R)^2\le \widetilde O(V_N/L).
$$
For fixed $W,\widehat P$, the cell kernels for $P-\widehat P$ are centered. Two cells agreeing in at most one coordinate use disjoint tables of random entries and have covariance zero. The fraction of ordered pairs of cells agreeing in at least two coordinates is at most $\binom r2/n^2$. For each such pair the covariance is at most $(\sum|w_\rho|)^2\|P-\widehat P\|_2^2$ in absolute value. Thus
$$
\mathbb E B(P-\widehat P)^2\le\widetilde O(V_N/L).
$$
This proves the required error bound for the ideal answer. The construction of the ideal answer to this point works for any bounded measurable $F_W$.

## Computing the polynomial correction

For fixed $r$ consider arrays
$$
 Y_j(a)=\sum_{\ell=1}^{m}\prod_{s=1}^r X_{j,s,\ell}(a|_{[r]\setminus\{s\}}),\qquad a\in[n]^r.
 \tag{1}
$$
For $m\le N^C$ and all sufficiently large $k$ depending on $C,r$, [[ASYMMETRIC_PRODUCTS|Lemma 68]] with $S=1,H_1=1,T=m$ computes $O_A(N)$ such arrays in $\widetilde O(Nn^r)$ time, circuit size and printing steps. Pad the output list to a multiple of $N$ and the inner lists with zeros. The side length $n$ exceeds the required $N^K$ once $k$ is large enough.

Any polynomial in $x_{a,\rho}$ of bounded degree with $N^{O_A(1)}$ monomials has a representation (1) with $m\le N^{C_2}$ for a fixed $C_2$. Indeed each monomial expands into boundedly many products of factors depending on individual pairs of grid coordinates. For every factor pick a coordinate outside that pair and assign it to that factor of (1). This uses $r\ge3$. Multiply assigned factors together and use the constant one where none were assigned. Compute the input arrays in $n^{r-1} N^{O_A(1)}$ operations. Thus for sufficiently large fixed $k$ we can compute $B(\widehat P)$ at the required cost by (1) with $C=C_2$. There are only polylogarithmically many $\rho$.

## A coarse evaluation of the whole grid

The idea is to present each stage 2 operation with a bounded number of values, each a sum of a bounded number of quantities involving fewer than $r$ grid indices. Quantize these summands separately. The quantized values have polynomially many settings, independently of $k$.

For fixed $\rho$, in every stage 1 expression substitute
$$
x=\sum_e t_e\rho_e U_e(a|_e)
$$
and keep the coefficients of the auxiliary variables $t_e$. There are only boundedly many monomials of degree at most $d_0$ in these variables. Each coefficient of $t^\beta$ involves only indices in $\bigcup_{e:\beta_e>0} e$, at most $2d_0<r$ indices. This follows instruction by instruction, including the matrix products, by ordinary polynomial addition and multiplication. Hence all coefficient tables can be precomputed in $n^{r-1}N^{O_A(1)}$ time. The value of the original stage 1 expression is the sum of these coefficients.

At the entrances to stage 2, round each coefficient separately to $c_1=C_3\lceil\log_2(N+1)\rceil$ fractional bits and clip to $[-N^{C_4},N^{C_4}]$. Use the resulting sums as the respective arguments to each local expression. The constants $C_3,C_4$ are fixed below. The number of possible settings of all the rounded coefficients for one such expression is $N^{O_A(1)}$. Expand its value as a sum over these settings of its computed value at the setting times a product of equality indicators for its coefficients. Each equality misses some grid index and therefore gives a factor as in (1). This expansion is exact on the rounded arguments, including at ties.

The other stage 1 quantities already have representations (1) by their polynomial expressions. Represent constants by one summand. In stage 3, addition concatenates lists, multiplication takes all pairs of summands and multiplies within the corresponding factors, and reductions or matrix products add at most $N$ terms after the multiplications. The fixed length implies that the number of summands remains at most $N^{C_5}$, where $C_5$ is independent of $k$. All tables can be prepared by direct evaluation on the corresponding $(r-1)$-index sets for $n^{r-1}N^{O_A(1)}$ cost.

Use (1) to materialize the $O_A(N)$ scalar and vector entries needed for the remaining instructions. A square matrix is never needed there since it could be read only by a square product. Run those instructions at $\widetilde O(N)$ per cell, and call the resulting value $\widetilde F_{a,\rho}$. The cost is $\widetilde O(NL)$ for all large $k$, by (1) with $C=C_5$ and since $n^{r-1}N^{O_A(1)}\le NL$ for such $k$. Denote the weighted grid average by $\widetilde B$.

## Correcting the grid itself

On polynomial boxes for $W$ and the Gaussian entries, the coefficient expansions are polynomially bounded and the fixed inference operations have polynomial Lipschitz bounds, by the argument of [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]. Use sufficiently large fixed $C_4$ to cover these boxes, then $C_3$ large enough that at each fixed $a,\rho$
$$
\mathbb E|F_W(x_{a,\rho})-\widetilde F_{a,\rho}|^2\le V_N/N.
\tag{2}
$$
The boxes can be chosen with negligible probability of failure by Gaussian tails and the polynomial bound for the trained model. The estimates in (2) are for a single cell, so neither constant needs to increase with $k$.

Draw $N^k$ independent uniform indices $a_j$ of the existing grid and output, before the final clamp,
$$
\widetilde B-B(\widehat P)+N^{-k}\sum_{j=1}^{N^k}\sum_\rho w_\rho
\big(F_W(x_{a_j,\rho})-\widetilde F_{a_j,\rho}\big).
$$
Conditionally on all the tables and coefficient estimates, the expectation is exactly the ideal answer. The extra squared error is bounded by $(\sum|w_\rho|)^2 V_N/N^{k+1}$ by (2) and Cauchy–Schwarz. No independence of rounding errors between cells is used. The coarse cell values can be obtained from the stored grid by sorting requests. Equivalently, compute them directly by propagating the bounded-size coefficient lists for the $t_e$ through stage 1 at those cells. Fine and coarse work at one chosen index is $\widetilde O(N^2)$.

## Precision and printing

To implement the argument, couple all independent Gaussian entries to $\gamma_b$ draws as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Approximate the square roots of the rational cubature nodes and all normalizations to $b$ fractional bits, using guard bits where necessary. Use exact dyadic operations for the expansions, including the fine evaluation, and the stated rounding rule for the coarse tables. In particular use the same coarse table in the grid and in the correction. First compare the finite-precision fine computation to the real ideal one. There are polynomially many random entries for fixed $k$, and on the common good event the errors are amplified by at most polynomial factors by fixed degree and fixed program length. The same bounds apply to the estimated Hermite coefficients, of fixed degree, and their evaluations. All weights have at most polylogarithmic bit length, and rational weighted sums over the polylogarithmic list can use a common denominator of polylogarithmic bit length. Thus the fine computation differs negligibly in squared error. Next use (2) directly between the finite fine and coarse computations, increasing $C_3$ if needed. This order of comparison avoids any assumption about separation from a coarse rounding threshold.

The private indices are uniform bit strings since $n$ is a power of two. Repeated access to tables uses sorting and copying, with only polylogarithmic overhead. All tables, lists, sums and approximations have fixed printed schedules. The total cost, including printing, is $\widetilde O(N^{k+2})$ for all sufficiently large $k$. Clamping cannot increase error relative to the target, and output rounding is negligible by regularity. Use [[SAMPLING_THEN_ENUMERATION|Theorem 5]] for smaller budgets and enlarge constants for finitely many small widths.

## Scalar maxima

Keep the model data and the Gaussian grid from the preceding construction. Choose the initial degree bound $d_0$ large enough for every replacement. There are at most $2^h$ replacements if there are $h$ scalar maxima, a constant. In each replacement compute and materialize the outputs of **all** live square products. The products at stage 1 are available by summing the stage 1 coefficients, and the remaining products are available by the same multiway products as the terminal quantities of stage 3. This still uses only $O_A(N)$ scalar entries per cell per replacement. For any one cell the fine values of the products of a given replacement, computed at its exact operands, differ from these stored values by $O(N^{-D})$ on polynomial boxes for any desired fixed $D$, by choosing the precision of stage 1 coefficient rounding sufficiently high. These bounds hold simultaneously over the constant number of replacements, and include errors at a tie by the Lipschitz estimate for a maximum.

For the per-cell computation run the original scalar and vector instructions in order. At a scalar maximum record which branch is actually selected in this computation, fixing any tie rule. At a square product use the stored output for any replacement extending the choices so far, for instance by setting all future choices to zero. Later choices cannot affect the exact value at this product. No evaluation of a live square product is required during this computation. The additional work is $\widetilde O(N)$ per cell.

Here is the precision check. Freeze the resulting complete list of choices in a cell. The executed computation agrees with the evaluation using these fixed choices and the stored product outputs, including when a future choice in a stored table differed from this final list. Thus it differs from the exact computation with those fixed choices by at most $N^{C_A-D}$ per entry on the boxes. To obtain this estimate, use the separate error bound at each stored output for the exact prefix, and propagate through all other instructions, whose Lipschitz constants and magnitudes on the resulting boxes are polynomial. In particular at each use of a stored product, its value differs by at most $N^{C'_A-D}$ from the true product **at the current computed operands**, by the operator norm bound and the prefix estimate. Now compare directly with the original program, taking the ordinary Lipschitz maximum at every scalar and vector maximum and allowing an additive error $N^{C'_A-D}$ at the products. This gives a polynomial multiple of $N^{-D}$ in final error without requiring that any branch choice agree with the exact program. Take $D$ large using [[REGULAR|Definition 18]], and clip as usual on the exceptional set.

This proves (2) for the extended class, so the same correction and error estimates apply.

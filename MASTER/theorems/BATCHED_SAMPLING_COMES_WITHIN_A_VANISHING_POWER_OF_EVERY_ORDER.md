# STATEMENT

**Theorem 25.** For an integer $k\ge1$ let

$$
\beta_k=\frac{k+1+\sqrt{(k+1)^2-1}}2,
$$

the root $\beta>1/2$ of $1+\beta+1/(4\beta)=k+2$, so that $k+1-\beta_k=1/(4\beta_k)$. Let $A\in\mathcal A_{\rm gd}$. Put $k_0=1$ if $A$ has a live square product as defined in [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]], and $k_0=P_A$ from that theorem otherwise. For every integer $k\ge k_0$ and every $\delta>0$ there are an advice-free estimator for $A$ and $K$ such that for every $N$ and every $m\ge K(1+\ln N)^KN^k$,

$$
a_{N,m}\le KV_NN^{-\beta_k+\delta}.
$$

At $m=\lceil K(1+\ln N)^KN^k\rceil$ the estimator prints and runs its circuit in $\widetilde O(N^kt_I)$ steps, the budget of [[MECHANISTIC_TO_ORDER_K|order k]].

# PROOF

Write $\nu$ for an error bounded by $O_s(N^{-s})$ for every $s$, and $\widetilde O$ for factors polynomial in $1+\ln N$. Without a live square product, $k\ge P_A$ and [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]] gives $a_{N,m}\le K(1+\ln N)^KV_N/N^{k+1}$ at these budgets. This is at most $K'V_NN^{-\beta_k+\delta}$ since $\beta_k<k+1$.

Assume a live square product and $k\ge1$. By the reduction in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]], $t_I\ge cN^2$. Its constructions apply to $A$ uniformly over the trained model, since the fixed number of steps bounds all model entries polynomially ([[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]]).

## Rectangular products

$\tau(\beta)=1+\beta+1/(4\beta)$ is increasing for $\beta>1/2$, and $\tau(\beta_k)=k+2$ with $\beta_k\ge\beta_1=1+\sqrt3/2>1$. Choose a rational $\beta=u/v$ with $\max(1,\beta_k-\delta)<\beta<\beta_k$, so $\tau(\beta)<k+2$, and fix $\delta'>0$ with $\tau(\beta)+\delta'<k+2$. By Theorem 1 of [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent]] at the shape $(\beta,1,1)$ and permutation symmetry, the exponent of multiplying an $n\times n$ by an $n\times n^\beta$ matrix over $\mathbb Q$ is $(2\beta+1)^2/(4\beta)=\tau(\beta)$.

Take $a=c_0^v$ for a large integer $c_0$, so $a^\beta=c_0^u$ is an integer. A circuit with $O(a^{\tau(\beta)+\delta'/4})$ gates for the shape $(a,a,a^\beta)$ yields a rational bilinear formula of rank $r_0\le a^{\tau(\beta)+\delta'/2}$, by the expansion in Theorem 8. For $n$ a power of $a$, form the block combinations of $a\times a$ and $a\times a^\beta$ block grids, recurse and combine. The work $\mathcal W(n)$ satisfies

$$
\mathcal W(n)\le r_0\mathcal W(n/a)+O_a(n^{1+\beta}),\qquad\mathcal W(n)=O\big(n^{\tau(\beta)+\delta'/2}\log n\big).
$$

Clearing denominators at each of the $O(\log n)$ linear stages and exact dyadic arithmetic cost polylogarithmic overhead, including indexing and printing, as in Theorem 8.

## Batching

Let $n_N$ be the least power of $a$ with $n_N\ge N$ and $L=n_N^\beta$, an integer with $N^\beta\le L\le a^\beta N^\beta$. Stack $L$ independent simulations of inference as the columns of $n_N\times L$ arrays, padding with zeros.

- Each live square product with a model matrix is one product of an $n_N\times n_N$ matrix with an $n_N\times L$ matrix, costing $\widetilde O(N^{\tau(\beta)+\delta'/2})$.
- For each fresh square matrix use the conditional Gaussian simulation of Theorem 8 separately in each column. Each call exposes one direction of an independent Gaussian remainder. Constantly many rank-one updates cost $\widetilde O(N)$ per call and column, also for transpose calls. The padding and precision errors per column are negligible as there, independently of $L$.
- All other operations are entrywise, means or row products on the columns and cost $\widetilde O(NL)=\widetilde O(N^{1+\beta})$.

The total is $\widetilde O(N^{\tau(\beta)+\delta'/2})\le N^{k+2}\le N^kt_I/c$ for large $N$. The columns are conditionally independent given the model. By the coupling of Theorem 8, the mean $\bar Y$ of the clipped column outputs satisfies

$$
|\mathbb E[\bar Y\mid W]-\mu_N(W)|=\nu,\qquad\mathbb E\operatorname{Var}(\bar Y\mid W)\le(V_N+\nu)/L.
$$

## Budget

For $m\ge K(1+\ln N)^KN^k$ with $K$ large, the batch fits the budget $\kappa mt_I$. Its error is at most $V_NN^{-\beta}+\nu\le2V_NN^{-\beta_k+\delta}$, since [[REGULAR|regularity]] gives $V_N\ge(N+1)^{-K_A}$. Clip, round and print uniformly as in Theorem 8. Below the threshold use [[SAMPLING_THEN_ENUMERATION|Theorem 5]], and cover finitely many widths by enlarging $K$.

# RELATION TO MOTIVATION

The third limitation of [[MECHANISTIC_TO_ORDER_K|Definition 14]] is that the criterion gives no rate between order thresholds. At order-$k$ budgets on all of $\mathcal A_{\rm gd}$, batching reaches error $V_NN^{-\beta_k+\delta}$. Order $k$ asks for $V_NN^{-(k+1)}$, and the gap $N^{1/(4\beta_k)}$ vanishes in the exponent as $k$ grows. For example $\beta_1=1+\sqrt3/2\approx1.87$ and $\beta_2=(3+\sqrt8)/2\approx2.91$. [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] and [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]] obtain only a small power at each budget.

This is the near result for [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]]. It supports a yes to [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] up to the vanishing gap. The rectangular exponent for $N^{k+1}$ columns is $k+2+1/(4k+4)$, above the budget exponent $k+2$. By [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]](b), on $A_{{\rm win},d}$ every forward-pass form with $L\le N^{k+1}$ passes and polynomially bounded coefficients has error at least $cV_N/L$. So there batching is optimal among forms with its number of passes, and closing the gap needs cheaper structured passes or estimators of another form.

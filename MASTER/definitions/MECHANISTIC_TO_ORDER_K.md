# Mechanistic to order $k$

Let $k\ge0$ be an integer. A [[EXPLAINER|pair]] for $A$ is mechanistic to order $k$ if some $K$ satisfies

$$
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{for every }N\text{ and }m\ge K(1+\ln N)^K N^k.
$$

$A$ is **mechanistic at every order** if for every $k$ some pair for $A$ is mechanistic to order $k$. It is **advice-free mechanistic at every order** if these pairs can be taken advice-free.

# RELATION TO MOTIVATION

The [[motivation|order criterion]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$. Order zero already asks for the accuracy of $N$ samples at the price of a few passes, up to logarithmic factors.

On $\mathcal A^\circ_{\rm wide}$, [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] retains diagrams through loop order $k$. For $k\ge1$ they contract in $O(N^{2+\lceil k/2\rceil})$ operations, improving on the budget exponent for $k\ge2$.

- [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s polynomial MLP result]] gives error $O(n^{-(k+1)})$ in time $O(n^{k+2})$ for $k\ge1$. The Wick expansion in [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s Theorem 5.15]] achieves relative error $O(n^{-(j+1)})$ at cost of order $n^j$ for Gaussian tensor contractions. [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] reaches orders zero and one for ReLU.
- Stacking $N$ vectors saves an exponent of $3/4$ on a dense product ([[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|square multiplication exponent]]). [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] separates the order budget from the number of passes for certain linear combinations. With few fresh scalars, quadrature can still attain the target.

[[TRANSFER_UNDER_DISTRIBUTION_SHIFT|Transfer to order $k$]] adds a reuse requirement. Compile the trained weights once before disclosure and meet the error bound separately on every test with its own noise. In the short version the decoder gets $\widetilde O(t_I)$ work per query at every order. The total-budget version permits $O(mt_I)$ combined work without this extra limit.

Five limitations matter.

1. Accuracy alone gives no structural test. Cheap passes and adaptation are allowed. Even a deterministic sampler could use low-order weight bits. See [[FORWARD-PASS_FORM|Definition 11]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]]. [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] instantiates this at every order: on one dense layer an estimator reaches order $k$ while forward-pass forms with polynomially bounded sums of absolute coefficients need about $N^{k+1}$ passes.
2. $N$ is intended as width. For arbitrary circuits use [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|error sums]].
3. The criterion gives no further rate between successive order thresholds and does not bound the error sum. On $\mathcal A_{\rm gd}$ and for large $k$, batching at order-$k$ budgets reaches error $V_NN^{-\beta_k+\delta}$, with exponent gap $1/(4\beta_k)+\delta$ ([[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]]).
4. One width cannot confirm the asymptotic statement. The slack pays for polylogarithmic bit costs, not arbitrary $N^{o(1)}$ factors.
5. The benchmark is $V_N$. A nearly constant mean may admit a constant estimator. A few fresh variables with many effective values can instead make order zero a matrix multiplication problem ([[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]]). On $\mathcal A^\circ_{\rm wide}$, $V_N$ has its natural scale ([[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE|Theorem 23]]).

For $k\ge1$ the faster contraction in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22(c)]] also gives exponent $\lfloor(k-1)/2\rfloor+1/4+\delta$ for every fixed $\delta>0$. A [proposed trained extension](../proposals/trained-estimator.md) addresses the loss of independent matrix entries after training.

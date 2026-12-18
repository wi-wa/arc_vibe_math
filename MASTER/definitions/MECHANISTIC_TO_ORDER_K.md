# Mechanistic to order $k$

Let $k\ge0$ be an integer. A [[EXPLAINER|pair]] for $A$ is mechanistic to order $k$ if some $K$ satisfies

$$
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{for every }N\text{ and }m\ge K(1+\ln N)^K N^k.
$$

# RELATION TO MOTIVATION

The third [[motivation|aim]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$. Order zero already asks for the accuracy of $N$ samples at the price of a few passes, up to logarithmic factors.

- [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.pdf|ARC’s polynomial MLP result]] gives error $O(n^{-(k+1)})$ in time $O(n^{k+2})$ for $k\ge1$. The Wick expansion in [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf|ARC’s Theorem 5.15]] achieves relative error $O(n^{-(j+1)})$ at cost of order $n^j$ for Gaussian tensor contractions. [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] reaches orders zero and one for ReLU.
- Stacking $N$ vectors saves an exponent of $3/4$ on a dense product ([[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.pdf|square multiplication exponent]]). [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] separates the order budget from the number of passes for certain linear combinations. With few fresh scalars, quadrature can still attain the target.

Five limitations matter.

1. Accuracy alone gives no structural test. Cheap passes and adaptation are allowed. Even a deterministic sampler could use low-order weight bits. See [[FORWARD-PASS_FORM|Definition 11]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Conjecture 2]].
2. $N$ is intended as width. For arbitrary circuits use [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|error sums]].
3. The criterion gives no further rate between successive order thresholds and does not bound the error sum.
4. One width cannot confirm the asymptotic statement. The slack pays for polylogarithmic bit costs, not arbitrary $N^{o(1)}$ factors.
5. The benchmark is $V_N$. A nearly constant mean may admit a constant estimator. A few fresh variables with many effective values can instead make order zero a matrix multiplication problem ([[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]]).

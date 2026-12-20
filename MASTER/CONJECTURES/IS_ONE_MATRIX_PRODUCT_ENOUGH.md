# STATEMENT

**Question 4.** Does every $A\in\mathcal A_{\rm gd}$ admit, for each integer $k\ge1$, a pair that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]?

# MOTIVATION

This asks whether $k_A\le1$ in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] for every trained wide network. Order one buys about $N$ forward passes. For dense networks the budget exponent is three and a [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.md|square matrix product]] has exponent $9/4$. Both [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s MLP result]] and the positive-order construction of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] start at order one.

**For yes.** In the selection family the fresh number enters through $H=\mathbb E h_0h_0^\top$. Computing $H$ and the later products costs $O_\delta(N^{9/4+\delta})$ for any fixed $\delta>0$. Taking $\delta<3/4$ leaves polynomial slack. More generally, batching comes within a vanishing power of every high order ([[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]]), and without live square products every order holds from an explicit order on ([[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]]).

For the one-example squared-loss update of both layers of a depth-one ReLU network, [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]] attains order one in $\widetilde O(N^2)$ work. Its decoder evaluates a quadratic form without constructing the full hidden covariance matrix.

Several cases admit advice-free estimators at every positive order. [[FIRST_DENSE_PRODUCT|Lemma 13]] and [[LOCAL_MAXIMA_AND_SELECTORS|Lemma 19]] cover structured inputs to dense products and local maxima. [[ADAPTIVE_SCALAR_REDUCTIONS|Lemma 21]] allows a scalar parameter computed from earlier stages. The same Gaussian draws can be reused after [[REUSING_CATEGORY_COUNTS#Reusing Gaussian draws|linear observations]], [[REUSING_CATEGORY_COUNTS#Reusing polynomial observations|polynomial observations]] or [[REUSING_CATEGORY_COUNTS|category counts]]. [[ALL_FIXED_BREAKPOINTS#Witness resampling|Witness resampling]] and [[ALL_FIXED_BREAKPOINTS|Lemma 28]] treat fixed breakpoints.

For repeated matrix queries, [[MOVING_SITE_PARTITIONS#Sparse queries|Sparse queries]] exploits permutation symmetry. [[MOVING_SITE_PARTITIONS|Lemma 39]] allows the symmetry classes to depend on fresh draws. [[DENSE_FEEDBACK_WITH_SITE_DATA#Freshly weighted directions|Freshly weighted directions]] and [[TRAINING_AND_FRESH_FACTORS|Lemma 42]] cover inputs with a fresh Gaussian factor, including one-step training with maxima in the loss and scalar operands.

**For no.** $A_{{\rm win},2}$ is a concrete candidate at order one (see [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]]). [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]] gives every order from two on without advice. At the order-one budget it reaches $\widetilde O(V_N N^{-1.90})$, leaving a gap of $0.10$ in the exponent. Its input takes $N^{\Gamma+o(1)}$ effective values with a random exponent $\Gamma$, and the heuristic in Conjecture 3 leaves the interval $\Gamma\in(\beta_1,2)$, where $\beta_1=1+\sqrt3/2$. That event has limiting probability about $0.0045$, and failure there for every pair would answer the question negatively. Sharp selection needs no tuned rate: one step at the plain rate $N$ gives the identities of Theorem 12(b) ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]).

Two fresh numbers might also drive selection. One selects coordinate $j$ with windows of width about $N^{-1}$, broadcasting column $j$ of a matrix. The second selects a window around values depending on that column. This might yield $N^{2-\varepsilon}$ effective inputs with nearly disjoint supports. After a product and ReLU, a second dense product has [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|rectangular exponent]]

$$
\tau(2-\varepsilon)=3-\varepsilon+\frac1{8-4\varepsilon},
$$

exceeding three when $0<\varepsilon<1-\sqrt3/2$. Order one would require recovering all but an $N^{-\varepsilon}$ fraction of the mean variation up to logarithmic factors. Whether this requires the full product for such structured inputs remains open.

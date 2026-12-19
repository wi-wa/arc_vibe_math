# Classes

- $\mathcal A_{\rm univ}$ contains all [[ADMISSIBLE|admissible architectures]].
- $\mathcal A_{\rm wide}$ contains all [[REGULAR|regular]] [[WIDE_ARCHITECTURE|wide architectures]].
- $\mathcal A_{\rm gd}$ contains all regular [[GRADIENT_ARCHITECTURE|gradient architectures]] with step count independent of $N$.

A wide or gradient architecture is **scalar-free** if no inference instruction uses a scalar operand and, when $n\ge1$, no loss instruction does either. Write $\mathcal A^\circ_{\rm wide}$ and $\mathcal A^\circ_{\rm gd}$ for the respective scalar-free subclasses.

For a scalar-free gradient architecture with $n\ge1$, put $\sigma=1$ if the loss is written by a vector mean and $\sigma=\frac12$ otherwise, and call $N^\sigma$ the **critical rate**. The architecture is **lazy** if $n=0$ or $\eta N^{-\sigma}\to0$. Write $\mathcal A^\circ_{\rm lazy}$ for the lazy members of $\mathcal A^\circ_{\rm gd}$.

Wide architectures are the gradient architectures with $n=0$, so

$$
\mathcal A^\circ_{\rm wide}\subseteq\mathcal A^\circ_{\rm lazy}\subseteq\mathcal A^\circ_{\rm gd}\subseteq\mathcal A_{\rm gd}\subseteq\mathcal A_{\rm univ},\qquad\mathcal A_{\rm wide}\subseteq\mathcal A_{\rm gd}.
$$

# RELATION TO MOTIVATION

[[motivation|M5 and M6]] motivate different classes. [[NO_POLYNOMIAL_ADVANTAGE_ON_ALL_CIRCUITS|Theorem 14]] limits claims for all circuits.

For [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]], only the final scalar matters. Fresh randomness enters through Gaussian vectors and matrices. Entrywise operations and Gaussian matrix products end in a mean or linear readout, as in [[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md|tensor programs]] and [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s MLPs]]. [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] gives the vector dichotomy.

**A ladder.** Each class has a theorem or a conjecture, and proven phenomena separate the classes.
- $\mathcal A^\circ_{\rm wide}$: every order without advice (Theorem 22), with noise of the natural scale ([[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE|Theorem 23]]).
- $\mathcal A^\circ_{\rm lazy}$: no small vectors for losses without a maximum ([[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]]). Every order holds when the loss has no maximum or the rate is $O(b^{-C})$ ([[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]]), and [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] asks for the remaining rates.
- $\mathcal A^\circ_{\rm gd}$: one step at the critical rate makes a small vector with a common random factor ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]), and a tuned rate gives sharp selection ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]).
- $\mathcal A_{\rm gd}$: batching comes within a vanishing power of every order ([[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]]). Without live square products every order holds from some order on ([[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]]). Two dense window layers reach every order from two on ([[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]]). [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] ask for more.
- $\mathcal A_{\rm univ}$: Theorem 14.

**Small scales.** Every known obstruction needs a small scale. Scalar operands, a tuned rate or the critical rate allow narrow windows, and a single fresh number can then simulate many unrelated passes. See [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] and [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] for the order-zero obstruction. Training computes scalars through terms of size $\eta N^{-\sigma}$ ([[GRADIENT_ARCHITECTURE|Definition 17]]). Below the critical rate these vanish and Theorem 11's dichotomy survives (Theorem 30).

**Why the critical rate.** At $\eta=N^\sigma$ one step moves every vector parameter by order one. Lazy training includes the kernel regime: a row-product loss at a constant rate moves the output by order one, while every vector parameter moves by $N^{-1/2}$.

**Why a fixed step count.** Training of length $t_T\ge N^{k+1}t_I$, up to logarithms, lets advice buy order $k$ ([[RELATIONS|Theorem 17]](d)). Every-order statements over a fixed number of steps are immune to this.

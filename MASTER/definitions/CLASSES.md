# Classes

- $\mathcal A_{\rm univ}$ contains all [[ADMISSIBLE|admissible architectures]].
- $\mathcal A_{\rm wide}$ contains all [[REGULAR|regular]] [[WIDE_ARCHITECTURE|wide architectures]].
- $\mathcal A_{\rm gd}$ contains all regular [[GRADIENT_ARCHITECTURE|gradient architectures]] with step count independent of $N$.

A wide or gradient architecture is **scalar-free** if no inference instruction uses a scalar operand and, in the gradient case, no loss instruction does either. Write $\mathcal A^\circ_{\rm wide}$ and $\mathcal A^\circ_{\rm gd}$ for the respective scalar-free subclasses.

# RELATION TO MOTIVATION

[[motivation|M5 and M6]] motivate different classes. [[NO_POLYNOMIAL_ADVANTAGE_ON_ALL_CIRCUITS|Theorem 14]] limits claims for all circuits.

For [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 1]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Conjecture 2]], only the final scalar matters. Fresh randomness enters through Gaussian vectors and matrices. Entrywise operations and Gaussian matrix products end in a mean or linear readout, as in [[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.pdf|tensor programs]] and [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.pdf|ARC’s MLPs]]. [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] gives the vector dichotomy.

[[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] concern all of $\mathcal A_{\rm gd}$, including wide architectures via a one-step loss independent of $w$. Scalar operands or a width-dependent learning rate allow narrow windows. A single fresh number can then simulate many unrelated passes ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]). See [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] and [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] for the order-zero obstruction.

# Classes

- $\mathcal A_{\rm univ}$ consists of all [[ADMISSIBLE|admissible architectures]].
- $\mathcal A_{\rm wide}$ consists of all [[REGULAR|regular]] [[WIDE_ARCHITECTURE|wide architectures]].
- $\mathcal A_{\rm gd}$ consists of all regular [[GRADIENT_ARCHITECTURE|gradient architectures]] with step count independent of $N$.

A wide or gradient architecture is **scalar-free** if no inference instruction reads a scalar variable and, when $n\ge1$, no loss instruction does either. Fixed rational coefficients are allowed. Write $\mathcal A^\circ_{\rm wide}$ and $\mathcal A^\circ_{\rm gd}$ for the respective scalar-free subclasses.

For a scalar-free gradient architecture with $n\ge1$, put $\sigma=1$ if the loss is written by a vector mean and $\sigma=\frac12$ otherwise, and call $N^\sigma$ the **critical rate**. The architecture is **lazy** if $n=0$ or $\eta N^{-\sigma}\to0$. Write $\mathcal A^\circ_{\rm lazy}$ for the lazy members of $\mathcal A^\circ_{\rm gd}$.

Wide architectures are the gradient architectures with $n=0$, so

$$
\mathcal A^\circ_{\rm wide}\subseteq\mathcal A^\circ_{\rm lazy}\subseteq\mathcal A^\circ_{\rm gd}\subseteq\mathcal A_{\rm gd}\subseteq\mathcal A_{\rm univ},\qquad\mathcal A_{\rm wide}\subseteq\mathcal A_{\rm gd}.
$$

The [[FEATURE_LEARNING|feature-learning family]] uses a mean score followed by a scalar squared loss. Its update scale follows from differentiating that score directly. The scalar-free definition of $\sigma$ does not apply. Regular members belong to $\mathcal A_{\rm gd}$ with the ordinary training law. The transfer experiment additionally specifies the joint law of examples and disclosures.

# RELATION TO MOTIVATION

[[motivation|M5 and M6]] motivate the restrictions. The following results distinguish the classes.

- For $\mathcal A^\circ_{\rm wide}$, [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] gives every order without advice. [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] excludes small vectors and [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE|Theorem 23]] gives the natural noise scale.
- For $\mathcal A^\circ_{\rm lazy}$, [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]] gives every order with at most one step, with no maximum in the loss, or with $\eta N^{-\sigma}=O(b^{-C})$. [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] covers the remaining rates.
- In $\mathcal A^\circ_{\rm gd}$, the critical rate can produce a small vector ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). A tuned rate gives sharp selection ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]), tying order zero to the [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Gaussian trace problem]].
- For $\mathcal A_{\rm gd}$, [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] approaches the target at high orders. [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] lists the known exact cases. [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] asks whether every positive order holds.
- For $\mathcal A_{\rm univ}$, [[NO_POLYNOMIAL_ADVANTAGE_ON_ALL_CIRCUITS|Theorem 14]] gives a conditional obstruction for a **universal** pair. [[IS_ADVICE_ENOUGH|Question 8]] allows a separate pair for each architecture.

The [[GRADIENT_ARCHITECTURE|gradient update]] explains the critical rate. At $\eta=N^\sigma$ an order-one rescaled gradient gives an order-one change per coordinate. Unused parameters stay fixed. Below this rate [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]] preserves the vector dichotomy for losses without maxima.

A fixed step count limits how much sampling training can pay for. [[RELATIONS|Theorem 17(d)]] gives order $k$ when $t_T/t_I$ reaches $N^{k+1}$ up to logarithms. Here $t_T=\widetilde O(N^2)$, so this argument alone cannot give every order.

The [proposed extension of Theorem 32](../proposals/lazy-training.md) uses the scaled rate $c_N=\eta N^{-\sigma}$. Its stronger [advice-free version](../proposals/trained-estimator.md) covers $|c_N|\le c_*$ eventually for a program-dependent constant $c_*>0$. The critical examples above allow larger coefficients.

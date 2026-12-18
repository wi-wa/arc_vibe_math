# STATEMENT

**Conjecture 3.** For every $A\in\mathcal A_{\rm gd}$ there is an integer $k_A$ such that for every integer $k\ge k_A$ there exists a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The pair and its constants may depend on $A,k$.

# MOTIVATION

[[motivation|M4]] and [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf|ARC’s train-and-explain conjecture]] suggest that trained weights and an explainer that saw training should permit the full factor $N$ improvement at sufficiently high orders. The [[CLASSES|class]] allows scalar operands and width-dependent learning rates, including sharp selections. If [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] holds, [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] rules out a universal starting order of zero.

**Known cases.** In [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]], $k_A\le1$, and $k_A=0$ for $p\ge1$. [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]] obtains polynomial advantage without advice throughout the class. [[ADVICE_BUYS_SAMPLES|Theorem 6]] lets an explainer send an average of about $t_T/t_I$ samples. By [[RELATIONS|Theorem 17]] this suffices at order $k$ when the ratio reaches $N^{k+1}$ up to logarithms. Here the ratio is at most $N^2$ times polylogarithmic factors, so this argument gives no order above one.

**Reason for the conjecture.** After finitely many steps a weight matrix has its initial value plus finitely many rank-one updates whose factors the explainer saw. Inference has fixed length. Sharp selection appears to give polynomially many effective values of the fresh randomness with exponent controlled by program length. Above that order enumeration may reduce the problem to [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 1]].

**Possible obstruction.** A fixed trained program could have difficulty increasing with every order. It might produce more than polynomially many unstructured effective values, or hide a hard instance that the explainer cannot describe in $\kappa t_I$ bits.

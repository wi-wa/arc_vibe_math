# STATEMENT

**Question 8.** Does every $A\in\mathcal A_{\rm univ}$ have a pair with a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]]?

# MOTIVATION

This asks for [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s train-and-explain guarantee]] for every admissible architecture under the weakest criterion here that improves the logarithmic exponent of sampling. A positive answer would suggest training is the only place where a bias can be hidden from an estimator, addressing [[motivation|M6]].

[[UNIVERSAL_ARCHITECTURE|Theorem 34]] reduces the full question to one explicit architecture with the original cost and advice limits. For inputs-only training, [[POLYNOMIAL_ERROR_FOR_INPUTS_ONLY_TRAINING|Theorem 35]] shows that an affirmative answer throughout the class is equivalent to a common absolute error bound $O(m^{-1-\gamma})$ for some $\gamma>0$. [[THIN_TRACE|Theorem 36]] shows that [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] would rule this out even for inputs-only training.

By [[RELATIONS|Theorem 17]] a negative answer implies [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]]. If the answer is positive, Theorem 35 gives bounded sums throughout the inputs-only class. By [[TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6|Theorem 19]], any witness to Conjecture 6 would then need unbounded $z_N/t_I$, where $z_N$ counts training inputs with a training child. For a single output bit [[A_SUBLOGARITHMIC_ERROR_SUM_IS_A_NEXT-DIGIT_PROBLEM|Theorem 20]] gives an equivalent problem of predicting a comparison with the next binary digit of the mean.

**For yes.** The pair can see computations performed while printing or training. For a Boolean output of bounded binary degree in the fresh inputs, [[LOW_BINARY_DEGREE|Theorem 38]] gives a bounded sum without advice even with arbitrary training.

**For no.** A model of uniform bits could describe a circuit, with inference evaluating it on random input. Training only draws bits, leaving the explainer nothing to add. A positive answer would require improving on sampling across budget scales up to exponential in the number of inference inputs for estimating a random circuit’s acceptance probability.

**A test across budgets.** [[REPLICATION_ACROSS_BUDGETS|Theorem 41]] compares the two child budgets $2m,2m+1$ with averages of independent calls at $m$. With eventual exactness the one-bit test is sufficient. The converse keeps the same advice for conditionally unbiased pairs. For inputs-only training the class-wide converse follows from Theorem 35. General training with persistent conditional bias remains open.

**Wide inference.** A [proposed analyser](../proposals/error-sums.md#analyser-for-wide-inference) gives a vanishing relative sum for regular gradient architectures supplied in the specified syntax. This would settle the question on that subclass. An arbitrary admissible printer need not expose that syntax.

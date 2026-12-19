# STATEMENT

**Conjecture 6.** There exists $A\in\mathcal A_{\rm univ}$ such that no pair for $A$ has a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|bounded error sum]]. For every explainer and estimator for $A$, with any constants,

$$
\sup_N\sum_{m\ge1}a_{N,m}=\infty.
$$

# MOTIVATION

[[motivation|M6]] applies to the estimators themselves. [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC]] conjectures bounded sums for every computation, with advice for trained parameters. Here an adversarial architecture constrained to linear printing time is conjectured to defeat every pair. [[SAMPLING_THEN_ENUMERATION|Theorem 5]] gives an estimator with a finite sum at each fixed width. The issue is uniformity in $N$.

**Known reductions.** [[UNIVERSAL_ARCHITECTURE|Theorem 34]] gives a single explicit architecture on which failure of bounded sums is equivalent to this conjecture. [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] would imply failure even for inputs-only training by [[THIN_TRACE|Theorem 36]]. One output bit suffices by [[ONE_OUTPUT_BIT|Theorem 3]]. [[TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6|Theorem 19]] reduces the search to inputs-only training if the counterexample has $z_N=O_A(t_I)$ or survives unlimited advice length. The unrestricted converse remains open. The conjecture would rule out linear-cost exact acceptance probabilities.

**Limits of proposed approaches.** By [[SIZES|Theorem 2]] one budget unit already pays for reading the entire model. [[A_LOGARITHMIC_LOWER_BOUND_IN_THE_QUERY_MODEL|Theorem 21]] concerns a different cost measure. By [[CORRELATION_BOUNDS_AT_SEPARATE_SCALES_ADD_UP_TO_A_CONSTANT|Theorem 18]] adding separate correlation bounds gives at most a bounded lower bound. Possible approaches include charging for selecting and combining samples or linking components across budgets.

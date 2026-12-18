# STATEMENT

**Conjecture 6.** There exists $A\in\mathcal A_{\rm univ}$ such that no pair for $A$ has a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|bounded error sum]]. For every explainer and estimator for $A$, with any constants,

$$
\sup_N\sum_{m\ge1}a_{N,m}=\infty.
$$

# MOTIVATION

[[motivation|M6]] applies to the estimators themselves. [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf|ARC]] conjectures bounded sums for every computation, with advice for trained parameters. Here an adversarial architecture constrained to linear printing time is conjectured to defeat every pair. [[SAMPLING_THEN_ENUMERATION|Theorem 5]] gives an estimator with a finite sum at each fixed width. The issue is uniformity in $N$.

**Known reductions.** One output bit suffices by [[ONE_OUTPUT_BIT|Theorem 3]]. By [[TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6|Theorem 19]] an architecture with inputs-only training would suffice, eliminating the explainer. The conjecture implies that exact circuit acceptance probabilities cannot always be computed at linear cost, so the source suggests seeking a conditional proof.

**Limits of proposed approaches.** By [[SIZES|Theorem 2]] one budget unit already pays for reading the entire model. [[A_LOGARITHMIC_LOWER_BOUND_IN_THE_QUERY_MODEL|Theorem 21]] concerns a different cost measure. By [[CORRELATION_BOUNDS_AT_SEPARATE_SCALES_ADD_UP_TO_A_CONSTANT|Theorem 18]] adding separate correlation bounds gives at most a bounded lower bound. Possible approaches include charging for selecting and combining samples or linking components across budgets.

# STATEMENT

**Conjecture 7.** No [[ANALYSER_AND_UNIVERSAL_PAIR|universal pair]] has a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]]. For every universal pair and all $K,\delta>0$ there exist a staged process $C$ and $M\ge1$ such that

$$
\sum_{m=1}^M a_m(C)>K(1+\ln M)^{1-\delta}.
$$

# MOTIVATION

This is the worst case in [[motivation|M4]]. The estimator receives the circuit and its weights. [[SAMPLING_THEN_ENUMERATION|Theorem 5]] always gives a partial sum at most $2(1+\ln M)$. The claim is that no single pair lowers the logarithmic exponent for all circuits.

**Known results.** [[A_LOGARITHMIC_LOWER_BOUND_IN_THE_QUERY_MODEL|Theorem 21]] proves a full logarithmic lower bound for queries. The circuit case remains open and, like [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]], would exclude linear-time exact acceptance probabilities. [[WITHOUT_ADVICE_AN_EXPLICIT_ARCHITECTURE_IS_AS_HARD_AS_ANY_CIRCUIT|Theorem 15]] and [[ADVICE_DEFEATS_THE_DIAGONAL_ARCHITECTURE|Theorem 16]] would then give an explicit architecture with no advice-free sublogarithmic estimator but a zero-error pair. [[NO_POLYNOMIAL_ADVANTAGE_ON_ALL_CIRCUITS|Theorem 14]] is the conditional pointwise counterpart. [[CORRELATION_BOUNDS_AT_SEPARATE_SCALES_ADD_UP_TO_A_CONSTANT|Theorem 18]] limits proofs adding independent scales.

**Heuristic.** A circuit might hide a model-dependent bias. Let $w$ be random model bits without training and let inference draw $x$ and output $\mathbf1[F(w,x)<\beta(w)]$ for pseudorandom functions $F,\beta$ in an obfuscated circuit. The hope is that the estimator learns the bias only by running the circuit on the supplied model inside its printed circuit. This requires more than the standard obfuscation assumption. With no model, the printer itself could run a word of samples per machine step. A factor of about $\log(mt_I)$ would suffice for a sublogarithmic sum on that circuit.

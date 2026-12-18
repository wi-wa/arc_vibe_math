# STATEMENT

**Theorem 16.** If no advice-free universal pair has a sublogarithmic error sum, some admissible architecture has no advice-free estimator with such a sum yet has a pair with zero error at every $N,m$. In particular this holds under [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]].

# PROOF

Use $A_*$ from [[WITHOUT_ADVICE_AN_EXPLICIT_ARCHITECTURE_IS_AS_HARD_AS_ANY_CIRCUIT|Theorem 15]]. The explainer repeats its $\tau$-step search and finds $C$. Print the enumeration circuit of [[SAMPLING_THEN_ENUMERATION|Theorem 5]] on the model nodes. Its cost is $O(2^q t_I(C))$. The search evaluated every input, so $\tau\ge2^q t_I(C)$ and $t_T(A_*,N)\ge\tau$. The output equals $\mu_N(W)$ in at most $r+q\le2t_I$ bits by [[SIZES|Theorem 2]]. The estimator copies it. [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] excludes all sublogarithmic universal pairs and hence the advice-free ones.

# RELATION TO MOTIVATION

Admissibility lets the explainer repeat printing if $t_T\ge t_I$, or the estimator do so otherwise. The explainer can send up to $\kappa t_I$ bits.

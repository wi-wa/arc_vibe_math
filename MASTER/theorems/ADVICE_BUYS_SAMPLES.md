# STATEMENT

**Theorem 6.** Every [[ADMISSIBLE|admissible]] $A$ has a pair with

$$
a_{N,m}\le\frac{2V_N}{\max(m,t_T(A,N)/t_I(A,N))}
$$

for all $N,m$.

# PROOF

The explainer runs $A$ for at most $2K_A t_T+1$ steps. A timeout implies $t_T<t_I$. In that case, or if the run finishes with $t_T<t_I$, print nothing and use [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. Otherwise take the largest power of two $n\le t_T/t_I$ and apply [[SAMPLING_THEN_ENUMERATION|Theorem 5]] to the model nodes. This costs $O(t_T)$, uses at most $r+q\le2t_I$ advice bits and has error at most $V_N/n$, zero after enumeration. The estimator infers the effective sample count from the advice length and copies the advice when it covers at least its own sample count. Otherwise it samples itself.

# RELATION TO MOTIVATION

Advice can already pay for about $t_T/t_I$ samples.

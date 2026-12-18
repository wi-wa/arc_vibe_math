# STATEMENT

**Theorem 3.** Let $A$ be [[ADMISSIBLE|admissible]] with $r$ outputs at scale $N$. Replace the output by $\mathbf1[U<F]$, where $F=\sum_j o_j2^{r-j}$ and $U$ is a uniform integer in $[0,2^r)$ drawn during inference. Then $A'$ is admissible,

$$
\mu'_N=\mu_N/2,\quad V'_N\ge V_N/4,\quad t_I(A',N)\le c\,t_I(A,N).
$$

A pair for $A'$ gives one for $A$ with $a_{N,m}\le4a'_{N,m}$. The same holds for a staged process and a universal pair.

# PROOF

Given $W$, the bit has mean $\mathbb E[F\mid W]/2^r=\mu_N(W)/2$. A variable in $[0,1]$ of mean $p$ has variance at most $p(1-p)$. Apply this to the original output divided by two. Comparison costs $O(r)$ edges, with $r\le t_I$ by [[SIZES|Theorem 2]]. Build the modified inference part in linear time and run the new estimator. Write its output with at least $r$ bits, cap it at $1-2^{-r}$ and double by moving the binary point. Capping cannot increase error since $\mu_N(W)/2\le1-2^{-r}$. Doubling multiplies squared error by four.

# RELATION TO MOTIVATION

One output bit suffices for [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]], [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] and [[IS_ADVICE_ENOUGH|Question 8]].

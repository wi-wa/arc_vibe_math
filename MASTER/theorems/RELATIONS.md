# STATEMENT

**Theorem 17.** **(a)** A bounded error sum implies a sublogarithmic one.

**(b)** A universal pair works for every admissible architecture with the same errors.

**(c)** A negative answer to [[IS_ADVICE_ENOUGH|Question 8]] implies [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]]. Either conjecture excludes a universal pair with bounded error sum.

**(d)** If $A$ is admissible and $t_T(A,N)\ge N^{k+1}t_I(A,N)/(K(1+\ln N)^K)$ for all $N$, then $A$ has a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]].

# PROOF

**(a)** Take $\delta=1$ in [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|Definition 13]].

**(b)** Apply the universal programs to the two parts of $A[N]$ and ignore $N$. Then $a_{N,m}=a_m(A[N])$ with the same constant.

**(c)** An architecture with no sublogarithmic pair has no bounded pair by (a) and precludes a universal sublogarithmic pair by (b). A universal bounded pair would contradict [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] by (b) and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]] by (a).

**(d)** Take $K\ge1$. By [[ADVICE_BUYS_SAMPLES|Theorem 6]], for every budget,

$$
a_{N,m}\le 2V_N t_I/t_T\le 2K(1+\ln N)^K V_N/N^{k+1}.
$$

Use constant $2K$ in [[MECHANISTIC_TO_ORDER_K|Definition 14]].

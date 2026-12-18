# STATEMENT

**Theorem 7.** Let $A_{\rm coin}$ pass $N$ independent fair training bits through identity gates to form an integer $J\in[0,2^N)$. Inference draws a uniform integer $U$ in the same range and outputs $\mathbf1[U<J]$. This architecture is admissible.

1. An advice-free estimator has zero error for all $N,m$.
2. Every [[BLACK-BOX_ESTIMATOR|black-box estimator]] with $\kappa\ge1$ has $a_{N,m}\ge1/(12(\kappa m+2))$ whenever $(\kappa m+2)^2\le2^N/12$. For such $M$, partial sums are at least $(\ln M-\ln3)/(12\kappa)$. Neither error-sum criterion holds.

# PROOF

The construction has linear size and printing time and positive noise. Output a leading zero and the model bits most significant first. The value is exactly $J/2^N$.

For a uniform prior $p$ on $[0,1]$, observe $s$ independent bits of mean $p$. Their count $j$ is uniform on $\{0,\ldots,s\}$. The posterior is $\operatorname{Beta}(j+1,s-j+1)$ with variance $(j+1)(s-j+1)/((s+2)^2(s+3))$. Since

$$
\sum_{j=0}^s(j+1)(s-j+1)=(s+1)(s+2)(s+3)/6,
$$

the average posterior variance bounds every rule’s error below by $1/(6(s+2))$.

There are at most $s=\lfloor\kappa m\rfloor$ copies. Couple $J/2^N$ to $p=(J+\eta)/2^N$ for independent uniform $\eta\in[0,1)$. Each bit differs with probability at most $2^{-N}$ and the means differ by at most $2^{-N}$. Clip the rule to $[0,1]$. Its two risks differ by at most $(s+2)2^{-N}$, using the union bound for observations and twice the displacement for the target. Thus risk is at least

$$
\frac1{6(s+2)}-(s+2)2^{-N}\ge\frac1{12(s+2)}.
$$

Sum over $m\le M$ and compare the harmonic sum to the integral.

# RELATION TO MOTIVATION

Independent runs alone can miss information directly available in the model. [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] and [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]] show what shared computation buys.

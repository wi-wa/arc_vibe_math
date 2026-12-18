# Regular

A [[WIDE_ARCHITECTURE|wide]] or [[GRADIENT_ARCHITECTURE|gradient]] architecture is regular if it is [[ADMISSIBLE|admissible]] and there is $K_A$ such that for all $N$,

- every scalar and every vector entry written by $T_A$ or $I_A$, including intermediate values computing $\nabla_w\ell$, has second moment at most $K_A$,
- $V_N\ge(N+1)^{-K_A}$.

# RELATION TO MOTIVATION

[[motivation|M6]] excludes unbounded second moments and computations operating at the rounding scale. [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] makes rounding negligible while permitting polynomially rare events.

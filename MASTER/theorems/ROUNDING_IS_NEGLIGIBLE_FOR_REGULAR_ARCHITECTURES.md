# STATEMENT

**Theorem 4.** Let $A$ be [[WIDE_ARCHITECTURE|wide]] or a [[GRADIENT_ARCHITECTURE|gradient architecture]] with a fixed number of steps. For some $C_A,N_A$, all $N\ge N_A$ and all inputs, the scalar $S$ computed by $I_A$ differs by at most $N^{C_A}2^{-b}$ from $S_{\mathbb R}$ computed in real arithmetic on the same model variables and Gaussian numbers.

For [[REGULAR|regular]] $A$, let $\mu_N^{\mathbb R}(W)$ be the conditional mean after clamping $S_{\mathbb R}$ to $[0,2]$. For each $s$ and all large $N$,

$$
|\mu_N(W)-\mu_N^{\mathbb R}(W)|\le N^{C_A}2^{-b}+2^{-b}\le V_N^{1/2}N^{-s}.
$$

# PROOF

Each $\gamma_b$ number has magnitude at most $3\sqrt b$. Sums add magnitude bounds, products multiply them, maxima keep the larger, normalised matrix products cost at most another $\sqrt N$ in magnitude and means preserve bounds. Reverse differentiation adds indicators and outer products. The learning rate is polynomially bounded and there are finitely many steps. Every entry is thus polynomially bounded and below $2^b$ for large $N$, so intermediate clamping is inactive.

If previous errors are at most $e$, a sum incurs at most $2e$, a maximum at most $e$, and a product at most a polynomial times $e$ plus $2^{-b}$. Matrix products and means sum at most $N$ products with rounded coefficients, giving a polynomial times $e+2^{-b}$. Iterate through the fixed inference instructions. Clamping is nonexpansive and the two endpoints differ by $2^{-b}$. Finally $2^{-b}\le(N+1)^{-\log_2(N+1)}$ and regularity gives $V_N\ge(N+1)^{-K_A}$.

# RELATION TO MOTIVATION

For [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 1]], [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]] the real inference program on the given model suffices at every fixed order.

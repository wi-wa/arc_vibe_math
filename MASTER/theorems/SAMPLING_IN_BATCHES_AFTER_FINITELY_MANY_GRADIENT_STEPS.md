# STATEMENT

**Theorem 9.** For every $A\in\mathcal A_{\rm gd}$ and $r\ge1$ there is an advice-free estimator and constants $C,K,\gamma>0$ such that for all $N\ge1$ and $1\le m\le N^r$,

$$
a_{N,m}\le C(1+\ln N)^K\frac{V_N}{m\min(N,m)^\gamma}.
$$

The estimator uses no training history. The bound averages over the trained model.

# PROOF

The fixed number of gradient steps bounds every model entry by a polynomial in $N$ ([[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]). Thus the real-inference reduction of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] applies uniformly to the given weights. It uses real Gaussian fresh inputs and clamps to $[0,2]$. If any vector is live, the vector or dense batch and budget calculation there give the claim.

Otherwise the clipped output is a fixed expression in model scalars, independent standard normals, rational constants, sums, products and maxima. Complete partially visible words as in Theorem 8. By [[LOCAL_COMPUTATION|Lemma 4, §1]], integrating this expression to absolute error $2^{-b}$ costs $\operatorname{poly}(b)$ bits of work, including uniform circuit printing. Clamping, rounding and the coupling of Theorem 8 leave squared error $O_s(N^{-s})$ for every fixed $s$. Regularity and $m\le N^r$ absorb this error, even with $\gamma=1$.

Use the integral when $m\ge C_0 b^{C_0}$ for a sufficiently large integer $C_0$. At smaller budgets use [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. Its factor $2$ and the missing $\min(N,m)$ fit the logarithmic factor in the claim. As in Theorem 8, cap the threshold calculation at $m$ and enlarge constants for finitely many small widths.

# RELATION TO MOTIVATION

The exponent $\gamma$ here is small. At order-$k$ budgets and for large $k$, [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] reaches error $V_NN^{-\beta_k+\delta}$, short of order $k$ by the vanishing power $N^{1/(4\beta_k)}$.

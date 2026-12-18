# STATEMENT

**Conjecture 2.** For $d\ge1$ take $A_{{\rm relu},d}$ from [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]]. For every $r\ge1$ there exist $c>0,N_0$ such that for all $N\ge N_0$ and $1\le R\le N^r$, every [[FORWARD-PASS_FORM|forward-pass form]] with $R$ passes at scale $N$ has error at least $cV_N/R$.

# MOTIVATION

The third [[motivation|aim]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] achieves this at orders zero and one by propagating moments. The conjecture would force a forward-pass form to use at least $N^{k+1}$ passes up to logarithmic factors. A generic dense batch of this size has exponent $\tau(k+1)=k+2+1/(4k+4)$ by [[resources/rectangularmultopt.pdf|rectangular multiplication]], above the budget exponent $k+2$. Input structure, adaptive choices and nonlinear combinations may still help a sampler.

**Known comparisons.** Independent samples have error $V_N/R$. [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] gives the selection-family lower bound under its coefficient conditions. [[BLACK-BOX_ESTIMATORS_DO_NOT_BEAT_SAMPLING|Theorem 7]] treats the coin model. A forward-pass form’s squared error depends on the random function through $m(x)=\mathbb E_Wf(W,x)$ and $K(x,y)=\mathbb E_W[f(W,x)f(W,y)]$. Gaussian first-layer weights reduce these to norms and inner products up to rounding. This makes the conjecture a quadrature problem for a rotation-invariant kernel.

**Heuristic.** Spherical harmonics and linear-programming bounds for designs may help. Antithetic pairs cancel odd degrees. The $2N$ signed vectors of a scaled random orthonormal basis cancel degree two as well. At $d=1$ the source reports a gain near eight at $N=64,128$. With $N^r$ nodes a design might cancel degrees through about $2r$. ReLU has mass on every even degree and the tail above $2r$ falls roughly as $r^{-3/2}$. This suggests a positive constant decreasing with $r$.

**Possible obstruction.** Special finite-width nodes and weights might integrate this kernel much better than comparable designs. Rotation invariance makes sparsity alone unhelpful. Without biases $S$ is positively homogeneous and only the clamp sees scale. Inputs can be scaled down, while the $\gamma_b$ support bound $3\sqrt b$ limits upward scaling to order $\ln N$. Small widths need exclusion because all settings may fit within $N^r$ passes, giving exact enumeration.

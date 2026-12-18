# Forward-pass form

Fix an [[ARCHITECTURE|architecture]] $A$ and scale $N\ge1$. Let $f(W,y)$ be the value of $A[N]$ with model $W$ and inference inputs $y$. A forward-pass form with $R$ passes is

$$
Y=c_0+\sum_{r=1}^R c_r f(W,y_r).
$$

The real coefficients $c_0,\ldots,c_R$ and input settings $y_1,\ldots,y_R$ are random variables independent of the training part of $A[N]$. Its error is $\mathbb E(Y-\mu_N(W))^2$.

# RELATION TO MOTIVATION

[[motivation|M7]] includes independent or batched samples, antithetic pairs, shared random shifts and quadrature. Only passes count, regardless of their cost. Adaptive choices and nonlinear combinations fall outside this form. For example, chosen inputs may locate where a ReLU switches on and reveal individual weights. See [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Conjecture 2]]. [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] bounds even forms whose coefficients and inputs depend on every weight except the readout. That strengthening is meaningful only when the readout enters nonlinearly: with a linear readout, such side information makes $N$ passes exact.

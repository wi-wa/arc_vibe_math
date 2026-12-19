# Forward-pass form

Fix an [[ARCHITECTURE|architecture]] $A$ and scale $N\ge1$. Let $f(W,y)$ be the value of $A[N]$ with model $W$ and inference inputs $y$. A forward-pass form with $R$ passes is

$$
Y=c_0+\sum_{r=1}^R c_r f(W,y_r).
$$

The real coefficients $c_0,\ldots,c_R$ and input settings $y_1,\ldots,y_R$ are jointly independent of the training part of $A[N]$. Its error is $\mathbb E(Y-\mu_N(W))^2$.

# RELATION TO MOTIVATION

[[motivation|M7]] includes independent or batched samples, antithetic pairs, shared random shifts and quadrature. Only passes count, regardless of their cost. Adaptive choices and nonlinear combinations fall outside this form. For example, chosen inputs may locate where a ReLU switches on and reveal individual weights. See [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] and [[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]]. [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] bounds forms with $\sum_{r=1}^R|c_r|\le N^C$ even when coefficients and inputs see every weight except the readout. For a purely linear readout of an $N$-vector, that information would allow exact recovery in at most $N$ passes with unrestricted coefficients. Choose a basis of attainable hidden vectors and express their mean in that basis.

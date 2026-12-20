# STATEMENT

**Conjecture 12.** Initialise the depth-one network of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] with unscaled matrix $A$ and readout vector $a$. Use the [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|sign experiment]] with $p=1/4$ on all input coordinates. Draw one training input $T$ from the hidden environment $Y_0$. Set
$$
 S_{A,a}(x)=N^{-1/2}a^\top (N^{-1/2}Ax)_+,\qquad
 \ell(A,a)=\tfrac12(S_{A,a}(T)-1)^2.
$$
Update both parameters simultaneously by $(A',a')=(A,a)-\nabla_{A,a}\ell(A,a)$. Use the [[GRADIENT_ARCHITECTURE|gradient arithmetic]], writing the ReLU as $\max(t,0)$ so its derivative at zero vanishes. Use the [[LOOP_PROGRAM|final clamp]] on $S_{A',a'}$ at inference.

For each $k\in\{0,1\}$ the trained model alone admits a record of $\widetilde O(N^2)$ bits achieving transfer to order $k$ on the reference, matched and independent tests. The noise in each test is bounded below by a positive constant for all sufficiently large $N$.

# MOTIVATION

The three tests use the same trained weights. One training example is marginally standard Gaussian before rounding. Its dependence on a fresh input in the matched environment persists after averaging over the hidden signs. The compiler sees neither the example nor the realised environment.

At initialization the moment recursions in Theorem 10 suggest starting a revealed coordinate at mean $\pm\sqrt{2/\pi}$ and variance $1-2/\pi$ in the real calculation. After the update, the hidden matrix and readout share the example and the original prediction error. The fresh-row independence in that proof needs a replacement. [[QUADRATIC_STORAGE_AFTER_TRAINING|Conjecture 13]] asks whether the proposed record size is necessary up to logarithms.

# STATEMENT

**Lemma 59.** Let $A\in\mathcal A^\circ_{\rm gd}$ with a fixed positive number of steps and
$$
                   |\eta|N^{-\sigma}=O(N^{-\epsilon})
$$
for some $\epsilon>0$, with $\sigma$ as in [[CLASSES]]. Allow arbitrary maxima, reuse and transpose in both loss and inference. For every integer $k\ge0$, $A$ admits a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The vector dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] also holds.

This proves a subclass of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] and of Theorem 32. The proof uses the **joint** empirical estimate of [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] to control unboundedly ill-conditioned query lists that arise across different steps. The representation in that estimate is only used in the analysis.

# PROOF

## Proof

Put $n=N$ and $\delta=n^{-a}$ for any $0<a<\min(\epsilon,1/2)$. With the implemented rate $|c_n|=|\eta|n^{-\sigma}\le\delta$ eventually, also if the expression for $\eta$ needs the coefficient rounding of [[GRADIENT_ARCHITECTURE]]. Apply [[RESCALED_TRAINING_QUERIES]], which gives the conclusions used in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] with all rescaled adjoint maxima improved to $\widetilde O(1)$.

Specifically, in the derivative argument there, every rescaled adjoint has derivative operator norm $\widetilde O(1)$ in the ordinary Euclidean norm of the unnormalized parameters. Indeed the fixed multipliers in the derivative on a chosen branch have maximum $\widetilde O(1)$, including the adjoints multiplying forward derivatives, and the normalized matrix operator norms are bounded. A matrix variation acting on any such vector costs its empirical $L^2$ norm times the Frobenius norm of the unnormalized variation. Rescaled square gradients are sums of $uv^\top/\sqrt n$, so the same derivative bound applies to them.
The step derivative is therefore $I+D$ with $\|D\|_{\rm op}=\widetilde O(\delta)=o(1)$. This replaces the only use of $a>1/4$ in that proof once the perturbation bounds are supplied.

The right inverse there for each individual site's formal coordinates uses the positive forward Gram bounds within its pass, the maximum bounds, and the inverse of the preceding training derivative. These hold here. The slicing argument giving (2) there and the transfer of the discrete training computation and padded training therefore apply exactly, including aggregate gradients at ties. Its estimation and vector dichotomy arguments now use the conclusions of [[RESCALED_TRAINING_QUERIES]] for ordinary inference and the public calculation. In particular the private pivots have slack, the training outer products have bounded empirical second moments, and all comparisons to the untrained vector values tend to zero in empirical $L^2$. This supplies the claimed pairs with the same advice, error, cost and uniform printing bounds and proves the dichotomy.

The same replacement proves the additional application of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] to inference satisfying (1) of [[TRAINING_AND_FRESH_FACTORS]] under its remaining hypotheses, allowing maxima in the scalar-free training loss at the rates of the present theorem. The training argument does not use scalar-freeness of inference when the ordinary inference and public reference programs are omitted.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

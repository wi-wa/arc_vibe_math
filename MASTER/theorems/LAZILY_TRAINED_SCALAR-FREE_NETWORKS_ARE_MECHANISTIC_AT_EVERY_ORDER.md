# STATEMENT

**Theorem 32.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES|Definition 19]] have scaled rate $c_N=\eta N^{-\sigma}$ for positive step count and $c_N=0$ for zero steps, and put $b=\lceil\log_2(N+1)\rceil^2$.

**(a)** If there are zero steps or the loss uses no maximum, then for every integer $k\ge0$ there is a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. Inference may use arbitrary maxima, reused and transposed square matrices and a row or mean readout, and no rate of convergence of $c_N$ is required.

**(b)** Allow arbitrary maxima in both loss and inference. With one step, the conclusion of (a) holds at every lazy rate. With two or more steps, it holds if $c_N=O(b^{-C})$ for a sufficiently large $C$ depending only on the programs and step count, independently of $k$. In both cases every trained vector parameter and every vector computed in exact inference satisfies the dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]].

The pairs and their constants may depend on $A,k$.

# PROOF

With zero steps $A\in\mathcal A^\circ_{\rm wide}$, and [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] gives an advice-free estimator at every order. Let the step count be positive.

(a) is [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS|Lemma 46]]. Without a live square product it is [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Terminal sums|Terminal sums]]. With a live square product, use the two cases of [[TRAINING_AND_FRESH_FACTORS|Lemma 42]]. When training can be replayed, [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS#Local reference directions|Local reference directions]] allows the reference law at each site to depend on its public training history.

For (b), [[ONE_LAZY_STEP_WITH_MAXIMA|Lemma 48]] proves the one-step case. For multiple steps, [[ADAPTIVE_QUERIES_WITH_COMPARISONS|Lemma 53]] controls nearly dependent queries. [[RESCALED_TRAINING_QUERIES#Freezing the training comparisons|Freezing the training comparisons]] transfers the comparison decisions and gradients to discrete training. [[LOGARITHMIC_DECAY_WITH_MAXIMA|Lemma 60]] combines these estimates at the stated rates, starting from the polynomial case. $\square$

# RELATION TO MOTIVATION

**Advice.** In the replay case of Lemma 42 the explainer sends the surviving training input bits that have a training child. The others are visible model nodes. The estimator fills in pruned inputs independently and recomputes training. The advice can cost $O(N^2 b)$ bits, which fits because this case requires $t_I\ge N^2 b/16$. With fewer surviving bits the proof removes the off-diagonal model entries at negligible cost in accuracy.

**Rates.** At the critical rate, [[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]] constructs a small vector with a common random factor. Below it, a maximum in the loss introduces discontinuous indicators in reverse mode. Part (b) absorbs the powers of $b$ lost in controlling sites near a breakpoint. The [proposed proof of Conjecture 10](../proposals/lazy-training.md) treats the remaining rates by proving a lower bound in powers of $|c_N|$ on the nonredundant population Gram eigenvalues. On $|c_N|>b^{-C}$ the inverse cost is then only polylogarithmic.

**Proposed strengthening.** For fixed scalar-free programs and a fixed number of steps, take $c_*>0$ independent of $k$. The [argument from the trained weights](../proposals/trained-estimator.md) proposes the error and budget of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22(a)]] whenever $|c_N|\le c_*$ eventually, with maxima in both programs, no advice and a deterministic value above the threshold. This includes every lazy rate. The fixed interval depends on the programs. The claims under review are separate from (a) and (b) above.

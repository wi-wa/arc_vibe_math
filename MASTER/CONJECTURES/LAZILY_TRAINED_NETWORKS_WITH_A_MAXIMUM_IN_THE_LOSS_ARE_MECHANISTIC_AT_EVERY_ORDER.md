# STATEMENT

**Conjecture 10.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES|Definition 19]] have a positive step count and a loss that uses a maximum. Then for every integer $k\ge0$ there is a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The pair and its constants may depend on $A,k$.

[[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32(b)]] proves this for one step at every lazy rate. For multiple steps it suffices that $c_N=\eta N^{-\sigma}=O(b^{-C})$ for a constant $C$ depending only on the programs and step count. The remaining case has multiple steps and $c_N\to0$ without that bound.

**Status.** A proposed proof covers the remaining case. The two parts to check are the [joint Gram estimate](../proposals/training-fields.md#lazy-transversality) and [transfer to the finite circuit](../proposals/lazy-training.md#slow-lazy-estimation). The latter can use replay advice and the ordinary $N^k$ budget. The stronger [estimator using only the trained model](../proposals/trained-estimator.md) would also give the smaller budget of Theorem 22. Neither proposed extension is used to prove the existing theorems.

# MOTIVATION

A maximum in the loss introduces indicators such as $\mathbf1[x>y]$ in reverse mode. After the first update even a small perturbation can change the branch at sites near a breakpoint. [[LOGARITHMIC_DECAY_WITH_MAXIMA|Lemma 60]] controls the effect on later passes with estimates that lose fixed powers of $b$. Its rate condition absorbs these losses.

For slower decay, lazy updates still carry the small factor $c_N$. The question is whether the cumulative effect of the branch changes can be controlled without losing those powers. The rank stability hypothesis of [[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md|Tensor Programs III]], Theorem E.11, can fail when inputs to successive queries approach linear dependence.

[[FRESH_TRAINING_REDUCTION|Theorem 57]] proves a real-variable reduction and Gram bound for a subclass with fresh local inputs, including repeated matrices and transposes. Vanishing constant terms prevent elimination from producing a new query on a constant vector. The hypotheses exclude general state dependence and linear variation of the terminal loss in the raw replies at the origin. Even within that subclass, convergence in probability alone does not control word-scale branch changes at every requested order. The full conjecture remains open.

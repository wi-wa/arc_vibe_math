# STATEMENT

**Theorem 32.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES|Definition 19]] have rate $c_N=\eta N^{-\sigma}$, and put $b=\lceil\log_2(N+1)\rceil^2$.

**(a)** If the loss uses no maximum, then for every integer $k\ge0$ there is a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. Inference may use arbitrary maxima, reused and transposed square matrices and a row or mean readout, and no rate of convergence of $c_N$ is required.

**(b)** For each scalar-free training program, inference program and positive step count there is $C$, independent of $k$, such that if $c_N=O(b^{-C})$ then $A$ has a pair mechanistic to order $k$ for every integer $k\ge0$. Here loss and inference may both use arbitrary maxima, and every vector of $A$ satisfies the dichotomy of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]].

The pairs and their constants may depend on $A,k$.

# PROOF

With zero steps $A\in\mathcal A^\circ_{\rm wide}$, and [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] gives an advice-free estimator at every order. Let the step count be positive.

(a) is [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS|Lemma 46]]. Without a live square product it is [[SCALAR_FREE_TERMINAL_SUMS|Lemma 45]]. With one, the explainer sends the training transcript of [[TRAINING_AND_FRESH_FACTORS|Lemma 42]], the estimator replays training publicly, and [[LOCAL_REFERENCE_DIRECTIONS|Lemma 44]] lets the private reference law at each site depend on that site's whole public training history.

(b) is [[LOGARITHMIC_DECAY_WITH_MAXIMA|Lemma 60]]. Its hypothesis $c_N=O(b^{-C})$ forces $c_N\to0$, so every architecture it covers is lazy. It extends [[ONE_LAZY_STEP_WITH_MAXIMA|Lemma 48]] for one step and [[POLYNOMIAL_DECAY_WITH_MAXIMA|Lemma 59]] for polynomially decaying rates. The coupling through several discrete reverse passes with indicator factors is [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA|Lemma 56]], and [[ADAPTIVE_QUERIES_WITH_COMPARISONS|Lemma 53]] controls the ill-conditioned query lists that arise across steps. $\square$

# RELATION TO MOTIVATION

[[motivation|M3 and M4]] ask for the full factor $N$ improvement per order on trained networks. [[CLASSES|Definition 19]] separates the scalar-free classes by learning rate, and this theorem gives every order on the lazy rung for losses written without a maximum, and for losses with maxima at rates $O(b^{-C})$.

**Advice.** The explainer sends the training transcript: the data and the factors $a_j,b_j$ of every update. That is $O(nN)$ numbers of $b$ bits, far below $t_I$ for dense networks. The estimator then recovers the initial model, and training becomes a public computation. Inference is the untrained program plus terms $c_Na_j\operatorname{mean}(b_j\odot x)$ with $c_N\to0$. Each term sees the fresh input only through an average over $N$ coordinates, whose fluctuation has size $N^{-1/2}$. So the proof carries the expansion of Theorem 22 through finitely many public low-rank corrections.

**Why not the critical rate.** At the critical rate one step makes a small vector whose scale has a common random factor ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). That ingredient produces the candidate counterexample of [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] when scalar operands supply it. Laziness is the syntactic condition that excludes it.

**Maxima in the loss.** Through a maximum, reverse mode multiplies by indicators, and lazy training puts a parameter and its trained value into one matrix as distinct vectors with a common limit. About a fraction $c_N$ of the sites lies close enough to a breakpoint for training to move it across. Part (b) controls them with empirical moment estimates that lose fixed powers of $b$, which a rate $O(b^{-C})$ absorbs. Lazy members with a maximum in the loss and a rate $c_N\to0$ slower than $b^{-C}$ are [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]].

**Inputs.** A model of inputs that share structure with the training data, which real test inputs do, lies outside the class: fresh Gaussian inputs are nearly orthogonal to every update factor.

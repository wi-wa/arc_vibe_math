# STATEMENT

**Conjecture 9.** For every $A\in\mathcal A^\circ_{\rm lazy}$ and every integer $k\ge0$ there is a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The pair and its constants may depend on $A,k$.

# MOTIVATION

[[motivation|M3 and M4]] ask for the full factor $N$ improvement per order on trained networks. [[CLASSES|Definition 19]] separates the scalar-free classes by learning rate, and this conjecture is the every-order statement for the lazy rung.

**Known cases.** The case $n=0$ is [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]]. Its proof needs coordinates of order one, the situation that [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] describes. [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]] extends Theorem 11 to lazy training with losses that use no maximum. Every known obstruction needs a small scale, and Theorem 30 excludes small vectors there.

**Advice.** The explainer can send the training transcript: the data and the factors $a_j,b_j$ of every update. That is $O(nN)$ numbers of $b$ bits, far below $t_I$ for dense networks. The estimator then recovers the initial model, and training becomes a public computation. Inference is the untrained program plus terms $c_Na_j\operatorname{mean}(b_j\odot x)$ with $c_N=\eta N^{-\sigma}\to0$. Each term sees the fresh input only through an average over $N$ coordinates, whose fluctuation has size $N^{-1/2}$. So the conjecture asks to carry Theorem 22's expansion through finitely many such public low-rank corrections.

**Why not the critical rate.** At the critical rate one step makes a small vector whose scale has a common random factor ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). That ingredient produces the candidate counterexample of [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] when scalar operands supply it. Laziness is the syntactic condition that excludes it.

**Variants.** The stronger form asks for advice-free pairs, as in Theorem 22. The weaker form asks for every order from some $k_A$ on, as in Conjecture 3. A model of inputs that share structure with the training data, which real test inputs do, lies outside the class: fresh Gaussian inputs are nearly orthogonal to every update factor.

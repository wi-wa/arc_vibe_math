# STATEMENT

**Conjecture 10.** Let $A\in\mathcal A^\circ_{\rm lazy}$ of [[CLASSES|Definition 19]] have a positive step count and a loss that uses a maximum. Then for every integer $k\ge0$ there is a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The pair and its constants may depend on $A,k$.

By [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]](b) this holds when $\eta N^{-\sigma}=O(b^{-C})$ for the constant $C$ of $A$'s programs, so the open case is a rate $\eta N^{-\sigma}\to0$ slower than $b^{-C}$.

# MOTIVATION

[[motivation|M3 and M4]] ask for the full factor $N$ improvement per order on trained networks. Lazily trained ReLU networks with a hinge or ReLU loss fall here when the rate tends to zero only slowly, for instance as $1/\ln N$.

**What is known.** Theorem 32(a) gives every order when the loss has no maximum, at every lazy rate, and Theorem 32(b) gives every order with maxima at rates $O(b^{-C})$. [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]] excludes small vectors for losses without a maximum, and Theorem 32(b) extends this to maxima at rates $O(b^{-C})$.

**The difficulty.** Through a maximum, reverse mode multiplies by indicators $\mathbf 1[x>y]$, which are not pseudo-Lipschitz. A fraction of about $\eta N^{-\sigma}$ of the sites lies close enough to a breakpoint for training to move it across. The proof of Theorem 32(b) controls these sites with empirical moment estimates that lose fixed powers of $b$, and it needs $\eta N^{-\sigma}=O(b^{-C})$ to absorb them. The master theorem with scalars and such functions ([[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md|Tensor Programs III]], Theorem E.11) assumes rank stability, which lazy training violates.

**Why it should hold.** Every known obstruction needs a small scale. At every lazy rate the trained terms $c_Na_j\operatorname{mean}(b_j\odot x)$ vanish in the limit, with or without a maximum in the loss, and Theorem 32 shows that maxima cost nothing once the rate beats a fixed power of $b$.

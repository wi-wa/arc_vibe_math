# Query process

A query process consists of $q\ge1$, a model $X$ of independent fair bits and an inference algorithm. It receives fresh fair bits, adaptively reads at most $q$ coordinates of $X$ based on prior reads and private randomness, and returns a bit. Let $\mu(X)$ be its conditional probability of returning one.

A strategy at budget $m$ knows the inference algorithm, reads at most $mq$ coordinates adaptively, has private randomness, computes without limit and returns a number. $R_m$ is the infimum over such strategies of the mean squared difference from $\mu(X)$.

# RELATION TO MOTIVATION

Under [[SIZES|Theorem 2]] a circuit sample already pays for reading the model once. Real inference might access only a few embedding rows. [[motivation|M5]] motivates charging only for those reads. Compare [[A_LOGARITHMIC_LOWER_BOUND_IN_THE_QUERY_MODEL|Theorem 21]] with [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]]. Which accounting best serves the first aim remains open.

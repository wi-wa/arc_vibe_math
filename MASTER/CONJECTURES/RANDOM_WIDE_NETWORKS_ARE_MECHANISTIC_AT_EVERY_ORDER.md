# STATEMENT

**Conjecture 1.** For every $A\in\mathcal A^\circ_{\rm wide}$ and every integer $k\ge0$ there is an advice-free estimator for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. That is, there exists $K$ such that

$$
a_{N,m}\le K(1+\ln N)^K\frac{V_N}{N^{k+1}}
\quad\text{for all }N\ge1\text{ and }m\ge K(1+\ln N)^K N^k.
$$

The estimator and constants may depend on $A,k$, independently of $N,m$.

# MOTIVATION

The third aim and [[motivation|M4 and M7]] ask whether the accuracy seen in cumulant propagation extends to every [[CLASSES|scalar-free random wide network]] whose fresh randomness enters as Gaussian vectors and matrices. The weights are random, so this is an average-case claim.

**Known cases.** [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.pdf|ARC’s theorem]] covers $k\ge1$ for polynomial MLPs with linear output in exact arithmetic. [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] covers orders zero and one for fixed-depth ReLU with a random readout and output clamp. In the untrained version of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] with $h_0=x_0$, $H=I$. The moment identities give a constant estimator through order $p$ and the contraction costs $O_\delta(N^{9/4+\delta})$ at higher orders. [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] controls rounding. [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]] gives polynomial advantage across the class.

With the final vector mean as readout, $V_N$ is of order $1/N$ and order zero asks for mean accuracy about $1/N$. Fourth cumulants can give corrections of that size with the same sign in each coordinate. These fit the tolerance but lie outside [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]].

**Reason for the conjecture.** Sharp selection uses a few fresh numbers and narrow windows. [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] rules out a whole vector of small nonzero entries. Small individual coordinates give narrow but low windows, so broad windows dominate. Fixed coefficients and no division leave no evident way to isolate narrow ones. Without selection, Gaussian corrections seem to be weight contractions costing at most $N^{k+2}$ at order $k$. For $\operatorname{tr}(ABC)$ the measured mean square contribution was $0.87$ to $1.14$ times $V_N/N$ over $50\le N\le200$. This suggests it matters first at order one, where [[resources/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS/THE_MATRIX_MULTIPLICATION_EXPONENT_IS_NINE_FOURTHS.pdf|the exponent 9/4]] fits below three.

**Possible obstruction.** A different mechanism could broadcast a few fresh numbers, or a necessary contraction might exceed $N^{k+2}$. First open cases include order two for ReLU, order zero with a matrix and its transpose, and order zero with a fresh inference matrix.

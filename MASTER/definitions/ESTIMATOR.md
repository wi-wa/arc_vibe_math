# Estimator

An estimator for $A$ with constant $\kappa$ is a program $B$ given $N,m$, the inference part of $A[N]$ and the number of advice bits. In at most $\kappa m t_I(A,N)$ steps it prints a circuit $B[N,m]$ costing at most $\kappa m t_I(A,N)$. Its inputs are drawn from the [[STAGED_PROCESS|model nodes]] $W$, the [[EXPLAINER|advice bits]] $\pi$ and private random inputs $R$ receiving independent fair bits independent of everything else.

# RELATION TO MOTIVATION

[[motivation|M2 and M7]] require one algorithm for all scales and budgets. The budget covers both printing and execution. Sampling prints copies and an average ([[SAMPLING_THEN_ENUMERATION|Theorem 5]]). Cumulant propagation prints arithmetic on the weights without private random inputs ([[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]]). Both can work without advice.

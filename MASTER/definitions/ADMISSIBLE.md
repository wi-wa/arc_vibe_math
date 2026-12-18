# Admissible

An [[ARCHITECTURE|architecture]] $A$ is admissible if $V_N>0$ for every $N$ and a constant $K_A$ exists such that for all $N$,

$$
N\le K_A(t_T(A,N)+t_I(A,N))
$$

and $A$ prints $A[N]$ within $K_A(t_T(A,N)+t_I(A,N))$ steps.

# RELATION TO MOTIVATION

[[motivation|M5 and M6]] require nonzero noise, at least linear growth and a limit on the adversarially chosen printer. A long computation cannot be hidden in a small circuit. An explainer or estimator with a proportional budget can repeat the computation ([[ADVICE_DEFEATS_THE_DIAGONAL_ARCHITECTURE|Theorem 16]]).

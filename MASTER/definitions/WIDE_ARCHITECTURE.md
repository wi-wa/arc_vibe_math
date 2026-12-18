# Wide architecture

A [[LOOP_PROGRAM|loop architecture]] is wide under the following conditions.

**(a)** Neither program uses repeat. $T_A$ uses Gaussian draws only.

**(b)** Precision is $b=\lceil\log_2(N+1)\rceil^2$.

**(c)** Variables are scalars, length-$N$ vectors, or $N\times N$ or $1\times N$ matrices.

**(d)** Coefficients are fixed rational numbers independent of $N$.

**(e)** Each instruction other than a Gaussian draw is one of the following.

1. Entrywise sum, product or maximum of two operands, each a vector, scalar or coefficient.
2. $v\gets N^{-1/2}Mu$ or $v\gets N^{-1/2}M^\top u$. For square $M$, $u$ is a vector. For $1\times N$ matrices it is a vector in the first form and a scalar in the second.
3. A vector mean $s\gets N^{-1}\sum_j v_j$.

**(f)** Only instructions of type 2 read matrices.

# RELATION TO MOTIVATION

[[motivation|M4 and M5]] motivate a narrow average-case class containing [[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.pdf|ARC’s random MLPs]]. Gaussian weights, fixed depth and $N^{-1/2}$ scaling keep coordinates of order one. The nonlinearities include ReLU and polynomials. No training selection requires explanation.

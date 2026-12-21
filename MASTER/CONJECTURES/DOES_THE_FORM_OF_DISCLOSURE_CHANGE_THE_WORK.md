# STATEMENT

**Question 14.** For the initialised network of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] at fixed depth $d\ge1$, compare two independent tests on its fresh input signs.

1. Reveal each sign with probability $1/4$, independently across coordinates.
2. Report every sign with independent symmetric flips of probability $1/4$.

Encode the first disclosure by a mask and the visible signs, the second by the reported signs. The other quantile bits stay fresh. For fixed $k\ge0$, allow advice-free [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer records]] of $\widetilde O(N^2)$ bits. For each test define its work exponent as the infimum of $\alpha\ge0$ such that combined printing and evaluation of cost $\widetilde O(t_I N^\alpha)$ achieve the order-$k$ error target on that test and the reference test. Use $+\infty$ if the set is empty.

Are the two exponents equal for every fixed $k\ge2$?

# MOTIVATION

[[ORDER_ONE_CHANNEL_CONVERSION|Theorem 48]] proves equality at orders zero and one for every fixed depth. For $k\ge2$ both exponents are at most $\lfloor(k-1)/2\rfloor+1/4$ by [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]]. [[FOURTH_MOMENT_OBSTRUCTION|Theorem 49]] rules out extending the same linear combination of coupled calls to these orders. A decoder may still use the weights in other ways.

[[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]] gives identical noise and optimal error for every fixed record. Efficient evaluation could still depend on the values of the posterior sign means. In the reveal experiment many monomials vanish, while in the noisy experiment every monomial is attenuated.

A common record at the larger work exponent follows by concatenating two records and selecting the appropriate decoder, up to arbitrary exponent slack. Equality of the **individual** exponents is the substantive question.

**Effect of training.** [[DISCLOSURE_AFTER_TRAINING|Theorem 53]] compares the same two channels when a common hidden environment generates three training examples. The observed training distributions agree, but withholding the matched report gives different limiting risks to a predictor with the full training history. That statement concerns statistical information before disclosure. This question concerns the computational cost after disclosure at initialization.

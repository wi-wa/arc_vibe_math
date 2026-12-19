# STATEMENT

**Theorem 33.** The architecture $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] is advice-free [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every integer $k\ge2$.

# PROOF

Order two is [[TWO_DENSE_WINDOWS_AT_ORDER_TWO|Lemma 8]]. It samples the dense product through random rotations ([[PRODUCT_SAMPLING_BY_ROTATION|Lemma 7]]) and evaluates the panels of the second dense layer by unequal rectangular products ([[UNEQUAL_RECTANGULAR_PRODUCTS|Lemma 6]]). Every order $k\ge3$ is [[TWO_DENSE_WINDOWS_FROM_ORDER_THREE|Lemma 9]], which uses the block algorithm of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]] and fast rectangular products. $\square$

# RELATION TO MOTIVATION

[[MECHANISTIC_TO_ORDER_K|Order $k$]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. $A_{{\rm win},d}$ with $d\ge2$ is the candidate obstruction in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]]: about $\frac2\pi(Nq)|T|\ln N$ of its windows are active, and enumerating them needs a dense product per pattern. For $d=2$ this theorem removes the obstruction from order two on, so $A_{{\rm win},2}$ has starting order $k_A\le2$ in Conjecture 3. Order one for $A_{{\rm win},2}$ and the architectures with $d\ge3$ remain open.

The estimator uses the matrix multiplication exponent through [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]]. By Theorem 24(b), forward-pass forms with polynomially bounded coefficients on $A_{{\rm win},d}$ need about $N^{k+1}$ passes for order $k$, so on $A_{{\rm win},2}$ estimators separate from forward-pass forms at every order $k\ge2$.

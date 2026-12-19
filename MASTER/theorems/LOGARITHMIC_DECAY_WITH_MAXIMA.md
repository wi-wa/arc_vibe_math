# STATEMENT

The polynomial decay hypothesis in [[POLYNOMIAL_DECAY_WITH_MAXIMA]] can be relaxed as follows. As in that theorem put $n=N$, $b=\lceil\log_2(n+1)\rceil^2$, and $c_n=\eta n^{-\sigma}$.

**Lemma 60.** For each fixed scalar-free gradient program with positive fixed step count there is a constant $C$ depending just on the programs and the step count such that if
$$
                              |c_n|=O(b^{-C}),
$$
and $A\in\mathcal A^\circ_{\rm gd}$, then $A$ has pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for all $k\ge0$. The conclusion on vectors of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] holds as well. Both loss and inference may use arbitrary maxima. The constant $C$ can be chosen independently of $k$.

This is Theorem 32(b), and it gives a subclass for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. We give details of the uniformity in $C$. In particular, one cannot infer all empirical moment estimates from one fixed logarithmic error times a polylogarithmic maximum.

# PROOF

## The choice of scales

Use the full schedule and proof in [[RESCALED_TRAINING_QUERIES]] with
$$
         \lambda_j=b^{-e_j},\qquad 0<e_1<\cdots<e_J,\qquad
                                 |c_n|\le\lambda_J .                \tag{1}
$$
Take $e_0=0$ and use the same degree constant $D$. We show first that the estimates giving the maximum bounds can use polylogarithmic constants **independent** of the $e_j$ once their successive gaps $e_j-D e_{j-1}$ are sufficiently large.

In the adaptive induction through a given prefix the following dependence suffices. Assume fixed bounds for the preceding coefficients of (4) there, for the shifts in the site columns and for the radius of the site ball. All three bounds have exponents independent of the $e_j$.

* The actual-piece value bounds use only (1), by the Lipschitz argument of that proof. The candidate derivative bound (5) there now contains $b^{D e_j}$. For fixed $e_j$ this is at most $n$ eventually, so (2) of [[EMPIRICAL_STEIN_ON_BRANCHES]] uses no dependent powers.
* The perturbation term in the derivative of (6) there is bounded by $b^{C_0+D e_{j-1}-e_j}$, with $C_0$ independent of the new exponents. Indeed the prefactor in (5) uses only the frozen polylogarithmic bounds, the ball radius and the finite program. The only need for smallness is to invert the perturbation after multiplication by a polylogarithmically bounded right inverse at baseline. Requiring $e_j-D e_{j-1}$ sufficiently large therefore supplies the stated derivative and inverse bounds independently of the $e_j$.
* The tube and variation estimates then have the same independence. The exceptional volumes for (7) there are at most $\lambda_j$ times a polylogarithm, by the baseline tubes at the radius given by the actual-piece value bounds times $\lambda_j$. Even if this radius exceeds one the same bound follows from the volume of the ball. Thus the factors $\lambda_j^{-1}$ cancel under integration.
* In [[EMPIRICAL_STEIN_ON_BRANCHES]] and [[ADAPTIVE_QUERIES_WITH_COMPARISONS]] only the above estimates, earlier powers and fixed formats enter the resulting powers. In particular there is no dependence on the conditioning of a pivot or on the size of the polynomial coefficients beyond the explicit derivative hypothesis.

This describes a finite induction in which each prefix records some lower bounds on the gaps between exponents, and supplies new polylogarithmic bounds independent of the exponents. Start with the Gaussian boxes, the projection bounds and the joint baseline pivot event. Take all the recorded lower bounds at the end. The resulting polylogarithmic maximum bounds hold simultaneously for all actual fields of training and ordinary inference outside probability $\nu$, for each fixed choice of exponents meeting the bounds.

Append the public computation of (4)–(5) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]]. The exponents in its maximum bounds in [[CONTINUOUS_QUERIES_AFTER_COMPARISONS]] can also be taken independent of the $e_j$. In (1) of that result only the already bounded integrated variations and value bounds enter. In the fixed-function estimate used there, the prefix polynomial coefficients and their Lipschitz bounds from (5) can be bounded by fixed powers of $n$ for large enough $n$, irrespective of the chosen fixed $e_j$. The additional operations are fixed tame functions with growth independent of them. Now fix the $e_j$ satisfying all the requirements, and take $C>e_J$.

## Returning to initialization

Use $\|\cdot\|_2$ for empirical $L^2$. Each ordinary forward value differs in this norm from its own initialization baseline by at most $b^{C_1}|c_n|$ for a fixed $C_1$. In fact, each starting update and each matrix correction has this bound by the maximum bounds. Propagate by the spectral norm and the polylogarithmic Lipschitz bounds, absorbing the fixed number of factors into $C_1$. This uses no reverse comparison. The same proof for the public calculation gives errors at most
$$
                         b^{C_1}(|c_n|+n^{-1/2})
$$
in empirical $L^2$ and in its scalar coefficients compared to the untrained public program with population constants as in [[RESCALED_TRAINING_QUERIES]]. The only extra errors are the fixed list of baseline empirical discrepancies. We continue to use the positive caps. Take $C>C_1+1$, so all these errors tend to zero. The individual retained Gram matrices keep their positive lower bounds and the private pivots stay bounded below with slack. The opposite spans in every individual pass then have ordinary orthonormal bases with entries bounded by $\operatorname{poly}(b)/\sqrt n$, since all the initial columns of those spans have polylogarithmic maxima. In particular none contains a coordinate vector.

The remaining constant bound needed for the dense calculation is that the rank corrections to the normalized matrices have bounded factorizations as in (8) of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]]. For an update $c_n a d^\top/n$ it suffices that
$$
                             |c_n|\,\|a\|_2\|d\|_2=O(1).
$$
This follows from the established polylogarithmic maximum bounds upon increasing $C$ again. For instance take the two Euclidean factors $\sqrt{|c_n|/n}\,a$ and $\operatorname{sgn}(c_n)\sqrt{|c_n|/n}\,d$. These prescribed bounds and all choices of $C$ so far are independent of the order.

## Estimation

Use [[FROZEN_TRAINING_NEAR_THE_ORIGIN]] for the microscopic gaps, aggregate gradients and transfer, using the rank and coordinate-vector conditions just established. The padded numerical preparation uses the same public tie convention as in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]]. All the bounds persist under the negligible errors, including the rank corrections using the factors just specified.

For inference without a live square, [[SCALAR_FREE_TERMINAL_SUMS]] uses the polylogarithmic site bounds and persistence of a positive fraction in the required open box. The latter follows from the empirical $L^2$ comparison as in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]]. For inference with a live square, apply the advice, conditioning and estimation argument of that proof. In detail, the checks from (7) onward of [[LAZY_TRAINING_WITH_POLYNOMIAL_LOSS]] use the following bounds.

1. The known parts of the conditioned matrices use a bounded number of outer products of factors of bounded ordinary Euclidean norm by the spectral estimate there and the rank correction estimate above.
2. All the public site values and the coefficients of the reference private formulas have polylogarithmic bounds, with the fixed positive lower bounds for retained private pivots. On the private boxes the reference functions have polylogarithmic bounds also. These suffice in (10)–(13) there for the errors, overlaps and local profiles.
3. All reference moments required at the given order can be **computed** with the indicated accuracy by local integration. They may be bounded by polylogarithms depending on the fixed order, as permitted in [[LOCAL_REFERENCE_DIRECTIONS]]. The program calculating the private reference itself and its positive pivots is independent of the order.

Thus no bound on arbitrarily high empirical moments by constants is needed. The same costs, printing and budget argument give all the claimed pairs. The vector dichotomy follows from the ordinary inference comparison and transfer exactly as in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]].

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

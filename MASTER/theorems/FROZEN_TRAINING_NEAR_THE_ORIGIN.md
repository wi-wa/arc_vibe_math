# STATEMENT

This refines the discrete coupling argument of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]]. It applies to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] for scalar-free training, without a decay condition beyond $c_n=\eta n^{-\sigma}=o(1)$ at the implemented rate, with $n=N$ and $\sigma$ as in [[CLASSES]]. We allow candidate comparisons and canonical choices as in [[INITIAL_REVERSE_PASS]]. As throughout, the step count is fixed.

**Lemma 57.** Use real Gaussians and exact arithmetic. Consider the individual retained forward programs in the training passes. On the event that in each pass the retained input lists for each matrix and orientation have full column rank, and no coordinate vector $e_i$ lies in any such input span, the probability of a nonzero **formal** candidate test polynomial having absolute value at most
$$
                   2^{-\lfloor b^{3/5}\rfloor+2}                    \tag{1}
$$
at any of the sites in its own formal coordinates, jointly with this event, is $O_D(n^{-D})$ for all fixed $D$. No quantitative bound on singular values is required. In particular, if the event holds outside probability $\nu$, the discrete and padded training transfers of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] hold with the same accuracy and tie convention.

# PROOF

## Quantitative invertibility at zero

Freeze all maximum choices throughout the training computation, including all sites, arbitrarily. Use independent coordinates for all original parameters and data. With exact arithmetic, the map from those arguments to the parameters just before a specified step and the full data list is polynomial of bounded degree independent of $n$. Use the original operations and their frozen reverse-mode arithmetic. We show that the derivative of this map **at the origin** has inverse norm at most two for all large $n$, uniformly over the frozen choices. This statement concerns the polynomial extension, regardless of where the choices are actually made.

At the origin all initial parameters and all data vanish. Starting from vector and row entries bounded by constants and normalized square matrices of entries bounded by a constant divided by $n$, all forward vector and rescaled reverse entries are bounded by constants. Indeed site operations have bounded values on bounded inputs, masks are bounded, and a matrix in either orientation has bounded absolute row sums.
The rescaling and rank corrections in [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]] show that each step preserves the stated bounds, increasing the constants a fixed number of times. The scalar loss itself is not used in any gradient calculation. The normalized matrices have bounded operator norms by the entry bounds.

Use ordinary Euclidean norms including the entries of the unnormalized matrices. Forward and rescaled adjoint derivatives in one step have bounded operator norm at these arguments. Indeed varying a square matrix in its normalized action costs at most the Frobenius norm of the unnormalized variation times the empirical $L^2$ norm of the vector, and site multipliers and frozen masks are bounded. The same holds for every rescaled square gradient, a sum of outer products divided by $\sqrt n$. Retaining all data as unchanged coordinates, the step derivative thus differs from the identity in operator norm by $O(|c_n|)$. Composition gives the claimed inverse bound.

## Nonvanishing and height

For a given site and test, let $g$ be the polynomial giving its formal coordinates as functions of the **current** parameters and data, freezing the preceding choices in its individual forward program. Use the identical linear combinations for skipped calls of [[INITIAL_REVERSE_PASS]], with rational coefficients. For any realized branch under the rank and coordinate-vector conditions of the lemma, $g$ has a surjective derivative at the current point. Indeed the triangular variations in the right-inverse proof of [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]] have nonzero diagonal. At a retained call on $x$, with normalized remainder $H$ in its own orientation and $Q$ projecting off earlier opposite inputs, the variation $(Qe_i)H^\top/\sqrt n$ changes the intended site by $\|Qe_i\|^2\langle H,x\rangle\ne0$. It leaves earlier answers unchanged to first order. Use this in the program with the skipped answers replaced, where each forward identity holds at the realized point. Initial site variables use their own variations.

Thus the polynomial $P(g)$ for a nonzero formal candidate $P$ is nonzero by the local open image. Every coefficient is a fixed rational-denominator combination of powers of $\sqrt n$ and its reciprocal with numerators bounded by $n^{O(1)}$.
This follows by expanding the fixed number of layers with fixed degree and at most polynomially many summands. There is no learning rate in this polynomial. Every nonzero coefficient has absolute value at least $n^{-C}$ with a uniform $C$. Clear the powers and denominators to obtain $A+B\sqrt n$ with integer $A,B$ of polynomial size. For nonsquare $n$ use the nonzero integer norm and bound the conjugate by a polynomial. For square $n$ the expression is integral.

Let $F$ be the preceding training map with frozen choices and data kept. Put $Q_*=P(g)\circ F$. Its polynomial coefficients need not satisfy the same arithmetic condition. Nevertheless some coefficient is at least $n^{-C'}$ in absolute value. Indeed at zero all fixed-order derivatives of $F$ are polynomially bounded by crude expansion, including the polynomial dimension factors. Write $D$ for a fixed degree bound on $P(g)$. If all coefficients of $Q_*$ are at most $\epsilon$, its derivatives through order $D$ at zero, including order zero, are at most $n^{O(1)}\epsilon$. The chain rule and the inverse derivative of $F$ at zero give the same bound on every derivative of $P(g)$ through order $D$ at $F(0)$. Induct on order, evaluating the order-$r$ differential on inverse images of unit vectors and subtracting the terms containing lower derivatives. Taylor expansion back to zero costs only another polynomial factor, since $F(0)$ has polynomial norm. Use the coefficient lower bound just proved.

## Slicing and transfer

At any original point in the Gaussian boxes, the same Taylor argument shows that some derivative of $Q_*$ through its fixed degree, including order zero, has norm at least $n^{-C''}$. For values within (1) the order must be positive. As in [[MULTIPLE_SMALL_STEPS_WITH_MAXIMA]], one can take a pure directional derivative from a polynomial-size list of fixed directions by polarization, with at most a further polynomial loss.

For each direction the actual computation on a line has only polynomially many intervals of fixed choices, since each of the fixed number of stages introduces polynomially many univariate tests of bounded degree. The two conventions used here, original training before the step and individual forward substitutions in the step, give the same true forward values and choices. On an interval use the indicated $Q_*$ restricted to the line. For a derivative of positive order $r$ at least $n^{-C''}$ in absolute value and the value bounded by (1), the root argument there gives length $O((n^{C''}2^{-\lfloor b^{3/5}\rfloor+2})^{1/r})$. The Gaussian density in the line direction is bounded. Summing over the polynomially many intervals, directions, sites and candidates proves the bound, without summing over all frozen global choices. Gaussian tails outside the boxes cost $\nu$.

On the complementary event all ties are on open cells in the formal coordinates of the individual pass. Thus they are identities in a neighborhood allowing independent changes of the current parameters, and arbitrary tie choices give the same aggregate real gradient, as in [[INITIAL_REVERSE_PASS]]. The forward and frozen reverse computations have polynomial bounds on polynomial boxes with polynomial error amplification. This gives the discrete and padded transfers exactly as in the cited proof, completing the lemma.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

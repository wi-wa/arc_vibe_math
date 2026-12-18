# STATEMENT

**Conjecture 5.** Let $1/2<\beta\le1$ and $N^\beta\le q(N)\le N$ for all sufficiently large $N$. For every $K$ and every algorithm for the [[GAUSSIAN_TRACE_PROBLEM|Gaussian trace problem]] with dimension $q$ and cost at most $N^2(1+\ln N)^K$ for all sufficiently large $N$,

$$
\liminf_{N\to\infty}\mathbb E(\widehat R-R)^2\ge1.
$$

# MOTIVATION

[[motivation|M6]] asks what it costs to recover a product planted in the conditional mean by training. By [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] part (b), this would rule out order zero for $A_{{\rm sel},0}$ even with advice and without scalar operands. Conversely, ruling out an advice-free order-zero estimator there would, by part (a), rule out error $\widetilde O(N^{-1/2})$ at near-quadratic cost for $q=N$. The input has about $N^2(\ln N)^2$ bits. Either conclusion would give a superlinear general-circuit lower bound for an explicit problem.

**Reason for the conjecture.** Returning zero has error tending to one. Retaining a fixed $q'$ out of $q$ terms $z_h^\top Bx_h$ gives error $(1-q'/q)\mathbb ER^2$ by orthogonality. A fixed gain this way needs a positive fraction of the columns. The [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.pdf|arithmetic exponent]] for the corresponding full product is at least

$$
\tau(\beta)=1+\beta+1/(4\beta)=2+(2\beta-1)^2/(4\beta)>2.
$$

The exact trace has the same arithmetic obstruction by [[resources/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES.pdf|differentiation]]. [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] bounds passes for linear combinations on the selection family.

**Possible obstruction.** Approximation might exploit the Gaussian input law or Boolean operations without arithmetic counterparts. The exact-product exponent stays two up to $\beta=1/2$. For the selector it suffices to rule out error $O((1+\ln N)^KN^{-1/4})$ for every fixed $K$ at $q\asymp N^{3/4}$.

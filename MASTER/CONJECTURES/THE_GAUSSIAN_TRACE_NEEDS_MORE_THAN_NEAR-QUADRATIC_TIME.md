# STATEMENT

**Conjecture 5.** Let $1/2<\beta\le1$ and $N^\beta\le q(N)\le N$ for all sufficiently large $N$. For every $K$ and every algorithm for the [[GAUSSIAN_TRACE_PROBLEM|Gaussian trace problem]] with dimension $q$ and cost at most $N^2(1+\ln N)^K$ for all sufficiently large $N$,

$$
\liminf_{N\to\infty}\mathbb E(\widehat R-R)^2\ge1.
$$

# MOTIVATION

[[motivation|M6]] asks what it costs to recover a product planted in the conditional mean by training. By [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] part (b), this would rule out order zero for $A_{{\rm sel},0}$ even with advice and without scalar operands. Conversely, ruling out an advice-free order-zero estimator there would, by part (a), rule out error $\widetilde O(N^{-1/2})$ at near-quadratic cost for $q=N$. [[THIN_TRACE|Theorem 36]] also gives a negative answer to [[IS_ADVICE_ENOUGH|Question 8]] under this conjecture, hence [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] and [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]]. The input has about $N^2(\ln N)^2$ bits. Either conclusion would give a superlinear lower bound in this uniform model, which charges both printing and circuit size.

**Reason for the conjecture.** Returning zero has error tending to one. Retaining a fixed $q'$ out of $q$ terms $z_h^\top Bx_h$ gives error $(1-q'/q)\mathbb ER^2$ by orthogonality. A fixed gain this way needs a positive fraction of the columns. The [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|arithmetic exponent]] for the corresponding full product is at least

$$
\tau(\beta)=1+\beta+1/(4\beta)=2+(2\beta-1)^2/(4\beta)>2.
$$

The exact trace has the same arithmetic obstruction by [[resources/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES.md|differentiation]]. [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] bounds passes for linear combinations on the selection family.

**All or nothing.** By [[A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES|Theorem 27]], for a given $q$ the conjecture is equivalent to the failure of each of the following, at near-quadratic cost:
- a gain $\mathbb ER^2-\mathbb E(\widehat R-R)^2\ge(1+\ln N)^{-C}$ for a fixed $C$ and infinitely many $N$;
- a correlation of the same size between a sign computed from uniform signs on the edges of $K_{N,N,q}$ and the normalised sum of the sign products over its triangles;
- error $O((1+\ln N)^{-A})$ for every $A$ along one subsequence;
- predicting the sign of that triangle sum with a fixed advantage.

So a weak estimate amplifies to an accurate one, and the conjecture is a statement about Boolean circuits on uniform signs.

**What the arithmetic exponent cannot show.** For $q=N$ and $N$ a power of two at least four, a Boolean circuit of size $O(N^2)$ has cubic Fourier part exactly proportional to the triangle sum, a trilinear form of rank at least $N^{9/4}$, yet almost no correlation with it ([[FULL_MATRIX-MULTIPLICATION_RANK_DOES_NOT_GIVE_CORRELATION|Theorem 28]]). So for Boolean circuits the rank of the cubic part is no lower bound on cost, and an argument from the arithmetic exponent $\tau(\beta)$ alone cannot prove the conjecture.

**Restricted lower bound.** For $\sqrt N\le q\le N$, [[SPARSE_PARITY_THRESHOLD|Theorem 39]] gives $O(N^{-\epsilon})$ correlation with the signed triangle sum for any bounded function of a fixed number of thresholds of at most $N^{2+\epsilon}$ parities each. The weights are arbitrary. This excludes (ii) of Theorem 27 in that class.

**Possible obstruction.** Approximation might exploit the Gaussian input law or Boolean operations without arithmetic counterparts. The exact-product exponent stays two up to $\beta=1/2$. For the selector it suffices to rule out error $O((1+\ln N)^KN^{-1/4})$ for every fixed $K$ at $q\asymp N^{3/4}$.

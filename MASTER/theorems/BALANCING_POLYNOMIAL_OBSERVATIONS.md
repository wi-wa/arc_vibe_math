# STATEMENT

**Lemma 12.** This is the algebraic preprocessing for [[CONDITIONAL_POLYNOMIAL_SUMS]]. Write $b$ as in [[WIDE_ARCHITECTURE]], with $\widetilde O$ absorbing fixed powers of $b$. All vector dimensions, polynomial degrees and exponents in polynomial bounds are fixed.

# PROOF

## Data

At site $i$ let $F_i$ be a polynomial vector in a bounded number of independent standard real normal coordinates $Z_i$. The output dimension is at most $p$ and the degree at most $d$. The coefficients are dyadic, of bit length $\operatorname{poly}(b)$ and magnitude $N^{O(1)}$. Site blocks are independent. Write
$$
m_i=\mathbb E F_i(Z_i),\qquad X_i=F_i-m_i,\qquad M_i=\mathbb E X_i X_i^\top,\qquad M_R=\sum_{i\in R}M_i.
$$
All moments used in this definition are untruncated. They are dyadic with polynomial bit lengths by the ordinary Gaussian moment formula and the fixed degrees. The same is true of all entries of $M_R$ by using a common dyadic denominator.

## Lemma

Fix a large constant $K$ and $\delta=b^{-K}$. In uniform cost $\widetilde O(N^2)$ one can partition the sites into $\operatorname{poly}(b)$ groups with the following properties.

- A total of $\operatorname{poly}(b)$ sites may be set aside for direct evaluation. Zero-variance groups need no conditioning.
- For each other group $R_0$, keep a maximal independent selection of the centred observation rows, using the Gram matrix $M_{R_0}$. Use these same rows for all the following tails $R\subseteq R_0$, writing $X_i,M_i,M_R$ also for the restricted objects. There is a chain starting at $R_0$ and ending at a tail of $\operatorname{poly}(b)$ sites, with $O(\log N)$ removals. For every tail, $M_R$ is positive definite. Let
$$
M_R=L_R L_R^\top,\qquad Y_i^R=L_R^{-1}X_i,\qquad
Q_i^R=L_R^{-1}M_i L_R^{-\top}.
$$
Here $L_R$ is the lower triangular Cholesky factor. The identities and inequalities are
$$
\sum_{i\in R}Q_i^R=I,\qquad
\operatorname{tr}Q_i^R\le\delta,\qquad
\tfrac13 M_R\preceq M_{R'}\preceq\tfrac23 M_R
$$
for every $i\in R$ and the next tail $R'$, when present.
- In particular $D_{R'R}=L_{R'}^{-1}L_R$ has operator norm at most $\sqrt3$. The matrix $B_R=L_R^{-1}L_{R_0}$ has smallest singular value at least one and operator norm $N^{O(1)}$.
- The entire original centred observation of a group is a linear function of its normalised sum $\sum_{i\in R_0}Y_i^{R_0}$, with coefficient norm $N^{O(1)}$.

All matrices used in the procedure can be approximated to any $\operatorname{poly}(b)$ bits within the stated cost.

## Group construction

There is a polynomial $P(b)$, chosen large enough below, such that all nonzero principal minors of all $M_R$ lie in $[2^{-P},2^P]$. This follows from the fixed dimension and bit bounds. In a set $S$ of size $n$, start with $R=S$ and at every step retain any maximal independent rows of the current sum. For a current site compute
$$
\ell_i=\operatorname{tr}(M_R^{-1} M_i)
$$
on these rows. The value does not depend on the independent row choice. Indeed every other observation row is a linear combination in the direct sum of the centred site polynomial spaces, so changing independent rows conjugates $M_R^{-1}M_i$ by a change of basis. In the zero-rank case set all $\ell_i=0$.

While some $\ell_i>H/n$ delete one such site, with $H$ a sufficiently large constant multiple of $(p+1)(P+1)$. A deletion either lowers the rank or, on the retained rows, lowers the natural logarithm of the determinant by at least $H/n$. In fact the determinant ratio equals $\det(I-M_R^{-1/2} M_i M_R^{-1/2})\le e^{-\ell_i}$. While the rank stays fixed, the same choice of independent rows continues to work: the kernel of a sum of positive semidefinite matrices can only grow under deletion. Thus at a fixed rank at most $2(\log 2)Pn/H$ deletions preserve rank, and at most $p$ deletions in total lower rank. For $n$ above a sufficiently large polynomial threshold, at least $n/2$ sites remain. Use this remainder as one group, and repeat on the deleted set. The sizes at least halve. Below the polynomial threshold set all remaining sites aside for direct evaluation. For a retained group of size $n_0$ the initial leverage bound is $H/n_0$ or better.

## Half-size tails

For each group and current tail $R$, write $m=|R|$. Keep the selected observation rows fixed. We describe a deterministic choice of $R'$ such that
$$
\big||R'|-m/2\big|\le h,\qquad
\left\|L_R^{-1}(M_{R'}-\tfrac12 M_R)L_R^{-\top}\right\|_{\rm op}
\le h\max_{i\in R}\ell_i,\qquad h=1+p(p+1)/2.
$$
Take the vectors consisting of 1 and the upper triangle of $M_i$. Start all their weights at $1/2$ and preserve their weighted sum. If more than $h$ weights are strictly fractional, use a nonzero dependence among at most $h+1$ such vectors and move along it until one of the weights reaches 0 or 1, staying in the unit cube. Round the final at most $h$ fractional weights arbitrarily. The resulting subset obeys the stated estimates by the triangle inequality.

The calculation has a polynomial-bit implementation even though it may take $m$ moves. Process the vectors one by one. Maintain linearly independent fractional vectors representing the residual half-sum of the processed vectors after the integral choices. Upon insertion of one new vector use a dependence if needed and remove the weights that reached an endpoint, until the fractional vectors are independent. There are at most $h+1$ active vectors per insertion. With independence the remaining weights are uniquely determined by a small rational system with right side a sum of the original dyadics and their halves. Recompute or reduce them at that point. All determinants, endpoint comparisons and the boundedly many operations per insertion have polynomial bit lengths.

Choose a stopping threshold $m_*$ a sufficiently large polynomial multiple of $H/\delta$ depending on $p$. Stop on reaching $m\le m_*$. Initially $\ell_i\le H/m$. Along the construction $\ell_i\le2H/m$ suffices. To verify, assuming this bound so far, the normalised covariance in the next tail is between $(1/2-2hH/m)I$ and $(1/2+2hH/m)I$. In particular it lies between $I/3$ and $2I/3$ when $m>m_*$. In moving to the next tail the quantity $m\max_i\ell_i$ grows by a factor at most
$$
\frac{1/2+h/m}{1/2-2hH/m}\le \exp(C_p H/m).
$$
The sizes decrease by a factor at most $2/3$, so the sum of the reciprocals before stopping is at most $3/m_*$. The accumulated factor is less than two. The last size is at least $m_*/3$ for any group starting above the threshold. The group construction can directly set aside any smaller groups, keeping the total set aside polynomial in $b$. Thus all leverage bounds are at most $\delta$ by choice of $m_*$. The transition bounds follow from the covariance inequalities and the logarithmic number of removals.

## Observation recovery and cost

In each group, including zero-rank ones, the selected polynomials span the original summed centred polynomial vector as random variables. Their relations are polynomial identities because the joint Gaussian has full support. The vector of normalised sums has identity covariance. Hence each omitted row is the corresponding row of cross-covariances with these normalised sums applied to them. Its coefficient norm is the standard deviation of that row, bounded by $N^{O(1)}$. In particular no instability in nearly dependent rows enters the recovery. The same identities hold when the normal variables are truncated later.

The selection of independent rows, determinant tests and leverage comparisons are exact rational operations on polynomially many bits per entry. All Cholesky operations can be performed afresh from the corresponding original dyadic Gram matrices. Since true nonzero pivots are ratios of bounded-length determinants and the dimension is fixed, polynomial guard precision suffices even to approximate the normalised polynomial coefficients and the transition matrices. The coefficients of $Y_i^R$ are bounded by $C_{p,d}\sqrt{\ell_i}$: in the fixed-dimensional polynomial space the Gaussian $L^2$ norm is a norm equivalent to the coefficient norm. There is no growth in the number of algebraic extensions along the chain.

A scan through the sites per deletion, using masks for unused iterations, costs at most $\widetilde O(N^2)$. The group count and number of tails per group are logarithmic. The half-size procedure uses bounded-size registers and scans. The uniform circuit construction and printing therefore meet the stated bound.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

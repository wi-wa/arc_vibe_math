# STATEMENT

**Lemma 21.** This gives another positive case of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. The parameter of a reduction may itself be the result of earlier random reductions. Its distribution need not be continuous.


Let $A\in\mathcal A_{\rm gd}$ of [[CLASSES]]. Consider real inference as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], with dyadic approximations of coefficients and normalisations. Allow a fixed number of stages, each supplied with a scalar $y$ computed by the preceding program, and a block $Z_i$ of boundedly many new independent standard normals at each site $1\le i\le N$. A stage forms a fixed tuple
$$
G_i=g_i(y,Z_i)
$$
by ordinary local operations of [[WIDE_ARCHITECTURE]], also using model-dependent coefficients. All coordinates in a block can be reused freely within that tuple. The stage can return a fixed list of reductions
$$
\sum_i c_{ri} G_{i,r} \tag{1}
$$
with model-dependent weights. A block may be empty. An arbitrary fixed number of previously obtained scalars can multiply these sums and enter subsequent scalar computations, including maxima. The fresh blocks of different stages must be disjoint and independent of the preceding computations. Earlier randomness can enter a stage through the parameter.

The following conditions suffice for advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every $k\ge1$.

1. Without live square products the inference reduces to such stages and ordinary scalar computations. No local data from a stage are needed later except through its returned sums.
2. With live square products a stage may return $\widetilde O(N)$ weighted sums, including dense linear images of $G$ and the coordinates of $G$ themselves. The mixing matrices and the local model-dependent coefficients can be prepared as in the dense case of [[LOCAL_MAXIMA_AND_SELECTORS]]. Between stages arbitrary ordinary operations costing $\widetilde O(N)$ per column are allowed, including the fresh square simulation of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. All square **model** products must be accounted for in the stage sums, their model precompositions, or the stated inexpensive operations. A local tuple may be used again in the inexpensive operations. Any later stage with new normals uses only its own local model data and the newly supplied scalar as parameters of its $g_i$.

In the local case the coefficients can be prepared in $\widetilde O(N^2)$ in the same manner. In both cases the ordinary computations, equivalent representations and size bounds are understood as in [[LOCAL_MAXIMA_AND_SELECTORS]]. Here $\widetilde O$ hides a fixed power of the precision $b$, and $\nu$ is $O_C(N^{-C})$ for every constant $C$.

For instance, after taking a random sum one can compute another random sum of functions such as
$$
g_i(y,z)=w_i\big((a_i+y^2)z_1-(z_2+y b_i)_+\big)_+
$$
with new Gaussian entries and model data $w_i,a_i,b_i$. Both the threshold and the parameter can be at small scales. A later stage can repeat this construction with the new sum as parameter.

# PROOF

## A common choice with fixed masks

Suppose $m$ must be drawn from probabilities $b_m(t)$ as in [[ONE_PARAMETER_CHARTS]], common to the sites for a given column. Use an alias table of power-of-two size $Q$ in $[n+1,2(n+1))$, padding by zero probabilities. Each slot $u$ offers two labels $d_{u,0},d_{u,1}$ and a probability $p_u\in[0,1]$. Choosing a uniform slot and using the second label with probability $p_u$ gives the prescribed distribution.

For an explicit construction multiply all probabilities by $Q$. Pair an unassigned entry of mass at most one with another of mass at least one. Fill one slot by taking the smaller entry completely and the deficit from the larger, deleting the smaller. The remaining total is again the number of entries. If all remaining entries equal one use deterministic slots. This gives the table in polynomial time, with rational bit lengths polynomial for the rational $t$ of a grid query. The binomial probabilities have a common denominator of polynomial length.

Use the first $b$ binary digits of $p_u$ rounded down, with the case $p_u=1$ implemented deterministically. A uniform variable $V$ chooses digit $\ell$ on $[2^{-\ell},2^{1-\ell})$ for $1\le\ell\le b$ and chooses a residual slot on $[0,2^{-b})$. Use the digit itself as the success bit, with zero on the residual slot. The success probability agrees to $2^{-b}$. Thus two independent scalar uniforms, one for the slot and one for the digit, select a **fixed** mask in a family of $\operatorname{poly}(b)$ boxes. For each mask $h$ the resulting label $m_h(t)$ is computed once per column. No mask boundary depends on $t$. The marginal error of the choice is at most $2^{-b}$ in total variation. Each site has its own two uniforms.

## Grouping the queries

For a batch of $L$ columns, a power of two in $[N^{k+1},2N^{k+1})$, store each parameter as a dyadic on a fixed grid of polynomial bit length. The precision is specified below. At each site construct the intervals of [[ONE_PARAMETER_CHARTS]] at accuracy $b$ for the whole tuple $g_i$. Pad the grid of integer indices to a power-of-two length, and decompose every interval into disjoint maximal nodes of the binary interval tree. This takes polynomially many nodes per site since at most two maximal nodes of each size are needed per interval. It is computed by binary arithmetic on the endpoints, without listing the grid.

Each query column sends a request to every ancestor of its grid position, including the leaf. Sort the requests and site records by node. Drop nodes lacking sites or queries. For a retained node $v$, denote the two counts by $n_v$ and $s_v$. Then
$$
\sum_v n_v=\widetilde O(N),\qquad \sum_v s_v=\widetilde O(L),\qquad
\sum_v (n_v^2+s_v)=\widetilde O(N^2+L). \tag{2}
$$
For every pair of site and query there is exactly one common retained node. At $v$ all sites use the same parameter subinterval. Recompute the polynomials of the conditional sampler there, using a common Bernstein degree chosen by a polynomial upper bound for all sites. This preparation costs $\operatorname{poly}(b)$ per site occurrence, including rescaling $t$ to that subinterval.

## The ideal stage and its fast evaluation

At each node assign the queries distinct consecutive local column numbers. Choose a power-of-two batch length at least $\max(n_v^2,s_v,2)$ and less than twice this maximum. Use independent affine torus seeds as in [[FAST_SUMS_ON_BOXES]], separately per site occurrence, per uniform component and per node. These produce the slot, digit and polynomial arguments $U$ of the sampler. For one query, each site uses its one occurrence at the node determined by that parameter. At such an occurrence write the local sampler as
$$
\sum_h\sum_{m=0}^n\sum_{a=0}^{D}
\mathbf1[m_h(t)=m]\,t^a\,\mathbf1[\text{mask }h]\ P_{i,m,a}(U), \tag{3}
$$
expanding the polynomial $P_m(t,U)$ of [[ONE_PARAMETER_CHARTS]] in $t$. Its coefficients $P_{i,m,a}$ are box polynomials of $U$. The masks use separate uniform arguments. The first two factors in (3) do not depend on the site. The last two do not depend on the query parameter except through membership in the node.

For each $h,m,a$ and each output coordinate, use [[FAST_SUMS_ON_BOXES]] on the list over sites at this node of the last two factors, including the desired weights. Then multiply by the first two factors and sum, in each column. Finally add the node contributions by global column number. This implements (1) and its dense versions. Polynomial factors from the number of lists and masks are absorbed by the tilde.

Write $D_0=1$ in the local case and $D_0=N$ in the dense case. By (2) the total evaluation cost including all padded columns is
$$
\widetilde O\left(D_0\sum_v(n_v^2+s_v)\right)
=\widetilde O(D_0(N^2+L)). \tag{4}
$$
Here the box lemma uses the ambient precision $b$ throughout, even at small nodes. In its proof replace $1/N$ by $1/n_v$ and $L$ by the node batch length. There are $\operatorname{poly}(b)n_v$ site terms per basic list and the large-box mode count is $\operatorname{poly}(b)n_v^2$. The expected small-box hits are bounded by $\operatorname{poly}(b)$ times the node batch length. The numerical and omission estimates use the ambient $b$, so the exception probabilities remain negligible after summing over all nodes. Use a **single** overflow array bound for the sum of the small-box counts across all nodes and lists, as in that lemma. A sufficiently large constant in the capacity makes the probability of any overflow at this stage at most $1/(4r)$ for $r\ge1$ the fixed total number of stages, conditionally on every array of incoming parameters.

To print these computations despite the variable lengths, group nodes by the powers of two rounding up $n_v,s_v$. For size bounds $n',s'$ allocate at most $C\operatorname{poly}(b)\min(N/n',L/s')$ slots for nodes of this type, rounding up, by the first two bounds in (2). Thus the allocated $n'^2+s'$ times the slot count is $\widetilde O(N^2+L)$ per type. There are polynomially many types in $b$. Route the sorted records to padded slots by scans and sorting. The box procedure can pool the small-box search intervals across all types at every bisection depth, recording the destination and local column range. Completed leaves can be retained until the last level. All array bounds can thus be fixed by the printer. Weighted lists in the dense case use addressed reads by sorting as in Theorem 8. If a stage returns local values, those can just be included using identity rows.

## Independence through adaptive stages

Consider the ideal calculation using the affine uniform points in (3), before the fast numerical evaluation and overflow checks. Include the finite digit rule and all polynomial approximations in its definition. Conditional on all previous columns, the node requests and local column indices are fixed. For one column the inputs of distinct sites are independent. For two distinct columns, at any shared site occurrence the two local indices are distinct, so the two uniform points are independent by the torus argument. Different occurrences have independent seeds. Thus the two whole columns of new draws have product law given the past. Further, the one-column transition law depends only on that column's own parameter and the model. The site partition is model-dependent, and the containing node is determined by the one parameter. It is unaffected by how many other requests landed there. The torus point is uniform regardless of rank within the node.

Consequently the ideal columns are pairwise independent given the model by induction, also after any separate scalar operations or cheap dense simulation. The same argument permits fresh independent column randomness used for numerical quantisation below. The node computations are a means to evaluate this particular law. We do not claim independence after testing overflow.

## Precision and errors

Use independent randomised rounding at each stage output of the ideal calculation. More precisely, with $\Delta=2^{-b}$ and $D$ independent uniform on $\{0,\ldots,2^b-1\}$, quantise $x$ to
$$
\Delta\left\lfloor x/\Delta+2^{-b}D\right\rfloor .
$$
The error is at most $\Delta$. On two values within $2^{-2b}$ the same offset gives different quantisations with probability at most $2^{1-b}$, by counting the grid positions between the two cutoffs. Clamp to the fixed polynomial-magnitude box if necessary. The parameter grids can be fixed in advance using the polynomial bounds on the true program, with slack, and a fixed polynomial number of fractional bits for the ordinary calculations. The fixed number of ordinary operations between stages can use identical finite-bit routines in the ideal and implemented computations, including separate finite draws for the scalar Gaussians. In the dense case use the finite-precision projection simulation with its padding as in Theorem 8. All incoming parameter values then lie on the prescribed grids. The random rounding ensures agreement **between implementations of a stage** without a regularity assumption on its output distribution.

For comparison to true inference, couple the stages successively in one column. Given its parameter, (3) couples to $g_i(y,Z_i)$ with value error at most $2^{-b}$ except with probability at most $2^{1-b}$ by the conditional sampler and the choice error. The comparison normals have the prescribed fresh law even given the past. Error in the parameter itself is propagated through the original local operations, which are polynomially Lipschitz on the boxes. No derivative of the sampler as a function of $y$ is used. The number of stages is fixed, model bounds are polynomial, and every summation is polynomial in length. The initial normal coupling, fixed constants, real arithmetic transfer and possible padded fresh matrix simulations therefore give the same negligible errors as in Theorems 8 and 9. In particular the $2^{-b}$ value and rounding errors remain negligible even with amplification $N^{O(1)}2^{O(b^{3/4})}$ through the padded normalisations. With $Y_s$ the ideal clipped output,
$$
|\mathbb E[Y_s\mid W]-\mu_N(W)|=\nu,\qquad
\mathbb E\operatorname{Var}(Y_s\mid W)=V_N+\nu.
$$

For comparison to the implemented batch, couple the torus seeds by truncation as in the box lemma. If the earlier quantisations agree, all current queries and lists agree. For the sums from the box procedure request sufficiently many polynomially bounded bits that the recombined value before quantisation differs from the ideal by at most $2^{-2b}$, except on overflow or with probability $\nu$. This is possible by (3), the polynomial length bounds, and $0\le t\le1$. Compute the rational alias probabilities and their selected digits exactly at the grid point. Share the offsets with the ideal computation. Given the inputs to a quantisation its disagreement probability is at most $2^{1-b}$ on the good comparison. A union bound over polynomially many quantisations suffices. In particular the ideal conditional estimates apply at the first possible disagreement, without conditioning on any later decisions. By the stage overflow bound along the ideal histories, a full implemented trial has probability at least $1/2$ of no overflow for large $N$, uniformly given the model. Except for probability $\nu$, a successful trial agrees with its coupled ideal batch at all quantisations.

The ideal average has mean squared error at most $V_N/L+\nu$ by pairwise independence. As in the last part of [[FAST_SUMS_ON_BOXES]], use the first non-overflow trial among $b$ independent full trials. Conditioning on success costs at most a factor two in the ideal error given the model. The probability of no success and the errors of the comparison are negligible, with all answers clipped. The resulting mean squared error is $O(V_N/L)+\nu$.

Finally (4) is $\widetilde O(N^k t_I)$ by the live-vector and live-square bounds of Theorem 8. It covers the model preprocessing, the $b$ trials, ordinary computations and uniform printing. The scalar-only case, final clipping and rounding, small-budget fallback and absorption of $\nu$ by regularity are as in [[FIRST_DENSE_PRODUCT]]. This proves the stated positive orders.

## Scope

A reduction such as $\sum_i (Z_i-\operatorname{mean}Z)_+$ with the same draws used twice does not directly have the stated independent-stage form. Nor does the theorem treat arbitrary local functions of two or more independent previously computed scalar parameters, or a maximum of many dense model responses that drives another model product.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

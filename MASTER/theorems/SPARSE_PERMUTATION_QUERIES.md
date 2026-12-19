# STATEMENT

**Lemma 38.** We extend [[PERMUTATION_AVERAGED_QUERIES]] using [[WICK_SUMS_ON_GRAPHS]]. In its theorem replace condition (1) on all query directions by
$$
       \max_j|u_{i,j}|\le\widetilde O(n^{-\delta}),\qquad
       \left|\sum_j u_{i,j}\right|\le\widetilde O(n^{1/2-\delta})       \tag{1}
$$
for **any fixed** $\delta>0$. All its conclusions still hold. For example the unit vector on a random subset of $n^\alpha$ sites, constant positive there and zero elsewhere, satisfies these bounds for $0<\alpha<1$.

One may also allow the public data to specify a partition of the sites into $\widetilde O(1)$ classes of size at least $n/(\log n)^{O(1)}$. In this case require permutation invariance only within classes and require the sum bound in (1) separately within each class. The partition must be available under the precision and complexity conditions for the public data. We give the proof including this version.

# PROOF

## Independent overlap

Reduce $\delta$ to at most $1/4$. For two independent directions given the public data, apply independent uniform permutations to the second vector within classes. Take good vectors $u,u'$ satisfying (1) and the unit norm bound. Expand the even moment of order $d$ of the scalar product. For a partition of the $d$ positions into $v$ distinct indices with multiplicities $r_1,\ldots,r_v$ and given classes for these indices, the term is a product of two sums
$$
                     \sum_{j_1,\ldots,j_v\ \mathrm{distinct}}
                                   \prod_{a=1}^v u_{j_a}^{r_a}
$$
and its counterpart for $u'$, with the indicated class restrictions, divided by the number of allowed index lists. The denominator is at least $n^v/(\log n)^{O_d(1)}$ for large $n$. A singleton power sum has size $\widetilde O(n^{1/2-\delta})$, and powers of order $r\ge2$ have sum in absolute value at most $\widetilde O(n^{-\delta(r-2)})$ by the unit norm and maximum bounds. Thus a power sum of any order $r$ is bounded by $\widetilde O(n^{1/2-\delta r})$. The bound also holds after merging indices in inclusion-exclusion, with $r$ the new total multiplicity. So each distinct-index sum has size at most $\widetilde O(n^{v/2-\delta d})$ and the moment is $\widetilde O(n^{-2\delta d})$, including the polylogarithmic number of class assignments. Bad vectors contribute negligibly by the unit norms. This gives (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]], hence arbitrary inverse polynomial accuracy at a fixed Hermite degree as before.

## Counting the vertices to fix

Use the coefficient formula (4) and notation of [[PERMUTATION_AVERAGED_QUERIES]]. For every exact equality partition $\pi$ of the endpoints and assignment of a class to each vertex, use the average $B_\pi$ over distinct labels from the indicated classes. Put a pin on a vertex in either of the following circumstances.
* It has at least two outgoing edges.
* It has one outgoing edge, with time $t$, and some incoming edge has time at least $t$.

Here directions of edges refer to queries, even for transposed entries. Write $p_\pi$ for the number of pins and $v_\pi$ for the number of vertices. The simple undirected graph after deleting pins is a forest. Otherwise orient a simple cycle by choosing one edge of the original graph along each link. Each cycle vertex has at most one outgoing edge and the numbers of vertices and edges are equal, so this is a directed cycle. Times must increase strictly around it. The same argument excludes a directed loop or directed two-cycle without a pin.

The main bound is
$$
                           |B_\pi|
                   \le\widetilde O(n^{-(v_\pi+p_\pi)/2}) .           \tag{2}
$$
It holds outside a negligible event, and for positive degree $e$ with $p_\pi=0$ there is an additional factor $n^{-\delta}$. To prove this, in the numerator use inclusion-exclusion over equalities between vertices. A block $J$ of that expansion has site sum $\sum_i\prod_{a\in J}g_a(i)$ in one class, using the vertex factors defined in [[PERMUTATION_AVERAGED_QUERIES]]. We will bound it by $\widetilde O(n^{(|J|-p_J)/2})$, where $p_J$ counts the original pins in $J$.

* With at least two outgoing factors the sum is $\widetilde O(1)$ by Cauchy–Schwarz for two unit vectors, the unit coordinate bounds for the rest and polylogarithmic bounds for the Gaussian responses.
* With just one outgoing factor it is $\widetilde O(\sqrt n)$ by Cauchy–Schwarz. This suffices unless $J$ consists of one pinned vertex. In that case take the latest time among its incoming factors. The Hermite polynomial of positive degree in that response is centered. All other weights are measurable before this response and have joint $\ell_2$ norm at most a polylogarithm, since the outgoing unit vector is already chosen. The conditional weighted sum is $\widetilde O(1)$ outside probability $\nu$. Indeed truncate the fresh normal coordinates at $(1+\log n)^2$, recenter and apply the bounded-difference exponential inequality with the sum of squared bounds controlled by the squared weight norm. Truncation and centering errors are negligible.
* With no outgoing factor the bound $\widetilde O(n)$ suffices unless $J$ is a singleton. For a singleton use the same conditional centered argument at the latest incoming time, this time with joint weight norm $\widetilde O(\sqrt n)$. There are no isolated vertices.

These bounds give (2) after division by the number of allowed lists. If there are no pins and $e>0$, some vertex with an outgoing edge has no incoming edge, since there is no directed cycle. For its singleton block use the sum bound of (1), saving $n^\delta$. In any larger block containing this vertex the first or second bullet saves at least $n^{1/2}$ beyond the required bound. This proves the improvement. All exceptional contributions to fixed moments are negligible by the unit norms, moment bounds on normal coordinates and polynomially many operations at fixed degree.

## Error and cost

As in [[PERMUTATION_AVERAGED_QUERIES]], let $V_*=\mathbb E\operatorname{Var}(F\mid\Theta)$ and choose the fixed cutoff for a sufficiently large inverse polynomial accuracy. By (2), the squared norm for one positive-degree exact partition, assignment and choice of classes is bounded by
$$
            \widetilde O(n^{-p_\pi}V_*)+\nu,
$$
with an additional factor $n^{-2\delta}$ on the main term if $p_\pi=0$. This uses $O(n^{v_\pi})$ possible labels. There are only polylogarithmically many terms, hence the variance decomposition again gives $V_*=O(V_N)$.

Use $L=n^{k+1}$ pairs of independent simulations, centering by subtraction, and estimate the coefficients of the exact partitions as before. For a fixed assignment of classes to the original endpoints, invert the equality-partition relation using partitions consistent with these classes. Upon merging two vertices the number of pins increases by at most one. Thus if $\tau$ refines $\pi$,
$$
                       v_\tau+p_\tau\ge v_\pi+p_\pi .
$$
Consequently the inverted coefficient $b_\pi$ of the unrestricted labeling sum and its estimate satisfy
$$
\begin{aligned}
             \mathbb E|b_\pi|^2
                &\le\widetilde O(n^{-v_\pi-p_\pi}V_N)+\nu,\\
       \mathbb E|\widehat b_\pi-b_\pi|^2
                &\le\widetilde O(n^{-v_\pi-p_\pi}V_N/L)+\nu .
\end{aligned}
$$
These inequalities hold for random public classes as well, indexing them in a list of fixed polylogarithmic capacity with missing choices set to zero. The coefficient computations are independent of $G$ given $\Theta$.

For the unrestricted sum $W(H)$ use the class masks as unary weights. The actual ordering of the two indices of each matrix is used for this evaluation. Apply [[WICK_SUMS_ON_GRAPHS]] with the $p_\pi$ specified pins. The error in
$\widehat b_\pi\widehat W-b_\pi W$ is the sum of two contributions. The term $(\widehat b_\pi-b_\pi) W$ has squared norm $\widetilde O(V_N/L)+\nu$ by the $O(n^{v_\pi})$ Wick norm bound. The squared norm of $\widehat b_\pi(\widehat W-W)$ is bounded by
$$
   \widetilde O(n^{-v_\pi-p_\pi}V_N\, n^{v_\pi+p_\pi-k-1})+\nu
                       =\widetilde O(V_N/L)+\nu .
$$
Both use conditional independence and estimates uniform in the public data for the matrix sums. This includes the case $p_\pi>k$ where the graph is simply omitted. The cost is $\widetilde O(n^{k+2})$ for the matrix sums and all independent simulations. The constant term, Hermite tail, precision and printing are handled as in [[PERMUTATION_AVERAGED_QUERIES]]. This proves the stated extension.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

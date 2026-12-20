# STATEMENT

**Lemma 39.** This extends the method of [[PERMUTATION_AVERAGED_QUERIES]] for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. Which sites can be permuted together may depend on the model and on private data drawn in a simulation. In particular the partition can be obtained by affine tests on several fresh numbers with arbitrary public coefficients. Even singleton classes are allowed.

Use the representation, notation and hypotheses 1, 3 and 4 in [[PERMUTATION_AVERAGED_QUERIES]]. Fix $k\ge1$. Replace hypothesis 2 by the following assumptions.

* The seed in the independent simulation includes a variable $T$. Conditional on $\Theta,T$, the joint law of the query directions, responses and output is invariant under every simultaneous site permutation preserving a partition $P(\Theta,T)$. The output is fixed by the permutation. The site labels specifying this partition belong to a fixed list of $\widetilde O(1)$ names. The labels can be included in the independent simulation at the stated cost, with negligible probability of a discrepancy. The variable $T$ itself can have arbitrary distribution given $\Theta$.
* Except with negligible probability in the independent simulation, each query direction satisfies
$$
        \max_j|u_{i,j}|\le\widetilde O(n^{-1/2}),\qquad
        \left|\sum_{j\in J}u_{i,j}\right|
                  \le\widetilde O\big(\sqrt{|J|/n}\big)             \tag{1}
$$
for every nonempty class $J$ of this simulation.
* Given the public data, on every subset of $r\ge1$ sites the assignments of their labels as $T$ varies have at most $\widetilde O(r^d)$ different values for some fixed $1\le d<4k$. It suffices for this bound to hold on the $n^k$ simulated assignments used below, except on negligible probability. Alternatively, the last assumption can be replaced by the ability to order those assignments in $\widetilde O(n^{k+2})$ cost and printing so the total number of changes of site labels is $O(n^{k+3/4-\eta})$ for some fixed $\eta>0$, except on negligible probability.

Then $A$ is [[MECHANISTIC_TO_ORDER_K|mechanistic to order $k$]], advice-free if the representation needs no advice. In particular the dimension allowed at order one includes one, two and three in the affine test example of [[MOVING_SITE_PARTITIONS#Ordering affine tests|Ordering affine tests]].

# PROOF

## Ordering affine tests

This supplies the ordering used with [[MOVING_VERTEX_WEIGHTS]]. Tildes permit fixed powers of $\log n$ in circuit cost and printing time. The data are of polylogarithmic bit lengths per entry.

Consider a list of $q$ strings on $m$ positions, for positive $m,q$ polynomially bounded in $n$. Suppose on every choice of $r\ge1$ positions the number of different projected strings is at most $\widetilde O(r^d)$ for a fixed $d\ge1$. In $\widetilde O(mq)$ cost and printing a randomized Boolean circuit orders the strings so that, except with probability negligible in $n$, the Hamming distances between successive strings have sum
$$
                   \widetilde O\big(m q^{1-1/d}\big).                \tag{1}
$$
The circuit can also report a failure if its prescribed bound is exceeded. This applies to arbitrary strings under the projection hypothesis, without a sampling or density assumption.

Randomly permute the positions once and sort the strings lexicographically in that order. For each power of two $r\le m$ and each pair at distance $b$, the probability that their first $r$ positions agree is at most $(1-b/m)^r$. Hence outside a negligible event every pair agreeing on that prefix has distance at most $m(1+\log n)^2/r$, simultaneously at all these lengths by a union bound.

Charge a pair of consecutive sorted strings that agree on the first $r$ positions and differ within the first $\min(2r,m)$ positions to level $r$. At most $\min(q,\widetilde O(r^d))$ such pairs occur, since the longer prefixes form contiguous blocks and the pair must cross a boundary between them. The contribution at this level is at most
$$
     \widetilde O\left(m\min(q/r,r^{d-1})\right)
               \le\widetilde O\left(m q^{1-1/d}\right).
$$
The pairs differing already at the first position cost $\widetilde O(m)$ altogether. Summing the logarithmically many bounds proves (1). Independent random keys with $\lceil(1+\log_2 n)^2\rceil$ bits implement the initial permutation up to a negligible tie probability. Sorting networks on records containing the full strings, lexicographic comparisons and routing give the stated cost.

### Affine tests

For example, take $q$ arbitrary points of $\mathbb R^d$ and use the signs of $m$ affine tests. Weak and strict inequalities and ties are allowed. For any selection of $r$ tests there are $O_d(r^d)$ sign vectors at these points. Indeed, to account for equality, replace each affine test by two parallel tests with opposite sufficiently small shifts of the constant term. On the finite list of points this encodes its three signs by strict signs without ties. An arrangement of $a$ affine hyperplanes in $d$ dimensions has $O_d((1+a)^d)$ open full-dimensional cells. Adding one cuts at most as many old cells as the induced arrangement on the added plane has cells, giving this bound by induction on the dimension and number of planes. Constant tests are harmless. Applying (1) to the strings of computed signs therefore gives the desired ordering. The argument also covers a site label computed from polylogarithmically many such tests per site, since $r$ site labels use $\widetilde O(r)$ tests.

## Sparse queries

We extend [[PERMUTATION_AVERAGED_QUERIES]] using [[MOVING_VERTEX_WEIGHTS#Wick sums on graphs|Wick sums on graphs]]. In Lemma 34 replace condition (1) on all query directions by
$$
       \max_j|u_{i,j}|\le\widetilde O(n^{-\delta}),\qquad
       \left|\sum_j u_{i,j}\right|\le\widetilde O(n^{1/2-\delta})       \tag{1}
$$
for **any fixed** $\delta>0$. All its conclusions still hold. For example the unit vector on a random subset of $n^\alpha$ sites, constant positive there and zero elsewhere, satisfies these bounds for $0<\alpha<1$.

One may also allow the public data to specify a partition of the sites into $\widetilde O(1)$ classes of size at least $n/(\log n)^{O(1)}$. In this case require permutation invariance only within classes and require the sum bound in (1) separately within each class. The partition must be available under the precision and complexity conditions for the public data. We give the proof including this version.

### Independent overlap

Reduce $\delta$ to at most $1/4$. For two independent directions given the public data, apply independent uniform permutations to the second vector within classes. Take good vectors $u,u'$ satisfying (1) and the unit norm bound. Expand the even moment of order $d$ of the scalar product. For a partition of the $d$ positions into $v$ distinct indices with multiplicities $r_1,\ldots,r_v$ and given classes for these indices, the term is a product of two sums
$$
                     \sum_{j_1,\ldots,j_v\ \mathrm{distinct}}
                                   \prod_{a=1}^v u_{j_a}^{r_a}
$$
and its counterpart for $u'$, with the indicated class restrictions, divided by the number of allowed index lists. The denominator is at least $n^v/(\log n)^{O_d(1)}$ for large $n$. A singleton power sum has size $\widetilde O(n^{1/2-\delta})$, and powers of order $r\ge2$ have sum in absolute value at most $\widetilde O(n^{-\delta(r-2)})$ by the unit norm and maximum bounds. Thus a power sum of any order $r$ is bounded by $\widetilde O(n^{1/2-\delta r})$. The bound also holds after merging indices in inclusion-exclusion, with $r$ the new total multiplicity. So each distinct-index sum has size at most $\widetilde O(n^{v/2-\delta d})$ and the moment is $\widetilde O(n^{-2\delta d})$, including the polylogarithmic number of class assignments. Bad vectors contribute negligibly by the unit norms. This gives (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]], hence arbitrary inverse polynomial accuracy at a fixed Hermite degree as before.

### Counting the vertices to fix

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

### Error and cost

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

For the unrestricted sum $W(H)$ use the class masks as unary weights. The actual ordering of the two indices of each matrix is used for this evaluation. Apply [[MOVING_VERTEX_WEIGHTS#Wick sums on graphs|Wick sums on graphs]] with the $p_\pi$ specified pins. The error in
$\widehat b_\pi\widehat W-b_\pi W$ is the sum of two contributions. The term $(\widehat b_\pi-b_\pi) W$ has squared norm $\widetilde O(V_N/L)+\nu$ by the $O(n^{v_\pi})$ Wick norm bound. The squared norm of $\widehat b_\pi(\widehat W-W)$ is bounded by
$$
   \widetilde O(n^{-v_\pi-p_\pi}V_N\, n^{v_\pi+p_\pi-k-1})+\nu
                       =\widetilde O(V_N/L)+\nu .
$$
Both use conditional independence and estimates uniform in the public data for the matrix sums. This includes the case $p_\pi>k$ where the graph is simply omitted. The cost is $\widetilde O(n^{k+2})$ for the matrix sums and all independent simulations. The constant term, Hermite tail, precision and printing are handled as in [[PERMUTATION_AVERAGED_QUERIES]]. This proves the stated extension.

## Moving the partitions

### Matrix degree cutoff

Two independent simulations sharing only $\Theta$ satisfy the overlap hypothesis (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]]. First share $T$ as well, taking independent conditional simulations given $\Theta,T$. Apply a uniform permutation within each class of the second vector. For good vectors in (1) the expectation of the inner product under these permutations is $\widetilde O(1/n)$, since each class contributes its two sums multiplied and divided by its size. Transposing two values within a class changes the inner product by $\widetilde O(1/n)$. Exposing the permutations one image at a time and applying the bounded-difference exponential bound gives moments of order $2p$ of size $\widetilde O_p(n^{-p})$. The complement of the good event costs $\nu$ by the unit norms. Finally the moment for a pair sharing just $\Theta$ is
$$
          \mathbb E\left\|\mathbb E[u_i^{\otimes 2p}\mid\Theta]\right\|^2
          \ \le\
          \mathbb E\left\|\mathbb E[u_i^{\otimes 2p}\mid\Theta,T]\right\|^2
$$
by Jensen, and the right side is the moment just bounded. The query theorem and smoothing hypothesis thus give any fixed inverse polynomial accuracy with a fixed matrix Hermite cutoff. Choose the accuracy $O(n^{-D})$ in $L^2$ with $2D$ sufficiently large compared with $k+1$ and the exponent in [[REGULAR]].

### One coefficient sample

Take two independent simulations given $\Theta$, with independent choices of $T$. Let $F,F'$ be their outputs and $V_*=\mathbb E\operatorname{Var}(F\mid\Theta)$. Use the first simulation for the marks and the partition $P=P(\Theta,T)$. Use $F-F'$ as the scalar multiplier. In particular $\mathbb E(F-F')^2=2V_*$.

At a fixed positive matrix degree $e$ take the query assignment and edge notation in (4) of [[PERMUTATION_AVERAGED_QUERIES]]. By conditional permutation invariance, after specifying a class for each of the $2e$ endpoints and a partition $\tau$ of the endpoints by **exact** equality of labels, use the average $B_\tau$ there over distinct sites in the specified classes. Work only with partitions that identify endpoints of the same class. Set $B_\tau=0$ if there are too few labels to realize $\tau$. There are then no such exact labelings. For the coefficient before taking simulation expectation, use the random number
$$
                               (F-F') B_\tau .
$$
Its expectation with the class membership indicators is the required coefficient for those entries and classes, because after conditioning on $\Theta,T$ the other output $F'$ has mean $\mathbb E[F\mid\Theta]$ and is independent of the first simulation. All computations here cost $\widetilde O(n)$ by the site sums and inclusion-exclusion in that result.

Write $v$ for the number of vertices of a partition graph and $\ell$ for the number of degree-one vertices. Let $L_\tau$ be its degree-one vertices if any exist. Otherwise let $L_\tau$ consist of one vertex with an incoming edge at the latest assigned time. Write $m_a$ for the size of the class assigned to vertex $a$. We have
$$
                       |B_\tau|
                \le\widetilde O(n^{-e/2})
                      \prod_{a\in L_\tau}m_a^{-1/2}                \tag{2}
$$
outside a negligible event for realizable $\tau$. For a block of $l$ vertices in inclusion-exclusion, if they belong to different classes its contribution is zero. Otherwise, after using the coordinate bounds for the unit vectors and polylogarithmic bounds for the responses, its sum costs a factor $m_a$ in place of $m_a^l$. The denominator of $B_\tau$ is within a fixed factor of $\prod_a m_a$, even at small class sizes, since for $m\ge b$ the falling factorial $(m)_b$ is at least $m^b b!/b^b$. For $l\ge2$ this gain covers the required factors from $L_\tau$. For a singleton block in $L_\tau$ use the sum bound in (1) at an outgoing leaf. At an incoming leaf or a vertex chosen at the latest time, the positive-degree Hermite polynomial of that response is centered and its other factors are measurable before the response. The same truncation and conditional bounded-difference bound as in [[MOVING_SITE_PARTITIONS#Sparse queries|Sparse queries]] saves $\sqrt{m_a}$ up to polylogarithms. The class is known from the seed and public data. This proves (2). All exceptional contributions to fixed moments are negligible, using the unit norms and Gaussian moments.

For each assignment of classes invert the partition relation within the simulation, exactly as in [[MOVING_SITE_PARTITIONS#Sparse queries|Sparse queries]]. Let $b_\pi$ denote the resulting random scalar for unrestricted labelings of $\pi$, including the multiplier $F-F'$. Each term in this inversion comes from a refinement $\tau$ of $\pi$. Multiply by the matrix sum $W(H_\pi)$ of [[MOVING_VERTEX_WEIGHTS]], with the class indicators for the vertices of $\pi$ as unary weights. In this product every class size on $\pi$ is at least one, or the sum is zero. The matrix ordering of each edge is the actual one, allowing transpose queries. The expectation over the simulation of the sum of these products over assignments, endpoint classes and partitions, divided by $e!$, is exactly the matrix degree-$e$ term of the conditional mean.

### Second moments

For a fixed class assignment, query assignment and partition $\pi$ set
$$
             x_\pi=2(e-v)+\ell,\qquad s_\pi=1+\lfloor x_\pi/2\rfloor,
$$
using $v,\ell$ of $\pi$. The first quantity equals the sum of the positive degree excesses over two. For the one-sample product we claim
$$
                \mathbb E |b_\pi W(H_\pi)|^2
                     \le \widetilde O(V_* n^{-s_\pi})+\nu .         \tag{3}
$$
Condition on the public data and the simulations. The squared Gaussian norm of $W(H_\pi)$ is at most $e!\prod_{a\in\pi} m_a$ by the Wick matching argument in [[MOVING_VERTEX_WEIGHTS#Wick sums on graphs|Wick sums on graphs]]. In using (2) for a refinement of $\pi$, if $\ell>0$ then each degree-one vertex of $\pi$ remains a degree-one vertex in the refinement, with the same class. Squaring (2) cancels all these class sizes. If $\ell=0$, every refinement still has at least one vertex in $L_\tau$, hence cancels at least one of the factors in $\prod_{a\in\pi} m_a$. Thus on the good event the bound for the product is a fixed polylogarithm times
$$
                        (F-F')^2 n^{-e+v-\max(1,\ell)} .
$$
When $\ell$ is positive, $\ell\ge1+\lfloor\ell/2\rfloor$, so $e-v+\max(1,\ell)\ge s_\pi$ in all cases. This proves (3).

All positive-degree terms therefore have squared norm $\widetilde O(V_*/n)+\nu$ by Jensen and the polylogarithmic term count. As before, variance decomposition gives
$$
                   V_*\le V_N+o(1)V_*+O(n^{-2D})+\nu,
              \qquad V_*=O(V_N).
$$

### Sampling by degree excess

For $s_\pi>k$ omit the term, using Jensen and (3). For $1\le s_\pi\le k$ average it over
$$
                                 q_s=n^{k+1-s_\pi}
$$
independent pairs of simulations given the public data and matrices. The extra coins in the simulations are independent of the matrices given the public data. Conditional variance of the average followed by (3) gives mean squared error $\widetilde O(V_N/n^{k+1})+\nu$ per term. Use $n^{k+1}$ ordinary independent simulations for the constant term, with the same bound. By a polylogarithmic term count and the cutoff choice the combined error meets the order-$k$ requirement.

Every $s_\pi\ge2$ uses the single-configuration bound of [[MOVING_VERTEX_WEIGHTS]], costing $\widetilde O(q_s n^{s_\pi+1})=\widetilde O(n^{k+2})$ in total for that term. For $s_\pi=1$ use the ordering of [[MOVING_SITE_PARTITIONS#Ordering affine tests|Ordering affine tests]] on the $q_1=n^k$ lists of site labels. Changing a site label changes at most a fixed number of coordinates of the unary weights in a given graph. The total changes are bounded by
$$
                 U=\widetilde O(n^{1+k-k/d})
                         =O(n^{k+3/4-\eta})
$$
for some $\eta>0$ because $d<4k$. If the alternative ordering hypothesis is used, this last bound is given directly. Apply (1) of [[MOVING_VERTEX_WEIGHTS]] with $0<\epsilon<\min(\eta,1/4)$. Since $k\ge1$, this gives $\widetilde O(n^{k+2})$ cost and printing also for all the $s_\pi=1$ terms. The masks and the scalar simulation weights stay associated with their simulations through the ordering. The exceptional failure probability of the ordering or capacities is negligible, and on failure use a bounded output.

The numerical and small-width argument of [[PERMUTATION_AVERAGED_QUERIES]] applies. In particular the dyadic matrix sums can be done exactly on the coupled approximations, as in [[MOVING_VERTEX_WEIGHTS]]. The site averages use positive integer denominators of polynomial size on realizable assignments.

### Application to affine tests with narrow linear ramps

Here is a class of [[WIDE_ARCHITECTURE|wide architectures]] to which this applies. Suppose the program is regular, uses no fresh square matrices, and the live model consists of independent standard Gaussian square matrices and the following public data. Allow arbitrary scalar model variables, a vector $z$ used only for
$$
                        q=\min(1,(\operatorname{mean} z)^2)
$$
and a fixed list of vector variables $C_{a,0},\ldots,C_{a,d}$ used only for
$$
       L_a=C_{a,0}+\sum_{h=1}^d T_h C_{a,h},\qquad
                     g_a=\min(q,(L_a)_+)
$$
with separate independent entries, where $T_1,\ldots,T_d$ are fresh scalar normals. Thus a gate is zero on one side of a moving hyperplane, $q$ on the other side, and linear on an interval of width $q$ in the affine form. Other program instructions may use $T,q,g_a$, including scalar feedback. Suppose at each live square product the input has the form
$$
                           x\odot w,
$$
where $x$ is a separate new standard normal vector and $w$ is computed before this draw, with $1\le |w_j|\le2$ in real arithmetic. One can also use $q\le |w_j|\le 2q$ instead, in particular $w=q+g_a$. The vectors $x$ can be used again after these products, and the square matrices can be reused and transposed. For $d<4k$ this class is advice-free mechanistic to order $k$.

Use the untrained representation in [[PERMUTATION_AVERAGED_QUERIES]]. A site is exceptional if at least one ramp is strictly between its two plateaus. Conditional on $T$ and $q$, each $L_{a,i}$ has variance $1+\|T\|^2\ge1$ and the gate lists are independent across sites. So the probability at a site is at most $O(q)$. Also $nq\le(1+\log n)^2$ except on probability $\nu$ by the normal tail. The number of exceptional sites is at most $(1+\log n)^4$ except on probability $\nu$, by an exponential Markov bound on the independent indicators. Give each of these sites a separate name and use the joint plateau pattern as the name for every other site. Then conditional symmetry holds, since the gate values are constant within every class and all private vector and matrix operations are permutation equivariant.

For precision in this partition argument, use the ranks in site order among the exceptional sites for their names. In ordering the simulations, first ignore these ranks in the key and use just the three-way statuses at the gates. The affine bound of [[MOVING_SITE_PARTITIONS#Ordering affine tests|Ordering affine tests]] applies with $d$ to the resulting strings. Whenever no status changes, neither do the ranks. If some status changes, the ranks add at most $2(1+\log n)^4$ changes, on the event just proved. Thus the alternative ordering assumption holds. For the representation on exceptional-site count overflow use a fixed dummy simulation making the prescribed queries in independent normalized orthogonalized Gaussian directions and returning zero, with a one-class partition. This changes $L^2$ errors negligibly by the count estimate and bounded output, and the event uses no model matrix. The status tests are coupled to the exact ones with negligible error by the uniform density bound conditional on $T,q$, using the quantile coupling. The same argument handles all polynomially many simulations.

Here are the checks for the directions in (1). Divide by the common scale one or $q$ before analysing the new input, and denote the rescaled weights by $w^*$. Given the past, $x\odot w^*$ has independent centered normal entries with variances in $[1,4]$. Its coordinates and its projections along the boundedly many previous unit directions are bounded by polylogarithms outside probability $\nu$. Its class sums are $\widetilde O(\sqrt{|J|})$ by the same conditional tail bound, for every class at once. Its norm is at least $\sqrt n/2$ except on exponentially small probability, by comparison with the original normal vector. Removing the previous projections in the same orientation therefore leaves norm at least $\sqrt n/3$ on the good event. The coordinate and sum bounds persist by induction, since the projection coefficients are polylogarithmic and the previous normalized directions obey (1). Normalising gives (1) for the new direction. At an exactly zero remainder an independent Gaussian completion as in [[PERMUTATION_AVERAGED_QUERIES]] maintains symmetry.

Finally $q\ge n^{-B}$ outside probability $O(n^{(1-B)/2})$, since $n(\operatorname{mean}z)^2$ is the square of a standard normal. Take $B$ as large a fixed constant as required for the desired accuracy. The actual unscaled Gram remainders are thus bounded below by an inverse polynomial outside the chosen error probability. This gives the precision hypothesis by the untrained-case argument of [[PERMUTATION_AVERAGED_QUERIES]], with guard bits and clipping on numerical failure. The smoothing hypothesis follows from polynomial Lipschitz bounds of the original real program in the model matrices, also for the dummy modification since it is triggered independently of those matrices. This proves the application.

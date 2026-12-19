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

Then $A$ is [[MECHANISTIC_TO_ORDER_K|mechanistic to order $k$]], advice-free if the representation needs no advice. In particular the dimension allowed at order one includes one, two and three in the affine test example of [[ORDERING_AFFINE_TESTS]].

# PROOF

## Matrix degree cutoff

Two independent simulations sharing only $\Theta$ satisfy the overlap hypothesis (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]]. First share $T$ as well, taking independent conditional simulations given $\Theta,T$. Apply a uniform permutation within each class of the second vector. For good vectors in (1) the expectation of the inner product under these permutations is $\widetilde O(1/n)$, since each class contributes its two sums multiplied and divided by its size. Transposing two values within a class changes the inner product by $\widetilde O(1/n)$. Exposing the permutations one image at a time and applying the bounded-difference exponential bound gives moments of order $2p$ of size $\widetilde O_p(n^{-p})$. The complement of the good event costs $\nu$ by the unit norms. Finally the moment for a pair sharing just $\Theta$ is
$$
          \mathbb E\left\|\mathbb E[u_i^{\otimes 2p}\mid\Theta]\right\|^2
          \ \le\
          \mathbb E\left\|\mathbb E[u_i^{\otimes 2p}\mid\Theta,T]\right\|^2
$$
by Jensen, and the right side is the moment just bounded. The query theorem and smoothing hypothesis thus give any fixed inverse polynomial accuracy with a fixed matrix Hermite cutoff. Choose the accuracy $O(n^{-D})$ in $L^2$ with $2D$ sufficiently large compared with $k+1$ and the exponent in [[REGULAR]].

## One coefficient sample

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
outside a negligible event for realizable $\tau$. For a block of $l$ vertices in inclusion-exclusion, if they belong to different classes its contribution is zero. Otherwise, after using the coordinate bounds for the unit vectors and polylogarithmic bounds for the responses, its sum costs a factor $m_a$ in place of $m_a^l$. The denominator of $B_\tau$ is within a fixed factor of $\prod_a m_a$, even at small class sizes, since for $m\ge b$ the falling factorial $(m)_b$ is at least $m^b b!/b^b$. For $l\ge2$ this gain covers the required factors from $L_\tau$. For a singleton block in $L_\tau$ use the sum bound in (1) at an outgoing leaf. At an incoming leaf or a vertex chosen at the latest time, the positive-degree Hermite polynomial of that response is centered and its other factors are measurable before the response. The same truncation and conditional bounded-difference bound as in [[SPARSE_PERMUTATION_QUERIES]] saves $\sqrt{m_a}$ up to polylogarithms. The class is known from the seed and public data. This proves (2). All exceptional contributions to fixed moments are negligible, using the unit norms and Gaussian moments.

For each assignment of classes invert the partition relation within the simulation, exactly as in [[SPARSE_PERMUTATION_QUERIES]]. Let $b_\pi$ denote the resulting random scalar for unrestricted labelings of $\pi$, including the multiplier $F-F'$. Each term in this inversion comes from a refinement $\tau$ of $\pi$. Multiply by the matrix sum $W(H_\pi)$ of [[MOVING_VERTEX_WEIGHTS]], with the class indicators for the vertices of $\pi$ as unary weights. In this product every class size on $\pi$ is at least one, or the sum is zero. The matrix ordering of each edge is the actual one, allowing transpose queries. The expectation over the simulation of the sum of these products over assignments, endpoint classes and partitions, divided by $e!$, is exactly the matrix degree-$e$ term of the conditional mean.

## Second moments

For a fixed class assignment, query assignment and partition $\pi$ set
$$
             x_\pi=2(e-v)+\ell,\qquad s_\pi=1+\lfloor x_\pi/2\rfloor,
$$
using $v,\ell$ of $\pi$. The first quantity equals the sum of the positive degree excesses over two. For the one-sample product we claim
$$
                \mathbb E |b_\pi W(H_\pi)|^2
                     \le \widetilde O(V_* n^{-s_\pi})+\nu .         \tag{3}
$$
Condition on the public data and the simulations. The squared Gaussian norm of $W(H_\pi)$ is at most $e!\prod_{a\in\pi} m_a$ by the Wick matching argument in [[WICK_SUMS_ON_GRAPHS]]. In using (2) for a refinement of $\pi$, if $\ell>0$ then each degree-one vertex of $\pi$ remains a degree-one vertex in the refinement, with the same class. Squaring (2) cancels all these class sizes. If $\ell=0$, every refinement still has at least one vertex in $L_\tau$, hence cancels at least one of the factors in $\prod_{a\in\pi} m_a$. Thus on the good event the bound for the product is a fixed polylogarithm times
$$
                        (F-F')^2 n^{-e+v-\max(1,\ell)} .
$$
When $\ell$ is positive, $\ell\ge1+\lfloor\ell/2\rfloor$, so $e-v+\max(1,\ell)\ge s_\pi$ in all cases. This proves (3).

All positive-degree terms therefore have squared norm $\widetilde O(V_*/n)+\nu$ by Jensen and the polylogarithmic term count. As before, variance decomposition gives
$$
                   V_*\le V_N+o(1)V_*+O(n^{-2D})+\nu,
              \qquad V_*=O(V_N).
$$

## Sampling by degree excess

For $s_\pi>k$ omit the term, using Jensen and (3). For $1\le s_\pi\le k$ average it over
$$
                                 q_s=n^{k+1-s_\pi}
$$
independent pairs of simulations given the public data and matrices. The extra coins in the simulations are independent of the matrices given the public data. Conditional variance of the average followed by (3) gives mean squared error $\widetilde O(V_N/n^{k+1})+\nu$ per term. Use $n^{k+1}$ ordinary independent simulations for the constant term, with the same bound. By a polylogarithmic term count and the cutoff choice the combined error meets the order-$k$ requirement.

Every $s_\pi\ge2$ uses the single-configuration bound of [[MOVING_VERTEX_WEIGHTS]], costing $\widetilde O(q_s n^{s_\pi+1})=\widetilde O(n^{k+2})$ in total for that term. For $s_\pi=1$ use the ordering of [[ORDERING_AFFINE_TESTS]] on the $q_1=n^k$ lists of site labels. Changing a site label changes at most a fixed number of coordinates of the unary weights in a given graph. The total changes are bounded by
$$
                 U=\widetilde O(n^{1+k-k/d})
                         =O(n^{k+3/4-\eta})
$$
for some $\eta>0$ because $d<4k$. If the alternative ordering hypothesis is used, this last bound is given directly. Apply (1) of [[MOVING_VERTEX_WEIGHTS]] with $0<\epsilon<\min(\eta,1/4)$. Since $k\ge1$, this gives $\widetilde O(n^{k+2})$ cost and printing also for all the $s_\pi=1$ terms. The masks and the scalar simulation weights stay associated with their simulations through the ordering. The exceptional failure probability of the ordering or capacities is negligible, and on failure use a bounded output.

The numerical and small-width argument of [[PERMUTATION_AVERAGED_QUERIES]] applies. In particular the dyadic matrix sums can be done exactly on the coupled approximations, as in [[MOVING_VERTEX_WEIGHTS]]. The site averages use positive integer denominators of polynomial size on realizable assignments. This proves the theorem.

## Application to affine tests with narrow linear ramps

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

For precision in this partition argument, use the ranks in site order among the exceptional sites for their names. In ordering the simulations, first ignore these ranks in the key and use just the three-way statuses at the gates. The affine bound of [[ORDERING_AFFINE_TESTS]] applies with $d$ to the resulting strings. Whenever no status changes, neither do the ranks. If some status changes, the ranks add at most $2(1+\log n)^4$ changes, on the event just proved. Thus the alternative ordering assumption holds. For the representation on exceptional-site count overflow use a fixed dummy simulation making the prescribed queries in independent normalized orthogonalized Gaussian directions and returning zero, with a one-class partition. This changes $L^2$ errors negligibly by the count estimate and bounded output, and the event uses no model matrix. The status tests are coupled to the exact ones with negligible error by the uniform density bound conditional on $T,q$, using the quantile coupling. The same argument handles all polynomially many simulations.

Here are the checks for the directions in (1). Divide by the common scale one or $q$ before analysing the new input, and denote the rescaled weights by $w^*$. Given the past, $x\odot w^*$ has independent centered normal entries with variances in $[1,4]$. Its coordinates and its projections along the boundedly many previous unit directions are bounded by polylogarithms outside probability $\nu$. Its class sums are $\widetilde O(\sqrt{|J|})$ by the same conditional tail bound, for every class at once. Its norm is at least $\sqrt n/2$ except on exponentially small probability, by comparison with the original normal vector. Removing the previous projections in the same orientation therefore leaves norm at least $\sqrt n/3$ on the good event. The coordinate and sum bounds persist by induction, since the projection coefficients are polylogarithmic and the previous normalized directions obey (1). Normalising gives (1) for the new direction. At an exactly zero remainder an independent Gaussian completion as in [[PERMUTATION_AVERAGED_QUERIES]] maintains symmetry.

Finally $q\ge n^{-B}$ outside probability $O(n^{(1-B)/2})$, since $n(\operatorname{mean}z)^2$ is the square of a standard normal. Take $B$ as large a fixed constant as required for the desired accuracy. The actual unscaled Gram remainders are thus bounded below by an inverse polynomial outside the chosen error probability. This gives the precision hypothesis by the untrained-case argument of [[PERMUTATION_AVERAGED_QUERIES]], with guard bits and clipping on numerical failure. The smoothing hypothesis follows from polynomial Lipschitz bounds of the original real program in the model matrices, also for the dummy modification since it is triggered independently of those matrices. This proves the application.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

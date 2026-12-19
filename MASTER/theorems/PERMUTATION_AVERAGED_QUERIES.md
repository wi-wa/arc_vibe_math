# STATEMENT

**Lemma 34.** This gives a positive result for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] with arbitrary scalar calculations, including sharp windows, and arbitrary reuse and transposition of Gaussian model matrices. Its extra assumptions concern the symmetry and size of the **directions of the queries**. It uses a simulation with all matrix answers replaced by independent Gaussian innovations to estimate coefficients, then evaluates the matrix polynomials once.


Let $A\in\mathcal A_{\rm gd}$ with a live square product. Write $n=N$, use $\widetilde O$ for fixed polylogarithmic factors, and $\nu$ for a quantity $O_B(n^{-B})$ for all fixed $B$. Use the real inference and clipping convention of [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS]]. Suppose the following representation is available.

1. The model side used by the representation consists of public data $\Theta$ and a fixed list $G$ of independent standard Gaussian square matrices independent of $\Theta$. The target is $m_F(\Theta,G)$ of [[ADAPTIVE_GAUSSIAN_QUERIES]], with $F\in[0,2]$. The run uses (1) of that note. The padding is ignored, meaning that only $Q_V y_i$ is used by actual computations and subsequent directions. The expected conditional variance is $V=V_N+\nu$. The matrices and public data used for estimation are available with the precision condition below.
2. In the independent simulation of that note, given $\Theta$, the joint law of the lists of directions $u_i$, responses $y_i$ and final output $F$ is invariant under applying a common permutation to all site indices, leaving $F$ fixed. Except on probability $\nu$,
$$
          \max_j |u_{i,j}|\le \widetilde O(n^{-1/2}),\qquad
          \left|\sum_j u_{i,j}\right|\le \widetilde O(n^{1/4})       \tag{1}
$$
for every query $i$.
3. For each fixed $D>0$, for some fixed $C\ge1$,
$$
                    \|T_{1-n^{-C}}m_F-m_F\|_2\le O(n^{-D}).          \tag{2}
$$
For example this follows from a polynomial Lipschitz bound in the original model on polynomial boxes with negligible exceptional probability, by using the same seed in the two evaluations and then Jensen's inequality.
4. The public data and matrices can be prepared and the result transferred to the actual target at negligible error in $\widetilde O(n^3)$ size and printing. One independent simulation given the public data, including the directions, costs $\widetilde O(n)$ in size and printing. Here it suffices that in a coupling every scalar and coordinate used by the estimator be accurate to $\nu$ outside probability $\nu$, for any fixed polynomial number of simulations. All quantities in these computations have polynomial size in magnitude on the coupling event. One can also use any prescribed fixed polynomial accuracy in these requirements by increasing it for the requested order.

Then $A$ is [[MECHANISTIC_TO_ORDER_K|mechanistic at every positive order]]. When the representation is available without advice the result is advice-free. A concrete case below is a class of untrained networks. No density condition or lower bound on the scale of fluctuations of the scalar readout beyond [[REGULAR]] is imposed.

# PROOF

## An overlap estimate

For two independent simulations sharing only $\Theta$, the moments (2) of [[ADAPTIVE_GAUSSIAN_QUERIES]] hold. Indeed, given the two vectors apply a uniform random permutation to the second one, which preserves the joint law. On the good event in (1) the expected scalar product over the permutation is $\widetilde O(n^{-1/2})$. A transposition changes the scalar product by $\widetilde O(1/n)$. Expose the permutation one value at a time. The conditional expectations for two choices of the next value differ by at most this bound, since transposing the two images couples the remaining choices. The bounded-difference exponential inequality therefore bounds its $2p$th moment by $\widetilde O_p(n^{-p})$ for fixed $p$. The complement of the good event contributes $\nu$ by the unit norms. One can take $\gamma=1/2$.

It follows from the query theorem and (2) above that for each fixed $D$ the ordinary Hermite expansion of $m_F$ in the entries of $G$ through some fixed degree $e_*$ gives $L^2$ error $O(n^{-D})$. We take $D$ sufficiently large compared with the requested order and the exponent in [[REGULAR]].

## Coefficients

Write $F^\circ=F-\mathbb E[F\mid\Theta]$ and $V_*=\mathbb E[(F^\circ)^2]$. For $e>0$ and an ordered list $\alpha$ of $e$ matrix entries let $:G_\alpha:$ denote their Wick product, normalized as the mixed derivative of the Gaussian generating exponential. A list can include repetitions. The degree-$e$ part is
$$
             \frac{1}{e!}\sum_\alpha
               \mathbb E[F^\circ:G_\alpha:\mid\Theta]\, :G_\alpha: .  \tag{3}
$$
As in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]], a coefficient array $D_\alpha$ in (3) gives squared norm at most $\sum_\alpha |D_\alpha|^2/e!$ conditional on $\Theta$.

Assign each occurrence of a matrix entry to a query to the same matrix. For that occurrence use a directed edge whose tail is the input index and whose head is the response index, reversing the indexing of an entry at a transpose query. For a given assignment write $t_b$ for the query assigned to occurrence $b$, and $i_b,j_b$ for its head and tail. Then its contribution to the coefficient in (3) is the independent-simulation expectation, given $\Theta$, of
$$
     F^\circ
       \left(\prod_{b=1}^e u_{t_b,j_b}\right)
       \prod_t :\!\prod_{b:t_b=t}y_{t,i_b}\!: .                   \tag{4}
$$
The Wick products in (4) use the standard normal response coordinates, and an empty product is one.

To prove this formula, condition on the transcript and use the generating function for $G$. For a test matrix $Z$ in the orientation of the given query, the new orthogonal projection observed at that step contributes the factor
$$
   \exp\big(\langle Q_V Z u_t,y_t\rangle-\|Q_V Z u_t\|^2/2\big).
$$
This follows by Gaussian conditioning successively, or by integrating the unobserved orthogonal complement after the final query. One can remove $Q_V$ in these factors under the expectation by integrating the independent Gaussian padding. Indeed subsequent data ignore the padding, and conditional on the previous data the component of $y_t$ in $V$ is independent of $Q_V y_t$. The additional exponential in that component has conditional mean one. Taking the mixed derivative of the product now gives exactly the sum of (4) over the assignments. This reasoning allows either orientation of a reused matrix. Every term with $F^\circ$ replaced by a quantity depending only on $\Theta$ has mean zero, since the latest assigned response contributes a positive-degree Wick product.

## Symmetrization and powers of the width

Fix the matrix names, assignment and a partition $\pi$ of the $2e$ endpoints by equality of site indices. This gives a directed multigraph with $v$ vertices, allowing loops. Let $\ell$ be the number of vertices of degree one, with loops counting twice. For each vertex $a$, let $g_a(i)$ be the product of all its tail factors at site $i$ and, for each query $t$, the univariate Hermite polynomial $\mathrm{He}_l(y_{t,i})$ with $l$ the number of its heads at time $t$. The Hermite convention is that of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]]. A vertex with $c_a$ tails uses $c_a$ factors of the corresponding unit vectors.

By permutation invariance we can replace the multiplier of $F^\circ$ in (4) for any list with exact partition $\pi$ by
$$
       B_\pi=\frac{1}{(n)_v}\sum_{i_1,\ldots,i_v\ \mathrm{distinct}}
                                  \prod_{a=1}^v g_a(i_a).
$$
This is computable in $\widetilde O(n)$ for fixed $e$, by inclusion-exclusion on equalities. Every term is a product over blocks $J$ of a partition of the vertices of expressions $\sum_i\prod_{a\in J}g_a(i)$. Importantly, these products use the original $g_a$, without changing Hermite degrees upon merging vertices.

On an event of probability $1-\nu$ all the responses have coordinates bounded by polylogarithms and coordinate sums of size $\widetilde O(\sqrt n)$. Therefore
$$
                           |B_\pi|
                    \le\widetilde O(n^{-e/2-\ell/4}).              \tag{5}
$$
Indeed a block of size $l$ saves a factor $n^{l-1}$ relative to $l$ separate sums when using the supremum bounds in (1). For $l\ge2$ this covers a saving $n^{1/4}$ for each degree-one vertex in that block. Singleton degree-one tail blocks save $n^{1/4}$ by the sum bound in (1), and singleton degree-one head blocks save $n^{1/2}$. All exceptional contributions to moments of any fixed order are negligible, since directions have norm one, the number of terms is polynomial and Gaussian responses have all fixed moments.

There is an additional saving when every vertex has degree two and $e>0$. Choose a vertex with a head of the latest assigned time $t$. Its site sum is a sum of a centered Hermite polynomial in $y_{t,i}$ times weights measurable before that response, bounded by $\widetilde O(n^{-c_a/2})$ on the good event for those weights. Conditional independence of the entries gives a saving $n^{1/2}$ up to polylogarithms outside a negligible event. For instance truncate the responses at $(1+\log n)^2$, center the bounded variables and use the bounded-difference bound, with negligible truncation error. If that vertex lies in a nonsingleton block the collision saving already suffices. In this case we thus have
$$
                          |B_\pi|\le\widetilde O(n^{-e/2-1/2}).     \tag{6}
$$

The exact-partition sum of the terms (3) with one fixed assignment has squared norm at most
$$
                 \widetilde O(n^{-e+v-\ell/2} V_*)+\nu              \tag{7}
$$
by (5), Cauchy–Schwarz given $\Theta$, and the $O(n^v)$ possible labels. With $\ell=0,e=v$ this improves to $\widetilde O(n^{-1} V_*)+\nu$ by (6). Put
$$
      \operatorname{ex}(\pi)=\sum_a(\deg a-2)_+=2(e-v)+\ell .
$$
The exponent of the saving in (7) is $\operatorname{ex}(\pi)/2$. If this is zero and some vertex has degree one, one more argument is needed. A component with degree-one vertices is then a path. If it has a head leaf we gain at least another $n^{1/4}$ in (5), either from its singleton sum or the collision saving. If both leaves are tails the path has a vertex with two heads. The site sum there is a product of response Hermites with a centered factor at its latest incident time, so the conditional argument of (6) gives the extra saving. This also holds in any nonsingleton block containing that vertex. Thus every positive degree through $e_*$ has squared norm $\widetilde O(n^{-1/2}V_*)+\nu$ after summing the boundedly many partitions and assignments.

It follows that $V_*=O(V_N)$. In fact the conditional variance decomposition gives
$$
        V_*=V+\mathbb E\operatorname{Var}(m_F\mid\Theta)
             \le V+o(1)V_*+\nu+O(n^{-2D}).
$$
Here the last error is absorbed by regularity and the choice of $D$.

## Estimating all coefficients with the same simulations

Use $L=n^{k+1}$ independent simulations given $\Theta$, with an additional independent copy of the output for each. In every (4) use $F-F'$ in place of $F^\circ$ and multiply by $B_\pi$ for each exact partition in place of the original product. This is conditionally unbiased. The expected variance of the average for that coefficient is at most
$$
            \widetilde O(n^{-e-\ell/2} V_N/L)+\nu                 \tag{8}
$$
since $\mathbb E(F-F')^2=2V_*$. Estimate the constant term by the ordinary average of $F$. The simulations cost $\widetilde O(nL)$ in total including the calculation of the $B_\pi$.

It is essential to remove the distinctness condition before contracting the graph. For each partition $\tau$ of endpoints write the estimated coefficient for that exact equality partition as $\widehat c_\tau$. Form $\widehat b_\pi$ by finite triangular inversion so that
$$
                \widehat c_\tau=\sum_{\pi\le\tau}\widehat b_\pi,
$$
where $\pi\le\tau$ means $\pi$ refines $\tau$. The same relation defines $b_\pi$ from the true coefficients. Thus (3) can be summed by unrestricted labelings of each graph $\pi$, with the single estimated coefficient $\widehat b_\pi$. In passing to a coarser partition the number of degree-one vertices never increases. Consequently the bounds (5), (7) and (8) still apply with the powers indexed by $\pi$ for these inverted coefficients and their unrestricted sums. For (7) here only its displayed power is needed. Equivalently there are $O(n^{v(\pi)})$ unrestricted labelings and each list of indices determines the labels uniquely.

Discard every graph with $\operatorname{ex}(\pi)\ge2k+2$. Its true squared contribution is $\widetilde O(V_N n^{-k-1})+\nu$ by (7). For a retained graph, the estimation error is independent of $G$ given $\Theta$, so (8) and the Wick norm bound give contribution
$$
            \widetilde O(n^{-e+v-\ell/2}V_N/L)+\nu
              \le\widetilde O(V_N/L)+\nu .
$$
The constant term obeys the same bound. There are boundedly many terms. After including the Hermite tail, this proves the required squared error.

## Contraction, precision and budget

Every retained graph has $\operatorname{ex}\le 2k+1$. The contraction argument of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] applies. Expanding each Wick product pairs some entries of equal matrix name, identifies corresponding endpoints and deletes those edges. Each identification after deletion does not increase the excess, since $(d_1+d_2-4)_+\le(d_1-2)_++(d_2-2)_+$. The argument is unchanged with transposes. Every remaining connected component has cycle rank at most $1+\lfloor\operatorname{ex}/2\rfloor\le k+1$. Remove loops and merge parallel factors. Cycle rank at most two permits successive elimination of vertices of degree at most two at cost $O(n^3)$ each. For larger rank $r$ pin one endpoint on each of $r-2$ non-tree edges, using $n^{r-2}$ settings and leaving rank at most two. Sum isolated labels and multiply component values. The total work is $O(n^{k+2})$.

The sums, products, fixed Hermite polynomials, label constraints and permutation averages have polynomially many operations on polynomially bounded quantities. Fixed-size partitions and graphs are enumerated once. In contractions the number of factors per term is bounded and sums may be implemented as balanced trees. Thus polynomial-bit guard precision in $b$ gives negligible errors under the coupling. The loops over labels, contractions and sampling have uniform printing within the same cost up to polylogarithms. For small widths one may use fixed direct circuits, and below the order budget use ordinary sampling as in [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]]. Since a live square product has $t_I=\Omega(n^2)$, the size and printing bounds give the assertion.

## An untrained case

Consider a regular [[WIDE_ARCHITECTURE|wide architecture]] with only scalars and square matrices as live model variables. Use the scalars as $\Theta$. The fresh inputs can include vectors and rows, with arbitrary scalar feedback. Use independent simulation and Gram–Schmidt on successive inputs to each orientation, subtracting the previously answered part. For a new direction the known component of a matrix response in the opposite span is obtained by taking inner products with the stored transpose answers, as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Multiply by the length of the original remainder and the required width factor to reconstruct the original answer. Suppose all needed remainders have length at least $n^{-C_0}$ except on probability $\nu$, for fixed $C_0$, and the resulting directions satisfy (1). Known redundant queries can instead use their linear combinations directly if the coefficients are available with polynomial conditioning. For simplicity in this case take no fresh square matrices.

The independent simulation costs $\widetilde O(n)$ since there are only fixed-size lists of responses and all other instructions are site operations and scalar reductions. It has the required symmetry by equivariance of the instructions and Gram–Schmidt. At an exceptional zero remainder use any equivariant orthogonal completion, for instance by projecting an independent fresh Gaussian vector and normalising it. The same convention can be used for remainders below half the promised lower bound while keeping the original output on the good event up to negligible coupling error. On polynomial boxes with good denominators the numerical operations, including square roots and division by polynomially bounded inverse denominators, have polynomial error amplification. The original instructions give (2) even without the Gram lower bound, as no Gram–Schmidt occurs in the original network. For the matrix polynomials, transfer the ideal Gaussian model to the available quantile model by the coupling and pruned-word convention of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. If a bit of a drawn word used in these polynomials was pruned, one may sample that model word conditionally on its visible bits, as specified below. The target of the actual pruned circuit is unchanged by such a completion.

Use the **Model bits** construction of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] to do this with private randomness. In brief, weight grid points in $[-b,b]$ by a positive polynomial approximation to the normal density, compute the total weights for any fixed mask by power sums of the free digits, and fill in bits successively using these weights. The average conditional total variation is negligible by the joint grid approximation and the conditional total variation inequality, also after a union bound over all words. Replaying the live templates to find the masks and doing these completions costs $\widetilde O(n^2)$. In the coupling with the restored full words take the original quantile coupling for the model and each independent simulation. Using the same fresh draws for original and ideal inference gives negligible $L^2$ output difference. Averaging only over fresh draws gives the same bound for their means, since the original mean depends only on visible bits. Comparing two fresh runs at the same model gives $V=V_N+\nu$. Clip the estimator before final rounding, so errors on the exceptional events are negligible. This proves an advice-free result.

For example, a sufficient condition to enforce (1) and the Gram lower bounds in this untrained case is to use inputs
$$
             a-\operatorname{mean}(a)+z-\operatorname{mean}(z)
$$
at each square product, where $a$ is any previously calculated vector with entries bounded by fixed polylogarithms except on probability $\nu$ and $z$ is a separate new standard normal vector. All directions have sum zero. Conditional on the history, project away the constants and earlier directions. Within this subspace take also the orthogonal complement of the projected $a$. The projection of $z$ there has at least $n-O(1)$ independent standard normal coordinates in an orthonormal basis, so its norm is at least $\sqrt n/2$ except on exponentially small probability (apply Markov's inequality to the negative exponential of the squared norm). Subtracting previously answered projections changes each entry by at most $\widetilde O(1)$, by induction on the number of directions and the input norm bound $\widetilde O(\sqrt n)$. Normalisation now gives (1). Choices of $a$ include the output of an entrywise bounded clip with arbitrary scalar feedback from earlier steps. No independence of $a$ from the earlier matrix answers is required.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

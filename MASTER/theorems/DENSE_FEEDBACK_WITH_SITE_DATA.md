# STATEMENT

**Lemma 41.** This applies [[CENTERED_SITE_MARKS]] and [[ADAPTIVE_GAUSSIAN_QUERIES]] to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. It removes all site permutation hypotheses in [[FRESHLY_WEIGHTED_DIRECTIONS]]. We give a representation theorem here, including a version with a small number of matrix directions already known. An application to trained networks is in [[TRAINING_AND_FRESH_FACTORS]].

Use $n=N$, the precision $b$ of [[WIDE_ARCHITECTURE]], $\widetilde O$ for costs allowing fixed powers of $b$, and $\nu=O_D(n^{-D})$ for every fixed $D$.

# PROOF

## A representation

Use the public data $\Theta$, independent standard Gaussian matrices $G$ and private seed of [[ADAPTIVE_GAUSSIAN_QUERIES]]. Allow matrix dimension $n'=n+O(1)$. For each matrix and each orientation the data can specify a subspace $U$ of dimension $O(1)$ by an orthonormal basis. A requested product in this orientation on $v$ has a known part and a random part of the form
$$
                       Q_V M Q_U v,                                \tag{1}
$$
where $Q_U$ projects onto $U^\perp$, $V$ is the specified space for the opposite orientation, and $M$ is the corresponding orientation of one of the matrices $G$. Known parts can include sums of boundedly many outer products. There is a fixed list of calls to these matrices, possibly with repetitions and both orientations. Scalar rescalings of products can be applied outside (1).

The computation other than (1) uses:
* independent fresh site blocks of standard normals, external fresh scalars, arbitrary public scalars and a fixed list of arbitrary public vectors,
* continuous site operations, scalar operations and scalar reductions by sums of site values, in a fixed schedule with arbitrary dependence on previous results.

Operations have polynomial magnitude and polynomial Lipschitz bounds on the boxes of use, and evaluation to any fixed inverse polynomial accuracy costs $\operatorname{poly}(b)$ per site or scalar including printing. Bounds can use safeguards in the implementation, agreeing on the stated good boxes. The final output $F$ is clipped to $[0,2]$. Assume polynomial bounds on the public data and input boxes except on probability $\nu$, with standard normals restricted to $[-b,b]$ for such bounds. Arithmetic in a fixed number of reductions can use guard precision. The orthogonal projections above use only the supplied vectors and reductions.

For each call, after removing any common scalar multiple, assume the first $n$ coordinates of $v$ are
$$
                             v_i=x_i w_i ,                         \tag{2}
$$
and the other coordinates vanish. Here $w$ is computed before drawing a separate fresh standard normal vector $x$ for this call, with
$$
                  b^{-C_1}\le |w_i|\le b^{C_1}
$$
for a constant $C_1$. It suffices that these inequalities hold in the independent simulation except on probability $\nu$. Common scalar factors can vanish. We can use the new vector elsewhere as well, after it has been drawn. All private Gaussian data consist of a bounded number of inputs per site and a bounded number of scalar inputs. Additional padding normals for queries are as in [[ADAPTIVE_GAUSSIAN_QUERIES]].

Assume this represents a regular program with $t_I=\Omega(n^2)$. More precisely, given $\Theta,G$ the target is the mean $m_F$ over the seed, up to a coupling error $\nu$ in $L^2$, and
$$
                     V=\mathbb E\operatorname{Var}(F\mid\Theta,G)
                       =O(V_N)+\nu.
$$
Allow any prescribed inverse polynomial accuracy in these two transfers, obtainable by choosing fixed exponents. Public data and $G$ can be prepared in the coupling up to such coordinate accuracy except on equally small probability, at cost and printing $\widetilde O(n^3)$. We assume polynomial Lipschitz control of the implemented operations near the reference data, using the same seed. In particular one may use exactly the ordinary [[WIDE_ARCHITECTURE]] operations with the projections and known terms above.

**Theorem.** Such a representation gives a pair [[MECHANISTIC_TO_ORDER_K|mechanistic to each positive order]], advice-free if its preparation uses no advice. No condition on prevalence or regularity of scalar selections is needed.

## Independent simulation

Within each orientation orthogonalize successive inputs, removing the known space $U$ and the previously used directions in this orientation. Write $u_t$ for the resulting unit vector. Given the inputs so far, the part subtracted along earlier directions has already been answered for (1). The part along $U$ does not enter the random product. Use a query of [[ADAPTIVE_GAUSSIAN_QUERIES]] on $u_t$ to the full matrix in the chosen orientation. Recover $M u_t$ by the new response $y_t$ projected off the span of previous opposite inputs, and its known components in that span using the full earlier transpose answers. Only the projected response enters the computation, so the independent padding is ignored. Then apply $Q_V$ in (1). The projection for the query to the full matrix need only remove previous opposite query inputs, even when the specified $V$ is nonzero.

In the independent simulation all $y_t$ are new independent standard normal vectors. All calculations including reconstruction of full responses now use only site operations and a fixed number of scalar reductions. Conditional on the past, the fresh vector in (2) has independent entries with variances between $b^{-2C_1}$ and $b^{2C_1}$ on the good weight event on its first $n$ sites. With failure probability $\nu$, its coordinates and projections on the boundedly many unit vectors being removed are bounded by $\operatorname{poly}(b)$, and its norm is at least $b^{-C_1}\sqrt n/2$ by the lower tail of a sum of squares. The remaining norm is at least $b^{-C_1}\sqrt n/3$ there. Thus
$$
                   \max_i\sqrt n\,|u_{t,i}|\le\operatorname{poly}(b).
                                                                    \tag{3}
$$
An exact zero remainder can be completed by an independent Gaussian direction orthogonalized against the same spaces, multiplying its new answer by zero. The same estimates show that, for any independent second simulation sharing only $\Theta$, all fixed $2p$ moments of an inner product between their directions are $\widetilde O_p(n^{-p})$. Indeed condition also on that second simulation and bound the projection of (2) on its specified direction, then subtract the old projections and normalize. Use norm one on exceptional events.

Consequently the matrix tail theorem of [[ADAPTIVE_GAUSSIAN_QUERIES]] applies with $\gamma=1/2$. The required smoothing error follows by the polynomial Lipschitz bound in $G$ of the original (1) program, coupling the same seed for $G$ and $(1-n^{-C})G+\sqrt{1-(1-n^{-C})^2}\,G'$ for sufficiently large $C$. The Gram denominators are unnecessary for this step. For any fixed requested $D$ choose a fixed Hermite cutoff $e_*$ so the $L^2$ tail is $O(n^{-D})$. The exponents controlling the representation can be fixed before choosing this cutoff.

## Finite transcripts

Fix the public data and external scalar draws. Each site holds one independent block of all its private and response normals, including those used at later times. Reduce the independent simulation to the integer transcript of [[CENTERED_SITE_MARKS]] as follows. Choose any fixed required accuracy $n^{-A}$. Round each site contribution to each scalar reduction on a dyadic grid of mesh at most $n^{-B}$ and at least $n^{-B}/2$, and record the integer sum. The exponent $B$ can be chosen after $A$. Other operations may use equally fine or finer grids. The values in a potential transcript determine all scalar variables, so the site calculation at any site is indeed local at fixed transcript. Approximating the public data and Gaussian inputs to sufficiently high precision, these integer simulations approximate $F$, all directions and responses to $O(n^{-A})$ simultaneously on good draws. This follows by a fixed induction over instructions, losing at most a factor $O(n)$ per reduction and polynomial Lipschitz factors in the other operations. Use polynomial magnitude caps and lower bounds for Gram denominators with slack, so all potential transcripts have polynomial ranges. Ordinary clipped arithmetic suffices in invalid calculations. This construction compares numerical **values** in the simulation. Agreement of integer transcript records between different precisions is unnecessary.

Use negligible errors for the original Gaussian inputs by the quantile construction of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Use the Hermite polynomials on the generated $y_t$ coordinates directly. At fixed transcript use the local formula for a direction with the following conventions. With $D_t$ the supplied normalizing denominator and $c_{tj}$ the scalar projection coefficients supplied by the transcript, write
$$
           \sqrt n\,u_{t,i}
             = \frac{\sqrt n}{D_t}
                \left(x_{t,i} w_{t,i}-\sum_j c_{tj}e_{j,i}\right).
                                                                    \tag{4}
$$
Set $x_{t,i}=0$ off the first $n$ sites. The $e_j$ are the fixed known directions for this orientation and the earlier query directions for that orientation. Bound $|c_{tj}|,\sqrt n/D_t, |w_{t,i}|$ by fixed polynomials in $b$ with slack in the local formula. Known unit vectors can be supplied to sufficiently high precision, clipping individual entries to magnitude two. Use the clipped formulas recursively for earlier directions. Then for **every** potential transcript the first term of (4) is bounded by $\operatorname{poly}(b)$, and the second term is bounded in absolute value by a deterministic profile $p_i$ with $\sum_i p_i^2\le\operatorname{poly}(b)$. Indeed known directions have bounded squared norms and earlier directions have entries $\operatorname{poly}(b)/\sqrt n$ uniformly by induction in (4). These caps preserve the approximations just proved on good simulations. In implementing the original reconstruction of (1), supply each needed coefficient by its own reduction or scalar arithmetic. Scalar multiples outside (2) can use the original program values. Thus no inversion of such a multiple is needed.

## Coefficient samples

Let $V_*=\mathbb E\operatorname{Var}(F\mid\Theta)$, and draw an independent copy $F'$ in the independent simulation given $\Theta$, so $\mathbb E(F-F')^2=2V_*$. For a positive degree $e\le e_*$, use the coefficient formula (3)–(4) of [[PERMUTATION_AVERAGED_QUERIES]] before its symmetrization. Take a fixed assignment of occurrences to queries. For any exact partition $\tau$ of the $2e$ endpoints, at vertex $a$ let
$$
 g_{ia}=\prod_{\text{tails at }a}\sqrt n\,u_{t,i}
                     \prod_t {\rm He}_{d(a,t)}(y_{t,i}),            \tag{5}
$$
where $d(a,t)$ is the number of heads there at query $t$. The conditional coefficient at a list of entries having those equalities uses the expectation of
$$
                        n^{-e/2}(F-F')\prod_{a\in\tau}g_{i_a a}
                                                                    \tag{6}
$$
over the two independent simulations, given $\Theta$. The site indices $i_a$ in (6) are distinct. All assignment terms are summed and the resulting coefficients are multiplied by matrix Wick products with factor $1/e!$ as there. Replacing the exact simulations in (6) by the finite transcript ones incurs arbitrarily small inverse polynomial error, by the preceding comparisons and fixed Gaussian moments. The subtraction of $F'$ is justified by the latest assigned independent response in the exact simulation.

Use [[CENTERED_SITE_MARKS]] on (5), with $F-F'$ as its external multiplier, using the finite approximation of $F$ determined by the sums and external scalars. Mark a vertex as in [[FRESHLY_WEIGHTED_DIRECTIONS]] when it is a leaf or has heads and at most one tail. Also fix one occurrence with latest assigned time and mark the vertex containing its head in every partition. We claim we can obtain a separable sample with scalar $C_*$ bounded by $\operatorname{poly}(b)$ and unary factors $w_{ia}$ satisfying
$$
     |w_{ia}|\le\operatorname{poly}(b),\qquad
     \sum_i|w_{ia}|^2\le\operatorname{poly}(b)
                          \quad\text{for each marked }a.             \tag{7}
$$
For a marked vertex with no tail the product in (5) has negligible mean at fixed transcript because the response variables themselves at the site are independent standard normals to quantile accuracy and some degree is positive. The same conclusion holds for the vertex of the chosen latest head regardless of its tails. All tail factors in (5) are measurable before that response when the transcript is frozen.

If there is one tail, split (4) into its fresh term and its remaining term. The fresh term times **any** of the displayed products of Hermites has negligible mean in the local unconditioned law at fixed transcript. All response variables are independent of $x_{t,i}$, and the local coefficient and clipped weight at fixed transcript do not use that fresh draw. At added sites this term is zero. This includes an outgoing leaf. Products here can use exact dyadics on the separately approximated factors, with rounding performed only after evaluating the mark. These zero or negligible means can therefore be supplied. The second term times any of the Hermite products has magnitude at most $\operatorname{poly}(b)p_i$ without computing its mean. For this term use the uncentered version (10) of [[CENTERED_SITE_MARKS]], with no sign added. Its estimate is bounded by a constant times its maximum magnitude at the site by (8) of that result, also on flagged sites. Add the two estimated factors at the tail vertex, using the same panel, multiplier and frequency for all terms. By multilinearity and distinctness, (2) there is still valid. This proves (7). Exceptional outputs can be clipped by checking (7) with slack and using a zero multiplier on failure.

For a fixed $\tau$ enforce the distinctness of its vertices by inclusion-exclusion. This gives unrestricted graphs indexed by partitions $\pi$ coarser than $\tau$. At each resulting vertex use the product of its constituent unary factors. No re-evaluation of the Hermite degrees in (5) occurs. A marked vertex of $\pi$ contains at least one marked vertex of $\tau$, so (7) remains true. There are only boundedly many terms. Each uses a matrix Wick sum $W(H_\pi)$ as in [[WICK_SUMS_ON_GRAPHS]], on the independent matrices $G$, with the orientation of each matrix entry determined by its actual use. The separable coefficient in front, before the constant combinatorial factors and taking a real part, is
$$
                             n^{-e/2}(F-F')C_* .
$$

## Error and cost

For $\pi$ with $v$ vertices and $z$ marked vertices, set
$$
                            s=e-v+z .
$$
The squared Gaussian norm of the Wick sum conditional on the simulations is at most $e!\prod_{a\in\pi}\sum_i|w_{ia}|^2$. This follows from the Wick matching identity, since for each possible edge matching the other labels are determined and the absolute pair sum is bounded by Cauchy–Schwarz. Thus the squared norm of the one-sample term including the multiplier is
$$
                   \widetilde O(V_* n^{-s})+O(n^{-D'})               \tag{8}
$$
with $D'$ arbitrarily large by the finite-accuracy choices. The coefficient randomness is independent of $G$ given $\Theta$ in this estimate. For clarification about approximate inputs, first use the exact public data rounded to the chosen precision independently of $G$ as explained below.

Put $x_\pi=\sum_{a\in\pi}(\deg a-2)_+=2(e-v)+l$, where $l$ is the number of leaves. Since $z\ge\max(1,l)$, we have $s\ge 1+\lfloor x_\pi/2\rfloor$. By Jensen in (8), the bounded term count, and the Hermite cutoff, the matrix-dependent part of $m_F$ has squared norm at most $o(1)V_*+O(n^{-D''})$ with $D''$ as large as required. Here the uniform entry errors in (6) can be summed over at most $(O(n^2))^e$ lists since $e_*$ is fixed. Thus by total variance and [[REGULAR]],
$$
               V_* = V+\mathbb E\operatorname{Var}(m_F\mid\Theta)
                          = O(V_N).
$$

For $s>k$ omit the term. For $1\le s\le k$ average $n^{k+1-s}$ independent samples given the public data and matrices, using fresh private randomness for each. The expected conditional variance of this average is $\widetilde O(V_N n^{-k-1})$ by (8). For $s\ge2$ the single-configuration cost for the Wick sum is $\widetilde O(n^{s+1})$ by [[MOVING_VERTEX_WEIGHTS]]. For $s=1$ the excess is at most one, and the component argument of [[FRESHLY_WEIGHTED_DIRECTIONS]] gives at most two edges even before adding the extra mark. The cost is then $\widetilde O(n^2)$. Complex weights use real and imaginary parts. Thus all samples of each term, including their $\widetilde O(n^2)$ panel and lattice work, fit $\widetilde O(n^{k+2})$. Estimate the degree-zero term by $n^{k+1}$ independent simulations with no panels, costing $\widetilde O(n)$ each. Its squared error is also $\widetilde O(V_N n^{-k-1})$. A bounded sum of errors has the required bound.

## Public rounding and transfer

It is important that a lattice or a panel chosen using an approximation to $\Theta$ leaked from $G$ should not be treated as independent of $G$. Use independent public rounding coins internal to the estimator for the following coupling. Round each exact public coordinate to a dyadic grid of mesh $h$ with its origin shifted by an independent random multiple of $h/2^b$ in $[0,h)$. The resulting rounded data depend only on $\Theta$ and these coins. If the implemented public data have coordinate error at most $\delta$, the chance of disagreement on any particular rounded coordinate is at most $2\delta/h+2^{1-b}$, using coins independent of preparation. Choose $h$ an arbitrarily small fixed inverse power and then $\delta$ sufficiently smaller, union bounding over the polynomially many coordinates and including their possible failure probability. The same rounded data can be used in all independent simulations. In the proof condition also on their rounding coins, which are independent of the independent-simulation inputs and $G$. The comparison in (6) uses the numerical-accuracy argument for every such rounding, so the expectation estimates have the same uniform error bounds. On disagreement of the coupled data, charge the clipped estimator and bounded target by the chosen exceptional probability.

Use prepared $G$ to the required accuracy only in the final matrix polynomials. By (7) and polynomial magnitude bounds for the Gaussian entries on the box, these bounded-degree polynomials with polynomially many terms have polynomial error amplification. The graph and site loops, including arithmetic, routing, lattice routines and truncations, have the uniform printing bounds in the cited results. One can choose all internal errors after the cutoff and after fixing the requested order, making their total negligible at the required power. Clip before rounding the final output. For boundedly many widths and for budgets below the specified threshold use the conventions of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]]. This proves the theorem.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

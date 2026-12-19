# STATEMENT

**Lemma 20.** This extends [[GAUSSIAN_CHARTS]] to the conditional laws needed in [[ADAPTIVE_SCALAR_REDUCTIONS]]. All polynomial bounds here count the precision $B$, input descriptions and magnitude exponents as in that lemma. Include the bit length of the parameter grid. We use fixed dimension throughout.


Let $\Theta$ be an equally spaced dyadic grid in a bounded interval, specified by the bit strings for its endpoints and mesh. The interval length and inverse mesh are at most two to the power of the input size. Let $g(y,z)$ be a bounded tuple of semialgebraic functions on $\Theta\times[-4B,4B]^d$, with the stated descriptions on the ambient real box. Put $Z\sim\mathcal N(0,I_d)$.

In polynomial bit time partition $\Theta$ into polynomially many consecutive intervals of grid indices. For any such interval and any subinterval $I$, let $t\in[0,1]$ be the affine coordinate of $y$ in the convex hull of $I$, taking $t=0$ for a singleton. There is a polynomial bound $n_*$ such that for **any** integer $n\ge n_*$ the following sampling rule can be constructed in time polynomial also in $n$.

- Choose $m\in\{0,\ldots,n\}$ with probabilities
$$
b_m(t)=\binom n m t^m(1-t)^{n-m}.
$$
- Draw an independent uniform vector $U$ of fixed dimension and return $P_m(t,U)$. Each $P_m$ is polynomial on axis-parallel boxes of $U$ alone, with dyadic coefficients and breakpoints of polynomial length. Counts and degrees are polynomial.

Uniformly on the grid there is a coupling of this output with $g(y,Z)$ having error at most $2^{-B}$ in maximum norm except with probability at most $2^{-B}$. Values at Gaussian inputs beyond the truncation can be arbitrary. The same $n$ can therefore be used for many different functions on a common subinterval, making the choice probabilities identical across those functions. The maps $P_m$ can differ.

# PROOF

## Charts valid at every grid point

Use the triangular chart proof of [[GAUSSIAN_CHARTS]], with $y$ held as a parameter in all operations and never integrated. We detail how to ensure the uniformity in $y$. At any positive dimension write the integrated coordinates as $(x,u)$, with $u$ last. For every nonzero exceptional polynomial or leading coefficient needed in the proof, take successive leading coefficients in the integrated variables to obtain a nonzero polynomial in $y$. Mark its grid zeros. This gives polynomially many exceptional values, by the root tests of [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] and binary search in the grid. At a marked value apply the original chart assertion after substitution, treating the value as a singleton parameter. On the remaining grid values the final leading coefficients are nonzero rationals of polynomial bit length, bounded below in modulus by $2^{-\operatorname{poly}}$. This is enough in place of the final nonzero integer in the base-volume estimate. The same auxiliary precision and discard bounds therefore work for each $y$ separately. Specialisation of a nonzero exceptional polynomial to the zero polynomial in all integrated variables has been excluded. Zeros on lower-dimensional subsets of the integrated variables may be ignored at fixed $y$ as before.

All cuts, width bands and domains used in that proof remain semialgebraic in $(y,x)$, of polynomial description after fixed-dimensional elimination. Each recursive call returns a partition into grid intervals and polynomials in $y$ and the chart coordinates, with the same estimates for every grid point of the indicated interval. Use a common refinement by sorting the grid endpoints of the different calls. In one parameter the number of intervals is at most the sum of the numbers before refinement. The depth is fixed, so even copying all charts into all applicable subintervals takes polynomial time.

For clarity, the new base of the induction has one parameter and no integrated variables. The domain tests and the graph tests in that variable give the same univariate exceptional polynomial as in the interpolation step of [[GAUSSIAN_CHARTS]]. Include the endpoints of the parameter range. Partition at the real parts of its complex roots. Away from these cuts, domain membership is constant and selected graph values extend to discs avoiding the exceptional roots. Subdivide gaps by halving towards endpoints and then by 32 as in that step, stopping when each discarded end interval is shorter than one quarter of the parameter mesh. There are only polynomially many such intervals and each contains at most one grid point. Put those points and all grid points on cuts in singleton cells and evaluate graph values there by bisection. For every remaining piece take the first and last grid points in it by ordered-root comparisons. Interpolate on their closed hull if there are two or more, using rational equispaced nodes. The disc of four times this new length about its centre still avoids all exceptional roots with distance at least $2^{-\operatorname{poly}}$, by the gap subdivision. The contour estimate therefore works at polynomial degree. Graph values at the rational nodes can be bisected to polynomially increased precision to allow the Lagrange basis norm. Endpoints shared by adjacent pieces can be assigned once. This proves the induction base including exact domain choices. The construction covers **every** parameter grid point, even when a model forces a reduction to equal a branch endpoint.

## Normalisation on subintervals

Set $R=4B$ and use the polynomial density $p$ and band decomposition from [[GAUSSIAN_CHARTS]], at auxiliary accuracy $2^{-a}$ with polynomially increased $a$. For each interval of the preceding construction, index its charts by $q$. The constants $c_q>0$ include the band power and the product of the dyadic lower width bounds, independent of $y$ in the interval. We have rational polynomials $F_q(y,v)$ for the values of $g$ and $h_q(y,v)$ for the normalised densities, $v\in[0,1]^d$. For grid $y$, the $h_q$ are between $1/2$ and a dimension constant $C$. The approximations and measure bounds of the Gaussian sampling proof hold uniformly on that grid. In particular for
$$
H(y)=\sum_q c_q\int_{[0,1]^d} h_q(y,v)\,dv,\qquad
H_*=\int_{[-1,1]^d} p(x)\,dx
$$
we have $|H(y)-H_*|\le \epsilon=\operatorname{poly}(R)2^{-a}$ and $H_*\ge c_d R^{-d}$. Indeed for each fixed $y$ only the discarded volume and the relative approximation on retained charts affect this difference.

We need slightly relaxed bounds throughout real intervals. Let $D\ge1$ dominate all individual degrees. Split every interval having fewer than $1000(C+1)D^2$ grid points into singletons. On the hull of any remaining interval a degree-$D$ univariate polynomial with grid supremum $M$ has supremum at most $2M$, since the distance to a nearest grid point as a fraction of the length is at most the reciprocal of the number of gaps, and the Markov derivative bound after rescaling is $2D^2$ times the supremum. Thus $|H(y)-H_*|\le 2\epsilon$ on the hull. Applying the same derivative bound to $h_q$ with $v$ fixed shows that $1/4\le h_q\le 2C$ throughout the hull. These estimates persist on every subinterval $I$. For a singleton substitute its parameter value before these operations.

Write $y$ as the affine function of $t$ on $I$. Use the tensor Bernstein operator of [[GAUSSIAN_CHARTS]] on $(t,v)$ with a common degree $n$ above a sufficiently large polynomial in $D$ depending on $d,C$. We have the exact expansion
$$
h_q(y(t),v)=\sum_{m=0}^n\sum_{\ell\in\{0,\ldots,n\}^d}
 d_{qm\ell}\, b_m(t)\prod_{j=1}^d b_{\ell_j}(v_j),\qquad d_{qm\ell}>0 .
$$
The inverse operator norm is at most two, and positivity holds by the same perturbation bound as in the earlier lemma. This also applies for a singleton by taking the polynomials independent of $t$.

Put $H_m=\sum_{q,\ell}c_q d_{qm\ell}/(n+1)^d$. Integrating gives $H(y(t))=\sum_m b_m(t)H_m$. Applying the one-variable inverse Bernstein operator to $H-H_*$ and evaluating on the nodes $m/n$ yields
$$
|H_m-H_*|\le4\epsilon .
$$
Here the norm bound applies on the small degree-$D$ subspace, since $H$ itself has degree at most $D$. The Bernstein coefficients are unique, so the displayed $H_m$ are exactly the values obtained this way.

## Sampling

After choosing $m$ with the stated probabilities, choose $(q,\ell)$ from the fixed probabilities
$$
\frac{c_q d_{qm\ell}}{(n+1)^d H_m}.
$$
Draw the $d$ independent beta variables with parameters $(\ell_j+1,n-\ell_j+1)$ and return $F_q(y(t),v)$. Replacing $H_m$ in this law by $H(y(t))$ would give the normalised polynomial chart densities exactly, by summing over $m$. Since $H_*$ is bounded below, the two laws differ in total variation by $O_d(R^d\epsilon)$. The earlier Gaussian sampling proof then supplies the coupling. Round the cumulative probabilities conditional on $m$, approximate beta inverses on dyadic subintervals, compose the polynomials and round coefficients as in that proof. All errors and excluded probabilities can be made smaller than $2^{-B}$ in total by polynomially increasing the auxiliary precisions. This gives the functions $P_m$ as claimed.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

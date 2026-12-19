# STATEMENT

**Lemma 25.** This extends [[ADAPTIVE_SCALAR_REDUCTIONS]] to another type of reuse of a local Gaussian block. It covers sharp, saturated tests before the reuse. It does not require a density for the observation.


Use the stage hypotheses and cost conventions of [[REUSING_POLYNOMIAL_OBSERVATIONS]]. Replace its polynomial observation by the following one. A bounded number of observations is given by
$$
 T_0=\sum_i F_i(Z_i)
$$
where each $F_i$ is a model-dependent tuple on the local block of standard normals. On the box $[-4b,4b]^d$ use a partition at site $i$ into a fixed bounded number of ordinary categories and an exceptional part $E_i$. The partition has semialgebraic tests of polynomial description in $b$, constructible with the site data. On each ordinary category $j$ suppose $F_i$ equals a vector $v_j$ **common to the sites** up to an error $\nu=O_C(N^{-C})$ for all fixed $C$. Allow a fixed number of separate lists of such levels on subsets of sites. One may first subtract any known deterministic site term. On $E_i$ the ordinary computation of $F_i$ may be arbitrary. Assume
$$
 \sum_i\Pr(Z_i\in E_i)\le\operatorname{poly}(b).
 \tag{1}
$$
The bounds may hold outside a set of models of probability $\nu$. All coefficients and levels are available to polynomial bit precision in the usual preprocessing bounds.

From $T_0$ and the previous computations obtain the parameter $y$ of the same stage. Return the allowed local or dense sums of $g_i(y,Z_i)$ using the **same** site draws. The resulting architectures admit advice-free pairs [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]] for every $k\ge1$.

For example, for $x_+=\max(x,0)$ let
$$
 F_i(z)=(z-a_i)_+-(z-a_i-q)_+,\qquad q\ge0.
$$
For common $q\le\operatorname{poly}(b)/N$ there are two ordinary levels $0,q$ and the transition intervals satisfy (1), for arbitrary model thresholds $a_i$. Later uses of $z$ need not be saturated. The same construction handles a fixed number of correlated threshold tests at each site.

# PROOF

## Proof

### Site probabilities and conditional laws

Truncate the normal blocks at $4b$, losing probability $\nu$. Compute their categorical probabilities, including the exceptional parts, to absolute error $2^{-10b}$ by the fixed-dimensional chart and integration argument of [[GAUSSIAN_CHARTS]]. Use its polynomial normal density and dyadic bands, integrating the approximating chart polynomials. Delete categories of computed probability below $2^{-2b}$, and renormalise the remaining dyadics to rational probabilities. The product law changes in total variation by $\nu$, by summing the site errors. All retained true probabilities are at least $2^{-2b-1}$. On a site with no ordinary category left, treat the site as exceptional with probability one.

For any retained piece, the Gaussian coordinates and $g_i(y,Z_i)$ conditional on membership can be sampled to coupling accuracy $2^{-b}$ in probability and value by the same construction as [[ONE_PARAMETER_CHARTS]]. In that proof restrict the charts to the piece, whose tests are independent of $y$. Take a sufficiently increased polynomial accuracy for the original density, discarded volume and chart approximations. The common integrated unnormalised mass $H_*$ is now at least $2^{-2b-2}$ times the old one. The grid-to-hull and inverse Bernstein operator estimates there are absolute. After division by the new lower bound the errors can still be taken below $2^{-b}$ with polynomial precision. The positive bounds on the density divided by its band power and the normalised widths are unchanged. For exceptional sites sample only the coordinates, without a parameter, and keep them for both computations. When a label is supplied individually the conditional sampler can be called directly on a single query at polynomial bit cost.

### Exceptional sites

Independently select the exceptional sites with the just computed probabilities. The expected count is polynomial in $b$ by (1), since truncation and the probability approximations cost $\nu$. Cap it by a sufficiently large power $b^c$. The probability of overflow is $\nu$ by the exponential Markov bound for a sum of independent indicators.

Here is one implementation for many columns. Precompute a balanced binary tree of intervals of sites. At a node store the probability of no selection, the product of its two child values. Sample whether the root is occupied. At every occupied node draw the two child occupancy bits from their independent Bernoulli laws conditioned on at least one success. Descend on occupied children only. Each occupied node contains at least one selected site, so the cap of $b^c$ suffices separately at every level. Node probabilities can be rounded up to errors $O(N2^{-10b})$ by rounding products to $10b$ fractional bits and using the unit interval Lipschitz bound in each argument. For a positive probability of occupation the denominator is at least the smallest positive selection probability, at least $2^{-2b-2}$. Nodes with zero probability can be identified by exact Boolean flags. Thus the entire sampling changes with probability $\nu$ under this rounding and finite-bit choices. All addressed reads are implemented for the whole batch by sorting. Preprocessing costs $\widetilde O(N)$, and sampling costs $\operatorname{poly}(b)$ per column up to sorting.

Draw and store the selected sites individually as above. Conditional on the list, all other site labels are independent with probabilities restricted to the ordinary categories. The remaining observations are determined by category counts.

### Grouping the ordinary sites

For each site with positive total ordinary probability, condition its computed probabilities on the ordinary set. Group sites by the list of levels used, by which categories have positive probability, by a most probable category designated zero, and by the dyadic band $[a_j,2a_j)$ of every other positive probability. There are only $\operatorname{poly}(b)$ groups by the bit bounds and fixed number of labels. The grouping depends on the model alone. Within each group the hypotheses of [[CONDITIONAL_CATEGORY_COUNTS]] hold. For each column supply the selected exceptional locations as deletions. The sum of their caps is still polynomial in $b$ even if the same cap is allocated per group.

First obtain each group's count vector by one batch call under the ordinary product law, subtracting the deleted terms. Generate $T_0$ by the levels, the deterministic terms and the exceptional contributions. Use it to obtain $y$. At this point the initial ordinary labels may be forgotten. Run the conditional algorithm of [[CONDITIONAL_CATEGORY_COUNTS]] separately in each group, using $y$ to generate the associated local data in each proposal or individual call. In a batch proposal calculate the needed count indicators jointly with all the local sums. Remove each hole's contributions by evaluating the identical proposal at that individual index. These evaluations, and the individually selected sites, cost $\operatorname{poly}(b)$ per column for the local case and $\widetilde O(N)$ in the dense case including the output weights. Accepted sites are used exactly once. The final stored exceptional sites are used with their original values.

For the exact reference experiment the conditional algorithm reproduces the original joint distribution of counts, ordinary labels and coordinates. Indeed, given the counts and exceptional locations and coordinates, the ordinary label arrangements are independent between groups with exactly the respective posterior laws. The parameter $y$ is computed from the recorded data and external variables. Within an arrangement the ordinary coordinates are independent under their indicated site conditions. This is why the common-level representation is useful even if many of the probabilities are tiny. The replacement of the observations by their stated levels costs only $\nu$ in value on the boxes. All continuity estimates in comparing to the original program concern its ordinary operations and apply as in [[REUSING_POLYNOMIAL_OBSERVATIONS]]. In particular there is no continuity requirement on the partition tests as functions of the parameter.

### Implementing the batch proposals

At a call on a fixed interval and allowed set $F$, first generate label (1) of [[CONDITIONAL_CATEGORY_COUNTS]] at every nominal site. The vector of tilts lies in a fixed-dimensional cube. Here are details giving fixed masks as in [[ADAPTIVE_SCALAR_REDUCTIONS]]. For $j\in F$, the ratio to its probability at zero tilt is
$$
 R_{ij}(\lambda)=
 \frac{e^{\lambda_j}}{\sum_{l\in F}q_{il}^{F,0}e^{\lambda_l}}.
$$
On the cube it lies in $[e^{-2},e^2]$. Approximate by a polynomial of degree and bit length polynomial in $b$, uniformly to $2^{-5b}$. Use Taylor polynomials for the exponentials and the geometric expansion of the reciprocal about a fixed upper bound on the denominator with slack. The denominator is uniformly bounded away from zero. Use the positive Bernstein expansion of [[GAUSSIAN_CHARTS]] in the affine coordinates $(1+\lambda_j)/2$. With common degree polynomially large in the approximation degree, every coefficient is positive. For each multi-index the sum of the coefficients weighted by $q_{ij}^{F,0}$ over $j$ is within $2^{1-5b}$ of one by the same inverse-operator estimate applied to the approximated identity $\sum_j q_{ij}^{F,0}R_{ij}=1$.

Choose the multi-index by the product of the common binomial probabilities. At each index choose $j$ in proportion to the positive weighted coefficients. The resulting law is within $O(2^{-5b})$ of (1). After rounding its fixed cumulative-probability intervals, this second choice is a box mask of one further independent uniform. Use the digit trick of [[ADAPTIVE_SCALAR_REDUCTIONS]] for each common binomial choice. The count indicators are included as exact labels of the masks.

Conditional on $j$, sample the parameter-dependent local tuple as above, using additional independent uniforms. Refine the intervals of the parameter grid by the finitely many ordinary categories, then run the common-node construction of [[ADAPTIVE_SCALAR_REDUCTIONS]]. Each term now has the original form of a box polynomial multiplied by a column factor. Indeed each extra choice for $\lambda$ adds only fixed masks, with selected binomial index depending on the column. Taking products with the choices for $y$ and with the fixed category masks creates polynomially many terms in $b$ and uses only boundedly many uniform coordinates. The same procedure applies to the initial count call with no parameter-dependent local data. A single-site read at a hole uses the very same node, column number, torus seeds, masks and polynomial maps as the batch call. In the finite implementation use sufficient guard precision and read the masks directly. For the full count sums, rounding to the nearest integer after the fast evaluation recovers the exact ideal integer outside the negligible evaluation error and overflow events.

### Error and work

Use the ideal affine torus points and common-mask computations in each call. At every new call, conditional on the earlier history, proposals for two different columns have product law and the marginal law of a column depends only on its own history and the model. This follows from the proof of [[ADAPTIVE_SCALAR_REDUCTIONS]], including individual reads at holes. Use new independent seeds for each attempt, and separate per-column coins for exceptional lists, rejection, assignment of rare labels and terminal sampling. Caps are applied separately per column, masking inactive calls. Thus ideal columns are pairwise independent given the model. Each conditional probability comparison and label choice can be coupled with its reference counterpart with probability of disagreement $\nu$ over all sites and attempts by the preceding bounds. Auxiliary output values drawn at a given label couple by the conditional chart bounds. Comparing the ideal column to true inference uses the polynomial Lipschitz bounds on the original computations for changes in $y$ and in the retained Gaussian coordinates. No stability of a count posterior with respect to $y$ is needed.

Apply the dithered quantisation and overflow-retry argument of [[ADAPTIVE_SCALAR_REDUCTIONS]], with precision increased for the polynomially many operations and arrays. Noninteger sums are routed through the same quantisations in the two implementations. Individual hole corrections are evaluated to increased precision before this rounding. The count sums use their integer property. On prior agreement, the fast-sum approximation and mask coupling estimates apply to the current call at its exact finite parameters. Use one common cap for the small-box hits in each call, with overflow probability at most the reciprocal of four times a polynomial upper bound on the call count in $b$. Repeating full independent trials and accepting the first without overflow costs at most a constant factor in ideal mean squared error, plus $\nu$. This gives error $O(V_N/L)+\nu$ for $L$ the next power of two at least $N^{k+1}$, with the bounded final output. On model exceptions the contribution is at most a constant times their probability.

The groups, suffixes, repetitions, masks and individual reads cost only powers of $b$ beyond the bounds of [[ADAPTIVE_SCALAR_REDUCTIONS]]. Perform the elementary probability computations, interval groupings, fixed-dimensional integrations and tree operations with the same uniform construction, padding all polynomial-size-in-$b$ tables to their deterministic capacities. All bounds and overflow flags can be enforced on every input. The total size and printing time are $\widetilde O(N^2+L)$ in the local case and $\widetilde O(N^3+NL)$ in the dense case. The budget and regularity arguments of that theorem now apply, including the other budgets and finite widths. This proves the result.

## Range

The count reduction uses a bounded list of common levels. A sum of independently selected **site-specific** weights may have many more possible values than any fixed tuple of category counts. The proof also leaves open a later dense product applied to nonlinear mixtures of the current dense sums.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

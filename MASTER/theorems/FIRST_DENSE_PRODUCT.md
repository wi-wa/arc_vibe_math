# STATEMENT

**Lemma 13.** The following partial answer to [[IS_ONE_MATRIX_PRODUCT_ENOUGH]] imposes no condition on the gradient steps beyond membership in $\mathcal A_{\rm gd}$ of [[CLASSES]]. All conditions below concern live inference. Use real arithmetic for the representations, and allow rounding errors as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]].


Each of the following conditions suffices for an advice-free pair mechanistic to order $k$ for every integer $k\ge1$.

1. There is no live square matrix product. No entrywise maximum with vector result depends on fresh randomness. All scalar maxima are allowed, with arbitrary feedback of scalars into vector instructions.
2. There is a live square product. Process the inference program allowing fresh square matrix calls to be simulated as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. Each product by a square **model** matrix or its transpose has argument expressible as a sum of a fixed number of vectors of the form
$$
\alpha_s D P(z_s).
$$
Here $s$ labels a single simulated inference, $\alpha_s$ is an available scalar, $D$ is a model-dependent $N\times N$ matrix, $z_s$ lists the fresh site vectors and rows and the Gaussian innovation vectors of fresh matrix calls available so far, and $P(z_s)_i=P_i(z_{is})$ is a fixed-degree site polynomial with model-dependent coefficients. Model preprocessing for all $D,P_i$ takes $\widetilde O(N^3)$, including uniform printing, and consists of fixed-depth compositions of polynomially bounded sums of polynomial length, products, maxima and the fixed normalizations. The identity and diagonal matrices are allowed.

In particular condition 2 holds with no live square **model** product. It also holds for any number of dense model products on local polynomials in fresh vectors, combined linearly with arbitrary available scalar coefficients. Any nonlinear processing downstream of those products is allowed when it does not feed back into a model product except through the displayed representation. Products of model matrices and diagonal maps can be precomposed by schoolbook multiplication.

# PROOF

## Proof

Use [[CIRCULANT_GAUSSIANS]] at the least power of two $L\ge 2N^{k+1}$. Supply each fresh vector and row from an independent such batch. Supply scalar draws independently across samples. Conditioned on the model, all samples are pairwise independent, even for the entire list of input draws and innovations.

**Local case.** In case 1, precompute all model-only vector values, including maxima. Between scalar reductions every local vector can then be expressed as a polynomial of fixed degree in the fresh entries at that site and a fixed number of previously computed scalars, with model-dependent coefficients. Treat each available scalar as a new indeterminate regardless of how it depends on the fresh variables. A transposed row times a scalar preserves the representation. At a vector mean or row product, expand in monomials in the scalars, including the row entry in the local polynomial if needed. Compute each resulting sum of site polynomials for all $s$ by [[CIRCULANT_GAUSSIANS]] in $\widetilde O(L)$ and evaluate using the actual values of the preceding scalars. This is exact for the unrounded operations with dyadic constants. The cost is $\widetilde O(L)$ for all reductions together. With at least one live vector this fits $\widetilde O(N^kt_I)$ since $t_I=\Omega(N)$ by [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]].

If only scalars are live, the local integration lemma in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]] computes the clipped real Gaussian expectation with the given model as dyadic parameters to error $2^{-b}$ in $\operatorname{poly}(b)$ time. There are a fixed number of fresh scalars and operations. This cost fits the threshold even when $t_I=1$.

**Dense case.** Materialize the fresh vectors. For a square model matrix $M$ in the indicated orientation, precompute the matrix $N^{-1/2}MD$ for each summand. This costs $\widetilde O(N^3)$, including precomputations. Apply the weighted sum algorithm to the $N$ rows with these entries absorbed into the corresponding $P_i$. The result for all $s$ costs $\widetilde O(NL)$. Multiply by $\alpha_s$ and add. All other ordinary operations cost at most $\widetilde O(NL)$. A fresh matrix costs $\widetilde O(N)$ per column by the projection updates in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], also for repeated and transpose calls. Use the batched innovations on the first $N$ coordinates and separate independent draws on the fixed number of padding coordinates. Each column has the correct innovation law up to the coupling error below. The total $\widetilde O(N^3+NL)$ fits $\widetilde O(N^kt_I)$ by $k\ge1$ and $t_I=\Omega(N^2)$.

**Accuracy and uniformity.** Use the model reconstruction in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] and polynomial bounds from [[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS]]. No part of the training run is needed. The Gaussian coupling of [[CIRCULANT_GAUSSIANS]] actually gives squared error $O(e^{-c b})$ with absolute $c>0$. Within one column use independent copies of that coupling. With probability $1-O(e^{-c' b})$ all its inputs are polynomially bounded and within $e^{-c'b}$ of the real Gaussian inputs, for some $c'>0$. For fresh matrix simulation use the same padding as Theorem 8, of size $2^{-\lfloor b^{3/4}\rfloor}$. Each of its boundedly many divisions has denominator at least that size in exact arithmetic whenever a new direction is normalized. In the recursion one can use normalized direction vectors, as in Theorem 8, without separately computing inverse Grams. Error amplification through these operations is at most $N^{O(1)}2^{O(b^{3/4})}$ on the good event. Thus the exponentially small input errors stay smaller than half the padding, and both the resultant error and the error from the padding itself are negligible. For the remaining operations use exact dyadic sums and products, with fixed constants and normalizations rounded to $O(b)$ fractional bits at sufficient precision. With the indicated preprocessing and bounded depth, lengths stay $\operatorname{poly}(b)$ and the propagation loss is polynomial in $N$. Overflow and unsafe divisions can use bounded fallback values.

Clip each column to $[0,2]$. In the notation of [[CIRCULANT_GAUSSIANS]] the marginal coupling and the real-to-printed reduction of Theorem 8 give, for each column output $Y_s$,
$$
|\mathbb E[Y_s\mid W]-\mu_N(W)|=\nu,\qquad
\mathbb E\operatorname{Var}(Y_s\mid W)=V_N+\nu.
$$
All calculations for fast sums return the same exact dyadics as evaluating the prescribed expressions on that column. Hence the pairwise independence is preserved. Averaging, clipping and rounding gives
$$
\mathbb E(\widehat\mu-\mu_N)^2\le V_N/L+\nu,
$$
up to changing the negligible error. Regularity absorbs $\nu$. As in Theorem 8 all operations on $\operatorname{poly}(b)$ bits can be printed with $\operatorname{poly}(b)$ overhead. Use ordinary sampling below a threshold $K(1+\log N)^K N^k$ and at finitely many small widths, and enlarge $K$ to cover these widths. This proves the claim under [[MECHANISTIC_TO_ORDER_K]].

## Scope

An arbitrary maximum of local functions depending on a fresh coordinate need not have a fixed-degree polynomial representation. A general dense product applied after a rectification of an earlier dense response is another case outside condition 2. These issues are relevant to the candidate $A_{{\rm win},2}$ of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]].

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

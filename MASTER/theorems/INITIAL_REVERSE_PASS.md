# STATEMENT

**Lemma 43.** This lemma handles training discontinuities in a special case of [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. Use the scalar-free grammar of [[CLASSES]], a single loss evaluation at initialization and its reverse pass. Work first on real standard Gaussian draws. Write $n=N$, $\widetilde O$ for fixed powers of $b$ in bounds, and $\nu=O_C(n^{-C})$ for every fixed $C$. Use the rescaled adjoints of [[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS]], including that theorem's description of the rank-one factors of the square gradient. At a maximum the rescaled adjoint is multiplied by the indicated zero-one choice.


There is a fixed list of square matrix queries to the original Gaussians, with adaptively computed inputs, which supplies the entire real run needed for the gradient except on probability $\nu$. The following bounds hold simultaneously outside probability $\nu$.

1. The retained inputs to the same matrix in the same orientation have empirical Gram matrix with least eigenvalue bounded below by a positive constant. Every vector, including rescaled vector adjoints, query inputs, normalized answers and both factors of each rescaled square update, has maximum coordinate $\widetilde O(1)$ and bounded empirical absolute moments to any prescribed fixed orders.
2. Every forward comparison either has absolute gap greater than $2^{-\lfloor b^{3/5}\rfloor+2}$ or is a tie on an open neighborhood of the realized variables. Choosing either branch arbitrarily at each of the latter ties gives the same exact aggregate gradient in the initial parameters.
3. Couple all discrete Gaussian draws of [[WIDE_ARCHITECTURE]] with their continuous counterparts. The one-step updated parameters for any polynomially bounded implemented rate agree with the real ones to coordinate accuracy $\nu$ on this event. A real run with independent Gaussian padding of the queries as in [[TRAINING_AND_FRESH_FACTORS]] also agrees to accuracy $\nu$ if one declares a comparison a tie whenever the gap is at most $2^{-\lfloor b^{3/5}\rfloor}$ in absolute value. This last assertion uses the full uncompressed list of calls. It applies to its numerical simulation with errors $2^{-b+o(b)}$ in the input draws and operations.

# PROOF

## Formal sites

There is nothing to prove for a constant loss with zero gradients. For a mean or row loss, no preceding computation feeding a vector reads a scalar. Even a scalar draw cannot enter these formulas. After removing the final loss value, use the rescaling so that the forward and reverse program consists of a fixed number of vector and row inputs, site polynomials and comparisons, and normalized square products. Square derivatives can be recorded as pairs of their vector factors. At an exact tie use the right branch as in [[GRADIENT_ARCHITECTURE]].

Introduce free site coordinates for each input vector or row and each retained answer, as in [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS]]. Compare site functions on the open cells of all forward comparison tests so far. To define these cells, record all candidate gap polynomials under the possible preceding choices and remove the zero sets of the nonzero polynomials. Identically zero polynomials give ties. Discard answers whose inputs are linear combinations of earlier retained inputs to the same matrix and orientation with the identity valid on all the cells with the same coefficients. Replace such answers by the corresponding linear combinations. Use this procedure also in the reverse pass, in which the masks have already been specified by the forward tests. Only the actual forward masks are used. All identities can use rational coefficients by matching polynomial coefficients on finitely many open sets. The fixed choices, including the nonzero polynomials, do not depend on $n$. These are mathematical choices for analysis and may also be hardwired. No test on a random empirical rank is used to decide which calls to retain.

### Population recursion

For each retained input field $x$ form its Gram–Schmidt remainder against earlier retained inputs for the same orientation and matrix, in the inner product $\mathbb E fg$ under the site law so far. Normalize the remainder to obtain $h_j$, where $j$ numbers the retained inputs. Give this unit input the normalized answer
$$
            R_j^0=y_j+\sum_{l\perp j} h_l\,\mathbb E[R_l^0 h_j],
                                                               \tag{1}
$$
where $l\perp j$ means an earlier input to the opposite orientation of the same matrix and $y_j$ is a new independent standard normal. Give the raw input $x$ the corresponding linear combination of answers with its expansion coefficients. In the inner product in (1) the term $R_l^0-y_l$ is orthogonal to $h_j$ by construction.

Inductively all retained pivots are positive. The previous raw answers and initial inputs together have a density positive almost everywhere in the full formal coordinate space. Indeed each new raw answer, given the previous variables, has a normal distribution with positive constant variance, the squared pivot. Thus a zero pivot would give a linear identity almost everywhere and hence on all the formal open cells, contrary to retention. This argument does not require continuity across the cell boundaries. All reference fields have polynomial growth in the independent Gaussian coordinates because all population coefficients are constants.

### Empirical recursion

Use empirical inner product $\langle f,g\rangle=n^{-1}f^\top g$, and carry out the same construction in the finite simulation with empirical coefficients. Stop on a retained pivot smaller than half its positive limit. Write $H_j$ for the actual empirical unit remainder. The normalized answer to $H_j$ is distributed, conditional on earlier answers and the initial site inputs, as
$$
         R_j=y_j+\sum_{l\perp j} H_l
                 \big(\langle R_l,H_j\rangle-\langle H_l,y_j\rangle\big).
                                                               \tag{2}
$$
Here the $y_j$ are independent standard Gaussian vectors. This follows by conditioning on the previous linear queries as in [[ADAPTIVE_GAUSSIAN_QUERIES]]. The same-orientation constraints vanish on $H_j$ and the opposite constraints prescribe exactly the displayed projections. The independent simulations can therefore be coupled to the actual retained calls. Skipped calls are algebraic identities on all the open cells. We verify below that their exceptional boundaries are avoided.

Outside probability $\nu$ the empirical and reference fields have maximum coordinates $\widetilde O(1)$ and differ in empirical $L^2$ by $O(n^{-\epsilon})$ for some $\epsilon>0$ allowed to decrease at each of the fixed number of operations. The reference vectors use the same $y_j$ and the same initial inputs. To see this first impose the Gaussian boxes of radius $b$ on the independent site variables. Every fixed empirical inner product and fixed moment needed among the reference fields agrees with its population value to $\widetilde O(n^{-1/2})$ except on probability $\nu$, by truncation and the bounded-variable exponential tail bound. Polynomial site operations preserve the claimed error with a possible polylogarithmic loss by the maximum bounds.

For the tests we give the detail of the sublevel estimate. A fixed nonzero polynomial $P$ in $d$ variables occupies volume $O((1+B)^d\delta^\alpha)$ on $[-B,B]^d$ at $|P|\le\delta$, $0<\delta$ sufficiently small, for some $\alpha>0$. For positive degree take a direction where the top homogeneous part is nonzero and slice by parallel lines. The leading coefficient is constant, so the univariate root factorization bounds the length by $O(\delta^{1/\deg P})$. Constant polynomials satisfy the claim directly. The reference raw density is bounded by a constant as a product of bounded conditional densities. On the boxes the raw coordinates lie within a box of radius $\operatorname{poly}(b)$.

Suppose preceding raw coordinates have empirical $L^2$ errors $O(n^{-\epsilon})$. At all but an $O(n^{-\epsilon})$ fraction of sites their errors are at most $n^{-\epsilon/2}$ up to a fixed constant. The sublevel estimate and the independent-site exponential bound show that outside probability $\nu$ an inverse-power fraction or fewer of reference sites have any nonzero candidate polynomial within $n^{-\epsilon/3}$ of zero. On the remaining good sites every polynomial sign is preserved by the field errors, using the polynomial Lipschitz constants on the boxes. Identically zero polynomials still give ties. Thus the mask errors are also inverse-power small in empirical $L^2$. This reasoning uses all the candidate polynomials on the earlier formal coordinates and so applies to successive piecewise choices.

The empirical Gram coefficients preserve the claimed convergence, by Cauchy–Schwarz and the positive population pivots. The maximum bounds propagate through arithmetic with these coefficients. In (2), $\langle H_l,y_j\rangle=\widetilde O(n^{-1/2})$ outside probability $\nu$ by conditional normality, and the other inner products converge to those in (1) at an inverse-power rate by the same inner product comparison. This proves the induction, including that stopping has probability $\nu$. The maximum and empirical error bounds also give all required constant empirical moment bounds by comparison with the reference fields. The empirical raw Gram matrices converge entrywise to their positive definite limits.

### Microscopic gaps and the original calls

Run the empirical recursion with its specified skipping rules, imposing the earlier pivot lower bounds and polylogarithmic coordinate bounds for normalized remainders before each retained answer. A new retained **raw** answer at one fixed site has conditional normal variance equal to the current squared pivot times
$$
                         1-\frac1n\sum_{l\perp j} H_{l,i}^2.
$$
It is bounded below by a fixed positive constant on these preceding events. Thus the one-site joint law of formal coordinates, restricted to success of the tests so far, has density bounded by a constant. Indeed integrate each conditional density against the preceding history with its success indicator, dropping any new success indicator for this upper bound. Induction starts with the independent Gaussian coordinates. No independence across sites of the actual answers is required.

Apply the sublevel estimate at $\delta=2^{-\lfloor b^{3/5}\rfloor+2}$ on the polylogarithmic boxes. A union bound over all sites and all fixed tests loses only $\nu$. In particular the raw coordinates are on the open cells. The retained program agrees with the original real program by induction, since every skipped query is an identity on those cells. This proves the first assertion including all bounds for the original real run.

Every forward decision at a site is constant in a neighborhood of the realized initial variables, with zero gap throughout that neighborhood for an identically zero test. To see this, the earlier forward quantities are continuous, so the formal input coordinates stay on their open cells after a sufficiently small perturbation. Skipped identities remain true there. Intersect the finitely many neighborhoods at the given width. Freezing any choices at these genuine ties hence gives a polynomial program agreeing with the loss on this neighborhood. Its ordinary differential is independent of the choices, even if they vary from site to site. This proves the second assertion for the aggregate gradient. Intermediate adjoints for different choices need not agree.

### Transfer

The Gaussian quantile coupling in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] gives $2^{-b+o(b)}$ coordinate errors outside probability $\nu$. On the polynomial boxes all arithmetic has polynomial magnitude and fixed-depth polynomial error amplification, including through the reverse pass with frozen masks, as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES]]. In particular all comparisons with nonzero real gaps make the correct decision. Freeze the resulting discrete choices. Its exact reverse computation on the real inputs gives the same gradient by the preceding neighborhood argument. The finite computation, including the update at the implemented rate, therefore differs from the original exact update by $2^{-b+o(b)}$ per parameter. This works even when the discrete masks at ties depend on the low bits of many different parameters.

For the padded run, the extra response in each original coordinate of a normalized call is at most $n^{O(1)}2^{-\lfloor b^{3/4}\rfloor}$ outside probability $\nu$. Polynomial propagation with the tie threshold in the statement thus picks the original canonical choices at every comparison, also in the guarded numerical run. The real padded and numerical padded runs agree to input accuracy times polynomial factors since the choices coincide. This proves the third assertion.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].

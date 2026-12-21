# STATEMENT

**Conjecture 3.** For every $A\in\mathcal A_{\rm gd}$ there is a nonnegative integer $k_A$ such that for every integer $k\ge k_A$ there exists a pair for $A$ that is [[MECHANISTIC_TO_ORDER_K|mechanistic to order k]]. The pair and its constants may depend on $A,k$. When such a threshold exists, let $k_A$ denote the least one.

# MOTIVATION

[[motivation|M4]] and [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s train-and-explain conjecture]] suggest that trained weights and an explainer that saw training should permit the full factor $N$ improvement at sufficiently high orders. The [[CLASSES|class]] allows scalar operands and width-dependent learning rates, including sharp selections. If [[THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME|Conjecture 5]] holds, [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] rules out a universal starting order of zero.

**Known cases.**
- Fixed-depth ReLU networks with independent layers and finitely many simultaneous squared-loss updates on fresh examples reach every order without advice. Use the all-free input law throughout [[FIXED_DEPTH_TRANSFER|Theorem 51]] for ordinary independent training. Its three-test statement concerns training in a common hidden sign environment.
- [[BOOLEAN_GRID_CUBATURE|Theorem 54]] handles independent signs before affine mixing and a nonlinear stage, including a repeated dense matrix. [[SCREENING_CONDITIONAL_DRAWS|Theorem 55]] handles rare contributions when conditional trials satisfy the weighted screening tests.
- Scalar-free architectures without training reach every order without advice ([[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]]).
- One dense layer behind a scalar selector, $A_{{\rm win},1}$, reaches every order without advice ([[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]]).
- Two dense layers behind the same selector, $A_{{\rm win},2}$, reach every order $k\ge2$ without advice ([[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]]), so $k_A\le2$.
- Lazily trained scalar-free networks reach every order with one step, with no maximum in the loss, or with scaled rate $O(b^{-C})$ ([[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]]).
- Without a live square matrix product, every order holds from an explicit order on ([[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Theorem 26]]).
- With live square products, [[PAIRWISE_GRID|Theorem 37]] gives all sufficiently high orders without advice if each maximum feeding such a product depends syntactically on only $O_A(1)$ fresh scalars per entry. Any fixed number of intervening polynomial layers is allowed.
- [[ONE_NONLINEAR_STAGE|Theorem 40]] allows one stage of entrywise maxima between polynomial computations, even if each preactivation depends on every fresh coordinate. Scalar maxima can occur throughout.
- In [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]], $k_A\le1$, and $k_A=0$ for $p\ge1$.

[[SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS|Theorem 9]] obtains polynomial advantage without advice throughout the class. [[ADVICE_BUYS_SAMPLES|Theorem 6]] lets an explainer send an average of about $t_T/t_I$ samples. By [[RELATIONS|Theorem 17]] this suffices at order $k$ when the ratio reaches $N^{k+1}$ up to logarithms. Here the ratio is at most $N^2$ times polylogarithmic factors, so this argument gives no order above one.

**Near result.** For all large $k$, batching reaches error $V_NN^{-\beta_k+\delta}$ at order-$k$ budgets on every $A\in\mathcal A_{\rm gd}$ ([[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER|Theorem 25]]). The exponent gap is $1/(4\beta_k)+\delta$. Choosing $\delta=1/k$ makes it tend to zero. The conjecture asks to close it up to logarithmic factors from some order on.

**Reason for the conjecture.** After finitely many steps a weight matrix has its initial value plus finitely many rank-one updates whose factors the explainer saw. Inference has fixed length. The window examples suggest two approaches when the fresh randomness has about $N^\Gamma$ effective values. Enumeration with rectangular products is promising for $\Gamma<\beta_k$, and Hermite truncation for $\Gamma>k+1$. Here $\beta_k$ is as in Theorem 25, extended to $\beta_0=1/2$.

**Possible obstruction: $A_{{\rm win},d}$ with $d\ge3$.** This is the architecture of Theorem 24 with $d-1$ further dense layers. For $d=2$, Theorem 33 attains every order $k\ge2$.
- The scalar $q=\min(1,(\operatorname{mean}z)^2)$ has size $1/N$: $Nq$ converges in law to $S\sim\chi^2_1$. With a Gaussian scalar weight $T$ it sets the windows $(q|T|-|u_iv_i|)_+$.
- About $\frac2\pi S|T|\ln N$ windows are active. So the input enters through $N^{\Gamma+o(1)}$ sign patterns, with $\Gamma=\frac{2\ln2}\pi S|T|$ random and of unbounded support.
- This heuristic leaves the interval $\Gamma\in(\beta_k,k+1)$. Conditioning on $|T|$ and integrating the $\chi^2_1$ probabilities gives approximate limiting probabilities $0.105$, $0.0045$, $0.00095$, $0.00028$ and $0.00004$ at $k=0,1,2,3,5$, respectively. Each interval has positive probability.

Failure on that window at infinitely many orders would refute the conjecture. So a program of fixed length can produce an exponent that no order bounds.

**Where the window proof breaks.** [[WINDOW_WITH_INACTIVE_FILL|Theorem 56]] reaches every order at depth three after changing the inactive zeros to $q^3$. A common initial direction of norm comparable to $\sqrt N$ confines the changes to small sets of coordinates through all three layers. The original saturated input has normalized length only $\sqrt J$. The [one-site proposal](../proposals/one-exceptional-window.md) asks how much of the common direction is needed. Using the full pattern as the conditioning record in Theorem 55 makes the remaining input deterministic, which fails its alarm test.

**Training and disclosure.** [[TRANSFER_AFTER_TRAINING|Conjecture 15]] also requires one pre-disclosure record to serve the matched and independent tests. Its advice version implies the present conjecture by adding unused designated draws.

**Scalar-free case.** One step at the critical rate makes a small scale with a common random factor and a random exponent of unbounded support, without scalar operands ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). Porting the construction to $\mathcal A^\circ_{\rm gd}$ would also need a scalar-free replacement for its scalar readout. [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] asks about the remaining lazy rates with multiple steps and maxima in the loss.

**A sufficient approximation.** [[APPROXIMATE_PRODUCTS_SUFFICE|Theorem 43]] reduces the full conjecture to one fixed batch size $B=N^b$. For a random sign matrix $D$, allow polynomial preprocessing and approximate $I_B\otimes D$ in relative squared Frobenius norm with a fixed power saving. Applying the map must cost $\widetilde O(NB)$ with the stated uniformity. The proof amplifies this one saving to arbitrarily high fixed orders. The obstruction for complementary low-rank blocks concerns just that factorization.

**Memory and work.** The [window comparison](../proposals/window-memory.md) separates charging scans of the last layer from charging the entire input. Even quadratic memory times scans would leave the full work question open.

The [adaptive block proposal](../proposals/adaptive-blocks.md) tests structured linear maps for Theorem 43. Its bounds concern restricted dependence on the random signs.

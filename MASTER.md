# Mechanistic estimation of neural networks

Can we predict how a trained network will behave under a new input distribution after only a few passes through the weights? We allow time to study the trained weights before the distribution is disclosed. The central question is whether that preparation still helps when training changes the hidden features themselves.

At order $k$ the accuracy target is that of about $N^{k+1}$ samples. [Theorem 51](MASTER/theorems/FIXED_DEPTH_TRANSFER.md) achieves every order after fixed-depth ReLU training with unit steps under a combined work budget. It gives a short decoder at order zero and, at depth one, order one. The [feature-learning problem](MASTER/definitions/FEATURE_LEARNING.md) changes the training scale and asks for short decoding at every order.

[Notation](#notation) · [Definitions](#definitions) · [Transfer](#transfer-under-distribution-shift) · [Theorems](#theorems) · [Proposed extensions](#proposed-extensions) · [Conjectures and questions](#conjectures-and-questions)

## Notation

| Symbol | Meaning |
|---|---|
| $N$, $m$ | Scale (width for a network) and budget in units of one inference |
| $W$, $X$ | Model bits visible at inference and fresh input bits |
| $f(W,X)$ | Output in $[0,2)$ |
| $\mu_N(W)$ | Conditional mean $\mathbb E[f(W,X)\mid W]$ |
| $V_N$ | Noise $\mathbb E\operatorname{Var}(f(W,X)\mid W)$ |
| $t_T$, $t_I$ | Training and inference edge counts |
| $\pi$, $H$ | Training advice and the shared record $H=(W,\pi)$ |
| $Y_m$, $a_{N,m}$ | Estimate and mean squared error $\mathbb E[(Y_m-\mu_N(W))^2]$ |

Averages include initialization, data and private coins. Constants are uniform in $N,m$. They can depend on the architecture and on a fixed order $k$. The tilde in $\widetilde O$ suppresses fixed powers of $1+\log N$. A power $N^\delta$ for arbitrarily small fixed $\delta>0$ is displayed explicitly. See [notation and motivation](MASTER/motivation.md).

## Definitions

### Computation and access

A [circuit](MASTER/definitions/CIRCUIT.md) is an ordered DAG over a fixed finite [gate language](MASTER/definitions/LANGUAGE.md) containing NAND. Its cost is its number of edges. Output bits $o_j$ encode $\sum_j o_j2^{1-j}$. A [process](MASTER/definitions/PROCESS.md) supplies independent fair input bits. In a [staged process](MASTER/definitions/STAGED_PROCESS.md), the training nodes are closed under parents and exclude outputs. Exactly the training nodes with inference children form $W$. Charge an edge to its head.

An [architecture](MASTER/definitions/ARCHITECTURE.md) prints a staged process for each $N$. It is [admissible](MASTER/definitions/ADMISSIBLE.md) when $V_N>0$ at every width and both $N$ and printing time are $O(t_T+t_I)$.

* An optional [explainer](MASTER/definitions/EXPLAINER.md) prints in $O(1+t_T)$ time a circuit of cost $O(t_T)$ sending $O(t_I)$ advice bits from training. Its output is fixed across budgets.
* An [estimator](MASTER/definitions/ESTIMATOR.md) sees $N,m$, the inference description and the advice length. It prints a circuit on $W,\pi$ and private coins. Printing and evaluation each cost $O(mt_I)$. Empty advice is allowed.
* An [analyser](MASTER/definitions/ANALYSER_AND_UNIVERSAL_PAIR.md) computes a pair from an architecture description. A universal pair must handle every staged process directly, with one cost constant and no scale argument.

### Accuracy

Independent samples have risk $V_N/m$. The ratio of this risk to $a_{N,m}$ is the advantage $G_{N,m}$. Polynomial advantage on a budget range means $G_{N,m}\ge c\min(N,m)^\gamma/(1+\log N)^K$ there for some $c,\gamma>0$ and fixed $K$. [Order $k$](MASTER/definitions/MECHANISTIC_TO_ORDER_K.md) requires a pair and a constant $K$ such that

$$
a_{N,m}\le K(1+\log N)^K V_N N^{-k-1}
\quad\text{whenever}\quad m\ge K(1+\log N)^K N^k .
$$

A different pair may be chosen for each order. For an [error sum](MASTER/definitions/ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE.md), one pair must work across budgets. A bounded sum means $\sup_N\sum_{m\ge1}a_{N,m}<\infty$. A sublogarithmic sum means $\sum_{m\le M}a_{N,m}\le K(1+\log M)^\beta$ for some $0\le\beta<1$ uniformly in $M,N$. A relative bound multiplies the right side by $V_N$.

### Transfer under distribution shift

In [transfer](MASTER/definitions/TRANSFER_UNDER_DISTRIBUTION_SHIFT.md) a hidden description $Y$ specifies an input law $Q_Y$ with $\mathbb E_Y Q_Y=P_N$, the reference law. For example, independently fix each Gaussian input sign with probability $p$ at a fair value. Keep the magnitudes fresh.

Train in $Y_0$. Before learning the test or disclosure, compile the trained inference ports into an $s$-bit record $M$. Reference draws are allowed. The record may include all the weights. The decoder gets only $M$, the test tag, the disclosure and private coins. For compilation cost $c$ and decoding cost $d$, including printing, require
$$
               c+s+d=O(mt_I),\qquad d=\widetilde O(t_I).
$$
The second bound allows a constant number of forward passes up to logarithmic factors **per query at every order**. Total-budget transfer retains only the combined bound. Initialization results serve as controls.

The same record must achieve $a_e=\widetilde O(V_e/N^{k+1})$ separately on each test, where $V_e$ averages the variance of a fresh output conditional on the trained weights and disclosure. The original tests are **reference**, **matched** to $Y_0$ and **independent** of training. The fourth test, **hidden overlap**, secretly chooses whether to redraw every symbol or copy each training symbol with probability $1/2$ and redraw the rest. Only the resulting mask and signs are disclosed. The two branches look identical from the description alone.

### Feature learning

In the [new class](MASTER/definitions/FEATURE_LEARNING.md), use a ReLU network with score $a^\top h_d/N$ and a fixed positive number of simultaneous squared-loss updates at rate $cN$. One hidden sign environment supplies every training example. The loss reads the scalar score, so the update scale follows directly from differentiation. The [proposed regularity calculation](MASTER/proposals/feature-learning-noise.md) examines when the output clamp leaves noise of order $1/N$. At depth one after one step, $c=1$ is regular while $c>4\pi$ saturates even the reference test.

| Research brief | Open target |
|---|---|
| [R1 · Estimation after feature learning](agents/briefs/R1.md) | Achieve order zero on all four tests and order one at depth one with a short decoder. |
| [R2 · Compiling order one](agents/briefs/R2.md) | Can $N$ passes of preparation buy a short decoder at depth two? Start with the initialization control, then train. |
| [R3 · What training adds](agents/briefs/R3.md) | Quantify the losses from withholding disclosure and from retaining no information about the training environment. |

### Network classes

Use the [loop program](MASTER/definitions/LOOP_PROGRAM.md) with $b=\lceil\log_2(N+1)\rceil^2$ bits after the binary point, quantized Gaussian draws, schoolbook arithmetic and a final clamp. A [wide network](MASTER/definitions/WIDE_ARCHITECTURE.md) has Gaussian initialization and a fixed inference program using entrywise sums, products and maxima, vector means, and matrix products with $\bar M=M/\sqrt N$ or its transpose. A [gradient architecture](MASTER/definitions/GRADIENT_ARCHITECTURE.md) first takes a fixed number of steps $w\gets w-\eta\nabla_w\ell(w,d)$ with fresh data. At a maximum, ties select the second operand in reverse mode.

[Regularity](MASTER/definitions/REGULAR.md) requires admissibility, uniformly bounded second moments of the specified intermediate values and $V_N\ge(N+1)^{-K_A}$. A circle denotes **scalar-free** programs. Neither inference nor the loss reads a scalar variable. Fixed rational coefficients and a terminal scalar readout are allowed. For scalar-free losses write $c_N=\eta N^{-\sigma}$ with $\sigma=1$ for a loss written by a vector mean and $\sigma=1/2$ otherwise. Lazy training means $c_N\to0$ or zero steps. The [classes](MASTER/definitions/CLASSES.md) satisfy

$$
\mathcal A^\circ_{\rm wide}\subseteq\mathcal A^\circ_{\rm lazy}
\subseteq\mathcal A^\circ_{\rm gd}\subseteq\mathcal A_{\rm gd}
\subseteq\mathcal A_{\rm univ}.
$$

## Theorems

### Estimation from the weights

| Architecture | Guarantee | Proof |
|---|---|---|
| Scalar-free, untrained | All orders without advice. Orders 1 and 2 each cost $\widetilde O(N^{1/4+\delta})$ passes for every fixed $\delta>0$. | [22](MASTER/theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md), [23](MASTER/theorems/SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NOISE_OF_THE_NATURAL_SCALE.md) |
| ReLU at fixed depth | Explicit estimates at orders 0 and 1. Linear combinations of $R$ passes independent of training have error at least $c/R$ for polynomial $R$. | [10](MASTER/theorems/RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1.md), [31](MASTER/theorems/SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS.md) |
| Scalar-free, lazy | All orders for one step, a loss without maxima, or sufficiently fast logarithmic decay of $c_N$. | [30](MASTER/theorems/BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS.md), [32](MASTER/theorems/LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md) |
| Window selector with one or two dense layers | One layer reaches all orders. Two reach $k\ge2$ and error $\widetilde O(V_N N^{-1.90})$ at the order-one budget. | [24](MASTER/theorems/ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES.md), [33](MASTER/theorems/TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO.md) |
| Fixed-step gradient networks | Polynomial advantage on polynomial budget ranges. At large order the exponent gap to the target tends to zero. | [8](MASTER/theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md), [9](MASTER/theorems/SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS.md), [25](MASTER/theorems/BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER.md) |
| No live square product, locally dependent maxima, or one nonlinear stage | All sufficiently high orders under the respective hypotheses. | [26](MASTER/theorems/WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON.md), [37](MASTER/theorems/PAIRWISE_GRID.md), [40](MASTER/theorems/ONE_NONLINEAR_STAGE.md) |
| Fresh signs followed by affine mixing, local maxima and polynomial continuation | Every sufficiently high order without advice. Includes a repeated matrix on opposite sides of a clip. | [54](MASTER/theorems/BOOLEAN_GRID_CUBATURE.md) |
| Rare outputs with a cheap conditional test | Screening and resampling reach every sufficiently high order under two weighted rarity bounds and a moment bound. | [55](MASTER/theorems/SCREENING_CONDITIONAL_DRAWS.md) |
| Three-layer window with inactive entries set to $q^3$ | Every order without advice. The original zero-fill case stays open. | [56](MASTER/theorems/WINDOW_WITH_INACTIVE_FILL.md) |

**Why Theorem 22 saves work.** Expose the model-determined matrix responses. Expand the remaining dependence in Gaussian Wick products. A diagram with $e$ matrix entries, $v$ free labels and $p$ extra factors of $N^{-1/2}$ has squared norm $\widetilde O(N^{-(e-v+p)})$. Cancellation removes the leading $p=0$ terms. Keeping $e-v+p\le k$ leaves ordinary connected components of cycle rank at most $k$ after Wick inversion.

When a degree-two vertex is removed, its two incident tables combine by a matrix product. After eliminating all vertices of degree at most two, fixing the label of a leaf of a spanning tree preserves connectivity and lowers cycle rank by at least two. At most $\lfloor(k-1)/2\rfloor$ labels are fixed along any branch. Using square products at exponent $9/4+\delta$ and dividing by the dense pass cost gives the improved pass exponent in [22(c)](MASTER/theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md),

$$
\left\lfloor\frac{k-1}{2}\right\rfloor+\frac14+\delta,\qquad k\ge1 .
$$

**Why training changes the problem.** In an untrained scalar-free program a computed vector either vanishes with high probability or has a positive fraction of order-one entries [by Theorem 11](MASTER/theorems/SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS.md). One critical step can produce small vectors with a common random scale [in Theorem 29](MASTER/theorems/ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR.md). A tuned step gives [sharp selection](MASTER/theorems/ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION.md), whose order-zero accuracy would imply a near-quadratic algorithm for a [Gaussian trace](MASTER/theorems/ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS.md).

**Repeated matrices in training.** [Theorem 57](MASTER/theorems/FRESH_TRAINING_REDUCTION.md) eliminates redundant forward and reverse queries while preserving the summed loss. For the specified fresh inputs and local losses, the retained directions have well-conditioned empirical Gram matrices with high probability. This addresses one step in the real analysis of training with maxima. Conjecture 10 also requires a finite estimator at the stated cost.

### Error across budgets

[Theorems 1](MASTER/theorems/THE_LANGUAGE_DOES_NOT_MATTER.md), [2](MASTER/theorems/SIZES.md), [3](MASTER/theorems/ONE_OUTPUT_BIT.md) and [4](MASTER/theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md) control the language, circuit sizes, one-bit reduction and rounding. [Sampling until enumeration](MASTER/theorems/SAMPLING_THEN_ENUMERATION.md) gives error at most $2V_N/m$ and becomes exact once the budget covers every fresh tape. [Training advice](MASTER/theorems/ADVICE_BUYS_SAMPLES.md) can pay for about $t_T/t_I$ samples. [Black-box estimation](MASTER/theorems/BLACK-BOX_ESTIMATORS_DO_NOT_BEAT_SAMPLING.md) and the [query model](MASTER/theorems/A_LOGARITHMIC_LOWER_BOUND_IN_THE_QUERY_MODEL.md) both admit logarithmic lower bounds under their respective access restrictions.

**[Theorem 41 · Replication across budgets](MASTER/theorems/REPLICATION_ACROSS_BUDGETS.md).** Compare a child estimate at $2m$ or $2m+1$ to the average $P_m$ of two independent parent calls conditional on $H$. Put

$$
d_m=\sum_{r=0}^1\mathbb E\min\{1,(1+\lfloor\log_2m\rfloor)^2(Y_{2m+r}-P_m)^2\}.
$$

For an eventually exact family, a bounded or sublogarithmic sum of the $d_m$ gives the same rate for its error sum. Given an affordable coupling, a one-bit test measures $d_m$ up to constants without knowing the mean. A constant wrong answer shows why the terminal condition matters.

For conditionally unbiased estimators the converse holds **after changing the family**, with the same advice. Replication reduces variance and preserves conditional bias. For biased families the conversion requires the squared conditional bias in the sum to carry an extra weight $m^\delta$ for some $\delta>0$. For inputs-only training, [Theorem 35](MASTER/theorems/POLYNOMIAL_ERROR_FOR_INPUTS_ONLY_TRAINING.md) supplies enough decay to handle that charge.

### Arithmetic and computation

**[Theorem 42 · Gaussian replicas](MASTER/theorems/GAUSSIAN_REPLICA_OBSTRUCTION.md).** Replacing a fresh sign by a product of $p$ independent signs sends its bias $z$ to $z^p$. These maps commute. Sharing a sign changes the calculation because its square is one. In the Gaussian version, matching two noise correlations and the variance of the mean square to $O(1/M)$ for $M$ target entries requires $\Omega(M)$ independent Gaussian coordinates. The noise degree and the number of free width indices play different roles. The comparison gives no general way to accelerate Wick contraction by taking prime powers.

**[Theorem 43 · A sufficient condition for Conjecture 3](MASTER/theorems/APPROXIMATE_PRODUCTS_SUFFICE.md).** Fix a batch size $B=N^b$. Suppose polynomial preprocessing of a random sign matrix $D$ yields a linear map approximating $I_B\otimes D$ with a fixed power saving in relative squared Frobenius error and $\widetilde O(NB)$ application cost, under the stated probability and bit bounds. Then all sufficiently high orders follow without advice. The hypothesis is open. A lower bound for dense transfers between complementary blocks rules out one approach to constructing the map.

### What a record preserves

**[Theorem 44](MASTER/theorems/INFORMATION_IN_A_TRANSFER_RECORD.md).** For an independent test, integrating $g_M(x)=\mathbb E[F_W(x)\mid M]$ against the disclosed law gives the best possible prediction from $M$ with unlimited computation. For independent sign reveals with probability $p$, the minimum error is
$$
 I_e(M)=\sum_S p^{|S|}\mathbb E\operatorname{Var}(c_S(W)\mid M),
$$
where $c_S$ are the Walsh coefficients after averaging out all other input bits. Revealing each sign with probability $1/4$ and reporting every sign with independent $25\%$ error give exactly the same minimum error and the same noise for every record. For initialized ReLU networks the two tests also have equal work exponents through order one.

**[Theorem 51](MASTER/theorems/FIXED_DEPTH_TRANSFER.md) · Training every layer.** Fix depth and step count. With a $1/\sqrt N$ readout and simultaneous unit steps on fresh examples from one sign environment, a weights-only record gives total-budget transfer on the original three tests at every order. The post-disclosure calculation fits the short budget at order zero and also at order one for depth one. [Theorem 46](MASTER/theorems/TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE.md) gives the one-step, one-layer result.

**[Theorem 45](MASTER/theorems/ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE.md) · Initialization control.** For scalar-free wide networks one record supports any fixed finite list of independent dyadic sign channels with residual uncertainty. The proof extends the Wick expansion of [Theorem 22](MASTER/theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md). It gives a short decoder at order zero and total-budget bounds at all orders. At positive orders the post-disclosure upper bound in passes is $\widetilde O(N^{\lfloor(k-1)/2\rfloor+1/4+\delta})$ for any fixed $\delta>0$, or $\widetilde O(N^{\lceil k/2\rceil})$.

**[Theorem 52](MASTER/theorems/STORAGE_AFTER_MULTIPLE_UPDATES.md) · Storage.** Extending [Theorem 47](MASTER/theorems/QUADRATIC_STORAGE_AFTER_TRAINING.md), the optimal length at small matched root mean squared error $\epsilon$ with unrestricted computation is
$$
 \Theta\!\left(N^2\min\{\lceil\log_2(N+1)\rceil^2,\log_2(1/\epsilon)\}\right).
$$
The lower bound grants both parties the training examples. At fixed order the efficient record uses the optimal $\Theta(N^2\log N)$ bits.

**[Theorem 53](MASTER/theorems/DISCLOSURE_AFTER_TRAINING.md) · Value of disclosure.** With $n\ge1$ fixed examples and $q_n=p/(p+(1-p)2^{1-n})$, withholding the matched disclosure costs limiting mean squared error $\Theta_d((2p/\pi)(1-q_n))$ even given initialization and all training tapes. With three examples the two channels of Question 14 have identical observed training laws. With that extra information, withholding the noisy report costs strictly more than withholding the erasure mask and visible signs.

**[Theorem 48](MASTER/theorems/ORDER_ONE_CHANNEL_CONVERSION.md) and [Theorem 49](MASTER/theorems/FOURTH_MOMENT_OBSTRUCTION.md) · Initialization controls.** For ReLU networks of fixed depth the two tests in Theorem 44 have equal total-work exponents through order one. The conversion runs the source compilers after disclosure. It gives a short decoder at order zero and at order one for depth one. At higher orders a fourth-moment obstruction rules out a class of linear combinations of coupled calls. [Question 14](MASTER/CONJECTURES/DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK.md) remains open for unrestricted computation at those orders.

**[Theorem 50](MASTER/theorems/EXTRA_EXAMPLES_AND_STORAGE.md) · Extra examples.** Give both parties $r$ inputs from the training environment, with only the first fixed $h$ available to the optimizer. For the simultaneous step or bounded readout training at fixed depth, the lower bounds for records of at most $c_1 N$ and $c_2 N^2$ bits decay respectively as $2^{h-r}$ and $2^{2(h-r)}$. The proof gives corresponding upper bounds with unrestricted computation.

### General circuits and the trace problem

* [14](MASTER/theorems/NO_POLYNOMIAL_ADVANTAGE_ON_ALL_CIRCUITS.md) gives a complexity consequence of universal polynomial advantage. [15](MASTER/theorems/WITHOUT_ADVICE_AN_EXPLICIT_ARCHITECTURE_IS_AS_HARD_AS_ANY_CIRCUIT.md) and [16](MASTER/theorems/ADVICE_DEFEATS_THE_DIAGONAL_ARCHITECTURE.md) show how advice changes the diagonal example. [17](MASTER/theorems/RELATIONS.md) records implications among the error criteria.
* [18](MASTER/theorems/CORRELATION_BOUNDS_AT_SEPARATE_SCALES_ADD_UP_TO_A_CONSTANT.md) limits what separate correlation bounds can prove. [19](MASTER/theorems/TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6.md) studies removal of training. [20](MASTER/theorems/A_SUBLOGARITHMIC_ERROR_SUM_IS_A_NEXT-DIGIT_PROBLEM.md) recasts one-bit estimation as prediction of the next digit. [38](MASTER/theorems/LOW_BINARY_DEGREE.md) gives bounded sums at bounded binary degree.
* [34](MASTER/theorems/UNIVERSAL_ARCHITECTURE.md) reduces the general advice question to one architecture. [35](MASTER/theorems/POLYNOMIAL_ERROR_FOR_INPUTS_ONLY_TRAINING.md) shows that, across all inputs-only architectures, sublogarithmic sums, bounded sums and a common polynomial improvement over sampling are equivalent.
* [27](MASTER/theorems/A_WEAK_GAUSSIAN_TRACE_ESTIMATE_AMPLIFIES.md) amplifies weak trace estimates. [28](MASTER/theorems/FULL_MATRIX-MULTIPLICATION_RANK_DOES_NOT_GIVE_CORRELATION.md) separates rank from correlation. [39](MASTER/theorems/SPARSE_PARITY_THRESHOLD.md) treats thresholds on sparse parity sums. By [36](MASTER/theorems/THIN_TRACE.md), Conjecture 5 would give a negative answer to Question 8 even for inputs-only training, implying Conjectures 6 and 7.

## Proposed extensions

The following arguments are under review. The numbered results above do not rely on them.

**Three-layer window and matrix products.** The [one-site construction](MASTER/proposals/one-exceptional-window.md) keeps zeros outside the active set and enlarges one amplitude with high probability. Its cost estimate still requires a positive power of enlargement. The [adaptive block bound](MASTER/proposals/adaptive-blocks.md) examines a restricted family of linear maps for Theorem 43. Neither argument settles the original window.

**Training with maxima.** The [proposed proof of Conjecture 10](MASTER/proposals/lazy-training.md) covers multiple steps even when $c_N$ tends to zero arbitrarily slowly. The key is a [joint Gram estimate](MASTER/proposals/training-fields.md#lazy-transversality). In the range $|c_N|>(1+\log N)^{-C}$, a lower bound by a fixed power of $|c_N|$ keeps inverse costs polylogarithmic. Faster decay is already covered by Theorem 32.

**Theorem 22 after training.** The [stronger proposal](MASTER/proposals/trained-estimator.md) allows $|c_N|\le c_*$ eventually for a sufficiently small program-dependent $c_*>0$. It assumes regularity and allows maxima in both programs, shared matrices and transposes. The first argument uses separate matrix and vector ports before pruning. The [sparse erasure argument](MASTER/proposals/trained-estimator.md#erased-entries) aims to remove that convention by handling missing diagonal entries.

The claim is the same error $\widetilde O(V_N N^{-k-1})$ with no advice and a deterministic value above threshold. Order zero costs polylogarithmic passes. At positive orders the proposal recovers both pass bounds of Theorem 22, including $\widetilde O(N^{\lfloor(k-1)/2\rfloor+1/4+\delta})$ with fast products.

Conditioning on training and observable queries yields a normalized matrix $K+N^{-1/2}Q_LGQ_R$, with a bounded-rank mean, projections and an independent Gaussian table. The difficulty is to evaluate the expansion from the actual weights without being told this decomposition. The proposed proof uses [observable adjoints](MASTER/proposals/adjoints.md), [interpolation](MASTER/proposals/conditioned-matrices.md) and [contraction with a hidden mean](MASTER/proposals/contractions.md). See [work exponents and post-training erasures](MASTER/proposals/refinements.md) for the remaining quantitative claims.

**One pair for every budget.** For the specified wide inference syntax with locally indexed schoolbook templates, the [proposed analyser](MASTER/proposals/error-sums.md#analyser-for-wide-inference) would give each regular gradient architecture one pair satisfying, for every $\epsilon>0$,

$$
\sum_{m\ge1}a_{N,m}\le C_{A,\epsilon}V_N(1+\log N)^{-1+\epsilon}.
$$

The construction uses [coupled draws](MASTER/proposals/access.md) and [integration at large budgets](MASTER/proposals/large-budgets.md). It assumes access to the inference syntax. The [window memory estimates](MASTER/proposals/window-memory.md) address a separate resource and depend on which input bits are charged.

## Conjectures and questions

| Item | Remaining issue |
|---|---|
| [Conjecture 3](MASTER/CONJECTURES/TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON.md) | Does every regular fixed-step gradient architecture reach all sufficiently high orders? |
| [Question 4](MASTER/CONJECTURES/IS_ONE_MATRIX_PRODUCT_ENOUGH.md) | Does every regular fixed-step gradient architecture reach every order $k\ge1$? |
| [Conjecture 5](MASTER/CONJECTURES/THE_GAUSSIAN_TRACE_NEEDS_MORE_THAN_NEAR-QUADRATIC_TIME.md) | For $N^\beta\le q\le N$ with fixed $\beta>1/2$, must the limit inferior of mean squared error be at least one at near-quadratic cost for the [normalized Gaussian trace](MASTER/definitions/GAUSSIAN_TRACE_PROBLEM.md)? |
| [Conjecture 6](MASTER/CONJECTURES/THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING.md) | Does some admissible architecture defeat every pair with bounded error sum? |
| [Conjecture 7](MASTER/CONJECTURES/NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING.md) | Must every universal pair fail the sublogarithmic criterion? |
| [Question 8](MASTER/CONJECTURES/IS_ADVICE_ENOUGH.md) | Does each admissible architecture have its own pair with a sublogarithmic error sum? |
| [Conjecture 10](MASTER/CONJECTURES/LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER.md) | Do all scalar-free lazy networks with maxima in the loss reach every order? A proposed proof is recorded above. |
| [Question 14](MASTER/CONJECTURES/DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK.md) | At orders $k\ge2$, do independent reveals and noisy signs with the same optimal error require the same work exponent? |
| [Conjecture 15](MASTER/CONJECTURES/TRANSFER_AFTER_TRAINING.md) | Under the total budget after fixed-step training, can one record reach every sufficiently high order on the three original tests, with training advice or from weights alone? |

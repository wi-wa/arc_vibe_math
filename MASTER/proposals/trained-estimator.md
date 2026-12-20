# Estimation from trained weights

[Master](../../MASTER.md) · **Proposed proof**

Start here for the proposed extension of Theorem 22. The first argument assumes separate operand slots. The second removes that assumption by treating a missing diagonal. The conditioning history is unavailable to the estimator.

1. [Advice-free mechanistic estimation from the trained model](#advice-free-critical-interval)
2. [Estimation with sparse erasure of trained entries](#erased-entries)

Section and equation numbers are local to each argument.

<a id="advice-free-critical-interval"></a>

## Advice-free mechanistic estimation from the trained model

### Theorem

Fix scalar-free loss and inference templates as in [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) and any fixed number of training steps. There is a $c_*>0$, depending on the templates and the number of steps, with the following property. Suppose the architecture is [regular](../definitions/REGULAR.md) and, eventually, the implemented effective learning rate satisfies
$$
               |c|=|\eta|N^{-\sigma}\le c_* .                       \tag{1}
$$
At zero steps omit (1). Here $\sigma=1$ for a loss given by a vector mean and $1/2$ otherwise. Use the schoolbook square matrix-vector product of [loop program](../definitions/LOOP_PROGRAM.md) with the two separate operand ports as specified below. Every resulting architecture admits **advice-free** estimation with
$$
             a_{N,m}\le K(1+\log N)^K\, V_N N^{-k-1}               \tag{2}
$$
for each integer $k\ge0$ and
$$
      m\ge K(1+\log N)^K
          \begin{cases}
             1 & k=0,\\
             N^{\theta_k-2+\delta} & k\ge1,
          \end{cases}                                               \tag{3}
$$
where $\delta>0$ is arbitrary and $\theta_k$ is given by (2) of [pathwidth after concentrated observations](graph-bounds.md#pathwidth-after-concentrated-observations). One may always take
$$
      \theta_k=\tfrac94+\left\lfloor\tfrac{k-1}{2}\right\rfloor ,
$$
or use the smaller value there, bounded by $.36022\,k+o(k)$ as $k\to\infty$. In particular the budget $K(1+\log N)^K N^{\lceil k/2\rceil}$ works using ordinary cubic multiplication alone. The output of the estimator above the threshold can be deterministic. The constants may depend on $k,\delta$ and the architecture. The interval endpoint in (1) does not depend on $k,\delta$ or a lower bound exponent for $V_N$.

This includes every $\mathcal A^\circ_{\rm lazy}$ in [classes](../definitions/CLASSES.md) under that convention, with maxima in **both** loss and inference, shared matrix names and transposes. It is a strengthening of [all rate half budget](prediction.md#all-rate-half-budget) and the resolution of [lazily trained networks with a maximum in the loss are mechanistic at every order](../CONJECTURES/LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER.md) in [slow lazy estimation](lazy-training.md#slow-lazy-estimation). Those results already give the corresponding claims with a training-draw explainer independently of the extra visibility condition. No regularity of the sequence of rates, convergence of a trained Gram inverse or lower bound of natural-scale type on the noise is imposed. The local interval matters, as illustrated by [one step at the critical rate makes a small vector](../theorems/ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR.md).

**Operand convention.** At each use a schoolbook square product is a template correct on all valid assignments to the separate matrix and vector input words, wired into the program before path pruning, as in [recovering trained site digits](observable-inputs.md#recovering-trained-site-digits). Only whole matrix products are cut in that proof. No independence of repeated arguments in a scalar gate is needed. This condition can be omitted if every essential model square has a formal witness of clipped sensitivity to some diagonal entry, by §4 of [observable site recoding](observable-inputs.md#observable-site-recoding). It can also be omitted if one has the direct digit visibility proved there and in [recovering trained site digits](observable-inputs.md#recovering-trained-site-digits), for example on unpruned complete words. We distinguish here the case of a formally diagonal-irrelevant name with deliberately withheld diagonal digits.

### 1. Observable inputs and real experiment

Write $n=N,\ \epsilon=n^{-1/2},\ b=\lceil\log_2(n+1)\rceil^2,\ L=1+\log n$. Use $\nu$ for errors smaller than every fixed inverse power and $\widetilde O$ for fixed powers of $L$ in bounds. A formal assignment is any real assignment of the indicated full model and fresh inputs before the clipped scalar-free inference at any width. Call a name essential if the clipped output ever changes upon varying that name. This is a predicate on a fixed finite list, independent of the width used by an estimator. Set all formally inessential model names to zero in **real** inference. Each such replacement preserves its clipped output pointwise, so they may be made successively. We fix the predicates in the program. No real witness needs to be stored.

If the terminal instruction is a fresh scalar draw, the previous training and vector calculations have no path to it and are pruned. Such a program is inadmissible by the size requirement. A constant terminal scalar violates positive noise. The remaining cases are a mean and a final row product. In a scalar-free test a row can be used only in a terminal reduction among the live instructions. A live reduction gives $t_I=\Omega(n)$ by [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). Its formal inference template also allows locating the model-node numbers in $\widetilde O(t_I)$ without access to the training run.

Take the exact real Gaussian initialization and training draws. At positive step count use the coupling of §§1–4 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) with [interval of critical rates](lazy-training.md#interval-of-critical-rates) and the fast branch of [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md). The power-rate version used in conditional estimates is §1 of [half budget for slow rates](rate-split.md#half-budget-for-slow-rates). The ideal real training and the grid trajectory agree to $\nu$ with failure $\nu$, including the decisions at formal ties with the prescribed gradient convention. This concerns the training proof on the true joint law. The estimator does not restore any of these seeds or decisions. At zero steps the ordinary quantile coupling suffices.

Read signs and magnitude positions of weights between $2^{-b/2}$ and $n^{1/4}$ of each essential model square and row and the nonharmless positions there of each essential model vector. These positions are present at every site eventually by [recovering trained site digits](observable-inputs.md#recovering-trained-site-digits). In particular any essential model square gives $t_I=\Omega(n^2 b)$, since each of these surviving bits has an inference edge. A harmless sign or digit is one whose toggle never affects the real clipped output at any formal assignment. There are only finitely many harmless positions in essential vectors. Use the periodic replacement in that theorem at **all** of them, irrespective of survival. This still preserves the real clipped value for every formal assignment. At a boundary take the continuous extension of the two toggle identities, with the terminating binary expansion at dyadic inputs. On exact real inputs the substitution has full joint support at initialization when averaging pattern classes since any tuple away from the boundary hyperplanes can be left unchanged by a fixed positive fraction of these classes.

The input transfer and all required empirical comparisons for this recoding are proved in [observable site recoding](observable-inputs.md#observable-site-recoding). In brief, each relevant crossing of a digit threshold under grid perturbation would require a final real word within $\nu$ of a grid hyperplane of a fixed digit or zero. The polynomial slicing argument for the frozen training trajectory with invertible derivative at zero gives a gap larger than the coupling error simultaneously at all these sites, except on probability $\nu$. At initialization the original Gaussian density gives that assertion directly. Missing lower digits cost $O(2^{-b/2})$. No digits above the band are set on the polylogarithmic maximum event. The local words to be used are consequently available to every fixed inverse-polynomial accuracy on this coupling. The periodic substitution in the analytical calculation is made before conditioning on the local inputs. In particular it does not introduce a private discontinuity. The fast comparison after substitution can lose a factor of two in the exponent but still has a fixed power gain, and the slower comparison allows the same weighted first-variation estimates on the additional hyperplanes. These are the two different uses of the digit calculation.

Use independent coupling of the fresh inference inputs by the midpoint-quantile estimate and uniform polynomial-box comparison of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). If $Y$ is the real clipped output on the recoded data, and $\mathcal M$ contains all model-side variables on this coupling including any auxiliary Gaussian extensions, with the fresh seed independent, this gives
$$
    \|\mu_N(W_{\rm grid})-\mathbb E(Y\mid\mathcal M)\|_2=\nu,
       \qquad \mathbb E\operatorname{Var}(Y\mid\mathcal M)=V_N+O(\nu).
                                                                    \tag{4}
$$
Here one may include the original grid model in $\mathcal M$. The original conditional mean given $\mathcal M$ is the grid mean by independence of the fresh bits. Apply conditional Jensen to the pointwise output coupling for the first assertion and the independent two-fresh-copy identity for the second. No claim of independence between the grid input errors and the ideal residual tables is necessary.

### 2. Public and private calculations

Only fixed numerical operations on the trained data are used. Put $W$ for the real list of essential **normalized** model matrices and $r$ for a list of formal unscaled matrices. We first suppose that this list is nonempty.

Use the formal forward dependence elimination and common-private change of basis in the corollary of [appending public queries](lazy-training.md#appending-public-queries). At model names use the trained constant-direction products directly. Move pure common calls to the front as there. Real zero instructions from inessential variables can be removed with their uses reassembled at zero. In the remaining inference take the full private empirical reference of §2 of [half budget for slow rates](rate-split.md#half-budget-for-slow-rates). At a model input $f_j$, compute the sitewise private expectation $\mu_j=P f_j$ and use the observed product $W_{o_j}\mu_j$. Subtract $\mu_j$ and project out the earlier private inputs on that side for that name using
$$
                     (f,g)=\frac1n\sum_i P_i(f_i g_i).
$$
Normalize to give $h_j$. A fresh matrix instead uses the private projection and normalization on the entire input. Denote normalized responses by $R_j=r_j+y_j$ with $r_j$ the earlier opposite prediction (2) of [conditioned half budget](local-integrals.md#conditioned-half-budget) and $y_j$ independent standard normal at the site reference. Reassemble raw answers by these same linear coefficients. Every retained input has a positive reference pivot with fixed slack as detailed below. At a formal matrix list use $\epsilon r_{o_j} h_j$ for the true private model response, keeping **all observed common and mean responses** fixed at their values at $W$. At fresh names use their actual products. This convention reconstructs true inference for $r=W/\epsilon$.

For the output summand $o$ including the row entry at a row product, start with $g=o-Po$. Make the full backward recursion (4)–(5) of [half budget for slow rates](rate-split.md#half-budget-for-slow-rates), on these empirical private fields in decreasing chronological order. At a model step this observes
$$
                       p_j=P(g y_j),\qquad t_j=W_{\bar o_j}p_j ,
$$
before adding the private transpose, earlier reply and variance corrections there and $h_j t_j-R_j p_j$. At fresh queries omit this observed part. Put $\lambda^2=(g,g)$ at the end and use as the **formal** summand
$$
             o'=o+\sum_{j\ {\rm model}}(h_j t_j-R_j p_j).          \tag{5}
$$
The coefficients $p_j,t_j$ are also fixed at their observed values. At $r=W/\epsilon$ the change sums to zero on every true evaluation by transposition. At the independent reference $P_i h_{j,i}=P_i R_{j,i}=0$ for each model call, so $Po'=Po$. The adjoint coefficient $P(g y_j)$ at the elimination of each model step in the calculation starting from $(o')^\circ$ is now identically zero for **any** completion. To verify this, the current subtraction cancels the coefficient exactly. Its pairings with $y_j H_o$ and $y_j R_s'$ vanish by centering of those model fields, and its variance pairing vanishes by Gaussian oddness. Terms from earlier steps have no current innovation. Induction gives precisely the preceding terminal $g$ for every completion. This is the observable cancellation of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) §1.

Take $\rho=\epsilon$ for a mean and $\rho=1$ for a row. With $s_0=\rho\epsilon\sum_i P_i o_i$, $X(g)=\epsilon\sum_i(g_i-P_i g_i)$, set
$$
        \psi(z)=\frac{\operatorname{cl}(s_0+\rho z)-\operatorname{cl}(s_0)}
                       {\rho},\quad
        T=X(o'),\quad f(r)=\mathbb E_{\rm fresh}\psi(T).
$$
Here $\operatorname{cl}$ clips to $[0,2]$. In particular $\mathbb E(Y\mid\mathcal M)=\operatorname{cl}(s_0)+\rho f(W/\epsilon)$.

**Margins.** All unnormalized observations and the local parameters have polylogarithmic maxima, and the private pivots and $\lambda$ are bounded below by positive constants with failure $\nu$ on a fixed sufficiently small interval. This follows from [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) §§1–3 and [observable site recoding](observable-inputs.md#observable-site-recoding) for the current calculation. For clarity, the initialization argument uses the full support of the recoded site law and retained public and raw private innovations after triangular reassembly. A zero private pivot would give a pointwise formal dependence modulo common calls at a model name, or an ordinary dependence at a fresh name. Those have already been removed. A zero readout variance would by the triangular Schur comparison give an identity of site-centered readout and centered transpose differences, including the additional backward probes. Use the limiting coefficients on arbitrary true assignments. Full support and continuity make all reassemblies and the asserted identity pointwise, and each uncentered difference sums to zero. Thus the output would be determined by the model independently of the fresh variables on all such assignments. The same conclusion for the original clipped output follows by undoing only the pointwise inessential substitutions and harmless toggles. This contradicts (4) and [regular](../definitions/REGULAR.md).

At the trained law these margins are preserved by the empirical comparisons with fixed caps below the positive pivot limits. At $|c|\le n^{-a}$ use the fast comparison with initialization, for fixed $a>0$ sufficiently small. At $n^{-a}<|c|\le c_*$ use the training Gram power bound and the continuous extension with the threshold variation proof for recoded local data. The fixed lower margins and the power gain of the covariance comparison determine $a$ and the endpoint, before choosing any desired approximation degree. Public products are simply taken at $W$. There is no need to normalize a new public residual, even if it is nonzero and arbitrarily small. Upper bounds by fixed powers of $L$ for the private calculations and their growth and Lipschitz constants on Gaussian boxes suffice for every subsequent integration.

### 3. An iid polynomial valid at the supplied model

Condition for analysis on the exact initial site parameters, training data of nonsquare shapes, all information exposed by the training calls on the Gaussian tables and all the public products just described. Use actual spans, allowing skipped dependent observations. All the local parameters, observations and probes are fixed by this history. The conditional law has form
$$
        W=K+\epsilon Q_L G Q_R,                                   \tag{6}
$$
where $K$ and the two removed spaces have bounded rank and $G$ consists of full independent standard tables. This follows by successive conditional Gaussian projection including both orientations. Every training update is fixed by that record, since the normalized update is a sum of a fixed number of outer products from it. A singular choice of public basis does not change the conditioned space.

Here it is enough to expose the *actions* of any square data matrices, not their unobserved remaining blocks. One can equivalently include the independent full data matrices and expose all initial weight actions successively with those data fixed. No such choices of representation affect the observable calculation. On good histories $\|K\|_{\rm op}=O(1)$ by (2) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance). Also
$$
              \|K/\epsilon\|_{\max}\le\widetilde O(1),\qquad
              \epsilon\|K/\epsilon\|_F\le O(1).                   \tag{7}
$$
The latter follows by rank. For the former, the actual $W/\epsilon$ has polylogarithmic maximum by the initial Gaussian event and the rank update with polylogarithmic maxima on unnormalized columns. The conditional $Q_L G Q_R$ has the same maximum bound with failure $\nu$ since its entry variances are at most one. Subtract in (6). These arguments establish the probability of bounds measurable in the history, without conditioning the residual on a maximum event.

By (4) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) the covariance and forcing hypothesis of [spiky interpolation](conditioned-matrices.md#spiky-interpolation) holds on the whole formal Gaussian interpolation circle, for this exact history outside the specified joint failures. That covariance theorem uses two different conditionings. The training-only block or the initialization block controls deletion of a small set of sites, and the full history yields quantitative traces through [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure). Neither argument assumes diffuse conditioning directions in (6). The hypotheses of the interpolation theorem therefore all hold. In particular the corrections (5) make the leading law of the iid calculation have variance $\lambda^2$.

Write $m_0=\mathbb E\psi(\lambda Z)$ and $v_0=\operatorname{Var}\psi(\lambda Z)$ for standard normal $Z$. For each prescribed absolute precision $A$ there is a fixed $d$ such that, with $\mathcal P_e$ the iid standard projection in the full formal table list,
$$
 \begin{split}
       \left\|f(W/\epsilon)-m_0-
          \sum_{e=0}^d \mathcal P_e(f-m_0)(W/\epsilon)\right\|_2
                                      &\le O(n^{-A}),\\
                \rho^2\,\mathbb E v_0 &=(1+o(1))V_N .
 \end{split}                                                       \tag{8}
$$
The first estimate is on good histories. The second uses (3) of [spiky interpolation](conditioned-matrices.md#spiky-interpolation) with (4) and an absolute order above the noise exponent of [regular](../definitions/REGULAR.md). Bounded fallback at rejected histories is allowed. Both the law of the evaluated polynomial and the use of the iid projection in this formula are important. A conditional projection in the unknown $G$ of (6) would not be an implementable formula. A tail estimate in the iid law alone would not justify (8).

### 4. Coefficients, extra leaf cancellation and contraction

For the estimator work exclusively with the formal iid calculation at fixed observable data, that is, without the hidden frames, with no exposed frame and zero deterministic matrix in its conditional density. Use (13)–(15) of [conditioned half budget](local-integrals.md#conditioned-half-budget) and its relative version (16) to compute the coefficients of (8). Use the polylogarithmic windows and [tilted site expansion](local-integrals.md#tilted-site-expansion) there for the exact leading weight. The raw independent private covariance of the transpose constraints and readout has an inverse polylogarithmic lower bound by the triangular variance comparison and $\lambda^2$. Thus no inverse of a nuisance covariance is taken. All uses of this calculation have the precise bounds below.

* For any fixed $H$, the degree-zero integral and each ordered Wick coefficient through degree $d$ are approximated to error at most $O(n^{-H})$ by expanding to sufficiently high **fixed** order. The visible formal function is defined on arbitrary matrices by the fixed private query rules and (5), so the conditional coefficient identity applies directly. In the tilted expansion the site bounds are now polylogarithmic on Gaussian boxes, including the parameters of all ordinary local fields. The narrow-density removal error is uniform for each fixed derivative by §4 of that result. The substitutions (10)–(12) of the conditioned calculation have polylogarithmic maps and inverses on the free blocks. A sufficiently large power of $L$ as the score window makes the Gaussian tails negligible for all fixed degrees. This justifies the same fixed-order estimates under the present polylogarithmic moment bounds.
* Each finite coefficient is a sum of terms formed before evaluation of the ordered labels. The corresponding positive-degree polynomials have form
$$
       \epsilon^{e+p} B\,\sum_{\lambda_*:V\to[n]}
                    \prod_{x\in V} w_x(\lambda_* x)
                  :\!\prod_{a=1}^e
              r^{(m_a)}_{\lambda_* s_a,\lambda_* t_a}\!: .         \tag{9}
$$
The Wick convention is iid, the directed edges and vertices are as in (15) of [observable adjoints](adjoints.md#observable-adjoints), and all graph counts are fixed. The identity terms from the covariance join the indicated output ends. All other identifications come from the partitions into tilted cumulants of the marks. Labels on distinct vertices are unrestricted. All unary factors have polylogarithmic bounds, and $|B|\le\widetilde O(\sqrt{v_0})$. Indeed each scalar test integral is a polynomial times $\psi(T)-m_0$ on the transformed Gaussian law. Cauchy–Schwarz uses only its variance $v_0$ and fixed moments of the polynomial. Differentiating a translated Gaussian integral with the readout coordinate held fixed gives the same form because the readout variance and its inverse are polylogarithmic. There is no need to divide a numerical coefficient by $\sqrt{v_0}$.

* With $\ell$ the number of degree-one vertices, group the leading terms as in [adjoint leaves](adjoints.md#adjoint-leaves) before contraction. This gives
$$
                               p\ge\ell+1 .                         \tag{10}
$$
Indeed each uncorrected unpaired singleton is a centered model input or innovation. Thus $p\ge\ell$. At equality all nonleaves use only order-zero local cumulants. The latest innovation of a query at a nonleaf with no later input there must occur in a pair of identical innovations, or its order-zero joint cumulant vanishes. This pair cancels against the negative identity term from the same ordered positions, including at repeated entries, by the common square-root normalization in the conditional derivative formula. Toggle the first such pair before assigning numerical labels. Every head of a latest assigned call is therefore a leaf. At $p=\ell$ first-order single-end corrections with empty observable frames have zero local means, and the projected covariance on two leaves has zero separate local means as well. The remaining leaf factors are the singleton first derivatives of the reference tilt. Their joint sum inserts the original Wick product of the Gaussian score variables $X^*_{n e_i h_j}$ and $X^*_{n e_i y_j}$ at the indicated sites $i$, by Gaussian translation. After (12) of [conditioned half budget](local-integrals.md#conditioned-half-budget) a latest output variable stays its original innovation score, with unchanged covariance with all the other leaves. Its covariance with the transformed readout is zero by (5) here. Thus in the joint exponential generating function the original quadratic subtraction cancels all dependence on this latest output parameter. The required coefficient vanishes. See [Precision and cancellation details](contractions.md#precision-details) for the detailed check of this exact version. All other terms satisfy (10) individually.

On good histories the number of ordered tuples of length $e$ is $O(n^{2e})$ and each fixed Wick product at $r=W/\epsilon$ has polylogarithmic second norm by (6)–(7). Therefore taking $H>A+2d+2$ suffices for an $O(n^{-A})$ total integration error. This sum of bounds is only for analysis. No ordered-tuple table is formed in the algorithm.

To evaluate (9), put one constant factor $\epsilon$ at each leaf, of ordinary Euclidean norm one. This leaves $h=p-\ell\ge1$ external powers. The effective degree, meaning the number of incidences plus these extra factors, is at least two at every vertex. The required inputs of [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) are exactly $X=W/\epsilon$ and the weight arrays. Indeed by (6),(7) its conditional mean has bounded rank, polylogarithmic maximum and Frobenius norm $\widetilde O(\sqrt n)$, and each compressed covariance loses only a bounded number of row and column directions. These assertions allow the removed projections to have individual unit diagonal entries.

Apply that result to each graph at order $k$, with the stronger costs of [pathwidth after concentrated observations](graph-bounds.md#pathwidth-after-concentrated-observations) if desired. In brief, an unused Gaussian color gives estimates of every required consecutive path product concentrated on a few labels. Dyadic covers and a bounded number of pivots extract pairs of factors of small Euclidean norm. The remainder has a norm estimate from Hölder on the label graph using a fractional matching. That estimate pays for eliminating large-degree vertices, and the adjacent-pair correction in the Wick recursion pays every new leaf. The actual matrix and its independent artificial colors suffice. At order zero all positive graphs can simply be dropped by §4 of the contraction lemma. At higher orders each graph without $B$ has conditional root error $\widetilde O(\epsilon^{k+1})$. Multiplying by $B$ and summing the fixed list gives total squared error
$$
     \widetilde O(n^{-k-1})\,\mathbb E v_0+O(n^{-2A})               \tag{11}
$$
for the estimate of $f(W/\epsilon)$ on restoring the degree-zero term and $m_0$, by (8) and the integration bounds. A static test using only $e-v+p$ in the shifted law would be invalid, as seen by subdividing a cubic graph in §1 of the contraction lemma.

### 5. Precision and deterministic evaluation

The local reference calculations are fixed finite lists of arithmetic, maxima and Gaussian integrals with bounded numbers of arguments. Previous integrated values are numerical parameters for later local formulas. Use [local computation](../theorems/LOCAL_COMPUTATION.md) at any prescribed fixed inverse-polynomial accuracy. Positive pivot and variance tests use fixed slack, and site and parameter magnitudes are capped on sufficiently large polynomial boxes. Regularity of inverses here is required only for the private reference calculations and integrated readout, never for an unobserved Gram. All empirical sums have polynomial length and the number of calculation stages is fixed. Thus all preceding public, local and coefficient errors are bounded by polynomial amplification. The construction costs $\widetilde O(n^2)$ in size and printing for matrix-vector products and $\widetilde O(n)$ for all local and scalar calculations after those products. It produces each finite list of weights and scalars, using the fixed cancellations analytically.

Use §8 of [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) with dyadic inputs, using the same independent offsets for comparison to the ideal pivot decisions. The algorithm need only know an upper bound on the fixed rank and on the polylogarithmic exponents. Choose polynomially fine mesh and guards as there. On agreement of the rounded pilot entries all discrete decisions agree, with the cap and stop rules included. All later products have polynomial amplification by the ordinary evaluation formulas, even if implemented by fast bilinear arithmetic. Rounding small $B$ to absolute error $n^{-D}$ costs at most $n^{-D+C}$ on the polynomial boxes, by the guards and fixed graph sizes. This is an **absolute** tolerance chosen after the graph order. The unrounded coefficient bound is used in (11). In particular conditioning on rounding agreement in a Gaussian projection identity is unnecessary.

Randomness in the graph algorithm is permitted by [estimator](../definitions/ESTIMATOR.md). It can be removed entirely by [deterministic hidden shift](contractions.md#deterministic-hidden-shift). Conditional on the history in (6), the public products are fixed, the ideal unary tables depend only on them and on the local data, and the unscaled matrix arguments to (9) remain random. The extraction uses entries of any one of these arguments. A sum of $4r_*+1$ disjoint off-diagonal blocks, for a rank upper bound $r_*$, has fixed lower and upper covariance bounds on a positive fraction of $n^2$ coordinates. The fine cube coupling of the cited result gives the $O(n^2\log n)$ bits needed for all graphs with the same joint law up to a prescribed small error, while moving that matrix by an arbitrarily small inverse power in Frobenius norm. The ideal extra bits are independent of the nearby matrix and other residual tables conditional on the history. It suffices to compare the Wick calculation at that nearby matrix to the one at the supplied approximate inputs by the preceding coupling of decisions. The ideal target polynomial changes by at most a polynomial times the input error. The observed word band provides more than the required fixed multiple of $\log n$ bits for both uses. See [Precision and cancellation details](contractions.md#precision-details) for the precision order. This argument applies without any independence between numerical public errors and the supplied table.

Return $\operatorname{cl}(s_0)+\rho\widehat f$, clipped and rounded on the output grid up to the endpoint $2-2^{-b}$. Use bounded output on any detected failure. Clipping cannot increase the distance to the true scalar in $[0,2]$, and rounding and endpoint loss are $O(2^{-b})$. The total exceptional probability can be bounded by $O(n^{-D})$ for any prescribed $D$ by the preceding choices. Equations (4), (8), (11) and the numerical estimates give
$$
        \mathbb E|\widehat\mu-\mu_N(W_{\rm grid})|^2
                \le \widetilde O(n^{-k-1})V_N + O(n^{-D})
$$
for any prescribed $D$ after choosing $A$ and all other intermediate precisions large enough. Use $D>k+1+K_A$ for the constant of [regular](../definitions/REGULAR.md), increasing by one if necessary. This proves (2) in the dense case.

### 6. Without essential square weights

The recoding of §1 works directly for every essential vector and row regardless of square visibility. Set the inessential model names to zero in real inference. No model square action remains. The private program on the fresh matrices is the uncentered one in [fresh matrix recovery](observable-inputs.md#fresh-matrix-recovery). To verify its margin hypotheses here, the formal raw input identities on the **remaining** variables can be fixed once as in that result. At initialization the recoded retained site data have a mixture of full support with all moments, by §1. The fixed formal identities and positivity proof there give every nonzero private pivot and the readout Schur complement a fixed positive margin for that law. A zero readout would give a transpose identity and a model-determined output, in contradiction to (4). The triangular reference on fresh calls and the resulting scalar empirical integrals depend continuously on the site data after recoding, with polynomial envelopes on the Gaussian boxes and with the positive caps as in §2. Thus the recoding comparison of [observable site recoding](observable-inputs.md#observable-site-recoding) gives the same finite margins on a fixed small interval, reducing its endpoint if necessary. This uses only a fixed list of moments and private integrals independently of the precision order. One could instead use the finite-prefix argument of §8 of [all rate half budget](prediction.md#all-rate-half-budget) with the deterministic completion quotas of [fresh matrix recovery](observable-inputs.md#fresh-matrix-recovery).

With no model square and hence no residual Hermite polynomial, the degree-zero integral alone gives every prescribed inverse-polynomial absolute error. Its computation uses [conditioned half budget](local-integrals.md#conditioned-half-budget) as in §4 here with the same tilted-derivative bounds, now only for fresh calls. This includes an empty square list altogether. All the tables can be formed by $\widetilde O(n)$ work and printing after locating the supplied words. The location at a row readout can grow as a power of $n$, but $|\psi(z)|\le |z|$ remains true and its local calculation has polynomial sensitivity. Equation (4), output clipping, and the preceding choice of precision relative to [regular](../definitions/REGULAR.md) prove (2) at a polylogarithmic budget. In particular missing inessential matrix words do not have to be completed or estimated.

### 7. Uniformity and budgets

All formulas have fixed finite descriptions for a fixed template, step count, $k,\delta$. The construction can fix the finite list of essential names, harmless bits, pivot caps with slack, formal linear identities, integer exponents and graph schedules. No unspecified real parameter is supplied to a circuit. Empirical integration and arithmetic constants are computed to the selected precisions. All required private integrations are over fixed-dimensional normal laws with piecewise polynomial functions, including those with the piecewise linear clamp, as in [local computation](../theorems/LOCAL_COMPUTATION.md). The polynomial-bit algorithms for each are unrolled by bounded loop simulation in $\operatorname{poly}(L)$ steps per site. The dense direct calculation uses $\widetilde O(n^{2+\lceil k/2\rceil})$ operations or $\widetilde O(n^{\theta_k+\delta_1})$ for $k\ge1$ and any $0<\delta_1<\delta$, with the bit and fixed scan conventions in the contraction proof. The $k=0$ calculation costs $\widetilde O(n^2)$. Printing and NAND edge costs have these same bounds because all long loops use fixed-size layouts with elementary address formulas. Generate constant gates, prune, and copy output bits in order as in §6 of [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion). A constant can use any supplied bit or a private bit whose value does not affect the result.

Use the threshold in (3) with a rational exponent between $\theta_k-2+\delta_1$ and $\theta_k-2+\delta$ when using fast products, a ceiling binary logarithm and sufficient fixed integer constants. In the elementary version take exponent $\lceil k/2\rceil$, or zero for the sparse branch. Capped integers and powering decide the switch. Above it print the indicated estimator, ignoring surplus budget. Below it, at finitely many small widths and for all other budget checks use one inference copy. The bounds $t_I=\Omega(n^2)$ in the dense branch and $\Omega(n)$ where needed otherwise put both printing and execution within $\kappa m t_I$. Positive $V_N$ allows a larger constant in (2) on the finite widths. The explainer prints nothing and uses zero edges and zero advice bits. This proves (2)–(3). $\square$

### What the projection uses

There are three distinct operations. A formal conditional expectation in fresh private data removes all positive fresh degree. The projection in the **model** matrix entries remains and is justified at the actual observations by [spiky interpolation](conditioned-matrices.md#spiky-interpolation). Within this projection (10) is a cancellation using gate sharing and chronological innovations. Only after it and the checks on the evaluation law can the width losses controlling contraction be used. All these steps are independent of a prime index. They explain why the one-run coefficient construction of Theorem 22 has a trained analogue with no observation-frame inversion.

<a id="erased-entries"></a>

## Estimation with sparse erasure of trained entries

### Result

The advice-free theorem [advice free critical interval](trained-estimator.md#advice-free-critical-interval) holds with **no separate product operand convention**. Use just the ordinary formal words and the inference arithmetic on them in [loop program](../definitions/LOOP_PROGRAM.md). In particular, for every regular scalar-free gradient architecture with a fixed step count, and all sufficiently small effective coefficients in absolute value (depending on the templates and step count), there are estimators, deterministic in value above threshold, with
$$
 \mathbb E|\widehat\mu-\mu_N|^2\le \widetilde O(V_N N^{-k-1})
$$
at every order $k\ge0$ with empty advice, using $\widetilde O(N^{\lceil k/2\rceil})$ passes. The faster exponents in (3) there hold as well. This includes all lazy rates, with maxima and reuse in either program.

We prove a more general statement about the dense estimation task. Write $n=N,\ \epsilon=n^{-1/2},\ L=1+\log n$, and use $\widetilde O$ for fixed powers of $L$. After the same training we may replace each normalized trained matrix $W$ by
$$
                    W^0=(I-\mathsf S)W,                             \tag{1}
$$
where $\mathsf S$ is orthogonal projection in Frobenius norm onto entries in a prescribed set $S$. These entries are zeroed *after* training. Allow a different set for each matrix name, reused with that name and transposed in its opposite use. Suppose every row and column of $S$ has size at most $\Delta\le L^C$ for fixed $C$. The task is to estimate the expectation of inference using (1). Assume the off-mask matrix words and site words used by that calculation are supplied through arbitrary fixed inverse-power precision, with the same grid transfer as in [advice free critical interval](trained-estimator.md#advice-free-critical-interval). The fixed periodic recodings and formally invariant replacements there are permitted. The masks are deterministic, known and printable within $\widetilde O(n^2)$ time. In this version take dense work $\widetilde O(n^{2+\lceil k/2\rceil})$ or the improved work exponents there, and assume a fixed inverse-power noise lower bound for the target. This version is a statement about specified masked products, without assuming that arbitrary masks occur in the original architecture language.

The diagonal case uses [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians), [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation) and [diagonal wick work](diagonal-entries.md#diagonal-wick-work). We give the additional proofs for (1), including the bounds that permit growing $\Delta$. The main issue is that the orthogonal projection lost to the mask can have rank $n\Delta$. The Gaussian determinant and the squared inferred projection in a private likelihood can each be of order $\Delta$. Only their difference is small. In the proof write $\nu$ for any error smaller than every fixed inverse power of $n$. Use ordinary Euclidean norms of columns unless an empirical norm is specified.

### 1. Recovering the original theorem

For the original task, classify an essential model square as having a relevant diagonal if the clipped real function ever changes upon varying any of its diagonal entries with all other arguments fixed. This classification and that of the essential names require only finitely many flags depending on the fixed program, uniformly in the actual width. For every essential square all off-diagonal signs and binary magnitude digits in the band
$$
              2^{-b/2}\le d\le n^{1/4},\qquad
                      b=\lceil\log_2(n+1)\rceil^2
$$
survive eventually. For a relevant diagonal all corresponding diagonal bits survive as well. This is §4 of [observable site recoding](observable-inputs.md#observable-site-recoding). Briefly, replicating a fixed single-entry witness in blocks, reserve a permutation matrix of positions in the witness block for simultaneous toggles, preserving the required initial row and column sums by adjusting the other positions. With a cyclic shift this works for off-diagonal toggles even in a diagonal block. With the identity permutation it gives the diagonal assertion from a diagonal witness. The clipped change is bounded below by a constant times the toggled amount divided by $\sqrt n$ on an interior derivative interval. If any such bit were absent at any one position, simultaneous permutation invariance of the real program and the formal grid error bound would give an upper bound $n^{O(1)}2^{-b}$ for the total variation along these individual toggles. This contradicts the lower bound. All uses of a name stay tied in this argument.

Erase the entire diagonal of every essential square without a relevant diagonal, even if some of its bits are supplied. Each such change preserves the clipped real function at every width and formal assignment. Thus (1) with $\Delta=1$ covers this case. Row and site recovery in [recovering trained site digits](observable-inputs.md#recovering-trained-site-digits) and the training comparison in [observable site recoding](observable-inputs.md#observable-site-recoding) use no cuts inside a matrix product. The transfer by conditional Jensen and the two-fresh-copy identity in (4) of [advice free critical interval](trained-estimator.md#advice-free-critical-interval) still applies, and the dense inference cost is still at least $\Omega(n^2 b)$ from the off-diagonal bits. The case without essential squares is unchanged. Consequently it remains to prove the dense assertion for (1).

Use all the unnormalized observable products and adjoint probes of §2 of that theorem with $W^0$ throughout. The nominal reference construction is unchanged. Uniformly on the usual norm and maximum event,
$$
             \|W-W^0\|_{\rm op}\le \Delta\max|W_{ij}|
                                      \le\widetilde O(\epsilon).   \tag{2}
$$
This follows from the absolute row and column sums. The positive pivot and readout margins for the unmasked reference exist as in that theorem. If the initialization identity argument implied the unmasked clipped readout were independent of the fresh arguments at all formal assignments, it would imply the same after (1), contradicting the assumed positive noise through the coupling. Thus the argument applies also to the more general masked task. The unmasked public and private coefficient estimates transfer by (2) and finite induction. In empirical second norm, (2) acting on a column of polylogarithmic maximum costs $\widetilde O(\epsilon)$. This still bounds the error in maximum by a polylogarithm, so the next local Lipschitz estimates, with fixed pivot slack, preserve the empirical error up to logarithms. The same argument uses integrated private second norms and their fixed higher moment variants on local fields. All recoding of nonsquare words precedes these continuous operations. Use the corrected summand (5) of the advice-free theorem. Its sum at the actual $W^0$ is exactly the original sum for (1) by transposition.

### 2. The hidden fiber and a bounded-rank decomposition

Condition for the proof on the real training history, then on the original Gaussian entries in every erased set, then on every actual public product and probe at (1). The training record gives all updates, so after exposing the entries a masked reply is equivalent to the full reply. Use successive adaptive Gaussian restriction on each table. Let $\mathsf Q H=Q_L H Q_R$ for projections off the two full exposed input spans, and let $\mathsf P$ be projection on $\operatorname{ran}(\mathsf Q\mathsf S)$. In each orientation
$$
 W^0=K+D+\epsilon(\mathsf Q-\mathsf P)G,\qquad
 D=\mathsf Q D_0,\qquad
 \operatorname{rank} K\le r_*,\quad
 \|K\|_{\rm op}\le O(1),\quad \max |K_{ij}|\le\widetilde O(\epsilon),
                                                                    \tag{3}
$$
where $r_*$ is constant independent of $\Delta,n$, and
$$
 \|D_0\|_{\rm op}\le\widetilde O(\epsilon),\quad
 \|D_0\|_*\le\widetilde O(1),\quad
 \|D_0\|_F\le\widetilde O(n^{-1/4}).
                                                                    \tag{4}
$$
In addition every row and column of $D_0$ has polylogarithmic support. The $G$ are conditionally independent standard tables. All deterministic bounds in (3)–(4) hold on histories of probability $1-\nu$. Here $\|\cdot\|_*$ denotes nuclear norm.

To see this, the residual space of the joint observations is $\operatorname{ran}\mathsf Q\cap\ker\mathsf S$, with orthogonal projection $\mathsf Q-\mathsf P$. Exposing the next product imposes a linear constraint fixed under the previous conditioning. Thus the Gaussian has this covariance even for adaptive products, as in Proposition 1 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians). Write $H$ for the conditional mean of $W^0$. Its entries on $S$ vanish. It has operator norm $O(1)$ and maximum $M\le\widetilde O(\epsilon)$ by the good true-table bounds and the uniform Gaussian residual estimates using scalar entry tails and a fixed mesh on the two unit spheres. These are bounds on $H$ itself with failure $\nu$.

The orthogonal complement of the residual space is the sum of $\ker\mathsf Q$ and $\operatorname{ran}\mathsf S$. The training update has bounded rank, as does every element of $\ker\mathsf Q$. Consequently there is a matrix $R$ of fixed rank at most $r$ agreeing with $H$ off $S$. Its missing entries can be arbitrarily large in this representation. We repair this without allowing the rank bound to grow. All choices can be made measurably, using the orthogonal splitting formula with a pseudoinverse on rank strata.

Call a position of $S$ large if $|R_{ij}|>(r+1)M$. Greedily select large positions, each time excluding other positions whose row meets a masked entry in the selected column or whose column meets a masked entry in the selected row. This excludes at most $2\Delta^2$ positions per choice and gives distinct rows and columns. The cross positions of the choices are unmasked. Thus $r+1$ choices would give a strictly diagonally dominant invertible submatrix, impossible. All large entries are therefore contained in $I\times J$ with $|I|,|J|\le 2r\Delta^2$. Put $R_1=R-P_I R P_J$, where the $P$ are coordinate projections. Its rank is at most $2r$. The difference $D_0=H-R_1$ is supported on $S\cup(I\times J)$ and has maximum at most $(r+1)M$. Hence its row and column sums have the required operator bound. Also $\|R_1\|_{\rm op}\le O(1)$ and $\|R_1\|_*\le O(1)$. Decompose $S$ into at most $2\Delta$ matchings by greedy coloring. On each matching the absolute sum of the entries of $R_1$ is at most $\|R_1\|_*$ by duality with a signed partial permutation. The remaining $I\times J$ contribution is at most $|I||J|M$. This bounds $\|D_0\|_*$ by its absolute entry sum of size $\widetilde O(1)$, proving (4) by $\|D_0\|_F^2\le\|D_0\|_*\|D_0\|_{\rm op}$. Finally take $K=R_1+(I-\mathsf Q)D_0$. This adds only bounded rank, proving (3).

### 3. Private queries on the masked subspace

Write $\operatorname{Tr}$ and HS for trace and Hilbert-Schmidt on matrix space. We have
$$
 0\preceq \mathsf P-\mathsf Q\mathsf S\mathsf Q\preceq\mathsf P,
 \quad
 \operatorname{Tr}(\mathsf P-\mathsf Q\mathsf S\mathsf Q)
         +\|\mathsf P-\mathsf S\|_{\rm HS}^2\le O(\Delta).
                                                                    \tag{5}
$$
Indeed $\mathsf P E_{ij}=\mathsf Q E_{ij}$ on the masked units, and
$$
 \operatorname{Tr}(\mathsf P\mathsf S)=
 \operatorname{Tr}(\mathsf Q\mathsf S\mathsf Q)=
   \sum_{(i,j)\in S}(Q_L)_{ii}(Q_R)_{jj}
 \ge |S|-\Delta(\operatorname{rank}(I-Q_L)+\operatorname{rank}(I-Q_R)).
$$
Use $\operatorname{rank}\mathsf P\le|S|$ and positivity on its range. In particular for independent standard $G'$,
$$
      \|\mathsf P G'\|_{\rm op}\le\widetilde O(1),\qquad
      \|\mathsf P G'\|_F\le\widetilde O(\sqrt n).
                                                                    \tag{6}
$$
The $\mathsf S$ part uses only maxima and row and column supports, and the difference has polylogarithmic Frobenius norm by (5) and a Gaussian maximum estimate in its singular basis. Bounds of this type on conditional Gaussian variables below can always be taken with failure at most $\exp(-L^B)$ for any prescribed constant $B$ by increasing the logarithmic powers, on each good history.

For an independent private reference input $h^0$ centered sitewise and a coupled vector $h'$ with $\|h'-h^0\|_2=\widetilde O(1)$ in Euclidean norm, we require
$$
      \sup_{C\in\operatorname{ran}\mathsf P,\ \|C\|_F=1}
                               \|Ch'\|_2\le\widetilde O(1).        \tag{7}
$$

This holds with the same confidence as the Euclidean comparison up to an additional exceptional probability at most $\exp(-L^B)$. First restrict to the span of $\mathsf Q E_{ij}$ with
$$
            (I-Q_L)_{ii},\ (I-Q_R)_{jj}\le 1/(4\max(1,\Delta))
                     \quad\text{and } (i,j)\in S.
$$
For $A$ on these units Cauchy-Schwarz in each column gives
$\|(I-Q_L)A\|_F^2\le\|A\|_F^2/4$, and analogously for $A(I-Q_R)$. Thus $\|\mathsf Q A\|_F^2\ge\|A\|_F^2/2$. Further
$$
        \|\mathsf Q(A)h^0\|_2\le\sqrt{\Delta}\,\|A\|_F
                                              \|Q_R h^0\|_\infty.
$$
The maximum is polylogarithmic by Gaussian truncation and bounded-variable concentration for the independent centered site inputs against each fixed vector of Euclidean norm at most one. The remaining orthogonal subspace in $\operatorname{ran}\mathsf P$ has dimension $O(\Delta^2)$ by the two frame ranks. For each member of a fixed orthonormal basis there, bound the projections of $h^0$ on every right singular vector the same way. Sum with the squared singular values, then use Cauchy-Schwarz over this basis. This proves (7), since the contribution from $h'-h^0$ is bounded by its Euclidean norm uniformly. The transposed version follows by using the opposite mask.

### 4. Eliminating the mask in the analytic calculation

As in §3 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians), take the three conditional operator laws
$$
       W_0=K+\epsilon\mathsf QG,\qquad
       W_1=W_0+D,\qquad W_2=K+D+\epsilon(\mathsf Q-\mathsf P)G .
$$
Here $W_2$ has the conditional law of $W^0$. Work with the private schedule satisfying the reference assumptions there, and frozen data. We prove that for each fixed $A$ there is a polynomial $\mathcal R_A$ of bounded degree in private transcript fields with polynomially many terms and polynomially bounded coefficients such that
$$
        |\mathbb E_2 F-\mathbb E_0\mathcal R_A F|=O(n^{-A}),
                       \qquad |F|\le1.                             \tag{8}
$$
In addition, for a nonnegative polynomially bounded $F$,
$$
        \mathbb E_2 F=(1+\widetilde O(n^{-1/4}))\mathbb E_0 F+\nu . \tag{9}
$$
In (9) the $\nu$ may be signed. The variables allowed in $\mathcal R_A$ are the local private functions, their actual arguments and the response coordinates. The coefficients can depend on the fixed history and the mask. This assertion requires no computation of them by the estimator.

We detail the change to the proof for a diagonal. The private mean under law 1 shifts by $\beta_j=Q_{V_j}D h'_j$ at each regular exposure, where the earlier input directions and initial frame have been projected off $h'_j$ and $V_j$ is the corresponding opposite list. The identity (6) there follows as written, using the new $D$. Equations (3)–(4) and $Q_R h'_j=h'_j$ give
$$
      \|\beta_j\|_2\le\|D_0 h'_j\|_2
           \le \|h'_j\|_\infty
                 \sqrt{\max_i |\operatorname{supp} (D_0)_{i,*}|}
                    \|D_0\|_F \le\widetilde O(n^{-1/4}).           \tag{10}
$$

Indeed the induction of (7) there uses only polylogarithmic Euclidean errors at previous columns, local Lipschitz and growth bounds, conditional Gaussian tails and the bounded empirical norms of the deterministic factors. The latter are available by singular factorization of $K$. This gives the maximum of $h'_j$ prior to using (10) at this step. For the logarithm $L_D$ of the first likelihood ratio one obtains $\widetilde O(n^{-1/4})$ under both laws 0 and 1 by the same conditional scalar variance estimate. All these bounds hold with failure $\exp(-L^B)$ for any prescribed constant $B$ by increasing logarithmic powers in the proof. Specifically take all independent normal maxima on boxes of powers of $L$, then use truncation and bounded-variable concentration with a further power of $L$ of slack for each centered projection or empirical bracket. Propagation through the fixed number of steps costs only further such powers.

In each name use the projections $\Omega_j$, inferred Gaussian increments $Z_j$, and cumulative quantities
$$
      A_0=\mathsf P\left(\sum_j\Omega_j\right)\mathsf P,\qquad
                   \xi=\mathsf P\sum_j Z_j ,
$$
of (8) there, writing $Z_j$ for its $\Delta_j$. In the current orientation $\Omega_j$ projects onto $\{u e_j^\top:u\perp V_j\}$ for $e_j=\epsilon h'_j/\sqrt{v_j}$, $v_j=[h'_j,h'_j]$. The orientations are transposed back before adding. The $Z_j$ are the projections of the standard Gaussian inferred from the successive free responses under law 1. Their conditional laws at the time of exposure under this law are centered Gaussian with covariance $\Omega_j$. On regular prefixes with $\|A_0\|<1$, the logarithm of the likelihood for law 2 relative to law 1 is the sum over names of
$$
          -\tfrac12\log\det(I-A_0)-
                         \tfrac12\langle \xi,(I-A_0)^{-1}\xi\rangle_F
                                                                    \tag{11}
$$
on the indicated subspaces. This is the stepwise conditional density at zero of the projected Gaussian, as established there.

For a prefix let $S_j$ be the mask in the orientation of the indicated private call, and define its reference sum
$$
         b_0=\epsilon^2\sum_{j}\sum_{(a,b)\in S_j}
                                    P_b\big((h^0_{j,b})^2\big).
$$
Here $P_b$ is sitewise private expectation. The reference input is $h_j^0$ at the independent innovations $y_j^0$. The value $b_0$ can grow but is at most $\Delta$ times the number of calls, by the empirical unit Grams. Under law 1 we have
$$
       \|A_0\|\le\widetilde O(\epsilon^2),\qquad
       \operatorname{Tr} A_0=b_0+\widetilde O(\epsilon),\qquad
       \|\xi\|_F^2=b_0+\widetilde O(\epsilon).                       \tag{12}
$$
The operator estimate is (7), applied to each proposed input before its exposure. For the trace, replacing $\mathsf P$ by $\mathsf S$ on $\Omega=\sum_j\Omega_j\le\mathsf Q$ costs
$$
       \operatorname{Tr}\big((\mathsf P-\mathsf Q\mathsf S\mathsf Q)
                                           \mathsf P\Omega\mathsf P\big)
               \le O(\Delta)\|A_0\| .
$$
The resulting trace is the sum over $(a,b)\in S_j$ of $e_{j,b}^2(Q_{V_j})_{aa}$ and over $j$. Removing the diagonal projection correction costs $\widetilde O(\epsilon^2)$ by bounded frame rank and $\|e_j\|_\infty\le\widetilde O(\epsilon)$. Replacing $e_j$ by $\epsilon h_j^0$ costs $\widetilde O(\epsilon)$ by Cauchy-Schwarz and the Euclidean comparison, counting each site at most $\Delta$ times. The reference sum concentrates at $b_0$ by independence across sites.

Replacing $\mathsf P$ by $\mathsf S$ in the squared norm of $\xi$ costs $\widetilde O(\epsilon^2)$. Indeed the discrepancy is the quadratic form of $\mathsf P-\mathsf Q\mathsf S\mathsf Q$ on $\sum_j Z_j$. Each projection of $Z_j$ against one of its deterministic unit eigenvectors of nonzero eigenvalue has conditional variance at most $\|\mathsf P\Omega_j\mathsf P\|\le\widetilde O(\epsilon^2)$ under law 1 on the good pre-response data. Use Gaussian tails, the union over at most $n^2$ eigenvectors and (5). On the masked positions the sum of inferred responses can in turn be replaced in Frobenius norm up to $\widetilde O(\epsilon)$ by
$$
            \epsilon\sum_j y^0_{j,a_j}h^0_{j,b_j}
                          \quad\text{at }(a,b)\in S,               \tag{13}
$$
where $(a_j,b_j)$ is $(a,b)$ or $(b,a)$ according to orientation. Each rank-one unscaled increment uses columns within polylogarithmic Euclidean distance of the corresponding reference columns by (7) of the diagonal argument and (10). Multiplication by the other factor uses its polylogarithmic maximum and repeats each error at most $\Delta$ times, before the common $\epsilon$. The variance denominators differ from one by $\widetilde O(\epsilon)$.

The expected squared Frobenius norm of (13) equals $b_0$. A cross term is centered by the later innovation, independent of its own input and all earlier fields even at coincident sites. The same independence gives the diagonal terms. For concentration, group the masked positions by coloring the conflicts that share *either* site index, in either role. Each has at most $4\Delta$ conflicts. Within each color the contributions to this squared norm are independent, use at most two sites apiece, and on truncated private inputs are bounded by $\widetilde O(1/n)$. There are at most $n$ terms per color. Gaussian truncation at high logarithmic powers and the bounded sum inequality yield deviation $\widetilde O(\epsilon)$ with failure at most $\exp(-L^B)$ for any fixed $B$, including after the sum over colors. This proves the last estimate in (12).

The leading terms in (11) cancel by (12), the remaining terms being bounded by $O(\|A_0\|(\operatorname{Tr} A_0+\|\xi\|_F^2))$. To control the exceptional histories, stop **before** any step at which the proposed projection violates $\|A_0\|\le1/2$ or $\operatorname{Tr} A_0\le J_*(\Delta+1)+2$, where $J_*$ bounds the total number of calls. Use also the ordinary predictable private Gram guards. Every stopped prefix, including its decision, has likelihood at most $\exp(O(1+\Delta))$ under law 2 relative to law 1 by (11) for its completed calls. Choose $B>C+2$ in the failure probabilities for law 1. The change of measure still gives failure $\nu$ under law 2 for stopping and all other transcript-measurable failures of the estimates. This use of the high-confidence conditional estimates avoids multiplying a mere fixed inverse-power error by the full determinant bound. The comparison of laws 0 and 1 only needs the event $|L_D|\le1$ of overwhelming probability under both. On the remaining regular transcripts the total likelihood is $1+\widetilde O(n^{-1/4})$. This proves (9).

For (8), expand (11) using the bounds just given, then the exponential of the two log likelihoods together to sufficiently high fixed order. The trace and inverse series remainders after $l$ powers are bounded by a constant times $(\operatorname{Tr} A_0+\|\xi\|_F^2)\|A_0\|^l$. All rational Gram expressions on the good transcripts can then be expanded at identity through sufficiently high order since their deviations are $\widetilde O(\epsilon)$. In these expressions use (8) of the diagonal argument in terms of $v_j^{-1}$ with the square roots paired. All other factors have polynomial size for the fixed orders. This gives $\mathcal R_A$ as stated, of polynomially bounded fixed moments under law 0 by polynomial growth on the unguarded Gaussian program. The restoration of the exceptional set in the polynomial expectation uses Cauchy-Schwarz. This proves (8).

### 5. Projection and noise at the supplied entries

For the actual masked public calculations let $f$ be the observable continuation on unscaled **full** tables as in §2 of [advice free critical interval](trained-estimator.md#advice-free-critical-interval). It holds the public mean responses and adjoint probes constant and uses ordinary unmasked products on the private model directions at the formal argument. Only at $R=W^0/\epsilon$ do we need equality with the task. Its normalized clipped test is $\psi(T)$, and write $v_0=\operatorname{Var}\psi(\lambda Z)$ as there.

The cutoff (2) and noise comparison (8) of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation) hold in this setting. Here are the details for applying that result.

* In its kernel represent the two runs by $W^0$ and two independent filler names in (3) there. Every model query calls all three names. The subsequent calculation uses only its primary response in a unit direction in the three channels. This gives the required private identities at each angle. Apply (8) here to the conditional product test, allowing for its factor $O(n)$. The introduced polynomial marks are of fixed degree with a polynomial number of individual terms. They use only the fields at prescribed sites and fixed matrix coefficients. Upon rotating each reference innovation to the primary and auxiliary coordinates, all the dependence of these additional marks on the angles is polynomial with coefficients in angle-independent site functions. This follows from (10)–(13) and the powers and bracket expansions used for (8). Increase subsequent absolute precisions by a fixed amount for the number and sizes of these terms.
* In the sparse comparison of §3 there, an actual sample of law 0 is coupled to law 2 by adding back $\epsilon\mathsf P G$ and subtracting $D$. Its operator discrepancy is $\widetilde O(\epsilon)$ by (4),(6). The comparison to unmodified public arrays uses exactly (2). Thus the same estimates apply, including to arbitrary sets of at most $n^{1-\tau}$ deleted sites in that comparison. It is important that the comparison to rectangular independent Gaussians still uses the training-only or initialization conditioning **without** the mask observations. Equation (8) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) allows arbitrary dependent coefficient discrepancies with these bounds. Closure on the full history is applied only to law 0 and needs just (3) here with $D,\mathsf P$ removed.

* The adjoint and covariance proof now gives the two corrected readouts with leading covariance $\lambda^2 I_2$ and the joint sparse bound (7) of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation). Its §4, using [spiky interpolation](conditioned-matrices.md#spiky-interpolation) through (18), applies directly. Only a fixed number of additional marks occur per summand in the proof, and no mask enters any readout derivative. This gives pairwise kernel approximation by a polynomial of bounded degree through any prescribed precision. Its §1 yields
$$
       \left\|f(R)-\sum_{j=0}^{d}(\mathcal P_j f)(R)\right\|_2
                                                    \le O(n^{-A})  \tag{14}
$$
for some fixed $d=d(A)$, with $\mathcal P_j$ taken under the **full iid** law. The norm includes the good histories.
* For the noise comparison take two fresh runs at $R$ and the nonnegative half squared difference of the normalized outputs. Apply (9) to this test before doing the unmarked leading integral. It gives the relative error in §5 of the pairwise result with the same additional $\widetilde O(n^{-1/4})$ loss. Thus after the grid transfer
$$
                         \rho^2\mathbb E v_0=(1+o(1))V_N .         \tag{15}
$$
No computation of the parameters of the masked law is required in (14) or (15).

### 6. Work and deterministic value

The scalar integral and the finitely many ordered coefficients in (14) are **exactly the same algorithms** as for the unmasked task, at the modified public data. The leading identity and leaf cancellation (10) of [advice free critical interval](trained-estimator.md#advice-free-critical-interval) use only this full iid calculation. Spend one $\epsilon$ as a constant port at each leaf. This leaves $h\ge1$. At the supplied entries, their conditional law is (3), not the iid law. The uniform bound on a fixed ordered Wick moment follows from the entry means and variances in (3)–(4). The per-entry coefficient errors thus sum with the same error allowance as there.

Apply §1 of [diagonal wick work](diagonal-entries.md#diagonal-wick-work) with the general $\mathsf S,\mathsf P$ of (3). We check the extension. The projection $I-\mathsf Q+\mathsf P$ is still orthogonal, so the color identity, imaginary augmentation and pilot path mean identity apply. In the normalized deterministic complex paths the perturbations from $\mathsf P$ and $D$ have operator norm $\widetilde O(\epsilon)$ and Frobenius norm $\widetilde O(1)$ by (4),(6). The bounded-rank witnesses for maximum approximation, row and column covers and resulting path error estimates of [hidden shift wick contractions](contractions.md#hidden-shift-wick-contractions) are therefore unchanged. On a scalar cycle of length one, $K+D$ has nuclear norm $\widetilde O(1)$ and the projected trace against the original unary weight has variance $\widetilde O(1)$ by the Frobenius contraction of the projection. Every other deterministic path of length at least two has polylogarithmic nuclear norm by the two Frobenius factors. A remaining length-one loop with an incident edge or a further port needs only the single port from its diagonal Frobenius estimate, exactly as in the diagonal argument. The slotwise covariance projection on the ordered residual coefficient tensor still contracts norm, so this verifies all changes in the cost and error proof. No mask-dependent restrictions on numerical labels are imposed in forming the Wick sums. Work and error of the randomized contractions are as in (11) of the advice-free theorem.

**Extracting the independent bits.** In any one essential name choose $q>2r_0$ fixed, where each frame rank is at most $r_0$. Use $q$ disjoint row blocks and $q$ disjoint column blocks of common size $m=\lfloor n/(2q)\rfloor$. For each pair $(i,j)$ of within-block indices, look at its $q$ corresponding row positions and $q$ column positions. Retain the pair only when the **whole** $q\times q$ rectangle misses $S$. At most $|S|\le n\Delta$ pairs are removed. For each retained pair form the sum of the $q$ entries on the diagonal of its rectangle in the unscaled table. This linear probe $\mathcal L$ supplies $\Omega(n^2)$ coordinates. Its conditional covariance has eigenvalues in $[q-2r_0,q]$.

For a proof let $U=\mathcal L^\top x$ for any tuple of coefficients on the retained positions. Then $\|U\|_F^2=q\|x\|_2^2$. The variance of the corresponding functional is
$$
   \|(\mathsf Q-\mathsf P)U\|_F^2
       =\inf_{Y\in\operatorname{ran}\mathsf S}
                          \|\mathsf Q(U-Y)\|_F^2 .                  \tag{16}
$$
The equality is distance to the span defining $\mathsf P$. For each $Y$, projection changes $U-Y$ by a matrix of rank at most $2r_0$. Restricted to each retained rectangle, $U-Y$ equals $x_{ij}I_q$. On the kernel of the restricted rank correction the projected matrix is still this scalar multiple of the identity. The kernel has dimension at least $q-2r_0$, so that rectangle costs at least $(q-2r_0)|x_{ij}|^2$ in squared Frobenius norm. The rectangles are disjoint in entries. Summing proves the lower bound. The upper bound is immediate by contraction.

Thus the fine cube coupling and extraction in [deterministic hidden shift](contractions.md#deterministic-hidden-shift) apply, including the stability argument with arbitrary supplied entry errors. The block sum locations are calculated by scanning the known mask in $\widetilde O(n^2)$ and using the fixed offsets. The probe and conversion of its digits supply $O(n^2\log n)$ required artificial bits, taking sufficiently fine inverse-power input accuracy after the choice of all working precisions. The exponent of that accuracy is fixed. In the original task the full available band is finer by arbitrarily many powers. All public data and ideal weights are fixed under the history in (3). This choice of bits permits the same numerical proof as §5 of [advice free critical interval](trained-estimator.md#advice-free-critical-interval), even when the supplied errors depend on the ideal table.

Finally restore the scale and location and clip. Equations (14)–(15) and the graph bound give the asserted noise-relative MSE plus arbitrary absolute inverse powers, absorbed by the noise lower bound. All bit precision, printing and estimator thresholds are exactly as in §§5–7 of the advice-free theorem with the extra quadratic scan just described. At stated order zero one can return the degree-zero calculation with no random bits. No hidden projection or likelihood, or term from (8), is used in any printed circuit. This proves both assertions. $\square$

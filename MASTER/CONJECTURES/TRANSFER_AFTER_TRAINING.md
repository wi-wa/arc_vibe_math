# STATEMENT

**Conjecture 15.** Use **total-budget transfer** ($b_{\rm dec}=m$). Fix a regular [[GRADIENT_ARCHITECTURE|gradient architecture]] with a fixed number of updates. Use the original three tests of [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer under distribution shift]] with a fixed dyadic reveal probability $0<p<1$. Designate a length-$N$ fresh Gaussian vector in inference and one in each training example, with the same public site indexing. Choose a single sign environment before training. All examples are fresh conditional on that environment. All other primitive draws have the ordinary independent laws. Labels are computed inside the specified program. The external mask is never a training node.

Require the [[REGULAR|second-moment conditions]] under this training law and under each test, and $V_e\ge (N+1)^{-C}$ for a fixed $C$ at every width on each test. For each such architecture and designation, every sufficiently large fixed integer order $k$ admits a common transfer record and decoder.

* **(a) With training advice.** Allow one [[EXPLAINER|explainer]] with the original training cost and advice bounds, independent of budget and disclosure. Charge any advice retained for decoding to the record.
* **(b) From weights alone.** The stronger assertion asks for the same conclusion with no advice.

Each assertion uses the same trained weights across the reference, matched and independent tests. The order threshold may depend on the architecture, designation and $p$. At each order the same construction must meet the risk bound separately on every test. There is no restriction on decoder operations beyond the information, work and printing rules.

# MOTIVATION

[[FIXED_DEPTH_TRANSFER|Theorem 51]] gives (b) at every order for independent ReLU layers with simultaneous squared-loss updates. [[STORAGE_AFTER_MULTIPLE_UPDATES|Theorem 52]] proves optimal record length there. [[DISCLOSURE_AFTER_TRAINING|Theorem 53]] compares matched noise with predictive noise conditional on the training tapes. These tapes are available to the argument even when the estimator has no access to them.

The designation may be unused. Appending unused Gaussian vectors to an ordinary program leaves its live computation, budget and target unchanged. Thus (a) implies [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]], and (b) implies the version of that conjecture without advice. Conversely the ordinary problem does not supply a procedure for a law chosen after compilation.

The reduction below spends the combined budget after disclosure. It gives no short decoder when the separate computations exceed $\widetilde O(t_I)$.

## What can be transferred

At any width the number of trained ports is at most $t_I$ since each has a distinct crossing edge. Sending these once is valid. A decoder can run any fixed finite number of separately designed estimators or compiler-decoder pairs after seeing the test, charging all their work. Multiplex their inputs and final result with fixed printed branches. Fresh independent coins inside a simulated compiler preserve its law. Conversely a common record gives each individual calculation. Thus at the order budgets the common-record restriction alone creates no computational gap between the three weights-only problems and their conjunction, provided the separate calculations get exactly their allowed information. The analogous assertion with advice follows by concatenating finitely many permitted explainers and retaining their advice with the ports at $O(t_I)$ cost. It does not convert unsupported training access into advice.

In the following constructions use $s\le t_I$ (one constant bit if there are no ports), $c=O(t_I)$ and a decoder of the displayed work, with all printers charged. If the designated vector is dead at inference, the disclosure can be ignored for the fresh integration even when it is correlated with training. Otherwise $t_I=\Omega(N)$ by the live reduction templates. For a dense product $t_I=\Omega(N^2)$. Recover formal model words by taking a minimum-magnitude valid completion of omitted bits as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]], §1. This preserves the printed target on every fresh tape and the polynomial range bound. It does not resample hidden trained words. Write $S$ for the resulting printed output.

Condition on $W,e,Y_e$. Every fresh sign that is set is a constant. All remaining bits are independent in that conditional law. One may form a finite draw by putting the required bit on the quantile tape and using fair bits elsewhere. Alternatively take real Gaussian $Z$ and use $\tau|Z|$ on a fixed sign and $Z$ otherwise. The sign-preserving midpoint coupling has failure $O(2^{-b})$ per coordinate up to a fixed factor even at fixed description. All inference expressions amplify errors by only a polynomial on polynomial boxes. Coupling the **same model** in these calculations gives negligible mean-square cost uniformly. No condition on the likelihood of the disclosure given the model is used. Independent conditional sampling has pre-rounding risk $V_e/m$ at $\widetilde O(mt_I)$ cost, including description routing and averaging.

## Local dependence before dense products

**A sufficient condition.** The weights-only conjecture holds for any program satisfying the syntactic hypothesis of [[PAIRWISE_GRID]], including unrestricted programs without live square products. In particular this allows arbitrary fixed-step training, scalar operations, reuse of matrices and transposes. For clarity the hypothesis is that among ancestors of the operands of live square products, each maximum at each entry reads two arguments depending together on at most a fixed number of individual fresh entries. Dependence on model data is unrestricted. Downstream operations after the last square products are unrestricted.

Choose $K_*$ with $V_e\ge(N+1)^{-K_*}$ simultaneously. Make a proxy $F$ by using coarse precision $c_0=C\lceil\log_2(N+1)\rceil$ for all fresh quantile draws, coupled by the leading $4c_0$ bits of the same fine words. A prescribed sign remains prescribed. Use either the rounded reductions of [[WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON]] when there is no live square product, or the exact dyadic expansion of [[PAIRWISE_GRID]] in the dense case. Clip at the end. The coupling to a common real normal outside endpoint tails gives
$$
 \mathbb E(S-F)^2\le N^{C'}2^{-2c_0}+O(N^2 2^{-c_0})\le V_e/N
$$
for sufficiently large fixed $C$ independent of $k$. Polynomial perturbation bounds include any additional coarse rounding of model words and coefficients. The same proof holds for a prescribed sign since each endpoint tail costs at most twice its ordinary probability. In particular $\mathbb E\operatorname{Var}(F\mid W,Y_e)\le4V_e$ by the triangle inequality for centered variables.

**No square product.** Apply the reduction-total enumeration of Theorem 26 using $K_*$ in the threshold. The fresh scalar words have their usual coarse finite laws. The site tables are independent across sites given the disclosure. For a prescribed sign restrict the quantile midpoint count to the corresponding half, using the denominator $2^{4c_0-1}$. The inactive case uses the full count. The support bounds, number of guesses and integer bit lengths in that proof do not increase. To spell out correctness, guess all scalar inputs and all reduction totals in their polynomial ranges. This fixes the scalar prefix at each reduction. Enumerate each site's possible vectors of contributions and convolve the tables for the fixed-dimensional vector of totals. Read off the probability of the guessed totals. Each true input has exactly one consistent list, since the first incorrect total would disagree at a correct earlier prefix. Thus the expectation $\widehat F=\mathbb E(F\mid W,Y_e)$ is obtained exactly with $N^{O_A(1)}$ work including printing, independent of $k$. Costs fit for sufficiently large $k$. When no vector is live there is no description to route and the same finite scalar enumeration suffices.

**Live square product.** Take $u$ the next power of two at or above $N^{(k+1)/2}$. For each coarse word $h$ generate two independent lists of $u$ uniform words. At cell $(i,j)$ use the XOR of words $i,j$ from the two lists, then overwrite the designated sign if prescribed. Any two distinct cells use independent complete inputs given the model and description, since conditioning on a shared row or column leaves the other list entries independent uniform. Deterministic sign replacement preserves this independence. The average $\widehat F$ over $u^2$ cells has risk at most $4V_e/u^2$ relative to the proxy mean.

Each upstream local function of a bounded number of words admits a sum of $N^{O_A(1)}$ separated terms in $i,j$ by enumerating the corresponding first-list settings and evaluating the second-list function with that choice. The mask only changes local values. Sums concatenate lists, products take pairs, and a reduction adds at most $N$ terms. Consequently the upstream expressions have list lengths $\le N^{C_A}$ independent of $k$, with table work $u N^{O_A(1)}$. Materialize the $O_A(N)$ needed vector or scalar entries by products $u\times N^{C_A}$ by $N^{C_A}\times u$. Take $k$ large enough for $C_A<(k+1)/4$ and for the table work to fit. [[UNEQUAL_RECTANGULAR_PRODUCTS]] applies strictly inside its range, yielding $\widetilde O(Nu^2)$ including printing. The remaining fixed computations cost $\widetilde O(N)$ per cell. All numerators have polylogarithmic lengths since the multiplication depth is fixed. The proxy signs are part of both the grid and the correction below.

In both cases add $N^{-k}\sum_{j=1}^{N^k}(S_j-F_j)$ from independent fresh coupled pairs, independent of the grid given the model and description. The unrounded answer is conditionally unbiased with error $\le5V_e N^{-k-1}$. Clip and round to the correct grid. The correction costs $\widetilde O(N^kt_I)$, including printing. The fixed menus of local operations, masks, convolution loops and product schedules are the uniform constructions of Theorems 26 and 37. Use the threshold rule of Theorem 51, part C, §3, with exponent $k$ and cover finite exceptions by positivity. This proves the proposition.

The Gaussian grid of [[ONE_NONLINEAR_STAGE]] gives another sufficient condition when its structural hypothesis holds **after** inserting the prescribed signed folds (allowing per-site public constants). The ideal variance and Hermite correction there apply at fixed $(W,Y_e)$ with conditional fresh function $F_{W,Y_e}$ of independent normals, then average using $V_e$. The number of coefficients and precision bounds use $K_*$, and all folds are fixed-size maxima. In the proof the coefficients in auxiliary grid variables before the nonlinear stage must involve fewer than all grid axes. An upstream fold can consume that stage before a later dense ReLU. Thus this reasoning does not automatically transfer Theorem 40's full original class. The result of [[FIXED_DEPTH_TRANSFER]] uses a different argument.

## Near orders on the entire class

For every program with a live square product, every $k\ge1$ and $\delta>0$, the same budget as in the statement suffices for
$$
 a_e=O\big(V_e N^{-\beta_k+\delta}\big),\qquad
 \beta_k=\frac{k+1+\sqrt{(k+1)^2-1}}2.
$$
Use the proof of [[BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER]], §Batching, with $\beta$ rational in $(\max(1,\beta_k-\delta),\beta_k)$. Stack $\asymp N^\beta$ simulations with private input columns given the model and description. A model matrix product costs $\widetilde O(N^{1+\beta+1/(4\beta)+\delta'})$ for small fixed rational slack $\delta'>0$ by that theorem's uniform rational recursion. This exponent is less than $k+2$. For each fresh Gaussian square matrix the adaptive conditional simulation in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]] still applies. Given the prior observations its query vector is known, including the folds. Fresh squares have fully independent Gaussian entries before conditioning, since only one input **vector** was designated. The padded directions of that proof, rank-one Gaussian updates, negligible rounding coupling and $\widetilde O(N)$ per column and query are unchanged. Other arithmetic, sign processing and uniform printing fit the same budget. Columns in the ideal construction are conditionally independent. Averaging gives the displayed risk by the uniform coupling above and the noise floors. Without dense products the preceding construction gives the stronger exact orders eventually.

The gap to the desired exponent is $1/(4\beta_k)+\delta$. Its vanishing at large $k$ does not make it a power of a logarithm at fixed $k$.

## Conditional conclusion for arbitrary programs

Under the **full hypothesis** (1) of [[APPROXIMATE_PRODUCTS_SUFFICE]], the weights-only conjecture follows for every program in the statement. In particular this requires some fixed integer $b_0\ge1$ and fixed rational $0<\delta<1$, uniform polynomial preprocessing of an iid random sign matrix $D$ of side $N$, and a dyadic map on $h=N^{1+b_0}$ coordinates satisfying
$$
 \|S_*-I_{N^{b_0}}\otimes D\|_F^2\le N^{-\delta} N^{b_0+2}
$$
with probability $1-O(1/\log^2 N)$. Exact application must cost $\widetilde O(h)$ in Boolean work and printing on dyadic arguments of any fixed polylogarithmic bit length, with the description, coefficient and worst-case requirements of that theorem. This assumption is unresolved here.

Indeed Theorem 43 supplies arbitrary binary products of shapes $N\times N$ by $N\times N^{k+1}$ in $\widetilde O(N^{k+2})$ with negligible failure for all sufficiently large fixed $k$. Use bit planes for dyadic inputs, with fresh preprocessing per adaptive call. The batched simulation above now fits $N^{k+1}$ columns. On success it couples to the ideal batch up to negligible squared error, and bounded clipping absorbs the failures. The averaged risk is $O(V_e N^{-k-1})$ after grid rounding. Programs without square products are covered by the local-dependence argument. This reduction uses no new assumption on the distribution of trained model matrices. None of these upper bounds uses the training examples as a side channel.

## Why the joint hypotheses matter

Here $m(v)=N^{-1}\sum_i v_i$, $r=2p/\pi$ and products of two vectors inside a mean are entrywise. All displayed learning rules are the exact real rules. They have fixed-length implementations in [[GRADIENT_ARCHITECTURE]]. The only nonsmooth instructions below occur in inference. The losses are polynomial.

### What follows automatically

The circuits, live ports, edge counts and printers do not change. Write $V_{\rm old}$ for ordinary independent training and inference. An empty training mask has probability $(1-p)^N$ and gives precisely that experiment for both reference and matched. Hence $V_{\rm ref},V_{\rm mat}\ge(1-p)^N V_{\rm old}$, including on the grid. The independent test has the stronger $V_{\rm ind}\ge(1-p)V_{\rm ref}$ by [[INFORMATION_IN_A_TRANSFER_RECORD]]. Here $W$ has the new training law and the independent mask has its original product law conditional on $W$. For the same reason the independent and reference single-inference marginals $(W,X)$ coincide. This last assertion need not hold at matched.

For one training example its marginal is unchanged, so training and reference regularity persist. For two examples the correlation at each site is $r$ in real arithmetic. Already the sign statistic $N^{-1}\sum_i\sigma_i^1\sigma_i^2$ concentrates at $p$ instead of zero. The likelihood ratio for the pair of sign strings relative to independent fair strings is $\prod_i(1+p\sigma_i^1\sigma_i^2)$, with second moment $(1+p^2)^N$. A comparison at the level of whole training tapes can lose an exponential factor.

### Moment failure

Train one row $a$ for two steps on $\ell=-aT/\sqrt N$ at rate $\eta_N=\lceil\sqrt N\rceil$ and infer with $aX/\sqrt N$ followed by the usual clamp. This uses one row product and a scalar negation in the loss. Equivalently any allowed integer rounding of the square root with positive value and ratio tending to one works. Put $\lambda_N=\eta_N/\sqrt N$. The current row is the initial one plus $\lambda_N$ times the sum of past examples. Under independent examples all forward scalars have bounded second moments by conditioning on the current row. Each row entry has bounded fixed moments. Reverse products have entries of the row or the example divided by $\sqrt N$, with the scaled update adding $\lambda_N T_i$. The reference noise has a positive limit because the normalized squared row length tends to three and an independent normal projected on this row has that limiting variance before clipping.

Under reuse the second pre-update score divided by $\sqrt N$ tends in probability to $r>0$ by the law of large numbers. Its second moment diverges. With just one update, the corresponding divergence occurs at matched inference, although both the training and reference laws are unchanged. The effect is on the pre-clamp scalar required by [[REGULAR]].

### Loss of a polynomial noise floor with bounded moments

Choose a fixed integer $C$ with $Cr>2$, and let $G$ be an independent fresh scalar normal. Use the pre-clamp output
$$
 G(1+m(X)) (1-Cq)_+.
$$
Two choices isolate different failures.

1. **Matched only.** Use a vector $w$, rate $N$, one step on $\ell=m(w^2/2-wT)$ and $q=m(wX)$ in inference. Then $w^+=T$. With independent inference, $q\to0$ and $m(X)\to0$. The conditional noise tends to the strictly positive variance of the clamped $G$, by two independent fresh copies. At matched $q\to r$, and $\Pr(q<1/C)\le C_1 e^{-c_1N}$ by the exponential moment of the absolute coordinate product near zero. Hence $V_{\rm mat}\le4C_1e^{-c_1N}$ in reals.
2. **Even reference after two updates.** Use two vectors $w,u$, rate $N$, two steps on
   $$\ell=m((w^2+u^2)/2-wT)-m(u)m(wT).$$
   Simultaneous differentiation gives
   $$w^+=(1+m(u))T,\qquad u^+=m(wT)\mathbf 1.$$
   Take $q=m(u_{\rm final})$ in inference. Thus $q=(1+m(u_{\rm init}))m(T^1T^2)$. Under independent training it tends to zero, and ordinary noise again tends to the positive variance above. Under reuse it concentrates at $r$. Restrict $m(u_{\rm init})$ and $m(T^1T^2)-r$ to sufficiently small fixed intervals. Gaussian and product exponential bounds show failure probability at most $C_2 e^{-c_2N}$ and the output vanishes on success in every test.

For both examples the gradients can be computed by differentiating the displayed means with the coefficient $1/N$ distributed to each entry. Scalar derivatives of the product of means use the other mean. All forward values, adjoints and update entries have bounded fixed moments by Hölder, Jensen for means, and the fixed number of operations, including under reuse. The only multiplications by $N$ cancel the $1/N$ in the gradients. The loss terms $w^2/2,u^2/2$ can be implemented by squaring first and multiplying by $1/2$. This verifies the intermediate-value condition for the stated programs.

### Finite implementation and scope

Use the sign-preserving midpoint coupling of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE]], §6. All ordinary draws have Gaussian marginals. On the coupling event each error is $O(2^{-b})$ and finite polynomial expressions and inference maxima amplify by $N^{O(1)}$. Write the negative loss of the row example as multiplication by $-1$ and use the specified reverse-mode rounding throughout. All printed draws are $O(\sqrt b)$ and all intervening quantities are deterministically polynomial even on failures of the coupling. Thus the moments, divergence and limiting noises above persist. In the small-noise examples the printed upper bounds are $N^{O(1)}2^{-b}+O(e^{-cN})$, smaller than any inverse polynomial. No equality with the real exponential rate is needed.

In the last two examples take zero initial parameters and zero training inputs, an empty mask, zero fresh vector, and $G$ zero or one. These have positive probability and different outputs at every width. For the row example use a single initial entry one, zero training draws and the corresponding fresh coordinate zero or one. Normalization and rounding leave a positive output in the latter case ($2^{-b}<N^{-1/2}$). Zero and one occur on the quantile grid as in Theorem 46. The programs contain live length-$N$ reductions and fixed schoolbook templates of size $\widetilde O(N)$ with linear-in-size printing as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. In particular the ordinary examples are admissible and regular, with finite exceptional widths absorbed into the constants.

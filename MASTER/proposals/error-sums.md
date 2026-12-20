# Error summed over all budgets for wide inference

[Master](../../MASTER.md) · **Proposed proof**

Start with the last section for the full claim. The first three develop the estimates and select one program across all budgets.

1. [Growing batches with exact correction for every budget](#error-sums-for-gradient-architectures)
2. [One pair simultaneously improving every positive power of the double logarithm](#one-family-at-all-log-exponents)
3. [A vanishing relative error sum for regular gradient architectures](#vanishing-relative-sum)
4. [A computable analyser for trained wide inference](#analyser-for-wide-inference)

Section and equation numbers are local to each argument.

<a id="error-sums-for-gradient-architectures"></a>

## Growing batches with exact correction for every budget

### Theorem

Fix an architecture $A\in\mathcal A_{\rm gd}$ of [classes](../definitions/CLASSES.md), with any fixed number of steps. Put $\lambda=\lceil\log_2(N+1)\rceil$, $s=t_I(A,N)$ and $q$ the number of fresh input bits in the supplied inference. For each fixed $0<\delta<1$ there is one pair of [explainer](../definitions/EXPLAINER.md) and [estimator](../definitions/ESTIMATOR.md) for $A$, across all widths and all budgets, for which
$$
  \frac1{V_N}\sum_{m=1}^M a_{N,m}
    \ \le\ C_{A,\delta}\left\{\lambda^{-1/10}
       +\mathbf1_{\text{live square}} N^{-1+\delta}
                         \min(1+\ln M,N\lambda)\right\}.              \tag{1}
$$
A live square means a live square product as in [without square products gradient architectures are mechanistic from some order on](../theorems/WITHOUT_SQUARE_PRODUCTS_GRADIENT_ARCHITECTURES_ARE_MECHANISTIC_FROM_SOME_ORDER_ON.md). If there is a live vector, the pair is advice-free. Otherwise only the sample-average advice of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md) is used.

In particular for every $\epsilon>0$ there is one such pair with
$$
              \sum_{m=1}^M a_{N,m}\le C_{A,\epsilon} V_N (1+\ln M)^\epsilon.  \tag{2}
$$
When there is no live square the entire sum is $o_N(V_N)$. If $V_N=O(N^{-\theta})$ for some $\theta>0$, there is a pair with bounded absolute sum, even $o_N(1)$ as $N\to\infty$, for **all** the trained architectures here. The family includes scalar feedback, arbitrary maxima and transposed or repeated matrix queries. No control on the constants of separate order estimators is assumed. These are architecture-specific quantifiers. They do not assert anything for all admissible architectures with arbitrary inference.

Here is the structure used in the proof. Two marginal estimators are compared by a printed joint circuit. An inexpensive one has a shorter private tape, on which exact integration or wide parallel evaluation is possible. The difference, observed at its actual cost, admits independent replication and an exact conditional mean identity. The estimators on the two tapes use different replication counts. Changing the budget changes both counts, preserving the conditional identity. This comparison is stronger than separate proximity of conditional laws. No sampler needs to know a conditional mean except when computed explicitly within its budget.

### Precision and the correction

Fix an integer $A_0$ sufficiently large. We can require
$$
               N^{-A_0}\le V_N N^{-12}                              \tag{3}
$$
at all sufficiently large widths by [regular](../definitions/REGULAR.md). For live square products use [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) and its stated convention for arbitrary draw templates. For other programs use its one-coordinate leading-bit coupling with $c=C\lambda$ and the local finite proxy of Theorem 26, replacing its coarse quantile by the monotone approximation $h_c$ when necessary. The one-dimensional lemma gives leading-bit accuracy $O(2^{-c})$ except with probability $O(2^{-c})+O(2^{-4b})$. Original samples use the actual trained model and draw law. Polynomial input boxes and bounded instruction depth give polynomial error amplification by [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md). Thus for sufficiently large fixed $C$, in either case there is a signed dyadic correction $Z=S-F$ and a proxy $F(W,R)$ with
$$
 \begin{aligned}
  \mathbb E[Z\mid W]&=\mu_N(W)-\mathbb E[F\mid W],&
                  \mathbb E[Z^2\mid W]&\le N^{-A_0},\\
       \mathbb E\operatorname{Var}(F\mid W)&\le 2V_N+2N^{-A_0},&
       |R|=q_F&\le C_A N\lambda .                                  \tag{4}
 \end{aligned}
$$
For the variance bound compare directly to $\mu_N(W)$. Constants hereafter can depend on $A_0$. Outputs have $O_A(b)$ bits before averaging. The signed correction costs $\widetilde O_A(s)$ per independent call. Indeed $s\gtrsim N^2$ for live squares and $s\gtrsim N$ with live vectors by [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). Without live vectors every step costs at most $\operatorname{poly}_A(b)$. Thus $q\le s\le N^3$ at all sufficiently large widths by polynomial scalar templates and ordinary fixed-depth loops.

For programs without a live square, $\mathbb E[F\mid W]$ is computable exactly at cost $N^{D_0}$ for a fixed $D_0$. This is the convolution algorithm of Theorem 26. Explicitly enumerate all settings of the fixed number of coarse fresh scalars and the fixed number of guessed scalar reduction totals. At a chosen guess, for each site enumerate all local coarse fresh indices and compute the vector of contributions to the totals. Its dimension is fixed. Each contribution and each consistent partial sum has $O_A(\lambda)$ integer and fractional bits by the finite-precision polynomial box bound. Truncate the tables outside valid bounds, since consistent settings never leave them. Convolve the $N$ tables of counts and extract the coefficient at the guessed totals. Each setting is counted exactly once, since a first incorrect guess has the wrong total when computed from its correct predecessors. This computation also covers no reductions and scalar-only inference. There are polynomially many states and $O_A(N\lambda)$ bits suffice per count or signed numerator. The entire schedule is printable uniformly in polynomial time using masks to select entries in circuit. No knowledge of the input law of model words is required.

For live square products, one independent proxy draw costs $\widetilde O_A(N^2)$ by direct evaluation and the model products. Its exact mean is therefore available at cost at most $N^{D_0} 2^{q_F}$ by exhaustive deterministic evaluation for a larger fixed $D_0$. With constant creation, identity gates and pruning as in [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md), this is an algorithm at a budget we will pay. The private coarse inputs are literally $q_F$ fair bits.

### Large budgets

For live squares choose a positive integer $\beta$ with $1/(4\beta)<\delta/4$. Let $L$ be a power of two with $N^\beta\le L<2N^\beta$. Evaluating $L$ independent proxy columns after model preparation costs at most
$$
            C_{A,\delta} L N^{1+\delta/2}.                           \tag{5}
$$
Indeed each dense model action is one product of shape $(N,N,L)$, even when its inputs were formed from earlier outputs of the same matrix. Apply the uniform bilinear formula of [batched sampling comes within a vanishing power of every order](../theorems/BATCHED_SAMPLING_COMES_WITHIN_A_VANISHING_POWER_OF_EVERY_ORDER.md) at this fixed rational $\beta$, splitting the last axis into at most two batches and padding to the next permitted size. Its exponent is at most $1+\beta+1/(4\beta)+\delta/8$ up to logarithms. The algebraic operations are exact on the dyadic inputs with denominators of the fixed recursion cleared at each stage. The $\widetilde O_A(N)$ local work per column of [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) makes **all fresh matrix actions** fit (5), including the adaptive basis updates and the finite Gaussian oracle costs. There is one-time model preparation at cost $\widetilde O_A(s)$. Both costs cover printing.

Choose a fixed large integer $D>D_0+\beta+5$, taking $\beta=1$ as a dummy in the non-square case. Consider $m\ge N^D$. Whenever $m\ge2^q$ use [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md) for exact recovery. At the remaining budgets first form an average of $J$ independent corrections, where $J$ is the largest power of two with $J N\le m$. This intentionally spends a factor $N$ to cover every fixed polylogarithmic overhead in the joint simulation. Its contribution to the variance is at most $2V_N N^{-11}/m$ by (3) and (4).

To that average add the exact conditional mean of the proxy if there is no live square or if $m\ge N^D 2^{q_F}$. In the other cases add an independent average of $H$ proxy samples grouped in batches of $L$. Take $H$ the largest power of two up to $mN^{1-\delta}$, using a rational $\delta$ strictly smaller than a prescribed irrational one if needed. Thus $L$ divides $H$. The simpler choice $H=2^{\lfloor\log_2m\rfloor+\lfloor(1-\delta)\lfloor\log_2 N\rfloor\rfloor}$ has the same estimates up to constants. The total work for these samples is
$$
 O_{A,\delta}(H N^{1+\delta/2})=O_{A,\delta}(mN^2)=O_{A,\delta}(ms).
$$
The contribution to the squared error is at most $C_{A,\delta}V_N N^{-1+\delta}/m$.

In every case before terminal clipping the conditional mean is exactly $\mu_N(W)$. Use balanced summation with the full dyadic numerators, increase the binary point by the logarithm of each power-of-two sample count, then add the two numbers exactly on a common grid. Put the result on a grid of step $2^{-h}$ at least as fine as the original output, clip to $[0,2-2^{-h}]$ and emit the bits. Since the target lies in this interval, this cannot enlarge squared error. A final rounding to $b$ fractional places would be inappropriate over this whole range. A balanced sum of $r$ words of $O_A(b)$ bits uses $O_A(rb)$ gates and printing time by linear addition and the geometric sum of the extra bits. This fits each price above. Tests on $m$ can start with at most $q$ halvings for the exact threshold, and then use the bit length for other thresholds or direct integer comparisons with capped powers. With scalar-only inference and no square one never computes $N\lambda$ or $2^{q_F}$ as an iteration count at small budgets. At large budgets all count computations, input identification, terminal shifts, masks, constants, output identities and pruning fit $O_{A,\delta}(ms)$ steps.

The sum of reciprocal budgets through $2^q$ is at most $1+q\ln 2=O(N^3)$. The estimated proxy is used through at most $N^D 2^{q_F}$ with logarithm $O_A(N\lambda)$. Thus the total through $M$ from large budgets is at most
$$
 C_{A,\delta}V_N\left\{N^{-8}+
   \mathbf1_{\text{live square}}N^{-1+\delta}\min(1+\ln M,N\lambda)\right\}. \tag{6}
$$

### Filling the earlier budgets

Use [sampling in batches after finitely many gradient steps](../theorems/SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS.md) for this fixed exponent $D$. It supplies a fixed estimator with
$$
         a_{N,m}\le C\lambda^K V_N\,m^{-1}\min(N,m)^{-\gamma},
                  \qquad 1\le m\le N^D
$$
with $\gamma>0$. Choose the integer $P$ so large that $P\gamma>K+2$. On $\lambda^P<m<N^D$ sum separately below and above $N$. The two normalized sums are at most
$$
               C'\lambda^{K-P\gamma},\qquad
               C'D\lambda^{K+1} N^{-\gamma}.
$$
At $m\le\lambda^P$ use [small budgets](access.md#small-budgets). Its scalar-only explainer, if needed, runs once at training time. Its advice is ignored on every other branch. The switching tests are affordable, since $s\gtrsim b$ from the output format. Capped repeated multiplication compares to powers of $\lambda$ and $N$ without requiring a larger workspace than the fixed machine convention. One finite prefix of widths uses sampling through enumeration, with constants enlarged using $V_N>0$. This proves (1).

For $0<\epsilon<1$ use $\min(x,y)\le x^\epsilon y^{1-\epsilon}$ with $\delta<\epsilon$. Then $N^{\delta-\epsilon}\lambda^{1-\epsilon}$ is bounded, proving (2). Larger $\epsilon$ follow. For $V_N=O(N^{-\theta})$ use (1) with $\delta<\theta$ and $\min(1+\ln M,N\lambda)\le N\lambda$ and let $M$ grow. This completes the proof. $\square$

<a id="one-family-at-all-log-exponents"></a>

## One pair simultaneously improving every positive power of the double logarithm

### Statement

Take $A\in\mathcal A_{\rm gd}$ with the schoolbook templates of [linear model access](access.md#linear-model-access) and [schoolbook product cut](access.md#schoolbook-product-cut). There exists a single pair $(E,B)$ for $A$, independent of all accuracy exponents below, with the following guarantees. Set $n=N$, $\lambda=\lceil\log_2(n+1)\rceil$. For each $\epsilon>0$ a constant $C_{A,\epsilon}$ exists such that, simultaneously for every $N,M\ge1$,
$$
 \begin{aligned}
 \sum_{m\le M} a_{N,m}
 &\le C_{A,\epsilon} V_N
 \left(\lambda^{-1/10}
  +{\mathbf1_{\rm live\ square}\over n\lambda^{1-\epsilon}}
                      \min(1+\ln M,n\lambda)\right)\\
 &\le C'_{A,\epsilon} V_N (1+\ln(1+\ln M))^\epsilon .           \tag{1}
 \end{aligned}
$$
In particular the full relative sum through exact enumeration is $O_{A,\epsilon}(\lambda^\epsilon)$ **for all** $\epsilon>0$ for the same pair. The full absolute sum is bounded whenever $V_N=O(\lambda^{-\theta})$ for some $\theta>0$, and then tends to zero. Without live squares the full sum is $o_N(V_N)$. All constructions are advice-free except that a scalar-only inference can use [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md) at the first polylogarithmic budgets. In particular any regular untrained wide program uses empty advice.

The single-pair quantifier here is about [estimator](../definitions/ESTIMATOR.md). All clocks, choices among algorithms and accuracy precisions are made by one deterministic printer. The candidate algorithms in the selection have *identical output laws when given the same counts*. Success is decided by the printer before observing any model, advice value or private input, by algebraic identity and cost. No validation observations contribute a risk penalty.

### Proof

Use the construction of [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures) with a fixed secondary fallback exponent $\delta=1/2$. For live squares use [short quantile proxy](access.md#short-quantile-proxy) with the same large fixed accuracy exponent as required in (3) of that note. Choose the proxy by the test of [schoolbook product cut](access.md#schoolbook-product-cut). If $s=t_I<c_A n^2\lambda^4$, replace the indicated entries by zero before proxy evaluation. This change costs a negligible amount in the squared coupling error. To see this precisely, for comparison insert the clipped real evaluation on the completed model with the zero substitutions and the actual fresh words. The substitution is negligible by the cut proof and completion as in [linear model access](access.md#linear-model-access). The rotation error argument compares the proxy to that real evaluation on the same original fresh matrices. Nothing changes the marginal of the unmodified sample in the correction. The cheap branch now has only diagonal matrix operations for both fresh and model squares. Use the finite local proxy of Theorem 26 there, treating each fresh diagonal as an additional vector, and choose its precision to satisfy the very same coupling exponent. Its exact mean is computable at polynomial cost by the reduction-total convolution of [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures). Increase $D$ once to cover that cost and use this exact mean at all budgets above $n^D$ on the cheap branch. The branch $s\ge c_A n^2\lambda^4$ uses (2) of [short quantile proxy](access.md#short-quantile-proxy) plus general model products. Both branches use $q_F=O_A(n\lambda)$ fair bits and exactly the finite target in the conditional mean identity.

Keep every earlier budget of that proof through $n^D$, the rule for exact enumeration of the true inference at $2^q$, the average of corrections and the exact mean of the proxy at budgets at least $n^D2^{q_F}$. Only the independent average of proxy samples needs improvement. Until budget
$$
                         m_0=2^{C_0\lambda^2}
$$
retain its fixed rectangular batching choice with exponent $1/2$ in the loss. Choose $C_0$ to exceed twice the constant of [very long walsh products](large-budgets.md#very-long-walsh-products) plus 10. The new intermediate part in the sum, from $n^D$ to $m_0$, costs at most $O_A(V_N n^{-1/2}\lambda^2)$ by the very same pointwise estimate, absorbed by $\lambda^{-1/10}V_N$. If the enumeration cutoffs occur first, there is nothing to improve.

### Selecting the batch length

For $m\ge m_0$ in the remaining branch, consider every integer $j=1,\ldots,\lambda$ in turn. Put
$$
 H_j=2^{\lfloor\log_2 m\rfloor+\lfloor\log_2 n\rfloor+
               \lfloor(1-1/j)\lfloor\log_2\lambda\rfloor\rfloor}.
$$
These are nondecreasing powers of two. For each fixed $j$, use the exact products of [very long walsh products](large-budgets.md#very-long-walsh-products) with exponent $\epsilon_j=1/(2j)$ on $H_j$ independent columns of the finite proxy. The cost of all local work is $O_A(H_j n\lambda^{11/4})$. The dense products, with transposes if called for and the stages in their original order, cost at most $C_{A,j}H_j n\lambda^{3+1/(2j)}$. This includes exact addition for averaging. The one-time preparation is at most $\widetilde O_A(s)$. For fixed $j$ the total, in both printed edges and printing time, is
$$
  O_{A,j}\!\left(m n^2 \lambda^{4-1/(2j)}\right)+\widetilde O_A(s)
                            =o_N(ms),                               \tag{2}
$$
uniformly in this branch. In particular the $H_j$ exceed the minimum long-side threshold. All printed input values of the dense products have $O_A(\lambda)$ integer and fractional bits. No simulation is allowed to alter their numerical values.

Use a **single algorithm** taking $j$ to generate these circuits. The effective content of Theorem 5.1 and Proposition 5.2 in [The logarithmic exponent of finite Fourier transforms](../../resources/THE_LOGARITHMIC_EXPONENT_OF_FINITE_FOURIER_TRANSFORMS/THE_LOGARITHMIC_EXPONENT_OF_FINITE_FOURIER_TRANSFORMS.md) suffices here. One can generate a candidate template at radix two by trying the finite parameters in §§4–5, testing the combinatorial counts and the strict numerical inequality (5.3) with the chosen rational exponent. The analytic asymptotic inequalities in §5.4 show eventual success. The template identities use finite ring arithmetic and ranks given by the construction. One can also simply enumerate the parameters of the constructive proof by increasing total length. After a fixed template is found, execute its fixed digit traversals with that template held in tables. The overhead relative to an instantiated fixed printer can depend on $j$ but not on $N,m$. As in the RAM interpretation of [universal architecture](../theorems/UNIVERSAL_ARCHITECTURE.md), use several words for large constants during the search, with bounded-clock aborts. For each fixed $j$, all template constants eventually fit a fixed number of words. This is a constructive use of the resource. Merely knowing a separate nonuniform circuit-size bound for each $j$ would not justify this step.

Specifically take a copy of the fixed fallback at the exponent-$1/2$ sample count. At each $j$ allow $2^{-j}ms$ steps and edges, stopping if either bound would be exceeded. Retain the largest-count successful circuit among these and the fallback. The fallback's fixed cost and the geometric sum of trials are $O_A(ms)$, including any wasted work when a trial expires. Tentative buffers and discarded circuits can be handled by tracking addresses actually written or using fresh arrays. Auxiliary arithmetic on the counts and each test of clock limits fit in total, using fixed powers and repeated shifts on the relevant argument lengths. If explicit storage bounds on words are needed, counts through $O_A(ms)$ and $O(mn\lambda)$ fit a constant number of words. Computation too large for the allowed storage can simply fail its trial. A finished circuit computes the required averaged proxy by construction. A timeout does not affect any random event.

For every fixed $\epsilon>0$ choose $j$ with $1/j<\epsilon$. At all sufficiently large widths the corresponding trial succeeds by (2). Thus at every budget in this branch the proxy contributes at most
$$
       C_A V_N/(m n\lambda^{1-1/j})
$$
to the MSE. The selection depends only on public sizes, templates and printing work. There is no selection bias. Add the independent correction with the same sample count as in the earlier proof for that correction, keeping the full averaging precision. Its total remains $O_A(V_N n^{-8})$. Summing the proxy contributions only up to its exact mean switch gives the first line of (1), with the fixed earlier-budget constants. Each finite exceptional width still uses exact enumeration past $2^q$, so enlarging $C_{A,\epsilon}$ suffices. In particular $B$ never receives $\epsilon$.

For the second line take $0<\epsilon<1$ first. If $\lambda\le 2+2\log_2(1+\ln M)$, use the bound by $\lambda^\epsilon$ on the second term. Otherwise $1+\ln M\le 2^{\lambda/2}$ so the second term is bounded by an absolute constant. Larger $\epsilon$ follow by weakening the estimate. This proves (1). The full sum bound for a fixed logarithmically decaying $V_N$ follows by taking $\epsilon<\theta$. $\square$

### Remaining issue

At the endpoint of this argument, a batch price of $O(nL\lambda^3)$ for sufficiently long rectangles, e.g. $L\ge2^{\lambda^C}$ for any fixed $C>0$, suffices for a bounded relative sum on this entire class. It is even enough to have an integrated price with a bounded average over the remaining logarithmic levels. A bound with arbitrary positive losses in the exponent of $\lambda$ does not imply either assertion.

<a id="vanishing-relative-sum"></a>

## A vanishing relative error sum for regular gradient architectures

### Theorem

For each fixed $A\in\mathcal A_{\rm gd}$ of [classes](../definitions/CLASSES.md), with the ordinary schoolbook word implementation described in [linear model access](access.md#linear-model-access) and [schoolbook product cut](access.md#schoolbook-product-cut), one pair $(E,B)$ of [explainer](../definitions/EXPLAINER.md) and [estimator](../definitions/ESTIMATOR.md) satisfies, with $\lambda=\lceil\log_2(N+1)\rceil$,
$$
             \sum_{m\ge1} a_{N,m}\le C_A V_N\lambda^{-1/10}.          \tag{1}
$$
This gives a bounded absolute sum in [error sums and polynomial advantage](../definitions/ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE.md), and the sum divided by $V_N$ tends to zero. The constants and the one printer are specific to the architecture. No choice of estimator by the user, advice depending on $m$, order truncation input, or free samples are needed. For a live vector or square the pair uses no advice. Purely scalar inference may use the explainer of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md). All regular untrained wide architectures use empty advice. The proof covers scalar feedback, arbitrarily small polynomial variances, maxima, tied and transposed square products and any fixed number of gradient steps. It does not give the order-$k$ criterion at every polynomial budget.

The large-budget portion depends on two different comparisons of the **same** inference to other algorithms. The first has zero conditional mean defect after paid correction. It permits very long batches at logarithmic precision. The second almost integrates a real experiment deterministically, with a nonzero mean defect exponentially smaller than the inverse enumeration budget. Its high-precision correction is more costly and has smaller variance. Both comparisons are implemented by circuits that generate their own paired data without knowing the target. The schedules below make the cost and the size of that defect compatible.

### Proof

Write $n=N$, $s=t_I(A,n)$ and $q$ for the number of inference input bits. We work at sufficiently large widths, where $q\le s\le n^3$ by the fixed word templates and fixed number of instructions. Use exact enumeration at $m\ge2^q$ by [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md). At the finitely many exceptional widths use that theorem for all $m$ and increase the constant in (1).

**Early budgets.** Through $n^D$ for any fixed sufficiently large $D$, use the early-budget construction of [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures), including [small budgets](access.md#small-budgets). For clarity, [sampling in batches after finitely many gradient steps](../theorems/SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS.md) gives, for this fixed $D$, a bound $C V_N\lambda^K/[m\min(n,m)^\gamma]$ with $\gamma>0$. Summing it for $\lambda^P<m\le n^D$, where $P\gamma>K+2$, costs $O_A(V_N/\lambda)$. Below this use the fixed-precision savings of [small budgets](access.md#small-budgets) or the scalar average advice once. This gives total $O_A(V_N\lambda^{-1/10})$. With no live square use the entire proof in [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures) to finish. Its convolution algorithm integrates a polynomial-state proxy exactly and its independent correction costs at most $O_A(V_N n^{-8})$ over the subsequent budgets. With a live square but $s<c_A n^2\lambda^4$ use the off-diagonal substitution of [schoolbook product cut](access.md#schoolbook-product-cut) as in [one family at all log exponents](error-sums.md#one-family-at-all-log-exponents), then the same convolution argument treating fresh diagonal entries as additional local draws. The substitution is done on the proxy only and costs less than every fixed inverse power in the paired error.

For the remaining branch $s\ge c_A n^2\lambda^4$ choose two more thresholds
$$
                    m_0=2^{C_0\lambda^2},\qquad m_1=2^{C_1 n}.
$$
Take fixed integers $C_0$ large enough for the very long products below and $C_1$ large enough to pay for the integration below. For all sufficiently large widths $n^D<m_0<m_1$. Every interval is stopped early at exact enumeration.

**Finite proxy.** Use the exact coupling of [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) in the form of [short quantile proxy](access.md#short-quantile-proxy), including [the arbitrary-sampler implementation](access.md#exact-quantile-recoding). By [regular](../definitions/REGULAR.md) choose a fixed error exponent giving
$$
 \mathbb E[(S-F)^2\mid W]\le V_N n^{-12},\qquad
       \mathbb E\operatorname{Var}(F\mid W)\le 3 V_N .               \tag{2}
$$
Here $S$ is an actual grid sample and $F$ is the finite proxy. A paired call costs $\widetilde O_A(s)$. By the exact law of both marginals, independent averages of $S-F$ and $F$ have sum of conditional means $\mu_N(W)$. Throughout $n^D<m<m_1$ use $J$ independent correction calls, $J$ the largest power of two with $Jn\le m$. The MSE contribution is at most $2V_N n^{-11}/m$.

For $n^D<m<m_0$ use exactly the fixed rectangular batching of [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures), with $\delta=1/2$. This uses $\Theta(m\sqrt n)$ independent $F$ and fits $O_A(ms)$ for fixed sufficiently large $D$. The sum from this part is at most $O_A(V_N n^{-1/2}\lambda^2)$. In particular $D$ can first be fixed to cover these batches and the convolution branch and then used for the early-budget choices.

For $m_0\le m<m_1$ take the power of two
$$
          H=2^{\lfloor\log_2 m\rfloor+\lfloor\log_2 n\rfloor+
                                  \lfloor(\log_2\lambda)/2\rfloor}.
$$
Evaluate $H$ independent draws of $F$ at once. The local operations cost $O_A(Hn\lambda^{11/4})$. The ordinary dense model products at each fixed instruction cost $O_A(Hn\lambda^{13/4})$ by [very long walsh products](large-budgets.md#very-long-walsh-products) with $\epsilon=1/4$. This includes printing and exact integer evaluation on the specified dyadic grids. The fixed number of instructions run sequentially, so later columns may read any earlier response of the same sample. The total cost, including averaging, is
$$
              O_A(mn^2\lambda^{15/4})+\widetilde O_A(s)=O_A(ms).
$$
Model preparation is done once. The contribution to the sum from the independent $F$ averages here is at most
$$
          C_A V_N\frac{1+\ln m_1}{n\lambda^{1/2}}
                                = O_A(V_N\lambda^{-1/2}).            \tag{3}
$$
This is the point of using $m_1=2^{O_A(n)}$.

**Smooth proxy.** Let $P_A$ be the correction cost exponent of [smooth transcript integration](large-budgets.md#smooth-transcript-integration), increased to a positive integer. Fix $a$ large enough that $n^{-a}\le V_N n^{-P_A-12}$ at large widths and then choose $C_1$ to cover the price of $I$. For $m_1\le m<2^q$ use the deterministic $I$ from that lemma and add the average of the largest power of two $J'$ with $J'n^{P_A}\le m$ independent copies of $Z$. This costs $O_A(ms)$ and has unconditional MSE at most
$$
               2 V_N n^{-12}/m+2^{-2 n^4}.                          \tag{4}
$$
Indeed the variance uses conditional independence and the second moment in that lemma, and the conditional bias is bounded by $2^{-n^4}$ uniformly. The sum of (4) costs $O_A(V_N n^{-9})$ since $q\le n^3$ and $V_N$ is bounded below by an inverse polynomial. The correction for (2) likewise has total at most $O_A(V_N n^{-8})$.

**Output and printer.** Before the last clip perform dyadic addition, averaging and subtraction exactly with widening binary points. Choose the output step $2^{-h}$ no coarser than the original grid and covering every fractional place of the result. Project to $[0,2-2^{-h}]$. The target belongs to this interval, so the projection cannot increase MSE. No final precision-$b$ rounding is used in (3) or (4). Balanced summation of $R$ terms at $p$ bits costs $O(R(p+1))$ even with the growing accumulator widths, by summing the geometric series for the extra bits. Increase $P_A$ initially if necessary to cover these prices. Thresholds can be tested on bit lengths with capped integer powers, using a bounded number of machine words for each count and never expanding $2^{C_1 n}$ at a small budget. On the live square branch $s\gtrsim n^2$ also pays for elementary count tests. Calls to exact enumeration, masks, output identities and unused-gate removal are as in the earlier proofs. All private bits used in independent draws are separate and charged. All input-dependent decisions are circuit operations. There is one deterministic printing program with the fixed constants above.

Adding the four contributions proves (1). $\square$

### What is structural here

The change from the finite to the smooth comparison reduces the number of remaining logarithmic intervals by a factor of $\lambda$. The architecture and its exact target have stayed fixed. Replacing either paid joint law by unrelated marginal samplers would generally turn the correction variance back into order $V_N$. Replacing either mean identity by just an inverse-polynomial bias bound would fail when multiplied by the length of the large-budget range. Either change would invalidate the schedule. No prime-indexed action was needed to obtain the savings.

<a id="analyser-for-wide-inference"></a>

## A computable analyser for trained wide inference

### Statement and scope

Use [estimator](../definitions/ESTIMATOR.md), [explainer](../definitions/EXPLAINER.md) and [analyser and universal pair](../definitions/ANALYSER_AND_UNIVERSAL_PAIR.md). Suppose an [admissible](../definitions/ADMISSIBLE.md) architecture comes with the written inference instructions of [wide architecture](../definitions/WIDE_ARCHITECTURE.md) and the ordinary locally indexed schoolbook templates of [linear model access](access.md#linear-model-access) and [schoolbook product cut](access.md#schoolbook-product-cut). This is the syntax of a [loop program](../definitions/LOOP_PROGRAM.md) with this inference restriction. The model may be generated by arbitrary training, subject only to the following condition.

* All supplied model words, before suppressing unused bits, have magnitudes $n^{O_A(1)}$ on the realizable inputs, $n=N$. One may instead assume this uniformly on the minimum-magnitude completions.

In particular the scope includes all admissible fixed-step [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md)s by the first part of [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md), without a second moment or noise lower bound. The compiler receives the syntax and wiring conventions, not a membership oracle for an arbitrary semantically equivalent program. The inference does not have access to the text of the training run through any new ports.

**Theorem.** There is a computable analyser on this presented class. For its one pair per architecture and $\lambda=\lceil\log_2(n+1)\rceil$, for every $\epsilon>0$ and $D>0$,
$$
      \sum_{m\ge1}a_{n,m}
           \le C_{A,\epsilon} V_n\lambda^{-1+\epsilon}
                         +C'_{A,D} n^{-D}.                          \tag{1}
$$
The same pair works for all $\epsilon,D$. In particular the full absolute sum is bounded and tends to zero. For [regular](../definitions/REGULAR.md) architectures or just $V_n\ge n^{-O_A(1)}$ at large $n$, (1) gives $O_{A,\epsilon}(V_n\lambda^{-1+\epsilon})$ with no additional term. With any live vector the estimator is advice-free. In the purely scalar case a single training-funded sample average suffices. There is no promise for a universal pair on arbitrary staged processes. This is a strengthened and effective version of [vanishing relative sum](error-sums.md#vanishing-relative-sum).

The rates below use $h=\lceil\log_2(\lambda+2)\rceil$, $c=\lambda h$, $b=\lambda^2$ and $\nu_n$ for any amount bounded by every inverse power with corresponding constants. Throughout the proof it is possible to take a **single** such residual sequence depending only on the architecture and the public schedules, before the choice of $\epsilon$. The word and quantile facts are in [effective precisions](large-budgets.md#effective-precisions). Inference cost $s=t_I$ and fresh coin count $q$ satisfy $q\le s\le n^3$ for all sufficiently large widths by the fixed templates. At every branch, exact enumeration from $m=2^q$ by [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md) takes precedence. We prove the remaining estimates for sufficiently large $n$.

### Clocked exact algorithms and model setup

For each $j=2,\ldots,\lambda$ write $\alpha_j=1/(2j)$, $t=\lfloor\log_2\lambda\rfloor$, $r=\lfloor\log_2 m\rfloor$. We will use sample counts
$$
       H_j(e,f)=2^{r+f\lfloor\log_2 n\rfloor+\lfloor(e-1/j)t\rfloor}
                    \asymp m n^f\lambda^{e-1/j},                    \tag{2}
$$
with $e\in\{1,3\}$ and $f\in\{0,1\}$. The implicit constants are absolute. In each use the fixed-$j$ circuit for exactly that many independent columns costs $o_A(ms)$ for fixed $j$, including printing, uniformly over the indicated budget range. For the fast word products use the elementary integer construction of [effective precisions](large-budgets.md#effective-precisions). For the very long dense products use [very long walsh products](large-budgets.md#very-long-walsh-products), with its effective Fourier templates as in [one family at all log exponents](error-sums.md#one-family-at-all-log-exponents). All precisions and numerical results at a given count are independent of $j$.

Prepare model words once outside the trials at cost $O_A(s)$ in every nonscalar branch as detailed below. Give trial $j$ a clock and edge limit $\lfloor 2^{-j}ms\rfloor$. A timeout discards that trial. Keep the largest successful count, using ordinary sampling if all trials fail. The cost of all trials is $O(ms)$, plus public count computations in $O_A(s)$ or $O_A(ms)$. In particular $s\gtrsim b$, the count arithmetic uses a fixed number of words, and a variable precision parameter operation exceeding the guarded workspace can abort a trial. For each fixed $j$, the cost estimate ensures success at every relevant budget for all sufficiently large $n$. The clocks observe public printing work only. The variance of a retained independent average is the variance per draw divided by its exact count. For each fixed $\epsilon>0$ the proof can therefore use one fixed $j$ with $1/j<\epsilon/3$, without $\epsilon$ as an input to the algorithm. If failures remain at some small widths the exact enumeration cutoff is finite there. Finitely many widths with failures of even the first trial can be assigned to the residual sequence.

With a live square product, $s\gtrsim_A n^2$ by [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). If $s\ge c_A n^2\lambda^4$ prepare all completed model words, where $c_A>0$ is the explicit small constant of [schoolbook product cut](access.md#schoolbook-product-cut) computed from the template and number of slots. Otherwise prepare just the diagonal and local words for proxied inference. The linear traversal and the bit copying fit $O_A(s)$ in either case. With only local vectors $s\gtrsim_A n$, so prepare all model words in the $s\ge nb/16$ case and only the scalar words below that threshold for the smallest budgets, as in [linear model access](access.md#linear-model-access). At larger budgets one may perform the full $\widetilde O_A(s)$ preparation when stated below. The clocks never select on the basis of an observed model, advice bit or sample result.

### Large square cost

Suppose $s\ge c_A n^2\lambda^4$ with live squares. Use thresholds
$$
                     m_0=2^{b h},\qquad m_1=2^{n h}.
$$
Up to $m_1$ exclusively take independent columns of the compressed finite $F$ of [effective precisions](large-budgets.md#effective-precisions), (1). In particular
$$
                  \mathbb E\operatorname{Var}(F\mid W)
                            \le 2 V_n+\nu_n.                         \tag{3}
$$
For $m<n^2$, omit the correction. The squared conditional bias is at most $\nu_n$ by the paired squared error bound, and $n^2\nu_n$ is still negligible. For $n^2\le m<m_1$ add an independent average of $J$ paired corrections $S-F$, with $J$ the largest power of two at most $m/n$. By equality of the finite marginals the sum is conditionally unbiased before clipping. This costs $\widetilde O_A(n^2 J)=O_A(ms)$ and contributes at most $2n\nu_n/m$ variance. Harmonically summing these negligible terms through any cutoff up to $2^q$ preserves negligibility.

For $m<m_0$ take (2) with $(e,f)=(3,0)$ and the direct dense products, including all local work. Its fixed-$j$ cost is
$$
       O_{A,j}(H_j(3,0)n^2\lambda^{1+\alpha_j})
        =O_{A,j}(m n^2\lambda^{4-1/(2j)})=o_A(ms).
$$
For $m_0\le m<m_1$ take $(e,f)=(1,1)$ and the very long Walsh products. Here $bh/\lambda^2=h\to\infty$, so the threshold in (2) of [effective precisions](large-budgets.md#effective-precisions) is met for all sufficiently large widths. The fixed-$j$ cost is
$$
       O_{A,j}(H_j(1,1)n\lambda^{3+\alpha_j})
          =O_{A,j}(m n^2\lambda^{4-1/(2j)})=o_A(ms).
$$
All local subtraction and addition costs, and the balanced summation for the retained columns, fit these same trial prices. By (3) the two variance contributions together sum to at most
$$
 C_{A,j} V_n\left(\lambda^{-3+1/j}(1+bh)
            +n^{-1}\lambda^{-1+1/j}(1+nh)\right)+\nu_n
       \le C_{A,\epsilon} V_n\lambda^{-1+\epsilon}+\nu_n.            \tag{4}
$$
For the residual one can use the coarser count bound $H_j\gtrsim m$ independently of $j$.

At $m\ge m_1$ use $I$ of [effective precisions](large-budgets.md#effective-precisions), (3), and an independent average of $2^{r-c}$ copies of $Z$. The deterministic work $2^{O_A(n)}$ fits since $h$ tends to infinity. The correction work $2^{r-c}n^{O_A(1)}$ fits since $c/\lambda\to\infty$. The error per budget is at most
$$
                   2^{-2n^4}+ \frac{2^{c+1}n^{O_A(1)}2^{-\Omega(b)}}{m}.
$$
The sum is $\nu_n$ since $q\le n^3$ and $c=o(b)$. This finishes the large square case. It avoids a reliance on matrix multiplication exponents at fixed polynomial shapes.

### Local and diagonal branches

These include a live square below the threshold in the product cut, true local programs with live vectors, and purely scalar inference. Set
$$
                    m_2=2^{\lfloor\lambda^{3/2}\rfloor}.
$$
At $m\ge m_2$ in any such branch form the local exact proxy mean of [effective precisions](large-budgets.md#effective-precisions) at cost $2^{O_A(c)}=o(m_2)$, with the off-diagonals suppressed in the square case. Add an independent average of the largest power of two up to $m/n^4$ paired corrections, always retaining the original sample unmodified. This fits because a single correction costs $\widetilde O_A(n^2)$ and the full model digit traversal for this step also fits. The sum is unbiased before clipping and its variance is at most $2n^4\nu_n/m$. Summed through the exact enumeration cutoff this is $\nu_n$.

Consider now $m<m_2$.

* With a live square below the threshold, approximate by the diagonal program using the original $b$-bit draws on all retained fresh words, including the diagonals. Evaluate the reduced expression at $b$-place accuracy, aggregating the sums at full accuracy. One such calculation costs $\widetilde O_A(n)$ after preparation. Omitting all off-diagonal words costs $n^{O_A(1)}2^{-\Omega(b)}$ by [schoolbook product cut](access.md#schoolbook-product-cut), including for fresh words, and ordinary rounding in this shortened calculation costs the same or less. The squared bias is bounded by this quantity and the variance by $2V_n$ plus the same type of error. Take the largest dyadic count up to $m\sqrt n$ independent evaluations. This fits $O_A(ms)$ since $s\gtrsim_A n^2$. The summed variance is $O_A(V_n\lambda^{3/2}/\sqrt n)+\nu_n$. The summed bias term is $\nu_n$ since $\lambda^{3/2}=o(b)$.
* With live vectors and no live square, for $m\le 2^{h^2}$ use [small budgets](access.md#small-budgets), (3), with the precision-$c$ Box–Muller draws and arithmetic of [effective precisions](large-budgets.md#effective-precisions). If $s\ge nb/16$ a single copy costs $O_{A,j}(n\lambda^{1+\alpha_j})$ and has a coupling discrepancy in conditional squared norm of at most $\nu_n$. If $s<nb/16$ all formal vector and row components can instead be suppressed for this calculation by [linear model access](access.md#linear-model-access). Use one representative site with the appropriate multiplicities in means and row products, including any model-independent constant vectors. The cost per copy is then $\operatorname{poly}_A(\lambda)$, with the same discrepancy. Taking (2) with $(e,f)=(1,0)$ yields fixed-$j$ cost $o_A(ms)$ in both cases. Indeed in the first case the cost ratio is $O_{A,j}(\lambda^{-1/(2j)})$ and in the second $s\gtrsim_A n$. The variance sum is $O_{A,j}(V_n\lambda^{-1+1/j}(1+h^2))+\nu_n$. A bias of squared size $\nu_n$ costs only $\nu_n$ over this range since $2^{h^2}=n^{o(1)}$.

  For $2^{h^2}<m<m_2$ use the full local vector batching in [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). Its polynomial point-location power is an effective constant of the written expressions in fixed dimension. The proof gives a fixed rational $\beta>0$ for which $L\le\sqrt n$ columns in a shifted batch cost $\widetilde O_A(s L^{1-\beta})$ and the batch mean has variance at most $C_A V_n/L$ plus $n^{O_A(1)}2^{-\Omega(b)}$ after integration over $W$. Its squared bias is at most this additive term by [effective precisions](large-budgets.md#effective-precisions). For specificity take $L$ the power of two just below $\sqrt{\min(n,m)}$ and average the largest dyadic count up to $m/L^{1-\beta/2}$ independent batches. The cost factor $L^{-\beta/2}$ absorbs any fixed logarithmic overhead, since $h^2$ grows faster than $\log_2\lambda$. The variance contribution is at most $C_A V_n/(m\min(n,m)^{\beta/4})$ plus the additive term. Summing through $n$ from $2^{h^2}$ and then to $m_2$ costs
$$
      O_A(V_n(2^{-\beta h^2/4}+n^{-\beta/4}\lambda^{3/2}))+\nu_n.
$$
  One can avoid selecting an explicit $\beta$ from complexity exponents altogether. Try the same fixed-dimension algorithms with $\beta=1/j$ and block size $\lfloor L^{1/j}\rfloor$ for $j=2,\ldots,\lambda$ with the geometric clocks above. The location and summation algorithms are exact at every block size. The variance estimate uses only independent labels before splitting into blocks and has an absolute constant irrespective of the block size. Since $L^{1/j} L\le n$ and some fixed $j$ is large enough by the polynomial cost, at least that trial succeeds for all sufficiently large widths. Choose the success with the largest number of batches. All trials use the same $L$ and the same law per batch. This makes the choice independent of unknown complexity constants.

* For purely scalar inference, $s\le\operatorname{poly}_A(\lambda)$. Admissibility gives $t_T\gtrsim_A n$ eventually. The one explainer reprints $A[n]$ to find the model nodes and inference and uses the sample construction of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md) with $2^{\lfloor\lambda/2\rfloor}$ draws, replacing by the exact mean when this count covers $2^q$. Its printing and evaluation cost is $O_A(t_T)$, its length at most $b+1+\lfloor\lambda/2\rfloor=O(s)$. If there are no training edges use empty advice, which affects finitely many widths at most. For $m\le n^{1/4}$ read this advice with sum cost in MSE $O_A(V_n n^{-1/4})$. For $n^{1/4}<m<m_2$ the fixed-dimensional real Gaussian integral of [local computation](../theorems/LOCAL_COMPUTATION.md) at precision $O(b)$ costs $\operatorname{poly}_A(b)$ in evaluation and printing, within budget. Its additive error as noted in [effective precisions](large-budgets.md#effective-precisions) contributes only $\nu_n$. The expression has no unknown pivot constants. It uses only fixed rational coefficients and dyadic model values with the final clip. No projection decisions from an order expansion are involved.

### Uniform printing

The program first scans the supplied inference, with no training replay for nonscalar programs. The instruction slots are known from the grammar, and the ordered template traversal is given in [linear model access](access.md#linear-model-access). As in that proof, a live vector means one feeding a live reduction. Inactive instructions are omitted. Determine the branches by public counts. The test for $m\ge2^q$ can terminate after $q$ divisions. Otherwise the bit length of $m$ is at most $q$ and all powers of two in comparisons are handled via their exponents. Capped integer powers and fixed-length arithmetic on a bounded number of machine words suffice for the counts, including the floors in (2). Tables and counters for an oversized variable trial can use bit arrays within its clock. A failed trial changes no data of a successful one. The total overhead of unpacking, tentative storage, aborts, copying and pruning is charged to the linear setup and the total printing work. Use bounded defaults and ordinary sample fallback on invalid small-format cases such as $c\ge b$, a negative shift amount at a threshold, or no successful trial. For each fixed exceptional width all work below exact enumeration is finite on a finite set of budgets. The instructions generating the circuits are total, with numerical fallbacks or masking for zero denominators and tied branches as in the component proofs. Hence there is a single finite cost multiplier $\kappa_A$. Neither its value nor a certification threshold for asymptotic success needs to be computed by the analyser.

All signed averages use full dyadic arithmetic, balanced trees at linear total price in the starting lengths, and the one final grid projection of [vanishing relative sum](error-sums.md#vanishing-relative-sum). Where an exact mean has a long numerator, its length and the single addition with the correction fit its stated price. For a scalar-only inference the advice copy may require appending output identities. For circuits with no visible inputs one private bit suffices to form constants. These operations fit both the printer and [circuit](../definitions/CIRCUIT.md) edge budget.

Taking any $0<\epsilon<1$ and a fixed $j$ with $1/j<\epsilon/3$ in (2), the $h$ and $h^2$ losses fit $O_\epsilon(\lambda^{2\epsilon/3})$. All errors in the subsequent branches sum to the bound in (1). For the finitely many exceptions depending on this choice of $j$, the variance term from finite sampling with a smaller constant in the rate can be covered by increasing $C_{A,\epsilon}$ since $V_n>0$. The residual sequence can be kept independent of $j$ using the same numerical approximants throughout and $H_j\gtrsim m$. Larger $\epsilon$ follow by weakening. This proves the theorem. $\square$

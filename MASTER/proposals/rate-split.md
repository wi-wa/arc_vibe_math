# Choosing observations at slow rates

[Master](../../MASTER.md) · **Proposed proof**

The first two sections of the first argument give the reference observations and pullback used by the estimator without advice.

1. [A half-budget expansion after slow and critical training](#half-budget-for-slow-rates)
2. [Half-budget contraction with small private means](#nearly-centered-queries)
3. [Pullback through a lazy training step](#pullback)

Section and equation numbers are local to each argument.

<a id="half-budget-for-slow-rates"></a>

## A half-budget expansion after slow and critical training

### Theorem

Fix the scalar-free templates of [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) and any fixed number of steps. There is $c_*>0$ depending only on the templates and step count with the following property. Take a regular architecture from these templates. For each integer $k\ge0$ there exists $\delta_k>0$ such that at all sufficiently large $n=N$ with implemented effective rate
$$
                       n^{-\delta_k}\le |c|=|\eta|n^{-\sigma}\le c_* \tag{1}
$$
a pair in [explainer](../definitions/EXPLAINER.md) and [estimator](../definitions/ESTIMATOR.md) achieves
$$
       a_{n,m}\le K(1+\ln n)^K V_n n^{-k-1}\quad
          \text{for }m\ge K(1+\ln n)^K n^{\lceil k/2\rceil}.        \tag{2}
$$
Both signs are allowed. Thus (2) holds at every order if the upper bound holds eventually and $|c|\ge n^{-o(1)}$, including every inverse polylogarithmic rate. One can also include zero rates by the independent initial model argument below. The critical upper endpoint is independent of $k$. The lower bound in (1) is a condition of this proof. A different approach through diffuse covariance is given in [all rate half budget](prediction.md#all-rate-half-budget).

This result uses the power bound on the entire training and common inference history. It gives an expansion in bounded-degree site moments and derivatives of a **single** Gaussian integral, with all degrees and graph counts bounded independently of $n$. No padding is used, even at the training queries. The added observations are adaptive approximations. In particular ordinary Gaussian conditioning on **all** proposed probes with a subsequent inverse Gram estimate is unnecessary. Only a finite number of products and comparisons is added. The dense branch uses training-draw advice.

Use $b=\lceil\log_2(n+1)\rceil^2$, $\epsilon=n^{-1/2}$, $\nu=O_D(n^{-D})$ for every fixed $D$, and $\widetilde O$ for fixed logarithmic powers. All references to norms on columns below are empirical norms, unless indicated otherwise. Thus $\|a\|_2^2=[a,a]=a^\top a/n$. Operator norms are the usual Euclidean ones.

### 1. The compulsory observations

Use the reduced real history of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) extended as in [appending public queries](lazy-training.md#appending-public-queries). Record both initial constant-input products of each trained square matrix. Include all vector and row parameters in the state, including any unused in training. In the forward test make the formal elimination and triangular separation into common and data queries of the corollary there. Record all common queries before the remaining private program. Use constant-input products from the trained state for trained matrices. At fresh inference matrices do not adjoin constant directions unless they are used, and treat every retained query to them as private. The result of these fixed reassemblies is the correct test for every real assignment. The comparison choices for the reduced training pass use the prescribed rule at formal ties.

For a fixed $\delta_0>0$ sufficiently small depending on the program, the estimates of §§1–4 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation), with the margins in [interval of critical rates](lazy-training.md#interval-of-critical-rates), apply for $n^{-\delta_0}\le |c|\le c_*$ with these specifications.

* All unnormalized training fields and these appended common fields have polylogarithmic maxima and bounded empirical moments of every required fixed order with failure $\nu$. The ordinary forward calculations and any fixed continuous tame computations of §3 there appended to this history have the same bounds. For a finite list of prescribed norms in such a computation with fixed cap margins, the comparison to initialization costs $O(|c|^\alpha+n^{-\alpha})$ for some $\alpha>0$, as in (3) of [interval of critical rates](lazy-training.md#interval-of-critical-rates).
* The initial full Grams for training and the appended common lists in each orientation have inverse norm $O(|c|^{-C})$. The same polynomial bound times polylogarithms holds for the **maximum** of the empirical orthonormal bases and their replies formed by triangular reassembly. The exponent $C$ here and below can be enlarged a fixed number of times depending only on the programs.
* All the microscopic comparison and coupling estimates there hold with failure $\nu$ and errors $\nu$, including the original and reduced real trajectories, both compared to the intended grid values as specified there.

Here is the check for the power range beyond the logarithmic one. In (3) of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) use $C|c|^{-C}\le C n^{C\delta_0}$ in place of the polylogarithmic bound. Population constants and moment envelopes **before** taking the Gram inverses have the same uniform bounds by [lazy gaussian fields](training-fields.md#lazy-gaussian-fields), [lazy transversality](training-fields.md#lazy-transversality) and [appending public queries](lazy-training.md#appending-public-queries). In the finite comparison a previous inverse-power error of exponent $a>0$ loses at most a fixed factor in the exponent at a comparison using (4) there. This follows from the same exceptional fraction and sublevel proof, uniform on the interval by the submersion at zero. At each inverse, Cholesky step or triangular solve a fixed $C'\delta_0$ may also be lost in the exponent. Indeed all the formulas at that step are rational operations and positive square roots with a fixed power lower bound in $|c|$ at the population quantities. On taking the incoming exponent larger than a fixed multiple of $\delta_0$ this gives the same lower bound up to a constant for the empirical quantities by perturbation and the elementary square root formula. The derivatives then have fixed power bounds in $|c|^{-1}$ on the comparison segments.

More explicitly all finitely many lower bounds for the error exponents can use a recursion $a_0=1/4,\ a_{j+1}=\gamma a_j-C'\delta_0$ with a common $0<\gamma<1$, allowing slack for logarithms and including the independent empirical concentration. At $\delta_0=0$ all are positive. Take $\delta_0$ sufficiently small that they remain positive and larger than every needed fixed multiple of $\delta_0$, including $\delta_0$ itself. The errors are then $o(|c|)$, so the actual coefficients retain both their uniform bounds and the $O(|c|)$ previous-step gain. This restores the polylogarithmic envelopes of the **unnormalized** calculations from their representations on standard Gaussian columns. The empirical Grams have the claimed power bounds by the same recursion.

For the continuous extension of §3 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) use just the training and initial constant-direction block in the weighted variation bound, treating common inference and all subsequent calculations as continuous extensions. The variation proof uses the inverse bound $C|c|^{-C}$ on the Gaussian tail only, absorbed by $\exp(-|c|^{-2\tau}/8)$ uniformly for small $|c|$. The core uses the preceding gain, single-pass Gram margins and fixed polynomial envelopes. Normalized residuals have conditional Gaussian projection error $\widetilde O(\epsilon)$ in scalar coefficients by their empirical orthonormality, without a maximum assumption on them. Thus (6)–(7) there and all moment and continuous comparisons follow. For the microscopic proof every reduced **individual** forward list in its step, including constant directions, has a fixed Gram margin by its population bound and the inverse-power empirical comparison. This suffices for surjectivity at one coordinate and the microscopic slicing argument. The original forward lists are covered by the same fixed initialization margins as in [interval of critical rates](lazy-training.md#interval-of-critical-rates). Neither slicing estimate depends on a polylogarithmic bound on the **joint** inverse. This proves all three specifications.

Reveal the initial matrix products in this schedule exactly, with the known rank corrections added for the corresponding trained products. The training data and model site seeds can be fixed beforehand. At any stage after the compulsory observations the conditional law on a trained operator is
$$
 W=K+\epsilon Q_{V_0}G Q_{U_0},\qquad
 K=W^{\rm init}\Pi_{U_0}+\Pi_{V_0}W^{\rm init}Q_{U_0}
                                    +(W-W^{\rm init}).             \tag{3}
$$
Here $U_0,V_0$ are empirical orthonormal frames of all actual exposed inputs in each orientation, and the last term is the known reduced rank update. The products of the initial normalized matrix on these frames are known. Use the opposite formula for a transpose query. Standard orthogonal Gaussian conditioning applies by induction even to the subsequent adaptive observations, with independent tables across names. All deterministic terms admit a fixed factorization $\sum_\alpha B_\alpha A_\alpha^\top/n$. The factors and frames have bounded empirical second norms with failure $\nu$. In fact the operator norms of the initial matrices are bounded on this event and the training factors have bounded second norms. Each added orthonormal direction has a response bounded in empirical second norm by the same operator bound. Thus $K$ has bounded operator norm at every stage. At the initial stage the frames and factors have maximum $\widetilde O(|c|^{-C})$. These conclusions about the public arrays can be imposed as conditions on the history, with operator bounds on the unseen matrices used only to prove their probability.

### 2. Private normalization and the leading variance at initialization

We use three reference calculations. The first is an **unmodified** one with full means and backward probes on the actual $W$. Its moments are only for analysis. In the second the same fields are computed provisionally with a selection of the products observed, and in the third a slightly different private normalization is used with the final public data.

Use the private site Gaussian arguments, expectations $P_i$, joint empirical product $(u,v)=n^{-1}\sum_i P_i(u_i v_i)$ and centered score $X(g)$ of [nearly centered queries](rate-split.md#nearly-centered-queries). In all calculations the reference private replies are $R_j=r_j+y_j$ with $r_j=\sum_{l\perp j} h_l(h_j,y_l)$. The input orthogonalizations are in this **empirical reference** product. Each retained input is normalized against earlier private inputs of the same matrix and orientation. Its pivot is its residual norm before division. Use a positive cap strictly below each positive limiting pivot, extending all scalar formulas regularly when proving bounds. Here and in the following arguments on good data the caps are inactive.

In the first calculation, at a model input $f$ use $f-Pf$ for the private part and use the actual $W\mu$ on $\mu=Pf$ in addition to the triangular reassembly on private replies. At a fresh matrix use all of $f$ for the private part. Once the forward program is complete, adjoin the **backward** calculation described next. These additional probes do not change the forward fields. All local integrations and scalar products are with respect to the current sites and independent private arguments.

Start with $g=o^\circ$ where $o$ is the readout summand, with its row entry included at a row readout, and $g^\circ=g-Pg$. Process private calls in reverse order. At a model call use the additional probe
$$
                        q=P(gy),\qquad t=W^\top q                  \tag{4}
$$
in the current orientation. Replace $g$ by the sitewise centered representative of
$$
   g+\eta^\top(R_o h-H_o r-yH_o)+(g,yR_s')H_s h
          +(g,z)h^2/\sqrt2 + h t - R q ,                          \tag{5}
$$
with earlier lists $R_s,H_s,R_o,H_o$ as in (4) of [nearly centered queries](rate-split.md#nearly-centered-queries), $R_s'=R_s-H_o(H_o,R_s)$, $\eta^\top=(g,yH_o)$, $z=(y^2-1)/\sqrt2$, $R=r+y$. All the products with lists are sitewise. Omit the last two terms and (4) at a fresh matrix. Here $\eta^\top$ denotes a row of inner products and has no relation to the learning rate. Formula (5) is (5) in [observable adjoints](adjoints.md#observable-adjoints) specialized to the exact Gram, centered-input reference when the probes are taken. In particular it makes sense before choosing any basis for the public observations. Let $\lambda_{\rm full}^2$ be the final squared norm $(g,g)$.

There exist positive constants $c_1,c_2$ independent of $k$ such that with failure $\nu$ all private pivots in this calculation exceed $c_1$ and $\lambda_{\rm full}^2>c_2$, for (1) with upper endpoint small enough. We include the details.

At zero rate first fix all coefficients by population orthogonalization and integration in the initialization law. Ignore the training observations. The model seeds, two constant-direction calls on each model name and retained pure common calls have full joint support by triangular Gaussian conditioning. At any further proposed public input (a mean or a backward probe), retain the response as a coordinate if its population pivot against earlier public inputs is positive. Then it increases the support to the full extra coordinate. A zero pivot instead gives a pointwise reassembly by continuity on the preceding full support. The genuine private pivots are positive by the corollary to [appending public queries](lazy-training.md#appending-public-queries). To see why these tests can be interleaved, the conditional raw private replies under the reference law furnish arbitrary earlier values at fixed public coordinates by their triangular structure with nonzero pivots. A new dependence modulo the public functions at a model call therefore gives a linear combination of the original private inputs independent of every earlier private assignment on the full formal space. Setting all private data and raw private responses to zero makes this a function just of state and common answers, contradicting the separation. A fresh matrix would give an ordinary formal dependence. The extra public variables cannot remain in a raw input once all raw responses are fixed.

A zero limiting readout Schur complement in this public list with the private queries would imply a pointwise identity on the whole support. Specifically the sitewise centered readout would be a linear combination of centered private-private and public-private transpose differences. Indeed these are precisely the constraint fields in (4) of [nearly centered queries](rate-split.md#nearly-centered-queries) at $p=0$ on model calls. For the public constraints the product $K^\top V_0$ is the fixed reassembly of the corresponding retained answers. Use exactly these limiting constants in a true inference program of **any** width on any model and fresh assignments. All the private and public reassemblies are algebraic identities there, including those at zero public pivots. The uncentered transpose differences sum to zero by transposition, so the readout is a sum of the public remainders only. Thus the real clipped output is independent of the fresh inputs for every model. The uniform real reduction on the actual polynomial boxes would contradict [regular](../definitions/REGULAR.md) by the two-copy formula. The limiting Schur complement is therefore positive. By the orthogonal Gaussian transformation and variance comparison in (7) there, the corresponding limiting value of $(g,g)$ in (5) is positive. Formula (4) reproduces the completion terms exactly because the probe is retained or reassembled. This limiting argument does not require a lower bound on a nonzero public pivot at the trained law.

With the fixed limiting coefficients at initialization the empirical quantities converge with inverse-power accuracy and failure $\nu$ by the fixed-dimensional Gaussian query induction of [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md). Equivalently, for positive pivots compare each finite Gram, regression coefficient and innovation product to its limiting counterpart on independent Gaussian boxes, where Gaussian concentration of the finitely many empirical averages and the projected innovation estimate give $\widetilde O(n^{-1/2})$ errors through the fixed tame formulas. Zero pivots of the public observations use the pointwise identities in this comparison. Next evaluate every public product directly on the initial model while replacing the private coefficients by their empirical versions. Propagate the preceding errors by operator norm at the products, interpolation using bounded higher moments, tame estimates at the site operations, and ordinary perturbation at the positive private pivots. This is the same comparison as §3 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) and the single-pass comparison in [Pullback through a lazy training step](rate-split.md#pullback). The first specification of §1 gives the required uniform moment bounds and polylogarithmic maxima also for these new tame products.

Finally that specification compares the empirical calculation on the trained model with the one at initialization, for this **fixed** calculation including (4)–(5). In (1) take $c_*$ sufficiently small that these errors leave positive margins at all private pivots and at the final squared norm. The number of norms needed to preserve these margins is independent of $k$. All prescribed fixed empirical moments and polylogarithmic maxima for the unmodified calculation then hold as in §1. In particular the comparison proving the margins need not be repeated at a smaller rate to obtain any additional fixed moments.

### 3. Adaptive selection of further observations

Run the provisional version of §2. At **each** proposed model mean or backward probe $x$ orient the matrix for that product, use its current input frame $U_0$ and test the norm $\|Q_{U_0}x\|_2$ against a threshold between $n^{-\tau}$ and $2 n^{-\tau}$. If greater, take the actual product and add the normalized residual to the frame with its actual answer. Otherwise return $Kx$ from the current completion (3), making no observation. Use a fresh independent random threshold as specified in §6. Every proposal is determined by the public history so far. The comparison with the product **that would have been observed** at a skip has conditional law of error
$$
                       \epsilon Q_{V_0}G Q_{U_0} x ,
$$
and hence maximum at most $\widetilde O(\|Q_{U_0}x\|_2)$ with failure $\nu$. We use this estimate to compare to the full calculation. We never include the would-be observed errors in the actual conditioning.

For any given requirement $a<f(b_0)$ with $f$ positive, and any fixed number of such tests, one can choose a fixed finite decision tree with terminal exponents $a,b_0>0$ satisfying
$$
 \begin{array}{ll}
  \text{every accepted residual norm}&\ge n^{-a},\\
  \text{every skipped residual norm}&\le 2n^{-b_0},
 \end{array}\qquad a<f(b_0).                                      \tag{6}
$$
One can require $a$ arbitrarily small compared with $b_0$ in addition. These exponents are rational and fixed on each branch. Indeed start with any small positive rational upper exponent $b_0$ for the empty set of skipped tests and a sufficiently small positive $a$. With $j$ tests remaining define a positive sufficient bound $f_j(b_0)$ on the current $a$. For zero tests use $\min(f(b_0),b_0)$. Choose a rational $\tau$ strictly between 0 and $\min(f_{j-1}(b_0),b_0)$ and take $f_j(b_0)=\min(\tau,f_{j-1}(\tau))$. Acceptance replaces $a$ by $\tau$, rejection replaces $b_0$ by $\tau$. This constructs the whole finite tree from the end. We take $\delta_k\le\delta_0$ sufficiently small that the compulsory frame and reply maxima at the start are $\widetilde O(n^a)$ for even the initial $a$ in this tree, by §1.

Fix a terminal branch with exponents $a,b_0$. Throughout the provisional computation the frame and factor maxima and the **parameters** of its site formulas have bounds $\widetilde O(n^{C a})$ with a fixed $C$. The same holds for polynomial growth and Lipschitz envelopes of the site formulas on private arguments. This follows by induction. On a new accepted direction normalization and reassembly cost at most $n^a$ per division by (6). The *normalized* answer on the new residual is its known $K$-part plus a projected Gaussian of coordinate standard deviation at most one. The normalized input has empirical norm one. Thus the known part has the claimed maximum by the factorization and second norm bounds. Formula (3) uses only such factors and projections, known rank terms and previously exposed products. At a skipped input the same factorization bounds the answer. All private caps are fixed and every local operation and private integration has a polynomial bound on the relevant parameters. These arguments can first use the capped formulas with bounds $n^{C a}$ throughout. The exponents $C$ are independent of the chosen tree and the requested Hermite order.

Now compare to the unmodified computation. A difference at a matrix product costs its input difference in empirical second norm times a constant by the operator bound, plus the preceding skip error. At a local operation a parameter difference in that norm costs at most $\widetilde O(n^{C a})$ times the difference, using the displayed bounds and the polynomial Lipschitz bounds with fixed Gaussian moments for the private arguments. The same estimate holds for scalar averages by Cauchy–Schwarz, empirical private normalizations with caps and the backward operations. Hence every parameter and field error has empirical second norm, integrating the private arguments as well for fields, at most
$$
                              \widetilde O(n^{-b_0+C a}).           \tag{7}
$$
Hereafter $C$ can change by fixed amounts at the fixed stages. All estimates follow on simultaneous high-probability events, by conditional bounds and a finite union without conditioning further on which terminal branch occurs. By (6) take $a$ sufficiently small that (7) is $o(1)$. Every provisional private pivot keeps its slack.

### 4. Recomputing the exact private program

Freeze just the public exposures in (3), through all accepted probes, and the public threshold coins. Write $K,U_0,V_0$ now for the **final** such data in the indicated orientation. At a model query in the last reference computation, form $f$ using the new earlier raw answers, let $\mu=Pf$ and subtract **only** $\Pi_{U_0}\mu$. Orthogonalize the residual against earlier private inputs of that side and normalize, producing $h_j$. There is no centering at fresh matrices. At a model call this gives $[U_0,p_j]=0$ for $p_j=P h_j$ by induction. Use $R_j=r_j+y_j$ with actual interpretation $W h_j-Kp_j$. The reconstruction is exact:
$$
    f=\Pi_{U_0}\mu+\sum_{l\le j}d_l h_l,\qquad
    \mu=\Pi_{U_0}\mu+\sum_{l\le j}d_l p_l,\qquad
    W f=K\mu+\sum_{l\le j}d_l R_l .                                 \tag{8}
$$
These sums are over private inputs of the indicated orientation. The second identity follows by reference expectation. The last holds for arbitrary actual private responses because $W=K$ on the public input frame. At fresh matrices the usual uncentered reassembly is unchanged. Thus the real readout under (8) is exactly the original one for the given model. All normalization coefficients are fixed in the public computation.

At any earlier provisional input $x$ in that orientation the final frame misses at most $2n^{-b_0}$ in empirical second norm by monotonicity of the projected residual. Also $Kx$ differs by at most $C n^{-b_0}$ from its provisional reply. At a skip this follows because the two completions agree on the earlier frame and have bounded operator norm. At an acceptance both discrepancies vanish. Apply these estimates at the provisional $\mu$'s and use (7) by induction for changes of the input parameters in (8). This gives the same error (7) between the last and provisional fields and their site parameters. In detail $\mu-\Pi_{U_0}\mu$ is this small by contraction and the bound at the provisional input. The changes of the finitely many private projections and pivots are therefore as small with another fixed increase of $C$, whence also the normalized input and $r_j$. The last formula of (8) uses the bound on $Kx$ at the provisional input and boundedness of $K$. The induction keeps all private pivots away from the caps. This also proves
$$
                        \|p_j\|_2\le n^{-b_0/2}                     \tag{9}
$$
if $a$ is sufficiently small relative to $b_0$. The maximum bounds for parameters and envelopes follow by the same capped calculation as in §3.

Let $D_i$ bound the ordinary growth and Lipschitz envelopes of $h_j,o$ in this last calculation and $E_i$ bound the frame and factor entries as in (2) of [nearly centered queries](rate-split.md#nearly-centered-queries). We may use for $D_i$ a polynomial in one plus the absolute values of the local and scalar **parameters** of the fixed formulas. This follows by the elementary growth and difference bounds including for maxima. The corresponding polynomial at the unmodified parameters is polylogarithmically bounded in maximum. By (7) and the same polynomial bounds their difference in empirical second norm is at most $\widetilde O(n^{-b_0+C a})$. Also
$$
    \max_i(D_i+E_i)=\widetilde O(n^{C a}),\qquad [E,E]=O(1).
$$
It follows for any prescribed fixed $P_0$ that $n^{-1}\sum_i D_i^{P_0}E_i^2=\widetilde O(1)$ given $a$ small enough relative to $b_0$ and $P_0$. Indeed replace $D_i^{P_0}$ by the power of the unmodified bound, paying at most $\widetilde O(n^{-b_0+C(P_0)a})$ by the maximum estimates on the remaining factors. This controls the growth and Lipschitz envelopes themselves. An estimate on values of the fields in integrated norm alone would not suffice.

### 5. Variance with the final public observations

We need the variance $\lambda_C^2$ of the final reference readout under (7) of [nearly centered queries](rate-split.md#nearly-centered-queries). This transformation has no offsets. Use its adjoint starting at $g=o^\circ$ and processing the calls in reverse order as in §2. With the new fields and coefficients the exact backward step is (5), with its last two terms replaced at a model call by
$$
                    h K^\top q-R\Pi_{V_0}q-\eta^\top H_o Kp .       \tag{10}
$$
Here $p=P h$ and $q=P(gy)$. At a fresh call (5) still omits them. In each step take the centered representative as before. The terminal squared norm is $\lambda_C^2$.

For verification use the calculation of [Pullback through a lazy training step](rate-split.md#pullback). The leading constraint shift on the private opposite list gives the term with $\eta$ in (5), together with
$$
                      \eta^\top(h K^\top p_o-H_o Kp).
$$
The public constraint gives $h K^\top\Pi_{V_0}q-R\Pi_{V_0}q$. In the shift from the leading orthogonal mean, $R_s'$ is already orthogonal in the population product to $V_0$, since $P R_s$ lies in the span of $p_o$ and (9) is accompanied by exact frame orthogonality. Thus the private part of this shift is the term involving $(g,yR_s')$ in (5). The rank factors give $h K^\top(q-\Pi_{V_0}q-p_o\eta)$, since a column $B$ is projected off the full $V$ giving
$$
           (g,y(B-V(V,B)))=[B,q-\Pi_{V_0}q-p_o\eta].
$$
The $p_o\eta$ terms cancel, leaving (10). The remaining variance shift is precisely the $z$ term in (5). These identities use the adjoint action on Gaussian scores, so sitewise constants disappear on centering.

For the provisional backward probe $q'$ of §3, $\|\Pi_{V_0}q'-q'\|_2\le 2 n^{-b_0}$ and $K^\top q'$ differs from its provisional reply by $O(n^{-b_0})$ by the same projection and agreement argument as for (8). The last correction of (10) has norm $\widetilde O(n^{-b_0+C a})$ by (7) for $p$ before relaxing to (9), (3) and the fixed polynomial envelopes. The map $g\mapsto P(gy)$ is a contraction from joint second norm by sitewise Cauchy–Schwarz. All other differences propagate with at most $\widetilde O(n^{C a})$ factors by the same local bounds used in §3. For products with private polynomials one may propagate the coefficient bounds on the pointwise differences times a fixed power of one plus the radius of the private arguments, increasing this power a fixed number of times before integrating. More explicitly $g$ at each stage is the centered evaluation of a fixed number of products and sums of earlier fields with coefficients formed by empirical products and the columns in (10). A difference at a local input, or in a coefficient, has a pointwise bound by its absolute difference times $n^{C a}$ and this polynomial in the private radius. Gaussian integration preserves the corresponding empirical second bound. For $K^\top q$ and $\Pi_{V_0}q$ use their bounded second-norm operators and their factorized maximum bounds. Thus the entire backward calculation differs from the provisional one by (7) with some fixed $C$, and hence by $o(1)$ from the unmodified one. We obtain a fixed positive lower bound on $\lambda_C^2$ by §2, so the required constraint and readout Schur complement bound follows by [nearly centered queries](rate-split.md#nearly-centered-queries).

Take the good public event to require only the final frame and factor sizes, the numerical and pivot guards on the recorded operations, (9), the envelope bounds and the lower variance bound just proved, all properties of the public history. Neither the unmodified comparison nor the unobserved product at a skip is conditioned on. We have proved the event has failure $\nu$.

### 6. Using the expansion, precision and advice

For a fixed $k$ choose $D$ beyond the required absolute error in (3) of [nearly centered queries](rate-split.md#nearly-centered-queries), allowing the factor $n^{-k-1}$ times the lower bound of [regular](../definitions/REGULAR.md). At each prospective terminal $b_0$ of (6), use that result with $\beta=b_0/2$ to fix the moment and small growth requirements $P_0,\zeta$. This gives a positive sufficient bound $f(b_0)$ for $a$ from (7)–(10) and the maximum and weighted envelope bounds. The finite tree in §3 supplies all these choices, and (1) with the chosen $\delta_k$ then ensures the initial frame bounds. All fixed higher moment bounds introduced here can be used on the same interval with upper endpoint chosen in §§1–2. There are no additional fixed margins involving $c_*$ at higher orders.

In the case $t_I\ge n^2 b/16$ use exactly the training input advice and completion of §5 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation) or [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md). The explainer copies each surviving random training input with a training child once by the edge scan, in first appearance order. The count is bounded by $t_T$ and by $O(n^2 b)=O(t_I)$, with the standard printer timeout test to allow sending whenever $t_I>t_T$ or the threshold is met. More precisely if the printer times out after the constant multiple of $1+t_T$ of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md), $t_I>t_T$ and the list may be sent even if ignored. Otherwise the threshold can be checked directly. The explainer thus uses $O(1+t_T)$ printing, $O(t_T)$ edges, $O(t_I)$ bits and no copies at zero cost of training. The estimator can regenerate all unpruned and pruned templates in $\widetilde O(n^2)$, locate the supplied bits and visible inputs at the boundary, and sample missing pruned training inputs independently. This restores the joint law of all training draws and the model.

For the analytic coupling use exact real Gaussian draws, supported on polynomial boxes up to $\nu$ failure. Couple the discrete draws by the quantile construction of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). The fixed trajectory and the canonical choices at ties in §1 give $\nu$ errors with failure $\nu$ in real replay from the restored draws. Use the threshold $\Delta=2^{-\lfloor b^{3/5}\rfloor}$ on comparison gaps as in §4 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation). The numerical replay errors $2^{-b+o(b)}$ on these operations are $o(\Delta)$. The compulsory frames have inverse bounds by powers of $n$, so arbitrary fixed inverse-polynomial accuracy suffices for subsequent operations. On good data one can construct the actual standard tables of (3) by taking the remaining block of the unscaled initial matrix and adding $H-Q_{V_0}H Q_{U_0}$ for an independent standard table $H$ per name. These are iid Gaussian tables conditional on the exact public history. The products with bounded-rank projections use a fixed number of matrix products with vectors and outer products. No decision of the public algorithm depends on these additional fillers.

For the comparisons in §3 use independent thresholds $n^{-\tau}(1+J/2^b)$ with $J$ uniform on $\{0,\ldots,2^b-1\}$. Conditional on earlier history, the probability of lying within $n^{-B}$ of a given residual norm is at most $2n^{\tau-B}+2^{-b}$. Thus all exact decisions agree with numerical ones up to any desired inverse-power failure by taking $B$ sufficiently large and computing the thresholds and norms to higher precision. A rational power can be approximated by ordinary integer bisection, as can all required square roots. The norm at zero may use a squared comparison or the elementary square root continuity bound. On all earlier agreements only fixed-depth products, inverse-polynomial pivot guards and polynomial-length sums enter the updates. Thus polynomially more accuracy of the local data suffices, by finite induction before using independence of the next threshold. The same holds after selection. Evaluate the Gaussian site integrals by [local computation](../theorems/LOCAL_COMPUTATION.md) on fixed expressions with arithmetically computed parameters. At each stage after private integration the resulting site and scalar quantities can be supplied as parameters at the next stage. No integral with a variable number of arguments is required.

Apply [nearly centered queries](rate-split.md#nearly-centered-queries) to the exact data and use its numerical estimates with these coupled values. In the original grid computation the fresh inference seed is independent of all the completed training and algorithm-side data. In the real computation its prescribed independent Gaussian counterpart gives the exact mean conditional on the history and realized tables. Since (8) is exact at the actual replies, the two outputs agree to the stated tolerances by the training and ordinary inference couplings. Conditional Jensen transfers the means, and comparing two independent inference draws transfers $V_n$. Hence (3) and its noise transfer there give (2) including clipped failures and final rounding. All coordinate and failure exponents can be chosen larger than the fixed absolute requirements, by polynomial error amplification on the good boxes followed by clipping on the output grid.

Total work and printing before the graph calculation are $\widetilde O(n^2)$. The graph, numerical, NAND and uniform printing bounds of [nearly centered queries](rate-split.md#nearly-centered-queries) give $\widetilde O(n^{2+\lceil k/2\rceil})$ for the entire estimator, including the fixed finite selection tree. Generate constants and prune as in §6 of [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion). Use the binary logarithm ceiling, capped integer products and sufficient fixed constant slack for the budget test. For sufficiently large budgets use this procedure ignoring surplus budget. Otherwise print one inference copy. This meets printing and edge bounds at all budgets. All assertions here use only fixed finite templates and fixed rational exponents and safety constants for the given program and order. In the conditional statement (1) they can simply be used at every large width, with bounded fallbacks away from these widths. At zero rate use the same calculation on the initial model with no training exposures except the initial constant directions, and with the well-conditioned untrained common history. The initialization comparison is exact up to the ordinary empirical errors. A zero step count can use the advice-free Theorem 22 directly.

### 7. The complementary circuit-size case

Use the replication lemma of [tied matrices and trained biases](observable-inputs.md#tied-matrices-and-trained-biases). If the **formal** clipped real inference depends on any model square matrix at even one width, then $t_I\ge n^2 b/16$ eventually. The lemma uses simultaneous replication of every site and scaled square matrix and zero diagonal of the matrix being varied. Thus the few surviving bits of one off-diagonal entry in the opposite case, the connected-image rounding argument of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md) and permutation symmetry would contradict the replicated gap.

If instead the clipped output is formally independent of the model square matrices, use [fresh matrix recovery](observable-inputs.md#fresh-matrix-recovery). We check that the interval endpoint can be taken independent of the order. The proof of that theorem needs full support for the limiting compactness argument, then uses only a **fixed finite prefix** of the moment and box conditions for positive private pivots and Schur complement. To choose the prefix, fix bounds on every empirical moment from §1 uniformly in the initial small interval and use positive frequencies for prescribed boxes given by, say, half the initialization probability of a smaller closed box strictly inside. These prospective frequencies need not be known to hold simultaneously for the trained law. Choose the completion rule in that proof and apply the compactness argument to the abstract moment and box restrictions, with the resulting modified bounds on **completed** words. The prefix forcing positive margins can be fixed independently of the desired absolute precision, since the Gram and Schur calculation is fixed. The unmodified and completed moments required at any higher fixed order already have constant bounds by §1 and the capped completion. In particular one may use the randomized completion there, with constants in its probability estimates independent of the prescribed failure exponent.

Now shrink $c_*$ once for this finite prefix. For each box, a positive fraction above the prospective frequency lies in the smaller box at initialization with failure $\nu$. The empirical squared displacement after training is $O(|c|^2)+\nu$. Choose it sufficiently small compared to the squared distance to the outside and the frequency slack. Thus all needed original frequencies hold and the completion proof applies. In the formal irrelevance argument one can retain the model square matrix words at their actual values for the rounded comparison until dropping them in real inference. The estimator needs no such words. It uses $\widetilde O(t_I)$ size and printing with no advice for any desired fixed absolute error, including the case with only fresh square matrices. The linear inference lower bound when needed follows from [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md) and [Terminal sums](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md#terminal-sums). Direct scalar terminal cases are as in the latter result.

These two alternatives are on the fixed template, with the same bound (2). Alternatively one may choose by $t_I$ at each width once the fixed small widths have been discarded. At the finitely many small widths use one inference copy, increasing the constant in (2) as allowed by positive $V_n$. This completes the proof. $\square$

<a id="nearly-centered-queries"></a>

## Half-budget contraction with small private means

A Gaussian history can leave model inputs with nonzero sitewise means. One should sometimes choose to leave them that way. This note proves the analytic criterion for doing so. It also allows a fixed number of public columns to be much bigger in maximum than in empirical second norm. The proof treats the test at both clipping boundaries and compares the accuracy to the **actual** inference noise.

Use the notation of [conditioned half budget](local-integrals.md#conditioned-half-budget), including $n=N$, $\epsilon=n^{-1/2}$, $L=1+\log n$, $[a,b]=a^\top b/n$, $(a,b)=n^{-1}\sum_i P_i(a_i b_i)$ with $P$ sitewise integration over independent private arguments, and $X(a)=\epsilon\sum_i(a_i-P_i a_i)$. List inner products are taken column by column. An estimate $\widetilde O$ allows fixed powers of $L$. Work conditional on fixed good public data $C$. All dimensions other than width, schedule lengths, and growth degrees below are fixed.

### 1. The criterion

Take the same public operators, frames and factorizations as in (1) there. Thus, in the orientation of a call,
$$
 W=K+\epsilon Q_{V_0}GQ_{U_0},\qquad K=\sum_\alpha B_\alpha A_\alpha^\top/n.
$$
Matrices of different names have independent standard Gaussian residual tables. At fresh square calls $K=0$, the frames are empty and the table is private. The empirical Grams of the deterministic frames are the identity. Use the same private input and readout hypotheses as there with the following specifications.

* Keep exact private input orthonormality for each name and side under $(\, ,\,)$ and $r_j=\sum_{l\perp j} h_l(h_j,y_l)$ as in (2) there. The $y_l$ are new independent standard Gaussian fields in the reference calculation. For a model call let $p_j=P h_j$. Require
$$
         [U_0,p_j]=0,\qquad \|p_j\|_{2,\mathrm{emp}}\le n^{-\beta}    \tag{1}
$$
for some fixed $\beta>0$, where $\|x\|_{2,\mathrm{emp}}^2=[x,x]$. There is no such requirement at fresh calls. The reference reply $R_j=r_j+y_j$ has **actual** meaning $W h_j-Kp_j$, using the correct orientation. As usual the true scalar must be given by the formulas at these actual arguments.
* Write $T=X(o)$, $S=s_C+\rho T$, $F=\psi(T)=(\mathrm{cl}(s_C+\rho T)-\mathrm{cl}(s_C))/\rho$ with $\rho=\epsilon$ or 1 and $\mathrm{cl}$ the clip to $[0,2]$. The real conditional mean to recover is $\mathrm{cl}(s_C)+\rho f_C(G)$, $f_C(G)=\mathbb E[F\mid C,G]$. Include all fixed coefficients needed for these fields in the public data. Assume polynomial growth and Lipschitz bounds on polynomial boxes for the actual computation in the underlying Gaussian draws. Numerical assumptions are stated at the end.
* Let $D_i\ge1$ be a common envelope for $h,o$, bounding their absolute values and Lipschitz constants on balls of radius $R$ in the reference arguments by $D_i(1+R)^B$ with fixed $B$. Let $E_i\ge1$ bound the absolute entries of the public frame and factor columns $U_0,V_0,A_\alpha,B_\alpha$ over all names and orientations. Require for a small $\zeta>0$ and sufficiently large fixed $P_0$,
$$
          \max_i(D_i+E_i)=\widetilde O(n^\zeta),\qquad
              \frac1n\sum_i D_i^{P_0} E_i^2=\widetilde O(1).         \tag{2}
$$
* Require the Schur complement lower bound of [conditioned half budget](local-integrals.md#conditioned-half-budget) with the constraints (4) below. That is, the conditional variance of the **Gaussian** score of $T$ given those linear constraints is at least an inverse polylogarithm. Equivalently the variance $\lambda_C^2$ in (7) below has this lower bound.

**Theorem.** Fix $k\ge0$ integral and $D>0$. For each $\beta>0$, it suffices to take $P_0$ large enough and $\zeta>0$ small enough in (2), depending on $k,D,\beta$ and the fixed sizes and growth bounds. They are independent of polylogarithmic factors in (2). Let
$$
        m_C=\mathbb E\psi(\lambda_C Z),\qquad
        v_C=\operatorname{Var}\psi(\lambda_C Z)
$$
for a standard normal $Z$. There is a calculation of $\widehat f_C$ on the actual Gaussian residual tables with conditional estimates
$$
\begin{split}
 \mathbb E_C (F-m_C)^2&=(1+o(1))v_C+O(n^{-D}),\\
 \mathbb E_C (f_C-m_C)^2&\le o(1)v_C+O(n^{-D}),\\
 \mathbb E_C (\widehat f_C-f_C)^2
             &\le\widetilde O(n^{-k-1})v_C+O(n^{-D}).               \tag{3}
\end{split}
$$
Here $\mathbb E_C$ integrates randomness remaining at $C$. All $o(1)$ estimates can be taken to be fixed inverse powers. With the local calculation assumptions at the end, the work, uniform printing and circuit cost after public preparation are $\widetilde O(n^{2+\lceil k/2\rceil})$. The coefficient tables alone take $\widetilde O(n)$ after preparation. Finite choices of branches with different fixed $\beta,\zeta,P_0$ are allowed. All conclusions are uniform within each set of hypotheses.

The main difference in the proof from the sitewise centered calculation is that **an uncharged leaf can survive**. The marked expansion, the analytic treatment of growing peaks, and the recursive Wick inversion all matter to the conclusion.

### 2. Exact constraints and concentration

Use $U=(U_0,H_s)$ and $V=(V_0,H_o)$, adjoining the earlier private inputs to the same matrix on the same and opposite sides respectively. Write $R_s,R_o,p_s,p_o$ for the corresponding lists of replies and means. The random-part replies $Y,Z$ on $U,V$ are zero on the frames and are $R_s-K(H_s-p_s), R_o-K^\top(H_o-p_o)$ on the private columns, with a zero deterministic term also for fresh queries. For the current query suppress its index. Put
$$
\begin{split}
 \Lambda&=[V,V],\quad a=[U,U]^{-1}[U,h],\quad
 h^\circ=h-Ua,\quad v=[h^\circ,h^\circ],\\
 u&=X(Vy),\quad w=\epsilon^{-1}\left([Z,h]+[V,K(h-p)]-[V,r]\right),\\
 w_{\rm frame}&=X(hK^\top V_0-V_0 r),\\
 w_{\rm private}&=X(R_o h-H_o r+h K^\top p_o-H_o Kp),\\
 b&=Q_V(Ya+K(h-p)),\qquad d=\epsilon V\Lambda^{-1}w+b .             \tag{4}
\end{split}
$$
The two formulas for the parts of $w$ are identities. Indeed $(H_o,r)=(R_o,h)$ by orthonormality and the definition of $r$. The last two mean terms cancel by transposition. Also $[V_0,Pr]=0$ by (1). Thus $w$ is **linear** in earlier scores, with zero constant. These formulas are obtained by using the adjusted replies of §1 in the conditioning calculation. See also [Pullback through a lazy training step](rate-split.md#pullback). Since $r$ is in the span of $V$ and $[Z,U]=[V,Y]$, the conditional law of the actual next answer is
$$
                     y=d+\sqrt v\, Q_V\xi,\qquad u=w               \tag{5}
$$
with a new independent standard normal $\xi$. This uses the Gaussian orthogonal complement as in [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md). Use true spans on rank failures. All calculations on the central regions below use well-conditioned inverses.

Collect the raw score coordinates $\mathcal X$ of [conditioned half budget](local-integrals.md#conditioned-half-budget) using (4), writing each random bracket as its reference value plus $\epsilon X$ of its site product. The reference Grams of $U,V$ are exactly identity and $(U,h)=0$. In $K(h-p)$ use $\epsilon X(A_\alpha h)$ on $B_\alpha$. The list of columns needed for $b$ consists of $V,R_s$ and $B_\alpha$, called $\mathcal R$ below. Include the needed inner products of these columns, the scores $X(y\mathcal R)$ and $z_j=X((y^2-1)/\sqrt2)$. Add $T$, all earlier scores and any intermediate coordinates needed to evaluate these expressions. Deterministic brackets are constants, never random scores. In particular every random score field can be taken to be a product of a bounded number of ordinary fields and **at most one** deterministic frame or factor. For $K^\top p_o$ and $Kp$ use the fixed factor lists with coefficients bounded by (1)–(2). This convention avoids a square of $E$ in any score. All the reference bracket coefficients and raw score covariances are polylogarithmically bounded, using (2) with large fixed $P_0$. All $r$ coefficients are bounded by Cauchy–Schwarz. We may use a common polynomial bound in the site-argument radius multiplied by $L^{O(1)}D_i^{O(1)}E_i$ for each score and its Lipschitz constant.

For good public data, couple the actual fields with independent reference ones by using $\xi$ as the corresponding $y$ of the reference at each step. With failures $O_q(n^{-q})$ for every fixed $q$, all raw scores are polylogarithmically bounded in both calculations and
$$
          |y_i-\xi_i|\le \epsilon L^{C}D_i^{C}E_i                  \tag{6}
$$
throughout, allowing constants and logarithmic powers depending on $q$. The exponents of $D_i$ needed in (6) are fixed independently of $q$. Here and below such probability estimates can use a $\log n$ Gaussian cutoff and extra logarithmic slack to hold simultaneously to every fixed power.

Here are the details. In the independent reference law truncate the private normals at $\log(n+1)$ times a fixed constant. The tails outside the boxes are negligible to every power, including for expectations of the polynomially bounded site products. The variance sums of the scores are polylogarithmic and every truncated summand after scaling is $\epsilon n^{C_0\zeta} L^{C}$ in magnitude. Take $\zeta$ small enough that this is at most $n^{-1/4}$. Bernstein's inequality gives the claim for the reference scores. If (6) holds for the past, the private variables still have polylogarithmic maxima by decreasing $\zeta$. Every earlier bracket changes from that reference realization by at most
$$
           \epsilon L^{C'} \frac1n\sum_i D_i^{C'} E_i^2
                     =\widetilde O(\epsilon)
$$
by the site Lipschitz bounds. This proves the actual score bound for these uses. In (4) the inverses are stable, $a,v-1$ are $\widetilde O(\epsilon)$, and $w$ is polylogarithmic. Coefficients of $b,d$ on $\mathcal R$ are $\widetilde O(\epsilon)$ by (4), including for the rank terms $K(h-p)$. The projection of $\xi$ on $V$ has coefficients of that order as well, since conditionally their covariance is $\Lambda^{-1}/n$. Now (5) proves (6) at this step. A finite induction suffices, increasing the exponents on $D$ a fixed number of times. This proves the assertion also for all final bracket uses.

### 3. A fixed Hermite cutoff

Apply [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) to the model calls. Use $h^\circ/\sqrt{nv}$ as unit input to the full table. Write $V_p=Q_{V_0}\operatorname{span}H_o$ for the span of the previous opposite private unit directions. From the lemma's padded response $\omega=Q_{V_p}G\widehat h+\Pi_{V_p}\xi_{\rm pad}$ on $\widehat h=h^\circ/\sqrt{nv}$ use $Q_V\omega=Q_V G\widehat h$, since $\operatorname{span}V=\operatorname{span}V_0\oplus V_p$. This discards both the public-frame part and the private padding, as required in (5). Thus one can realize these queries in that lemma's model. Simulate fresh matrices as part of the private seed. On a bad Gram, for example a least eigenvalue below $1/2$, or $v<1/2$, one may stop the bounded test and finish the schedule with dummy orthogonal directions. By §2 this has arbitrarily small inverse-power effect.

By (6) each actual query direction is within $\widetilde O(\epsilon)$ in Euclidean norm of the reference input divided by $\sqrt n$. For two independent simulations the reference overlap has mean $[p,p]\le n^{-2\beta}$ and deviation $\widetilde O(\epsilon)$ with the same failure estimates, by independent site pairs, (2) and the same truncated concentration. Hence (2) of that lemma holds at every fixed power, for example with $\gamma=\min(\beta,1/4)$. For the exceptional events use unit directions. The lemma applied to the bounded clipped output, after smoothing as in (8) of [conditioned half budget](local-integrals.md#conditioned-half-budget), gives a fixed Hermite cutoff $d_*$ in the residual tables with $L^2$ error $O(n^{-D-2})$ for $f_C$. Indeed the original actual computation has polynomial Lipschitz bounds on the Gaussian boxes, so a smoothing parameter $1-n^{-C_1}$ with $C_1$ sufficiently large gives this accuracy, absorbing the division by $\rho$. Use the original actual computation for the smoothing error and compare the stopped version by $L^2$ contraction.

We record the dependence of the cutoff here. The proof of [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) chooses the degree from the number of queries, the smoothing exponent, the target exponent and $\gamma$. In its induction to (5), one takes a small multiple of the moment order depending only on the previous cutoff factor and $\gamma$, and the powers lost in (9) and the final high-degree estimate depend on the resulting decay exponent and the fixed simulation dimensions and smoothing power. Multiplicative moment constants affect the final constants, not this choice of degree. In particular, for fixed $\beta$ the degree is fixed **before** further decreasing $\zeta$ or increasing $P_0$. All Gaussian-box Lipschitz exponents for the actual program can use coarse bounds valid for $\zeta\le1$.

### 4. One-run expansion to prescribed absolute accuracy

Use the tests $F-m_C$ and $(F-m_C)^2$. Both are functions only of $T$. For each model degree $e\le d_*$ use ordered tuples of $e$ entries with repetitions. As in (13)–(14) of [conditioned half budget](local-integrals.md#conditioned-half-budget) the mean increment of the Gaussian table and its covariance decrement are, in the orientation at that query,
$$
 \Delta_{ij}=\epsilon(y-d)_i h^\circ_j/v,\qquad
 \Omega_{ij,i'j'}=\epsilon^2(\mathbf1_{i=i'}-(\Pi_V)_{ii'})
                                      h_j^\circ h_{j'}^\circ/v .
$$
The conditional generating function for Wick coefficients is unchanged, since the adjusted answers correspond to the same observation of the random part. Use its ordered derivative allocation to singleton and paired positions at calls. Fresh calls make no direct allocation. For the squared test only the unmarked expectation is needed.

Extract $\epsilon^e$ from all positions. The other factors in the resulting marked expectations are regular functions of the brackets, explicit powers of $\epsilon$ and site marks. In detail put $h^\circ/\sqrt v$ on each input, $(y-d)/\sqrt v$ on singleton outputs, and $-\mathbf1_{i=i'}+(\Pi_V)_{ii'}$ on the two outputs of a covariance pair. Inverses and square roots operate near identity and one. Every mark comes from an ordinary input, a response, an innovation, or a single deterministic column. In particular $d$ is a sum of such columns with regular bracket coefficients, using $\epsilon w$ from (4). Work with the fixed smooth score cutoff of radius $L^{C_2}$, equal to one at half-radius. Choose $C_2$ sufficiently large for the preceding concentration and all Gaussian tails below. On its complement bound the original expectation with the Wick product by Cauchy–Schwarz, using its fixed Gaussian moments and polynomial output bound. The cutoff is transcript measurable.

Use the perturbed process and likelihood (9) of [conditioned half budget](local-integrals.md#conditioned-half-budget), with (4) as the definition on the perturbed past. More explicitly, at each call add $\epsilon V\Lambda^{-1}\delta\eta$ to the right side of (5), with independent standard normal vector $\eta$ of the requisite bounded dimension. Use guards on the Grams and $v$ as there. On the concentration event with bounded innovations the change of any marked expectation with cutoff under this coupling is bounded by $n^{C_3}\delta$, using the fixed polynomial bounds on all actual formulas, the bounded inverses inside the guards and the Lipschitz readout. On the complement all fields of the guarded recursion and marked factors have polynomial moments and the failures can be taken arbitrarily small. The derivatives of the cutoff are bounded. Hence choose $\delta=n^{-C_4}$ to get any required fixed absolute accuracy. This choice is independent of any later series lengths. The likelihood on the cutoff support, relative to the independent reference law, is the product over calls of
$$
 \frac{\phi_{\delta^2 I}(u-w)}{\phi_\Lambda(u)}
 \exp\left\{-\frac{n-a_V}{2}\log v+
 \frac{1-v^{-1}}{2}\left(n+\sqrt{2n}\,z_j-u^\top\Lambda^{-1}u\right)
                  +\frac{b^\top y-\|b\|^2/2}{v}\right\},
$$
where $a_V$ counts columns of $V$. This follows by splitting the reference response into $u$ and its independent complement. The perturbation gives the indicated normal law for $u$ and conditional law of mean $b$ and covariance $vI$ on the complement. The formula for $w$ on earlier raw scores is affine even on this perturbed process.

To specify the Gaussian integral, write $\Sigma$ for the raw score covariance and let $X^*$ be a centered Gaussian score vector with this covariance. Use $x$ for the raw score argument. Let
$$
 \mathcal R_\perp=\mathcal R-V(V,\mathcal R),\qquad
 \Gamma=(\mathcal R_\perp,\mathcal R_\perp),\quad
 \tau=X(y\mathcal R_\perp),\qquad v_1=X(h^2).
$$
Write $\theta$ for the linear form putting $X(H_s h)$ on $R_s$, $X(A_\alpha h)$ on $B_\alpha$ and zero elsewhere in $\mathcal R$. As a linear combination of these columns $b=\epsilon\mathcal R_\perp\theta+O_{\rm coef}(\epsilon^2 L^{C})$ on the score window. Indeed $K(H_s-p_s)$ has coefficients starting at order $\epsilon$ and the same-side multipliers start at order $\epsilon$. Also $v=1+\epsilon v_1+O(\epsilon^2 L^C)$. The reference score covariance of the blocks $u,\tau,z_j$ is $\operatorname{diag}(I,\Gamma,1)$ and these blocks are orthogonal to earlier scores by independence of $y$. All these assertions use full (possibly noncentered) reference products for the columns, since $y$ is a new centered normal. Form $\tau$ using the same linear combinations of product scores as in $b^\top y$, including away from their support.

As in (11)–(12) of [conditioned half budget](local-integrals.md#conditioned-half-budget), deleting the narrow numerator gives the leading factor per call
$$
 U_j=\phi_I(u)^{-1}\exp\left\{\theta^\top\tau-\theta^\top\Gamma\theta/2
                                 +v_1z_j/\sqrt2-v_1^2/4\right\}.
$$
With the constraints evaluated at $u=w$, the integral against the product of these leading factors is the law obtained by starting at $X^*$ and updating **all** coordinates in chronological order by
$$
 x\leftarrow x+\operatorname{Cov}(X^*,u)(w(x)-u(x))
             +\operatorname{Cov}(X^*,\tau)\theta(x)
             +\operatorname{Cov}(X^*,z_j)v_1(x)/\sqrt2.             \tag{7}
$$
Solving in orthogonal Gaussian coordinates eliminates the $u$ blocks with unit triangular Jacobian. Their densities cancel against $\phi_I(u)^{-1}$. The other exponentials translate orthogonal standard Gaussians in successive free blocks. This proves the identity also for singular $\Gamma$, including the unit total mass. Let $\lambda_C^2$ be the variance of $T$ in this law. It has a polylogarithmic upper bound. The constraint covariance is bounded below by an inverse polylogarithm, since its restriction to the orthonormal $u$ coordinates is block unit triangular with polylogarithmic entries in fixed dimension. In the underlying standard Gaussian space, solving $u=D_0 x_{\rm free}$ uses a polylogarithmically bounded matrix. Gaussian conditioning at these constraints gives free covariance $(I+D_0^\top D_0)^{-1}$, whereas (7) acts on the free variables by a unit triangular map with polylogarithmic norm and inverse, taking the orthogonal remainder first. These facts prove the variance equivalence in §1, without any other spectral lower bound. In particular the covariance on the constraints and $T$ has inverse of polylogarithmic magnitude.

For clarity we justify the series and the absolute error on this enlarged window.

1. Use [tilted site expansion](local-integrals.md#tilted-site-expansion) with rough coordinates $Mx=((u-w)_j,T)$, taking for $H$ the narrow Gaussian densities times the unchanged centered or squared test with a smooth compact cutoff on a larger box. The site score and mark bounds hold with exponent $C_5\zeta$ by §2. The smooth factor contains the score cutoff, regular bracket coefficients and the likelihood with all narrow numerators deleted. Each ratio of a deleted-numerator factor to $U_j$ admits the power series with polynomial score coefficients and remainder $\widetilde O(\epsilon^{J+1})$ through every fixed $J$, also after any fixed derivatives on the window. This follows by the expansions of $b,v$ above and $-\tfrac n2(\log v-1+v^{-1})=-n(v-1)^2/4+O(n|v-1|^3)$, taking two extra orders in the logarithm. In particular no negative powers remain. The full coefficients of the expansion are polylogarithmically bounded before inserting the site cumulants. The orthogonality of the blocks proves hypothesis (2) of that lemma by its final paragraph, with $B_W=0$ and the prescribed $\ell$. This avoids an assumption of polynomial size of the likelihood on the enlarged window.
2. Apply (3) there. Its series length can be chosen independently of sufficiently small $\zeta$ and of $P_0$ beyond the fixed bounds needed thus far. Indeed all polynomial growth exponents, the power in the Lipschitz bound on $H$, the number of marks and the target absolute precision can be fixed first. By (9) there replace narrow densities by evaluation at zero constraints in the resulting Gaussian derivatives. The per-derivative cost is $\widetilde O(\delta)$, since $m_C,\lambda_C$ and the test on that box are polylogarithmically bounded. For $m$ local marks the factors $\epsilon^j C_j$ of that lemma cost at most $\widetilde O(n^{m C_5\zeta})$ for every fixed auxiliary truncation, using $3C_5\zeta<1/2$. Thus one can first fix $C_4$ with this loss allowed.
3. By (4) of [partial smoothing](local-integrals.md#partial-smoothing) the derivatives have now acted only on the smooth part and on the marginal Gaussian density. This supplies polynomials in the raw scores and the inverse of $M\Sigma M^\top$. Derivatives of the $U_j$ likewise give polynomial factors times $U_j$. Expand the remaining regular factors as above to sufficiently high fixed order. Integrate against (7). It has mass one and polylogarithmically bounded variances, so all these Taylor remainders cost their stated bounds times polylogarithms and the preceding fixed mark loss. By taking the score window with sufficient logarithmic slack the omitted Gaussian tails and all derivatives on the cutoff have arbitrarily small inverse-power cost. This works after any fixed number of derivatives because a fixed polynomial in the transformed scores has polylogarithmically bounded moments. At this stage one can use **one common total order** for the finite series in $\epsilon$, retaining every lower term. Indeed there are at most $m$ local mark factors, a tilted cumulant coefficient of order $j$ adds $j$ score factors and an ordinary cumulant of order $j+2$ costs $j$ powers of $\epsilon$. Thus at total order $j$ the bounds beyond polylogarithms are at most $n^{C_6(m+3j+1)\zeta}$, with a fixed $C_6$ from the elementary site bound. The coefficients of ordinary averages and the local marked coefficients obey this joint bound just by taking maxima. Taking $\zeta$ sufficiently small, all orders above a sufficiently large common constant have the desired decay. Start the site and regular factor expansions at least that far. Larger fixed truncations in the absolute approximation do not force a new increase in the desired order.

This gives a finite collection of polynomials integrated against (7) times the unchanged test. For the unmarked centered test at order zero the integral is zero. For the square it is $v_C$. For the centered test each polynomial integral with polylogarithmically bounded coefficients has magnitude $\widetilde O(\sqrt{v_C})$ by Cauchy–Schwarz. This estimate applies **before** multiplying the marked and averaged site cumulants. For the square the bound is $\widetilde O(v_C)+O(n^{-D'})$ for any fixed $D'$ by restricting the transformed Gaussian to a larger polylogarithmic box and estimating its tails. No division by $v_C$ occurs. The same proof bounds the numerical error budget by choosing sufficiently many orders for an absolute error, then using these relative bounds at each individual intervening order.

In particular every positive order in the unmarked calculation costs a fixed inverse power beyond the displayed relative bounds, by choosing $\zeta$ small enough that $C_6(3j+1)\zeta\le j/4$ for $j\ge1$. This proves the first line of (3) and its unmarked contribution to the second line. Use $D'$ with slack for all finite losses. For each ordered coefficient take absolute errors $O(n^{-D-2d_*-4})$ or smaller. Since there are $O(n^{2e})$ ordered tuples and the squared norm of the Hermite error is bounded by their squared coefficient sum divided by $e!$, the total absolute errors are sufficient for (3). These counts are for estimation of errors. The computation never iterates over all tuples.

### 5. The local rule with a mean

For a positive Hermite degree $e$ draw an edge for each ordered entry of a Gaussian matrix. Give the two ends their input and output roles at the assigned query, allowing the transpose. Use the following order bookkeeping after the common $\epsilon^e$ has been extracted.

* In $h^\circ/\sqrt v$ and $(y-d)/\sqrt v$ use the leading marks $h,y$ or a positive-order correction. Charge the order of that correction to the corresponding end, even if only the scalar factor $v^{-1/2}$ is corrected. The mark in a correction can contain **at most one** deterministic column by §4.
* For a covariance pair a negative identity joins the two output labels and leaves no mark at their joined vertex. A projection $\epsilon^2 V\Lambda^{-1}V^\top$ gives one order to each output end, with separate marks given by columns of $V$. Leave the inverse as a global bracket coefficient.
* Use the partitions of the marks in (1) of [partial smoothing](local-integrals.md#partial-smoothing). Within each block identify all its labels, and charge its tilted cumulant order to that vertex. At order one this operation can supply at most one deterministic column, from **one** score. Different blocks have unrestricted labels, even when the summation assigns them the same site. Other series orders are nonnegative and can be left global.

Call a vertex charged if its assigned total is positive. At an uncharged vertex containing an output take the latest output time there. If no input is strictly later then the latest innovation $y$ is independent of the other fields there except copies of this same innovation. The zero-order cumulant vanishes except for a vertex consisting of exactly two such outputs, in which case it equals one. Toggle that pair with the negative identity of the same call. The input factors, all their corrections, the other blocks and all global expressions are identical under the toggle, by the common square-root factorization. Use the first offending vertex in a fixed order of the incidences to make the toggles disjoint. Identity-pair vertices are themselves toggled back by this rule. This is an identity prior to any graph truncation. In particular it survives summation over coincidences of labels from different blocks. It is the output part of the cancellation in [observable adjoints](adjoints.md#observable-adjoints).

Consequently each uncharged output vertex leads to an input of a strictly later call at that vertex. Following that edge repeatedly must reach a charged vertex. Every connected component contains at least one charge. An uncharged leaf is necessarily an input, and its entire unary weight is the corresponding $p_j=P h_j$. In particular it is small by (1), since only model queries supply such edges.

The remaining sums thus have the form
$$
  \epsilon^{e+j} A\sum_{\lambda:V\to[n]}
       \prod_{x\in V} w_x(\lambda(x))
        :\!\prod_{a} G^{(m_a)}_{\lambda(s_a)\lambda(t_a)}\!: ,
         \qquad j\ge t,                                             \tag{8}
$$
where $t$ is the component count. There are no isolates. The ordered indices of each entry determine the orientation in (8), distinct from its query roles. We give two bounds.

**Strict inequality $j>t$.** Retain $t$ powers in the normalization. All the remaining $\epsilon^{j-t}$ can be used to bound the coefficients by maxima. After the finite series lengths are fixed in §4, choose $\zeta$ small enough that the total cost $n^{C_6(m+3j+1)\zeta}$ there is at most $n^{1/4}$ for every retained order and mark list. Thus after spending the spare powers, all unary weights can be taken to have polylogarithmic maxima, and the scalar multiplier is at most $\widetilde O(n^{-1/4}\sqrt{v_C})$. This is an analytic estimate, for instance by dividing each unary weight by its known envelope and moving that envelope into the scalar. No division by the readout variance is used.

**Equality $j=t$.** Every component has exactly one charge of order one, and there are no positive global orders. In particular no higher averaged cumulants enter. Each such order can insert at most one deterministic column by the three rules above. Zero-order reference moments after grouping are bounded by fixed products of ordinary growth factors, and the first tilted order uses one score with its stated envelope. Hence in each component at most one vertex has the extra factor $E_i$. The ordinary factors at a vertex are bounded by $L^{C}D_i^{C}$, with $C$ fixed after choosing the degree. The scalar multiplier is $\widetilde O(\sqrt{v_C})$. For any merger of any subset of vertices, the product of **all** their ordinary bounds has empirical second norm $\widetilde O(1)$, also after multiplication by a single $E$. This follows on taking $P_0$ large enough in (2). The property includes products in all further quotients since the original vertices are merely grouped.

### 6. Norm, work and dependence of constants

Write $v$ for the number of vertices here. After the coefficient estimates in §5, the fixed even moments of (8) have roots bounded by $\widetilde O(\epsilon^{e-v+t}\sqrt{v_C})$, by (3) of [recursive wick contraction](contractions.md#recursive-wick-contraction), since its norm calculation uses only the individual empirical second norms. In the strict case there is an extra $n^{-1/4}$. In the equality case $e-v+t=0$ requires that all components be trees. Each has at least two leaves since it has an edge. Some leaf in each is uncharged, hence its empirical second norm is at most $n^{-\beta}$. Use this in the original sum of squared coefficients, whose different vertex sums separate. Thus every positive-degree term gains a fixed inverse power times $\sqrt{v_C}$. With §3 and the absolute errors of §4 this proves the second line of (3).

The recursive calculation of [recursive wick contraction](contractions.md#recursive-wick-contraction) applies to all these terms with exponent $h=t$. For the equality case we detail why its proof under a maximum bound for ordinary weights remains valid under the product property proved in §5. Bound ordinary factors pointwise by their ordinary envelopes, and keep a record of single $E$ factors. In a surviving component spend $\epsilon$ per extra $E$ beyond the first by $E_i\le\sqrt n\,\|E\|_{2,\mathrm{emp}}$. The residual vertex bounds are products of original ordinary factors and possibly the one remaining $E$. Therefore their empirical second norms have the required bounds. At an isolate extract $n$ and handle up to two $E$ by Cauchy–Schwarz, putting all ordinary factors on one side of the inequality, again by the product property. The remaining $E$ cost $\epsilon^{-1}$ each. Thus a cluster with $l$ original components and $a\ge1$ surviving components in a step of the recursion spends at most $l-1$ powers. With $a=0$ the cost is at most $(l-2)_+$. This is exactly the count used in that theorem. The property persists for subsequent quotients because the envelopes already paid for have become polylogarithmic and the ordinary factors used in different surviving vertices are disjoint sublists. The isolate scalar exception for a connected calculation is evaluated exactly. In the strict case ordinary maxima already suffice.

Consequently each (8) has an ordinary contraction approximation costing $O(n^{2+\lceil k/2\rceil})$ arithmetic with error $\widetilde O(\epsilon^{k+1}\sqrt{v_C})$ in conditional second norm. This proves the last line of (3). In particular for $k=0$ tree calculations can still be needed. A small nonzero $p_j$ alone does not imply a power as good as $\epsilon$ for their contribution if they were all omitted.

The numerical hypotheses are those of the uniform implementation criterion in [conditioned half budget](local-integrals.md#conditioned-half-budget). Given the prepared data, require inverse-polynomial accuracy of arbitrary fixed order in the fixed site integrations in polylogarithmic work each, including printing, and polynomial sensitivity. For the piecewise polynomial continuous private formulas these follow by [local computation](../theorems/LOCAL_COMPUTATION.md). All coefficient calculations require only fixed-dimensional arithmetic on the local and averaged moment lists, the marginal inverses just bounded and the Gaussian pairings for (7). Condition on $T$ in this Gaussian to integrate a univariate polynomial against $\psi$ or its square by the same local method. No inverse of a nuisance covariance or $v_C$ is used. The explicit cutoffs, exponential tilts, small likelihood widths and growth bounds are used in the proof only. The number of patterns is fixed. Their tables are generated in $\widetilde O(n)$ after public preparation, and the recursive contraction uses only fixed stages of arithmetic and polynomial-length sums with fixed index formulas. On polynomial Gaussian boxes polynomial amplification of errors follows at every stage. Guards, precision, clipping and circuit printing are therefore as in that criterion. Outside the boxes use clipping and the Gaussian tail bound.

All exponent choices are finite. Choose the desired absolute errors including the Hermite tail first. The overlap proof uses only fixed lower-order envelope moments and smallness of $\zeta$ depending on the program. Its cutoff is fixed by §3 for the given $\beta$. Now take the absolute per-entry errors, perturbation precision and expansion lengths of §4 using coarse exponents, then decrease $\zeta$ and increase $P_0$ for §5. The windows can be enlarged by logarithmic powers after all these choices. This proves the stated order of quantifiers and the theorem. $\square$

### Noise transfer

Subtracting the second expectation from the first in (3) gives
$$
              \mathbb E_C\operatorname{Var}(F\mid C,G)
                   =(1+o(1))v_C+O(n^{-D}).
$$
Thus if the public preparation, coupling and inference size conditions at the end of [conditioned half budget](local-integrals.md#conditioned-half-budget) hold and the original program is [regular](../definitions/REGULAR.md), the result is the claimed half-budget order-$k$ guarantee. Average the displayed variance multiplied by $\rho^2$, use the coupling with two independent fresh seeds, and absorb the absolute slack using regularity. The squared error then follows from the last line of (3) by the mean coupling. In particular the event of good public data must be measurable in those data. One can bound its probability using a larger space with actual matrices and earlier latent computations, provided the inequalities used in the conditional theorem itself are stated on the public variables alone.

<a id="pullback"></a>

## Pullback through a lazy training step

The pullback for [appending public queries](lazy-training.md#appending-public-queries) has an extra term relative to (5) of [observable adjoints](adjoints.md#observable-adjoints).

### Appending forward inputs

The theorem including the newly appended fresh data and matrix names follows as written. The following points use [lazy gaussian fields](training-fields.md#lazy-gaussian-fields) and [lazy transversality](training-fields.md#lazy-transversality).

* Extra unused state entries have zero update. New constant-input hats are included once and independent of the old variables if their names are new. The single-pass density uses a marginal law with no conditioning on the training queries. The old-hat gain under translation survives since the current maps are continuous tame, all current hats and seeds stay fixed and the state change, old prediction and rank-update terms have a factor $c$.
* In the projection off $E_{\rm loc}$ the test is on a generic bounded **single-pass** open set with derivative separated from zero. Every other step's test has a gap away from zero except on a set of arbitrarily small probability, by marginal convergence. Taking this latter probability smaller than the former gives the needed joint points without an independence claim.
* To test $E_{\rm loc}\ominus E$, the crossing extension must keep earlier steps and the old-step state fixed before thickening. This holds with the marginal construction in LAZY_TRANSVERSALITY. The full lift has bounded norm by taking the minimum-norm preimage of the prescribed marginal tuple. Subsequent ties are harmless after thickening since later coefficients are already bounded and all branch extensions have bounded values there. The crossing limit in $E_{\rm loc}$ is independent of the possibly jumping reverse replies. One may pass to further subsequences independently for each crossing as the coefficient limit is fixed.
* Variation (9) in the preceding step kills all earlier terms in the selected orientation exactly. Later derivatives in primitives are $O(c)$ because the first affected state changes by $-c\nabla F_u$ and subsequent state updates have bounded derivatives on the bounded charts. The $E$-coefficients need a common smooth state ball for their finitely many basis representatives. The stated refinement supplies it.
* The synchronized-diagonal identity is used only after the limiting terminal combination has become independent of terminal data and replies. The remaining identity extends from almost every training point to the strict relative support by continuity there. Thus every strict single-pass assignment is tested, and the final variation is legitimate. The $r=1$ and empty $X$ cases specialize without a new argument.

### Single-pass comparison at initialization

At zero rate first use fixed population coefficients throughout the reference calculations. Ignore all training observations, using only model site variables, two constant-direction answers per model and pure common calls. These have full joint support. Orthogonalize each later public mean and each backward probe against this public list only. At positive pivot a raw response enlarges the support by a real coordinate via Gaussian conditioning with fixed positive variance. At zero pivot the input reassembles identically on all public coordinates by continuity of integration and full support. This is the zero-hidden-frame case of [transverse training](adjoints.md#transverse-training).

Each genuine private pivot is positive as in the corollary to APPENDING_PUBLIC_QUERIES. At a model call with input $f$, zero residual makes a fixed same-side combination of raw private inputs a public function on all assignments by full support and continuity, since the previous centered inputs were obtained by invertible triangular transformations. At fixed public coordinates, previous private raw replies range over every assignment by the nonzero triangular pivots. The combination therefore depends only on state and common replies, since raw formal inputs have no extra public arguments at fixed primitive private data and replies. This contradicts (7) of [variational reduction](training-fields.md#variational-reduction). At a fresh call a dependence is a formal zero directly. A fresh constant query is uncentered.

A zero limiting Schur complement would express the centered summand as a linear combination of centered private-private and public-private transpose identities on the entire support. Use the fixed limiting coefficients in a true inference on **any** model and width. The retained inputs reassemble algebraically, even for arbitrary actual responses, and the zero public pivots reassemble by the pointwise identities. Every uncentered constraint sums to zero by transposition. Thus the scalar equals the sum of public remainders after subtracting the uncentered combination, independent of fresh inputs. This contradicts regularity by real coupling. The limiting tilted variance at initialization is positive by the triangular comparison and pullback in OBSERVABLE_ADJOINTS.

To compare empirical coefficients at initialization one need not normalize small public pivots. Evaluate each proposed public product directly, using limiting constants in one computation and empirical private moments in the other. The former has the untrained public law just described, including identical zero-pivot reassemblies. The empirical averages of tame tests converge, so the private coefficients converge with fixed positive pivots. Propagate differences at public products by bounded operator norms in empirical second norm and interpolate with higher moments for the next tame step. Higher moments and polylogarithmic maxima for the empirical version are supplied by §3 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation), including backward probes as further tame products. This also transfers to the trained comparison for the unmodified empirical calculation.

### Exact reference after adaptive observation

Let $P$ denote sitewise reference expectation and $(a,b)$ the average of $P(ab)$ over sites. Take the final public frames $U_0,V_0$ and operator $K$ with $W=K+\epsilon Q_{V_0}GQ_{U_0}$. In the new reference let $p=P h$ for a private input and write $R=r+y$ for the corresponding adjusted reply, where the actual interpretation at model calls is $R=W h-Kp$. The decomposition

$$
    f=\Pi_{U_0}\mu+\sum_{l\le j}c_l h_l,\quad
    \mu=Pf=\Pi_{U_0}\mu+\sum_{l\le j}c_l p_l,\qquad
    W f=K\mu+\sum_{l\le j}c_l R_l
$$

is exact for all actual private assignments, since $W$ equals $K$ on the frame. By construction $p_l\perp U_0$ and the $h_l$ are orthonormal in the joint empirical reference norm. In particular $V=(V_0,H_o)$ and $U=(U_0,H_s)$ have exactly identity reference Gram, and $r=H_o m$ with $m=(h,y_o)$.

At a new call, with the notation of (4) of [conditioned half budget](local-integrals.md#conditioned-half-budget), use $Y_l=R_l-K(h_l-p_l)$ on private same-side positions and its transpose counterpart for $Z_l$. The replacements for $w,b$ are exactly

$$
   w=\epsilon^{-1}\big([Z,h]+[V,K(h-p)]-[V,r]\big),\qquad
   b=Q_V(Ya+K(h-p)).
$$

The opposite-private entries of $w$ equal

$$
                  X(R_o h-H_o r+h K^\top p_o-H_o Kp),
                  \qquad p_o=P H_o.                                  \tag{1}
$$

Products with lists are sitewise. Reference means of the first two terms cancel because $r_o$ is in the earlier same-side span and the $h$ are orthonormal. The last two cancel by transposition. On the public frame the entries are $X(hK^\top V_0 - V_0 r)$ since $Pr$ is orthogonal to $V_0$. Thus all constraints remain centered with zero offsets. The difference $K(h_l-p_l)$ in an earlier random reply has no order-zero coefficient and $K(h-p)$ has leading coefficients $\epsilon X(A_\alpha h)$ on the $B_\alpha$ columns of $K$.

### Exact new pullback

Use $(g,yH_o)=\eta^\top$, $q=P(gy)$, $z=(y^2-1)/\sqrt 2$ and $R_s'=R_s-H_o(H_o,R_s)$. In a pullback step (12) of CONDITIONED_HALF_BUDGET the score $X^*_g$ becomes

$$
\begin{split}
 X_g^*
 &+\eta^\top X^*_{R_o h-H_o r-yH_o}
   +(g,yR_s')X^*_{H_s h} +(g,z)X^*_{h^2}/\sqrt2\\
 &+X^*_{h K^\top q-R\Pi_{V_0}q}
   -\eta^\top X^*_{H_o Kp}.                                          \tag{2}
\end{split}
$$

At a fresh query omit the second line. Relative to the orthonormal centered case only the **last term** is new. Here and in the first line contractions over lists are understood.

To see this, first note $P R_s$ belongs to the span of $p_o$, since each earlier same-side $r_l$ is a combination of earlier opposite inputs. Thus $\Pi_{V_0}P R_s=0$ and $R_s'$ is **already** projected off the full reference $V$. The private constraints from (1) contribute both corrections there, contracted with $\eta$. The public constraint contributes $X^*_{hK^\top\Pi_{V_0}q-R\Pi_{V_0}q}$. For any $BA^\top/n$ of $K$, the orthogonal-mean translation multiplies $X^*_{Ah}$ by

$$
      (g,y(B-V(V,B)))=[B,q-\Pi_{V_0}q-p_o\eta].
$$

Summing these terms yields $X^*_{hK^\top(q-\Pi_{V_0}q-p_o\eta)}$. The $-p_o\eta$ term cancels the $hK^\top p_o$ term from (1). This proves (2), including simultaneous reuse in both orientations. In general the remaining correction cannot be dropped merely because $p\perp U_0$, since $K$ can act off both frames.

### Quantitative use

Choose a finite tree of threshold exponents as in §2 of LAZY_HALF_PLAN. For a branch let $a$ bound accepted-pivot exponents from above and $b_0$ skipped-residual exponents from below, with $a$ sufficiently small relative to $b_0$ and the finitely many requested moment orders. Constant-factor tests allow deterministic slack in both exponents. Every skipped true response would differ by at most $\widetilde O(n^{-b_0})$ in maximum, with arbitrarily high probability, since the proposed input uses only earlier public data. In proving this event one must leave the future residual table unconditioned. In the actual conditioning expose just the accepted probes. The final $K$ differs from the earlier provisional $K$ on a skipped direction by $O(n^{-b_0})$ in empirical norm by equality on the earlier frame and bounded operator norms. The final projection misses such an input by at most $O(n^{-b_0})$, by monotonicity. Both statements hold exactly with zero discrepancy on accepted probes. They apply also in the opposite orientation.

On numerical guards each private normalization has fixed slack by comparison to the unmodified reference. At each provisional step the fields and the fixed coefficients in the site formulas have maxima bounded by $n^{Ca}$ times a fixed polynomial in private normals. Indeed the earlier normalized empirical frames and responses have this bound by induction, dividing at most by $n^{-a}$ per accepted pivot up to fixed slack. New Gaussian innovations have polylogarithmic maxima. The finite-rank operations cost fixed powers of these bounds. The unmodified reference has only polylogarithmic envelopes. Thus an empirical $L^2$ error $n^{-b_0+Ca}$ in any fixed list of local parameters propagates through a tame step with an additional $n^{C'a}$ cost, using fixed Gaussian moments. At a matrix product use its bounded operator norm, then add the skip error. This gives the stated closeness for every provisional parameter and, by the preceding final-projection estimates and induction, for every final parameter as well. In particular $\|p_j\|_{2,\rm emp}\le n^{-b_0+Ca}$ for each model query.

To transfer growth and Lipschitz bounds use polynomial envelopes of the actual input parameters of each local formula. These too differ from the unmodified envelopes by $n^{-b_0+Ca}$ in empirical second norm, after enlarging $C$. This avoids inferring Lipschitz bounds from integrated closeness of the **values** of two functions. Interpolation by the maximal bound gives any needed fixed empirical powers and weighted averages with one squared deterministic frame or operator column by paying at most $n^{C'a}$ on the difference. In the unchanged part use the polylogarithmic envelope together with the empirical second norm of that column.

Apply (2) in reverse order. For each provisional backward probe $q^*$ its projected value differs from $q^*$ by $O(n^{-b_0})$ and $K^\top q^*$ differs from its provisional reply by the same empirical bound. The pullback error at a step therefore costs at most $n^{Ca}$ times the accumulated empirical second error plus $n^{-b_0+Ca}$. In detail $P(gy)$ is a contraction from joint empirical second norm to empirical second norm by sitewise Cauchy–Schwarz. The new correction in (2) has norm at most $n^{Ca}\|Kp\|_{2,\rm emp}$. Scalar contractions and products with other factors preserve this form by the envelopes and Hölder or polynomial bounds in private normals. For the latter one may keep a fixed power of $1+\|\text{private normals}\|$ as a weight in all error norms, choosing larger powers earlier along this finite induction. Equivalently use the same coefficient-envelope comparison throughout the pullback. Thus the final field and unmodified field differ by $o(1)$ in joint empirical second norm. The tilted variance has a positive limiting lower bound. Under the polylogarithmic covariance bounds the Schur complement follows by the triangular comparison as in CONDITIONED_HALF_BUDGET.

The comparison shows that the desired inequalities, expressed purely on the actual final public data, have high probability. These final inequalities can be taken as the good conditioning event, with no reference to tests on the unobserved residual table.

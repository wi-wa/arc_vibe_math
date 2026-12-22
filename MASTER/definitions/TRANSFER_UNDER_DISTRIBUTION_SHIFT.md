# Transfer under distribution shift

The main question concerns **trained weights**. After at least one update, how much can a compiler learn from the visible weights alone that lets it answer a new distribution query in a few passes? The default is weights-only transfer with a short decoder. We use initialization as a control and also report results with a larger decoder budget.

## Environment experiment

For a [[STAGED_PROCESS|staged process]], let $P_N$ be the reference law of the fresh inference tape, uniform on its bits. Write $F_W(X)$ for the output at trained model $W$ and fresh input $X$. An experiment consists of a public law $\nu_N$ of a description $Y$ and a public family of conditional input laws $Q_{N,y}$ with
$$
             \mathbb E_{Y\sim\nu_N} Q_{N,Y}=P_N .
$$
Specify the encoding of $Y$, its length and the cost of uniformly generating the joint law of $(Y,X)$ from fair bits. This generator supplies no oracle to the estimator.

**Sign experiment.** Designate independent fair signs $\sigma_i$ on the tape. For a [[LOOP_PROGRAM|Gaussian draw]] take the leading quantile bit before rounding, even if the printed value is zero. Independently fix each sign with probability $p$ at a fair value. The description gives the fixed locations and values. Each draw keeps them and refreshes every other bit. Use a fixed dyadic $0<p<1$. The family preserves the reference law on average and can condition on events of exponentially small probability. The restriction on the experiment matters since the barycentre condition alone permits revealing the entire input.

**Tests.** For training in an environment draw $Y_0$ once, then draw the training examples independently given $Y_0$ from $Q_{N,Y_0}$. Keep the realised environment outside the visible model unless training itself encodes it in the weights. Initialization and the remaining primitive randomness are independent of $Y_0$. Specify the label mechanism. Use the **same weights** $W$ in the three original tests.

| Test $e$ | Disclosure $Y_e$ | Fresh law | What it measures |
|---|---|---|---|
| Reference | Empty | $P_N$ | Original estimation task for these weights |
| Matched | $Y_0$ | $Q_{N,Y_0}$ | Transfer to the environment that supplied training |
| Independent | A new $Y_1\sim\nu_N$ independent of training | $Q_{N,Y_1}$ | Reuse in an unseen environment |

**Fourth test · hidden overlap.** For the sign experiment regard each site of $Y_0$ as a symbol in $\{*,+,-\}$, where $*$ means hidden. Draw $\Lambda$ uniformly from $\{0,1/2\}$ independently of training and all compiler randomness. Given $\Lambda$, independently at each site copy the training symbol with probability $\Lambda$, otherwise draw an independent symbol from the original law. Disclose only the resulting $Y_4$ under a single test tag. The copy indicators, $\Lambda$ and $Y_0$ stay hidden. Use $Q_{N,Y_4}$ for the fresh input.

Each branch preserves the original product law of descriptions. Neither the record alone nor the description alone informs us of the branch. Together they can. For a length-$N$ standard Gaussian input in real arithmetic, a training example $T$ and fresh input $X$ satisfy, conditional on the branch,
$$
                  T^\top X/N\ \longrightarrow\ 2p\Lambda/\pi
$$
in probability by independence across sites and the shared sign on copied visible sites. The joint generator needs only $O(N)$ extra bits and operations for fixed dyadic $p$. The fourth test averages over the branch, including in its noise. It is included for the feature-learning problem. Results specifying the original three tests retain that scope.

Write $Q_{e,y}$ for the fresh law in test $e$. Conditional on $(e,Y_e)$, draw $X$ independently of prior samples, the model and all estimation coins. The matched and independent tests coincide in law at independent initialization. In general $\mathbb E[Q_{N,Y_0}\mid W]$ can differ from $P_N$.

## Transfer record and work

Use the [[ESTIMATOR|estimator]] information rules at budget $m$. A uniform printer produces both circuits before disclosure.

1. **Compile.** Compute $M=C(W,R)$ from the trained inference ports and independent fair bits. The architecture, reference law and family of tests are public. Reference sampling is allowed. The test type and realization stay hidden. There is no separate access to training data, initialization or hidden training state. All information learned about $Y_0$ comes through $W$.
2. **Decode.** Return $D(M,e,Y_e,R')$ with fresh independent coins. The $s$ bits of $M$ carry everything retained, including weights, specialized code and reused randomness. Copying all of $W$ is allowed since each port has an inference edge. There is no other model access or sampling oracle. Charge for reading the disclosure, routing record bits, generating any samples and all arithmetic. A lookup depending on $Y_e$ must be implemented in the printed circuit.

Let $c,d$ bound the [[CIRCUIT|edge counts]] and printing times for compilation and one decoding respectively. Report $s$ separately. For one answer require
$$
             c+s+d=O(mt_I),\qquad d=\widetilde O(b_{\rm dec}t_I).
$$
The following budgets separate total work from work per query.

* **Short decoder** (default). Set $b_{\rm dec}=1$ at every order, even if $m$ is larger than the threshold. A constant number of forward passes means work in units of $t_I$ up to fixed powers of $1+\ln N$. No factor $N^\delta$ for fixed $\delta>0$ is allowed. The bound applies to arbitrary computations. There is no prescribed decoder formula.
* **Total-budget transfer.** Set $b_{\rm dec}=m$. The original combined bound suffices. A statement specifying a combined work exponent alone uses this convention.

For $q$ separate answers charge $c+s+qd$, enforcing the decoding bound on each individual query. A larger record can be produced within the compilation budget, but the decoder still pays for every bit it uses. In a separately stated advice variant use $C(W,\pi,R)$ and the original [[EXPLAINER|explainer]] costs. Retained advice counts toward $s$.

## Transfer to order $k$

Suppress $N,m$ and write
$$
 \mu_e(W,y)=\mathbb E_{X\sim Q_{e,y}} F_W(X),\qquad
 V_e=\mathbb E_{W,Y_e}\operatorname{Var}_{X\sim Q_{e,Y_e}}F_W(X),\qquad
 a_e=\mathbb E[(D(M,e,Y_e,R')-\mu_e(W,Y_e))^2].
$$
The reference law is $Q_{\rm ref,\emptyset}=P_N$. Each test is averaged over its own joint law. Require $V_e>0$ for the tests scored by relative error. Noise-free tests need an explicit absolute tolerance.

At fixed integer $k\ge0$, one uniform construction and one constant $K$ must satisfy, for every included test and every eligible $N,m$, with $L=1+\ln N$,
$$
 m\ge K L^K N^k \quad\Longrightarrow\quad
 a_e\le K L^K V_e N^{-k-1}.
$$
The same record serves every included test at fixed $N,m,k$. Constants may depend on the architecture, experiment family and $k$. The reference test alone recovers the original [[MECHANISTIC_TO_ORDER_K|order requirement]] with the corresponding access convention. Its answer can be computed before disclosure. Indeed the number of fresh bits and the number of output bits are each at most $t_I$. The reference mean therefore lies on a grid with $O(t_I)$ fractional bits. Truncating an estimate to this grid increases the absolute error by at most a factor of two. A conditional sample mean from $m$ independent inputs has error $V_e/m$ when such draws are feasible. Report the sampler cost in a work comparison.

# RELATION TO MOTIVATION

[[motivation|M4 and M7]] distinguish what the weights reveal from what sampling can achieve. The matched test allows information about the environment to reach the compiler through the weights. The independent test measures reuse when this information cannot help identify the new environment.

**Value of disclosure.** The best prediction given $W$ and the test type but no disclosure has risk
$$
 H_e=\mathbb E\operatorname{Var}(\mu_e(W,Y_e)\mid W).
$$
This is the price of ignorance of the environment with unlimited computation. For an independent test, total variance gives $H_e=V_{\rm ref}-V_e$. For the matched test, use the conditional formula. If $H_e$ is below the allowed error, success alone gives little evidence of using the disclosure.

[[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]] gives the optimal error for any fixed record without a time bound. [[FEATURE_LEARNING|Feature learning]] makes the relation between a new description and the training environment part of the prediction problem.

[[FIXED_DEPTH_TRANSFER|Theorem 51]] covers the original three tests after unit steps. Its decoder is short at order zero and also at order one for depth one. It gives total-budget transfer at all orders. [[STORAGE_AFTER_MULTIPLE_UPDATES|Theorem 52]] gives the optimal record length there and [[DISCLOSURE_AFTER_TRAINING|Theorem 53]] studies withholding. [[TRANSFER_AFTER_TRAINING|Conjecture 15]] keeps the general three-test, total-budget question. [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]] supplies the initialization control.

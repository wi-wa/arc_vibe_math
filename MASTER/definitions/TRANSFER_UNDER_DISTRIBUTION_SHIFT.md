# Transfer under distribution shift

## Environment experiment

For a [[STAGED_PROCESS|staged process]], let $P_N$ be the reference law of the fresh inference tape, uniform on its bits. Write $F_W(X)$ for the output at trained model $W$ and fresh input $X$. An experiment consists of a public law $\nu_N$ of a description $Y$ and a public family of conditional input laws $Q_{N,y}$ with
$$
             \mathbb E_{Y\sim\nu_N} Q_{N,Y}=P_N .
$$
Specify the encoding of $Y$, its length and the cost of uniformly generating the joint law of $(Y,X)$ from fair bits. This generator supplies no oracle to the estimator.

**Sign experiment.** Designate independent fair signs $\sigma_i$ on the tape. For a [[LOOP_PROGRAM|Gaussian draw]] take the leading quantile bit before rounding, even if the printed value is zero. Independently fix each sign with probability $p$ at a fair value. The description gives the fixed locations and values. Each draw keeps them and refreshes every other bit. Use a fixed dyadic $0<p<1$. The family preserves the reference law on average and can condition on events of exponentially small probability. The restriction on the experiment matters since the barycentre condition alone permits revealing the entire input.

**Tests.** For training in an environment draw $Y_0$ once, then draw the training examples independently given $Y_0$ from $Q_{N,Y_0}$. Keep the realised environment outside the visible model unless training itself encodes it in the weights. Initialization and the remaining primitive randomness are independent of $Y_0$. Specify the label mechanism. Use the resulting **same weights** $W$ in three tests.

| Test $e$ | Disclosure $Y_e$ | Fresh law | What it measures |
|---|---|---|---|
| Reference | Empty | $P_N$ | Original estimation task for these weights |
| Matched | $Y_0$ | $Q_{N,Y_0}$ | Transfer to the environment that supplied training |
| Independent | A new $Y_1\sim\nu_N$ independent of training | $Q_{N,Y_1}$ | Reuse in an unseen environment |

Write $Q_{e,y}$ for the fresh law in test $e$. Conditional on $(e,Y_e)$, draw $X$ independently of prior samples, the model and all estimation coins. The matched and independent tests coincide in law at independent initialization. In general $\mathbb E[Q_{N,Y_0}\mid W]$ can differ from $P_N$.

## Transfer record

Use the information and printing rules of an [[ESTIMATOR|estimator]] at budget $m$. Before learning the test or its realised description, compute $M=C(W,R)$ with $s$ output bits using independent fair bits $R$. The compiler knows the architecture, reference law and experiment family. It may run reference samples. It sees the training environment only through $W$. In a separate advice variant write $M=C(W,\pi,R)$ and charge the original [[EXPLAINER|explainer]] costs. Keep results for the two variants separate.

After disclosure return $D(M,e,Y_e,R')$ with fresh independent private bits $R'$. Use a uniform printer for both circuits before disclosure. All retained model data, specialised code and coins reused by the decoder count toward $s$. There is no other model access. The circuits can share information only through $M$.

Let $c,d$ bound the [[CIRCUIT|edge counts]] and printing times of compilation and one decoding respectively. Charge for accessing the description, generating any samples and all numerical work. Require $c+s+d=O(mt_I)$ for one answer. Report $s$ separately and charge $c+s+qd$ for $q$ separate answers from that record. Any decoder satisfying these costs is allowed.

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
The same record serves every included test at fixed $N,m,k$. Constants may depend on the architecture, experiment family and $k$. The reference test recovers the original [[MECHANISTIC_TO_ORDER_K|order requirement]] with the corresponding access convention. A conditional sample mean from $m$ independent inputs has error $V_e/m$ when such draws are feasible. Report the sampler cost in a work comparison.

# RELATION TO MOTIVATION

[[motivation|M4 and M7]] distinguish what the weights reveal from what sampling can achieve. The matched test allows information about the environment to reach the compiler through the weights. The independent test measures reuse when this information cannot help identify the new environment.

**Value of disclosure.** The best prediction given $W$ and the test type but no disclosure has risk
$$
 H_e=\mathbb E\operatorname{Var}(\mu_e(W,Y_e)\mid W).
$$
This is the price of ignorance of the environment with unlimited computation. For an independent test, total variance gives $H_e=V_{\rm ref}-V_e$. For the matched test, use the conditional formula. If $H_e$ is below the allowed error, success alone gives little evidence of using the disclosure.

[[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]] gives the optimal error for any fixed record without a time bound. [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]] attains every order at initialization for independent finite sign channels. For any fixed number of fresh examples from one hidden sign environment, [[FIXED_DEPTH_TRANSFER|Theorem 51]] constructs a common record after training all layers of a fixed-depth ReLU network. [[STORAGE_AFTER_MULTIPLE_UPDATES|Theorem 52]] proves its optimal length at every fixed order. [[DISCLOSURE_AFTER_TRAINING|Theorem 53]] quantifies the price of withholding the description. [[EXTRA_EXAMPLES_AND_STORAGE|Theorem 50]] studies additional examples available to both parties.

[[TRANSFER_AFTER_TRAINING|Conjecture 15]] asks for eventual transfer in general fixed-step gradient architectures. Its moment and noise assumptions concern the actual joint training and test laws. With multiple examples, a common hidden environment correlates the training inputs even when testing on the reference law.

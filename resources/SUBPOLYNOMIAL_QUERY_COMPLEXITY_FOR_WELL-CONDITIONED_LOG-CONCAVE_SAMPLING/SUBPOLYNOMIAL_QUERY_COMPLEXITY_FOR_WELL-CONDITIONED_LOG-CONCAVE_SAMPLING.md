<!-- Converted from SUBPOLYNOMIAL_QUERY_COMPLEXITY_FOR_WELL-CONDITIONED_LOG-CONCAVE_SAMPLING.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Subpolynomial query complexity for well-conditioned log-concave sampling

## OpenAI

September 26, 2026

## Abstract

For every fixed  $\varepsilon > 0$ , we give a sampling algorithm using at most  $C_\varepsilon d^\varepsilon$  exact first-order queries on every execution for  $C^2$  potentials on  $\mathbb{R}^d$  with a known minimizer and Hessian between  $I_d$  and  $2I_d$ . The output has total-variation distance at most  $1/10$  from the target Gibbs law. Computation between queries is unrestricted. We also prove an  $\Omega(\log d)$  query lower bound for arbitrary randomized adaptive algorithms, determining the optimal dimension exponent to be zero.

## 1 Introduction

How many evaluations of a potential and its gradient are needed to sample its Gibbs distribution? Even when the potential is uniformly strongly convex and smooth, familiar discretizations incur an error that grows with dimension. The question is particularly sharp when conditioning and accuracy are held fixed: is a positive power of the dimension intrinsically necessary, or is it a feature of the sampling algorithms used?

We answer this question in the exact first-order oracle model with unrestricted real computation between queries. The optimal dimension exponent is zero. The construction uses approximation orders that can depend on the desired exponent and is aimed at oracle complexity rather than practical running time.

## 1.1 Model and result

For  $d \geq 2$ , let  $\mathcal{V}_d$  consist of the functions  $V \in C^2(\mathbb{R}^d)$  satisfying

<span id="page-0-0"></span>
$$V(0) = 0, \quad \nabla V(0) = 0, \quad I_d \leq \nabla^2 V(x) \leq 2I_d \quad \text{for every } x \in \mathbb{R}^d. \quad (1.1)$$

The target law is

$$\pi_V(dx) = Z_V^{-1} e^{-V(x)} dx, \quad Z_V = \int_{\mathbb{R}^d} e^{-V(x)} dx.$$

An exact first-order query at  $x$  returns  $(V(x), \nabla V(x))$ . Queries may be adaptive. Random real variables may be generated, and computation between queries is unrestricted. An algorithm may depend on  $d$ , but its only information about  $V$  is through the oracle responses. All algorithms are measurable.

Write  $\|\mu - \eta\|_{\text{TV}} = \sup_B |\mu(B) - \eta(B)|$ . Let  $Q(d)$  be the smallest integer  $q$  for which an algorithm makes at most  $q$  queries on *every* execution and returns  $X$  satisfying  $\|\mathcal{L}(X) - \pi_V\|_{\text{TV}} \leq 1/10$  for

<!-- page 2 -->

every  $V \in \mathcal{V}_d$ . Thus the budget is not merely an expectation. Define the optimal dimension exponent by

$$d \rightarrow \infty$$

<span id="page-1-1"></span>**Theorem 1.1.** *In the oracle model above, for every  $\varepsilon > 0$  there is  $C_\varepsilon < \infty$  such that*

$$\gamma_* = \inf \{ \gamma \geq 0 : Q(d) \leq d^{\gamma+o(1)} \} = \limsup_{d \rightarrow \infty} \frac{\log Q(d)}{\log d}$$
oracle model above, for every  $\varepsilon > 0$  there is  $C_\varepsilon < \infty$ 

$$Q(d) \leq C_\varepsilon d^\varepsilon \quad (d \geq 2).$$

There are also absolute constants c > 0 and d0 such that

$$Q(d) \geq c \log d \quad (d \geq d_0).$$

The lower bound applies to arbitrary randomized adaptive first-order algorithms. In particular, γ∗ = 0.

The upper assertion is proved in Theorem 8.5 and the lower assertion in Theorem 9.1. Together they determine the exponent but not the finer growth rate of Q(d). In particular, the upper bound does not assert a polylogarithmic query count. The constants and the algorithmic approximation orders may depend on ε. No arithmetic or bit-complexity bound is imposed or deduced.

## 1.2 Historical context

Sampling by discretizing Langevin or Hamiltonian dynamics turns functional inequalities and smoothness into algorithmic bounds, but it also introduces a dimension-dependent discretization problem. Nonasymptotic analyses of the unadjusted Langevin algorithm were developed by Dalalyan [15] and Durmus and Moulines [16]; Cheng et al. [12] analyzed the underdamped method under strong convexity and smoothness. Randomized midpoint discretization further improved the quadratic-Wasserstein guarantees [22]. Wasserstein and total-variation guarantees must be distinguished in comparing these results. The shifted-composition analysis of Altschuler et al. [3, Theorem 5.6] gives a relative-entropy guarantee that yields a  $\tilde{O}(d^{1/3})$  query bound at fixed conditioning and total-variation accuracy. Another gradient-only route, based on rejection sampling on diffusion path space, was developed by Chen et al. [10, Theorem 3.2(ii)]; its stated query-tail bound also gives  $\tilde{O}(d^{1/3})$  in this fixed-parameter setting.

High-order integration and polynomial collocation already reduce the dimensional dependence of Hamiltonian Monte Carlo under stronger regularity or structural assumptions [18, 21]. In particular, their high-order results use assumptions beyond the two-sided Hessian bounds in (1.1). The obstacle here is to obtain high-order accuracy under those bounds while implementing every conditional mean with finitely many first-order queries.

More recently, Chen et al. [9, Theorem 7.1(i)] obtain a  $\tilde{O}(d^{1/6})$  expected-gradient-query bound at fixed relative-entropy accuracy and fixed conditioning. Their theorem applies with the supplied minimizer in our model, and Pinsker’s inequality gives the same dimension exponent at fixed total-variation accuracy. The expected budget can also be capped at a constant multiple of its uniform bound, using a fixed fallback on overflow, without changing that exponent.<sup>1</sup> Their separate high-accuracy total-variation result combines this construction with the proximal bouncy-particle sampler [6] and has a  $d^{1/4}$  term, while its dependence on inverse accuracy is polylogarithmic [9, Theorem 1.3]. A subsequent preprint of September 30, 2026 by Chen et al. [7, Theorem 1.1] improves

<span id="page-1-0"></span>

<sup>1</sup>For example, take their relative-entropy parameter  $\Delta = 1/20$ , so that the total-variation error is at most  $1/(20\sqrt{2})$ . If  $B(d)$  bounds the expected number of queries, capping the run at  $\lceil 20B(d) \rceil$  adds at most  $1/20$  to the error by Markov's inequality and a coupling of the two runs. The resulting error is less than  $1/10$ .

<!-- page 3 -->

the high-accuracy dimension dependence to  $\tilde{O}(d^{1/5})$  expected gradient queries at fixed conditioning, while retaining polylogarithmic dependence on inverse total-variation accuracy. Its Gaussian-cloud representation propagates unevaluated Picard iterates using likelihood corrections.

The smoothed Picard work is also a close methodological precedent: it develops Gaussian smoothing of  $C^2$  potentials, conditional cumulant estimates for derivatives of the smoothed potential, and high-order Picard approximation, including arbitrary Picard depth when exact smoothed gradients are available. Here we prove the all-split tensor estimates needed by our construction and implement recursively nested noisy conditional means with finitely many queries to the original gradient. This finite implementation, together with the subsequent removal of the auxiliary noise, gives every fixed positive query exponent in Theorem 1.1.

The Gaussian conditional-sampling framework used below was developed by Lee et al. [19]; see also the functional-inequality analysis of Chen et al. [11]. Its main operation adds a Gaussian quadratic to the potential and samples the resulting restricted conditional law. We retain that framework and give the contraction argument used here, while implementing its conditional operation by the recursive construction above.

For lower bounds, Chewi et al. [13] developed a systematic first-order query-complexity treatment of log-concave sampling. Their Gaussian lower bounds use rotational invariance to reduce arbitrary adaptive algorithms to block-Krylov information. Their results already give logarithmic dimension dependence for well-conditioned Gaussian sampling at a suitable fixed total-variation accuracy. Our lower-bound proof follows that strategy, with an explicit spectrum in [1, 2] and a separating statistic. We give the full argument for total-variation threshold 1/10, including unrestricted randomized outputs.

## 1.3 Proof strategy and principal ingredients

The auxiliary problem comes from conditioning a target sample after a small Gaussian perturbation. Fix  $h > 0$ . If  $X \sim \pi_V$  and  $G$  is an independent standard Gaussian, the conditional density of  $X$  given  $X + \sqrt{h} G = y$  is proportional to

$$\exp\left(-V(x') - \frac{|x' - y|^2}{2h}\right).$$

Writing  $x' = y + \sqrt{h} z$  gives the potential  $|z|^2/2 + F_y(z)$ , where  $F_y(z) = V(y + \sqrt{h} z)$  and  $\text{Lip}(\nabla F_y) \leq 2h$ . Thus a small  $h$  makes the perturbation weak, using one original gradient query for each evaluation of  $\nabla F_y$ . We first implement this conditional operation with an added Gaussian, then remove that noise by further conditioning.

To make the conditional operation reusable, we work with a  $C^2$  perturbation  $F : \mathbb{R}^d \rightarrow \mathbb{R}$ , a center  $x \in \mathbb{R}^d$ , a scale  $0 < r \leq 1$ , and the near-quadratic law

$$\nu(dz) \propto e^{-|z|^2/2 - F(x+rz)} dz,$$

where the gradient of  $F$  has small Lipschitz constant. We construct two procedures: a sample from  $\nu$  with an added Gaussian, and the mean  $\mathbb{E}_\nu \nabla F(x + rZ)$  with an added Gaussian. The noise is not merely an error allowance. It is used to make recursive evaluation possible.

**Gaussian transport.** For independent  $Z \sim \nu$  and standard Gaussian  $N$ , consider  $Y_\rho = \rho Z + \sqrt{1 - \rho^2} N$ . The velocity of its marginal-law transport is a conditional gradient mean, hence another instance of the same auxiliary mean problem. This conditional-velocity construction belongs to the probability-flow and stochastic-interpolant viewpoint [2, 23].

<!-- page 4 -->

**Dimension-controlled high derivatives.** High-order approximation is useful only if each further derivative does not introduce another power of the dimension. Derivatives of a Gaussian conditional mean form tensors with many coordinate slots. We bound each tensor as a matrix under every division of those slots into two nonempty groups. These bounds let us estimate the contractions arising along the flow by matrix composition. Repeated integration by parts then incurs only polylogarithmic dimension losses, followed by one  $\sqrt{d}$  cost at the final vector output. The first step builds on classical Appell polynomials and higher-order Poincaré estimates [1, 4, 17]; we prove the all-split cumulant and subsequent divergence estimates needed here. All high derivatives come from Gaussian conditioning; the original potential still needs only the  $C^2$  regularity in (1.1).

Stationary centering. To produce a noisy mean, we next couple one of the smoothed marginal laws above to a Gaussian momentum law while preserving their product. Its invariance uses a skew-matrix drift, as in Ma et al. [20, Section 2.1]. Our transport-derived matrix makes the momentum displacement convert a path integral of gradient means into a Gaussian centered at the desired mean. The derivative estimates control high-order quadrature of both the probability transport and this stationary flow.

Noisy recursive evaluation. Fixed-depth polynomial and Picard computations represent the transports and centering flow as finite expressions in exact conditional means. The difficulty is to implement nested mean evaluations without knowing their exact centers. Our recursive procedure has a pathwise translation property: shifting a center can be compensated by a specified shift of its Gaussian random seeds, leaving every primitive query unchanged. A deterministic covariance reduction of those seeds then absorbs independent Gaussian noise in the center. This converts a noisy-center call into the correct known-center law. There are two distinct depths: the dependency depth of a finite expression in means, and the height of the routines called to evaluate those means. We bound both before choosing the quadrature mesh. Each routine is assigned a requested error and a bound on the size of its perturbation. The update rules for these parameters make the routine recursion finite and allow its query exponent to be arbitrarily small. This seed transformation is an exact finite-dimensional identity, not an appeal to an approximate sampling oracle.

**Return to the original target.** A Gaussian proximal chain uses the near-quadratic procedure to sample  $\pi_V$  with a small added Gaussian. Repeated conditioning halves the remaining variance and reduces the conditional problem to an almost Gaussian law. A mode-centered Gaussian completes the descent. This final step is necessary because the requested accuracy is for the unnoised target in total variation.

Section 2 states the auxiliary sampling guarantee and the elementary comparison facts. Sections 3 and 4 prove the derivative estimates. Sections 5 and 6 construct and discretize the two flows. Section 7 implements the resulting expressions with actual gradient calls. Section 8 proves the sampling upper bound, and Section 9 gives the independent lower bound.

<span id="page-3-0"></span>

## 2 The near-quadratic sampling problem

The conditional density in the introduction is a Gaussian multiplied by a factor with a small Hessian. We now formulate the sampling problem for that larger class of perturbations. The center will be arbitrary: later calls must work at centers supplied by earlier random computations, without a bound on the gradient there. We state the required uniform guarantee first, then prove the comparison and smoothing facts used throughout its construction.

<!-- page 5 -->

## 2.1 Notation and the auxiliary theorem

Vectors have Euclidean norm, and matrices have its induced operator norm unless otherwise indicated. For a random vector or tensor,  $\|X\|_2 = (\mathbb{E}|X|^2)^{1/2}$ , with the chosen pointwise norm; the notation  $\|X\|_{\mathrm{F},2}$  specifies the Frobenius norm. The distance  $W_2$  is quadratic Wasserstein distance on Euclidean space. Total variation is  $\|\mu - \eta\|_{\mathrm{TV}} = \sup_B |\mu(B) - \eta(B)|$ . All probability laws and oracle procedures are measurable.

Fix  $0 < e < 1$ , and put  $\delta = d^{-e}$ . Let  $F : \mathbb{R}^d \rightarrow \mathbb{R}$  be  $C^2$ , with gradient  $g = \nabla F$  of Lipschitz constant at most the declared bound  $\lambda = \delta$ . Values of  $F$  need not be available. For  $x \in \mathbb{R}^d$  and  $0 < r \leq 1$ , define

<span id="page-4-0"></span>
$$\nu_{x,r}(dz) = \frac{\exp(-|z|^2/2 - F(x + rz)) dz}{\int_{\mathbb{R}^d} \exp(-|v|^2/2 - F(x + rv)) dv}, \quad f(z) = g(x + rz), \quad u = \mathbb{E}_{\nu_{x,r}} f. \quad (2.1)$$

We often write  $\nu = \nu_{x,r}$ , and use

$$L = \lambda r, \quad l = \lambda r^2 = rL, \quad D(x) = \sqrt{d} + |g(x)|. \quad (2.2)$$

Here  $x$  is the actual input center; it need not be a minimizer of  $F$ . The positive number  $\lambda$  is a declared upper bound, so the notation also covers affine or constant  $F$ . The full potential in (2.1) has Hessian between  $(1-l)I$  and  $(1+l)I$ . Since  $l \leq \delta < 1$  for  $d \geq 2$ , the normalizing integral is finite, even when  $F$  is not convex. For the quantitative construction we take  $d$  large enough that  $l \leq 1/2$ .

Throughout the construction, polylog( $d$ ) denotes a factor bounded by  $C(1+\log d)^C$ . Its constants may depend on the fixed parameters  $e$ , accuracy orders, and other fixed orders introduced below, but never on  $F, x, r$ , or the oracle responses. Different occurrences may have different constants. Every sufficiently-large-dimension threshold has the same uniformity.

<span id="page-4-2"></span><span id="page-4-1"></span>**Theorem 2.1** (Noisy near-quadratic sampling). *Fix  $0 < e < 1$ , an integer  $K_0 \geq 2$ , and  $t > 0$  satisfying*

$$40(K_0 + 2)t < \frac{1}{4}. \quad (2.3)$$
*There are constants and a dimension threshold depending only on  $e, K_0, t$  with the following property. For every integer  $d$  above that threshold, put  $\delta = d^{-e}$ . One measurable randomized oracle procedure works for every  $F \in C^2(\mathbb{R}^d)$  with  $\text{Lip}(\nabla F) \leq \delta$ , every  $x \in \mathbb{R}^d$ , and every  $0 < r \leq 1$ . Given evaluation access to  $g = \nabla F$ , it uses at most  $\text{polylog}(d)\delta^{-t}$  evaluations of  $g$  on every execution and returns*

$$X = X_{\text{pre}} + \frac{1}{2}G,$$
where  $G \sim N(0, I_d)$  is independent of  $X_{\text{pre}}$  and of all queries, and

$$W_2\left(\mathcal{L}(X_{\text{pre}}), \nu_{x,r} * N(0, \frac{3}{4}I_d)\right) \leq \text{polylog}(d)\delta^{K_0}D(x). \quad (2.4)$$

Consequently both

$$W_2(\mathcal{L}(X), \nu_{x,r} * N(0, I_d)) \quad and \quad \|\mathcal{L}(X) - \nu_{x,r} * N(0, I_d)\|_{\text{TV}}$$

are at most polylog(d)δ K0D(x). All constants in these bounds are uniform in F, x, r. The procedure’s scalar parameters, shapes of its computations, and query cap are independent of x and of the primitive. It uses no evaluations of F itself.

<!-- page 6 -->

The proof occupies Sections 3–7. The independent Gaussian is reserved until all queries have been made. Adding the same reserve to a coupling preserves its transportation error; smoothing by that reserve gives the total-variation conclusion through Lemma 2.3 below. The target here contains a full independent Gaussian convolution. Section 8 will remove that auxiliary noise before returning a sample for the original problem.

## 2.2 Convexity, moments, and comparisons

We recall the elementary diffusion facts needed for the proof, including their regularity requirements. They are familiar forms of the curvature method for functional inequalities [5]; we give the argument used here.

<span id="page-5-1"></span>**Lemma 2.2** (Uniformly convex laws). *Let  $H \in C^2(\mathbb{R}^n)$  satisfy  $mI \preceq \nabla^2 H \preceq MI$ , with  $0 < m \leq M < \infty$ . Write  $\mu(dx) \propto e^{-H(x)}dx$ , and let  $z_0$  be its unique mode. Then*

<span id="page-5-0"></span>
$$\mathbb{E}_\mu |X - z_0|^2 \leq n/m, \quad \text{Var}_\mu h \leq m^{-1} \mathbb{E}_\mu |\nabla h|^2.$$

*The latter applies, in particular, to  $C^1$  functions whose value and gradient have polynomial growth. The diffusion*

$$dX_t = -\nabla H(X_t) dt + \sqrt{2} dB_t$$
has invariant law µ, and synchronous solutions contract in distance by e −mt .

If  $\bar{H}$  is another strongly convex  $C^2$  potential with bounded Hessian and law  $\eta$ , then

$$W_2(\mu, \eta) \leq \frac{1}{m} \left( \mathbb{E}_\eta |\nabla H - \nabla \bar{H}|^2 \right)^{1/2}. \quad (2.5)$$
*Proof.* Strong convexity implies Gaussian tails and existence of a unique minimizer. Integration by parts gives  $\mathbb{E}_\mu(X - z_0) \cdot \nabla H(X) = n$ ; strong monotonicity of  $\nabla H$  gives the moment bound. The globally Lipschitz drift gives a nonexplosive diffusion. For synchronous solutions, differentiating their squared distance and using strong monotonicity gives the contraction.

First suppose  $H$  is smooth and has bounded derivatives of orders at least two. For a smooth compactly supported  $h$ , let  $P_t h(x) = \mathbb{E}[h(X_t) \mid X_0 = x]$ . Differentiating the synchronous flow in the initial state gives bounded first and second derivatives on bounded time intervals. Itô's formula and the semigroup identity yield

$$\partial_t P_t h = P_t \mathcal{A} h = \mathcal{A} P_t h, \quad \mathcal{A} = \Delta - \nabla H \cdot \nabla.$$

The equality with  $\mathcal{A}P_t h$  also follows by differentiating  $P_{t+s}h = P_s(P_t h)$  at  $s = 0$ . Its at-most-linear growth is integrable against  $\mu$ . Integration by parts gives  $\int \mathcal{A}P_t h \, d\mu = 0$ , hence invariance. Coupling to an invariant starting point and using contraction shows  $P_t h \rightarrow \mu h$  in  $L^2(\mu)$ . Therefore

$$\text{Var}_\mu h = 2 \int_0^\infty \int |\nabla P_t h|^2 d\mu dt.$$

The flow derivative has operator norm at most  $e^{-mt}$ . Jensen's inequality and invariance thus bound the inner integral by  $e^{-2mt} \int |\nabla h|^2 d\mu$ , proving the Poincaré inequality.

For C 2 potentials, convolve with smooth compactly supported mollifiers of radii tending to zero. Both Hessian bounds are preserved; all higher derivatives are bounded for each mollification. The normalized laws converge in total variation by the uniform quadratic tail bounds (subtract the potential’s value at zero). The gradients converge uniformly since the original gradient is globally Lipschitz. Synchronous solutions of the mollified and original diffusions consequently converge

<!-- page 7 -->

uniformly in their common starting point on each bounded time interval, by Gronwall's inequality. Testing invariance against bounded Lipschitz functions passes it to the limit. Poincaré first passes on smooth compact tests, then by cutoff and approximation to the stated class.

For (2.5), start the two diffusions with their respective invariant marginals, with any initial coupling, and use common Brownian motion. Writing  $a(t) = (\mathbb{E}|X_t - Y_t|^2)^{1/2}$  and  $\beta = (\mathbb{E}_\eta|\nabla H - \nabla \bar{H}|^2)^{1/2}$ , strong monotonicity and Cauchy–Schwarz give, in the usual upper-derivative sense,

$$a'(t) \leq -ma(t) + \beta.$$

The marginals remain fixed, so  $W_2(\mu, \eta) \leq a(t)$ . Letting  $t$  tend to infinity proves the claim.  $\square$ 

These estimates apply to the auxiliary laws without imposing convexity on  $F$ . For  $\nu_{x,r}$ , the mode equation is  $z_0 = -rg(x + rz_0)$ . In particular, for  $l \leq 1/2$ ,

<span id="page-6-2"></span>
$$|z_0| \leq \frac{r|g(x)|}{1-l}, \quad (\mathbb{E}_\nu|Z|^2)^{1/2} \leq C(\sqrt{d} + r|g(x)|), \quad |u| \leq CD(x). \quad (2.6)$$

Indeed,  $|g(x+rz_0)-g(x)| \leq L|z_0|$  proves the first bound, and the lemma gives  $\|Z-z_0\|_2 \leq \sqrt{d/(1-l)}$ . The triangle inequality and  $|u| \leq |g(x)| + L\|Z\|_2$  give the remaining bounds. Thus  $D(x)$  controls the required moments uniformly over all centers, including those with very large gradients.

### 2.3 Coupling and smoothing conventions

Errors of a deterministic map evaluated on a specified input law will be measured in root mean square. Errors of randomized outputs will be measured in  $W_2$ . The following rules allow us to keep these two notions separate.

<span id="page-6-0"></span>**Lemma 2.3** (Conditional comparisons and smoothing). *Let  $(\mu_z)$  and  $(\eta_z)$  be probability kernels on finite-dimensional Euclidean spaces, and let  $Z$  have law  $\zeta$ . Whenever the relevant second moments are finite,*

$$W_2^2\left(\int \mu_z d\zeta(z), \int \eta_z d\zeta(z)\right) \leq \int W_2^2(\mu_z, \eta_z) d\zeta(z).$$

*For finite families, independent sums satisfy*

$$W_2\left(\mathcal{L}\left(\sum_i a_i X_i\right), \mathcal{L}\left(\sum_i a_i Y_i\right)\right) \leq \sum_i |a_i| W_2(\mathcal{L}(X_i), \mathcal{L}(Y_i)),$$

*where independence is required within each of the two families, not between them. For  $s > 0$ ,*

<span id="page-6-1"></span>
$$\|\mu * N(0, s^2 I) - \eta * N(0, s^2 I)\|_{\text{TV}} \leq s^{-1} W_2(\mu, \eta). \quad (2.7)$$

*Moreover, applying a common probability kernel cannot increase total variation, and*

$$\left\| \int \mu_z d\zeta(z) - \int \eta_z d\zeta(z) \right\|_{\text{TV}} \leq \int \|\mu_z - \eta_z\|_{\text{TV}} d\zeta(z).$$

*Proof.* Use conditional near-optimal couplings for the first inequality and their independent product for the second, followed by the triangle inequality in  $L^2$ . Measurability of such conditional comparisons can also be seen without an exact optimal-kernel selection: quantize each output law on a finite grid inside a box, sending the complement to zero. A minimizing plan on the finite sets can be chosen measurably by a fixed ordering of the finitely many basic feasible solutions. Lift it using

<!-- page 8 -->

the conditional measures in the cells, and refine the grids and boxes. Finite unconditional second moments and the triangle inequality give the asserted limit.

For deterministic centers  $x, y$ , the relative entropy of  $N(x, s^2 I)$  from  $N(y, s^2 I)$  is  $|x - y|^2/(2s^2)$ . Pinsker's inequality gives TV at most  $|x - y|/(2s)$ . Integrate this estimate over any coupling and apply Cauchy–Schwarz to obtain (2.7), with room in its constant. The total-variation rules follow directly by testing measurable functions taking values in  $[0, 1]$ .  $\square$ 

We will also repeatedly combine deterministic root-mean-square errors with absolute coefficient sums. This uses the ordinary  $L^2$  triangle inequality and does not require independence.

<span id="page-7-0"></span>

### 3 Gaussian transport and tensor derivatives

The next step toward Theorem 2.1 is to describe a transport from a Gaussian to the auxiliary law. Its velocity will be a conditional gradient mean. Although the original potential has only two derivatives, conditioning by a nondegenerate Gaussian makes that mean smooth. We will bound each of its derivative tensors as a matrix under every division of its slots into two groups. These bounds keep later tensor contractions from introducing a dimension factor at each step. The interpolation itself is the Gaussian stochastic interpolant of Albergo et al. [2, Section 5.1, Equations (5.5)–(5.6)]; we use its conditional velocity and prove the tensor estimates required for our sampling construction.

Retain the primitive notation from Section 2, and assume  $l \leq 1/2$ , as holds for all sufficiently large  $d$ . For independent  $Z \sim \nu$  and  $N \sim N(0, I_d)$ , put

$$a = 1 - \rho^2, \quad Y = \rho Z + \sqrt{a} N, \quad \xi_\rho = \mathcal{L}(Y), \quad 0 \leq \rho < 1.$$

Write  $\xi_\rho(dy) = e^{-H_\rho(y)} dy$ , incorporating the normalizing constant in  $H_\rho$ , and define

$$M_\rho(y) = \mathbb{E}[f(Z) \mid Y = y].$$

We use the version defined at every  $y$  by the conditional density. Completing its quadratic gives

<span id="page-7-1"></span>
$$\mathcal{L}(Z \mid Y = y)(dz) \propto \exp\left(-\frac{|z - \rho y|^2}{2a} - F(x + rz)\right) dz. \quad (3.1)$$

Under the change of variables  $z = \rho y + \sqrt{a} w$ ,  $M_\rho(y)$  is exactly the primitive mean with center  $x + r\rho y$  and scale  $r\sqrt{a}$ . In particular,  $M_0 = u$ . Thus the conditional mean is a new instance of the problem already defined in (2.1), at a specified center and a smaller positive scale. This is a density identity; evaluating that mean from finitely many gradient queries remains part of the construction.

#### 3.1 Cumulants from the Poincaré inequality

For related derivative and cumulant estimates for Gaussian-smoothed log-concave potentials, see Chen et al. [9, Appendix C.2]. Here we need bounds for every nontrivial unfolding of each tensor; we derive that form directly from Poincaré.

A tensor  $T \in (\mathbb{R}^D)^{\otimes n}$  can be viewed as a matrix by partitioning its  $n$  slots into two nonempty sets  $A$  and  $B$ . Contraction on the  $A$  slots then defines a linear map  $(\mathbb{R}^D)^{\otimes |A|} \rightarrow (\mathbb{R}^D)^{\otimes |B|}$ , where both tensor spaces carry their Euclidean, or Frobenius, norm. We call the operator norm of this matrix a *split norm*. Equivalently, it is the supremum of  $|T| : (V \otimes W)|$  over coefficient tensors  $V, W$  of Frobenius norm at most one, with slots in  $A, B$ , respectively. The colon denotes contraction over all paired slots. A bound on  $|T|_{\text{split}}$  means that bound for every such partition. Permuting slots simply permutes these norms. The Frobenius norm of a tensor itself is denoted by  $|T|_F$ .

<!-- page 9 -->

We use the multivariate Appell polynomials described in Anshelevich [4, Section 2.3]. Their vanishing expected lower derivatives connect Poincaré inequalities to tensor covariance bounds; see Adamczak and Wolff [1, Proposition 3.2 and Theorem 3.3] and Kothari and Steinhardt [17, Section 4.2]. We give the direct  $L^2$  argument, with its dependence on the polynomial degree, and then use a logarithm with two groups of variables to bound every split of the cumulant tensor.

We use the following consequence of Poincaré, including for random vectors whose laws need not have densities in their ambient spaces.

<span id="page-8-1"></span>**Lemma 3.1** (All-split cumulant bound). *Let  $S$  be a random vector in  $\mathbb{R}^D$  whose moment-generating function is finite in a neighborhood of zero. Suppose that, for some  $\beta \geq 0$ ,*

$$\text{Var}(P(S)) \leq \beta \mathbb{E}|\nabla P(S)|^2$$

for every polynomial  $P$  on  $\mathbb{R}^D$ . For each integer  $n \geq 2$ , define its cumulant tensor by  $\kappa_n(S) = \left. \nabla_{\theta}^n \log \mathbb{E} e^{\theta \cdot S} \right|_{\theta=0}$ . Then, for an absolute constant  $C$ ,

$$|\kappa_n(S)|_{\text{split}} \leq C^n n^{Cn} \beta^{n/2}$$

for every nontrivial split. The constant is independent of D and of the mean of S.

*Proof.* We first prove a dimension-independent covariance bound for centered polynomial tensors. We then recover cumulants from those covariances. If  $\beta = 0$ , applying the hypothesis to coordinate functions shows that  $S$  is almost surely constant, so every cumulant in the statement vanishes. We may therefore suppose  $\beta > 0$ .

Define the symmetric Appell tensor polynomials by

$$P_j(s) = \nabla_{\theta}^j \frac{\exp(\theta \cdot s)}{\mathbb{E} \exp(\theta \cdot S)} \Big|_{\theta=0}.$$

For a coefficient tensor  $T$  of order  $j$ , let  $Q_T(s) = T : P_j(s)$ , where the colon denotes contraction on all slots. Differentiating the generating function in  $s$  multiplies it by copies of  $\theta$ . Consequently

$$\mathbb{E} \nabla^h Q_T(S) = 0 \quad (0 \leq h < j), \quad \nabla^j Q_T = j! \text{Sym}(T).$$
Here  $\text{Sym}(T)$  is the average over all permutations of the slots; hence  $|\text{Sym}(T)|_F \leq |T|_F$ . Apply Poincaré to each component of  $\nabla^h Q_T$  and sum. Iterating from  $h = 0$  to  $h = j - 1$  yields

$$\mathbb{E}|T:P_j(S)|^2 \leq \beta^j(j!)^2|T|_F^2. \quad (3.2)$$
Only first derivatives in the displayed Poincaré inequality are used at each application.

In particular, if  $T$  and  $V$  have orders  $j, k \geq 1$ , then

<span id="page-8-0"></span>
$$|\mathbb{E}[(T : P_j(S))(V : P_k(S))]| \leq \beta^{(j+k)/2} j!k! |T|_F |V|_F. \quad (3.3)$$

This is the direct covariance estimate. It concerns arbitrary coefficient tensors, rather than products of one-dimensional test directions, which is why it controls a matrix split.

To pass from covariance to cumulants while preserving a specified split, consider the two-variable generating function

$$\mathcal{G}(\theta, \omega) = \frac{\mathbb{E} \exp((\theta + \omega) \cdot S)}{\mathbb{E} \exp(\theta \cdot S) \, \mathbb{E} \exp(\omega \cdot S)}.$$

<!-- page 10 -->

Its derivative of orders  $j \geq 1$  in  $\theta$  and  $k \geq 1$  in  $\omega$  at  $(0, 0)$  is the cross-moment tensor  $\mathbb{E}[P_j(S) \otimes P_k(S)]$ . Across the split between the  $\theta$  and  $\omega$  slots its operator norm is at most  $\beta^{(j+k)/2} j!k!$  by (3.3).

Both  $\mathcal{G}(\theta, 0)$  and  $\mathcal{G}(0, \omega)$  are identically one. Thus every nonzero term of  $\mathcal{G} - 1$  contains variables from both groups. In the formal identity

$$\log \mathcal{G} = \sum_{m\geq 1} \frac{(-1)^{m+1}}{m} (\mathcal{G} - 1)^m,$$

only  $m \leq n$  can contribute at total order  $n$ . Every differentiated product is a tensor product of the preceding cross-moment operators, up to permutations within the two sides. Its norm is therefore at most the product of their norms. To bound the total coefficient, distribute the  $n$  labeled derivative slots among at most  $n$  ordered nonempty factors. There are at most  $n^{n+1}$  such assignments; the product of the factorials within any assignment is at most  $n!$ . Enlarging an absolute constant bounds their total by  $C^n n^{Cn}$ .

The mixed derivatives of  $\log \mathcal{G}$  are precisely the corresponding derivatives of  $\log \mathbb{E} \exp((\theta + \omega) \cdot S)$ , since the other two logarithms have only one variable group. They are the cumulants, and the two groups can represent any prescribed nontrivial split of the  $n$  slots. This proves the claim.  $\square$ 

In the conditional density,  $y$  enters through the linear tilt  $\rho y/a$ , so each differentiation of  $M_p$  with respect to  $y$  supplies a factor  $\rho$ . We divide out these factors to state bounds that remain meaningful at  $\rho = 0$ .

<span id="page-9-3"></span>**Proposition 3.2** (Gaussian jet bounds). *Under the assumptions above, in particular  $l \leq 1/2$ , define for each integer  $q \geq 1$* 

$$U_q(\rho, y) = \rho^{-q} \nabla^q M_\rho(y) \quad (\rho > 0).$$

*These tensors extend smoothly to  $\rho = 0$ . There is an absolute constant  $C$  such that, for every  $0 \leq \rho < 1$ ,  $y \in \mathbb{R}^d$  and every split,*

<span id="page-9-0"></span>
$$|U_q(\rho, y)|_{\text{split}} \leq C^q q^{Cq} L(\sqrt{a})^{-(q-1)}. \quad (3.4)$$

Here and below the vector-output slot is included among the tensor slots. The constant is uniform in the dimension, the primitive, its center and scale, and the derivative order q. Moreover, DMρ and U1 are symmetric, and

<span id="page-9-1"></span>
$$\nabla H_\rho(y) = y + r\rho M_\rho(y), \quad \|\nabla^2 H_\rho\|_{\text{op}} \leq C. \quad (3.5)$$

For  $j \geq 1$ , every split of  $\nabla^j \nabla^2 H_\rho$  is bounded by

<span id="page-9-2"></span>
$$C^{j+1}(j+1)C^{(j+1)}(\sqrt{a})^{-j}. \quad (3.6)$$

*Proof.* The conditional potential in (3.1) has Hessian between  $(a^{-1} - l)I$  and  $(a^{-1} + l)I$ . By Lemma 2.2, its Poincaré constant is at most  $Ca$ . Under this conditional law the map

$$z \mapsto S(z) = (z, f(z)/L)$$

has derivative norm at most  $\sqrt{2}$ , since  $f$  is  $L$ -Lipschitz. Pulling back an ambient test function shows that the possibly singular law of  $S$  satisfies Poincaré with constant  $Ca$ . It has exponential moments of every linear functional:  $f$  has at most linear growth and the conditional law has Gaussian tails. Lemma 3.1 therefore applies. This use of repeated Poincaré does not differentiate  $f$  repeatedly. Each application pulls back a new ambient polynomial and uses only  $Df$ .

<!-- page 11 -->

In the conditional density, the linear tilt parameter for  $z$  is  $\rho y/a$ . Repeated differentiation of an expectation with respect to a linear tilt gives joint cumulants. In coordinates this says

<span id="page-10-0"></span>
$$(U_q)_{i,k_1,\dots,k_q} = a^{-q} \text{cum}(f_i(Z), Z_{k_1}, \dots, Z_{k_q} \mid Y = y). \quad (3.7)$$

It can also be checked directly by differentiating the logarithm of the conditional moment-generating function with one auxiliary parameter coupled to  $f_i$ . Restrict the cumulant of  $S$  to one  $f/L$  coordinate and  $q$  ordinary coordinates. Lemma 3.1 gives a factor  $La^{(q+1)/2}$ , and the prefactor  $a^{-q}$  gives (3.4).

All the conditional integrals used here are smooth in  $(\rho, y)$  for  $\rho < 1$ . This follows by differentiating their densities: on compact parameter sets, every derivative inserts a polynomial with an integrable Gaussian majorant. Formula (3.7) gives the smooth extension at zero without division by  $\rho$ . For later integrations by parts we record a slightly stronger regularity fact. On each compact interval in  $\rho < 1$ , conditional moments of any fixed order grow at most polynomially in  $y$ . Indeed, the conditional mode satisfies

$$z_0 = \rho y - \arg(x + rz_0),$$

so  $|z_0| \leq C(|y| + r|g(x)|)$ . The upper and lower conditional Hessian bounds compare the density and its normalizing integral around this mode to Gaussian integrals. This proves the claimed moment growth. The same argument applies to time derivatives of the conditional integrals. Dimension-dependent constants are harmless for this regularity justification; the quantitative estimates above remain dimension-uniform.

Conditional integration by parts gives  $\mathbb{E}[Z \mid Y = y] = \rho y - arM_\rho(y)$ . Differentiating the marginal density then yields the first identity in (3.5). For  $\rho > 0$  it implies symmetry of  $DM_\rho$ , hence of  $U_1$ ; continuity handles zero. Its derivative, together with (3.4), gives the bounded Hessian and (3.6). In particular, all these conclusions use only the original  $C^2$  regularity of  $F$ .  $\square$ 

### 3.2 The transport equation

<span id="page-10-1"></span>**Proposition 3.3** (Probability transport). *The ordinary differential equation*

<span id="page-10-2"></span>
$$\frac{dY_\rho}{d\rho} = -rM_\rho(Y_\rho) \quad (3.8)$$

*transports  $\xi_0 = N(0, I_d)$  to  $\xi_\rho$  for every  $\rho < 1$ . Its velocity is globally Cl-Lipschitz in space. On every compact probability-time interval it has a smooth flow in both directions.*

*Proof.* For the random interpolation used to define  $\xi_\rho$ ,

$$\frac{d}{d\rho}(\rho Z + \sqrt{a} N) = \frac{Z - \rho Y}{a}.$$

The conditional mean of this derivative is  $-rM_\rho(Y)$  by the conditional integration-by-parts identity above. Thus, for compactly supported smooth  $\phi$ ,

$$\frac{d}{d\rho} \int \phi d\xi_\rho = -r \int M_\rho \cdot \nabla \phi d\xi_\rho.$$

On the other hand, (3.4) with  $q = 1$  gives  $r\|DM_\rho\|_{\text{op}} \leq Cl$ . The velocity has at most linear growth, so its smooth ordinary differential equation has a global-in-space flow and inverse on every compact interval in  $\rho < 1$ . To identify its pushforward, fix a smooth compactly supported terminal test and transport it backward along this flow. The transported test has zero material derivative. Its supports remain in a bounded set on the interval, by the linear-growth bound. The last display then shows its expectation under  $\xi_\rho$  is constant, which proves the pushforward assertion.  $\square$ 

<!-- page 12 -->

The remaining analytic difficulty is not spatial smoothness, which the Gaussian interpolation has supplied. It is to control repeated derivatives *along* the transport while paying only one  $\sqrt{d}$  factor for vector outputs. We establish that control next.

<span id="page-11-0"></span>

## 4 Dimension bounds for material derivatives

The Gaussian interpolation has supplied spatial derivatives of every order using only the original C 2 potential. We now need derivatives along its transporting trajectories. These are the derivatives that control the error when a path integral is replaced by polynomial quadrature. Applying a Euclidean norm after each differentiation would lose a new power of d each time. We will keep at least two tensor slots free throughout the calculation and convert to a vector norm only at the last step.

Retain the primitive parameters  $L = \lambda r$  and  $l = rL \leq 1/2$ , and the interpolation  $\xi_\rho = \mathcal{L}(\rho Z + \sqrt{a} N)$ , where  $a = 1 - \rho^2$  and  $0 \leq \rho < 1$ . Expectations and  $L^p$  norms in this section use  $\xi_\rho$  at the displayed probability time. Along a solution of  $Y'_\rho = -rM_\rho(Y_\rho)$ , the chain rule gives

$$\frac{d}{d\rho} Q(\rho, Y_\rho) = (\mathcal{D}Q)(\rho, Y_\rho), \quad \mathcal{D} = \partial_\rho - r M_\rho \cdot \nabla.$$

Thus the required path derivatives are iterates of D.

The useful form of their identities involves the adjoint of a spatial derivative. If a tensor field V has a distinguished coordinate slot k, define its adjoint divergence on that slot by

$$(\nabla^* V)_I = \sum_{k=1}^d \{-\partial_k V_{I,k} + (\partial_k H_\rho) V_{I,k}\}.$$

Here  $I$  lists the slots that remain; the distinguished slot need not have been last before a permutation. For a compactly supported smooth test function  $\phi$ , the defining integration-by-parts relation is

$$\int (\nabla^* V)_I \phi \, d\xi_\rho = \int \sum_{k=1}^d V_{I,k} \partial_k \phi \, d\xi_\rho.$$

The next identities express material derivatives using this operation and contractions of the normalized spatial jets  $U_q = \rho^{-q} \nabla^q M_\rho$  from Proposition 3.2.

## 4.1 Material derivatives of the conditional jets

<span id="page-11-4"></span>Lemma 4.1. The mean and its jets satisfy

$$\mathcal{D}M = \nabla^* U_1, \quad (4.1)$$

$$(\mathcal{D}U_q)_{i,I} = (\nabla^* U_{q+1})_{i,I} + 2r\rho \sum_{\emptyset \neq S \subseteq I} (U_{|S|})_{k,S} (U_{q-|S|+1})_{i,k,I \setminus S}, \quad q \geq 1. \quad (4.2)$$

In the second identity I is a labeled list of q derivative slots; subsets refer to positions in that list and the index k is summed. For any smooth tensor field V ,

<span id="page-11-3"></span><span id="page-11-2"></span><span id="page-11-1"></span>
$$\mathcal{D}(\nabla^* V) = \nabla^*(\mathcal{D}V) + r\nabla^*((DM_\rho)V), \quad (4.3)$$

<!-- page 13 -->

*Proof.* Differentiate  $\mathbb{E}[f_i(Z)\phi(Y)] = \int(M_\rho)_i \phi d\xi_\rho$ . The right side differentiates using the transporting velocity from Proposition 3.3. On the left the random velocity is  $(Z - \rho Y)/a$ . Subtract its conditional mean from the flux multiplying  $\nabla\phi$ . The remaining coefficient is  $\text{Cov}(f_i(Z), Z_k | Y)/a = (U_1)_{i,k}$  by (3.7). Integration by parts proves (4.1).

For the higher identity, coordinate differentiation gives

$$\mathcal{D}\partial_I M_i = \partial_I \mathcal{D}M_i + r \sum_{\varpi \neq S \subseteq I} (\partial_S M_k) \partial_k \partial_{\Gamma_S S} M_i.$$

Insert (4.1) and multiply by  $\rho^{-q}$ . When all derivatives pass inside the adjoint divergence, the result is  $\nabla^* U_{q+1}$ . In the other terms they hit the score  $y + r\rho M_\rho$ . A derivative hitting its linear part contributes  $qU_q/\rho$ , canceled by differentiating the prefactor  $\rho^{-q}$ . The nonlinear score terms and the material/spatial commutator terms are identical after scaling: each is

$$r\rho \sum_{\varpi \neq S \subseteq I} (U_{|S|})_{k,S} (U_{q-|S|+1})_{i,k,\Gamma_S S}.$$

This proves (4.2). Each contraction retains at least one free slot in each tensor.

Finally differentiate the adjoint identity against a transported scalar test, componentwise in the other slots. The terms involving  $\mathcal{D}\phi$  cancel. The gradient commutator is

$$\mathcal{D}\partial_k \phi - \partial_k \mathcal{D}\phi = r(\partial_k M_j) \partial_j \phi.$$

Moving it to the other side by the adjoint relation gives (4.3). All coefficients in the final formulas are nonsingular at zero, so the extensions follow from Proposition 3.2.  $\square$ 

## 4.2 Contractions and the expressions they generate

Before iterating the material identities, we isolate the norm estimate that makes their product terms harmless. Each coordinate slot represents a copy of  $\mathbb{R}^d$ . Contracting one slot of each of two tensors means summing the product over one common coordinate, leaving every other slot free. The restriction to one slot is what lets us interpret the operation as matrix composition.

<span id="page-12-0"></span>**Lemma 4.2** (A single contraction). *Let  $A$  and  $B$  be tensors, and contract one slot of  $A$  with one slot of  $B$ , leaving at least one free slot in each. For any nontrivial split of the resulting free slots there are nontrivial splits of  $A$  and  $B$  such that*

$$|A * B|_{\text{split}} \leq |A|_{\text{split}} |B|_{\text{split}}.$$

*Proof.* Call the two sides of the required output split the input and output sides. Orient the contracted index from one factor to the other. If all free slots of one factor lie on the same side, its contracted slot must be placed on the opposite side of that factor's unfolding. These requirements are compatible: incompatibility would put every free slot of the result on one side, contrary to the hypothesis. If a factor already has free slots on both sides, it imposes no requirement on the orientation. With the resulting orientation, the contraction is composition of the two matrix actions, with identities on the unused input and output coordinates and with coordinate permutations. Identities and these permutations have operator norm one. Submultiplicativity proves the assertion.  $\square$ 

We can now specify exactly which tensor formulas will be estimated. This also records which contractions may occur: contracting two slots of a single tensor is not one of the allowed operations.

<!-- page 14 -->

<span id="page-13-0"></span>Definition 4.3 (Tensor expressions and their weights). A tensor expression is a finite formula built by the following rules.

1. For each integer  $q \geq 1$ ,  $U_q/L$  is an expression with  $q + 1$  free slots and weight  $q - 1$ .
2. A permutation of the free slots preserves the weight.
3. Two expressions may be contracted on one chosen slot each, provided each factor retains at least one free slot. The resulting weight is the sum of their weights.
4. An adjoint divergence on a chosen free slot is allowed when at least two free slots remain. It increases the weight by one.

The formula specifies its leaves, their orders, and the slots used at each operation. This finite syntactic data is independent of  $d, \rho, x, r$  and of the potential. Repeated occurrences are treated as separate factors, even when their values agree.

For example,  $\nabla^*(U_2/L)$  has two free slots and weight two, whereas  $\nabla^*(U_1/L)$  is not an expression under these rules: it has vector output. The latter is precisely the operation we will reserve for the final  $\sqrt{d}$  estimate. If  $E$  is an expression,  $\nabla^j E$  has  $j$  additional free derivative slots, and a split may place any of these slots on either side. The next theorem bounds all such splits simultaneously. Its dependence on  $j$  and  $p$  is explicit because its proof must later take a moment order growing with  $\log d$ .

For a related Gaussian result, Chen et al. [8, Theorem 1.1 and Corollary 1.4] prove sharp divergence inequalities with Hilbert–Schmidt derivative norms. Here we require estimates under the generally non-Gaussian law  $\xi_\rho$  that retain every matrix split through the contractions and adjoint divergences in Definition 4.3.

<span id="page-13-2"></span>**Theorem 4.4** (Tensor divergence bound). *Let  $E$  be a tensor expression of weight  $k$  in Definition 4.3. There is a constant  $C_E \geq 1$ , depending only on that finite formula, such that for every integer  $j \geq 0$ , every real  $2 \leq p < \infty$ , every  $0 \leq \rho < 1$ , and every nontrivial split,*

<span id="page-13-1"></span>
$$\left\| |\nabla^j E|_{\text{split}} \right\|_{L^p(\xi_o)} \leq C_E^{j+1} (p + j + \log(d + 1))^{C_E(j+1)} (\sqrt{a})^{-(k+j)}. \quad (4.4)$$

The same CE works for all j, p, d, ρ, x, r. In particular it is not restricted to fixed derivative or moment orders.

Proof. We induct on the finite construction of E, proving all derivative and moment orders simultaneously. Permutations and single contractions follow directly from the preceding lemma. For a divergence, we first integrate by parts in a high trace moment. The resulting coordinate sums can be arranged as a composition of matrix unfoldings with only one closing trace. We then choose the moment large enough to absorb that trace’s dimension factor.

For a normalized jet,  $\nabla^j U_q = \rho^j U_{q+j}$ , so Proposition 3.2 proves the assertion after enlarging a constant depending on  $q$ . Permutations cause no change. For a contraction, distribute the derivatives by Leibniz, use Lemma 4.2 on each summand, and use the inductive estimates at exponent  $2p$  on both factors. The number of Leibniz summands is at most  $2^j$ . Their weights and derivative orders add, giving (4.4) with an enlarged fixed constant.

It remains to consider  $E = \nabla^*V$ , where  $V$  has weight  $k_V$  and  $E$  has at least two slots. Commute the  $j$  derivatives past the divergence. Apart from

$$T = \nabla^*(\nabla^j V),$$

<!-- page 15 -->

the terms are single contractions of  $\nabla^{j-h}V$  with an order- $h$  derivative of the score,  $1 \leq h \leq j$ . Both factors retain slots. The score derivative is bounded pointwise by a constant of the form  $C^h h^{Ch} (\sqrt{a})^{-(h-1)}$ , by (3.5)–(3.6). Lemma 4.2, the inductive hypothesis, and Leibniz multiplicities therefore give the required bound for all these terms, even with exponent  $k_V + j - 1$  in place of the larger allowed exponent  $k_V + j + 1$ . It remains to bound  $T$ .

**Removing the adjoints.** Fix an unfolding of  $T$ , with both sides nonempty, and an integer  $s \geq 1$ .

Pointwise,

$$\|T\|_{\text{op}}^{2s} \leq \text{tr}((TT^T)^s).$$

Expand the trace by coordinate indices. It contains  $2s$  labeled primary factors, each an adjoint divergence of  $\nabla^j V$ . Their free slots are joined in the alternating trace cycle; the two bundles incident to each primary factor are nonempty.

Remove adjoint divergences one at a time by integration by parts. For a chosen primary, its adjoint differentiates the product of the other factors, never its own inside field. If a derivative hits a remaining adjoint, use

$$\partial_i(\nabla^* W) = \nabla^*(\partial_i W) + (\partial_i \partial_k H_\rho) W_k.$$

The first term leaves that adjoint to be processed later. The second consumes it and creates a Hessian factor joining the two divergence indices. A later derivative may also hit a previously created Hessian factor. After all adjoints have been removed, a typical term has primary factors  $\nabla^{j+e_i} V$ ,  $1 \leq i \leq 2s$ , and  $n_H$  factors  $\nabla^{h_v} \nabla^2 H_\rho$ . The bookkeeping identity is

<span id="page-14-0"></span>$$\sum_{i=1}^{2s} e_i + \sum_{v=1}^{n_H} h_v + 2n_H = 2s. \quad (4.5)$$

Indeed, a removed adjoint either adds one derivative or pairs with another adjoint to create a Hessian. Each step has at most  $Cs$  possible target factors and at most two commutator terms, so there are at most  $(Cs)^{Cs}$  resulting terms.

We use a graph only to describe these explicit coordinate sums. Its primary vertices are the  $2s$  labeled tensor factors; a Hessian vertex represents one factor  $\nabla^{h_v} \nabla^2 H_\rho$ . An edge represents a pair of tensor slots summed over a common coordinate, and a bundle represents several such edges. Three properties will control its contraction. All original trace bundles remain. Every new direct edge connects distinct primary factors, because an adjoint never differentiates its own inside field. Finally, each Hessian factor has at least two distinct primary neighbors, the pair that created it, and there are no Hessian-to-Hessian edges. Later derivatives only add further primary-to-Hessian edges. These statements remain true if some derivatives had already been commuted inside an unprocessed adjoint.

**Opening the trace.** Choose one bundle in the original trace cycle and cut it, leaving its  $b \geq 1$  indices unsummed at the two ends. All remaining original bundles form a chain through the  $2s$  primary factors. Order these factors along that chain. For each Hessian factor, its two distinct creating primaries have different positions, so we can place it strictly between its earliest and latest primary neighbors. No edge joins two Hessians, so these placements impose no competing condition. Order Hessians occupying the same interval arbitrarily, and orient every uncut edge from its earlier factor to its later factor. The  $b$  cut indices enter the first primary and leave the last one.

Every tensor has both an input and an output in this ordering. An interior primary receives one original chain bundle and sends the next; at the two endpoints the cut bundle supplies the missing side. A Hessian receives an edge from an earlier neighbor and sends an edge to a later one.

<!-- page 16 -->

*[Diagram: boxes $P_1, P_2, P_3, P_4$ in a row, joined left to right by thick arrows, with an "input" arrow entering $P_1$ and an "output" arrow leaving $P_4$. A circle $\mathcal{H}$ above the row, labeled "order $P_1, P_2, \mathcal{H}, P_3, P_4$", receives a thin arrow from $P_1$ and sends a thin arrow to $P_3$. Two thin curved arrows run from $P_2$ to $P_4$. A dashed line joins the output back to the input, labeled "the sole closing trace: cost $d^b$".]*

<span id="page-15-1"></span>Figure 1: A schematic term with four primary tensors  $P_i = \nabla^{j+e_i}V$  after removing the adjoint divergences. Thick arrows are the surviving trace-chain bundles; thin arrows are new contracted indices. Here  $\mathcal{H} = \nabla^2 H_\rho$  is the Hessian factor, inserted between its first and last primary neighbors. The arrows specify matrix inputs and outputs, so every factor acts across a nontrivial split. The dashed closure is the one trace in (4.6); its cost  $d^b$  becomes bounded after taking a sufficiently high moment root.

Thus all the matrix unfoldings used below are nontrivial splits, exactly as required by the induction hypothesis.

Here is an explicit matrix-composition interpretation. Immediately before processing a factor, retain one copy of  $\mathbb{R}^d$  for each index whose earlier endpoint has been processed but whose later endpoint has not. The initial space is  $(\mathbb{R}^d)^{\otimes b}$ , belonging to the cut inputs. Permute these tensor coordinates so that the incoming indices of the next factor are adjacent. Apply that factor's matrix unfolding to them and the identity to all other retained coordinates; then permute the outputs into the new retained list. Matrix multiplication performs precisely the sums over the incoming indices. Induction over the factors therefore accounts for every uncut index once and leaves only the  $b$  cut outputs at the end. If  $Q$  denotes the resulting map from  $(\mathbb{R}^d)^{\otimes b}$  to itself, then

$$\|Q\|_{\text{op}} \leq \prod_{i=1}^{2s} |\nabla^{j+e_i} V|_{\text{split}} \prod_{v=1}^{n_H} |\nabla^{h_v} \nabla^2 H_\rho|_{\text{split}}.$$

Indeed coordinate permutations and the intervening identity maps have operator norm one. Closing the original cut is now exactly a single matrix trace, so the absolute value of this completely contracted term is at most

<span id="page-15-0"></span>
$$|\operatorname{tr} Q| \leq d^b \|Q\|_{\operatorname{op}}. \quad (4.6)$$

This argument explains why other undirected cycles introduce no further dimension factor: their coordinate sums have already been performed by the matrix compositions. Figure 1 shows a possible ordering.

**Uniform high-moment bookkeeping.** The coordinate expansion and its contraction estimate are now complete. It remains to verify that their constants allow  $s$  to grow with  $d$  and  $j$ . Apply the induction hypothesis to every primary factor with moment exponent  $2s$ , and use the pointwise Hessian estimates on all other factors. There are exactly  $2s$  random primary factors, so Hölder's inequality uses no larger exponent. The power of  $1/\sqrt{a}$  before taking the  $2s$ -th root is at most

$$2s(k_V + j) + \sum_i e_i + \sum_v h_v \leq 2s(k_V + j + 1).$$

<!-- page 17 -->

Since  $e_i, h_v \leq 2s$ , all polynomial bases in the inductive estimates are at most  $C(s + j + \log(d + 1))$ . The total exponent of those bases is at most

$$C \left( 2s(j + 1) + \sum_i e_i + \sum_v (h_v + 1) \right) \leq C' s(j + 1),$$

using (4.5). The term count  $(Cs)^{Cs}$  is absorbed in the same bound. The cut bundle uses only the original free slots of  $T = \nabla^*(\nabla^j V)$ , not the new indices introduced by integration by parts. Consequently  $b \leq j + C_V$ , where  $C_V$  depends only on the fixed number of slots of  $V$ , and not on  $s$ . We have proved

$$\mathbb{E} \|T\|_{\text{op}}^{2s} \leq d^{j+C_V} [C(s + j + \log(d + 1))]^{Cs(j+1)} (\sqrt{a})^{-2s(k_V+j+1)}.$$

Choose  $s$  to be the smallest positive integer satisfying  $2s \geq p$  and  $s \geq (j + C_V) \log(d + 1)$ , increasing  $C_V$  if necessary. Then  $d^{(j+C_V)/(2s)} \leq e^{1/2}$  and

$$s \leq C_V (p + (j + 1) \log(d + 1)).$$

The expression on the right is bounded by a fixed multiple of  $(p + j + \log(d + 1))^2$ . Taking the  $2s$ -th root, using monotonicity of probability-space  $L^p$  norms, and increasing  $C_E$  now gives (4.4) with  $k = k_V + 1$ .

All integration-by-parts identities above are legitimate for each finite  $j, s, d$  and each  $\rho < 1$ . Indeed, the conditional-integral regularity in Proposition 3.2, together with the score formula, gives polynomial growth for every field and derivative appearing in the finite expansion. The laws  $\xi_\rho$  have Gaussian tails. Cutoffs therefore justify the identities with vanishing boundary terms. Uniformity in growing  $s$  is supplied by the explicit estimates after the identities, not by an unproved uniform regularity assertion. This completes the induction.  $\square$ 

### 4.3 One final vector dimension factor

The preceding theorem controls every tensor expression while at least two slots remain. Only the last divergence producing a vector will cost a  $\sqrt{d}$  factor. The following elementary identity makes that cost explicit.

<span id="page-16-1"></span>**Lemma 4.5** (Frobenius divergence estimate). *Let  $\mu(dy) \propto e^{-H(y)} dy$ , where  $H \in C^2(\mathbb{R}^d)$  has bounded Hessian and  $\mu$  has Gaussian tails. Let  $V$  be a smooth tensor field with a distinguished divergence slot and with  $V, \nabla V \in L^2(\mu)$  in Frobenius norm. Then*

<span id="page-16-0"></span>
$$\|\nabla^* V\|_{F,2} \leq C(\|V\|_{F,2} + \|\nabla V\|_{F,2}), \quad (4.7)$$

where  $C$  depends only on  $\|\nabla^2 H\|_{\text{op},\infty}$ , and is independent of  $d$  and the number of remaining tensor slots. For  $H = H_\rho$  it is an absolute constant.

*Proof.* First take a compactly supported smooth vector field, so that the output is scalar. Integrating by parts twice gives

$$\int (\nabla^* V)^2 d\mu = \int \sum_{i,j} [(\partial_i V_j)(\partial_j V_i) + V_i(\partial_{ij} H)V_j] d\mu.$$

The first term is bounded in absolute value by  $|\nabla V|_F^2$ , and the second by  $\|\nabla^2 H\|_{\text{op}} |V|^2$ . For tensor output, apply the scalar identity to each fixed collection of remaining indices and sum. Taking a

<!-- page 18 -->

square root proves (4.7) for compactly supported fields. For general  $V$ , multiply by smooth cutoffs  $\chi_R$  equal to one on the ball of radius  $R$ , with  $|\nabla \chi_R| \leq C/R$ . Then  $\chi_R V \rightarrow V$  and  $\nabla(\chi_R V) \rightarrow \nabla V$  in  $L^2(\mu)$ , while their adjoint divergences converge pointwise. Fatou's lemma proves the stated estimate. All fields to which we apply it have polynomially growing derivatives and hence satisfy the required integrability.  $\square$ 

**Corollary 4.6** (Derivatives along transported paths). *For each fixed integer  $m \geq 1$ ,*

<span id="page-17-1"></span>
$$\|\mathcal{D}^m M_\rho\|_{L^2(\xi_\rho)} \leq \text{polylog}(d) L \sqrt{d} a^{-m}. \quad (4.8)$$

*For fixed integers  $q \geq 1$ ,  $m \geq 0$ , and fixed real  $2 \leq p < \infty$ , every nontrivial split satisfies*

<span id="page-17-0"></span>
$$\||\mathcal{D}^m U_q|_{\text{split}}\|_{L^p(\xi_\rho)} \leq \text{polylog}(d) L(\sqrt{a})^{-(q-1+2m)}. \quad (4.9)$$

*The constants hidden in  $\text{polylog}(d)$  may depend on  $m, q, p$  when these parameters occur, but are uniform in  $\rho$ , the primitive center, scale, and oracle.*

*Proof.* Iterate Lemma 4.1, using the product rule on contractions. Replacing  $U_q$  by  $\nabla^* U_{q+1}$  raises weight by two. Replacing it by one of the contracted products in (4.2) does not raise weight: the two jet weights sum to  $q - 1$ . The commutator (4.3) inserts  $DM_\rho = \rho U_1$  of weight zero on the divergence slot. Every additional jet factor  $L$  is accompanied by a factor  $r$ , so, after retaining one overall  $L$ , the extra factors are powers of  $l = rL \leq 1$ . Scalar coefficients are fixed polynomials in  $\rho$  and remain bounded under the fixed number of differentiations. Starting from a jet  $U_q$ , all divergences retain at least two free slots, and all contractions retain a slot of each factor. The resulting terms are therefore expressions of Theorem 4.4, of weight at most  $q - 1 + 2m$ . Its case  $j = 0$  proves (4.9).

Starting instead from  $M$ , the first identity is  $\mathcal{D}M = \nabla^* U_1$ . Its outermost divergence remains a divergence to a vector under further material differentiations. Inside it, the same construction gives finitely many normalized expressions of weight at most  $2(m - 1)$ , each with one overall factor  $L$ . Apply Lemma 4.5 at this outermost operation. For a tensor with at least two slots, its Frobenius norm is at most  $\sqrt{d}$  times the operator norm of an unfolding that puts one coordinate slot on one side: that matrix has at most  $d$  singular values. Thus Theorem 4.4, for  $j = 0, 1$  and  $p = 2$ , bounds the right side of (4.7) by

$$\text{polylog}(d) L \sqrt{d} (\sqrt{a})^{-(2m-1)} \leq \text{polylog}(d) L \sqrt{d} a^{-m}.$$

This is (4.8).  $\square$ 

To see the quantitative connection with quadrature, start the transport at its correct marginal and put  $Q_\rho = M_\rho(Y_\rho)$ . Proposition 3.3 ensures that  $Y_\rho \sim \xi_\rho$ , so (4.8) bounds  $\|Q_\rho^{(m)}\|_2$  for every probability time. On a cell  $[\rho_0, \rho_1] \subset [0, 1)$  of length  $h_c$ , Taylor's integral remainder and the  $L^2$  triangle inequality give, for every  $\rho \in [\rho_0, \rho_1]$ ,

$$\left\| Q_\rho - \sum_{h=0}^{m-1} \frac{(\rho - \rho_0)^h}{h!} Q_{\rho_0}^{(h)} \right\|_2 \leq \frac{h_c^m}{m!} \sup_{t \in [\rho_0, \rho_1]} \|Q_t^{(m)}\|_2 \leq C_m \text{polylog}(d) L \sqrt{d} h_c^m (1 - \rho_1^2)^{-m}.$$

In particular, for a mesh ratio  $\theta > 0$ , the condition  $h_c \leq \theta(1 - \rho_1)$  makes this remainder at most  $C_m \text{polylog}(d) L \sqrt{d} \theta^m$ . This is a supremum of deterministic RMS bounds; it does not require an expected supremum over a random trajectory. The proof of Proposition 6.1 uses this cancellation between cell length and endpoint singularity in polynomial quadrature. Before constructing those finite formulas, we use the material identity itself to produce a stationary flow whose path integral represents a noisy mean.

<!-- page 19 -->

<span id="page-18-0"></span>

## 5 A stationary flow for noisy means

The probability transport turns conditional means into samples. We now construct the complementary operation: a path integral whose law is  $N(u, s^2 I_d)$  for a prescribed  $s > 0$ . The key is to represent the centered observable  $M_* - u$  as a matrix adjoint divergence. That matrix couples a position with law  $\xi_*$  to a Gaussian momentum while preserving their product law; integrating the momentum equation then produces the noisy mean. This is still an exact mathematical construction: both its velocity and its ideal initial law will need to be implemented later.

Retain the primitive and interpolation notation of Sections 2–4. Thus  $L = \lambda r$ ,  $l = \lambda r^2 \leq 1/2$ ,  $M_0 = u$ , and the symmetric first jet satisfies  $DM_\rho = \rho U_1$ . Fix

$$0 < R < 1/2, \quad b_* = (1 - R^2)^{1/2},$$

and use a star for evaluation at  $\rho = b_*$ . The positive smoothing radius  $R$  keeps all coefficients smooth, although  $F$  itself is only  $C^2$ . In this section  $\rho$  is the Gaussian-interpolation parameter; the new stationary flow will use a separate time variable  $t$ .

## 5.1 Transport Jacobians and the zero endpoint

Let  $T_\rho = T_{\rho \rightarrow b_*}$  denote the probability transport (3.8) from time  $\rho$  to time  $b_*$ . Given a terminal position  $y$ , define

$$Y_\rho(y) = T_\rho^{-1}(y), \quad B_\rho(y) = DT_\rho(Y_\rho(y)) = (DY_\rho(y))^{-1}.$$

In particular,  $Y_{b_*}(y) = y$ . The backward path satisfies  $Y'_\rho = -rM_\rho(Y_\rho)$  with this terminal condition. Its spatial Jacobian  $J_\rho = DY_\rho$  solves

$$J'_\rho = -rDM_\rho(Y_\rho)J_\rho, \quad J_{b_*} = I_d.$$

Differentiating its inverse gives the order of multiplication in

$$B'_\rho = r B_\rho DM_\rho(Y_\rho) = r \rho B_\rho U_1(\rho, Y_\rho), \quad B'_0 = 0. \quad (5.1)$$

The last equality is an exact endpoint identity, not an asymptotic estimate. Also  $\|B_\rho\|_{\text{op}} \leq C$ , because  $r\|DM_\rho\|_{\text{op}} \leq Cl$  and the time interval has length at most one. The following estimates control both spatial differentiation of the kernel and time interpolation of  $B_\rho$ .

<span id="page-18-1"></span>**Lemma 5.1** (Transport derivatives). *For each fixed  $k \geq 1$ , the order- $k$  spatial derivatives of any transport between two times in  $[0, b_*]$ , after subtracting the identity map, have all nontrivial split norms at most*

$$C_k l R^{-(k-1)}.$$
For each fixed  $m \geq 1$  and fixed finite  $p \geq 1$ , uniformly in  $0 \leq \rho \leq b_*$ ,

$$\| \| B_{\rho}^{(m)}(y) \|_{\text{op}} \|_{L^p(y \sim \xi_*)} \leq \text{polylog}(d) l(1 - \rho^2)^{-m}.$$

The constants and the polylogarithmic factor may depend on the fixed orders and on p, but not on the primitive center or scale.

Proof. Differentiate the transport equation with respect to its starting position. Gronwall’s inequality gives a bounded first derivative and an O(l) bound for its difference from Id. For order k > 1, the chain rule has terms consisting of an order-j derivative of the velocity and derivatives of the state

<!-- page 20 -->

of orders  $i_1, \dots, i_j \geq 1$ , where  $i_1 + \dots + i_j = k$ . By (3.4), the outer tensor has every split norm at most  $C_j l R^{-(j-1)}$ . Attach the inner tensors one at a time. Each attachment is a single contraction retaining the outer output and the inner derivative slots, so Lemma 4.2 applies without a dimension factor. Bound a first state derivative by a constant and use the induction hypothesis for all higher state derivatives. Since  $l \leq 1$ , the total power of  $R^{-1}$  is at most

$$(j-1) + \sum_{\nu=1}^j (i_\nu - 1) = k-1,$$

and each forcing term retains the outer factor l. The term involving the unknown order-k state derivative is linear, with coefficient bounded by Cl, and this derivative starts at zero. Gronwall proves the assertion. The same argument with absolute interval lengths applies to transport in the reverse direction.

For the second assertion, write  $C_\rho = rDM_\rho(Y_\rho) = r\rho U_1(\rho, Y_\rho)$ , so that  $B'_\rho = B_\rho C_\rho$ . The product rule expresses  $B_\rho^{(m)}$  as a finite sum of ordered products of  $B_\rho$  and  $k \geq 1$  factors  $C_\rho^{(j_1)}, \dots, C_\rho^{(j_k)}$ , with  $j_1 + \dots + j_k = m - k$ . The zero-order jet bound and (4.9) imply, for every fixed moment order,

$$\left\| \left\| C_{\rho}^{(j)} \right\|_{\text{op}} \right\|_{L^p} \leq \text{polylog}(d) l(1 - \rho^2)^{-j}.$$

Here the path estimates apply because inverse transport sends  $y \sim \xi_*$  to  $Y_\rho(y) \sim \xi_\rho$ . Apply Hölder with sufficiently high fixed moments to each product. Using  $l^k \leq l$  and  $(1 - \rho^2)^{-(m-k)} \leq (1 - \rho^2)^{-m}$  gives the claimed conservative exponent. Moments below one, if desired, follow from the  $L^1$  bound.  $\square$ 

## 5.2 A kernel for the centered observable

For a matrix field  $K$ , define its row-wise adjoint divergence by

$$(\nabla_{\xi_*}^* K)_i = \sum_j \{-\partial_j K_{ij} + (\partial_j H_*) K_{ij}\}.$$
Thus  $\nabla_{\xi_*}^* K = h$  means  $\mathbb{E}_{\xi_*}[h_i \phi] = \mathbb{E}_{\xi_*} \sum_j K_{ij} \partial_j \phi$  for smooth compactly supported scalar tests  $\phi$ .

We seek this identity with  $h = M_* - u$ .

This is a Stein-type integration-by-parts identity. A classical coordinate Stein kernel for a law  $\xi$  represents the observable  $y - \mathbb{E}_\xi y$  instead. Courtade, Fathi and Pananjady construct such kernels from spectral-gap assumptions [14, arXiv version 2, Definition 2.1 and Theorem 2.4]. Our observable is  $M_* - u$ ; its mean is zero by conditional expectation. The transport formula below supplies its particular adjoint-divergence representation together with pointwise derivative bounds. Those bounds are needed for quadrature and do not follow from the cited existence statement. We do not require  $K$  to be symmetric or positive.

Define

$$K(y)^T = \int_0^{b_*} B_\rho(y) U_1(\rho, Y_\rho(y)) \, d\rho = \frac{1}{r} \int_0^{b_*} B'_\rho(y) \frac{d\rho}{\rho}. \quad (5.2)$$

The first integral defines the integrand at zero in the second formula:  $B'_\rho/(r\rho) = B_\rho U_1(\rho, Y_\rho)$  extends smoothly there. The transpose is essential: the adjoint divergence will act on the rows of  $K$ , while the position velocity will use  $K^T$ .

Lemma 5.2 (The centering kernel). The field K is smooth and satisfies

$$\nabla_{\xi_*}^* K = M_* - u, \quad \|K(y)\|_{\text{op}} \leq CL.$$

<!-- page 21 -->

*Proof.* Fix an output coordinate  $i$  and a smooth compactly supported scalar function  $\phi$ . The transported test  $\phi \circ T_\rho$  has zero material derivative: it is constant along each probability-transport path. Differentiate its product with  $M_{\rho,i}$  under the transported laws. Lemma 4.1 gives  $\mathcal{D}M_\rho = \nabla_{\xi_\rho}^* U_1$ , so integration by parts and the chain rule yield

$$\frac{d}{d\rho} \mathbb{E}_{\xi_\rho} [M_{\rho,i} \phi \circ T_\rho] = \mathbb{E}_{\xi_\rho} \sum_{j,k} (U_1)_{ik} (DT_\rho)_{jk} (\partial_j \phi) \circ T_\rho.$$

Smooth transport on the compact time interval and Gaussian tails justify differentiation; alternatively the test can first be cut off and the resulting identities passed to the limit. Push the expectation forward to  $y \sim \xi_*$ . Since  $U_1$  is symmetric, its coefficient of  $\partial_j \phi(y)$  is

$$\sum_k (U_1)_{ik} (\rho, Y_\rho(y)) (B_\rho(y))_{jk} = (B_\rho(y) U_1 (\rho, Y_\rho(y)))_{ji}.$$

The terminal expectation is  $\mathbb{E}_{\xi_*} [M_{*,i} \phi]$ . At zero,  $M_0 = u$  and  $(T_0)_\# \xi_0 = \xi_*$ , so the initial expectation is  $u_i \mathbb{E}_{\xi_*} \phi$ . Integrating the displayed derivative in  $\rho$  proves

$$\mathbb{E}_{\xi_*} [(M_{*,i} - u_i) \phi] = \mathbb{E}_{\xi_*} \sum_j K_{ij} \partial_j \phi.$$

This proves the adjoint-divergence identity weakly, and smoothness makes it a pointwise identity.

For the bounds,  $\|B_\rho\|_{\text{op}} \leq C$  and  $\|U_1\|_{\text{op}} \leq CL$  immediately give  $\|K\|_{\text{op}} \leq CL$ . For a positive-order spatial derivative, use Lemma 5.1 on both  $DT_\rho$  and  $Y_\rho$ . An order- $j$  derivative of  $DT_\rho$  has all split norms at most  $C_j l R^{-j}$ , and an order- $j$  derivative of  $U_1$  has all split norms at most  $C_j L R^{-j}$  by (3.4). When these fields are composed with  $Y_\rho$ , attach each chain-rule tensor by a single edge as in the preceding lemma. First derivatives of  $Y_\rho$  are bounded, and a derivative of order  $i > 1$  costs  $C_i l R^{-(i-1)}$ . Every order- $j$  term in the product has total cost at most  $C_j L R^{-j}$ , since  $l \leq 1$ . Each factor retains free slots, so the single-contraction bound preserves every nontrivial split. Integrating over an interval of length at most one proves the assertion. All orders are smooth by Gaussian conditional integration and the smooth transport on  $\rho \leq b_* < 1$ ; this uses no higher derivatives of the original unsmoothed gradient.  $\square$ 

### 5.3 Stationarity and the path integral

The following dynamics specialize the skew-matrix construction of Ma, Chen and Fox [20, Section 2.1, Equation (3), Theorem 1]. The transport-derived  $K$  makes the momentum displacement encode  $M_* - u$ . We prove completeness and invariance directly, since a formal stationary-density calculation alone would not ensure a solution exists for the full integration interval.

<span id="page-20-2"></span>**Proposition 5.3** (A noisy mean from a path integral). *For  $s > 0$ , let  $(Y_0, G_0)$  have law  $\xi_* \otimes N(0, I_d)$  and solve*

<span id="page-20-0"></span>
$$\dot{Y}_t = -K(Y_t)^T G_t / s, \quad \dot{G}_t = (M_*(Y_t) - u) / s. \quad (5.3)$$

*The solution exists for every finite time, and its law remains  $\xi_* \otimes N(0, I_d)$ . In particular,*

<span id="page-20-1"></span>
$$sG_0 + \int_0^1 M_*(Y_t) dt \stackrel{\text{law}}{=} u + sG, \quad G \sim N(0, I_d). \quad (5.4)$$

*Proof.* The vector field  $v$  in (5.3) is smooth and hence locally Lipschitz. The bound on  $K$  and the global Lipschitz bound on  $M_*$  imply  $|v(y, g)| \leq C_{x,r,s} (1 + |y| + |g|)$ . Gronwall's inequality therefore prevents a solution from escaping to infinity in finite positive or negative time. Local uniqueness

<!-- page 22 -->

gives a complete smooth flow $\Phi_t$, with inverse $\Phi_{-t}$. We only need local Lipschitz continuity here; the factor G does not in general give a globally Lipschitz joint vector field.

Write the product density as

$$p(y, g) = (2\pi)^{-d/2} \exp(-H_*(y) - |g|^2/2).$$

Differentiating in the position and momentum variables separately, with the row convention of the kernel lemma, gives

$$\operatorname{div}_y(pv_Y) = \frac{p}{s} \sum_i g_i(\nabla^*_{\xi_*} K)_i = \frac{p}{s} g \cdot (M_* - u), \quad \operatorname{div}_g(pv_G) = -\frac{p}{s} g \cdot (M_* - u).$$

Thus $\operatorname{div}(pv) = 0$. The Jacobian formula for the complete flow now yields, pointwise,

$$\frac{d}{dt} \{p(\Phi_t(z)) \det D\Phi_t(z)\} = \operatorname{div}(pv)(\Phi_t(z)) \det D\Phi_t(z) = 0.$$

The determinant starts at one and stays positive. Change of variables therefore proves that $\Phi_t$ preserves the probability density p.

For later differentiation it is useful to record the same cancellation as an operator identity. Relative to the product law, the Lie derivative is

<span id="page-21-0"></span>
$$\mathcal{L} = \nabla^* A \nabla, \quad A = \begin{pmatrix} 0 & K^T/s \\ -K/s & 0 \end{pmatrix}. \quad (5.5)$$

Indeed the second-order part vanishes by skew symmetry. The first-order coefficients are  $-K^T g/s$  in position and  $\nabla^*_{\xi_*} K/s = (M_* - u)/s$  in momentum, exactly as in (5.3).

Finally, integrating the momentum equation over $[0, 1]$ gives the pathwise identity

$$sG_0 + \int_0^1 M_*(Y_t) dt = u + sG_1.$$

Stationarity makes  $G_1$  a standard Gaussian, proving (5.4).

Stationarity also makes  $G_1$  independent of  $Y_1$ . It does not assert that  $G_1$  is independent of the initial anchors  $(Y_0, G_0)$ . The exact mean  $u = M_0$  remains in the momentum velocity, and the proposition assumes an ideal sample from  $\xi_*$ . Thus the proposition is a comparison construction, not yet an oracle routine. Section 6 will express its approximation by finitely many exact mean evaluations; Section 7 will replace every such evaluation, including  $M_0$ . The displayed output itself needs no separate addition of  $u$ .

## 5.4 Derivatives on a stationary trajectory

To approximate the path integral by high-order quadrature, we need bounds on time derivatives at each fixed time. Stationarity allows these bounds to be proved in the fixed product measure. The following lemma separates that argument from the particular kernel and avoids requiring a bound on the supremum of a random path.

<span id="page-21-1"></span>**Lemma 5.4** (Stationary time derivatives). *Fix  $0 < R \leq 1$ . Let a smooth probability density on  $\mathbb{R}^n$ , with  $n \leq Cd$ , have Gaussian tails and negative logarithm  $H$ . Assume its Hessian is bounded and that every positive-order score derivative  $\nabla^j \nabla H$  has every one-slot split norm at most  $C_j R^{-(j-1)}$ , for  $j \geq 1$ . Here a one-slot split isolates one tensor slot as the matrix input and groups all remaining*

<!-- page 23 -->

slots as its output. Suppose a stationary autonomous flow has Lie derivative  $\mathcal{L} = \nabla^* A \nabla$ , where the adjoint is for this density,  $A$  is skew symmetric, and

$$|\nabla^j A|_{one-slot split} \leq C_j \alpha R^{-j} \quad (j \geq 0)$$

for every one-slot split. Let  $\phi_0$  be smooth and scalar- or vector-valued, with

$$|\nabla^j \phi_0|_F \leq C_j a_0 \sqrt{d} R^{-j} \quad (j \geq 1).$$

Assume the fields and all derivatives used have polynomial growth. Then, for each fixed  $k \geq 1$ , the order- $k$  time derivative of  $\phi_0$  on the stationary flow has RMS norm at most

$$C_k a_0 \sqrt{d} (\alpha R^{-2})^k. \quad (5.6)$$

*Proof.* Put  $\phi_k = \mathcal{L}^k \phi_0$ . We prove, for  $j \geq 0$  and  $k \geq 1$ , the stronger estimate

<span id="page-22-0"></span>
$$\|\nabla^j \phi_k\|_{F,2} \leq C_{j,k} a_0 \sqrt{d} \alpha^k R^{-(j+2k)}. \quad (5.7)$$

For  $k = 0$  the same bound is assumed only for  $j \geq 1$ , which suffices: the iteration differentiates  $\phi_{k-1}$  before multiplying by  $A$ . All  $L^2$  norms below are for the invariant density.

Set  $V = A \nabla \phi_{k-1}$ . Leibniz's rule and the induction hypothesis give, for each  $h \geq 0$ ,

$$\|\nabla^h V\|_{F,2} \leq C_{h,k} a_0 \sqrt{d} \alpha^k R^{-(h+1+2(k-1))}.$$

To see why no dimension factor appears, in each coefficient tensor  $\nabla^v A$  isolate the slot contracted against the gradient of  $\phi_{k-1}$ . Its one-slot operator norm multiplies the Frobenius norm of the other factor. Summing the finitely many Leibniz terms preserves the displayed estimate.

Now commute  $j$  derivatives past the adjoint divergence in  $\phi_k = \nabla^* V$ . The main term is  $\nabla^* (\nabla^j V)$ . The Frobenius estimate (4.7) bounds its  $L^2$  norm by a constant times  $\|\nabla^j V\|_{F,2} + \|\nabla^{j+1} V\|_{F,2}$ . These two terms have powers  $R^{-(j+2k-1)}$  and  $R^{-(j+2k)}$ , respectively. Each remaining commutator contracts an order- $v$  derivative of the score,  $1 \leq v \leq j$ , with  $\nabla^{j-v} V$ . The coefficient's one-slot norm again suffices; the total exponent of  $R^{-1}$  is

$$(v-1) + (j-v+1+2(k-1)) = j+2k-2.$$

All these terms are bounded by (5.7) because  $0 < R \leq 1$ . This closes the induction, including  $j = 0$  for  $k \geq 1$ . Gaussian tails and polynomial growth justify the integrations by parts through cutoffs.

Along an autonomous trajectory, the  $k$ th time derivative of  $\phi_0$  is  $\phi_k$  evaluated at the current state. Stationarity identifies its RMS norm at every time with the fixed-measure norm in (5.7) for  $j = 0$ .  $\square$ 

For (5.3), the ambient dimension is  $2d$ , and (5.5) satisfies the lemma's coefficient bounds with  $\alpha = L/s$ . The product potential is  $H_*(y) + |g|^2/2$ ; its score-derivative bounds follow from (3.4) and the Gaussian factor. For the joint state take  $a_0 = 1$ : its first derivative has Frobenius norm  $\sqrt{2d}$  and all higher derivatives vanish. For  $M_*$  take  $a_0 = L$ . Indeed, isolating any derivative slot in (3.4) gives a matrix with input dimension  $d$ , so passage from its operator norm to its Frobenius norm costs at most  $\sqrt{d}$ . Consequently, at every stationary time,

$$\left\| \frac{d^k}{dt^k} (Y_t, G_t) \right\|_2 \leq C_k \sqrt{d} ((L/s) R^{-2})^k, \quad \left\| \frac{d^k}{dt^k} M_*(Y_t) \right\|_2 \leq C_k L \sqrt{d} ((L/s) R^{-2})^k.$$

<!-- page 24 -->

The strict radius choice  $0 < R < 1/2$  made for this construction satisfies the abstract lemma's  $0 < R \leq 1$  hypothesis.

We also need an initial displacement estimate for the later iteration. Conditional expectation and the primitive Poincaré inequality give

At every stationary time,  $G_t$  is independent of  $Y_t$ , hence

$$\mathbb{E}_{\xi_*} |M_* - u|^2 \leq \mathbb{E}_{\nu} |f - u|^2 \leq CL^2 d.$$
is independent of  $Y_t$ , hence

$$\mathbb{E} |K(Y_t)^T G_t|^2 = \mathbb{E} \|K(Y_t)\|_F^2 \leq CL^2 d.$$

Integrate the velocity and apply Minkowski’s inequality to obtain

<span id="page-23-3"></span>
$$\|(Y_t, G_t) - (Y_0, G_0)\|_2 \leq Ct(L/s)\sqrt{d} \leq C(L/s)\sqrt{d} \quad (0 \leq t \leq 1). \quad (5.8)$$

These are fixed-time RMS estimates for the exact stationary flow. They give the derivative and starting-error bounds used in the next section to approximate its path integral by finite formulas.

<span id="page-23-0"></span>

## 6 Finite formulas for the two flows

We now turn the probability transport and the stationary centering flow into finite formulas in conditional means. The formulas must meet two requirements at once. Their error on the prescribed input law must be small, and each new mean must be evaluated at a center that is an affine expression in earlier mean values, with scalar coefficients and controlled size. The latter property permits the recursive implementation in the next section.

The main conclusion is Theorem 6.7. Its proof has three numerical steps. Global Picard iteration discretizes probability transport without making the dependency depth proportional to the number of time cells. Short harmonic trajectories then give a formula for the vector  $K(y)^T G$  in the centering velocity. Finally, Picard iteration discretizes that stationary flow. Two cancellations are needed in the middle step: a zero derivative removes the singularity at the lower endpoint of the kernel integral, and retaining only a forward transport *correction* cancels its apparent inverse power of the primitive scale  $r$ .

Polynomial collocation of Picard iteration was developed for sampling by Lee et al. [18, Algorithm 2 and Theorem 2.3]; Gaussian smoothing and high-order Picard approximation also appear in Chen et al. [9, Appendix E, Algorithm E.1 and Theorem E.2]. Here we need, in addition, scalar affine formulas whose dependency depth can be fixed before their interpolation order. An exact conditional mean is an analytical node throughout this section. The next section replaces these nodes by finite oracle computations.

Fix an integer  $K_0 \geq 2$  and  $t > 0$  such that

<span id="page-23-2"></span><span id="page-23-1"></span>
$$40(K_0 + 2)t < \frac{1}{4}, \quad R = \delta^t, \quad \psi = \delta^{4t}, \quad h_0 = \delta^w, \quad 0 < w < t. \quad (6.1)$$

The iteration count will first fix a depth bound. We then choose  $w$  and finally the interpolation orders; increasing those orders will not change the depth bound. For the centering flow set  $s = \sigma/2$ , where  $\sigma > 0$  is the parent mean-noise parameter. Thus the centering formula itself will approximate noise of standard deviation  $\sigma/2$ . Throughout its numerical analysis assume

<!-- page 25 -->

For probability transport alone only the corresponding bound on  $l$  is required. All probability-time intervals lie in  $[0, (1 - cR^2)^{1/2}]$ , for a fixed  $c > 0$ . Constants may depend on fixed interpolation orders and fixed parameters, but not on the center, dimension, primitive scale  $r$ , noise parameter, or oracle. A symbol  $B_d$  below denotes a bound  $C(1 + \log d)^C$  with precisely this uniformity; the fixed exponent and constant in a size hypothesis are part of the fixed parameters. All assertions are for sufficiently large  $d$ .

## 6.1 Probability transport by global Picard iteration

Partition a probability-time interval using equal steps of size at most  $h_0$  in  $-\log(1 - \rho)$ . For a nonzero interval take the ceiling of its transformed length divided by  $h_0$  as the number of cells. Cell lengths  $\ell_c$  then obey  $\ell_c \leq Ch_0(1 - \rho)$  on that cell, and the number of cells is

$$O(1 + h_0^{-1}(1 + |\log R|)).$$

A zero-length interval requires no operations. On each cell interpolate at  $m \geq 2$  distinct equally spaced nodes, including both ends, and integrate the resulting degree-( $m - 1$ ) polynomial. Include partial integrals to every state node. By scaling the fixed Lagrange basis on  $[0, 1]$ , its absolute value sum is at most  $C_m$ , and its order- $k$  derivative absolute sum is at most  $C_m \ell_c^{-k}$ . Consequently every partial-integral row has absolute weight sum at most  $C_m$ , uniformly in the number of cells.

Let  $w_{ij}$  be these partial-integral weights from the starting time  $\rho_{\text{in}}$  to node  $\rho_i$ , with signed weights for backward integration. Duplicate shared endpoints as labeled nodes if convenient. Given a starting position  $y_{\text{in}}$ , use simultaneous updates

<span id="page-24-2"></span>
$$y_i^{[0]} = y_{\text{in}}, \quad y_i^{[k+1]} = y_{\text{in}} - r \sum_{j} w_{ij} M_{\rho_j}(y_j^{[k]}). \quad (6.3)$$

This iteration integrates over the whole interval at every layer; it does not advance successively from cell to cell.

<span id="page-24-0"></span>**Proposition 6.1** (Probability-flow circuit). *If the input position has marginal law  $\xi_{\rho_{\text{in}}}$ , then after  $N_p$  iterations the maximum, over all state nodes, of the RMS error relative to the exact transport is at most*

$$C_m \text{ polylog}(d) l \sqrt{d} h_0^m + (C_m l)^{N_p} C r D. \quad (6.4)$$
*Every computed state is globally Lipschitz in its initial position with constant  $C_m$ . After subtracting the initial position, its Lipschitz constant is at most  $C_m l$ .*

*Proof.* Write  $Y_\rho$  for the exact path from the given random input and  $Q_\rho = M_\rho(Y_\rho)$ . The marginal identity in Proposition 3.3 and (4.8) give

<span id="page-24-1"></span>
$$\|Q_\rho^{(m)}\|_2 \leq B_d L \sqrt{d} (1 - \rho^2)^{-m}.$$

On a cell  $I = [a_c, b_c]$  of length  $\ell_c$ , let  $P$  be the Taylor polynomial of  $Q$  of degree  $m - 1$  at  $a_c$ . Minkowski's inequality applied to the integral remainder gives, at each  $v \in I$ ,

$$\|Q_v - P(v)\|_2 \leq \frac{1}{(m-1)!} \int_{a_c}^v (v-z)^{m-1} \|Q_z^{(m)}\|_2 dz \leq C_m B_d L \sqrt{d} h_0^m. \quad (6.5)$$

The last step uses  $\ell_c \leq Ch_0(1-z)$  on that cell and  $1-z^2 \geq 1-z$ . The same estimate holds at the interpolation nodes. Because interpolation reproduces  $P$  and its basis has bounded absolute sum,  $\|Q_v - \mathcal{I}_c Q(v)\|_2$  obeys the same bound. Integrate this pointwise estimate over the cells, whose total

<!-- page 26 -->

length is at most one. This proves the required quadrature error, for partial integrals and for either orientation. No supremum of the random path has been taken.

Let  $e_k = \max_i \|y_i^{[k]} - Y_{\rho_i}\|_2$ . The global bound  $\text{Lip}(M_\rho) \leq CL$ , together with the absolute row sums, gives

$$e_{k+1} \leq C_m l e_k + C_m B_d l \sqrt{d} h_0^m.$$

On each exact transported marginal, conditional expectation and the primitive moment bound give  $\|M_\rho\|_2 \leq CD$ . Integrating the velocity shows  $e_0 \leq CrD$ . Since  $C_ml < 1/2$  for large  $d$ , summing the geometric recurrence proves (6.4). The norm here is the maximum of the nodewise RMS errors; it is not the RMS of their maximum.

For deterministic inputs the same recurrence, now in maximum node norm, gives a bounded Lipschitz constant for every iterate. In the correction  $y_i^{[k+1]} - y_{\text{in}}$ , the factor  $r$  and the  $CL$ -Lipschitz mean give the stronger constant  $C_m l$ .  $\square$ 

## 6.2 The kernel action through harmonic trajectories

The position velocity in (5.3) contains  $K(y)^T G$ . Approximating  $K$  and then multiplying the error by an arbitrary momentum would not give the global Lipschitz property needed for Picard iteration. Instead we approximate the vector action directly, using short harmonic trajectories and forward transport corrections.

For the kernel integral use the mesh on  $[0, b_*]$  above. Its cell lengths also satisfy  $\ell_c \geq c' h_0(1 - \rho)$  for all sufficiently large  $d$ ; this follows from the ceiling construction because the transformed interval length tends to infinity. Set  $C_\rho(y) = B_\rho(y) - I$ . We first describe a circuit for  $C_\rho(y)G$  at one probability node  $\rho$ .

**Backward position.** Apply Proposition 6.1 backward from input position  $y$  at time  $b_*$  to obtain an approximation  $\hat{Y}_\rho$  to  $Y_\rho(y)$ .

**Short harmonic trajectories.** At fixed probability time  $\rho$ , the Hamiltonian equations with potential  $H_\rho$  have position integral equation

<span id="page-25-0"></span>
$$W_z = \cos(z)Y_\rho + \sin(z)G - r\rho \int_0^z \sin(z-v)M_\rho(W_v) dv. \quad (6.6)$$

For every requested angle  $z$ , interpolate on the single cell  $[0, z]$ . Let  $z_i$  be its nodes and  $\ell_j(v)$  its Lagrange basis, and set

$$w_{ij}^{\sin} = \int_0^{z_i} \sin(z_i - v) \ell_j(v) dv.$$

Use the simultaneous Picard updates

$$\begin{aligned} W_i^{[0]} &= \cos(z_i)\widehat{Y}_\rho + \sin(z_i)G, \\ W_i^{[k+1]} &= \cos(z_i)\widehat{Y}_\rho + \sin(z_i)G - r\rho \sum_j w_{ij}^{\sin} M_\rho(W_j^{[k]}). \end{aligned} \quad (6.7)$$

At angle zero there is no integral. The free sine and cosine terms are retained exactly.

<!-- page 27 -->

**Differentiate the transport correction.** Let  $d_j$  be the weights differentiating at zero the polynomial interpolant on angle nodes  $0, \psi, \dots, (m-1)\psi$ . Their absolute sum is  $C_m\psi^{-1}$ . At every such angle node, compute  $T_\rho(W_z) - W_z$  by the forward probability-flow circuit, keeping only its integral correction at the output. For exact paths,

<span id="page-26-0"></span>
$$\frac{d}{dz}(T_\rho - \text{id})(W_z) \Big|_{z=0} = (B_\rho - I)G = C_\rho G, \quad (6.8)$$

since  $W_0 = Y_\rho$  and  $W_0' = G$ . The weighted sum with coefficients  $d_j$  therefore approximates  $C_\rho G$  using exact mean nodes only.

Here and below the interpolation orders denoted by  $m$  may be increased independently. Using a common sufficiently large order merely simplifies the error displays. For the next estimates use the same number  $N_p \geq 1$  of Picard layers in the backward, harmonic, and forward computations.

<span id="page-26-3"></span>**Lemma 6.2** (Errors in the angle computation). *Let  $y \sim \xi_*$  and  $G \sim N(0, I_d)$  independently. The exact-input angle differentiation in (6.8) has RMS truncation error at most*

<span id="page-26-1"></span>
$$C_m l \sqrt{d} \psi^{m-1} R^{-2m} = C_m l \sqrt{d} \delta^{2tm-4t}. \quad (6.9)$$

*Before applying the angle differentiation weights, the RMS errors of the computed forward correction values are at most*

<span id="page-26-2"></span>
$$C_m \text{ polylog}(d) l \sqrt{d} (h_0^m + \delta^{2tm}) + (C_m l)^{N_p} C r D. \quad (6.10)$$

*Every such approximate correction is globally Lipschitz in  $(y, G)$  with constant at most  $C_m l$ .*

*Proof.* For exact inputs  $(Y_\rho(y), G)$ , harmonic motion  $\dot{W} = P$ ,  $\dot{P} = -\nabla H_\rho(W)$  preserves  $\xi_\rho \otimes N(0, I_d)$ . The vector field is globally Lipschitz, and its weighted divergence vanishes. Its Lie derivative is  $\nabla^* A \nabla$  with constant skew coefficient whose  $(W, P)$  block is  $-I$ . Lemma 5.4 therefore applies with  $\alpha = 1$ , with  $a_0 = l$  for  $T_\rho - \text{id}$ , and with  $a_0 = L$  for  $M_\rho$ . Indeed Lemma 5.1 and (3.4) give the required spatial bounds; changing a one-slot split bound to a Frobenius bound costs only  $\sqrt{d}$ . To apply the angle stencil, subtract the Taylor polynomial of  $z \mapsto (T_\rho - \text{id})(W_z)$  of degree  $m-1$  at zero. Its derivative at zero is exact, and its remainder at each stencil node has RMS norm at most  $C_m l \sqrt{d} \psi^m R^{-2m}$ . Multiplication by the absolute stencil sum  $C_m/\psi$  proves (6.9). This uses pointwise RMS remainders on the stationary harmonic path.

For the harmonic state equation, interpolate  $M_\rho(W_v)$  in (6.6). Since  $z \leq (m-1)\psi$ , its Taylor remainder, multiplied by the prefactor  $r$ , is bounded by  $C_m l \sqrt{d} \psi^m R^{-2m} = C_m l \sqrt{d} \delta^{2tm}$ ; the additional integration factors are bounded and can be discarded. The initial free-path error is at most  $CrD$ , and Picard contracts by  $C_m l$ . The computed harmonic state is globally Lipschitz with bounded constant in its two inputs, by the same row-sum argument as before.

Next compare the forward probability correction started at the exact harmonic state. That state has marginal law  $\xi_\rho$ , so Proposition 6.1 applies. Errors in its starting state then propagate through the approximate correction with factor  $C_m l$ , not a factor of order one. This also controls the backward-position error transmitted through the harmonic computation. Combining these estimates proves (6.10) and the asserted global Lipschitz bound.  $\square$ 

### 6.3 The zero endpoint of the kernel integral

It remains to integrate the derivative of  $C_\rho G$  against  $1/\rho$ . The exact identity  $B_0' = 0$  removes the apparent singularity, and we impose that identity on the interpolant as well.

On all but the first probability cell use ordinary degree- $(m-1)$  interpolation. On the first cell use  $m-1$  equally spaced value nodes including both endpoints and the additional Hermite condition

<!-- page 28 -->

that the derivative at zero is zero, for a total of  $m$  conditions, with  $m \geq 3$ . This uniquely determines a polynomial of degree at most  $m - 1$ : a polynomial in the null space would have a double zero at zero and the remaining  $m - 2$  distinct zeros. Let  $q_i$  be the resulting weights on values when the derivative of this piecewise interpolant is integrated against  $1/\rho$ .

<span id="page-27-1"></span>**Lemma 6.3** (Derivative quadrature at zero). *Let  $y \sim \xi_*$  and  $G \sim N(0, I_d)$  independently. For exact values of  $C_\rho(y)G$ , the RMS error of this quadrature for  $\int_0^{b_*} B'_\rho(y)G d\rho/\rho$  is at most*

$$C_m \text{ polylog}(d) l\sqrt{d} h_0^{m-2}.$$

*The value weights satisfy*

<span id="page-27-0"></span>
$$\sum_i |q_i| \leq C_m h_0^{-1} (1 + |\log R| + |\log h_0|). \quad (6.11)$$

*These weights are well defined even if the supplied values are approximate: the derivative condition at zero remains exact.*

*Proof.* By Lemma 5.1 and independence of  $G$ , the RMS norm of the order- $m$  derivative of  $C_\rho(y)G$  is at most  $\text{polylog}(d) l\sqrt{d} (1 - \rho^2)^{-m}$ . Here multiplication by the independent Gaussian converts the matrix norm to a Frobenius norm and costs at most  $\sqrt{d}$ .

On an ordinary cell, Taylor expansion and scaling the interpolation basis bound the derivative error by this derivative bound times  $C_m \ell_c^{m-1}$ . It is therefore at most  $C_m \text{ polylog}(d) l\sqrt{d} h_0^{m-1} / (1 - \rho)$ . After integration against  $1/\rho$ , all ordinary cells contribute at most this prefactor times  $C(1 + |\log R| + |\log h_0|)$ , which fits the claimed more conservative  $h_0^{m-2}$  bound.

For the first cell, subtract the Taylor polynomial at zero of degree  $m - 1$ . Its derivative at zero agrees with the exact zero derivative. The second derivative of the remainder, and that of the Hermite interpolant of the remainder, are bounded in RMS by  $C_m \text{ polylog}(d) l\sqrt{d} \ell_c^{m-2}$ . Both first derivatives vanish at zero. If  $E$  is the difference between the exact function and its Hermite interpolant on this cell, then

$$\|E'(\rho)\|_2 \leq \int_0^\rho \|E''(v)\|_2 dv \leq C_m B_d l \sqrt{d} \rho \ell_c^{m-2}.$$

Consequently the integral of  $E'(\rho)/\rho$  over the first cell has RMS norm at most  $C_m B_d l \sqrt{d} \ell_c^{m-1}$ . This is within the stated, more conservative  $h_0^{m-2}$  bound.

On an ordinary cell the absolute coefficient sum of the interpolant derivative is at most  $C_m / \ell_c$ . Integrating and using  $\ell_c \geq c' h_0 (1 - \rho)$  gives a total bounded by

$$C_m h_0^{-1} \int_{\rho_{\text{first}}^{b_*}} \frac{d\rho}{\rho(1 - \rho)}.$$

This gives the logarithms in (6.11). On the first cell, scale to the unit interval. The polynomial derivative vanishes at zero and is bounded by distance to zero times the second derivative, so the integral of its absolute value divided by that distance is bounded. Scaling back gives a weight sum  $C_m / \ell_c \leq C_m h_0^{-1}$ . This proves the claim.  $\square$ 

## 6.4 A globally Lipschitz approximate centering velocity

Let  $\text{corr}_{ij}(y, G)$  denote the forward correction computed at probability node  $i$  and angle node  $j$  by the three operations above. The approximate position velocity is the explicit expression

<span id="page-27-2"></span>
$$\hat{v}_Y(y, G) = -\frac{1}{rs} \sum_i q_i \sum_j d_j \text{corr}_{ij}(y, G). \quad (6.12)$$

<!-- page 29 -->

Each correction retains only the integral part of the forward Picard formula. Writing its weights as  $w_{ijk}$  and its mean values as  $M_{ijk}$  gives

$$\text{corr}_{ij} = -r \sum_k w_{ijk} M_{ijk},$$

and hence

<span id="page-28-3"></span>
$$\hat{v}_Y = \frac{1}{s} \sum_{i,j,k} q_i d_j w_{ijk} M_{ijk}. \quad (6.13)$$

The apparent factor  $1/r$  has canceled algebraically. There is no additive forward state left in this formula, and all coefficients multiplying mean values are deterministic scalars. Use the exact mean expression  $\hat{v}_G(y, G) = (M_*(y) - M_0)/s$  for the momentum velocity. In particular, the momentum occurs inside angle states; it is never multiplied by a separately approximated matrix at the output.

<span id="page-28-2"></span>**Proposition 6.4** (Kernel-action circuit). *On the stationary product input law, the RMS error of  $\hat{v} = (\hat{v}_Y, \hat{v}_G)$  relative to (5.3) is bounded by polylog(d) times*

$$\begin{aligned} & \frac{L}{\sigma} \sqrt{d} \left[ h_0^{m-2} + h_0^{-1} \delta^{-4t} (h_0^m + \delta^{2tm}) \right] \\ & + \delta^{-4t-w} (C_m l)^{N_p-1} r \frac{L}{\sigma} D. \end{aligned} \quad (6.14)$$

<span id="page-28-0"></span>*It is globally Lipschitz, with constant at most*

<span id="page-28-1"></span>
$$C_m \text{ polylog}(d) (L/\sigma) \psi^{-1} h_0^{-1}. \quad (6.15)$$

*For every fixed  $J \geq 1$ , its RMS error can be made at most  $\text{polylog}(d) \delta^J D$  with  $N_p = O(J + 1)$ , independently of  $w$  and the interpolation orders.*

*Proof.* Combine Lemmas 6.2 and 6.3, and divide by  $rs$ . The value errors are amplified only by  $C_m \psi^{-1}$  and the weight sum (6.11). The exact stencil truncation has factor  $\psi^{m-1} R^{-2m} = \delta^{2tm-4t}$  and the same probability-quadrature weight sum. Crucially,

$$\frac{l}{r\sigma} = \frac{L}{\sigma}, \quad \frac{l^{N_p} r D}{r\sigma} = l^{N_p-1} r \frac{L}{\sigma} D.$$

Thus neither division introduces a negative power of the potentially small scale  $r$ . The resulting estimate is (6.14).

Each forward correction has Lipschitz constant  $C_m l$  in its inputs, and the backward and harmonic maps have bounded constants. Applying the same absolute weight sums and using  $l/(r\sigma) = L/\sigma$  gives (6.15); the momentum component has the smaller Lipschitz bound  $CL/\sigma$ .

For the last assertion, increase interpolation orders until the first line of (6.14) is of the desired order. Under (6.2), sufficiently many  $O(J + 1)$  Picard layers make the second line of that order as well. The explicit common choice given below verifies independence from interpolation orders and from  $w$ .  $\square$ 

## 6.5 The mean formula and the order of parameter choices

We can now discretize the centering flow itself. Interpolate on the single time cell  $[0, 1]$ , using ordinary degree-< $(m - 1)$  interpolation and partial-integral rows  $w_{ij}$ . With anchor  $Z_0 = (Y_0, G_0)$ , set

$$Z_i^{[0]} = Z_0, \quad Z_i^{[k+1]} = Z_0 + \sum_j w_{ij} \hat{v}(Z_j^{[k]}).$$

<!-- page 30 -->

At the end keep the position components  $y_j$  and output

<span id="page-29-0"></span>
$$sG_0 + \sum_j \omega_j M_*(y_j), \quad \sum_j |\omega_j| \leq C_m, \quad (6.16)$$

where  $\omega_j$  are the full-interval integration weights.

**Proposition 6.5** (Mean-flow circuit). *For ideal independent anchors  $Y_0 \sim \xi_*$  and  $G_0 \sim N(0, I_d)$ , and every fixed  $J \geq 1$ , the circuit (6.16) can be chosen to differ in RMS by at most polylog(d) $\sigma\delta^J D$  from the exact path integral (5.4). The approximate joint states have RMS errors at most polylog(d) $\delta^J D$ . Every integration uses  $O(J + 1)$  Picard layers, with a bound independent of  $w$  and all interpolation orders.*

Proof. First compare the exact flow to polynomial integration of its exact velocity. Lemma 5.4, applied to the state with one additional derivative, bounds this quadrature error by

$$C_m \sqrt{d} \left( (L/s) R^{-2} \right)^{m+1}.$$

The approximation error of  $\hat{v}$  at every exact trajectory node is bounded by Proposition 6.4, by stationarity. Previous state errors propagate with its global Lipschitz constant and the absolute row sums. The true centering velocity need not be globally Lipschitz in the joint variables; it is the approximate velocity's bound that is used in this recurrence.

By (6.1),  $b \geq 1/2$  and  $w < t$  give  $b - 4t - w > 1/3$ . For sufficiently large  $d$ , fixed constants and polylogarithms in (6.15) can therefore be absorbed so that the recurrence contracts by at most  $\delta^{1/3}$ . Its initial error is at most  $C(L/s)\sqrt{d}$  by (5.8). Choose the quadrature and velocity error orders sufficiently high, and then  $O(J + 1)$  Picard layers yield the state error claimed in the statement.

For the output, apply Lemma 5.4 to  $M_*$  with  $a_0 = L$ . Its path quadrature error is at most  $C_m L \sqrt{d} ((L/s) R^{-2})^m$ , which can be made at most polylog(d)  $\sigma \delta^J D$ . The additional error from evaluating on the approximate positions is bounded by their RMS error times  $C_m L$ , using the  $CL$ -Lipschitz bound for  $M_*$ . Since  $L/\sigma$  is small, this is within the same budget.  $\square$ 

We first collect the accuracy and depth estimates. We will then expand the actual formulas to obtain the coefficient and scale bounds required by the recursive implementation.

<span id="page-29-2"></span>**Corollary 6.6** (Accuracy without increasing dependency depth). *Fix  $J \geq 1$ . In all the probability, harmonic, and centering integrations above, one may take at most*

$$N = \lceil 10(J + 2) \rceil$$

<span id="page-29-1"></span>*Picard layers.* After any fixed  $w \in (0, t)$  is chosen, a common fixed interpolation order satisfying

$$w(m - 3) > J + 10, \quad t(m - 3) > J + 10, \quad m > 4(J + 10) \quad (6.17)$$

suffices for the following conclusions, for all sufficiently large d. Probability transport from its exact starting marginal has endpoint RMS error at most $\operatorname{polylog}(d)\delta^J D$; the same holds after division by an endpoint parameter bounded away from zero. The mean circuit with ideal anchors has RMS error at most $\operatorname{polylog}(d)\sigma\delta^J D$ relative to (5.4).

The number of layers of exact mean dependencies within either circuit is $O((N + 1)^2)$, independently of m, w, and the number of mesh cells. All mesh nodes, interpolation weights, scalar parameters, and iteration counts are deterministic functions of the prescribed parameters and dimension.

<!-- page 31 -->

*Proof.* For large  $d$ , probability and harmonic Picard contractions  $C_m l \leq \text{polylog}(d) \delta^b$  can be bounded by  $\delta^{1/3}$ . The only additional inverse powers in kernel evaluation are  $\delta^{-4t-w}$ , besides the divisions already canceled in Proposition 6.4. The centering iteration also contracts by  $\delta^{1/3}$ . The probability iteration remainder is at most  $C\delta^{N/3}D$ ; after the kernel weights the iteration remainder is at most  $C\delta^{N/3-4t-w}D$ . Both exponents exceed  $J$  with a fixed positive margin. For the truncation terms it suffices to check the exponents

$$wm, \quad w(m-2), \quad w(m-1)-4t, \quad 2tm-4t-w, \quad (m+1)/3.$$

The first four come respectively from probability quadrature, the zero-endpoint rule, its amplified probability-value error, and the harmonic and angle errors. For the last one use  $(L/s)R^{-2} \leq \delta^{1/3}$  for large  $d$  in both outer quadratures, dividing the mean-output error by  $\sigma$  and using  $L/\sigma \leq \delta^{1/3}$ . Every displayed exponent exceeds  $J$  by (6.17). The outer Picard remainder contracts by the same  $\delta^{1/3}$  factor. Thus fixed constants and polylogarithms, including those depending on  $m$ , fit within the strict exponent margins as  $d \rightarrow \infty$ .

Within a probability or harmonic Picard layer, all nodes depend on only the preceding layer, regardless of the number of nodes. A path through one kernel evaluation passes through a backward probability computation, a harmonic computation, and a forward probability computation, each having at most  $N$  layers. Such a path traverses at most  $N$  layers of the outer centering iteration. This gives depth  $O((N+1)^2)$ ; final quadratures add a bounded number of layers. All weights integrate known polynomials, or polynomials against sine or  $1/\rho$  with the stated zero-endpoint condition. They require no oracle information and are allowable real constants in the model.  $\square$ 

The order of choices is essential: first fix the target error and the Picard depth, then the mesh exponent  $w$ , and finally the interpolation order. The count of evaluations can depend on that order; the number of nested dependencies will not.

## 6.6 The exact circuit interface and its derivation

To display a primitive's parameters, for  $x' \in \mathbb{R}^d$  and  $0 < r' \leq 1$  write

<span id="page-30-1"></span><span id="page-30-0"></span>
$$u_{x',r'} := \int_{\mathbb{R}^d} g(x' + r'z) \nu_{x',r'}(dz).$$

Thus  $u_{x,r} = u$  for the primitive fixed above.

We specify the two formulas to be implemented. In this subsection  $\mathcal{C}_M$  and  $\mathcal{C}_S$  denote deterministic maps of their listed anchors, with exact primitive means available as analytical nodes. The parameter  $\sigma$  of  $\mathcal{C}_M$  is the parent noise parameter, so its construction sets  $s = \sigma/2$  exactly once. Define

$$\mathcal{C}_M(x, r, \sigma; y, G) = \frac{\sigma}{2}G + \sum_j \omega_j M_*(y_j), \quad (6.18)$$

$$\mathcal{C}_S(x, r, \eta; y) = \rho_e^{-1} \hat{T}_{0 \rightarrow \rho_e}(y), \quad \rho_e = (1 + \eta^2/4)^{-1/2}, \quad R \leq \eta \leq 1. \quad (6.19)$$

The positions  $y_j$  in the first line are the last centering Picard iterates with anchors  $(y, G)$ , using (6.12). The second line uses the probability formula (6.3). No additional Gaussian is included in either map. The next section allocates additional noise and constructs the position anchor needed for  $\mathcal{C}_M$ .

A *mean dependency path* follows a mean node to a mean value used in its center expression, and then repeats. Direct expression size counts occurrences in one such expression, before expanding the center expressions of its mean nodes.

<!-- page 32 -->

<span id="page-31-0"></span>**Theorem 6.7** (Numerical circuit interface). *Fix  $J \geq 1$ , the parameters (6.1), and  $N = \lceil 10(J + 2) \rceil$ . Choose the fixed interpolation order by (6.17). For all sufficiently large  $d$ , the maps (6.18)–(6.19) have the following properties.*

(i) Deterministic scalar formulas. *Their exact mean nodes can be ordered as  $M_1, \dots, M_Q$ , where*

$$M_i = u_{E_i, r_i}, \quad E_i = b_i + \sum_{j < i} a_{ij} M_j, \quad E_f = b_f + \sum_j a_{fj} M_j. \quad (6.20)$$
<span id="page-31-2"></span>All $a_{ij}$ and $a_{fj}$ are deterministic scalars. The whole node list, its scales, and these coefficients can be formed without knowing a mean value or making an oracle query.

(ii) Direct terms and scales. *Each node has  $r_i = r\tau_i$  and*

$$\tau_i = \sqrt{1 - \rho_i^2} \geq R/\sqrt{5}, \quad b_i = x + r(\ell_i y + m_i G).$$

For  $\mathcal{C}_S$ , the  $G$  term is absent,  $\rho_i \leq \rho_e$ , and  $(\ell_i, m_i) = (\rho_i, 0)$ . For  $\mathcal{C}_M$ ,  $\rho_i \leq b_*$  and the pair is either  $(\rho_i, 0)$  or  $(\rho_i \cos z, \rho_i \sin z)$ , with  $|z| \leq C_m \psi$ . In particular both coefficients have absolute value at most one. A node for  $M_0 = u$  has center  $x$  and scale  $r$ . Every mean occurring directly in the final expression for  $\mathcal{C}_M$  is  $M_*$  at a computed position and has scale exactly  $rR$ . The final direct terms are  $b_f = \sigma G/2$  and  $b_f = y/\rho_e$ , respectively.

(iii) Coefficient sums and direct expression size. *There are positive declared bounds  $A, A_f$  such that  $\sum_{j<i} |a_{ij}| \leq A$  and  $\sum_j |a_{fj}| \leq A_f$ , namely*

<span id="page-31-1"></span>

$$\begin{aligned} A_M &= C_1(1 + \log d)^{C_1} \left[ (r/\sigma)\delta^{-4t - c_1 w} + r^2 \right], & A_S &= C_1 r^2, \\ A_{f,M} &= C_1, & A_{f,S} &= C_1 r, \quad c_1 = 10. \end{aligned} \quad (6.21)$$

Here  $C_1 \geq 1$  depends only on the fixed parameters and orders. Every direct expression has at most  $B_d \delta^{-c_1 w}$  terms. Every mean dependency path has length at most  $D_0 = 3N^2 + 1$ ; using a larger absolute multiple of  $(N + 1)^2$  is harmless. This depth bound is independent of  $w$ ,  $m$ , and the number of mesh cells.

(iv) Errors on the ideal anchor laws. *Under (6.2), for independent  $Y \sim \xi_*$  and  $G \sim N(0, I_d)$ ,*

<span id="page-31-3"></span>
$$W_2(\mathcal{L}(\mathcal{C}_M(x, r, \sigma; Y, G)), N(u, \sigma^2 I_d/4)) \leq B_d \sigma \delta^J D(x). \quad (6.22)$$
For  $\mathcal{C}_S$  only  $l \leq B_d \delta^b$ ,  $b \geq 1/2$ , is needed. With  $Y \sim N(0, I_d)$ ,

$$W_2(\mathcal{L}(\mathcal{C}_S(x, r, \eta; Y)), \nu_{x,r} * N(0, \eta^2 I_d/4)) \leq B_d \delta^J D(x). \quad (6.23)$$

<span id="page-31-4"></span>The coefficient and dependency assertions are deterministic, for every choice of anchors. The distributional estimates require the specified ideal anchor laws.

Proof. We expand only the additive state formulas, stopping whenever an earlier mean value is reached. This convention is what makes the coefficient bounds local: the center expression inside that earlier mean is kept as its own node.

*The three transport formulas.* A probability Picard state has its input position as direct term and mean coefficients with absolute sum at most  $C_m r$ . A harmonic state has direct term  $\cos z$  times its input position plus  $\sin z$  times its input momentum, with mean coefficients of absolute sum at most  $C_m r$ . The sine-weighted row sums are bounded because their integration intervals have

<!-- page 33 -->

bounded length. These assertions hold at every iteration: its additive direct term is the original input, not the preceding Picard iterate.

For a kernel evaluation, the scalar expansion (6.13) has absolute coefficient sum at most  $B_d \sigma^{-1} \delta^{-4t-w}$ , by the derivative-quadrature, angle-stencil, and forward-integral weight bounds. The momentum formula  $(M_* - M_0)/s$  has coefficient sum at most  $C/\sigma$ . A centering Picard update has the original anchor as direct term and bounded outer integral rows. Its position and momentum corrections thus have the same respective coefficient bounds.

*Centers and their coefficients.* Consider a mean evaluation inside any of these formulas. Its physical center is  $x + r\rho v$  when its normalized position is  $v$ , by (3.1). Substitute its direct starting states: a backward probability state starts at the current centering position; a harmonic state starts at that backward position and the current momentum; and a forward probability state starts at the harmonic position. Stop each substitution at the mean terms just described. Only the free terms pass through this chain. Thus their anchor coefficients are exactly  $(\rho, 0)$  or  $(\rho \cos z, \rho \sin z)$ . For sampling there is only the first probability computation, so the coefficient is  $(\rho, 0)$ . Multiplication by  $r\rho$ , with  $\rho \leq 1$ , bounds the center coefficient sum in the mean case by

$$B_d(r/\sigma) \delta^{-4t-w} + C_m r^2.$$

The term  $C_m r^2$  accounts for the backward, harmonic, and forward integral corrections. In the sampling case the bound is simply  $C_m r^2$ . Enlarging these positive upper bounds to (6.21) is convenient for the implementation. The mean output is the single quadrature in (6.18), so its coefficient sum is at most  $C_m$  and its means all have probability time  $b_*$ . For sampling, dividing a probability correction by  $\rho_e \geq 2/\sqrt{5}$  gives output coefficient sum at most  $C_m r$ . These observations also give the stated final direct terms.

The scale at probability time  $\rho$  is  $r\sqrt{1-\rho^2}$ . In the mean computation  $\rho \leq b_*$ , giving  $\tau \geq R$ , including equality for the output means. In the sampling computation,

$$\sqrt{1 - \rho_e^2} = \frac{\eta}{\sqrt{4 + \eta^2}} \geq \frac{R}{\sqrt{5}}.$$

This proves every assertion about the anchors and scales.

*Expression size and depth.* Let  $P \leq B_d \delta^{-w}$  bound the number of nodes in any one probability mesh. Angle stencils, harmonic quadratures, and outer centering quadratures have fixed numbers of nodes once  $m$  is fixed. Formula (6.13) has at most  $C_m P^2$  mean terms: one factor  $P$  comes from probability-time derivative quadrature, and the other from the forward transport integral. A direct centering position has the same bound, and its momentum has only a fixed number of terms. Substituting their free states into a backward, harmonic, or forward center adds at most one backward list, one harmonic list, and one forward list. No substitution continues through a mean value. Hence  $B_d \delta^{-2w}$  already bounds the direct expression size; the exponent  $c_1 w = 10w$  is a uniform conservative choice.

All Picard updates at a fixed layer depend only on earlier layers. Order an internal kernel computation as backward transport, harmonic motion, and forward transport, after its input states. A mean path within this computation adds at most  $3N$  nodes above a path in those inputs. There are at most  $N$  outer Picard layers, and one final mean layer in (6.18). Thus  $3N^2 + 1$  bounds the depth. The sampling path has depth at most  $N$ . This gives an acyclic order for (6.20). Meshes, weights, angles and partial integral rows depend only on the prescribed scalar parameters; no exact mean is needed to form any of them.

*Ideal-law errors.* Couple the numerical mean formula and the exact centering path integral by the same ideal anchors. Corollary 6.6 bounds their RMS difference by  $B_d \sigma \delta^J D(x)$ , while Proposition 5.3

<!-- page 34 -->

identifies the exact output as  $N(u, \sigma^2 I_d/4)$ . This coupling proves (6.22). For sampling, the exact probability transport from a standard Gaussian has law  $\xi_{\rho_e}$ . After division by  $\rho_e$  this is the law of

$$Z + \frac{\sqrt{1 - \rho_e^2}}{\rho_e} G = Z + \frac{\eta}{2} G, \quad Z \sim \nu_{x,r}, \quad G \sim N(0, I_d) \text{ independent.}$$
The same-anchor RMS estimate and  $\rho_e \geq 2/\sqrt{5}$  prove (6.23).

For the implementation we use  $J = K_0 + 2$ . The theorem fixes  $N$  and  $D_0$  before  $w$ ; the implementation can therefore choose  $w$  using its recursion count, and then choose  $m$  by (6.17). The formulas above introduce no random failure event. Their errors are RMS estimates under the ideal input laws, and their algebraic structure holds for every input.

<span id="page-33-0"></span>

## 7 Finite evaluation of nested conditional means

Suppose that a deterministic numerical formula calls for a conditional mean at a center that depends on other conditional means. Even a very accurate unbiased estimate is awkward here: its error changes the next center, and the next call must be analyzed at that random center. We will instead add a prescribed Gaussian to every computed center. A translation identity of the lower-level routine allows that Gaussian to be absorbed into its random seeds. The identity restores the law of a call at the intended center, which is fixed after conditioning on the parent formula’s random input anchors.

We first prove that identity. We then give the full finite recursive construction, including its termination, its query cap on every execution, and its distributional error. The analytical input is a family of finite affine formulas in exact conditional means. Theorem 6.7 supplies these formulas and their complete numerical construction. We now implement them and thereby prove Theorem 2.1.

## 7.1 Why Gaussian center noise helps

A seeded mean routine at scale  $r > 0$  is a measurable deterministic map  $\mathsf{Q}(x; z_1, \dots, z_m) \in \mathbb{R}^d$  whose input is a center  $x \in \mathbb{R}^d$  and  $m$  seed slots  $z_j \in \mathbb{R}^d$ . It may query a fixed oracle. A vector  $v = (v_1, \dots, v_m) \in \mathbb{R}^m$  gives a *query-preserving translation* if, for every center, displacement and fixed seed list,

<span id="page-33-1"></span>
$$\mathsf{Q}(x + \Delta; z + v \otimes \Delta/r) = \mathsf{Q}(x; z), \quad (7.1)$$

and the two computations ask exactly the same physical oracle queries. Here  $(v \otimes a)_j = v_j a$ . This is a deterministic identity; it does not require independent or Gaussian seeds.

<span id="page-33-2"></span>**Lemma 7.1** (Absorbing a Gaussian center displacement). *Let  $D_s > 0$ , and let  $\mathsf{Q}$  satisfy (7.1), with  $\|v\|_2 \leq D_s$ . Put*

$$n = \frac{r}{2D_s}, \quad P = \left( I_m - \frac{vv^T}{4D_s^2} \right)^{1/2}.$$
For a deterministic  $x \in \mathbb{R}^d$ , let  $Z, G_1, \dots, G_m$  be independent standard Gaussian vectors in  $\mathbb{R}^d$ . Then the output of  $\mathsf{Q}(x + nZ; (P \otimes I_d)G)$  has exactly the law of  $\mathsf{Q}(x; G)$ .

*Proof.* The eigenvalues of  $P$  lie in  $[\sqrt{3}/2, 1]$ . The translation identity rewrites the first output as

$$\mathsf{Q} \left( x; PG - \frac{v \otimes Z}{2D_s} \right).$$

<!-- page 35 -->

We suppress the tensor product with  $I_d$  on slot-space matrices. The seed array in this expression is centered Gaussian and has slot covariance

$$PP^T + \frac{vv^T}{4D_s^2} = I_m.$$

Its slots are therefore independent standard Gaussian vectors. They may remain correlated with  $Z$ ; that is harmless because the rewritten call is at the deterministic center  $x$ .  $\square$ 

The covariance reduction  $P$  is essential. With unmodified fresh seeds, translating the noisy center back would add variance. With  $P$ , the center noise restores precisely the variance removed from the seeds. The construction below maintains the deterministic translation identity at every level, so that this argument applies recursively.

## 7.2 The numerical input and the implementation task

We retain the primitive notation of Section 2:  $g = \nabla F$ ,  $\text{Lip}(g) \leq \lambda = \delta = d^{-e}$ ,  $0 < r \leq 1$ , and  $\nu_{x,r}$  is the law in (2.1). Write  $u_{x,r} = \mathbb{E}_{\nu_{x,r}} g(x + rZ)$ ,  $L = \lambda r$ ,  $l = \lambda r^2$ , and  $D(x) = \sqrt{d} + |g(x)|$ . We use the uniform moment bounds (2.6) and conditional coupling rules of Lemma 2.3. Only evaluations of  $g$  will be used by the implementation.

Fix  $K_0, t$  as in Theorem 2.1, and retain the numerical parameters

$$R = \delta^t, \quad b_* = (1 - R^2)^{1/2}, \quad \psi = \delta^{4t}, \quad J = K_0 + 2.$$

Theorem 6.7 supplies two finite acyclic circuits,  $\mathcal{C}_M$  and  $\mathcal{C}_S$ , whose nodes are exact conditional means. We use its notation  $A$  for the positive declared bound on a center's absolute coefficient sum,  $A_f$  for the output bound,  $D_0$  for the mean-dependency depth, and  $c_1$  for the absolute constant in the fan-out exponent. A center has the form  $x + r(\ell_i y + m_i G) + \sum_{j < i} a_{ij} u_{x_j, r_j}$ , with  $r_i = r\tau_i$ . All these scalar data are deterministic functions of the prescribed numerical parameters, independent of centers, anchors, and oracle responses. We will use the circuit theorem's explicit coefficient and scale bounds when constructing shifts and propagating sizes; the circuits themselves are comparison formulas, not additional runtime oracles.

For the mean circuit the parameter supplied is the parent's  $\sigma$ . Its underlying centering flow uses  $s = \sigma/2$  once, so its direct output is  $(\sigma/2)G$ . Under the specified ideal anchor law, its error is

$$W_2(\mathcal{L}(\mathcal{C}_M), N(u_{x,r}, \sigma^2 I_d/4)) \leq \text{polylog}(d)\sigma\delta^J D(x).$$

For the sampling circuit the direct output is  $y/\rho_e$ , where  $\rho_e = (1 + \eta^2/4)^{-1/2}$ , and the ideal target is  $\nu_{x,r} * N(0, \eta^2 I_d/4)$ . These numerical statements require the anchor laws and size assumptions specified in Theorem 6.7; we shall verify those assumptions at their uses.

The remaining task is to replace every exact mean by finitely many queries while preserving enough independent Gaussian noise for the absorption identity. The construction below first establishes a query cap on every execution. Its subsequent accuracy proof uses pathwise stability at inaccurate centers, then absorption at ideal noisy centers, and only then a standalone law for a child call.

## 7.3 Two routines and two different kinds of depth

We construct a mean routine  $M(x, r, \sigma; b, p)$  targeting  $u_{x,r} + \sigma G$  and a sampling routine  $S(x, r, \eta; b, p)$  targeting  $Z + \eta G$ , for independent  $Z \sim \nu_{x,r}$  and standard Gaussian  $G$ . The top call is  $S(x, r, 1; 1, K_0)$ .

<!-- page 36 -->

![](../../figures/SUBPOLYNOMIAL_QUERY_COMPLEXITY_FOR_WELL-CONDITIONED_LOG-CONCAVE_SAMPLING/_page_35_Diagram_467.jpeg)

solid: routine parentage dashed: expression dependence

<span id="page-35-0"></span>

Figure 2: The two calls have the same routine parent even though one helps form the other’s center. When a mean occurs twice, each occurrence uses a separate copy of its entire center-supplying subtree.

Throughout, a reachable call means a descendant of this call, including the call itself. The first label  $b$  records the size conditions

<span id="page-35-3"></span>
$$\max\{l, L/\sigma\} \leq \text{polylog}(d)\delta^b \quad (\text{M}), \quad l/\eta \leq \text{polylog}(d)\delta^b \quad (\text{S}), \quad (7.2)$$

where  $R \leq \eta \leq 1$ . The second label  $p$  records the requested error power. The intended errors are  $\text{polylog}(d)\sigma\delta^p D(x)$  and  $\text{polylog}(d)\delta^p D(x)$ , respectively. A call is terminal precisely when  $p \leq b$ ; it is nonterminal when  $p > b$ . Every sampling routine reserves a final noise  $\eta G/2$ , unused in its own queries. Before adding that reserve, its target law is  $\nu_{x,r} * N(0, 3\eta^2 I_d/4)$ .

For a nonterminal sampling call, use  $\mathcal{C}_S$  with a standard Gaussian position anchor, supply additional final noise  $n = \eta/\sqrt{2}$ , and then add the reserve. For a nonterminal mean call, pass the parent parameter  $\sigma$  to  $\mathcal{C}_M$  and supply final noise  $n = \sqrt{3}\sigma/2$ . Obtain its position anchor from an  $S$  call at the same center and scale with  $\eta = R/b_*$ , multiplying that output by  $b_*$ . An ideal such anchor has exactly the required law  $b_* Z + RN$ . Its momentum anchor is an independent standard Gaussian. For all sufficiently large  $d$ ,  $R/b_* \in [R, 1]$ , so the anchor call has an admissible noise parameter.

An expression dependency and a routine call play different roles. For example, suppose a parent circuit contains  $E_f = a u_{x_2,r_2}$  and  $x_2 = x + c u_{x_1,r_1}$ . Evaluating  $E_f$  invokes two new mean routines: one to help supply  $x_2$ , and one at that supplied center. Both are children of the *same parent routine*. Their own internal circuits begin the next routine level. The two nested affine expressions do not create two successive losses in the parent’s accuracy label. Figure 2 makes this distinction explicit.

To evaluate an expression, we expand its mean dependencies as an uncached tree, duplicating every mean occurrence together with its entire center-supplying subtree. All mean calls at any expression tier are direct children of the routine whose circuit is being evaluated.

The children of a parent labeled  $(b, p)$  receive labels as follows:

<span id="page-35-1"></span>

| child’s role                               | child labels           |  |
|--------------------------------------------|------------------------|--|
| term of $E_f$ in an $M$ parent             | $(b + t, p)$           |  |
| term of $E_f$ in an $S$ parent             | $(b, p)$               |  |
| any other term, or the $M$ position anchor | $(b - 10t, p - 1/4)$ . |  |

In the last row the labels are always those of the parent routine, not successively decreased while descending its expression tree.

<span id="page-35-2"></span>**Lemma 7.2** (Bounded routine height). *Starting at  $(b, p) = (1, K_0)$ , the rules (7.3) give a finite routine tree of height at most a constant  $H = H(K_0, t)$ . Every reachable label satisfies  $b > 1/2$ .*

<!-- page 37 -->

*Proof.* Before  $4K_0 + 1$  decreasing transitions, the total loss in  $b$  is less than  $10t(4K_0 + 1) < 1/4$ , so  $b > 3/4$ . At that many transitions,  $p \leq K_0 - (4K_0 + 1)/4 < 0$ , forcing termination. Therefore no branch can have more such transitions. Positive transitions increase  $b$  by  $t$ , while a nonterminal satisfies  $b < p \leq K_0$ ; their total number is consequently bounded in terms of  $K_0, t$  and the already bounded total decrease in  $b$ . A neutral transition is an S-to-M transition. Another neutral transition requires first reaching another S, which can occur only through a decreasing transition. This bounds the neutral transitions as well and proves both claims.  $\square$ 

A routine is a deterministic function of its center, scalar parameters, oracle, and a finite ordered list of  $d$ -dimensional seed slots. Standalone use fills these slots by independent standard Gaussians. In addition, each routine will have a deterministic vector  $v$  of scalar coefficients, one per slot, with

<span id="page-36-0"></span>
$$\|v\|_2 \leq D_s, \quad D_s := \delta^{-t}. \quad (7.4)$$

For *every* fixed seed list, changing  $x$  to  $x + \Delta$  and adding  $v \otimes \Delta/r$  to the seeds will preserve every physical query point. The output of M will be unchanged; the normalized output of S will decrease by  $\Delta/r$ . These are pathwise properties, not statements restricted to Gaussian seeds.

Within each call write  $u = u_{x,r}$  and  $\nu = \nu_{x,r}$ . At a terminal call define

$$\begin{aligned} \mathbf{M} &= g(x + rZ) + \sigma G, \\ \mathbf{S} &= Z - rg(x + rZ) + (\sqrt{3}\eta/2)G_1 + (\eta/2)G_2, \end{aligned}$$

with separate seed slots. The last term in S is its reserved noise. Taking  $v = -1$  on the  $Z$  slot and zero elsewhere proves the shift property and  $\|v\|_2 = 1$ .

## 7.4 Evaluating an expression at a noisy center

Fix a parent circuit and its anchors, and write  $M_i = u_{x_i,r_i}$  for its exact mean nodes. For each expression  $E = b_0 + \sum_i a_i M_i$ , the operation  $\text{Eval}(E, n)$  will approximate its exact value plus an independent  $N(0, n^2 I_d)$  noise. Assign disjoint seed blocks to every term occurrence, its center-supplying computation, and each residual noise; keep all these blocks separate from the anchors. Thus the term blocks are independent conditional on the anchors in a standalone call.

Here is the recursive evaluation rule, assuming the child routines and their shift vectors have already been constructed. Take  $A' = A$  for a center expression and  $A' = A_f$  at the output, and put  $\sigma_i = n/(2A')$ . For the term of scale  $r_i = r\tau_i$ , first evaluate its center expression with noise

$$n_i = \frac{r_i}{2D_s}. \quad (7.5)$$

At this supplied center run the child M with scale  $r_i$ , noise  $\sigma_i$ , and labels from (7.3). If its shift vector is  $v_i$ , apply to its fresh seed block  $G_i$  the deterministic slot-space transformation

$$P_i = \left( I - \frac{v_i v_i^T}{4D_s^2} \right)^{1/2}, \quad \text{and use seeds } (P_i \otimes I_d)G_i. \quad (7.6)$$

Denote its output by  $Q_i$ . Return

<span id="page-36-1"></span>
$$b_0 + \sum_i a_i Q_i + \left( n^2 - \sum_i a_i^2 \sigma_i^2 \right)^{1/2} G_E, \quad (7.7)$$

<!-- page 38 -->

where  $G_E$  is a separate slot. The square root is defined, since

$$\sum_i a_i^2 \sigma_i^2 \leq \left( \sum_i |a_i| \right)^2 \frac{n^2}{4(A')^2} \leq n^2/4.$$

If there are no terms, return  $b_0 + nG_E$ . The mean-node ordering makes the expression recursion finite. At the parent's output use the value of  $n$  specified above; add the reserved noise for  $\mathbf{S}$ . A routine supplied with correlated seeds performs these same deterministic operations, without any change of rule.

At an ideal supplied center  $x_i + n_i Z$ , Lemma 7.1 now identifies this child with its standalone law at  $x_i$ . We still owe the construction of the shift vectors and a proof that the noisy supplied centers are accurate. We prove these in that order.

## 7.5 Query-preserving shifts and the deterministic cap

We next show that the shift vectors required in Lemma 7.1 exist with the universal bound (7.4). This also verifies that the definition is noncircular and has a deterministic query cap.

For a nonterminal  $S$ , shift its Gaussian position anchor by  $-\rho_e\Delta/r$ . For a nonterminal  $M$ , we require its position anchor  $y_*$  to shift by  $-\Delta/(b_*r)$  and leave its momentum anchor unchanged. To obtain this, apply the shift of its anchor  $S$  call and additionally shift that call's reserved seed by the coefficient  $-2R/b_*$  times  $\Delta/r$ . The ordinary shift changes its output by  $-\Delta/r$ . Since the reserved standard deviation is  $R/(2b_*)$ , the additional change is  $-R^2\Delta/(b_*^2r)$ . Multiplication by  $b_*$  makes the total change

$$- \left( b_* + \frac{R^2}{b_*} \right) \frac{\Delta}{r} = - \frac{\Delta}{b_* r}.$$

The extra slot is used in no query, so query invariance is preserved.

For a term of scale  $r\tau_i$ , the direct part of its supplied center then changes by  $k_i\Delta$ , where

$$k_i = 1 - \ell_i \rho_e \quad (\text{S}), \quad k_i = 1 - \ell_i / b_* \quad (\text{M}).$$
These coefficients satisfy  $|k_i|/\tau_i \leq C$ . For  $\mathsf{S}$ ,  $\rho_i \leq \rho_e$  gives  $1 - \rho_i \rho_e \leq 2(1 - \rho_i) \leq 2\tau_i$ . For  $\mathsf{M}$ , its two possible coefficients obey

$$0 \leq 1 - \rho_i \cos z / b_* \leq C(1 - \rho_i) + Cz^2,$$

with  $z = 0$  when there is no cosine. Use  $1 - \rho_i \leq \tau_i$ ,  $\tau_i \geq cR$ , and  $z^2/R \leq C\delta^{7t} \rightarrow 0$ .

Shift that child’s untransformed seed block by

<span id="page-37-0"></span>
$$\frac{k_i}{\tau_i} P_i^{-1} v_i \otimes \frac{\Delta}{r}. \quad (7.8)$$

If (7.4) holds for the child, the smallest eigenvalue of  $P_i$  is at least  $\sqrt{3}/2$ , so  $\|P_i^{-1}\|_{\text{op}} \leq 2$ . Formula (7.8) induces exactly the child's shift for center displacement  $k_i\Delta$ . Leave all residual noise slots fixed. Induction from leaf expressions upward shows that every mean output is unchanged, and therefore that the actual supplied-center change is precisely its direct-term change. All queries are preserved. The parent's final direct term is unchanged for  $\mathbf{M}$  and changes by  $-\Delta/r$  for  $\mathbf{S}$ , giving the required output behavior.

The center-supplying subtree and the invoked child have disjoint slots. In particular, the factor  $k_i/\tau_i$  in (7.8) multiplies only the shift of that child, not the shifts of routines used to supply its center. Those are other direct children of the same parent and are charged once in its total shift vector.

<!-- page 39 -->

<span id="page-38-1"></span>**Lemma 7.3** (Well-defined construction and query cap). *One can choose  $w > 0$ , depending only on  $K_0, t$  and the fixed Picard counts, and then choose the interpolation orders, so that the entire construction is well defined for all sufficiently large  $d$ . Every routine reached from a top call satisfies (7.4). Its total number of seed slots and oracle queries is at most  $\text{polylog}(d)\delta^{-t}$  on every execution.*

*Proof.* Let  $D_0$  be the dependency-depth bound in Theorem 6.7, and let  $F_0$  be its direct fan-out bound. Expanding a circuit into an expression tree costs at most  $(D_0 + 1)(1 + F_0)^{D_0}$  nodes. Its size is thus  $\text{polylog}(d)\delta^{-C_2w}$ , where  $C_2$  depends on the Picard counts but not on  $w$  or the interpolation orders. This bounds its direct child invocations and its own anchor and residual slots. Expanding through the height  $H$  from Lemma 7.2 gives  $\text{polylog}(d)\delta^{-C_3w}$  slots and terminal queries. Interpolation orders change only fixed multiplicative constants in these bounds, not  $C_2$  or  $C_3$ .

The terminal shift has norm 1. Assuming the shift bound for the children, the bounded ratios and inverse norms above show that a parent’s shift norm is at most a fixed constant times one plus the sum of its direct children’s shift norms, including the anchor call. The extra reserved-slot shift has bounded coefficient. The triangle inequality is sufficient even if ordinary and extra anchor shifts affect the same slot. Iterating through the fixed routine height gives the same bound  $\text{polylog}(d)\delta^{-C_3w}$ , after increasing  $C_3$  if necessary.

Choose  $w > 0$  with

$$C_3w < t/2, \quad w < t, \quad c_1w < t,$$

and only then choose the fixed interpolation orders needed in Theorem 6.7. For sufficiently large  $d$ , the last shift bound is smaller than  $D_s = \delta^{-t}$ . This is a valid bottom-up induction: it proves each child’s bound before using its inverse transformation in the parent. The count bound is also at most  $\text{polylog}(d)\delta^{-t}$ .

To make the parameter order explicit, first fix the Picard counts, hence  $D_0, H, C_3$ , then  $w$ , then the interpolation orders. The universal scalar  $D_s$  fixes every center-noise budget. The circuit shapes, labels, requested noises, and slot counts are determined by these scalar parameters before any shifts are computed. Compute child shifts before their matrices and the parent shift. No center value, oracle response, numerical-error estimate, or assumption (7.2) enters this finite construction or the count. Only terminal routines query  $g$ , once each; hence the bound is a cap on every execution, not an expected query count.  $\square$ 

## 7.6 Terminal errors and propagation of scales

The finite construction and its cap are now established independently of accuracy. We next verify its terminal errors and the size conditions needed by the numerical estimates.

<span id="page-38-0"></span>**Lemma 7.4** (Terminal accuracy). *In standalone use, a terminal call satisfying (7.2) obeys*

$$\begin{aligned} W_2(\mathcal{L}(\mathbf{M}), N(u, \sigma^2 I_d)) &\leq \text{polylog}(d)\sigma\delta^p D(x), \\ W_2(\mathcal{L}(\mathbf{S}_{\text{pre}}), \nu_{x,r} * N(0, 3\eta^2 I_d/4)) &\leq \text{polylog}(d)\delta^p D(x), \end{aligned}$$

where  $\mathbf{S}_{\text{pre}}$  is the output before adding its reserved noise  $\eta G_2/2$ . The sampling bound also holds after adding that same independent reserve to both laws. The fixed-seed center Lipschitz constant is at most  $\lambda$  for  $\mathbf{M}$  and  $r\lambda$  for  $\mathbf{S}$ .

*Proof.* For the standard Gaussian seed  $Z$ , the primitive moment bounds give

$$\|g(x + rZ) - u\|_{L^2} \leq CL(\sqrt{d} + r|g(x)|) \leq CLD(x).$$

<!-- page 40 -->

Since  $L/\sigma \leq \text{polylog}(d)\delta^b$  and  $p \leq b$ , this is within the mean error budget; couple the added Gaussian identically.

Let  $z_0$  be the mode of  $\nu_{x,r}$ , so  $z_0 = -rg(x + rz_0)$ . Then

$$\|Z - rg(x + rZ) - (Z + z_0)\|_{L^2} \leq l\|Z - z_0\|_{L^2} \leq ClD(x).$$

Also  $W_2(N(z_0, I_d), \nu_{x,r}) \leq Cl\sqrt{d}$ . Apply the synchronous comparison in Lemma 2.2 with Gaussian potential  $H_0(z) = |z - z_0|^2/2$  (contraction constant 1) and tilted potential  $H(z) = |z|^2/2 + F(x + rz)$ . Their gradient difference is  $r[g(x + rz) - g(x + rz_0)]$ , whose  $L^2(\nu_{x,r})$  norm is at most  $l\|Z - z_0\|_{L^2(\nu_{x,r})} \leq Cl\sqrt{d}$ . This proves the displayed Wasserstein bound under exactly the  $C^2$  and bounded-Hessian hypotheses of that lemma. Adding the same independent comparison noises proves the sampling error  $ClD(x) \leq \text{polylog}(d)\eta\delta^b D(x)$ , which is at most the requested bound because  $\eta \leq 1$  and  $p \leq b$ . Omitting  $G_2$  proves the pre-reserved assertion. The Lipschitz bounds follow directly from the two displayed terminal formulas.  $\square$ 

<span id="page-39-2"></span>**Lemma 7.5** (Size conditions descend through the routine tree). *Starting with a top call satisfying (7.2), every descendant satisfies that condition with its assigned labels, up to a uniform polylogarithmic factor. At each nonterminal circuit,*

<span id="page-39-0"></span>
$$\lambda A \leq \text{polylog}(d)\delta^{1/3}. \quad (7.9)$$

*For nonfinal expression terms within an M parent,  $\sigma_i \leq C\sigma$ ; within an S parent,  $r\sigma_i \leq C$ .*

*Proof.* For a final term of an M parent, the output uses only means of scale  $rR$ , so  $r_i = rR$ , while  $\sigma_i$  is a fixed positive multiple of  $\sigma$ . Thus  $L_i/\sigma_i$  gains a factor  $R$  and  $l_i$  gains  $R^2$ , allowing labels  $(b+t, p)$ . For a final term of an S parent,  $\sigma_i$  is a fixed positive multiple of  $\eta/r$ . Therefore  $L_i/\sigma_i \leq Cl/\eta$  and  $l_i \leq l$ , allowing the unchanged labels.

For a nonfinal term, let  $r\tau_{\text{prev}}$  be the scale of the node whose center is currently being supplied. Its expression is evaluated with budget  $r\tau_{\text{prev}}/(2D_s)$ , irrespective of the tier at which it occurs. Consequently

$$\sigma_i = \frac{r\tau_{\text{prev}}}{4D_s A}, \quad \frac{L_i}{\sigma_i} \leq \frac{CD_s \lambda A}{R}.$$

The coefficient estimates give  $\lambda A \leq \text{polylog}(d)\delta^{b-4t-c_1 w}$  for an M parent. For an S parent,  $\lambda A = C_1 l \leq \text{polylog}(d)\delta^b$ , since  $\eta \leq 1$ . Using  $D_s/R = \delta^{-2t}$  and  $c_1 w < t$  costs less than the allowed  $10t$  decrease in  $b$ . Also  $l_i \leq l$ . For the position-anchor S call of M,  $l/\eta \leq l/R$ , which has the same allowance. This proves the size conditions by the bounded routine height. All accumulated fixed and polylogarithmic factors are still one polylogarithmic factor.

As  $b > 1/2$  and  $4t + c_1 w < 5t < 1/6$ , the coefficient bounds imply (7.9). Finally, the positive declared bound for  $A$  includes a fixed multiple of  $r/\sigma$  in an M parent, so  $\sigma_i \leq r/(4D_s A) \leq C\sigma$ . For S,  $A = C_1 r^2$  gives  $r\sigma_i \leq 1/(4C_1 D_s) \leq C$ .  $\square$ 

## 7.7 Stability for arbitrary fixed seeds

<span id="page-39-1"></span>**Lemma 7.6** (Fixed-seed stability). *For every seed array, including correlated or transformed arrays, the compiled M output is a function of  $x$  with Lipschitz constant at most  $\text{polylog}(d)\lambda$ ; the normalized S output has constant at most  $\text{polylog}(d)r\lambda$ . If the anchors of a nonterminal M are treated as separate inputs, its Lipschitz constant in the position anchor is at most  $\text{polylog}(d)L$ .*

<!-- page 41 -->

*Proof.* Induct on routine height, with the terminal case supplied by Lemma 7.4. First hold the anchors fixed. A direct center term has Lipschitz constant 1 in  $x$  and at most  $Cr$  in a position anchor. The center-supplying expression combines child outputs with total absolute coefficient at most  $A$ . Using the child  $\mathbf{M}$  bound, the contribution of earlier supplied-center sensitivities is at most  $\text{polylog}(d)\lambda A$  times their maximum. By (7.9), this is small. Induction through the bounded expression depth therefore bounds center sensitivities by a constant times their direct sensitivities, with an allowed polylogarithmic factor.

At the final expression the coefficient sum is  $A_f$ . Its direct term has no center dependence when anchors are held fixed; for  $\mathbf{M}$  it also has no position-anchor dependence. Hence its center sensitivity is at most  $\text{polylog}(d)A_f\lambda$ , and its  $\mathbf{M}$  position-anchor sensitivity at most  $\text{polylog}(d)A_f\lambda r$ . These are the asserted bounds with anchors treated as separate inputs. The  $\mathbf{S}$  Gaussian anchor is indeed center independent. The  $\mathbf{M}$  position anchor is supplied by  $\mathbf{S}$  at the same center, whose center Lipschitz constant by induction is  $\text{polylog}(d)r\lambda$ . Its additional contribution is at most  $\text{polylog}(d)Lr\lambda = \text{polylog}(d)L^2$ , and  $L^2 \leq \lambda$  for  $r \leq 1$  and  $\lambda \leq 1$ . All seed transformations depend only on scalar parameters, not on  $x$ . The proof uses only fixed-seed identities and Lipschitz bounds, and therefore requires no seed independence.  $\square$ 

## 7.8 Standalone accuracy and the primitive theorem

We prove the law guarantees by induction on routine height. This is the only stage at which a routine’s seeds are assumed independent standard Gaussians. Such an assumption will be used for a child only after the absorption identity has restored its full standalone seed law.

<span id="page-40-1"></span>**Proposition 7.7** (Accuracy of the compiled routines). *For every call reached from the top labels, the standalone routines satisfy*

$$\begin{aligned} W_2(\mathcal{L}(\mathbf{M}), N(u, \sigma^2 I_d)) &\leq \text{polylog}(d)\sigma\delta^p D(x), \\ W_2(\mathcal{L}(\mathbf{S}_{\text{pre}}), \nu_{x,r} * N(0, 3\eta^2 I_d/4)) &\leq \text{polylog}(d)\delta^p D(x), \end{aligned}$$

where  $\mathbf{S}_{\text{pre}}$  denotes the output before its reserved noise. The latter bound also holds after adding the reserved noise to both laws, and

$$\|\mathcal{L}(\mathbf{S}) - \nu_{x,r} * N(0, \eta^2 I_d)\|_{\text{TV}} \leq \text{polylog}(d) \frac{\delta^p D(x)}{\eta}.$$

*Proof.* The terminal assertion is Lemma 7.4. All random variables below have finite second moments: the actual algorithms are finite compositions of affine maps and globally Lipschitz oracle evaluations, while ideal tilted variables have the primitive moment bounds. Thus all  $W_2$  comparisons are defined.

For a nonterminal  $\mathbf{M}$ , first couple its approximate  $\mathbf{S}$  position anchor to an ideal anchor, independently of all remaining seed blocks. The child labels are  $(b - 10t, p - 1/4)$ . By induction and Lemma 7.6, replacing this anchor costs at most

$$\text{polylog}(d)L\delta^{p-1/4}D(x).$$

After division by the mean error unit  $\sigma\delta^p D(x)$ , the cost is at most  $\text{polylog}(d)\delta^{b-1/4}$ , hence is bounded for large  $d$ . We may now assume that the position anchor has law  $b_*Z + RN$ , where  $Z \sim \nu_{x,r}$  and  $N$  is standard Gaussian, and that the momentum anchor is an independent standard Gaussian. These are exactly the input laws in Theorem 6.7.

Let  $x_i$  be the centers of the deterministic exact-mean circuit under these anchors, and put  $D_i = \sqrt{d} + |g(x_i)|$ . Their RMS values over anchors obey

<span id="page-40-0"></span>
$$\max_i \|D_i\|_{L^2} \leq \text{polylog}(d)D(x). \quad (7.10)$$

<!-- page 42 -->

Indeed, both position and momentum anchors have RMS at most  $CD(x)$ . Use  $|g(x_i)| \leq |g(x)| + \lambda|x_i - x|$  and the circuit’s direct terms. An exact primitive mean at a preceding center has magnitude at most  $CD_j$ . Their contribution to this maximum-of-RMS recurrence is at most  $C\lambda A$  times its previous maximum. This is small by (7.9); the direct terms cost at most  $CD(x)$ . Induction through the node ordering proves (7.10) without a maximum inside the expectation.

Condition on the anchors. For an expression  $E$ , write  $\epsilon_E$  for the  $W_2$  error of  $\text{Eval}(E, n)$  relative to its deterministic exact value plus  $N(0, n^2 I_d)$ . Couple the supplied center of its  $i$ th term to  $x_i + n_i Z$  with its conditional  $W_2$  error  $\epsilon_{E_i}$ . Use the same transformed child seeds on these two centers, drawn independently of this coupling. The fixed-seed Lipschitz bound costs at most  $\text{polylog}(d)\lambda\epsilon_{E_i}$ . At the ideal noisy center, Lemma 7.1 identifies the child’s law with its standalone law at  $x_i$ . The induction hypothesis therefore supplies the additional error  $\text{polylog}(d)\sigma_i\delta^{p_i}D_i$ .

Different term occurrences have disjoint blocks, so their outputs are independent conditional on the anchors. Product couplings compare them to independent noised exact means. Together with the independent residual in (7.7), the ideal sum has exactly covariance  $n^2 I_d$ . We conclude that

<span id="page-41-0"></span>
$$\epsilon_E \leq \sum_i |a_i| [\text{polylog}(d)\lambda\epsilon_{E_i} + \text{polylog}(d)\sigma_i\delta^{p_i}D_i]. \quad (7.11)$$

Notice the order of this argument: inaccurate supplied centers use only pathwise stability, and standalone accuracy is invoked only after Gaussian absorption. No assertion is made that the actual algorithm’s intermediate states have the ideal input laws.

Take RMS in the anchors and expand (7.11) through the finite expression tree. At its root, direct-child labels have  $p_i = p$  and

$$\sum_i |a_i| \sigma_i \leq A_f \frac{n}{2A_f} = n/2.$$

Thus their intrinsic errors fit the requested budget. At tier  $j \geq 2$ , absolute coefficient sums and Lipschitz factors contribute at most

$$A_f (\text{polylog}(d)\lambda A)^{j-1}.$$

All such children have the single accuracy-label loss  $p_i = p - 1/4$ , not one loss per expression tier. Their noise units are at most  $C\sigma$  in an  $M$  parent and  $C/r$  in an  $S$  parent by Lemma 7.5; these units combine with  $A_f = C_1$  or  $C_1 r$ , respectively. Already the first factor  $\text{polylog}(d)\lambda A \leq \text{polylog}(d)\delta^{1/3}$  pays for the loss  $\delta^{-1/4}$ , leaving a positive power  $\delta^{1/12}$ . The bounded expression depth allows all further tiers and polylogarithmic factors to be summed. Leaf affine expressions have zero error. This proves the required final evaluation error.

Conditionally on the anchors, the ideal final evaluation is its deterministic exact-mean circuit value plus a Gaussian of the specified fixed covariance. Its noise may therefore be taken independent of the anchors. By Lemma 7.5, Theorem 6.7 applies. It compares the ideal mean circuit to  $N(u, \sigma^2 I_d/4)$  and the ideal sampling circuit to  $\nu_{x,r} * N(0, \eta^2 I_d/4)$ , with the respective errors  $\text{polylog}(d)\sigma\delta^J D(x)$  and  $\text{polylog}(d)\delta^J D(x)$ . Since  $J = K_0 + 2$  and  $p \leq K_0$ , both errors fit the requested bounds. Couple the independent evaluation noise identically in each comparison. For  $M$ , its variance  $3\sigma^2/4$  raises the Gaussian target variance from  $\sigma^2/4$  to  $\sigma^2$ . For  $S$ , its variance  $\eta^2/2$  raises the Gaussian convolution variance from  $\eta^2/4$  to  $3\eta^2/4$ . This closes the standalone induction. Adding the common reserved noise preserves the  $W_2$  bound; Gaussian smoothing by its standard deviation  $\eta/2$  gives the stated total variation bound by (2.7).  $\square$ 

*Proof of Theorem 2.1.* Use the top  $S$  call with  $(b, p, \eta) = (1, K_0, 1)$ . Because  $l = \delta r^2 \leq \delta$ , its size condition holds with constant 1. Proposition 7.7 gives both  $W_2$  and total variation error at most

<!-- page 43 -->

 $\text{polylog}(d)\delta^{K_0}D(x)$  from  $\nu_{x,r} * N(0, I_d)$ , uniformly in  $x$  and  $0 < r \leq 1$ . Lemma 7.3 gives at most  $\text{polylog}(d)\delta^{-t}$  evaluations of  $g$  on every execution. The output has the form  $X_{\text{pre}} + G/2$ , where the reserved standard Gaussian  $G$  is independent of  $X_{\text{pre}}$  and all queries, and the pre-reserved conclusion of Proposition 7.7 gives  $W_2(\mathcal{L}(X_{\text{pre}}), \nu_{x,r} * N(0, 3I_d/4)) \leq \text{polylog}(d)\delta^{K_0}D(x)$ . The exact means and numerical comparison laws serve only to analyze this finite algorithm; its only oracle operations are the terminal evaluations.  $\square$ 

<span id="page-42-0"></span>

## 8 From noisy conditional samples to the target law

The auxiliary algorithm returns a conditional sample with an added Gaussian. We now use it to sample the original, unnoised law  $\pi_V$ . The construction has two stages. A contracting proximal chain first approaches  $\tilde{\pi} = \pi_V * N(0, hI_d)$ . Conditional on its output, a sequence of variance-halving steps reduces the remaining sampling problem to a law close to a mode-centered Gaussian. The numbers of calls in both stages are prescribed in advance.

Throughout this section,  $V \in C^2(\mathbb{R}^d)$  satisfies  $V(0) = 0$ ,  $\nabla V(0) = 0$ , and  $I_d \preceq \nabla^2 V \preceq 2I_d$  everywhere. The origin is therefore the supplied minimizer. Each original query returns both  $V$  and  $\nabla V$  at the queried point. The main construction uses only the gradient; the bounded-dimensional fallback also uses the value. We fix  $0 < e < 1$ , put  $\delta = d^{-e}$  and  $h = \delta/2$ , and take an integer  $K_0 > 2 + 1/e$ . Choose  $t > 0$  as in (2.3), and fix the approximation orders required by Theorem 2.1. All sufficiently-large-dimension thresholds below are uniform in  $V$ .

### 8.1 A contracting noised chain

The Gaussian proximal sampler alternates a Gaussian step with a restricted Gaussian conditional draw [19, Definition 1 and Lemmas 2 and 4]; see also Chen et al. [11, Section 3 and Theorem 1]. We use the chain on the noised variable and prove its contraction directly.

For  $y \in \mathbb{R}^d$ , denote by  $\kappa_y$  the probability law with density proportional to

<span id="page-42-1"></span>
$$\exp\left(-V(x') - \frac{|x' - y|^2}{2h}\right). \quad (8.1)$$

The ideal transition  $P_h$  draws  $x' \sim \kappa_y$  and returns  $x' + \sqrt{h}N$ , where  $N$  is an independent standard Gaussian. Thus  $P_h(y, \cdot) = \kappa_y * N(0, hI_d)$ .

<span id="page-42-2"></span>**Lemma 8.1** (Proximal contraction). *The law  $\tilde{\pi}$  is invariant for  $P_h$ , and*

$$W_2(\kappa_{y_1}, \kappa_{y_2}) \leq \frac{|y_1 - y_2|}{1 + h}.$$

*Consequently, for input laws  $\mu, \eta$  of finite second moment,*

$$W_2(\mu P_h, \eta P_h) \leq \frac{W_2(\mu, \eta)}{1 + h}.$$

*Proof.* Under the joint law  $\pi_V(dx)N(x, hI_d)(dy)$ , the conditional law of  $x$  given  $y$  is  $\kappa_y$ . Drawing this conditional and then redrawing  $y$  given  $x$  preserves the joint law, whose  $y$ -marginal is  $\tilde{\pi}$ .

The potential in (8.1) has curvature at least  $1 + 1/h$ . Replacing  $y_1$  by  $y_2$  changes its gradient by the constant vector  $(y_1 - y_2)/h$ . The synchronous comparison (2.5) therefore bounds the conditional  $W_2$  distance by  $|y_1 - y_2|/(1 + h)$ . Couple the subsequent Gaussian increments identically. Integrating these conditional couplings against an input coupling, as in Lemma 2.3, proves the kernel contraction.  $\square$ 

<!-- page 44 -->

To implement this transition, substitute  $x' = y + \sqrt{h}z$  in (8.1). The normalized conditional potential becomes  $|z|^2/2 + F_y(z)$ , where

<span id="page-43-2"></span>
$$F_y(z) = V(y + \sqrt{h}z), \quad g_y(z) = \nabla F_y(z) = \sqrt{h} \nabla V(y + \sqrt{h}z). \quad (8.2)$$

The Hessian bound and  $\nabla V(0) = 0$  give

$$\text{Lip}(g_y) \leq 2h = \delta, \quad |g_y(0)| \leq 2\sqrt{h}|y|.$$

An evaluation of  $g_y$  is one original first-order query. Apply Theorem 2.1 to  $F_y$  at center zero and scale one, with fresh standalone seeds, and map its output  $S$  to  $y + \sqrt{h}S$ . This defines the actual transition  $\hat{P}_h$ . The primitive already approximates  $Z + N$ , so the ideal comparison law of this affine image is exactly  $P_h(y, \cdot)$ . In particular, the primitive's independent final reserve  $G/2$  is retained. Its pre-reserve  $W_2$  guarantee and Gaussian smoothing are what supply the following TV guarantee:

<span id="page-43-0"></span>
$$\begin{aligned} W_2(\hat{P}_h(y, \cdot), P_h(y, \cdot)) &\leq \sqrt{h} B_d \delta^{K_0} (\sqrt{d} + 2\sqrt{h}|y|), \\ \|\hat{P}_h(y, \cdot) - P_h(y, \cdot)\|_{\text{TV}} &\leq B_d \delta^{K_0} (\sqrt{d} + 2\sqrt{h}|y|). \end{aligned} \quad (8.3)$$

Here and below  $B_d = C(1 + \log d)^C$  may be increased by a fixed factor or power. Its constants depend only on the fixed parameters, not on the center, oracle, or random history.

<span id="page-43-1"></span>**Proposition 8.2** (Mixing of the approximate noised chain). *With  $K_0 > 2 + 1/e$  and  $t$  chosen above, start the  $\hat{P}_h$ -chain at zero and run  $\lceil Ch^{-1} \log d \rceil + 1$  steps. For a sufficiently large fixed  $C$ , its output has total-variation distance  $o(1)$  from  $\tilde{\pi}$ , uniformly over all admissible  $V$ .*

*Proof.* Lemma 2.2, applied at the mode zero, gives  $\mathbb{E}_{\pi_V} |X|^2 \leq d$ . Hence the root mean square under  $\tilde{\pi}$  is at most  $C\sqrt{d}$ . Let  $\mu_k$  be the actual law after  $k$  steps, and set  $a_k = W_2(\mu_k, \tilde{\pi})$ . Then

$$\left( \int |y|^2 \mu_k(dy) \right)^{1/2} \leq a_k + C\sqrt{d}.$$

All these moments are finite. Indeed they are finite at  $k = 0$ , and the local  $W_2$  bound in (8.3), together with the conditional moment bounds for  $P_h$ , propagates finite second moments to the next step.

Take the root mean square of the first local error in (8.3). Conditional coupling and Lemma 8.1 give

$$a_{k+1} \leq \left( \frac{1}{1+h} + 2hB_d \delta^{K_0} \right) a_k + C\sqrt{h} B_d \delta^{K_0} \sqrt{d}.$$

For all large  $d$ , the coefficient of  $a_k$  is at most  $1 - ch$  for an absolute  $c > 0$ . Since  $a_0 \leq C\sqrt{d}$ , summing this geometric recurrence yields

$$a_k \leq C\sqrt{d} e^{-chk} + Ch^{-1/2} B_d \delta^{K_0} \sqrt{d}. \quad (8.4)$$

The second term is  $o(\sqrt{h})$ : after division by  $\sqrt{h}$ , it is bounded by a constant times  $B_d \delta^{K_0-1} \sqrt{d}$ , which tends to zero because  $e(K_0 - 1) > 1/2$ . At  $k = \lceil Ch^{-1} \log d \rceil$ , a sufficiently large fixed  $C$  makes the first term  $o(\sqrt{h})$  as well.

Use one more transition to obtain TV control. The mixture bound in Lemma 2.3 gives

$$\|\mu_k \hat{P}_h - \mu_k P_h\|_{\text{TV}} \leq B_d \delta^{K_0} [\sqrt{d} + 2\sqrt{h}(a_k + C\sqrt{d})] = o(1).$$

For the remaining comparison, the conditional  $x'$ -laws from  $\mu_k$  and  $\tilde{\pi}$  can be coupled with root mean square at most  $a_k/(1+h)$ . Their common independent  $\sqrt{h}$ -Gaussian then gives, by (2.7),

$$\|\mu_k P_h - \tilde{\pi} P_h\|_{\text{TV}} \leq \frac{a_k}{(1+h)\sqrt{h}} = o(1).$$

Invariance of  $\tilde{\pi}$  completes the proof.  $\square$ 

<!-- page 45 -->

## 8.2 Conditional descent and its ideal histories

An exact draw from  $\kappa_y$  with  $y \sim \tilde{\pi}$  has marginal  $\pi_V$ . We next implement this unnoised conditional draw. For its analysis, first replace the incoming approximate  $y$  by  $y \sim \tilde{\pi}$ . Applying the same conditional algorithm to both inputs costs at most the TV error of Proposition 8.2, by data processing.

For a related recursive restricted-Gaussian-oracle framework, see Chen–Chewi–Lu–Zhang [9, Algorithm 3.3 and Section 6.3]. The construction here uses fixed variance halving, mode-centered Gaussian termination, and an every-execution query cap.

Fix  $y$  temporarily. Keep  $F_y$  and its oracle  $g_y$  fixed throughout the conditional algorithm; only the primitive center and scale change. At center  $x$  and scale  $r$ , the desired normalized law is

$$\nu_{x,r}(dz) \propto \exp(-|z|^2/2 - F_y(x + rz)) dz.$$

Suppose first that  $Z \sim \nu_{x,r}$  and that  $N$  is an independent standard Gaussian. Given  $Y = Z + N$ , the conditional density of  $Z$  is proportional to

$$\exp(-|z - Y/2|^2 - F_y(x + rz)).$$

Substitute  $z = Y/2 + z_{\text{new}}/\sqrt{2}$  to obtain the exact identity

<span id="page-44-0"></span>
$$Z = \frac{Y}{2} + \frac{Z_{\text{new}}}{\sqrt{2}}, \quad Z_{\text{new}} \mid Y \sim \nu_{x+rY/2, r/\sqrt{2}}. \quad (8.5)$$

The actual algorithm starts at  $x_0 = 0, r_0 = 1$  and uses  $J = \lceil C_1 \log d \rceil$  levels. At each  $0 \leq j < J$ , it calls Theorem 2.1 with fresh seeds at  $(x_j, r_j)$  to produce a noised observation  $Y_j$ , and sets

$$x_{j+1} = x_j + r_j Y_j / 2, \quad r_{j+1} = r_j / \sqrt{2}.$$

At level  $J$ , it produces a base sample  $Z_J$  by the Gaussian rule given below and returns

$$y + \sqrt{h} (x_J + r_J Z_J).$$

To identify this output, define the backwards variables  $Z_j = Y_j/2 + Z_{j+1}/\sqrt{2}$  for the analysis. The center update gives

$$x_j + r_j Z_j = x_j + r_j Y_j / 2 + (r_j / \sqrt{2}) Z_{j+1} = x_{j+1} + r_{j+1} Z_{j+1}.$$

Since  $x_0 = 0$  and  $r_0 = 1$ , the returned point is therefore  $y + \sqrt{h} Z_0$ . By (8.5), ideal observations and an exact base conditional sample would make this an exact draw from  $\kappa_y$ .

We must control the errors at random centers. The useful moment bound concerns the history in which all preceding observations have their ideal laws.

<span id="page-44-1"></span>Lemma 8.3 (Moments along the ideal descent). If y ∼ πe and every conditioning observation preceding level j is ideal, then

$$b_j := \left( \mathbb{E} |g_y(x_j)|^2 \right)^{1/2} \leq C\sqrt{d} \quad (0 \leq j \leq J),$$

with an absolute C for all sufficiently large d.

<!-- page 46 -->

*Proof.* The initial estimate follows from  $|g_y(0)| \leq 2\sqrt{h}|y|$  and the moment bound for  $\tilde{\pi}$ . Conditional on an ideal history, the next observation has the law of  $Z + N$  at center  $x_j$  and scale  $r_j = 2^{-j/2}$ . Equation (2.6) therefore gives

$$\left( \mathbb{E}[|Y_j|^2 \mid x_j, y] \right)^{1/2} \leq C(\sqrt{d} + r_j |g_y(x_j)|).$$

The center update and  $\text{Lip}(g_y) \leq \delta$  imply, by the conditional and then unconditional  $L^2$  triangle inequalities,

$$b_{j+1} \leq (1 + C\delta r_j^2)b_j + C\delta r_j\sqrt{d}.$$

Both  $\sum_{j\geq 0} r_j$  and  $\sum_{j\geq 0} r_j^2$  are bounded by absolute constants. In particular the products of  $1 + C\delta r_j^2$  are bounded by  $\exp(C\delta \sum_j r_j^2)$ . Expanding the recurrence proves the stated uniform bound.  $\square$ 

Here is the precise replacement order used to sum the TV errors. For  $0 \leq j \leq J$ , let  $H_j$  be the output law when the first  $j$  observations are ideal, all later observations use the actual primitive, and the base rule is the actual Gaussian rule. For  $0 \leq j < J$ , the laws  $H_j$  and  $H_{j+1}$  have the same ideal prefix of length  $j$ . Conditional on that prefix, only the next observation kernel changes; all subsequent computation is the same probability kernel. Data processing and the mixture TV bound therefore give

<span id="page-45-1"></span>
$$\|H_j - H_{j+1}\|_{\text{TV}} \leq B_d \delta^{K_0} \mathbb{E}_{\text{ideal}} [\sqrt{d} + |g_y(x_j)|].$$

The expectation includes  $y \sim \tilde{\pi}$  and the common ideal prefix. Lemma 8.3 now yields

$$\|H_0 - H_J\|_{\text{TV}} \leq CJB_d\delta^{K_0}\sqrt{d} = o(1). \quad (8.6)$$
Thus errors are summed using only ideal-history moments. It remains to compare the actual and exact base laws under that same ideal history.

## 8.3 The Gaussian base rule

At depth  $J$ , write  $l = \delta r_J^2$  and start at  $z^{(0)} = 0$ . Make exactly  $m_0 = \lceil C_2 \log d \rceil$  gradient iterations

$$z^{(k+1)} = -r_J g_y(x_J + r_J z^{(k)}), \quad 0 \leq k < m_0. \quad (8.7)$$
The base output is  $Z_J = z^{(m_0)} + G$ , for a fresh standard Gaussian  $G$ . The iteration map has Lipschitz constant at most  $l$ . Its unique fixed point is the mode  $z_0$  of  $\nu_{x_J, r_J}$ , and (2.6) gives

$$|z^{(m_0)} - z_0| \leq l^{m_0} |z_0| \leq l^{m_0} \frac{r_J |g_y(x_J)|}{1 - l}. \quad (8.8)$$
The following comparison explains why a Gaussian centered there completes the construction.

**Lemma 8.4** (Mode-centered Gaussian approximation). *For any  $F \in C^2(\mathbb{R}^d)$  with  $\text{Lip}(\nabla F) \leq \lambda$ , center  $x$ , and scale  $0 < r \leq 1$  such that  $l = \lambda r^2 \leq 1/2$ , let  $z_0$  be the mode of  $\nu_{x,r}$ . Then*

<span id="page-45-0"></span>
$$\|\nu_{x,r} - N(z_0, I_d)\|_{\text{TV}} \leq Cl\sqrt{d}.$$

*Proof.* Translate by  $z_0$ . Up to an additive constant, the potential of  $w = z - z_0$  is  $|w|^2/2 + J(w)$ , where

$$J(w) = z_0 \cdot w + F(x + r(z_0 + w)) - F(x + rz_0).$$

<!-- page 47 -->

The mode equation gives  $\nabla J(0) = 0$ , and  $\text{Lip}(\nabla J) \leq l$ . In particular  $J(0) = 0$  and  $|J(w)| \leq l|w|^2/2$ . For  $0 \leq s \leq 1$ , the potential  $|w|^2/2 + sJ(w)$  has mode zero and Hessian between  $(1-l)I_d$  and  $(1+l)I_d$ . Its law  $\mu_s$  satisfies, by Lemma 2.2,

$$\text{Var}_{\mu_s} J \leq \frac{1}{1-l} \mathbb{E}_{\mu_s} |\nabla J|^2 \leq \frac{l^2}{1-l} \mathbb{E}_{\mu_s} |w|^2 \leq \frac{l^2 d}{(1-l)^2} \leq 4l^2 d.$$

The same quadratic bounds justify differentiating

$$\Phi(s) = \log \int_{\mathbb{R}^d} e^{-|w|^2/2 - sJ(w)} dw$$

twice under the integral, and give  $\Phi''(s) = \text{Var}_{\mu_s} J$ . Since  $\mu_0 = N(0, I_d)$ ,

$$\text{KL}(\mu_0 \| \mu_1) = \Phi(1) - \Phi(0) - \Phi'(0) = \int_0^1 (1-s) \Phi''(s) ds \leq 2l^2 d.$$

Pinsker's inequality, followed by translation back by  $z_0$ , proves the assertion.  $\square$ 

Under an ideal history, the Gaussian shift bound and (8.8) bound the expected TV error of the base rule by

$$C\delta 2^{-J} \sqrt{d} + C(\delta 2^{-J})^{m_0} \frac{2^{-J/2} \sqrt{d}}{1 - \delta 2^{-J}}. \quad (8.9)$$

Here the second term uses Lemma 8.3. Choose the fixed  $C_1$  large enough that  $\delta 2^{-J} \sqrt{d} \rightarrow 0$ . A sufficiently large fixed  $C_2$  makes the second term tend to zero as well. Replacing the base law under the ideal history therefore changes TV by  $o(1)$ . By (8.5), the resulting completely ideal conditional algorithm returns  $\kappa_y$ . Averaging over  $y \sim \tilde{\pi}$  gives  $\pi_V$ .

Combining this base comparison, (8.6), and the initial replacement of the incoming  $y$  proves

<span id="page-46-1"></span>
$$\|\mathcal{L}(X_{\text{out}}) - \pi_V\|_{\text{TV}} = o(1), \quad (8.10)$$

uniformly over admissible  $V$ . The final Gaussian is used to approximate the last conditional law; the law in (8.10) is the original target without an additional convolution.

## 8.4 Query counts and all dimensions

<span id="page-46-0"></span>**Theorem 8.5** (Subpolynomial upper bound). *For every fixed  $\varepsilon > 0$ , there is  $C_\varepsilon < \infty$  such that, for every integer  $d \geq 2$ , a measurable algorithm using the exact value-and-gradient oracle makes at most  $C_\varepsilon d^\varepsilon$  queries on every execution and returns a sample within TV distance  $1/10$  of  $\pi_V$  for every  $V$  satisfying (1.1). Thus*

$$Q(d) \leq C_\varepsilon d^\varepsilon \quad (d \geq 2).$$

*Proof.* Given  $\varepsilon > 0$ , first choose  $e \in (0, 1)$  with  $2e < \varepsilon$ , then an integer  $K_0 > 2 + 1/e$ , and then  $t > 0$  satisfying (2.3). Fix the auxiliary construction's orders in its prescribed order, and finally the constants in the chain, descent depth, and base iteration count. These choices may depend on  $\varepsilon$ , but they are fixed before observing the oracle or the random seeds.

Every invocation of Theorem 2.1 uses at most  $\text{polylog}(d) \delta^{-t}$  evaluations of the gradient oracle  $g_y$ . By (8.2), each evaluation is one original query, including calls at random descent centers. The cap is uniform in those centers. There are  $O(\delta^{-1} \log d)$  proximal calls,  $O(\log d)$  descent calls, and  $O(\log d)$  additional gradient queries in the base rule. Summing gives the deterministic cap

$$\text{polylog}(d) \delta^{-(1+t)} = d^{e(1+t) + o(1)}. \quad (8.11)$$

<!-- page 48 -->

The query counts and recursion shapes of this construction are fixed by the scalar parameters; they do not depend on oracle magnitudes or approximation events. All maps are measurable by the primitive theorem and the explicit finite operations above. Since  $t < 1$ , we have  $e(1+t) < 2e < \varepsilon$ . The fixed polylogarithmic factors fit  $C_\varepsilon d^\varepsilon$  for all sufficiently large  $d$ . Equation (8.10) gives TV error at most 1/10 above a uniform dimension threshold.

For each of the finitely many smaller dimensions, use independent standard Gaussian proposals. Accept a proposal  $X$  with probability

$$\exp(-V(X) + |X|^2/2).$$

Integrating the Hessian bounds from the known minimizer gives  $|x|^2/2 \leq V(x) \leq |x|^2$ . The acceptance probability is therefore at most one, and its average is at least  $\mathbb{E}e^{-|X|^2/2} = 2^{-d/2}$ . The proposal density times its acceptance probability is proportional to  $e^{-V(x)}$ , so an accepted proposal has law  $\pi_V$ .

Cap the number of trials at  $[4 \cdot 2^{d/2}]$ . Return the first accepted proposal, or zero if none is accepted. The failure probability is at most  $e^{-4} < 1/10$ ; conditional on success, the returned proposal has law  $\pi_V$ . The fallback thus has TV error at most  $e^{-4}$  and makes at most the prescribed number of original first-order queries on every execution, one per trial. Increasing  $C_\varepsilon$  covers these finitely many caps. This proves the assertion for all  $d \geq 2$ .  $\square$ 

Theorem 8.5 proves the upper assertion of Theorem 1.1. Its approximation orders depend on the fixed exponent  $\varepsilon$ ; the result concerns oracle calls and imposes no bound on the real computation between them. The next section proves the independent logarithmic lower bound.

<span id="page-47-1"></span>

## 9 A logarithmic oracle lower bound

The lower bound already holds for centered Gaussian targets, whose minimizer is known. The obstruction is therefore present in the same oracle model as the upper bound. We adapt the Gaussian block-Krylov strategy of Chewi et al. [13, Section 5.3.3, Lemma 39 and Theorem 45], which already yields logarithmic dependence on dimension at fixed condition number. We give a complete argument for the spectral interval  $[1, 2]$  and total-variation accuracy 1/10 used here, covering arbitrary measurable adaptive algorithms and unrestricted real computation.

<span id="page-47-0"></span>**Theorem 9.1.** *There are absolute constants  $c > 0$  and  $d_0$  such that  $Q(d) \geq c \log d$  for every  $d \geq d_0$ . This bound holds even when the inputs are restricted to potentials  $V(x) = x^T Ax/2$  with  $I \preceq A \preceq 2I$ . The query cap is imposed on every execution, and the algorithm may use arbitrary private randomness independent of its input.*

For these potentials the gradient reply is  $Ax$ , and the value  $x^T Ax/2$  is already determined by the query and its gradient reply. Thus an exact value-and-gradient query is equivalent to one query to  $x \mapsto Ax$ . Each potential belongs to  $\mathcal{V}_d$ , has minimizer 0, and has target  $N(0, A^{-1})$ .

The proof has three steps. First, deferred revelation of a random rotation represents any output in a Gaussian block-Krylov span, including outputs outside the span of the actual queries and replies. Second, a cosine statistic is small uniformly on this enlarged random span. Finally, the same statistic has a large bias under the target Gaussian, which separates the two joint experiments in total variation. These steps use no result from the sampling upper bound.

<!-- page 49 -->

## 9.1 Adaptive queries and unrevealed rotations

We first record a representation of an arbitrary algorithm’s output. The auxiliary Gaussian vectors in this representation are independent of one another, but need not be independent of the input matrix.

<span id="page-48-1"></span>**Lemma 9.2** (Deferred rotation). *Let  $\Lambda$  be a fixed real diagonal  $d \times d$  matrix, let  $O$  be Haar distributed on the orthogonal group, and set  $A = O\Lambda O^T$ . Consider any measurable randomized algorithm, with private randomness independent of  $O$ , making at most  $q$  adaptive queries to the map  $x \mapsto Ax$ , where  $2q + 1 < d$ , and producing an output  $X \in \mathbb{R}^d$ . There is an extension of this experiment carrying independent standard Gaussian vectors  $g_1, \dots, g_{q+1} \in \mathbb{R}^d$  such that*

<span id="page-48-0"></span>
$$O^T X \in \text{span}\{\Lambda^j g_i : 1 \leq i \leq q+1, 0 \leq j \leq q\} \quad \text{almost surely.} \quad (9.1)$$

The joint law of the original variables, including the algorithm’s randomness and O, is unchanged. The vectors gi need not be independent of O or of A.

Proof. Include all the algorithm’s randomness, including any randomness used at output, in a private seed independent of O. Fix this seed for the moment. Pad executions with zero queries so that there are exactly q query slots.

We use the following conditional property of Haar measure. For a fixed restriction  $T : E \rightarrow W$  of an orthogonal map, the conditional law of its remaining restriction is uniform among isometries from  $E^\perp$  to  $W^\perp$ . For a specified unit vector in either complement, its partner is uniform on the unit sphere of the other complement. After revealing that pair, the map between the smaller complements is again uniform. This follows from invariance under the orthogonal transformations fixing  $E$  and  $W$  pointwise. Applying this rule successively also permits each specified direction to be a measurable function of the already revealed data.

All conditional laws below are laws of finite-dimensional data after the seed has been fixed. To represent the subspaces and partial isometries measurably, apply Gram–Schmidt to the revealed vectors in their order of appearance, discard zero residuals, and complete a basis by scanning the standard coordinate vectors in order. These operations are Borel on each rank stratum. Thus regular conditional laws and the successive Gaussian draws can be chosen as measurable kernels; no continuity of the algorithm’s query maps is required.

Initially  $E = W = \{0\}$ . After each reply, reveal the restriction  $T = O|_E$ , where  $E$  is the span of the eigenframe coordinates of all queries and replies so far, and  $W = OE$  is their span in the original coordinates. Our conditional invariant is that the unrevealed map is Haar on the two complements, given the full latent history: the seed, the transcript, this restriction, and all auxiliary variables constructed so far.

Let  $x$  be the next query, which is fixed given that history. Write  $x = x_W + x_{\perp}$  according to  $W \oplus W^{\perp}$ . The preimage of  $x_W$  is known. If  $x_{\perp} \neq 0$ , put

$$w = \frac{x_{\perp}}{|x_{\perp}|}, \quad v = O^T w \in E^{\perp}.$$

Conditionally on the history,  $v$  is uniform on the complementary unit sphere. Let  $h$  be a standard Gaussian vector in  $E$ , and let  $a$  have the distribution of the Euclidean norm of a standard Gaussian in  $\mathbb{R}^{d-\dim E}$ . Draw  $h$  and  $a$  independently of one another and of the unrevealed map, conditional on the history, and define

$$g_i = h + av.$$

The Gaussian polar decomposition shows that  $g_i$  is a standard Gaussian in  $\mathbb{R}^d$  conditional on the entire previous history. Moreover,  $a > 0$  almost surely, so  $v = (g_i - h)/a \in E + \text{span}\{g_i\}$ . Reveal

<!-- page 50 -->

 $Ov = w$  and extend  $T$  to  $E + \text{span}\{v\}$ . Conditioning on the full vector  $g_i$  does not reveal any further part of  $O$ : its parallel component  $h$  and complementary radius  $a$  are independent auxiliary variables, and its normalized complementary component is precisely  $v$ . Thus the conditional Haar invariant persists. If  $x_{\perp} = 0$ , instead draw a fresh independent standard Gaussian  $g_i$  and make no extension at this step.

In either case the query preimage  $u = O^T x$  is now known and lies in the old space  $E + \text{span}\{g_i\}$ . Its reply has preimage  $\Lambda u$ . Project  $\Lambda u$  onto the enlarged eigenframe space. The image of this projection is known. If the residual is nonzero, reveal the image under  $O$  of its unit direction and extend the isometry once more. This is the other form of the same Haar-revelation rule: the direction in the eigenframe is fixed by the current history, and its image is uniform in the unrevealed complementary sphere. The resulting reply is exactly  $Ax$ , and the conditional invariant is preserved.

Every  $g_i$  has conditional law  $N(0, I_d)$  given all earlier Gaussian vectors and the earlier history. Consequently these vectors are independent. To check the polynomial degrees, let  $E_i$  be the revealed eigenframe space after reply  $i$ . Induction gives

$$E_i \subseteq \text{span}\{\Lambda^j g_a : 1 \leq a \leq i, 0 \leq j \leq i\}.$$

Indeed, the new query preimage is in  $E_{i-1} + \text{span}\{g_i\}$ , and adjoining its reply applies  $\Lambda$  once. All old directions remain in the indicated larger span.

Finally treat the algorithm's output as one more query direction, with no reply: repeat the preimage construction using  $g_{q+1}$ . This gives  $O^T X \in E_q + \text{span}\{g_{q+1}\}$ , proving (9.1). At most two dimensions were exposed per oracle query and one for the output, so the assumed dimension inequality ensures that every required complement is available. The construction started with the genuine Haar input and never altered it. Its added variables are obtained by measurable kernels from the original variables and independent auxiliary draws. The construction therefore applies jointly measurably for the fixed-seed algorithms; integrating over the original independent seed proves the assertion for randomized algorithms.  $\square$ 

## 9.2 A statistic invisible on the block span

For the rest of the section define

<span id="page-49-1"></span>
$$\theta_k = \frac{(k - 1/2)\pi}{d}, \quad \lambda_k = \frac{3 + \cos \theta_k}{2}, \quad \Lambda = \text{diag}(\lambda_1, \dots, \lambda_d), \quad 1 \leq k \leq d. \quad (9.2)$$

All eigenvalues lie strictly between 1 and 2. For an integer  $q \geq 0$  put

$$n = 2q + 1, \quad p_k = \cos(n\theta_k), \quad D_p = \text{diag}(p_1, \dots, p_d).$$

The frequency  $n$  exceeds twice the polynomial degree in (9.1). This makes the quadratic form  $u^T D_p u$  small simultaneously for all vectors in that random span.

<span id="page-49-2"></span>**Lemma 9.3.** *Suppose  $4q + 1 < 2d$ , and let  $g_1, \dots, g_{q+1}$  be independent standard Gaussian vectors. Set*

$$\mathcal{K}_q = \text{span}\{\Lambda^j g_i : 1 \leq i \leq q + 1, 0 \leq j \leq q\}, \quad \tau_d = \frac{40(q + 1)^2}{\sqrt{d}}.$$

*If  $\tau_d \leq 1/2$ , then, with probability at least 0.99,*

<span id="page-49-0"></span>
$$|u^T D_p u| \leq 2\tau_d |u|^2 \quad \text{for every } u \in \mathcal{K}_q. \quad (9.3)$$

<!-- page 51 -->

*Proof.* Let  $m = (q + 1)^2$  and form a  $d \times m$  matrix  $B$ , whose columns are indexed by  $(i, j)$  with  $1 \leq i \leq q + 1$  and  $0 \leq j \leq q$ , by

$$B_{k,ij} = d^{-1/2} (g_i)_k c_j \cos(j\theta_k), \quad c_0 = 1, \quad c_j = \sqrt{2} \quad (j \geq 1).$$

The functions  $\cos(j\theta)$  are degree- $j$  polynomials in  $\cos\theta$  with nonzero leading coefficients. Since  $\cos\theta_k = 2\lambda_k - 3$ , the range of  $B$  is precisely  $\mathcal{K}_q$ .

Discrete cosine orthogonality gives

<span id="page-50-0"></span>
$$\mathbb{E}B^T B = I_m, \quad \mathbb{E}B^T D_p B = 0. \quad (9.4)$$

For completeness, the equally spaced half-grid satisfies

<span id="page-50-2"></span>
$$\sum_{k=1}^d \cos(\ell \theta_k) = \frac{\sin(\ell \pi)}{2 \sin(\ell \pi / (2d))} = 0, \quad 1 \leq \ell < 2d, \quad \ell \in \mathbb{Z}. \quad (9.5)$$

Here the finite cosine sum follows by summing a geometric progression, and its denominator is nonzero in the indicated range. Expand products of two cosines for the first identity in (9.4). For the second, expand the product of three cosines with frequencies  $n, j, j'$ . Its frequencies are nonzero because  $n > j + j'$ , and have absolute value at most  $4q + 1 < 2d$ . Different Gaussian blocks have zero cross means in both cases.

An entry of either Gram matrix is a sum of independent row terms. The deterministic coefficient in each term has absolute value at most 2/d, and the variance of a product of two standard Gaussian entries is at most 2. Thus every entry has variance at most 8/d, and

$$\mathbb{E}[\|B^T B - I_m\|_F^2 + \|B^T D_p B\|_F^2] \leq \frac{16m^2}{d}.$$

By Markov’s inequality,

$$\mathbb{P}\left(\|B^T B - I_m\|_F^2 + \|B^T D_p B\|_F^2 > \tau_d^2\right) \leq \frac{16m^2/d}{1600m^2/d} = 0.01.$$

Since  $\|C\|_{\text{op}} \leq \|C\|_{\text{F}}$ , outside this event both operator norms are at most  $40m/\sqrt{d} = \tau_d$ . Whenever these bounds hold, for every  $a \in \mathbb{R}^m$ ,

$$|Ba|^2 \geq (1 - \tau_d)|a|^2 \geq \frac{1}{2}|a|^2, \quad |(Ba)^T D_p(Ba)| \leq \tau_d |a|^2.$$

These inequalities imply (9.3) on the entire range of B.

The uniformity in this lemma is essential: the output’s coefficients in the block span can depend arbitrarily on the whole transcript. No independence between these coefficients, the input rotation, and the Gaussian vectors is required.

## 9.3 Separation from the target Gaussian

An ideal target has a detectable bias at the same frequency. Write

$$\varrho = 3 - \sqrt{8} \in (0, 1).$$

The geometric-series formula gives the absolutely convergent identity

<span id="page-50-1"></span>
$$\frac{2}{3 + \cos \theta} = \frac{1}{\sqrt{2}} \left( 1 + 2 \sum_{j>1} (-\varrho)^j \cos(j\theta) \right). \quad (9.6)$$

Indeed, the series in parentheses sums to  $(1 - \varrho^2)/(1 + 2\varrho \cos \theta + \varrho^2)$ , and  $1 + \varrho^2 = 6\varrho$  and  $1 - \varrho^2 = 4\sqrt{2} \varrho$ .

<!-- page 52 -->

<span id="page-51-2"></span>**Lemma 9.4.** Let  $U \sim N(0, \Lambda^{-1})$ , with  $\Lambda$  from (9.2), and suppose  $n = 2q + 1 < d$ . Then

$$\mu_{d,q} := \mathbb{E}[U^T D_p U] = \frac{d}{\sqrt{2}}(-\varrho)^n + R_{d,q}, \quad |R_{d,q}| \leq \frac{\sqrt{2} d \varrho^{2d-n}}{1 - \varrho}, \quad (9.7)$$

$$\text{Var}(U^T D_p U) \leq 2d, \quad \mathbb{E}|U|^2 \leq d, \quad \text{Var}(|U|^2) \leq 2d. \quad (9.8)$$

*Proof.* Independence of the coordinates gives  $\mu_{d,q} = \sum_k p_k / \lambda_k$ . Substitute (9.6). The constant term vanishes by (9.5). For  $1 \leq j < 2d - n$ , use

<span id="page-51-1"></span><span id="page-51-0"></span>
$$\cos(n\theta_k) \cos(j\theta_k) = \frac{1}{2} \cos((n - j)\theta_k) + \frac{1}{2} \cos((n + j)\theta_k).$$

If  $j \neq n$ , both frequencies have nonzero absolute value below  $2d$ , so their sums vanish. If  $j = n$ , the constant term contributes  $d/2$  and the frequency  $2n < 2d$  contributes zero. Thus only  $j = n$  contributes in this range. Each remaining cosine product has absolute sum at most  $d$ , so summing the geometric tail proves (9.7). Finally, a centered normal variable with variance  $v$  satisfies  $\text{Var}(U_k^2) = 2v^2$ . Since  $|p_k| \leq 1$  and  $\lambda_k \geq 1$ , summing these coordinate variances proves (9.8).  $\square$ 

*Proof of Theorem 9.1.* Take  $A = O\Lambda O^T$  with  $O$  Haar and  $\Lambda$  as in (9.2). The reduction at the start of the section identifies an exact value-and-gradient algorithm on  $V_A(x) = x^T Ax/2$  with an algorithm querying  $x \mapsto Ax$ , with the same query cap and output law.

Fix any algorithm using at most  $q$  queries on every execution, where

$$0 \leq q \leq c_0 \log d, \quad c_0 = \frac{1}{16 \log(1/\varrho)}.$$

All dimension restrictions in Lemmas 9.2, 9.3, and 9.4 hold for sufficiently large  $d$ , uniformly over these  $q$ . Let  $\mathbb{P}_{\text{alg}}$  be the joint law of the Haar rotation and the algorithm's output on this input. Define the event on pairs  $(O, x)$ 

<span id="page-51-3"></span>
$$\mathcal{E}_{d,q} = \left\{ (O, x) : |O^T x|^2 \leq 2d, \quad \left| (O^T x)^T D_p (O^T x) \right| > 160(q + 1)^2 \sqrt{d} \right\}. \quad (9.9)$$

This event is measurable. It is also determined by  $(A, x)$ : if  $T_n$  is the polynomial defined by  $T_n(\cos \theta) = \cos(n\theta)$ , then  $OD_p O^T = T_n(2A - 3I)$ . We retain  $O$  in the notation to use eigenframe coordinates throughout the comparison.

Apply Lemma 9.2 to the algorithm's output and then Lemma 9.3 to its auxiliary Gaussian vectors. On the latter lemma's event, the norm condition in (9.9) forces the quadratic form to be at most  $2\tau_d(2d) = 160(q + 1)^2 \sqrt{d}$ . Hence

$$\mathbb{P}_{\text{alg}}(\mathcal{E}_{d,q}) \leq 0.01. \quad (9.10)$$

For the target joint law  $\mathbb{P}_{\text{target}}$ , sample  $O$  from the same prior and then  $X$  from  $N(0, O\Lambda^{-1}O^T)$ . Conditional on  $O$ , the vector  $U = O^T X$  has law  $N(0, \Lambda^{-1})$ . Our choice of  $c_0$  gives

$$\varrho^{2q+1} \geq \varrho d^{-1/8}, \quad \frac{d\varrho^{2q+1}}{(q + 1)^2 \sqrt{d}} \geq \frac{\varrho d^{3/8}}{(1 + c_0 \log d)^2} \rightarrow \infty.$$

The remainder in (9.7) satisfies

$$\frac{|R_{d,q}|}{d\varrho^n / \sqrt{2}} \leq \frac{2\varrho^{2d-2n}}{1 - \varrho} \rightarrow 0$$

<!-- page 53 -->

uniformly, since  $n \leq 1 + 2c_0 \log d$ . Thus it is negligible relative to the leading term. In particular, with  $T_{d,q} = 160(q + 1)^2 \sqrt{d}$ , we have  $|\mu_{d,q}| > T_{d,q}$  for large  $d$ , and

$$\mathbb{P}_{\text{target}}(\mathcal{E}_{d,q}^c) \leq \frac{2}{d} + \frac{2d}{(|\mu_{d,q}| - T_{d,q})^2} = o(1)$$

uniformly, by Lemma 9.4 and Chebyshev’s inequality. Thus the probabilities of  $\mathcal{E}_{d,q}$  under the two joint experiments differ by at least  $0.99 - o(1)$ .

To compare these joint laws with the required guarantee on each fixed input, let  $K_O$  denote the algorithm’s output law on  $A = O \Lambda O^T$  and let  $G_O = N(0, A^{-1})$ . For a measurable joint event  $\mathcal{E}$ , write  $\mathcal{E}_O = \{x : (O, x) \in \mathcal{E}\}$ . Both laws use the same Haar prior, so

$$\begin{aligned} |\mathbb{P}_{\text{alg}}(\mathcal{E}) - \mathbb{P}_{\text{target}}(\mathcal{E})| &= \left| \int [K_O(\mathcal{E}_O) - G_O(\mathcal{E}_O)] d\text{Haar}(O) \right| \\ &\leq \int \|K_O - G_O\|_{\text{TV}} d\text{Haar}(O). \end{aligned}$$

The pointwise sampling guarantee would bound the last integral by 1/10. The event used to disprove that guarantee is a test of the joint laws; the algorithm need not know or compute it. This is impossible for (9.9). Therefore no such algorithm with  $q \leq c_0 \log d$  can meet the required accuracy for all inputs. Decreasing the constant if necessary proves the theorem.  $\square$ 

<span id="page-52-5"></span><span id="page-52-4"></span><span id="page-52-3"></span><span id="page-52-2"></span><span id="page-52-1"></span><span id="page-52-0"></span>

## References

- [1] Radosław Adamczak and Paweł Wolff. Concentration inequalities for non-Lipschitz functions with bounded derivatives of higher order. *Probability Theory and Related Fields*, 162:531–586, 2015. doi: 10.1007/s00440-014-0579-3. URL <https://arxiv.org/abs/1304.1826v1>. Statement numbering cited from arXiv:1304.1826v1.
- [2] Michael S. Albergo, Nicholas M. Boffi, and Eric Vanden-Eijnden. Stochastic interpolants: A unifying framework for flows and diffusions. *Journal of Machine Learning Research*, 26(209): 1–80, 2025. URL <https://jmlr.org/papers/v26/23-1605.html>. Equation numbering cited from arXiv:2303.08797v4.
- [3] Jason M. Altschuler, Sinho Chewi, and Matthew S. Zhang. Shifted composition IV: Toward ballistic acceleration for log-concave sampling. In *Proceedings of the 58th Annual ACM Symposium on Theory of Computing*, pages 1739–1750. Association for Computing Machinery, 2026. doi: 10.1145/3798129.3800881. URL <https://arxiv.org/abs/2506.23062v3>. Full version: arXiv:2506.23062v3.
- [4] Michael Anshelevich. Appell polynomials and their relatives. *International Mathematics Research Notices*, 2004(65):3469–3531, 2004. doi: 10.1155/S107379280413345X. URL <https://arxiv.org/abs/math/0311043v3>. Preprint version: arXiv:math/0311043v3.
- [5] Dominique Bakry, Ivan Gentil, and Michel Ledoux. *Analysis and Geometry of Markov Diffusion Operators*, volume 348 of *Grundlehren der mathematischen Wissenschaften*. Springer, Cham, 2014. doi: 10.1007/978-3-319-00227-9.
- [6] Fan Chen, Sinho Chewi, Jianfeng Lu, and Matthew S. Zhang. Accelerated high-accuracy sampling from a warm start via the proximal bouncy particle sampler, 2026. URL <https://arxiv.org/abs/2609.06905v1>. Version 1, September 7, 2026.

<!-- page 54 -->

[7] Fan Chen, Sinho Chewi, Jianfeng Lu, and Matthew S. Zhang. High-accuracy simulation of Picard HMC, part I: Gaussian cloud correction, 2026. URL https://arxiv.org/abs/2609.38710v1. Version 1, September 30, 2026. [8] Fan Chen, Sinho Chewi, Jianfeng Lu, and Matthew S. Zhang. Sharp Gaussian divergence and Bernstein–Markov inequalities, 2026. URL https://arxiv.org/abs/2609.32851v1. Version 1, September 26, 2026. [9] Fan Chen, Sinho Chewi, Jianfeng Lu, and Matthew S. Zhang. Smoothed Picard Hamiltonian Monte Carlo, 2026. URL https://arxiv.org/abs/2609.06906v1. Version 1, September 7, 2026. [10] Fan Chen, Sinho Chewi, Alexander Rakhlin, and Matthew S. Zhang. Exact simulation of diffusions and improved algorithms for log-concave sampling, 2026. URL https://arxiv.org/ abs/2608.05022v1. Version 1, August 5, 2026. [11] Yongxin Chen, Sinho Chewi, Adil Salim, and Andre Wibisono. Improved analysis for a proximal algorithm for sampling. In Proceedings of the 35th Conference on Learning Theory, volume 178 of Proceedings of Machine Learning Research, pages 2984–3014, 2022. URL https://proceedings.mlr.press/v178/chen22c.html. [12] Xiang Cheng, Niladri S. Chatterji, Peter L. Bartlett, and Michael I. Jordan. Underdamped Langevin MCMC: A non-asymptotic analysis. In Proceedings of the 31st Conference on Learning Theory, volume 75 of Proceedings of Machine Learning Research, pages 300–323, 2018. URL https://proceedings.mlr.press/v75/cheng18a.html. [13] Sinho Chewi, Jaume de Dios Pont, Jerry Li, Chen Lu, and Shyam Narayanan. Query lower bounds for log-concave sampling. Journal of the ACM, 71(4):29:1–29:42, 2024. doi: 10.1145/  
3673651. URL https://arxiv.org/abs/2304.02599v2. First circulated in 2023; theorem numbering cited from arXiv:2304.02599v2. [14] Thomas A. Courtade, Max Fathi, and Ashwin Pananjady. Existence of Stein kernels under a spectral gap, and discrepancy bounds. Annales de l’Institut Henri Poincaré, Probabilités et Statistiques, 55(2):777–790, 2019. doi: 10.1214/18-AIHP898. URL https://arxiv.org/abs/ 1703.07707v2. [15] Arnak S. Dalalyan. Theoretical guarantees for approximate sampling from smooth and logconcave densities. Journal of the Royal Statistical Society: Series B, 79(3):651–676, 2017. doi: 10.1111/rssb.12183. URL https://arxiv.org/abs/1412.7392. [16] Alain Durmus and Eric Moulines. Nonasymptotic convergence analysis for the unadjusted Langevin algorithm. The Annals of Applied Probability, 27(3):1551–1587, 2017. doi: 10.1214/ 16-AAP1238. URL https://arxiv.org/abs/1507.05021. [17] Pravesh K. Kothari and Jacob Steinhardt. Better agnostic clustering via relaxed tensor norms,  
2017. URL https://arxiv.org/abs/1711.07465v1. Version 1, November 20, 2017. [18] Yin Tat Lee, Zhao Song, and Santosh S. Vempala. Algorithmic theory of ODEs and sampling from well-conditioned logconcave densities, 2018. URL https://arxiv.org/abs/1812.06243 v1. Version 1, December 15, 2018.

<!-- page 55 -->

[19] Yin Tat Lee, Ruoqi Shen, and Kevin Tian. Structured logconcave sampling with a restricted Gaussian oracle. In Proceedings of the 34th Conference on Learning Theory, volume 134 of Proceedings of Machine Learning Research, pages 2993–3050, 2021. URL https://arxiv.org/ abs/2010.03106v4. Revised version: arXiv:2010.03106v4. [20] Yi-An Ma, Tianqi Chen, and Emily B. Fox. A complete recipe for stochastic gradient MCMC. In Advances in Neural Information Processing Systems, volume 28, 2015. URL https://proceedi ngs.neurips.cc/paper/2015/hash/9a4400501febb2a95e79248486a5f6d3-Abstract.html. [21] Oren Mangoubi and Aaron Smith. Rapid mixing of Hamiltonian Monte Carlo on strongly log-concave distributions, 2017. URL https://arxiv.org/abs/1708.07114v1. Version 1, August 23, 2017. [22] Ruoqi Shen and Yin Tat Lee. The randomized midpoint method for log-concave sampling. In Advances in Neural Information Processing Systems, volume 32, 2019. URL https://proceedi ngs.neurips.cc/paper/2019/hash/eb86d510361fc23b59f18c1bc9802cc6-Abstract.html. [23] Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma, Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-based generative modeling through stochastic differential equations. In International Conference on Learning Representations, 2021. URL https://arxiv.org/abs/ 2011.13456v2.

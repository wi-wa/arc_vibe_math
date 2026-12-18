<!-- Converted from PROJECTION_MOMENTS_POSITIVE_CAP_DOMINATION_AND_RIESZ_ESTIMATES_ON_THE_SPHERE.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Projection moments, positive cap domination, and Riesz estimates on the sphere

## OpenAI

September 27, 2026

## Abstract

We prove moment estimates for exact random projections of finite measures whose mass is controlled on Euclidean balls, and derive positive domination by countable sums of spherical cap measures. For learners with  $M = o(d^2)$  bits of memory, these estimates give three proofs that uniform-sphere average success at least  $2/3$  at angular accuracy  $0 < \epsilon \leq 1/10$  requires  $\Omega(d \log(1/\epsilon))$  noiseless Gaussian observations. The three proofs keep their different stopping and accuracy costs explicit.

## Contents

1 Introduction 2 1.1 Projection geometry and earlier methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3 1.2 How the three arguments work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3 2 Spherical probabilities and exact observations 4 5 2.1 Coordinates and caps 2.2 The finite-state regression experiment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 2.3 Measurable continuations and shared randomness . . . . . . . . . . . . . . . . . . . . . . . . . 7 2.4 A common full-data endpoint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 3 Integrated moments of orthonormal projections 9 3.1 The projected frame and its determinant . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9 3.2 From local mass to an exact density norm . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 3.3 Radial averaging and dimension-preserving propagation . . . . . . . . . . . . . . . . . . . . . 13 3.4 Backward propagation of continuation success . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 4 Positive domination by cap measures 16 4.1 The spherical experiment and the projection input . . . . . . . . . . . . . . . . . . . . . . . . 16 4.2 One block: from bounded tests to a dominating measure . . . . . . . . . . . . . . . . . . . . . 16 4.3 Propagation, bounded stopping, and the accuracy endpoint . . . . . . . . . . . . . . . . . . . 19 5 Riesz estimates at fixed affine offsets 21 5.1 Ambient potentials and affine distances . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22 5.2 A density at fixed affine offsets 23 5.3 Continuation probabilities and the terminal potential . . . . . . . . . . . . . . . . . . . . . . . 25 5.4 One block and the distance shells . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26 5.5 The logarithmic lower bound . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27

<!-- page 2 -->

<span id="page-1-0"></span>

## 1 Introduction

A linear projection can concentrate a measure even when the original measure has no atoms. The amount of concentration depends on how much mass can lie near the affine subspaces that a projection collapses. This paper studies that dependence for random exact projections and uses it to analyze what a finite memory state can retain from noiseless Gaussian equations.

We consider three questions. The first asks for an integrated moment of a projected density. Let  $\nu$  be a finite positive measure in  $\mathbb{R}^d$  whose mass on every ball of radius  $r$  is at most  $Kr^\beta$ , and let  $P$  be a random matrix with  $k$  orthonormal rows. When  $P_{\#}\nu$  has density  $g_P$ , an integrated estimate controls the average over  $P$  of  $\int g_P^q$ . Such an estimate measures concentration throughout the label space. Theorem 3.3 proves a bound with explicit dependence on the dimension, support radius, and local-mass exponent.

The second question asks for an actual positive dominating measure after a finite routing decision. Let  $\sigma$  be uniform probability on  $S^{d-1}$ , and let  $\mu_B$  be  $\sigma$  conditioned on a spherical cap  $B$ . A routing rule observes a Gaussian matrix  $X$  and the exact label  $Xs$ , and selects an output  $w$  with probability  $K_w(X, Xs)$ . Its average likelihood  $f_w(s) = \mathbb{E}_X K_w(X, Xs)$  weights the parent measure to  $f_w\mu_B$ . We seek a positive sum of normalized cap measures that dominates this measure, with a controlled cost for small child radii. The positive-domination theorem in Section 4 constructs a countable such sum and bounds its cost by a power of a reference routing probability.

The third question concerns evaluation at a specified label. For a measurable function h :

 $S^{d-1} \rightarrow [0, 1]$ , the ambient Riesz functional

$$V(h) = \sup_{z \in \mathbb{R}^d} \int h(s) \|s - z\|^{-d/2} d\sigma(s)$$

is the supremum of the raw Riesz potentials of hσ over ambient centers, and it controls mass near every center. If hσ is restricted to a ball about z, Section 5 estimates a Gaussian projected density at Xz + b for every fixed offset b. It uses one explicitly chosen density version for all offsets. This qualification matters: an integrated density norm is unchanged by modifications on a matrix-dependent graph, so it cannot by itself assign or bound the values on that graph.

All three estimates give a precision bound for finite-state regression. The signal is uniform on  $S^{d-1}$ , and each fresh observation is a standard Gaussian feature together with its exact inner product with the signal. Write  $T$  for the learner’s deterministic sample horizon. In the bit-memory model of Section 2, a learner with  $M(d) = o(d^2)$  retained bits that achieves angular error at most  $\epsilon(d)$ , where  $0 < \epsilon(d) \leq 1/10$ , with average probability at least  $2/3$  requires

$$T(d) \geq c d \log(1/\epsilon(d))$$

for an absolute c > 0 and all sufficiently large d, as stated in Theorem 2.4. The dimension threshold may depend on the memory sequence. Under the same accuracy and success requirements, the integrated projection argument also gives the explicit tradeoff

## $$T \geq \frac{c d \log(1/\epsilon)}{1 + M/d^2}$$

for every nonnegative integer  $M$  and all  $d$  above an absolute threshold (Corollary 2.5). In particular, the same precision bound holds with absolute constants throughout  $M \leq d^2$ . The underlying success-probability bounds (17), (30), and Proposition 5.4 retain explicit dependence on arbitrary  $M$ .

<!-- page 3 -->

<span id="page-2-0"></span>

## 1.1 Projection geometry and earlier methods

The local growth condition belongs to classical potential theory. Mattila’s work on Hausdorff dimension and orthogonal projections uses inverse-distance energy averaging and compares positivedimensional Hausdorff measure with the existence of a measure satisfying a ball-growth bound [8, Lemma 5.1, p. 236, and Theorem 5.4, p. 237]. Mattila describes the potential-theoretic projection method as following Kaufman’s work [8, Introduction, p. 227]. Here the growth measure is supplied by a hypothesis or constructed from a cap test. The quantitative estimates require successive distances to affine spans and moments whose order grows with d.

Affine simplex volumes also have an established role in integral geometry. Drury’s affine-plane change of variables contains a simplex-volume Jacobian [3, Lemma 1, pp. 497–498]. In our frame calculation, the product of successive affine heights is the volume of the associated parallelepiped, and the k projected rows raise its inverse to the kth power. We derive that row-Jacobian and its probability normalization directly. The exact density of a rectangular block of a Haar orthogonal matrix is classical; see Jiang [7, Lemma 2.5]. Our derivation keeps its normalization explicit before the affine-height change of variables. Classical beta descriptions of a uniform direction projected onto a subspace are discussed by Frankl and Maehara [4]; Lemma 2.1 gives the vector density and conditional direction law used here.

The regression application sits within a broader study of learning with limited retained information. Shamir’s finite-message protocols include a bounded-memory online subclass [11, Section 2]. Steinhardt, Valiant, and Wager related memory, communication, and statistical queries [14, Section 1.1]; Raz subsequently proved a qualitative quadratic-memory versus exponential-sample separation for parity learning [9, Theorem 1]. For regression, Steinhardt and Duchi established memory-dependent minimax risk bounds in a sparse noisy model [13, Section 1.1].

Sharan, Sidford, and Valiant developed a nonuniform finite-width branching-program analysis for continuous regression. Their principal theorem concerns independent isotropic Gaussian features with independent uniform additive noise of half-width  $2^{-d/5}$ . With at most  $d^2/4$  bits of memory, success probability at least  $2/3$  for a uniformly distributed unit signal, and Euclidean accuracy  $d^{-r}$  in its stated range  $r \leq O(d/\log d)$ , it gives an  $\Omega(d \log r)$  sample bound [12, Theorem 1]. Their projection argument expands high moments into independent copies and uses successive orthogonalization [12, Section 7, Lemma 12]. That is a close methodological predecessor of our tuple calculations. Their lemma treats one noisy interval under a global  $L^2$  density condition. The estimates here treat exact multirow labels under local ball or Riesz-potential conditions. Dagan, Kur, and Shamir obtained related quadratic-space obstructions for approximate null vectors of Gaussian rows and for empirical residual error in a different equation model [2, Theorems 3 and 10]. These comparisons concern distinct statistical targets and observation laws.

<span id="page-2-1"></span>

## 1.2 How the three arguments work

For the integrated estimate, expand the  $q$ th density moment using  $q$  points of the measure. The collision of their labels is controlled by the projection of the  $q - 1$  differences from the first point. Successive coordinates of an orthonormal frame have ellipsoidal densities; their determinant powers telescope, leaving one nonnegative determinant power and an explicit  $\sqrt{d}$  scale. Gram–Schmidt converts the remaining change of variables into inverse affine heights. A tube about each preceding affine span is covered by balls, so the local mass hypothesis integrates these heights in reverse order. This proves Theorem 3.3.

The first application separates a Gaussian matrix into its positive radial factor and an independent orthonormal frame. The routing rule may use the whole radial factor; averaging that dependence

<!-- page 4 -->

produces weights on frame and projected label. The projected support occupies a k-ball. Its volume cancels the dimensional scale in the density norm and returns the same radius exponent as the incoming local-mass bound. The backward argument therefore preserves the ambient dimension through every block. Section 3 completes this route with local stopping-index counting and the common full-data bound of Section 2.

For positive cap domination, the order is different. Bounded nonnegative tests on a countable cap dictionary imply a local ball bound for a rescaled test measure. The normalized instance of the integrated theorem bounds the test of  $f_w \mu_B$ . To turn all these inequalities into a positive dominating measure, the proof uses a weighted sum of cap densities. Finitely many caps occur at each scale and the weighted cost makes the fine-scale  $L^1$  tail vanish. This gives norm compactness. Strict separation of the closed downward convex set then produces exactly the bounded tests already controlled. The resulting positive sums propagate the unnormalized joint laws of signal and state, with a separate reference probability for each parent cap.

The specified-label argument uses q vectors anchored at z, rather than q − 1 differences anchored at a sampled point. Their images under the Gaussian rows have covariance equal to the anchored Gram matrix. The resulting ball-average estimate is uniform in every fixed offset. Taking a single lower-limit version and applying Fatou’s lemma on each offset graph preserves that estimate for exact densities. Operator-norm bins and radial shells then control the Riesz potential of earlier continuations. This route retains a factor of order 1 + log(1/ϵ) from its shell count and a global terminal clock; its own short-run argument controls both.

The three analytic conclusions and the costs of their regression applications are compared below. Here T is the deterministic sample horizon, and a stopping index is charged only where its value enters the corresponding argument.

| Estimate                | Analytic guarantee                                                   | Regression argument                                                                      |
|-------------------------|----------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Integrated projection   | A density moment integrated over the frame and label space           | Backward local-mass propagation; stopping indices counted within each block              |
| Positive cap domination | An actual dominating sum of cap measures, with weighted radius cost  | Forward propagation of joint signal–state laws; one final sum over stopping indices      |
| Fixed-offset density    | One density version with a moment bound at every fixed affine offset | Backward Riesz-potential propagation; global terminal tags and a logarithmic shell count |

Section 2 supplies the probability normalizations, finite-state model, Borel-kernel reduction, and common full-data endpoint. Section 3 proves the integrated estimates and their backward application; these two sections suffice for the regression consequence and the explicit memory tradeoff. Section 4 uses the normalized projection moment to construct positive dominating measures and propagate them forward. Section 5 first proves its specified-offset estimate, then develops the Riesz recurrence and its parameter argument. The cap dual constraints test averages on spherical caps; they are distinct from integration on affine subspheres.

<span id="page-3-0"></span>

## 2 Spherical probabilities and exact observations

We collect the geometric facts used by all three estimates and then specify the finite-state experiment to which they will be applied. The geometric lemmas keep their normalizations visible: all measures on spheres below are probability measures, whereas densities on Euclidean label spaces are relative to Lebesgue measure unless another reference measure is stated.

<!-- page 5 -->

<span id="page-4-0"></span>

## 2.1 Coordinates and caps

Write  $\sigma_d$  for uniform probability on the unit sphere  $S^{d-1} \subset \mathbb{R}^d$ , and write  $B(z, r)$  for the closed Euclidean ball with center  $z$  and radius  $r$ . When the ambient dimension is fixed we abbreviate  $\sigma_d$  to  $\sigma$ . The norm is Euclidean, and  $\|A\|_{\text{op}}$  denotes the operator norm of a matrix. Constants denoted by  $C$  are positive and absolute and may increase from one occurrence to the next. A subscript records any permitted additional dependence. All logarithms are natural unless a base is displayed.

<span id="page-4-1"></span>**Lemma 2.1** (Coordinates of a uniform direction). *Let  $D \geq 2$  and  $1 \leq k < D$  be integers. If  $U$  is uniform on  $S^{D-1}$  and  $P$  is any  $k$ -by- $D$  matrix satisfying  $PP^T = I_k$ , then  $PU$  has Lebesgue density*

$$c(D, k)(1 - \|u\|^2)^{(D-k-2)/2} \mathbf{1}_{\{\|u\| < 1\}}, \quad c(D, k) = \frac{\Gamma(D/2)}{\pi^{k/2} \Gamma((D-k)/2)}. \quad (1)$$
<span id="page-4-2"></span>The direction of the component of U in ker P is uniform on its unit sphere and is independent of the pair consisting of P U and the length of that complementary component. In particular, its conditional law given P U is uniform.

*Proof.* Rotation invariance reduces the projection to the first  $k$  coordinates. Let  $G \in \mathbb{R}^k$  and  $H \in \mathbb{R}^{D-k}$  be independent standard Gaussian vectors. Then  $(G, H)/\sqrt{\|G\|^2 + \|H\|^2}$  is uniform on the sphere. The random variables  $\|G\|^2/2$  and  $\|H\|^2/2$  are independent unit-scale gamma variables of shapes  $k/2$  and  $(D-k)/2$ . Changing variables from these two positive numbers to their sum and their first fraction shows that the fraction has density

$$\frac{\Gamma(D/2)}{\Gamma(k/2)\Gamma((D-k)/2)} t^{k/2-1} (1-t)^{(D-k)/2-1}, \quad 0 < t < 1.$$

The direction of  $G$  is uniform and independent of these lengths. Polar coordinates in  $\mathbb{R}^k$ , with  $\text{vol}(S^{k-1}) = 2\pi^{k/2}/\Gamma(k/2)$ , now give (1). The surface-area identity itself follows by integrating  $e^{-\|x\|^2}$  in polar coordinates. The direction of  $H$  is uniform and independent of both lengths and of  $G$ , which proves the conditional assertion. The event  $H = 0$  is null.  $\square$ 

The beta distribution in this lemma is a classical description of random orthogonal projections; see Frankl and Maehara [4]. We use the displayed derivation, including its conditional direction law.

Write  $v_k$  for the Lebesgue volume of the unit ball in  $\mathbb{R}^k$ . The following estimate will cancel the dimensional density scale in both projection arguments.

**Lemma 2.2** (Unit-ball volume). *For every integer  $k \geq 1$ ,*

<span id="page-4-3"></span>
$$v_k \leq (2\pi e/k)^{k/2}. \quad (2)$$

*Proof.* On the ball of radius  $\sqrt{k}$ , the function  $e^{-\|z\|^2/2}$  is at least  $e^{-k/2}$ . Comparing its integral there with the full Gaussian integral gives

$$e^{-k/2} k^{k/2} v_k \leq \int_{\mathbb{R}^k} e^{-\|z\|^2/2} dz = (2\pi)^{k/2},$$

which is the claimed bound.

<span id="page-4-4"></span>**Lemma 2.3** (Spherical cap mass). *Put  $n = d - 1$  for  $d \geq 2$ . There is an absolute  $a > 0$  such that, for every  $c \in S^{d-1}$  and  $0 < r \leq 2$ ,*

<!-- page 6 -->

For every ambient center  $z \in \mathbb{R}^d$  and radius  $r > 0$ ,

<span id="page-5-1"></span>
$$\sigma(B(z, r)) \leq \min\{1, (2r)^n\}. \quad (4)$$

An output direction independent of the signal has probability at most  $\epsilon^n$  of angular error at most  $\epsilon$ , averaged over  $\sigma$ .

*Proof.* For  $r \leq 1$ , rotate  $c$  to the north pole. A sphere point in  $B(c, r)$  has last coordinate at least  $1 - r^2/2 \geq 1/2$ . Its surface element as a graph over  $c^\perp$  is at most twice Lebesgue measure, and its projection lies in the  $n$ -ball of radius  $r$ . The full sphere has area at least twice the volume of the unit  $n$ -ball, by projecting both hemispheres. This proves the upper bound for  $r \leq 1$ ; total mass one proves it for  $r > 1$ .

For the lower bound when  $r \leq 1$ , the angular radius  $2 \arcsin(r/2)$  is at least  $r$ . In polar angle the cap mass is the integral of  $\sin^{n-1} \theta$  over this interval divided by its integral over  $[0, \pi]$ . Use  $\sin \theta \geq 2\theta/\pi$  for  $0 \leq \theta \leq r$  and bound the denominator by  $\pi$ . Since  $n \leq 2^{n-1}$ , the result is at least  $(r/\pi)^n$ . For  $1 \leq r \leq 2$ , monotonicity therefore gives the lower bound with  $a = 1/(2\pi)$ .

If an ambient ball meets the sphere, choose  $c$  in the intersection. Its sphere portion is contained in  $B(c, 2r)$ , proving (4); an empty intersection is immediate. Finally, angular error at most  $\epsilon$  implies chordal error at most  $\epsilon$ , because  $2 \sin(\theta/2) \leq \theta$ . Apply the sphere-centered upper bound to each fixed output and then integrate over any independent output randomization.  $\square$ 

<span id="page-5-0"></span>

## 2.2 The finite-state regression experiment

An unknown direction  $s \in S^{d-1}$  is observed through independent standard Gaussian features and their exact labels:

$$X_t \sim N(0, I_d), \quad Y_t = \langle X_t, s \rangle, \quad t = 1, 2, \dots$$

At each sample index the learner retains a state from a set of at most  $2^M$  values, where  $M$  is a nonnegative integer. A transition may use the current state, the entire current pair  $(X_t, Y_t)$ , the sample index, and fresh independent randomness. Computation within the transition is unrestricted. Every piece of information depending on earlier samples that remains available later must be encoded by the finite state. The learner neither chooses a feature nor revisits an earlier one.

The learner stops after at most a prescribed integer  $T \geq 0$  samples. Its stopping decisions obey the same information restriction. For fixed rules, its output is a unit vector whose law depends only on the terminal state and stopping index, with fresh randomness allowed. In particular, the last observed pair influences the output only through the terminal state. The sample index is available without being stored in the state; the proofs below account for the information in the stopping index.

A shared random seed may select the rules before sampling. The pair consisting of this seed and the initial finite state is jointly independent of the signal and the entire sequence of feature rows. The seed and initial state may depend on each other. Fresh transition and output randomness is independent of these variables and of initialization. Nonuniform rules may also depend on  $d, \epsilon$ , and the sample index. This is a bit-memory model with a deterministic finite horizon.

We impose the following measurability convention. The original experiment is jointly measurable in the signal, pre-generated feature rows, shared seed, initial state, and fresh randomness, including the resulting state path, stopping index, and output. For almost every fixed shared seed, the finite vector of transition and stopping probabilities at each fixed state and index is measurable in the completion of  $\gamma_d(dx) dy$ , where  $\gamma_d = N(0, I_d)$ . A rule given instead as a completed-measurable function of the current pair and an independent fresh seed is also allowed; Lemma 2.6 justifies this presentation. Each terminal output law is a probability measure on the Borel sphere.

<!-- page 7 -->

<span id="page-6-1"></span>For the lower bounds, let  $S \sim \sigma$  be independent of the feature rows. We call the probability of  $\operatorname{arccos}\langle \widehat{S}, S \rangle \leq \epsilon$ , including all learner randomness, the *uniform-sphere average success probability*. **Theorem 2.4** (Finite-memory precision bound). *Let  $M(d) = o(d^2)$  be a sequence of nonnegative integers and let  $0 < \epsilon(d) \leq 1/10$ . There is an absolute  $c > 0$  such that, for all sufficiently large  $d$ , every learner in the experiment above whose uniform-sphere average success satisfies*

## $$\mathbb{P}\{\arccos\langle \hat{S}, S \rangle \leq \epsilon(d)\} \geq \frac{2}{3}$$

must use

$$T(d) \geq c d \log \frac{1}{\epsilon(d)}.$$

*The dimension threshold may depend on the memory sequence. In particular, the conclusion holds when the same success probability is required separately for every  $s \in S^{d-1}$ .*

An every-signal guarantee implies the average guarantee by integration against  $\sigma$ . All three proofs use the average guarantee itself. The first proof also yields a uniform dependence on the memory budget.

<span id="page-6-2"></span>**Corollary 2.5** (Finite-dimensional memory dependence). *There are absolute constants  $c > 0$  and  $d_0$  such that, for every integer  $d \geq d_0$ , every nonnegative integer  $M$ , and every  $0 < \epsilon \leq 1/10$ , a learner in the experiment above with uniform-sphere average success at least  $2/3$  and deterministic finite horizon  $T$  satisfies*

$$T \geq \frac{c d \log(1/\epsilon)}{1 + M/d^2}.$$

The proof appears at the end of Section 3. In particular, the same precision bound holds with absolute constants throughout  $M \leq d^2$  once  $d$  exceeds an absolute threshold.

<span id="page-6-0"></span>

## 2.3 Measurable continuations and shared randomness

The block arguments will start fresh executions from specified states, including states the learner never reaches. The next lemma supplies Borel rules for all such continuations while preserving the actual uniform-prior experiment. Its proof uses the marginal law of each observation pair, so it does not require a density conditional on a selected state.

<span id="page-6-3"></span>**Lemma 2.6** (Borel versions and counterfactual continuations). *Fix  $d \geq 2$ , finite  $T$ , and finite state sets. Suppose each transition and stopping probability, for each fixed state and index, is measurable in the completion of the Borel sigma field of  $\mathbb{R}^d \times \mathbb{R}$  under  $\lambda(dx, dy) = \gamma_d(dx) dy$ , where  $\gamma_d$  is standard Gaussian probability on  $\mathbb{R}^d$ . The terminal output law depends only on the terminal state and index. There are everywhere Borel probability kernels with the same state sets and output laws that induce the same uniform-prior joint law of signal, state path, stopping index, and output. For the Borel learner, starting from any state and index and supplying fresh future features defines a measurable continuation success function, whether or not that state is reachable in the original execution. The same conclusion holds when a rule is given before seed integration by a finite probability vector measurable in the completion of  $\lambda \otimes \kappa$ , where  $\kappa$  is the law of an independent fresh seed.*

Proof. First suppose the rule includes a fresh seed of law κ. Each completed-product measurable coordinate has a product-measurable version: approximate it by simple functions and replace the countably many level sets by product-measurable sets modulo null sets. Replace the resulting finite vector by a fixed point mass wherever it fails to be a probability vector. This repair occurs on

<!-- page 8 -->

a product-measurable null set. Integrating against  $\kappa$  now gives a Borel probability vector in the current pair, and Fubini shows agreement with the original integrated rule for  $\lambda$ -almost every pair. It therefore suffices to consider the coordinate probabilities in the first statement.

For each fixed state and index, combine the possible transitions and stops into a finite set of destinations, tagged as continuing or stopping. Choose Borel versions of their coordinate probabilities by the same simple-function construction. On the Borel null set where the versions fail to be nonnegative or to sum to one, replace the vector by a fixed point mass. Finitely many states and indices are involved, so all changes lie in one Borel  $\lambda$ -null set  $Z$ .

For every nonzero feature  $x$ , Lemma 2.1 gives a Lebesgue density for  $\langle x, S \rangle$ . Since a Gaussian feature is nonzero almost surely, every pre-generated pair  $(X_t, \langle X_t, S \rangle)$  has law absolutely continuous with respect to  $\lambda$ . Thus each pair avoids  $Z$  almost surely. Even if the current state depends on previous observations, the probability of being in a particular state and seeing a pair in  $Z$  is bounded by the marginal probability of seeing that pair in  $Z$ , which is zero.

Almost surely none of the finitely many pre-generated pairs lies in  $Z$ . Couple the original and modified finite destination kernels by the same fresh uniform random numbers. Induction gives identical state paths and stopping decisions; couple their unchanged terminal output laws identically as well. This proves equality of the specified joint laws. Finally, finite composition and integration of the Borel kernels against independent future features and coins defines a measurable continuation from every specified state and index, including unreachable states.  $\square$ 

**Convention for the three applications.** We first condition on a shared seed for which the model assumptions hold. The joint independence of seed and initial state from signal and feature rows ensures that the conditional initial-state law still contains no signal or sample information. We then use the Borel learner supplied by Lemma 2.6. The lemma need only preserve the uniform-prior law; preservation at every fixed signal is unnecessary. All bounds below are uniform in the fixed rules and are averaged over the shared seed at the end. The original conditional success probabilities are measurable in that seed because the original experiment is jointly measurable. Neither the replacement kernels nor any subsequent proof decompositions need to be selected jointly across seeds.

<span id="page-7-0"></span>

## 2.4 A common full-data endpoint

The three moment arguments produce bounds involving  $T + d$ . The next elementary obstruction supplies the linear lower bound on  $T$  needed to remove that additive  $d$ , without using any memory restriction.

<span id="page-7-1"></span>**Lemma 2.7** (Antipodal full-data bound). *In the experiment above, if  $\epsilon \leq 1/10$  and  $T \leq d/8$ , even an estimator given all  $T$  features and labels has uniform-prior success probability at most 5/8.*

*Proof.* Let  $F$  be the row span of the pre-generated feature matrix and put  $u = P_F S$ . Its dimension is  $T$  almost surely, with the evident interpretation for  $T = 0$ . The labels determine  $u$ . For  $T = 0$ , the residual is the original uniform signal. For  $T > 0$ , Lemma 2.1, applied after fixing the feature matrix, shows that conditional on all the data the residual is  $\sqrt{1 - \|u\|^2} \omega$ , with  $\omega$  uniform on the unit sphere of  $F^\perp$ . Before conditioning on the labels, isotropy gives  $\mathbb{E} \|u\|^2 = T/d$ . Consequently  $\mathbb{P}\{\|u\|^2 \geq 1/2\} \leq 2T/d$ .

When  $\|u\|^2 < 1/2$ , opposite residual directions give two signals at distance  $2\sqrt{1 - \|u\|^2} > \sqrt{2} > 2\epsilon$ . They have the same conditional law, and at most one can be within chordal distance  $\epsilon$  of a fixed

<!-- page 9 -->

output. Angular success implies this chordal condition, so conditional success is at most  $1/2$ , also after averaging independent estimator randomness. Total success is at most

$$\frac{1}{2} + \frac{1}{2} \mathbb{P}\{\|u\|^2 \geq 1/2\} \leq \frac{1}{2} + \frac{T}{d} \leq \frac{5}{8}.$$

Giving the estimator all pre-generated data also covers a learner that stops at a prefix, with its independent shared and fresh randomness.  $\square$ 

<span id="page-8-0"></span>

### 3 Integrated moments of orthonormal projections

This section answers the first question: how does a bound on the mass of every Euclidean ball control the density after a random orthonormal projection, when the label is integrated over its whole space? The proof has two geometric parts. A frame calculation expresses the cost of projecting several points through their affine Gram determinant. A covering argument then integrates that determinant using the ball-mass bound. We retain the dimensional factor in the density norm because it cancels against the projected support volume in the regression application.

For integers  $1 \leq k < d$ , let  $\mathcal{V}_{d,k}$  be the space of  $k$ -by- $d$  matrices  $P$  satisfying  $PP^\top = I_k$ . Write  $\vartheta_{d,k}$  for the law of the first  $k$  rows of a uniform orthogonal matrix. One direct construction fixes the probability normalization. For a square standard Gaussian matrix  $G$ , which is invertible almost surely, put  $O = G(G^\top G)^{-1/2}$ . Then  $O$  is orthogonal. For fixed orthogonal  $U, V$ , the same formula applied to  $UGV$  gives  $UOV$ ; the Gaussian law is unchanged by both multiplications. Thus the law of  $O$  is a probability invariant on both sides, the Haar probability used here. Its columns can equivalently be sampled successively uniformly in the orthogonal complements of the preceding columns. To verify the equivalence, average either invariant frame law under an independent  $O$ ; transitivity makes the averaged law independent of the initial frame. As in Section 2,  $v_k$  is the unit-ball volume.

<span id="page-8-1"></span>

#### 3.1 The projected frame and its determinant

We first record the classical truncated Haar density, together with the affine-height form used below. Jiang [7, Lemma 2.5] records this formula and refers to earlier formulations by Diaconis, Eaton, and Lauritzen and by Eaton. We include its derivation to retain the dimensional normalization.

<span id="page-8-4"></span>**Lemma 3.1** (Projected frame density). *Let  $k, m \geq 1$  and  $k + m + 1 \leq d$ . Fix a  $d$ -by- $m$  matrix  $E$  with orthonormal columns, and draw  $P \sim \vartheta_{d,k}$ . The  $k$ -by- $m$  matrix  $PE$  has Lebesgue density*

<span id="page-8-2"></span>
$$\left( \prod_{j=0}^{m-1} \frac{\Gamma((d-j)/2)}{\pi^{k/2} \Gamma((d-j-k)/2)} \right) \det(I_k - ZZ^\top)^{(d-k-m-1)/2} \mathbf{1}_{\{I_k - ZZ^\top > 0\}}. \quad (5)$$

Here  $> 0$  means positive definite. In particular, this density is bounded by  $(C\sqrt{d})^{km}$ .

If  $x_1, \dots, x_{m+1} \in \mathbb{R}^d$  are affinely independent and

$$\delta_i = \text{dist}(x_i, \text{aff}(x_1, \dots, x_{i-1})), \quad 2 \leq i \leq m+1,$$

then the joint Lebesgue density of the columns  $P(x_i - x_1)$ ,  $2 \leq i \leq m+1$ , is bounded by

<span id="page-8-3"></span>
$$(C\sqrt{d})^{km} \prod_{i=2}^{m+1} \delta_i^{-k}. \quad (6)$$

<!-- page 10 -->

Proof. Right rotational invariance allows us to replace the fixed columns of E by an independent uniform orthonormal frame. Conditional on P, its projection has the same law as the first k coordinates of that frame. Sample the full columns successively and let Zj be the matrix of the first k coordinates of its first j columns. Set

$$S_j = I_k - Z_j Z_j^\top, \quad S_0 = I_k.$$

Given the preceding full columns, the next column is uniform on the unit sphere in their  $d - j$ -dimensional orthogonal complement. The coordinate map from that complement to the first  $k$  coordinates has row Gram matrix  $S_j$ . When  $S_j > 0$ , multiplication by  $S_j^{-1/2}$  makes its rows orthonormal. Lemma 2.1 and a linear change of variables therefore give the next projected column  $z$  conditional density

$$c(d - j, k) (\det S_j)^{-1/2} (1 - z^\top S_j^{-1} z)^{(d - j - k - 2)/2}$$

on  $z^T S_j^{-1} z < 1$ . This expression depends only on  $Z_j$ , so it is also the conditional density given those projected columns. The strict inequality implies  $S_{j+1} = S_j - z z^T > 0$  almost surely. The determinant identity

$$\det S_{j+1} = \det S_j (1 - z^T S_j^{-1} z)$$

shows that multiplication of the  $m$  conditional densities cancels every intermediate determinant. The remaining factor is  $\det S_m^{(d-k-m-1)/2}$ , proving (5). Its exponent is nonnegative and  $0 < \det S_m \leq 1$ .

The normalizing constants have the stated scale. For a unit-scale gamma variable G of shape a = (d − j − k)/2 > 0, Cauchy–Schwarz and the gamma recurrence give

$$\frac{\Gamma((d-j)/2)}{\Gamma((d-j-k)/2)} = \mathbb{E}G^{k/2} \leq (\mathbb{E}G^k)^{1/2} = \left( \prod_{i=0}^{k-1} (a+i) \right)^{1/2} \leq d^{k/2}.$$

Together with the factor  $\pi^{-k/2}$ , this bounds each  $c(d - j, k)$  by  $(C\sqrt{d})^k$ .

For the last assertion, Gram–Schmidt writes  $[x_2 - x_1, \dots, x_{m+1} - x_1] = ER$ , where  $E$  has orthonormal columns and  $R$  is triangular with  $|\det R| = \prod_{i=2}^{m+1} \delta_i$ . Right multiplication by  $R$  on  $k$ -by- $m$  matrices has Jacobian  $|\det R|^k$ , one factor for each row. Applying this change of variables to the preceding density proves (6).  $\square$ 

The product of the affine heights in (6) is m! times the m-dimensional volume of the simplex spanned by the points. Related simplex-volume factors occur in Drury’s affine-plane Jacobian [3, Lemma 1, pp. 497–498]. Here the exponent and normalization come from the displayed k-row change of variables.

<span id="page-9-0"></span>

## 3.2 From local mass to an exact density norm

The local growth hypothesis below is of Frostman type, and inverse-distance averaging is a classical projection method; compare Mattila [8, Lemma 5.1, p. 236, and Theorem 5.4, p. 237]. We prove the quantitative affine-tube and growing-order moment bounds needed here.

<span id="page-9-2"></span>**Lemma 3.2** (Affine inverse distances). *Let  $0 < \beta \leq d$ ,  $K \geq 0$ , and  $R > 0$ . Let  $\nu$  be a finite positive Borel measure supported in  $B(z, R) \subset \mathbb{R}^d$  such that*

<span id="page-9-1"></span>
$$\nu(B(b, t)) \leq K t^\beta \quad (b \in \mathbb{R}^d, t > 0). \quad (7)$$

<!-- page 11 -->

If  $F$  is an affine  $j$ -plane,  $k \geq 1$  is an integer, and  $\beta - j - k \geq 1$ , then  $\nu(F) = 0$  and

$$\int \operatorname{dist}(x, F)^{-k} d\nu(x) \leq C^d K R^{\beta-k},$$

(8)

provided  $j, k \leq d$ .

*Proof.* For  $0 < t \leq R$ , the projection of  $B(z, R)$  onto  $F$  is contained in a  $j$ -ball of radius  $R$ . A maximal  $t$ -separated subset is a  $t$ -net with at most  $(3R/t)^j$  points, by packing disjoint  $j$ -balls of radius  $t/2$ . For  $j = 0$ , one point suffices. The corresponding ambient balls of radius  $2t$  cover the points of  $B(z, R)$  within distance  $t$  of  $F$ . Thus

<span id="page-10-1"></span>
$$\nu\{\text{dist}(x, F) \leq t\} \leq 3^j 2^\beta K R^j t^{\beta-j}. \quad (9)$$

Because  $\beta - j > 0$ , continuity from above as  $t \downarrow 0$  gives  $\nu(F) = 0$ . Distances greater than  $R$  contribute at most  $R^{-k} \nu(B(z, R)) \leq KR^{\beta-k}$ . On the shell  $2^{-h-1}R < \text{dist}(x, F) \leq 2^{-h}R$ , (9) gives a contribution at most

$$3^j 2^{\beta+k} K R^{\beta-k} 2^{-h(\beta-j-k)}.$$

The sum over  $h \geq 0$  is at most twice its first term. Since  $\beta, j, k \leq d$ , the resulting factor is bounded by  $C^d$ .  $\square$ 

<span id="page-10-0"></span>**Theorem 3.3** (Integrated orthonormal-projection moment). *Let  $d, k, q$  be integers and  $\beta$  a real number with  $k \geq 1, q \geq 2$ , and*

<span id="page-10-2"></span>
$$k + q \leq d, \quad 0 < \beta \leq d, \quad \beta - k - (q - 2) \geq 1. \quad (10)$$

*Let  $\nu$  be a finite positive Borel measure supported in  $B(z, R)$ ,  $R > 0$ , satisfying (7) for some  $K \geq 0$ . Assume that  $P_{\#}\nu$  is absolutely continuous with respect to Lebesgue measure for  $\vartheta_{d,k}$ -almost every  $P$ . There is a jointly measurable version  $g(P, u)$  of its density such that*

<span id="page-10-3"></span>
$$\left( \int_{\mathcal{V}_{d,k}} \int_{\mathbb{R}^k} g(P, u)^q du d\vartheta_{d,k}(P) \right)^{1/q} \leq C^d (C\sqrt{d})^{k(1-1/q)} K R^{\beta-k(1-1/q)}. \quad (11)$$

For every  $P$ , this version vanishes when  $\|u - Pz\| > R$ .

*Proof.* When  $K = 0$ , the measure is zero and the assertion is immediate. For  $K > 0$ , let  $v_k$  be the unit-ball volume and define

$$g_{\delta}(P, u) = \frac{\nu\{x : \|Px - u\| \leq \delta\}}{\nu \delta^k}.$$

These are jointly measurable nonnegative functions. Expanding their  $q$ th powers and using Tonelli's theorem expresses the integrated moment through  $q$  points  $x_1, \dots, x_q$  drawn from  $\nu$ . The intersection of the  $q$  label balls of radius  $\delta$  has volume at most  $v_k \delta^k$ ; it is empty unless  $\|P(x_i - x_1)\| \leq 2\delta$  for  $i \geq 2$ .

Put  $\delta_i = \text{dist}(x_i, \text{aff}(x_1, \dots, x_{i-1}))$ . Lemma 3.2 shows that every affine plane encountered here has zero  $\nu$ -mass: its dimension is at most  $q - 2$ , so the last condition in (10) applies. Consequently the tuple is affinely independent for  $\nu^{\otimes q}$ -almost every choice. For such a tuple, Lemma 3.1 applies with  $m = q - 1$ ; the condition  $k + q \leq d$  is exactly its determinant condition. The probability of all  $q - 1$  inequalities is bounded by

$$(C\sqrt{d})^{k(q-1)} \prod_{i=2}^q \delta_i^{-k} [v_k(2\delta)^k]^{q-1}.$$

<!-- page 12 -->

The label-ball volumes cancel those in the definition of  $g_\delta$ . Absorbing  $2^{k(q-1)}$  in  $C$ , we obtain

<span id="page-11-0"></span>
$$\iint g_\delta^q du d\vartheta_{d,k} \leq (C\sqrt{d})^{k(q-1)} \int \prod_{i=2}^q \delta_i^{-k} d\nu^{\otimes q}. \quad (12)$$

The degenerate tuples form a null set and can be assigned an infinite upper bound in this nonnegative integral.

Integrate first in  $x_q$ , then in  $x_{q-1}, \dots, x_2$ . At each step Lemma 3.2 bounds the current factor by  $C^d K R^{\beta-k}$ . The remaining first-point mass is at most  $K R^\beta$ . Hence the last integral in (12) is at most

$$C^{d(q-1)} K^q R^{q\beta-k(q-1)}.$$

This proves the  $q$ th power of (11) uniformly in  $\delta$ .

Define  $g(P, u) = \liminf_{j \rightarrow \infty} g_{1/j}(P, u)$ . The assumed absolute continuity and Lebesgue differentiation [15, Theorem 1.6.19, pp. 146–147] imply that, for almost every  $P$ , this is a density of  $P_\# \nu$  for almost every  $u$ . Fatou’s lemma on the product space [15, Corollary 1.4.47, p. 110] gives (11). If  $\|u - Pz\| > R$ , sufficiently small label balls miss  $P(B(z, R))$ , since  $P$  is a contraction; the displayed version is then zero. This limiting calculation concerns the exact projected measure. It introduces no noise into an observation.  $\square$ 

We now spell out the two parameter choices that will be used. Their normalizations differ, even though their frame calculation is shared.

<span id="page-11-1"></span>**Corollary 3.4** (All-radii projection of spherical local mass). *For sufficiently large  $d$ , put*

$$n = d - 1, \quad k = q = \lfloor d/4 \rfloor, \quad \beta = n - q.$$

Let  $0 \leq f \leq 1$  be Borel on  $S^{d-1}$ , and suppose for  $K \geq 0$  that

$$\int_{B(b,t)} f d\sigma \leq K t^\beta \quad (b \in \mathbb{R}^d, t > 0).$$

For  $z \in \mathbb{R}^d$ ,  $R > 0$ , and  $E = B(z, R)$ , the projection of  $\mathbf{1}_E f\sigma$  by  $P \sim \vartheta_{d,k}$  has a jointly measurable Lebesgue density  $g(P, u)$  satisfying

<span id="page-11-2"></span>
$$\|g\|_{L^q(\vartheta_{d,k} du)} \leq C^d (C\sqrt{d})^{k(1-1/q)} K R^{\beta-k(1-1/q)}. \quad (13)$$

*Proof.* Restriction preserves the stated all-ball bound. For every  $P$ , the projection of  $\sigma$  is absolutely continuous by Lemma 2.1, so the same holds for the restricted weighted measure. The exact margins are

$$k + q = 2\lfloor d/4 \rfloor \leq d, \quad \beta - k - (q - 2) = d + 1 - 3\lfloor d/4 \rfloor \geq d/4 + 1.$$

Thus Theorem 3.3 applies. This also records the nonnegative frame-determinant exponent  $(d - k - q)/2 = (d - 2\lfloor d/4 \rfloor)/2$ .  $\square$ 

<span id="page-11-3"></span>**Theorem 3.5** (Normalized moment for unit-ball measures). *For sufficiently large  $d$ , put*

$$k = p = \lfloor d/16 \rfloor, \quad \lambda = (d - 1)/2.$$

Let  $X$  be a  $k$ -by- $d$  standard Gaussian matrix and define

$$H = (XX^\top)^{1/2}, \quad P = H^{-1}X$$

<!-- page 13 -->

on its probability-one full-row-rank event, and set  $P$  to a fixed frame on the null complement. Let  $m_k$  be uniform probability on the unit ball of  $\mathbb{R}^k$ . Suppose  $\nu$  is a finite positive Borel measure fixed independently of  $X$ , of mass at most one, supported in the unit ball of  $\mathbb{R}^d$ , such that for a fixed  $D > 0$ ,

$$\nu(B(b, t)) \leq D^d t^\lambda \quad (b \in \mathbb{R}^d, t > 0).$$

Assume  $P_\# \nu$  is absolutely continuous for almost every  $X$ . There is a jointly measurable nonnegative  $g_X(z)$  such that, for almost every  $X$ ,  $P_\# \nu(dz) = g_X(z) dz/v_k$ . This version vanishes when  $\|z\| > 1$  and satisfies

<span id="page-12-1"></span>
$$\mathbb{E}_X \int g_X(z)^p dm_k(z) \leq \exp(C_D dp). \quad (14)$$

*Proof.* Right rotational invariance of  $X$  makes  $P$  have law  $\vartheta_{d,k}$ ; the independence assertion about  $P, H$  used later is proved below. The exact determinant and inverse-distance margins are

$$k + p = 2\lfloor d/16 \rfloor \leq d, \quad \lambda - k - (p - 2) = \frac{d-1}{2} - 2\lfloor d/16 \rfloor + 2 \geq \frac{3d}{8} + \frac{3}{2}.$$

Apply Theorem 3.3 with  $q = p$ ,  $\beta = \lambda$ ,  $K = D^d$ , and  $R = 1$ . If  $\ell(P, z)$  is its Lebesgue density, then  $g_X(z) = v_k \ell(P, z)$  is the required normalized density. Moreover

$$\left( \mathbb{E}_X \int g_X^p dm_k \right)^{1/p} = v_k^{1-1/p} \|\ell\|_{L^p(\vartheta_{d,k} dz)}.$$

Use the unit-ball volume estimate (2). Since  $k \geq d/32$  for sufficiently large  $d$ ,

$$v_k^{1-1/p} (C\sqrt{d})^{k(1-1/p)} \leq C^d.$$

Theorem 3.3 now bounds the normalized  $L^p$  norm by  $\exp(C_D d)$ , proving (14). The density version and its support are inherited from that theorem. The mass-at-most-one and absolute-continuity hypotheses have been retained explicitly.  $\square$ 

<span id="page-12-0"></span>

### 3.3 Radial averaging and dimension-preserving propagation

We next apply the all-radii estimate to the actual Gaussian data. A learner may use both the row directions and their lengths and correlations. The following factorization retains all of that radial information before averaging it into the routing weights.

<span id="page-12-2"></span>**Lemma 3.6** (Gaussian radial factor and frame). *Let  $X$  be a  $k$ -by- $d$  standard Gaussian matrix with  $k < d$ . Almost surely,*

$$X = HP, \quad H = (XX^\top)^{1/2}, \quad P = H^{-1}X.$$

*The frame  $P$  has law  $\vartheta_{d,k}$  and is independent of  $H$ .*

*Proof.* Full row rank holds almost surely because the rank-deficient matrices are the zero set of nonzero minors and the Gaussian law has a density. Right multiplication of  $X$  by a fixed orthogonal matrix leaves its law unchanged, fixes  $H$ , and right-rotates  $P$ . Let  $O$  be an independent uniform orthogonal matrix. For bounded measurable  $\phi, \psi$ , invariance and averaging give

$$\mathbb{E}[\phi(H)\psi(P)] = \mathbb{E} \left[ \phi(H) \int \psi(PO) d\mu(O) \right],$$

<span id="page-12-3"></span>where  $\mu$  is uniform orthogonal probability. The inner integral is independent of  $P$ : the right action on  $\mathcal{V}_{d,k}$  is transitive, and  $\mu$  is invariant. Its value is  $\int \psi d\vartheta_{d,k}$ . This factorizes the expectation for all bounded measurable tests, which proves the stated law and independence.  $\square$ 

<!-- page 14 -->

**Proposition 3.7** (One-block all-radii propagation). *For sufficiently large  $d$ , use  $k = q = \lfloor d/4 \rfloor$  and  $\beta = d - 1 - q$ . Let  $f_1, \dots, f_N : S^{d-1} \rightarrow [0, 1]$  be Borel functions satisfying*

$$\int_{B(b,t)} f_w d\sigma \leq K t^\beta \quad (b \in \mathbb{R}^d, t > 0, 1 \leq w \leq N).$$

*Let  $Q_w(X, y)$  be nonnegative Borel functions on  $\mathbb{R}^{k \times d} \times \mathbb{R}^k$  with  $\sum_w Q_w \leq 1$ , and define*

$$f_{\text{in}}(s) = \mathbb{E}_X \sum_{w=1}^N Q_w(X, Xs) f_w(s).$$

*Then*

<span id="page-13-3"></span>
$$\int_{B(z,R)} f_{\text{in}} d\sigma \leq C^d N^{1/q} K R^\beta \quad (z \in \mathbb{R}^d, R > 0). \quad (15)$$

*Proof.* Write  $X = HP$  as in Lemma 3.6 and average the full radial dependence of the routing rule:

$$\tau_w(P, u) = \mathbb{E}_H Q_w(HP, Hu).$$

These are measurable nonnegative weights with  $\sum_w \tau_w \leq 1$ . Independence gives the exact identity

<span id="page-13-2"></span>
$$f_{\text{in}}(s) = \int \sum_w \tau_w(P, Ps) f_w(s) d\vartheta_{d,k}(P). \quad (16)$$

Fix  $E = B(z, R)$ , and let  $g_w(P, u)$  be the exact density in Corollary 3.4 for  $\mathbf{1}_E f_w \sigma$ . After integrating (16) over  $E$ , pushforward integration yields  $\int \int \sum_w \tau_w g_w du d\vartheta_{d,k}$ . Each  $g_w$  is supported in  $\|u - Pz\| \leq R$ . On this domain the measure with density  $\tau_w$ , relative to frame probability, label Lebesgue measure, and counting measure in  $w$ , has total mass at most  $v_k R^k$ . Hölder's inequality therefore gives

$$\int_E f_{\text{in}} d\sigma \leq (v_k R^k)^{1-1/q} \left( \sum_w \int \int \tau_w g_w^q du d\vartheta_{d,k} \right)^{1/q} \leq (v_k R^k)^{1-1/q} N^{1/q} \max_w \|g_w\|_{L^q}.$$

Substitute (13). The radius powers add exactly to  $\beta$ . Also  $k \geq d/8$ , so (2) gives

$$v_k^{1-1/q} (C\sqrt{d})^{k(1-1/q)} \leq C_0^d.$$

This proves (15). The original  $Q_w$  could use all entries of  $H$ ; only after that dependence was retained did we average it into  $\tau_w$ .  $\square$ 

<span id="page-13-0"></span>

### 3.4 Backward propagation of continuation success

We now apply Proposition 3.7 to the success probability of a fresh continuation from each state. Its local-mass exponent survives every block, and the resulting finite-dimensional estimate retains the full dependence on  $M$ .

<span id="page-13-4"></span>**Proposition 3.8** (Success bound from orthonormal projections). *There are absolute constants  $C \geq 1$  and  $d_0$  such that the following holds for every integer  $d \geq d_0$ , every nonnegative integer  $M$ , every  $0 < \epsilon \leq 1/10$ , and every learner of deterministic finite horizon  $T$  in Section 2. Put*

$$k = q = \lfloor d/4 \rfloor, \quad b = \lceil T/k \rceil, \quad N_* = (k + 2)2^M.$$

*Then*

<span id="page-13-1"></span>
$$\mathbb{P}\{\text{success}\} \leq C^d \epsilon^q [C^d N_*^{1/q}]^b. \quad (17)$$

*The constant and dimension threshold are independent of  $M, \epsilon, T$  and the learner's rules.*

<!-- page 15 -->

*Proof.* Use the fixed-seed and Borel-kernel convention of Section 2, and set  $n = d - 1$  and  $\beta = n - q$ . For each terminal state and stopping index, let  $h(s)$  be the success probability of its signal-independent output law. The cap estimates of Lemma 2.3 give

$$\int_{B(z,R)} h d\sigma \leq C^d \min\{R^n, \epsilon^n\} \leq C^d \epsilon^q R^\beta \quad (z \in \mathbb{R}^d, R > 0).$$

The last inequality follows from  $R \leq \epsilon$  or  $R \geq \epsilon$ , respectively. Thus the all-radii coefficient for every terminal function is at most  $K_0 = C^d \epsilon^q$ .

Divide the horizon into  $b$  blocks of  $k$  rows, padding the last block with independent rows ignored by its rules. Starting at a specified state and boundary index, define its continuation by a fresh future execution. This definition does not condition on that state being reached. The continuation functions are Borel and take values in  $[0, 1]$  by Lemma 2.6.

Within a block, a destination is either a continuing state at the next boundary or a terminal state tagged by its local stopping index. The possible local stopping indices are  $0, 1, \dots, k$ , including an immediate stop. There are at most  $(k + 1)2^M$  terminal destinations and  $2^M$  continuing destinations, hence at most  $N_*$  in total. The global stopping index is determined by the fixed block start and this local index, so the terminal output retains its full allowed dependence on time.

Finite composition of the transition kernels produces Borel routing probabilities  $Q_w(X, y)$  for these destinations, with  $\sum_w Q_w \leq 1$ . Their continuation functions  $f_w$  use only future independent rows and coins; terminal destinations use the functions  $h$  above. The incoming continuation therefore has precisely the form

$$f_{\text{in}}(s) = \mathbb{E}_X \sum_w Q_w(X, Xs) f_w(s)$$

from Proposition 3.7. The Gaussian block is fresh: conditional on the fixed shared seed, its rows are jointly independent of the signal and entering state, which depends only on initialization, past pairs, and past coins.

Backward induction through the blocks multiplies the all-radii coefficient by at most  $C^d N_*^{1/q}$  per block. This factor is at least one, so the coefficient also bounds any earlier terminal option. Integrate the initial continuation over  $B(0, 1)$  and average over the conditional initial-state law, which is independent of the signal and rows. Conditional success is at most the right side of (17). The bound is uniform in the fixed rules, so the shared-seed convention gives the same bound for the original learner. When  $T = 0$ , the terminal bound supplies the conclusion directly.  $\square$ 

*Proof of Corollary 2.5 and first proof of Theorem 2.4.* Put  $L = \log(1/\epsilon)$ . Choose an absolute dimension threshold so that Proposition 3.8 applies and  $k = q \geq d/8$ . If success is at least  $2/3$ , (17) implies

$$qL \leq (b + 1)d \log C + \frac{b}{q} (M \log 2 + \log(k + 2)) + \log(3/2).$$

Since  $b \leq 8T/d + 1$  and  $\log(k + 2)/q$  is bounded by an absolute constant, this gives an absolute  $C_1$  such that

<span id="page-14-0"></span>
$$dL \leq C_1(T + d) \left( 1 + \frac{M}{d^2} \right). \quad (18)$$

No bound on  $M$  was used. Lemma 2.7 forces  $T > d/8$ , and hence  $T + d < 9T$ . Substitution into (18) proves Corollary 2.5 with an absolute constant.

Finally, if  $M(d) = o(d^2)$ , then  $1 + M(d)/d^2 \leq 2$  for all sufficiently large  $d$ . The corollary proves Theorem 2.4, with an absolute lower-bound constant and a dimension threshold that may depend on the memory sequence. This proof is uniform over the accuracy sequence and uses only within-block stopping indices.  $\square$ 

<!-- page 16 -->

<span id="page-15-0"></span>

## 4 Positive domination by cap measures

This section proves the sample bound by propagating the joint law of the signal and each memory state forward through the stream. We bound each such law by a positive sum of uniform measures on spherical caps. A term is charged for its mass and for a power of the reciprocal of its radius. The main step shows that a block of observations increases the total charge by a controlled factor. The passage from bounds on test functions to an actual dominating measure requires compactness in the norm of  $L^1$ .

We prove Theorem 2.4 by a forward argument in the finite-state experiment of Section 2. Use that section’s fixed-seed convention and Borel kernels from Lemma 2.6. All bounds below are uniform in the fixed rules; their scalar probability conclusions are averaged over the shared seed at the end.

<span id="page-15-1"></span>

## 4.1 The spherical experiment and the projection input

Write  $\sigma$  for uniform probability on  $S^{d-1}$ , and set

<span id="page-15-3"></span>
$$n = d - 1, \quad k = p = \lfloor d/16 \rfloor, \quad \alpha = \lambda = \frac{n}{2}, \quad \theta = 1 - \frac{1}{p}. \quad (19)$$
We take  $d$  sufficiently large that  $p \geq 2$  and  $k, p \geq d/32$ . For  $c \in S^{d-1}$  and  $0 < r \leq 2$ , define

$$B(c, r) = \{s \in S^{d-1} : \|s - c\| \leq r\}, \quad \mu_{c,r}(ds) = \frac{\mathbf{1}_{B(c,r)}(s)}{\sigma(B(c, r))} \sigma(ds).$$

These are spherical caps and their normalized probability measures. For an ambient ball in  $\mathbb{R}^d$  we use the distinct notation  $D(b, t) = \{u \in \mathbb{R}^d : \|u - b\| \leq t\}$ .

Lemma 2.3 supplies the two-sided estimate

$$(ar)^n \leq \sigma(B(c, r)) \leq (A_0 r)^n, \quad a = (2\pi)^{-1}, \quad A_0 = 1. \quad (20)$$
In particular every  $\mu_{c,r}$  is well defined.

Let X be a k × d matrix with independent standard Gaussian entries and put

$$H = (XX^\top)^{1/2}, \quad P = H^{-1}X$$

on the probability-one event that  $X$  has full row rank. Define  $P$  arbitrarily on the remaining null set. We may make this definition measurable. On the full-rank event  $PP^\top = I_k$  and  $X = HP$ ; the law of  $P$  is invariant under right orthogonal multiplication. Let  $v_k$  be the Lebesgue volume of the unit ball of  $\mathbb{R}^k$  and let  $m_k(dz) = v_k^{-1} \mathbf{1}_{\{\|z\| \leq 1\}} dz$  be uniform probability on that ball.

The use of independent replicas for high projection moments is related to the argument of Sharan, Sidford, and Valiant [12, Section 7, Lemma 12]. We use the normalized moment theorem (Theorem 3.5) with the parameters in (19). Its inverse-distance margin satisfies  $\lambda - (p - 2) - k \geq 3d/8$ . Below we verify its unit support, mass, local-growth, independence, and absolute-continuity hypotheses for each finite positive test measure before invoking its normalized density bound.

<span id="page-15-2"></span>

## 4.2 One block: from bounded tests to a dominating measure

<span id="page-15-4"></span>Fix a parent cap  $B = B(c, r)$ . Let  $\mathcal{W}$  be a finite set and let  $K_w(X, Y) \in [0, 1]$ , for  $w \in \mathcal{W}$ , be Borel functions of a  $k \times d$  matrix and a vector in  $\mathbb{R}^k$  with  $\sum_w K_w \leq 1$ . Define

$$f_w(s) = \mathbb{E}_X K_w(X, Xs), \quad q_w = \mathbb{E}_X \int K_w(X, Xc + rHz) dm_k(z). \quad (21)$$

<!-- page 17 -->

The functions  $f_w$  are measurable. The variables  $z$  in the second line are independent of  $X$  and are used only to define a reference law. The kernel still receives the full matrix  $X$  and the radial factor  $H$  through the displayed label. In particular,  $\sum_w q_w \leq 1$ .

<span id="page-16-2"></span>**Proposition 4.1** (Positive domination after one block). *For each  $w \in \mathcal{W}$ , there are countably many caps  $B(c_i, \rho_i)$  with  $0 < \rho_i \leq r$  and coefficients  $a_i \geq 0$  such that*

$$f_w \mu_{c,r} \leq \sum_i a_i \mu_{c_i, \rho_i}, \quad \sum_i a_i (r/\rho_i)^\alpha \leq \exp(Cd) q_w^\theta. \quad (22)$$

The first inequality is an inequality of finite positive measures on S d−1 : it holds after evaluating both sides on every measurable set. The constant C is independent of the parent cap and of the kernels. Proof. We prove a bound for nonnegative tests and then convert it into a countable positive domination.

*Cap tests and their local mass.* Put  $\rho_j = r2^{-j}$  and choose a finite  $\rho_j/2$ -net  $N_j$  of the sphere for every  $j \geq 0$ . Take as a dictionary the parent cap, indexed by  $*$ , together with all  $B(c', \rho_j)$ ,  $c' \in N_j$ . Repetitions may have separate indices. For this countable index set  $I$ , write  $B_i = B(c_i, \rho_i)$  and

$$\phi_i = \frac{\mathbf{1}_{B(c_i, \rho_i)}}{\sigma(B(c_i, \rho_i))}, \quad b_i = (r/\rho_i)^\alpha.$$

Thus  $\phi_* d\sigma = \mu_{c,r}$ , every  $\phi_i$  is a probability density,  $b_* = 1$ , and the weights at level  $j$  are  $2^{\alpha j}$ . If  $h \in L^\infty(\sigma)$  is nonnegative and satisfies

<span id="page-16-1"></span>
$$\int h\phi_i \, d\sigma \leq b_i \quad (i \in I), \quad (23)$$

then its integral against any positive dictionary sum is at most that sum's weighted cost. We will bound  $\int h f_w \, d\mu_{c,r}$  for every such test.

Let  $\nu$  be the image of  $h\mu_{c,r}$  under  $s \mapsto (s - c)/r$ . It has unit-ball support and mass at most one by the parent constraint. We claim that, for an absolute  $D \geq 1$ ,

$$\nu(D(b, t)) \leq D^d t^\lambda \quad (b \in \mathbb{R}^d, t > 0). \quad (24)$$
For  $0 < t \leq 1/4$ , suppose the ball meets the rescaled cap, and choose a point  $s_0 \in B$  whose image lies in it. The corresponding sphere points are all within  $2rt$  of  $s_0$ . Set

<span id="page-16-0"></span>
$$j = \left| \log_2 \frac{1}{4t} \right|, \quad \rho = \rho_j; \quad 4rt \leq \rho < 8rt, \quad \rho \leq r.$$

A center in  $N_j$  within  $\rho/2$  of  $s_0$  gives a dictionary cap containing those points, since  $2rt + \rho/2 \leq \rho$ . Its constraint and the two-sided cap estimate imply

$$\begin{aligned}\nu(D(b, t)) &\leq \frac{\sigma(B_i)}{\sigma(B)} \int h d\mu_{c_i, \rho_i} \\ &\leq (A_0/a)^n (\rho/r)^{n-\alpha} \leq (A_0/a)^n (8t)^\lambda.\end{aligned}$$

An empty intersection has zero mass. For  $t > 1/4$ , use the mass bound and  $1 \leq 4^\lambda t^\lambda$ . These estimates prove (24).

The quantitative test estimate. All hypotheses of Theorem 3.5 now hold for ν. Indeed, the test, parent cap, and measure are fixed before the fresh matrix X is drawn. For every orthonormal

<!-- page 18 -->

 $k$ -frame  $P$ , the coordinate density in Lemma 2.1 gives  $P_{\#}\sigma \ll dz$ . Because  $h\mu_{c,r} \ll \sigma$ , its projection is also absolutely continuous, and the affine rescaling

$$P((s - c)/r) = (Ps - Pc)/r$$

gives the same conclusion for P#ν. The theorem therefore supplies a jointly measurable density satisfying, for almost every X,

$$P_{\#} \nu = g_X m_k, \quad g_X(z) = 0 \text{ for } \|z\| > 1, \quad \mathbb{E}_X \int g_X^p\, dm_k \leq \exp(C_D dp).$$

The density is relative to  $dm_k = dz/v_k$  on the unit ball;  $D$ , and hence the new constant, is absolute. Since  $s = c + ru$  gives  $Xs = Xc + rHPu$ , Tonelli's theorem and Hölder's inequality on the product law of  $X$  and  $z$  yield

$$\int h f_w \, d\mu_{c,r} = \mathbb{E}_X \int K_w(X, Xc + rHz) g_X(z) \, dm_k(z)$$

$$\begin{aligned} &\leq \left( \mathbb{E}_X \int g_X^p\, dm_k \right)^{1/p} \left( \mathbb{E}_X \int K_w(X, Xc + rHz)^{p'}\, dm_k \right)^{1/p'} \quad (25) \\ &\leq \exp(Cd)q_w^\theta, \quad p' = p/(p-1). \end{aligned}$$

<span id="page-17-0"></span>The last line uses  $0 \leq K_w \leq 1$ . Thus every test satisfying (23) obeys (25).

*Representation by positive cap sums.* The geometric estimate is complete; the remaining step uses only the dictionary and its test bound. If  $q_w = 0$ , the feasible test  $h = 1$  shows that  $f_w \mu_{c,r} = 0$ , and the empty sum suffices. Otherwise set  $K = \exp(Cd) q_w^\theta > 0$ , with the constant from (25), and define in real  $L^1(\sigma)$ 

$$\mathcal{C}_K = \left\{ \sum_{i \in I} a_i \phi_i : a_i \geq 0, \sum_i a_i b_i \leq K \right\}.$$

Each series converges in  $L^1$ , since  $b_i \geq 1$  and  $\|\phi_i\|_{L^1} = 1$ . This convex set is norm compact. To see this, take a sequence and choose a coefficient array for each term. A diagonal subsequence converges coefficientwise, since  $0 \leq a_i \leq K/b_i$ . The limiting array has cost at most  $K$  by Fatou's lemma. There are finitely many indices through every level  $J$ , and uniformly over all admissible arrays,

$$\left\| \sum_{j > J} \sum_{i} a_i \phi_i \right\|_{L^1} = \sum_{j > J} \sum_{i} a_i \leq K 2^{-\alpha(J+1)}. \quad (26)$$
The same estimate holds for the limiting array. Finite-level convergence followed by (26) gives convergence in  $L^1$ . This proves sequential compactness, and hence compactness in the metric space  $L^1(\sigma)$  [10, Section 1.3, Theorem 1.37, p. 29].

Its signed downward closure

<span id="page-17-1"></span>
$$\mathcal{D}_K = \{u \in L^1(\sigma) : u \leq v \text{ a.e. for some } v \in \mathcal{C}_K\}$$

is convex, contains every nonpositive  $L^1$  function, and is norm closed. In fact, if  $u_m \rightarrow u$  and  $u_m \leq v_m \in \mathcal{C}_K$ , compactness provides a subsequence  $v_m \rightarrow v \in \mathcal{C}_K$ ; then

$$\|(u - v)_+\|_{L^1} \leq \|u - u_m\|_{L^1} + \|v_m - v\|_{L^1} \longrightarrow 0.$$

Put  $F = f_w \phi_*$ . If  $F \notin \mathcal{D}_K$ , strict separation of the closed convex set  $\mathcal{D}_K$  and the compact singleton  $\{F\}$  [10, Section 5.2, Theorem 5.20(b), pp. 98–99] gives a continuous real functional  $\ell$  with

$$\ell(F) > \sup_{u \in \mathcal{D}_K} \ell(u).$$

<!-- page 19 -->

A probability measure is localizable [5, Theorem 211L], so real  $L^1$ – $L^\infty$  duality [6, Theorem 243G(b)] represents  $\ell(u) = \int h u \, d\sigma$  for a real  $h \in L^\infty(\sigma)$ . The finite supremum forces  $h \geq 0$ : if  $h \leq -\delta$  on a set  $E$  of positive measure, the functions  $-t\mathbf{1}_E \in \mathcal{D}_K$  would make it infinite. Define

$$S_h = \sup_i \frac{\int h \phi_i \, d\sigma}{b_i}, \quad 0 \leq S_h \leq \|h\|_{L^\infty}.$$

Then

$$\sup_{u \in \mathcal{D}_K} \int h u \, d\sigma = K S_h. \quad (27)$$

The cost bound gives the upper inequality, and the single terms  $(K/b_i) \phi_i$  give the reverse inequality by taking the supremum over  $i$ . This does not require the supremum to be attained. If  $S_h = 0$ , the parent term gives  $\int h \phi_* \, d\sigma = 0$ , and  $0 \leq f_w \leq 1$  implies  $\ell(F) = 0$ , contrary to strict separation. If  $S_h > 0$ , the function  $h/S_h$  satisfies (23), so (25) again contradicts separation. Therefore  $F \in \mathcal{D}_K$ . An admissible series dominates its density almost everywhere; integrating gives the asserted measure inequality and cost bound. Its total mass is at most  $K$ .  $\square$ 

<span id="page-18-0"></span>

### 4.3 Propagation, bounded stopping, and the accuracy endpoint

The preceding proposition applies to each cap in a joint-state bound. The positivity of all measures makes the iteration linear before any estimate is taken.

<span id="page-18-2"></span>**Lemma 4.2** (Cost of a forward block). *Let  $\mathcal{V}$  and  $\mathcal{W}$  be finite state sets with  $|\mathcal{W}| \leq 2^M$ . For each  $v \in \mathcal{V}$ , let  $K_{v,w}$  be block kernels of the type in (21), with likelihoods  $f_{v,w}$ . Let  $\eta_v$  be finite positive measures on the sphere and suppose*

$$\eta_v \leq \sum_i a_{v,i} \mu_{c_{v,i}, r_{v,i}}, \quad \mathcal{P} = \sum_{v,i} a_{v,i} (2/r_{v,i})^\alpha < \infty,$$

where each sum is countable,  $a_{v,i} \geq 0$ , and  $0 < r_{v,i} \leq 2$ . Define the outgoing measures by

$$\eta'_w(E) = \sum_v \int_E f_{v,w}(s) \eta_v(ds).$$

Then the  $\eta'_w$  admit countable positive cap dominations whose total cost  $\mathcal{P}'$  satisfies

<span id="page-18-1"></span>
$$\mathcal{P}' \leq \mathcal{P} \exp(Cd) 2^{M/p}. \quad (28)$$

*Proof.* Multiplication by a nonnegative measurable function preserves a measure inequality, as follows first for simple functions and then by monotone convergence. Summing over incoming states and cap terms therefore gives

$$\eta'_w \leq \sum_{v,i} a_{v,i} f_{v,w} \mu_{c_{v,i}, r_{v,i}}.$$

Apply Proposition 4.1 separately to every term. For a fixed incoming cap, write  $q_{v,i,w}$  for its reference probabilities. They depend on that cap as well as on the starting state, and satisfy  $\sum_w q_{v,i,w} \leq 1$ . Hölder's inequality for the finite sum gives

$$\sum_w q_{v,i,w}^\theta \leq |\mathcal{W}|^{1/p} \left( \sum_w q_{v,i,w} \right)^\theta \leq 2^{M/p}.$$

<!-- page 20 -->

If the outgoing terms for this parent have coefficients  $\beta_j$  and radii  $\rho_j$ , their contribution to the global cost is bounded by

$$\begin{aligned} \sum_j a_{v,i} \beta_j (2/\rho_j)^\alpha &= a_{v,i} (2/r_{v,i})^\alpha \sum_j \beta_j (r_{v,i}/\rho_j)^\alpha \\ &\leq a_{v,i} (2/r_{v,i})^\alpha \exp(Cd) q_{v,i,w}^\theta. \end{aligned}$$

Sum first over  $w$  and then over the countably many incoming terms to obtain (28). Tonelli's theorem applies throughout because every summand is nonnegative.

At each of finitely many block boundaries there are only countably many state-cap terms. Choosing a dominating sum for each produces a deterministic proof representation, with another countable sum at the next boundary. There is no choice indexed by the random signal or by the fresh matrix. The state measures here remain unnormalized joint measures; the argument never divides them by their total masses.  $\square$ 

<span id="page-19-1"></span>**Lemma 4.3** (Terminal success under a cap). *Let  $Q$  be any probability law on unit-vector outputs, independent of the signal, and put  $h_Q(s) = Q\{z : \arccos\langle z, s \rangle \leq \epsilon\}$  for  $0 < \epsilon \leq 1/10$ . For every cap  $B(c, r)$ ,*

$$\int h_Q d\mu_{c,r} \leq \exp(Cd) (\epsilon/r)^\alpha. \quad (29)$$

*Proof.* For a fixed unit output  $z$ , write  $\vartheta = \arccos\langle z, s \rangle$ . Angular success implies  $\|s - z\| = 2 \sin(\vartheta/2) \leq \epsilon$ . If  $\epsilon < r$ , Lemma 2.3 bounds its probability under  $\mu_{c,r}$  by

$$\frac{\sigma(B(z, \epsilon))}{\sigma(B(c, r))} \leq (A_0/a)^n (\epsilon/r)^n \leq \exp(Cd) (\epsilon/r)^\alpha.$$

If  $\epsilon \geq r$ , use probability at most one and  $(\epsilon/r)^\alpha \geq 1$ . Integration over  $Q$  proves the result.  $\square$ 

**Proposition 4.4** (A fixed stopping index). *For all sufficiently large  $d$ , let a learner obey the observation and information restrictions in Section 2, with  $0 < \epsilon \leq 1/10$ , any nonnegative integer  $M$  bits of state, and horizon  $T$ , and let  $\mathsf{T}$  be its stopping index. For every fixed integer  $0 \leq t \leq T$ ,*

<span id="page-19-0"></span>
$$\mathbb{P}\{\mathsf{T} = t \text{ and } \arccos\langle \hat{S}, S \rangle \leq \epsilon\} \leq \exp(Cd) (\epsilon/2)^\alpha \left[ \exp(Cd) 2^{M/p} \right]^{\lceil t/k \rceil}. \quad (30)$$

*In particular, for a sequence  $M(d) = o(d^2)$  the right side is eventually at most*

<span id="page-19-2"></span>
$$\exp(Cd(1 + \lceil t/k \rceil)) (\epsilon/2)^\alpha, \quad (31)$$

*with an absolute  $C$  and a dimension threshold that may depend on the memory sequence.*

*Proof.* Fix  $t > 0$  throughout the argument and split its first  $t$  indices into  $b = \lceil t/k \rceil$  consecutive blocks of length at most  $k$ . At a prefinal boundary retain only paths that have not stopped and are eligible to continue. In the final block retain exactly the paths stopping at  $t$ , with their terminal state. For a fixed starting state and a supplied block of pairs, integrating the internal randomness gives the probability of each retained ending state. These are Borel kernels with sum at most one, since all omitted paths are discarded. A shorter block is padded by independent unused Gaussian rows, which the kernels ignore. Its likelihood for a signal  $s$  is therefore  $f_{v,w}(s)$  of (21). Conditional on the fixed seed, the fresh Gaussian feature rows in the block are jointly independent of the signal and entering state, indeed of the signal, initialization, past rows, and past coins. Given the signal, the past affects this likelihood only through the starting state and the fixed index.

<!-- page 21 -->

At any counted boundary, let  $\eta_v(E)$  be the probability that  $S \in E$  and the path is counted in state  $v$ . These are unnormalized joint measures and their outgoing laws have exactly the formula in Lemma 4.2. Initially,  $B(c, 2) = S^{d-1}$  and  $\mu_{c,2} = \sigma$ . Write  $V_0$  for the initial finite state. For the fixed shared seed  $\xi$ , joint initialization independence gives

$$\eta_v^\xi(E) = \pi_\xi(v)\sigma(E), \quad \pi_\xi(v) = \mathbb{P}\{V_0 = v \mid \xi\}, \quad \sum_v \pi_\xi(v) = 1.$$

Thus the initial total cost is one before any discarded paths are removed, and at most one afterward. After  $b$  applications of that lemma, the counted terminal measures admit positive cap dominations of total cost at most  $[\exp(Cd)2^{M/p}]^b$ .

At each fixed terminal state and index  $t$ , the output is drawn from a fixed law using fresh randomness. Apply Lemma 4.3 to each term of its dominating cap sum. A term of coefficient  $a$  and radius  $r$  contributes at most  $\exp(Cd)(\epsilon/2)^\alpha a(2/r)^\alpha$ . Summing proves the conditional version of (30). At  $t = 0$ , use the initial domination and the same terminal estimate directly. The index has been fixed throughout, so only the at most  $2^M$  states at each ending boundary were counted. No additional state is charged for the value of  $t$ .

The countable dominating sums are chosen only after fixing the shared seed. The bound is uniform in that seed, so the common convention of Section 2 allows us to average the original conditional success probabilities. No measurable choice of cap decompositions across shared seeds is required. Finally, for  $M(d) = o(d^2)$  we eventually have  $M(d) \leq d^2$ . Since  $p \geq d/32$ , the logarithm of the extra factor  $2^{M/p}$  is then at most  $32(\log 2)d$ . Absorbing it into the absolute exponential constant proves (31).  $\square$ 

We now sum the fixed-index estimate over all possible stopping times and use the common full-data bound to absorb the resulting lower-order terms.

*Proof of Theorem 2.4 by positive cap domination.* Put  $L = \log(1/\epsilon)$ .

For the given sequence  $M(d) = o(d^2)$ , use (31) in all sufficiently large dimensions. The stopping events are disjoint. Since  $k \geq d/32$ ,  $\alpha \geq d/3$ , and  $\lceil t/k \rceil \leq t/k + 1$ , summing over  $0 \leq t \leq T$  yields

$$\mathbb{P}\{\text{success}\} \leq (T + 1) \exp(C_1 d + C_2 T - dL/3). \quad (32)$$

Here  $(\epsilon/2)^\alpha \leq \exp(-dL/3)$ , and  $C_1, C_2$  are absolute. If success is at least  $2/3$ , taking logarithms gives

$$\frac{dL}{3} \leq C_1 d + C_2 T + \log(T + 1) + \log(3/2) \leq C_1 d + (C_2 + 1)T + \log(3/2),$$

since  $\log(T + 1) \leq T$  for every  $T \geq 0$ . Lemma 2.7 also gives  $T > d/8$ , and therefore  $T \geq 1$ . Consequently

$$dL \leq 3(8C_1 + C_2 + 2)T.$$

This proves the claimed bound with an absolute constant, uniformly over the full accuracy range. Only the dimension at which the memory factor is absorbed may depend on the sequence  $M(d)$ .  $\square$ 

<span id="page-20-0"></span>

## 5 Riesz estimates at fixed affine offsets

An integrated density norm does not specify the value of a density on a matrix-dependent graph of labels. We now construct a single density version whose moment is controlled at every fixed affine offset. The bound uses the supremum of ambient Riesz potentials of the original measure. We first

<!-- page 22 -->

prove this analytic estimate, then use it on distance shells to propagate finite-state continuation probabilities backward. The shell argument retains an explicit logarithmic loss.

Throughout this section, fix an integer  $d \geq 16$  and put

| k = q = ⌊d/8⌋, α = d/2. | (33) |
|-------------------------|------|
|-------------------------|------|

These choices give

$$q \geq 2, \quad d/16 \leq k = q \leq d/8, \quad \alpha - k - q \geq 1, \quad d - 1 - \alpha \geq 1.$$

The matrix  $X$  will always denote a  $k$  by  $d$  standard Gaussian matrix. Constants denoted by  $C \geq 1$  are absolute and may increase between uses.

<span id="page-21-0"></span>

## 5.1 Ambient potentials and affine distances

For a measurable  $h : S^{d-1} \rightarrow [0, 1]$ , define the supremum of its ambient Riesz potentials by

<span id="page-21-3"></span>
$$V(h) = \sup_{z \in \mathbb{R}^d} \int_{S^{d-1}} \frac{h(s)}{\|s - z\|^\alpha} d\sigma(s). \quad (34)$$

For a measure  $\mu$ , the raw Riesz potential is  $U_\alpha^\mu(z) = \int \|s - z\|^{-\alpha} d\mu(s)$  [1, Section 1, p. 2]. Thus  $V(h)$  is its supremum over ambient centers for  $\mu = h\sigma$ ; it is not the Riesz energy. The kernel is understood as a nonnegative extended-valued function at  $s = z$ . Write  $B_r(z) = \{x \in \mathbb{R}^d : \|x - z\| \leq r\}$ , and intersect such balls with the sphere when integrating against  $\sigma$ .

<span id="page-21-6"></span>**Lemma 5.1** (Ambient potential bounds). *For every  $z \in \mathbb{R}^d$  and  $0 < r \leq 1/10$ ,*

<span id="page-21-1"></span>
$$\sigma(B_r(z)) \leq C^d r^{d-1}. \quad (35)$$

*Every measurable  $h : S^{d-1} \rightarrow [0, 1]$  has finite potential. Moreover, for  $0 < \epsilon \leq 1/10$ ,*

<span id="page-21-2"></span>
$$\sup_{z \in \mathbb{R}^d} \int_{|s-z| < \epsilon} \|s - z\|^{-\alpha} \, d\sigma(s) \leq C^d \epsilon^{d-1-\alpha}. \quad (36)$$

*Proof.* The ambient estimate (35) follows from Lemma 2.3, with  $2^{d-1}$  absorbed into  $C^d$ . For dyadic outer radii  $r_m = \epsilon 2^{-m}$ , the shell  $r_m/2 < \|s - z\| \leq r_m$  contributes at most  $(2/r_m)^\alpha C^d r_m^{d-1}$ . The point  $s = z$  has zero  $\sigma$ -measure, and  $\sum_{m\geq 0} 2^{-m(d-1-\alpha)} \leq 2$ . Summing proves (36). The same argument at radius  $1/10$ , together with the kernel bound  $10^\alpha$  outside that ball, proves  $V(h) < \infty$  uniformly over  $0 \leq h \leq 1$ .  $\square$ 

The potential bounds the measure of a tube around any affine subspace through an ambient center. We use that fact to integrate successive inverse distances when computing the Gaussian projection moment.

<span id="page-21-5"></span>**Lemma 5.2** (Inverse distance to an anchored affine space). *Let  $h : S^{d-1} \rightarrow [0, 1]$  be measurable,  $z \in \mathbb{R}^d$ ,  $\rho > 0$ , and let  $F$  be an affine subspace through  $z$  of dimension  $\ell \leq q-1$ . Then  $F \cap B_\rho(z)$  has zero  $h$  d $\sigma$  mass, and*

<span id="page-21-4"></span>

| Z B(z) dist(s, F) −kh(s) dσ(s) ≤ C dV (h)ρ α−k | (37) |
|------------------------------------------------|------|
|------------------------------------------------|------|

<!-- page 23 -->

## Proof. For every ambient center c and radius r > 0, definition (34) gives

<span id="page-22-1"></span>

| Z Br(c) h dσ ≤ V (h)r α | (38) |
|-------------------------|------|
|-------------------------|------|

Fix  $0 < r \leq \rho$ . A maximal  $r$ -separated subset of  $F \cap B_\rho(z)$  has at most  $(1 + 2\rho/r)^\ell \leq (3\rho/r)^\ell$  points, by comparing disjoint radius- $r/2$  balls in  $F$  with the radius- $(\rho + r/2)$  ball. It is an  $r$ -net. The orthogonal projection onto  $F$  of any point in  $B_\rho(z)$  lies in  $F \cap B_\rho(z)$ , since  $z \in F$ . Consequently the part of  $B_\rho(z)$  within distance  $r$  of  $F$  is covered by the corresponding ambient radius- $2r$  balls.

Equation (38) yields

<span id="page-22-2"></span>
$$\int_{B_o(z) \cap \{\text{dist}(s, F) < r\}} h(s) d\sigma(s) \leq 3^\ell 2^\alpha V(h) \rho^\ell r^{\alpha-\ell}. \quad (39)$$

This includes  $\ell = 0$ , with a one-point net. Since  $\alpha - \ell > 0$ , letting  $r$  decrease to zero shows that  $F \cap B_\rho(z)$  has zero mass.

Every point of  $B_\rho(z)$  is within distance  $\rho$  of  $F$ . Apply (39) on the shells with outer distance  $r_m = \rho 2^{-m}$  and bound the inverse power there by  $(2/r_m)^k$ . Their sum is at most

$$3^\ell 2^{\alpha+k} V(h) \rho^{\alpha-k} \sum_{m>0} 2^{-m(\alpha-\ell-k)}.$$

Here  $\alpha - \ell - k \geq \alpha - (q - 1) - k \geq 2$ , so the series is at most 2. Since  $\ell \leq d/8$ ,  $\alpha = d/2$ , and  $k \leq d/8$ , the remaining constant is at most  $C^d$ . This proves (37).  $\square$ 

<span id="page-22-0"></span>

## 5.2 A density at fixed affine offsets

The next estimate uses q points anchored at the chosen center z. Their images under each Gaussian row have an anchored Gram matrix as covariance. The inverse-distance bound just proved will integrate the negative determinant power in the joint Gaussian density.

<span id="page-22-6"></span>**Lemma 5.3** (Projection density at deterministic offsets). *Let  $z \in \mathbb{R}^d$ ,  $\rho > 0$ , let  $H \subset S^{d-1} \cap B_\rho(z)$  be measurable, and let  $h : S^{d-1} \rightarrow [0, 1]$  be measurable. Fix these objects before drawing a  $k$  by  $d$  standard Gaussian matrix  $X$ . The pushforward of  $h\mathbf{1}_H d\sigma$  by  $s \mapsto Xs$  admits a single jointly Borel function*

$$R : \mathbb{R}^{k \times d} \times \mathbb{R}^k \longrightarrow [0, \infty]$$

*such that  $R(X, \cdot)$  is its Lebesgue density for every full-row-rank  $X$ , and, for every fixed  $b \in \mathbb{R}^k$ ,*

$$(\mathbb{E}_X R(X, Xz + b)^q)^{1/q} \leq C^d V(h) \rho^{\alpha-k}. \quad (40)$$
The same function R is used for all b. Moreover,

<span id="page-22-5"></span><span id="page-22-4"></span><span id="page-22-3"></span>
$$R(X, y) = 0 \quad \text{if} \quad \|y - Xz\| > \|X\|_{\text{op}} \rho. \quad (41)$$

*Proof.* Let  $\mu$  be the finite Borel measure given by  $\mu(E) = \int_E h \mathbf{1}_H\, d\sigma$  on Borel subsets of the sphere. For  $\eta > 0$ , let  $B_\eta^k = \{u \in \mathbb{R}^k : \|u\| \leq \eta\}$  and let  $\text{vol}_k$  denote  $k$ -dimensional Lebesgue measure. Define

$$R_\eta(X, y) = \frac{1}{\text{vol}_k(B_\eta^k)} \int \mathbf{1}_{\{\|x_t - y\| \leq \eta\}}\, d\mu(t). \quad (42)$$
The integrand is Borel in  $(X, y, t)$ , so the parameter integral is Borel in  $(X, y)$ . We first prove (40) with  $R_\eta$  in place of  $R$ , uniformly in  $\eta$ .

<!-- page 24 -->

Expand its  $q$ th moment at  $Xz + b$  by Tonelli's theorem, using  $t_1, \dots, t_q$  from the  $q$  copies of  $\mu$ . For a fixed tuple, the columns  $X(t_j - z)$  form an array whose  $k$  rows are independent centered Gaussian vectors with covariance

$$G = (\langle t_i - z, t_j - z \rangle)_{1 \leq i,j \leq q}.$$

If  $G$  is nonsingular, their joint density is bounded everywhere by  $(2\pi)^{-kq/2}(\det G)^{-k/2}$ . Therefore the probability that all columns belong to the radius- $\eta$  ball about  $b$  is at most this bound times  $\text{vol}_k(B_\eta^k)^q$ .

The singular tuples have zero  $\mu^q$  mass. Indeed, at the first linearly dependent vector  $t_j - z$ , the point  $t_j$  lies in  $z + \text{span}(t_1 - z, \dots, t_{j-1} - z)$ , an affine space through  $z$  of dimension at most  $q - 1$ . Lemma 5.2 assigns zero  $\mu$  mass to it. The degeneracy set is measurable, and Fubini's theorem applied at each  $j$  proves the claim. For a nonsingular tuple, Gram–Schmidt triangularizes the matrix with columns  $t_j - z$  with diagonal entries equal to the successive orthogonal distances. Taking the determinant of its Gram matrix gives

<span id="page-23-0"></span>
$$(\det G)^{-k/2} = \prod_{i=1}^q \text{dist}(t_j, z + \text{span}(t_1 - z, \dots, t_{j-1} - z))^{-k}. \quad (43)$$

Integrate this product first in  $t_q$ , then in  $t_{q-1}$ , and so on. For every nonsingular prefix, Lemma 5.2 bounds the next integral by  $C^d V(h) \rho^{\alpha-k}$ . The exceptional prefixes have zero product measure by the same degeneracy argument. It follows that the integral of (43) is at most  $(C^d V(h) \rho^{\alpha-k})^q$ . The ball volumes cancel in the moment expansion, and the Gaussian prefactor is at most one. Thus

$$\mathbb{E}_X R_\eta(X, Xz + b)^q \leq (C^d V(h) \rho^{\alpha-k})^q$$
for every  $\eta > 0$  and every fixed  $b$ .

Now choose the function once and for all:

<span id="page-23-1"></span>
$$R(X, y) = \liminf_{m \rightarrow \infty} R_{1/m}(X, y).$$

(44)

It is jointly Borel. To see that it is a density, fix a full-row-rank  $X$ . Set  $D = (XX^\top)^{1/2}$  and  $P = D^{-1}X$ , so  $D$  is invertible,  $P$  has orthonormal rows, and  $X = DP$ . Lemma 2.1 makes  $P_\#\sigma$  absolutely continuous, and the invertible map  $D$  preserves absolute continuity. Since  $\mu \leq \sigma$ , the pushforward  $X_\#\mu$  is also absolutely continuous. The Lebesgue differentiation theorem [15, Theorem 1.6.19], applied to its  $L^1$  density, shows that (44) equals that density almost everywhere in  $y$ . A Gaussian  $X$  has full row rank almost surely, since each successive Gaussian row avoids the span of the preceding rows.

For each fixed  $b$ , the identity  $R(X, Xz + b) = \liminf_m R_{1/m}(X, Xz + b)$  holds by the definition of the single function  $R$ . Fatou's lemma [15, Corollary 1.4.47] over  $X$  now gives (40). These are separate moment statements for each deterministic  $b$ ; no simultaneous almost-sure bound in  $X$  over all offsets is asserted. Finally, if  $\|y - Xz\| > \|X\|_{\text{op}} \rho$ , then every  $Xt$  with  $t \in H$  is at distance at least  $\|y - Xz\| - \|X\|_{\text{op}} \rho > 0$  from  $y$ . The averages in (42) are eventually zero, proving (41).  $\square$ 

The explicit choice (44) is the feature needed for the next step. A density chosen only up to a Lebesgue-null set in  $y$  for each  $X$  would not justify the moment estimate at the matrix-dependent point  $Xz + b$ . An integrated  $L^q(dX\,dy)$  estimate controls a density only up to product-null sets, while the graph  $y = Xz + b$  has zero product measure. Positive cap domination instead controls the measure of every Borel set by a positive sum of cap measures. Neither conclusion supplies the specified-offset moment in Lemma 5.3; its anchored determinant estimate and explicit limit are therefore kept as a separate argument.

<!-- page 25 -->

<span id="page-24-0"></span>

## 5.3 Continuation probabilities and the terminal potential

We apply the specified-offset estimate to the finite-state experiment of Section 2. Fix nonnegative integers  $M, T$  and an accuracy  $0 < \epsilon \leq 1/10$ , and write

$$p_{\text{succ}} = \mathbb{P}\{\arccos\langle \hat{S}, S \rangle \leq \epsilon\}, \quad L = \log(1/\epsilon), \quad N = \lceil T/k \rceil, \quad W = (T + 2)2^M.$$

<span id="page-24-1"></span>The success probability averages over the uniform signal, Gaussian features, and learner randomness. The factor  $W$  will count the retained states together with their possible terminal stopping indices.

**Proposition 5.4** (Riesz success estimate). *There is an absolute constant  $C_0 \geq 1$  such that every learner just specified satisfies*

<span id="page-24-2"></span>
$$p_{\text{succ}} \leq BJ^N, \quad B = C_0^d \epsilon^{d/2-1}, \quad J = 1 + C_0^d(1+L)W^{1/q}. \quad (45)$$

This includes T = 0. No asymptotic assumption on M is needed for this estimate.

We first bound the potential of each terminal output law. To control its increase across a block, we apply Lemma 5.3 at Xz + b and then integrate over b. The factor 1 + L in (45) counts the distance shells and remains in the final parameter argument.

Use the fixed-seed and Borel-kernel convention of Section 2: first fix an admissible shared seed, under which the initial state is independent of the signal and rows, and then apply Lemma 2.6 to choose Borel rules. These rules define continuations from every state. All bounds below are uniform in the fixed rules; after proving the conditional bound, we average the original conditional success probabilities over the seed.

Complete unused rules and terminal laws arbitrarily, and force a halt by  $T$ . After a halt, retain a tag consisting of the stopping index and terminal state and ignore further samples. At any time there are at most  $2^M$  live states and at most  $(T + 1)2^M$  such tags, including a possible immediate halt. Hence the stated bound  $W$  applies. Add independent unused Gaussian rows after  $T$  to complete the last block of length  $k$ . Let  $\mathcal{V}_i$  be the state set at the boundary after block  $i$ ,  $0 \leq i \leq N$ ; thus  $|\mathcal{V}_i| \leq W$ .

For every  $v \in \mathcal{V}_i$  and  $s \in S^{d-1}$ , let  $h_i(v, s)$  be the success probability of the remaining execution started at that boundary state. This definition also applies to states not reached by the original run. At  $i = N$  it is the success probability of the fixed output law associated with the terminal state. These functions are Borel and take values in  $[0, 1]$ : the terminal assertion follows by integrating the Borel success indicator against the output law, and the assertion at earlier boundaries follows inductively from the formula below. If  $X$  is a fresh  $k$  by  $d$  standard Gaussian matrix, then for  $1 \leq i \leq N$ 

$$h_{i-1}(v, s) = \mathbb{E}_X \sum_{w \in \mathcal{V}_i} K_{v,w}^{(i)}(X, Xs) h_i(w, s). \quad (46)$$
<span id="page-24-3"></span>Here  $K_{v,w}^{(i)}(X, y)$  is the probability of the block transition from  $v$  to  $w$  on the exact row pairs  $(X, y)$ . These kernels are Borel, nonnegative, and sum to one in  $w$  for every  $(X, y)$ . They incorporate internal randomization and the ignored rows after a halt. The functions  $h_i(w, \cdot)$  are fixed independently of  $X$ . The fresh Gaussian block is independent of the signal, initialization, past rows, and past coins. Starting the continuation at the specified state therefore gives exactly (46); the state and boundary index contain all retained sample-dependent information.

<span id="page-24-5"></span>**Lemma 5.5** (Terminal potential). *Let  $Q$  be a signal-independent probability law on unit-vector outputs, and let  $h(s) = Q\{u : \arccos\langle u, s \rangle \leq \epsilon\}$ . Then*

<span id="page-24-4"></span>

| V (h) ≤ C d ϵ d−1−α | (47) |
|---------------------|------|
|---------------------|------|

<!-- page 26 -->

*Proof.* Lemma 2.3 gives  $\int h \, d\sigma \leq \epsilon^{d-1}$ , also for a randomized output law. For any ambient center  $z$ , use  $h \leq 1$  and (36) inside  $B_\epsilon(z)$ . Outside that ball, bound the kernel by  $\epsilon^{-\alpha}$  and use the total mass bound. The sum is at most  $C^d \epsilon^{d-1-\alpha}$  uniformly in  $z$ , proving (47).  $\square$ 

Set

$$V_i = \max_{v \in \mathcal{V}_i} V(h_i(v, \cdot)).$$

The maximum is finite by Lemma 5.1. Lemma 5.5 gives  $V_N \leq C^d \epsilon^{d-1-\alpha}$ . We next estimate the contribution of a single distance shell in (46).

<span id="page-25-0"></span>

## 5.4 One block and the distance shells

<span id="page-25-5"></span>**Lemma 5.6** (One shell across a block). *For  $1 \leq i \leq N$ ,  $v \in \mathcal{V}_{i-1}$ ,  $z \in \mathbb{R}^d$ , and  $\rho > 0$ , let  $H_\rho(z) = \{s \in S^{d-1} : \rho/2 < \|s - z\| \leq \rho\}$ . Then*

<span id="page-25-4"></span>
$$\int_{H\rho(z)} \frac{h_{i-1}(v, s)}{\|s - z\|^\alpha} d\sigma(s) \leq C^d W^{1/q} V_i. \quad (48)$$

*Proof.* For each successor  $w$ , use the particular density  $R_w(X, y)$  of Lemma 5.3 for the measure  $h_i(w, \cdot) \mathbf{1}_{H_\rho(z)} d\sigma$ . Tonelli's theorem, (46), and pushforward integration give

| Z Hρ(z) hi−1(v, ∥s − z∥ s) α dσ(s) | ≤ (2/ρ) αEX Z Rk w X K(i) v,w(X, y)Rw(X, y) dy ≤ (2/ρ) αEX Z ∥y−Xz∥≤∥X∥opρ max w Rw(X, y) dy. | (49) |
|------------------------------------|-----------------------------------------------------------------------------------------------|------|
|------------------------------------|-----------------------------------------------------------------------------------------------|------|

<span id="page-25-2"></span>The pushforward identity used in the first inequality holds for every full-row-rank  $X$ , hence almost surely. The second inequality uses the probability-vector property of  $K^{(i)}$  and (41).

We need a deterministic integration region after averaging over  $X$ . Choose a sufficiently large absolute  $D_0$  and partition the matrices into

$$E_1 = \{\|X\|_{\text{op}} \leq D_0\sqrt{d}\}, \quad E_j = \{D_0(j-1)\sqrt{d} < \|X\|_{\text{op}} \leq D_0j\sqrt{d}\} \quad (j \geq 2).$$

These bins obey

$$\mathbb{P}(E_j) \leq \exp(-4(j-1)^2 d) \quad (j \geq 2). \quad (50)$$
For completeness, take  $1/4$ -nets on the unit spheres of  $\mathbb{R}^d$  and  $\mathbb{R}^k$ . A maximal separated set has at most  $9^d$  and  $9^k$  points, respectively, by the disjoint-ball volume argument. Approximating each unit vector by its net point incurs an error at most  $\|X\|_{\text{op}}/2$  in a bilinear form. Hence  $\|X\|_{\text{op}}$  is at most twice the largest absolute bilinear form on the two nets. Each such form is standard Gaussian, so its elementary tail bound and a union bound give

<span id="page-25-1"></span>
$$\mathbb{P}\{\|X\|_{\text{op}} > t\} \leq 2 \cdot 9^{d+k} \exp(-t^2/8). \quad (51)$$

Putting  $t = D_0(j - 1)\sqrt{d}$  proves (50) after increasing  $D_0$ , since  $k \leq d/8$ .

<span id="page-25-3"></span>For every deterministic  $b \in \mathbb{R}^k$ , Hölder's inequality and (40) give

$$\begin{aligned}\mathbb{E}_X \left[ \mathbf{1}_{E_j} \max_w R_w(X, Xz + b) \right] &\leq \mathbb{P}(E_j)^{1-1/q} \left( \sum_w \mathbb{E}_X R_w(X, Xz + b)^q \right)^{1/q} \\&\leq \mathbb{P}(E_j)^{1-1/q} W^{1/q} C^d V_i \rho^{\alpha-k}.\end{aligned}\quad (52)$$

$$\leq \mathbb{P}(E_j)^{1-1/q} W^{1/q} C^d V_i \rho^{\alpha-k}.$$

<!-- page 27 -->

No conditional version of the density lemma is being used: Hölder's inequality pays for the bin event. For a fixed matrix in  $E_j$ , translate  $y = Xz + b$  in (49); the remaining region is  $\|b\| \leq D_0 j \sqrt{d} \rho$ . Joint measurability permits Tonelli's theorem to integrate (52) over this deterministic ball.

The volume of that ball is at most  $C^d j^k \rho^k$ . Indeed, the unit-ball bound (2) gives  $v_k \leq (2\pi e/k)^{k/2}$ . Since  $d/k \leq 16$ ,  $v_k(D_0 j \sqrt{d} \rho)^k \leq C^d j^k \rho^k$ . Also, by  $q \geq 2$  and (50),

$$\sum_{j \geq 1} j^k \mathbb{P}(E_j)^{1-1/q} \leq 1 + \sum_{j \geq 2} \exp(k \log j - 2(j-1)^2 d) \leq 2.$$

For the last bound use  $k \log j \leq (d/8)(j-1)^2$  for  $j \geq 2$  and sum the resulting geometric upper bound. Combining the volume and bin estimates with (49) proves (48). The powers of the shell radius cancel exactly:

$$\rho^{-\alpha} \rho^{\alpha-k} \rho^k = 1.$$

□

*Proof of Proposition 5.4.* Outside  $B_\epsilon(z)$  use the shells

$$2^m \epsilon < \|s - z\| \leq 2^{m+1} \epsilon, \quad m = 0, 1, \dots$$

For every ambient  $z$ , at most  $C(1+L)$  of these meet the sphere. If  $\|z\| \leq 3$ , all distances are at most 4, giving at most  $\lceil \log_2(4/\epsilon) \rceil$  nonempty shells. If  $\|z\| > 3$ , the distances lie between  $\|z\| - 1$  and  $\|z\| + 1$ , whose ratio is less than 2; only a bounded number of dyadic shells can then meet that interval.

Inside  $B_\epsilon(z)$  use  $h_{i-1} \leq 1$  and (36). On each remaining shell use Lemma 5.6. Taking the supremum over  $z$  and the maximum over  $v$  gives

<span id="page-26-1"></span>
$$V_{i-1} \leq C^d \epsilon^{d-1-\alpha} + C^d (1+L) W^{1/q} V_i. \quad (53)$$

Choose  $C_0$  large enough that the first term here and the terminal value  $V_N$  are at most  $B$  in (45), and that the second coefficient is at most  $J-1$ . With  $U_i = \max\{V_i, B\}$ , equation (53) gives  $U_{i-1} \leq JU_i$ , while  $U_N = B$ . Hence  $V_0 \leq BJ^N$ , also when  $N = 0$ .

At  $z = 0$  the kernel in (34) equals one on the unit sphere, so  $\int h_0(v, s) d\sigma(s) \leq V_0$  for each initial state. For almost every fixed shared seed, averaging over its conditional initial-state law preserves the bound, because that law is independent of the signal and rows. Averaging the original conditional success probabilities over the seed then preserves it again. This proves (45). □

<span id="page-26-0"></span>

## 5.5 The logarithmic lower bound

We now prove Theorem 2.4 from the Riesz success estimate. The parameter argument retains the stopping-index factor in  $W$  and the shell-count factor  $1+L$ . Terminal-tag counting controls both in the only case still requiring proof, namely  $T < dL$ .

*Proof of Theorem 2.4 by the Riesz method.* There is a useful bound that counts possible terminal tags. For fixed rules as above, write  $p_{\text{succ,rule}}$  for the conditional success probability. For a tag  $a$ , let  $f_a(s)$  be the probability of reaching it given  $s$ , and let  $g_a(s)$  be its output law's success probability. This output law depends only on the tag, and  $0 \leq f_a \leq 1$ . Lemma 2.3 gives  $\int g_a d\sigma \leq C^d \epsilon^{d-1}$ , including a randomized output law. Sum over at most  $W$  tags to obtain

<span id="page-26-2"></span>
$$p_{\text{succ,rule}} = \sum_a \int f_a(s) g_a(s) d\sigma(s) \leq W C^d \epsilon^{d-1}. \quad (54)$$

<!-- page 28 -->

The right side is independent of the chosen rules, so averaging also gives  $p_{\text{succ}} \leq WC^d\epsilon^{d-1}$ .

Write  $L = \log(1/\epsilon)$ . If  $T \geq dL$ , the conclusion already holds. In the remaining case  $T < dL$ , assume  $p_{\text{succ}} \geq 2/3$ . Taking logarithms in the averaged form of (54) gives

$$(d - 1)L \leq M \log 2 + \log(T + 2) + d \log C + \log(3/2).$$

For the given memory sequence, eventually  $M \leq d^2$ . Since  $L \geq \log 10$  and  $T < dL$ , we also have

$$\log(T + 2) \leq \log(2d) + \log L \leq \log(2d) + L$$

for large  $d$ . It follows that  $(d - 2)L \leq d^2 \log 2 + d \log C + \log(2d) + \log(3/2)$ . Consequently, only in this remaining case,

$$L \leq Cd, \quad \log W = M \log 2 + \log(T + 2) \leq Cd^2. \quad (55)$$

Thus the multiplier from Proposition 5.4 obeys

$$\log J \leq \log 2 + d \log C_0 + \log(1 + L) + \frac{\log W}{q} \leq Cd,$$

using  $q \geq d/16$ . In particular the shell-count term has been bounded rather than removed.

Now (45) and  $p_{\text{succ}} \geq 2/3$  imply

<span id="page-27-5"></span>
$$(d/2 - 1)L \leq d \log C_0 + N \log J + \log(3/2) \leq Cd(1 + N) + \log(3/2) \leq C'(d + T), \quad (56)$$

because  $N = \lceil T/k \rceil \leq 16T/d + 1$ . The common full-data bound, Lemma 2.7, gives  $T > d/8$ ; hence the additive  $d$  on the right of (56) is at most  $8T$ . For  $d \geq 4$  the left coefficient is at least  $d/4$ , so  $T \geq cdL$  for an absolute  $c > 0$ . This combines with the case  $T \geq dL$  already separated.  $\square$ 

<span id="page-27-4"></span><span id="page-27-3"></span><span id="page-27-2"></span><span id="page-27-1"></span><span id="page-27-0"></span>

## References

1. [1] Matthew T. Calef and Douglas P. Hardin. Riesz  $s$ -equilibrium measures on  $d$ -rectifiable sets as  $s$  approaches  $d$ , 2008. arXiv:0808.3802v1, 28 August 2008; the potential definition is in Section 1, p. 2. <https://arxiv.org/abs/0808.3802v1>.
2. [2] Yuval Dagan, Gil Kur, and Ohad Shamir. Space lower bounds for linear prediction in the streaming model. In *Proceedings of the Thirty-Second Conference on Learning Theory*, volume 99 of *Proceedings of Machine Learning Research*, pages 929–954, 2019. Theorem locators refer to the published PMLR version. <https://proceedings.mlr.press/v99/dagan19b.html>.
3. [3] S. W. Drury. Generalizations of Riesz potentials and  $L^p$  estimates for certain  $k$ -plane transforms. *Illinois Journal of Mathematics*, 28(3):495–512, 1984.
4. [4] Peter Frankl and Hiroshi Maehara. Some geometric applications of the beta distribution. *Annals of the Institute of Statistical Mathematics*, 42(3):463–474, 1990. DOI: <https://doi.org/10.1007/BF00049302>.
5. [5] D. H. Fremlin. Measure theory, chapter 21: Taxonomy of measure spaces. University of Essex, author-hosted online development extract. Section 211 version 20 November 2003; accessed 27 September 2026. <https://www1.essex.ac.uk/maths/people/fremlin/chap21.pdf>.

<!-- page 29 -->

[6] D. H. Fremlin. Measure theory, chapter 24: Function spaces. University of Essex, authorhosted online development extract. Chapter version 15 November 2013; Section 243 version 30 April 2004; accessed 27 September 2026. https://www1.essex.ac.uk/maths/people/ fremlin/chap24.pdf. [7] Tiefeng Jiang. How many entries of a typical orthogonal matrix can be approximated by independent normals? The Annals of Probability, 34(4):1497–1529, 2006. Lemma locators refer to the published-article reprint, arXiv:math/0601457v2, 25 September 2006. https://arxiv. org/abs/math/0601457v2. DOI: https://doi.org/10.1214/009117906000000205. [8] Pertti Mattila. Hausdorff dimension, orthogonal projections and intersections with planes. Annales Academiae Scientiarum Fennicae, Series A I, Mathematica, 1(2):227–244, 1975. DOI: https://doi.org/10.5186/aasfm.1975.0110. [9] Ran Raz. Fast learning requires good memory: A time-space lower bound for parity learning,  
2016. arXiv:1602.05161v1, 16 February 2016. https://arxiv.org/abs/1602.05161v1. [10] Roland Schnaubelt. Functional analysis: Lecture notes of winter semester 2017/18. Karlsruhe Institute of Technology, author-hosted lecture notes, 2025. Title-page version 21 July 2025; accessed 27 September 2026. https://iana.math.kit.edu/downloads/iana3/schnaubelt/ Skripten/fa17-skript.pdf. [11] Ohad Shamir. Fundamental limits of online and distributed algorithms for statistical learning and estimation. In Advances in Neural Information Processing Systems, volume 27, pages 163–171, 2014. https://proceedings.neurips.cc/paper\_files/paper/2014/hash/ cc427d934a7f6c0663e5923f49eba531-Abstract.html. [12] Vatsal Sharan, Aaron Sidford, and Gregory Valiant. Memory-sample tradeoffs for linear regression with small error. In Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing, pages 890–901, 2019. Full version arXiv:1904.08544v2, 10 October 2020; theorem and section locators refer to that version. https://arxiv.org/abs/1904.08544v2. DOI: https://doi.org/10.1145/3313276.3316403. [13] Jacob Steinhardt and John Duchi. Minimax rates for memory-bounded sparse linear regression. In Proceedings of the 28th Conference on Learning Theory, volume 40 of Proceedings of Machine Learning Research, pages 1564–1587, 2015. https://proceedings.mlr.press/v40/ Steinhardt15.html. [14] Jacob Steinhardt, Gregory Valiant, and Stefan Wager. Memory, communication, and statistical queries. In 29th Annual Conference on Learning Theory, volume 49 of Proceedings of Machine Learning Research, pages 1490–1516, 2016. https://proceedings.mlr.press/v49/ steinhardt16.html. [15] Terence Tao. An Introduction to Measure Theory, volume 126 of Graduate Studies in Mathematics. American Mathematical Society, 2011. Theorem and page locators refer to the authorhosted preliminary version; accessed 27 September 2026. https://terrytao.wordpress.com/ wp-content/uploads/2012/12/gsm-126-tao5-measure-book.pdf.

<!-- Converted from MEMORY_AND_PRECISION_IN_NOISELESS_GAUSSIAN_REGRESSION.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

# Memory and precision in noiseless Gaussian regression

OpenAI

September 27, 2026

## Abstract

For every fixed  $A > 0$ , a learner that retains at most  $Ad^2$  bits between fresh exact Gaussian linear measurements needs  $\Omega_A(d\log(1/\epsilon))$  measurements to estimate a uniformly random unit vector to angular error at most  $\epsilon$ , for any  $0 < \epsilon \leq 1/10$ , with probability at least  $2/3$ . The constant is absolute for  $o(d^2)$  memory.

## Contents

| <b>1</b> | <b>Exact observations and finite memory</b>                     | <b>2</b>  |
|----------|-----------------------------------------------------------------|-----------|
| 1.1      | The precision problem and its predecessors . . . . .            | 4         |
| 1.2      | Why the precision scale is natural . . . . .                    | 5         |
| 1.3      | A backward proof under the original prior . . . . .             | 5         |
| <b>2</b> | <b>Local mass of terminal success</b>                           | <b>6</b>  |
| <b>3</b> | <b>Exact Gaussian projection</b>                                | <b>7</b>  |
| 3.1      | Affine distances and the Gram determinant . . . . .             | 8         |
| 3.2      | Smoothing and exact labels . . . . .                            | 9         |
| 3.3      | The common projected support . . . . .                          | 11        |
| <b>4</b> | <b>One block of arbitrary computation</b>                       | <b>12</b> |
| <b>5</b> | <b>From one block to a finite stream</b>                        | <b>14</b> |
| 5.1      | Fresh continuations and local destinations . . . . .            | 14        |
| 5.2      | Borel versions and the original randomized experiment . . . . . | 15        |
| 5.3      | The quantitative success bound . . . . .                        | 17        |
| <b>6</b> | <b>Constant accuracy and the main lower bound</b>               | <b>18</b> |
| <b>7</b> | <b>Selection on a common data domain</b>                        | <b>20</b> |
| <b>8</b> | <b>A paired-coordinate cube application</b>                     | <b>21</b> |
| 8.1      | The prior and its terminal mass . . . . .                       | 21        |
| 8.2      | Transferring local mass to the embedded measure . . . . .       | 22        |
| 8.3      | The block bound and the streaming consequence . . . . .         | 23        |
| 8.4      | An affine-distance interpretation . . . . .                     | 25        |

<!-- page 2 -->

A Other exact-label interfaces 26 A.1 A direct bound for measurable tests . . . . . . . . . . . . . . . . . . . . . . . . . . . 26 A.2 Spherical absolute continuity and compatible fibers . . . . . . . . . . . . . . . . . . . 27 A.3 Convergence and an everywhere-full-rank version . . . . . . . . . . . . . . . . . . . . 28 B Coefficient recurrences and support alternatives 30 B.1 Spherical restrictions and a second moment calculation . . . . . . . . . . . . . . . . . 30 B.2 Enclosing balls as an alternative support . . . . . . . . . . . . . . . . . . . . . . . . . 32 B.3 Terminal coefficients . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32 B.4 One coefficient recurrence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34 C Normalizations and quantitative consequences 36 C.1 The density interfaces in the same recurrence . . . . . . . . . . . . . . . . . . . . . . 36 C.2 One logarithmic extraction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37 C.3 Explicit constants and thresholds . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37 D A sharper full-data residual bound 39

<span id="page-1-0"></span>

## 1 Exact observations and finite memory

An exact linear equation carries arbitrarily fine information. Indeed, d independent Gaussian equations determine an unknown vector in R d almost surely if all the equations can be retained. A learner that reads the equations once and remembers only a finite state faces a different problem. Increasing the required accuracy can force it to read more equations even when every equation is noiseless.

<span id="page-1-1"></span>**Definition 1.1** (Finite-state Gaussian regression). Fix integers  $d \geq 2$ ,  $M \geq 0$ , and  $T \geq 0$ . A data-independent shared seed may choose the learner's rules; the descriptions of its transitions and output below are conditional on that seed. A signal  $s \in S^{d-1}$  is chosen before sampling. At sample index  $t \in \{1, \dots, T\}$ , the observation is

$$x_t \sim N(0, I_d), \quad y_t = \langle x_t, s \rangle,$$

where the rows  $x_1, \dots, x_T$  are independent. A learner reads the pairs once, in order. After each number of samples its persistent state belongs to a prescribed set of at most  $2^M$  elements. The initial state and shared seed are jointly independent of the signal and all rows, but may depend on each other. Conditional on the seed and state, a transition may use the entire current pair and fresh randomness, with unrestricted computation, but only the next finite state is retained.

The learner may stop, including before the first sample, but must stop by the prescribed deterministic finite horizon  $T$ . At a stopping index its unit output  $\hat{s} \in S^{d-1}$  is generated from the terminal state, the stopping index, and fresh randomness only. In particular, a discarded observation cannot be read again by the output rule. The transitions and stopping rules may depend on  $d$ , the requested accuracy  $\epsilon$ , and the index, but not on  $s$ .

The experiment must be jointly measurable in the signal, the complete pre-generated rows, the shared seed, the initial state, and all fresh transition and output randomness. Conditional on the seed, each fixed state/index transition and stopping probability must be Borel in  $(x, y)$ , or measurable in the completion of  $\lambda_1(dx, dy) = \gamma_1(dx) dy$ , where  $\gamma_1$  is standard Gaussian probability on  $\mathbb{R}^d$ . Fresh randomness supplies no information about the signal or samples beyond the permitted rule arguments. Accuracy means

$$\arccos \langle \hat{s}, s \rangle \leq \epsilon.$$

<!-- page 3 -->

The state bound measures bits, not real registers. The rules can be nonuniform in the dimension and sample index, and randomization is allowed both in choosing the rules and during the run. The model fixes the rows in advance through their independent Gaussian law: it does not allow a learner to choose a row or revisit an earlier one.

Write  $\sigma_d$  for uniform probability on  $S^{d-1}$ . Our main statement assumes success only after averaging over this prior.

<span id="page-2-0"></span>**Theorem 1.2** (Memory and precision). *For every fixed finite  $A > 0$ , there are constants  $c_A > 0$  and  $d_A$  such that the following holds. Let  $d \geq d_A$ , let  $0 \leq M \leq Ad^2$  be an integer, and let  $0 < \epsilon \leq 1/10$ . For any learner in Definition 1.1, draw  $S \sim \sigma_d$  independently of the rows and the learner's data-independent randomness. If*

## $$\mathbb{P}\{\arccos\langle \hat{s}, S \rangle \leq \epsilon\} \geq \frac{2}{3},$$

then its prescribed horizon satisfies

$$T \geq c_A d \log(1/\epsilon).$$

Here and throughout the paper logarithms are natural unless a base is shown. The constants in Theorem 1.2 may depend on the fixed number  $A$ . The statement makes no uniform claim when  $A = A(d)$  tends to infinity. No relation between  $\epsilon$  and  $M$  is assumed.

<span id="page-2-1"></span>**Corollary 1.3** (Subquadratic memory). *Let  $M(d) \geq 0$  be integer-valued with  $M(d) = o(d^2)$ , and let  $0 < \epsilon(d) \leq 1/10$  be any accuracy sequence. A family of learners in Definition 1.1 with uniform-sphere average success at least  $2/3$  satisfies*

$$T(d) \geq c d \log(1/\epsilon(d))$$

for all sufficiently large d, where c > 0 is absolute. The dimension threshold may depend on the memory sequence.

<span id="page-2-2"></span>Corollary 1.4 (A guarantee for every signal). The conclusions of Theorem 1.2 and Corollary 1.3 also hold when their average-success assumption is replaced by

## $$\mathbb{P}\{\arccos\langle \hat{s}, s \rangle \leq \epsilon\} \geq \frac{2}{3} \quad \text{for every } s \in S^{d-1},$$

where this probability is over the rows and the learner’s randomness.

The every-signal consequence follows by averaging the same learner over  $\sigma_d$ ; it does not say that every individual signal is hard for every learner. We prove Theorem 1.2 and both corollaries after completing the backward argument in Section 6.

The original experiment and measurable versions. All success probabilities refer to the original jointly measurable experiment. Joint independence of the initial state and seed from the signal and rows permits conditioning on the seed without changing the prior or supplying information through initialization. Section 5 replaces completed-measurable rules by Borel versions separately for almost every seed, preserving the corresponding prior success probabilities. Their average is taken in the original experiment; no jointly measurable choice of all these versions is assumed.

<!-- page 4 -->

<span id="page-3-0"></span>

## 1.1 The precision problem and its predecessors

Memory constraints in statistical learning were studied before this precision question. Shamir’s finite-message framework included bounded-memory online processing as a special case [11, Section 2, Definition 1]. In its general form a protocol may retain an entire transcript, so its per-message budget is not a bound on total persistent memory. Steinhardt and Duchi proved memory-dependent minimax risk bounds for sparse noisy regression [14, Section 1.1, Equation (2)]. Their hard family uses positive noise and a different covariate distribution. These works established that information retained from earlier samples can be a statistical resource in its own right.

Steinhardt, Valiant, and Wager connected memory, communication, and statistical queries, and formulated a quadratic-memory versus exponential-sample question for parity learning [15, Section 1.1, Conjecture 1]. Raz proved the qualitative separation for parity [9, Theorem 1 and Remark 1.1] and developed a spectral method for a wider class of learning problems [10]. The qualifier qualitative matters: Raz’s theorem and the published conjecture have different numerical memory coefficients. These discrete results explain the usefulness of finite-width computation models, but they do not supply an estimate for exact real-valued observations.

Among the sources discussed here, the closest continuous-regression comparison is due to Sharan, Sidford, and Valiant [12]. Their Theorem 1 uses independent  $N(0, I_d)$  covariates, a fixed unit target, and independent uniform additive noise of half-width  $2^{-d/5}$ . With at most  $d^2/4$  bits and Euclidean accuracy  $\epsilon = d^{-r}$ , it gives an  $\Omega(d \log r)$  sample lower bound for  $r$  from a sufficiently large absolute constant up to order  $d/\log d$ , in the range stated there. Their proof experiment draws the target uniformly on the sphere and averages over it and the samples [12, Section 2]. Their nonuniform finite-width layered program is a predecessor of the model above; the measurable randomized rules and bounded stopping used here are handled directly in Section 5.

The observation law is the important difference. A lower bound with additive noise does not by itself bound the more informative exact experiment. Theorem 1.2 treats the exact-observation precision question for isotropic Gaussian rows. Section 1.1 of [12] asks whether the first-order sample dependence on precision is optimal under bounded memory. This is distinct from its separate condition-number conjecture for ill-conditioned Gaussian laws and constant Euclidean accuracy in [12, Section 1.1].

Dagan, Kur, and Shamir obtained related quadratic-space obstructions for two other linearprediction tasks [1]. Their published Theorem 3 asks for a unit approximate null vector of independent Gaussian rows. Their Theorem 10 asks for small empirical residual on a finite random-order system built from jointly conditioned sphere rows and one fixed equation. These are different targets and observation laws from the fixed-signal stream considered here.

**A consequence for the noisy experiment.** Theorem 1.2 implies an  $\Omega_A(dr \log d)$  sample lower bound in the noisy Gaussian experiment of Sharan, Sidford, and Valiant [12], for every fixed finite  $A > 0$ , memory  $M \leq Ad^2$ , and Euclidean accuracy  $e = d^{-r}$  in their fine-accuracy range described above, for sufficiently large  $d$ . Here success is at least  $2/3$  averaged over the uniform-sphere target, and learners retain the state, deterministic-horizon, randomness, and joint and per-seed measurability conventions of Definition 1.1, with a terminal estimate  $V \in \mathbb{R}^d$  depending only on the terminal state, stopping index, and fresh randomness. An exact-observation learner generates the prescribed independent uniform noise inside each current-pair transition and simulates the noisy learner with the same states and horizon. For completed rules, the noisy pair law has a density with respect to  $\lambda_1$ , so the Borel-version and seed-conditioning argument of Section 5 applies before this simulation. On  $\|V - S\| \leq e \leq 1/20$ , normalizing  $V$  gives angular error at most  $\arcsin e \leq 2e$ ; assign any unit output when  $V = 0$ . Theorem 1.2 at accuracy  $2e$  therefore gives  $T \geq c_A d \log(1/(2e)) = \Omega_A(dr \log d)$ .

<!-- page 5 -->

<span id="page-4-0"></span>

## 1.2 Why the precision scale is natural

With real registers, the classical Kaczmarz projection step [7], in the form stated by Strohmer and Vershynin [16, Algorithm 1], gives a simple benchmark. Starting with  $z_0 = 0$ , use

$$z_t = z_{t-1} + \frac{y_t - \langle x_t, z_{t-1} \rangle}{\|x_t\|^2} x_t \quad (x_t \neq 0), \quad (1)$$

and set  $z_t = z_{t-1}$  on the Gaussian-null event  $x_t = 0$ . For  $u_t = x_t/\|x_t\|$ , the error is multiplied by  $I - u_t u_t^\top$ . The direction  $u_t$  is fresh and uniform on the sphere, so  $\mathbb{E}(u_t u_t^\top) = I_d/d$ . Conditional on the previous error,

$$\mathbb{E}(\|z_t - s\|^2 \mid z_{t-1}) = (1 - 1/d) \|z_{t-1} - s\|^2.$$

Induction gives

$$\mathbb{E} \|z_t - s\|^2 = (1 - 1/d)^t. \quad (2)$$

This calculation explains the scale  $d \log(1/\epsilon)$  for fresh isotropic observations. Strohmer and Vershynin's theorem concerns norm-weighted sampling from a fixed finite matrix; the equality above is the separate symmetry calculation for this stream. The displayed update stores real scalars and supplies no finite-bit upper bound.

<span id="page-4-1"></span>

## 1.3 A backward proof under the original prior

Conditioning the uniform prior on one raw exact observation almost surely confines the signal to a hyperplane section of the sphere. That conditional law is singular relative to the original spherical measure. We instead keep the original prior fixed and study the probability of future success from a prescribed state.

Start the learner at a chosen state and index, whether or not the state was reached in an actual run. Let  $h(s)$  be its success probability with signal  $s$ , using fresh future samples. For a closed Euclidean ball  $B(z, r)$ , our invariant is

<span id="page-4-2"></span>
$$\int_{B(z, r)} h d\sigma_d \leq (Rr)^{(d-1)/2} \quad (z \in S^{d-1}, r > 0). \quad (3)$$

The number  $R$  bounds the concentration of successful signals; it is not a radius supporting a posterior. A terminal output rule has  $R = \epsilon$ . Moving backward across a block of order  $d$  observations multiplies  $R$  by at most a constant for fixed  $M/d^2$ . Constant average success requires  $R$  bounded below, so reaching it from  $\epsilon$  takes order  $\log(1/\epsilon)$  blocks.

The bound at every radius makes this iteration close. Restrict  $h d\sigma_d$  to a ball  $B(z, r)$ , without conditioning on reaching a state or dividing by the restricted mass. This finite measure has an ambient ball bound  $H t^\beta$ , with  $\beta = (d - 1)/2$  and  $H$  controlled by  $R^\beta$ . The general projection estimate in Section 3 gives the joint law of a Gaussian matrix and its exact labels an  $L^q$  density whose norm is bounded by

$$e^{Cd} H r^{\beta - m(1-1/q)}$$

for a block of  $m \leq q$  rows, where  $q$  is proportional to  $d$ . The density loses a radius power. The volume of the common projected ellipsoid is at most  $e^{Cd} r^m$ , and its power  $1 - 1/q$  restores exactly that loss in Hölder's inequality.

The geometric step controls inverse distances to affine spans, hence an inverse Gram determinant. Local growth and inverse-distance averaging belong to the classical projection methods represented by Mattila [8, Lemma 5.1 and Theorem 5.4]; the independent-copy expansion and successive

<!-- page 6 -->

orthogonalization have a closer regression predecessor in [12, Section 7, Lemma 12]. We derive the exact multirow density and its quantitative bounds here. Its finite-measure formulation does not require a density relative to spherical area.

Section 4 combines the projection and volume bounds with a second application of Hölder on the  $N$  possible destinations. Selection costs  $N^{1/q}$ , so taking the  $(d - 1)/2$ -th root in (3) gives the memory contribution  $\exp(O(\log N/d^2))$ . Section 5 constructs fresh continuation functions, counts only stopping indices within one block, and passes from Borel rules to the full randomized model. Reflection across the span of the observed rows gives the independent constant-accuracy endpoint in Section 6, completing the theorem.

The general projection estimate also applies to a lower-dimensional cube prior on the sphere. That application has its own distributional precision bound; the conclusion throughout the stated accuracy range uses an every-signal guarantee and the separate uniform-sphere endpoint. The appendices give distinct exact-label interfaces, compare coefficient normalizations through one backward bound, and retain a sharper full-data residual estimate.

<span id="page-5-0"></span>

## 2 Local mass of terminal success

At a terminal state, the output law is independent of the unknown signal. A small spherical ball has small uniform mass, and the same is true of the set of signals close to a fixed output. Combining these two facts initializes the bound that will be propagated backward.

Write  $\sigma = \sigma_d$ , and let  $B(z, r)$  denote a closed Euclidean ball in the ambient space of its center. Vector norms are Euclidean, and  $\|A\|_{\text{op}}$  is the Euclidean operator norm. Constants denoted by  $C$  are positive and absolute and may increase between displays. For the main proof set

<span id="page-5-3"></span>
$$n = d - 1, \quad a = \frac{n}{2}, \quad q = \left\lfloor \frac{n}{8} \right\rfloor. \quad (4)$$

We work in sufficiently large dimension that  $q \geq 2$ ,  $q \geq d/16$ , and  $a \geq d/3$ . These are absolute dimension requirements. The real number  $a$  is a local-mass exponent, whereas the integer  $q$  is a projection-moment order.

For  $R > 0$ , say that a measurable  $h : S^{d-1} \rightarrow [0, 1]$  has local mass at scale  $R$  if

<span id="page-5-2"></span>
$$\int_{B(z,r)} h d\sigma \leq (Rr)^a \quad (z \in S^{d-1}, r > 0). \quad (5)$$

The scale is an upper-bound parameter; it is not a support radius.

<span id="page-5-4"></span>**Lemma 2.1** (Spherical balls and terminal outputs). *For  $d \geq 2$ ,  $z \in S^{d-1}$ , and  $r > 0$ ,*

<span id="page-5-1"></span>
$$\sigma_d(B(z, r)) \leq r^{d-1}. \quad (6)$$

*Consequently, if  $Q$  is any probability law on  $S^{d-1}$  independent of the signal and*

$$h(s) = Q\{v : \arccos\langle v, s \rangle \leq \epsilon\},$$

*then  $h$  has local mass at scale  $R = \epsilon$ :*

$$\int_{B(z,r)} h d\sigma_d \leq (\epsilon r)^{(d-1)/2}. \quad (7)$$

<!-- page 7 -->

*Proof.* For  $0 < r \leq 1$ , rotate  $z$  to the north pole and write  $n = d - 1$ . A point of  $S^{d-1} \cap B(z, r)$  has last coordinate at least  $1 - r^2/2 \geq 1/2$ . On the upper hemisphere the surface-area element as a graph over the first  $n$  coordinates is the reciprocal of that last coordinate, hence at most two on this cap. Its projection is contained in the  $n$ -ball of radius  $r$ . The full sphere has area at least twice the volume of the unit  $n$ -ball, since both hemispheres project onto that ball with area element at least one. The ratio is at most  $r^n$ . For  $r > 1$ , the total mass one gives the same inequality.

If the angular distance from a fixed unit output  $v$  is at most  $\epsilon$ , its chordal distance is  $2 \sin(\theta/2) \leq \theta \leq \epsilon$ . Thus the global successful mass for  $v$  is at most  $\epsilon^n$ . Integrating this inequality against  $Q$  gives the same global bound for  $h$ . Independently,  $0 \leq h \leq 1$  and (6) give local mass at most  $r^n$ . Therefore

$$\int_{B(z,r)} h\, d\sigma_d \leq \min\{r^n, \epsilon^n\} \leq (\epsilon r)^{n/2},$$

where the last inequality follows by considering  $r \leq \epsilon$  and  $r \geq \epsilon$ .

The two bounds play different roles:  $r^{d-1}$  controls concentration in a small region, and  $\epsilon^{d-1}$  controls the total successful mass. Their geometric mean has the same exponent in  $r$  and  $\epsilon$ , which is the form preserved by one block.

<span id="page-6-0"></span>

## 3 Exact Gaussian projection

A block of exact equations acts on a localized part of each continuation's successful mass. We prove its projection bound for an arbitrary finite measure with controlled mass in every ambient ball. Keeping the coefficient and support radius visible will expose the cancellation in the block estimate. The same theorem will later apply to a prior supported on a lower-dimensional part of the sphere.

For a positive integer  $m$ , let  $\gamma_m$  be the law of an  $m$ -by- $d$  matrix with independent standard Gaussian entries, and set

$$\lambda_m(dA, dy) = \gamma_m(dA) dy.$$

For a finite nonnegative Borel measure  $\mu$ , let  $\eta_\mu$  be the image of  $\gamma_m(dA)\mu(ds)$  under  $(A, s) \mapsto (A, As)$ . The matrix remains part of the observed data; no normalization of  $\mu$  is made. The integer  $m$  counts rows, while  $p$  below is a density moment order. Write  $v_m$  for the unit  $m$ -ball volume. For a closed support ball  $B(z, R)$ , define

<span id="page-6-3"></span>
$$\mathcal{E}_{z,R} = \{(A, y) : y \in Az + AB(0, R)\} \subseteq \mathcal{S}_{z,R} = \{(A, y) : \|y - Az\| \leq R\|A\|_{\text{op}}\}. \quad (8)$$

The exact image is carried by  $\mathcal{E}_{z,R}$ . This set is Borel: it is the zero set of the continuous function  $(A, y) \mapsto \min_{\|v\| \leq R} \|y - Az - Av\|$ . Changing  $(A, y)$  changes this minimum by at most  $\|y - y'\| + \|A - A'\|_{\text{op}}(\|z\| + R)$ .

In this section H is a local-mass coefficient and R is the geometric radius of a supporting ball.

<span id="page-6-1"></span>This use of R is separate from the propagated scale in (5).

**Theorem 3.1** (Exact projection density from an ambient ball bound). *Let  $d, m \geq 1$  and  $p \geq 2$  be integers, and let  $\beta > m + p - 2$ ,  $H, R > 0$ , and  $z \in \mathbb{R}^d$ . Suppose that  $\mu$  is a finite nonnegative Borel measure supported on  $B(z, R)$  and satisfying*

<span id="page-6-2"></span>
$$\mu(B(x, r)) \leq Hr^\beta \quad (x \in \mathbb{R}^d, r > 0). \quad (9)$$

For 
$$0 \leq j \leq p - 2$$
, put

$$J_j = 1 + 3^j 2^\beta \frac{m}{\beta - j - m},$$

<!-- page 8 -->

and define

<span id="page-7-4"></span>B = (2π) −m(p−1)/(2p)HRβ−m(1−1/p)   p Y−2 Jj   1/p . (10)

Then ηµ has a nonnegative jointly Borel density F with respect to λm, which can be chosen to vanish outside Ez,R, and

<span id="page-7-6"></span>
$$\|F\|_{L^p(\lambda_m)} \leq \mathcal{B}. \quad (11)$$

Projection loses  $m(1 - 1/p)$  powers of the support radius. The volume of the projected ball will restore exactly this power. We prove the theorem by controlling inverse affine distances, expanding a smoothed density moment, and then removing the smoothing on matrix–label space. The independent-copy moment and successive orthogonalization have a close predecessor in the noisy regression analysis of [12, Section 7, Lemma 12]. That result treats a one-row noisy interval under a global  $L^2$  density condition; here the input is local growth, and the output concerns several rows and exact labels.

<span id="page-7-0"></span>

## 3.1 Affine distances and the Gram determinant

<span id="page-7-5"></span>**Proposition 3.2** (Affine-distance and Gram bounds). *Under the assumptions of Theorem 3.1, use the factors  $J_j$  defined there. If  $L$  is an affine  $j$ -plane with  $0 \leq j \leq p-2$ , then, for  $0 < t \leq R$ ,*

$$\mu\{s : \text{dist}(s, L) \leq t\} \leq 3^j 2^\beta H R^j t^{\beta-j}, \quad (12)$$
$$\int \text{dist}(s, L)^{-m} d\mu(s) \leq J_j H R^{\beta-m}. \quad (13)$$

<span id="page-7-3"></span><span id="page-7-2"></span>(13)

For a tuple  $(s_1, \dots, s_p)$ , let  $V = [s_2 - s_1, \dots, s_p - s_1]$ . The matrix  $V$  has full column rank for  $\mu^{\otimes p}$ -almost every tuple, and

<span id="page-7-1"></span>
$$\int \det(V^\top V)^{-m/2} d\mu^{\otimes p} \leq H^p R^{\beta p - m(p-1)} \prod_{j=0}^{p-2} J_j. \quad (14)$$

The integrand in (14) may be assigned any value on the null set of rank-deficient tuples.

Proof. The local growth hypothesis is of Frostman type, and inverse-distance averaging is a classical projection method; compare [8, Lemmas 3.5 and 5.1, pp. 230–231 and 236]. Here we retain the coefficient and radius throughout the calculation.

The orthogonal projection of  $B(z, R)$  onto  $L$  lies in a  $j$ -dimensional ball of radius  $R$ . A maximal  $t$ -separated set in that ball is a  $t$ -net and has at most  $(1 + 2R/t)^j \leq (3R/t)^j$  points, by comparing disjoint balls of radius  $t/2$  with the ball of radius  $R + t/2$ . When  $j = 0$ , use its single point. Every point of  $B(z, R)$  at distance at most  $t$  from  $L$  is within  $2t$  of a net point. Applying (9) to these ambient balls proves (12). Since  $\beta - j > 0$ , letting  $t \downarrow 0$  also gives  $\mu(L) = 0$ .

The total mass is at most  $HR^\beta$ . Integrating the elementary identity for an inverse power up to radius  $R$ , and using Tonelli's theorem, gives

$$\int \operatorname{dist}(s, L)^{-m} d\mu(s) \leq R^{-m} \mu(\mathbb{R}^d) + m \int_0^R t^{-m-1} \mu\{s : \operatorname{dist}(s, L) \leq t\} dt$$

$$\leq \left(1 + 3^j 2^{\beta} \frac{m}{\beta - j - m}\right) H R^{\beta-m}.$$

<!-- page 9 -->

If  $p - 1 > d$ , then  $d \leq p - 2$ ; applying the tube estimate to  $L = \mathbb{R}^d$  and letting  $t \downarrow 0$  shows that  $\mu = 0$ . The Gram conclusion is then immediate. Otherwise, the nullity of affine planes of dimensions at most  $p - 2$  shows by successive integration that  $s_i$  lies outside  $\text{aff}(s_1, \dots, s_{i-1})$  for almost every tuple and every  $2 \leq i \leq p$ . Hence  $V$  has full column rank almost everywhere. Gram–Schmidt orthogonalization gives, on this set,

$$\det(V^\top V)^{-m/2} = \prod_{i=2}^p \text{dist}(s_i, \text{aff}(s_1, \dots, s_{i-1}))^{-m}.$$

The product of the corresponding positive heights is  $(p - 1)!$  times the  $(p - 1)$ -simplex volume. Related simplex-volume factors occur in Drury’s affine-plane Jacobian [2, Lemma 1, pp. 497–498]; its normalization and exponent differ from this Gaussian calculation.

Integrate first in  $s_p$ , then in  $s_{p-1}$ , and continue down to  $s_2$ . At the  $s_i$  step the preceding affine span has dimension  $i - 2$  almost everywhere, so (13) contributes  $J_{i-2} H R^{\beta-m}$ . The final  $s_1$  integral contributes at most  $H R^\beta$ . All integrands are nonnegative, and Tonelli’s theorem therefore justifies this order and proves (14).  $\square$ 

<span id="page-8-0"></span>

### 3.2 Smoothing and exact labels

Let  $\phi_\delta$  be the  $N(0, \delta^2 I_m)$  density on  $\mathbb{R}^m$ . We first record the Gaussian identity for all tuples, including rank-deficient ones.

**Lemma 3.3** (Gaussian difference identity). *Let  $d, m \geq 1$  and  $k \geq 2$  be integers, let  $\delta > 0$ , and let  $t_1, \dots, t_k \in \mathbb{R}^d$ . Put  $D = [t_2 - t_1, \dots, t_k - t_1]$ . If  $A$  has law  $\gamma_m$ , then*

$$\begin{aligned} \mathbb{E}_A \int_{\mathbb{R}^m} \prod_{i=1}^k \phi_\delta(y - At_i) dy &= (2\pi)^{-m(k-1)/2} \\ &\times \det(D^\top D + \delta^2(I_{k-1} + \mathbf{1}\mathbf{1}^\top))^{-m/2}. \end{aligned} \tag{15}$$

<span id="page-8-1"></span>*If  $D$  has full column rank, the right side is at most  $(2\pi)^{-m(k-1)/2} \det(D^\top D)^{-m/2}$ .*

*Proof.* Let  $\eta_1, \dots, \eta_k$  be independent  $N(0, \delta^2 I_m)$  vectors. For fixed  $A$ , integrating the product over the common location  $y$  gives the density at zero of the  $k - 1$  differences

$$(At_i + \eta_i) - (At_1 + \eta_1), \quad 2 \leq i \leq k.$$

Indeed, the linear change from  $k$  vectors to the first vector and these differences has determinant one. After averaging over  $A$ , each of the  $m$  rows is a centered Gaussian difference vector with covariance

$$D^\top D + \delta^2(I_{k-1} + \mathbf{1}\mathbf{1}^\top).$$

The  $m$  row vectors are independent. Evaluating their joint density at zero gives (15). For fixed  $\delta > 0$ , the conditional difference densities are continuous and bounded uniformly in  $A$ , so their averaged value at zero equals the value of the averaged density. The covariance is positive definite even when  $D$  is rank deficient.

If  $G = D^\top D$  is positive definite and  $B$  is positive semidefinite, then  $\det(G + B) = \det G \det(I + G^{-1/2} B G^{-1/2}) \geq \det G$ . Apply this with  $B = \delta^2(I + \mathbf{1}\mathbf{1}^\top)$ .  $\square$ 

<!-- page 10 -->

<span id="page-9-0"></span>**Lemma 3.4** (Gaussian smoothing with the full mass factor). *Under the assumptions of Theorem 3.1, use the scale  $\mathcal{B}$  from (10). Let  $\phi_\delta$  be the  $N(0, \delta^2 I_m)$  density and put*

<span id="page-9-2"></span>
$$F_\delta(A, y) = \int \phi_\delta(y - As) d\mu(s), \quad \delta > 0.$$

*Then  $F_\delta$  is jointly Borel, and, with  $V = [s_2 - s_1, \dots, s_p - s_1]$ ,*

$$\begin{aligned} \int F_\delta^p d\lambda_m &= (2\pi)^{-m(p-1)/2} \int \det(V^\top V + \delta^2(I_{p-1} + \mathbf{1}\mathbf{1}^\top))^{-m/2} d\mu^{\otimes p} \\ &\leq \mathcal{B}^p. \end{aligned} \quad (16)$$

*Proof.* The defining integrand is nonnegative and Borel, so its parameter integral is Borel. Expand the  $p$ th power and use Tonelli's theorem. The general Gaussian difference identity (15), with  $k = p$ ,  $m$  rows, and the tuple  $s_1, \dots, s_p$ , gives the displayed equality. In particular the common first noise contributes  $\delta^2 \mathbf{1}\mathbf{1}^\top$ , and the prefactor is  $(2\pi)^{-m(p-1)/2}$ .

On the full-rank tuples of Proposition 3.2, adding the positive definite noise covariance can only increase the determinant. Indeed, for positive definite  $G$  and positive semidefinite  $Q$ ,  $\det(G + Q) = \det(G) \det(I + G^{-1/2} Q G^{-1/2}) \geq \det(G)$ . The rank-deficient tuples have product measure zero. The bound now follows from (14) and the definition of  $\mathcal{B}$ .  $\square$ 

To pass from the uniform moment bound to exact observations, we use the following compact-test form of  $L^p$  duality.

<span id="page-9-1"></span>**Lemma 3.5** (A density from compactly supported tests). *Let  $E$  be a Euclidean space, let  $\lambda$  be a locally finite, sigma-finite Borel measure on  $E$ , and let  $\eta$  be a finite nonnegative Borel measure on  $E$ . Suppose  $p > 1$ ,  $U \geq 0$ , and*

$$\left| \int \psi d\eta \right| \leq U \|\psi\|_{L^{p/(p-1)}(\lambda)} \quad \text{for every real } \psi \in C_c(E).$$

*Then  $\eta = f\lambda$  for a nonnegative  $f \in L^p(\lambda)$  with  $\|f\|_p \leq U$ .*

*Proof.* The locally finite Borel measures here have Radon extensions [13, Corollary 2.11]; on Euclidean space these are the completions of the Borel measures. On the completion of  $\lambda$ , the space  $C_c(E)$  is dense in  $L^{p/(p-1)}(\lambda)$  [4, Proposition 416I]. The assumed functional extends by continuity to that space. Real  $L^p$  duality [3, Theorem 244K] gives a representing  $f \in L^p(\lambda)$  of norm at most  $U$ .

Choose a Borel representative of  $f$  [3, Section 241B(k)]. Hölder makes  $f^+\lambda$  and  $f^-\lambda$  finite on compact sets. Their Radon extensions obey

$$\int \psi d(f^+\lambda) = \int \psi d(\eta + f^-\lambda) \quad (\psi \in C_c(E)).$$

Radon measures are determined by these tests [4, Proposition 416E(b)]. The two measures therefore agree. Evaluating on the Borel set where  $f < 0$  gives  $f^-\lambda = 0$ , and then  $\eta = f\lambda$ .  $\square$ 

*Proof of Theorem 3.1.* For a real  $\psi \in C_c(\mathbb{R}^{md} \times \mathbb{R}^m)$ , let  $Z \sim N(0, I_m)$  be independent. Then

$$\int \psi F_\delta d\lambda_m = \int \mathbb{E}_Z \psi(A, As + \delta Z) d\gamma_m(A) d\mu(s) \longrightarrow \int \psi d\eta_\mu$$

by bounded convergence, since  $\mu$  is finite. Hölder's inequality and Lemma 3.4 bound the limiting functional by  $\mathcal{B} \|\psi\|_{L^{p/(p-1)}(\lambda_m)}$ . The measure  $\lambda_m$  is locally finite and  $\sigma$ -finite Borel, and  $\eta_\mu$  is finite nonnegative Borel. Applying Lemma 3.5 with  $U = \mathcal{B}$  gives (11). Choose a Borel representative and multiply it by the indicator of  $\mathcal{E}_{z,R}$ . The image measure is supported on the Borel set  $\mathcal{E}_{z,R}$ , so its nonnegative density vanishes almost everywhere outside that set.  $\square$ 

<!-- page 11 -->

**Corollary 3.6** (Normalized exact projection). *Use the parameters in (4), and let  $1 \leq m \leq q$ . Let  $\nu$  be a finite nonnegative Borel measure of mass at most one, supported on the unit ball in  $\mathbb{R}^d$ , such that*

$$\nu(B(t, \rho)) \leq \rho^a \quad (t \in \text{supp } \nu, \rho > 0). \quad (17)$$

*The image of  $\gamma_m(dA)\nu(dt)$  under  $(A, t) \mapsto (A, At)$  has a nonnegative jointly Borel density  $f_\nu$  relative to  $\lambda_m$ , and*

$$\|f_\nu\|_{L^q(\lambda_m)} \leq \exp(Cd).$$

<span id="page-10-1"></span>(18)

The constant is independent of ν and m.

*Proof.* The zero measure is immediate. Any ambient ball of radius  $\rho$  with positive mass contains a support point, and is contained in the ball of radius  $2\rho$  about that point. Hence its mass is at most  $(2\rho)^a$ . Apply Theorem 3.1 with  $\beta = a$ ,  $p = q$ ,  $H = 2^a$ , and support radius  $R = 1$ . For  $0 \leq j \leq q - 2$ , the parameters in (4) give

<span id="page-10-2"></span>
$$a - j - m \geq n/2 - 2q + 2 \geq n/4 + 2, \quad \frac{m}{a - j - m} \leq \frac{1}{2}. \quad (19)$$

Thus  $J_j \leq \exp(Cd)$ , and the stated norm bound follows.

<span id="page-10-0"></span>

## 3.3 The common projected support

A density bound alone cannot control a bounded routing function over all label space. We also need a common support of controlled average volume. The exact image ellipsoid supplies it.

<span id="page-10-3"></span>**Lemma 3.7** (Exact projected volume, including short blocks). *Let  $1 \leq m \leq d$ ,  $z \in \mathbb{R}^d$ , and  $R > 0$ . Use the Borel set  $\mathcal{E}_{z,R}$  from (8). There is an absolute  $C_E \geq 1$  such that, for a standard Gaussian  $m$ -by- $d$  matrix,*

$$\begin{aligned}\lambda_m(\mathcal{E}_{z,R}) &= v_m R^m \mathbb{E}_A \sqrt{\det(AA^\top)} \\&\leq v_m R^m d^{m/2} \leq R^m (2\pi ed/m)^{m/2} \leq C_E^d R^m.\end{aligned}\quad (20)$$

*Every density of the exact image of a measure supported on  $B(z, R)$  vanishes almost everywhere outside  $\mathcal{E}_{z,R}$ .*

*Proof.* The image measure is carried by  $\mathcal{E}_{z,R}$ , which proves the support assertion.

Almost surely  $A$  has full row rank. In singular-value coordinates,  $AB(0, R)$  is an ellipsoid whose semiaxes are  $R$  times the  $m$  singular values of  $A$ . Its volume is therefore exactly  $v_m R^m \sqrt{\det(AA^\top)}$ . Hadamard's inequality bounds the square root by the product of the row norms: Gram–Schmidt replaces each row norm by the length of its component perpendicular to the preceding rows, which can only decrease it. Those rows are independent and each has expected norm at most  $\sqrt{\mathbb{E}\|a_i\|^2} = \sqrt{d}$ , giving the first inequality. Also

$$(2\pi)^{m/2} = \int_{\mathbb{R}^m} e^{-\|y\|^2/2} dy \geq e^{-m/2} v_m m^{m/2},$$

To see uniformity for short blocks, put  $t = m/d \in (0, 1]$ . Since  $t \log(1/t) \leq 1/e$ ,

$$\frac{1}{d} \log\left((2\pi ed/m)^{m/2}\right) = \frac{t}{2} \log(2\pi e) + \frac{t}{2} \log(1/t) \leq \frac{1}{2} \log(2\pi e) + \frac{1}{2e}.$$

which proves  $v_m \leq (2\pi e/m)^{m/2}$ .

<!-- page 12 -->

This supplies an absolute  $C_E$  in (20). For any full-block choice  $m = p$  with  $d/16 \leq p \leq d$ , one can instead use  $d/p \leq 16$  directly to obtain

<span id="page-11-4"></span>
$$\lambda_p(\mathcal{E}_{z,R}) \leq (\sqrt{32\pi e} R)^p.$$

(21)

<span id="page-11-0"></span>

## 4 One block of arbitrary computation

Fix an incoming state and a block of  $m$  Gaussian rows. Its complete exact data are  $(A, As)$ . Suppose the block routes to one of  $N$  destinations and destination  $j$  has future success function  $h_j(s)$ . We allow the route to use the whole real-valued block and fresh randomness. This is at least as much within-block access as the streaming learner has.

<span id="page-11-3"></span>**Lemma 4.1** (Backward block bound). *Let  $1 \leq m \leq q$  and  $N \geq 1$ . Suppose the measurable functions  $h_1, \dots, h_N : S^{d-1} \rightarrow [0, 1]$  have local mass at a common scale  $R > 0$ , as in (5). Let  $g_j : \mathbb{R}^{m \times d} \times \mathbb{R}^m \rightarrow [0, 1]$  be Borel routing probabilities with  $\sum_{j=1}^N g_j \leq 1$ , and define*

$$h(s) = \sum_{i=1}^N h_j(s) \int g_j(A, As) d\gamma_m(A).$$

Then, for every  $z \in S^{d-1}$  and  $r > 0$ ,

<span id="page-11-2"></span><span id="page-11-1"></span>
$$\int_{B(z,r)} h d\sigma \leq \exp(Cd) N^{1/q} (Rr)^a.$$

(22)

Equivalently, h has local mass at scale

$$R' = R \exp(Cd/a) N^{1/(aq)}. \quad (23)$$
*Proof.* Fix  $z \in S^{d-1}$  and  $r > 0$ , and let  $\mu_j = \mathbf{1}_{B(z,r)} h_j \sigma$ . This is a finite Borel measure supported on  $B(z,r)$ . If an ambient ball  $B(x,t)$  has positive  $\mu_j$ -mass, choose a point of its intersection with the sphere. The intersection is contained in a sphere-centered ball of radius  $2t$ . The local bound therefore gives

$$\mu_j(B(x, t)) \leq (2Rt)^a \quad (x \in \mathbb{R}^d, t > 0).$$

Apply Theorem 3.1 with exponent  $\beta = a$ , moment order  $p = q$ , coefficient  $H = (2R)^a$ , and support radius  $r$ . The margin (19) shows that every  $J_\ell \leq \exp(Cd)$  for  $0 \leq \ell \leq q - 2$ . Absorbing  $2^a$ , we obtain exact joint densities  $f_j$ , all supported on  $\mathcal{E}_{z,r}$ , with

$$\|f_j\|_{L^q(\lambda_m)} \leq \exp(Cd) R^a r^{a-m(1-1/q)}.$$

These represent unnormalized successful mass, not posteriors conditioned on a reached state.

Put  $q' = q/(q-1)$ . The exact image-measure identity and two applications of Hölder give

$$\begin{aligned} \int_{B(z,r)} h \, d\sigma &= \sum_j \int_{\mathcal{E}_{z,r}} f_j g_j \, d\lambda_m \\ &\leq \exp(Cd) R^a r^{a-m(1-1/q)} \sum_j \left( \int_{\mathcal{E}_{z,r}} g_j^{q'} \, d\lambda_m \right)^{1/q'} \\ &\leq \exp(Cd) R^a r^{a-m(1-1/q)} N^{1/q} \left( \int_{\mathcal{E}_{z,r}} \sum_j g_j^{q'} \, d\lambda_m \right)^{1/q'}. \end{aligned}$$

<!-- page 13 -->

The first inequality acts on matrix-label space; the second acts on the finite set of destinations. Since  $0 \leq g_j \leq 1$  and  $\sum_j g_j \leq 1$ , the last integral is at most

$$\lambda_m(\mathcal{E}_{z,r}) \leq C_{\text{E}}^d r^m$$

by Lemma 3.7. Multiplication by its  $1/q' = 1 - 1/q$  power restores the radius exponent:

$$r^{a-m(1-1/q)}(r^m)^{1-1/q} = r^a.$$

Absorbing the absolute exponential factor proves (22), and taking the  $a$ -th root gives (23).  $\square$ 

The localization radius does not change the scale: its loss in the density bound cancels its gain in the projected volume. Only the absolute density and volume constants, and the finite choice of destinations, contribute to the update. Figure 1 displays this cancellation.

![](MEMORY_AND_PRECISION_IN_NOISELESS_GAUSSIAN_REGRESSION_images/_page_12_Diagram_553.jpeg)

<span id="page-12-0"></span>

Figure 1: The backward block estimate separates the exact projection density from its common support volume. Hölder combines their radius powers to recover  $r^a$ , while the routing constraint charges  $N^{1/q}$  for the number of destinations. Absolute constants  $C$  may change between bounds.

In particular, if  $\log N \leq d^2$ , then (23) gives  $R' \leq KR$  for an absolute  $K$ : the bounds  $a \geq d/3$  and  $q \geq d/16$  make both terms in  $Cd/a + (\log N)/(aq)$  absolute. This form applies to the local alphabet whenever  $\log((q+2)2^M) \leq d^2$ .

For the local count  $N \leq (m+2)2^M$  that will be proved in the next section, (23) gives

$$\log(R'/R) \leq \frac{Cd}{a} + \frac{M \log 2 + \log(m+2)}{aq} \leq C \left( 1 + \frac{M}{d^2} \right).$$

This is where quadratic memory enters:  $q \asymp d$  divides the logarithm of the number of choices, and  $a \asymp d$  converts mass growth into scale growth.

<!-- page 14 -->

<span id="page-13-0"></span>

## 5 From one block to a finite stream

The block estimate applies to the success function obtained by starting the learner from a specified state. We first construct these fresh continuations and show that a block has only a bounded number of possible destinations. This count will let us propagate the local bound (5) backward through the stream.

For now fix the shared rule seed and suppose that all finite transition and stopping kernels are Borel and defined at every input pair. Future rows and fresh random choices are independent of the past. We take the action at the horizon to be terminal from every state. Section 5.2 justifies these conventions for the full randomized, completed-measurable model of Definition 1.1, without changing its prior expected terminal score.

<span id="page-13-1"></span>

## 5.1 Fresh continuations and local destinations

Write  $Q_t$  for the set of persistent states at sample index  $t$ , with  $|Q_t| \leq 2^M$ . For each terminal state  $w \in Q_k$ , write  $\mathbf{Q}_{k,w}$  for its output probability law on  $S^{d-1}$ ; with the seed fixed, this law depends only on  $k, w$ . Fix a Borel terminal score  $\ell : S^{d-1} \times S^{d-1} \rightarrow [0, 1]$ . Starting from a specified state  $u \in Q_t$  before its sample-free stopping check, define  $h_{t,u}(s)$  to be the expected terminal score  $\mathbb{E}[\ell(s, \hat{s})]$  with signal  $s$  and fresh future samples and randomness. This definition also applies to states the original run never reaches.

A block from index t to index t + m includes the stopping check at its entrance. An active exit is cut before the check at t + m, which the continuation performs. A terminal tag produced by the last transition has already stopped at t + m. These phase conventions use only the state and the index.

<span id="page-13-3"></span>**Lemma 5.1** (The destinations of a block). *For a fixed-seed Borel learner with the state sets, output laws, and phase convention just specified, and the Borel terminal score  $\ell$ , let  $0 \leq t < T$ ,  $u \in Q_t$ , and  $1 \leq m \leq T - t$ . There are an integer*

$$1 \leq N \leq (m + 2)2^M, \quad (24)$$

*Borel routing functions  $g_j : \mathbb{R}^{m \times d} \times \mathbb{R}^m \rightarrow [0, 1]$  with  $\sum_j g_j \leq 1$ , and Borel functions  $h_j : S^{d-1} \rightarrow [0, 1]$  such that, for every  $s \in S^{d-1}$ ,*

<span id="page-13-2"></span>
$$h_{t,u}(s) = \sum_{i=1}^N h_j(s) \int g_j(A, As) d\gamma_m(A). \quad (25)$$

Here  $\gamma_m$  is the law of an  $m$ -by-d standard Gaussian matrix. Each destination is either a terminal state  $w \in Q_k$  at an index  $k \in \{t, \dots, t + m\}$ , with score function

h out k,w(s) = Z Sd−1 ℓ(s, v) Qk,w(dv),

or a continuing state  $w \in Q_{t+m}$  before its stopping check, with score function  $h_{t+m,w}(s)$ . The terminal output law  $\mathbf{Q}_{k,w}$  depends only on its state and index. The value  $g_j(A, b)$  is the probability of destination  $j$  when the block data are  $(A, b)$ .

*Proof.* The everywhere-defined kernels and the forced terminal action at  $T$  give a finite scored experiment from every specified state. Its score function is Borel in the signal. Indeed, the map  $(s, x) \mapsto (x, \langle x, s \rangle)$  is continuous, and each path probability is a finite product of Borel coordinate probabilities. Summing over the finitely many paths and integrating against the fixed laws of future

<!-- page 15 -->

rows preserves Borel measurability. The same argument applied to  $\ell(s, v)$  and each fixed output law shows that  $h_{k,w}^{\text{out}}$  is Borel. The integration fact follows first for indicators of rectangles and then for nonnegative Borel functions by the monotone class theorem and monotone convergence; see also the composition of kernels in [5, Section 2.3].

Pre-generate all  $m$  rows of the block, including those after an early stop. At each  $k = t, \dots, t + m - 1$ , perform the sample-free stopping check and, if still active, process the next pair through the transition to  $k + 1$ . A terminal tag from that transition stops at  $k + 1$ . An active exit from the final transition is passed to the continuation before the stopping check at  $t + m$ , so that check is performed exactly once. If  $t + m = T$ , the continuation performs the forced terminal action.

A terminal destination records its local stopping offset  $i \in \{0, \dots, m\}$  and its terminal state in  $Q_{t+i}$ . The offset  $i = 0$  includes an immediate stop, and  $i = m$  can arise from the last transition. A transition tag and a sample-free stop at the same state and index have the same output law, so their outcomes can be merged. Continuing destinations form one additional copy of  $Q_{t+m}$ , distinguished from the terminal destinations at that index. Consequently the number of destinations is at most

$$\sum_{i=0}^m |Q_{t+i}| + |Q_{t+m}| \leq (m + 2)2^M.$$

The block's entrance index is fixed, so local offsets determine all absolute stopping indices; the count has no factor depending on  $T$ .

For arbitrary data  $(A, b)$ , each destination probability  $g_j(A, b)$  is a finite sum over paths of products of Borel coordinate probabilities. It is therefore Borel. The probabilities are nonnegative and sum to one when all destinations are included. A path that stops early is simply independent of the unused rows. After a continuing destination is fixed, independent future rows and fresh choices give its prescribed continuation score. After a terminal destination is fixed, the prescribed output law gives its terminal score. Conditioning first on the block data and then on its destination proves (25). Because the kernels are defined everywhere, this equality holds for every signal and every starting state, rather than only at states reached by the original run.  $\square$ 

The angular and chordal success scores are, respectively,

$$\ell(s, v) = \mathbf{1}_{\{\arg\cos(s, v) \leq \epsilon\}}, \quad \ell(s, v) = \mathbf{1}_{\{\|s - v\| \leq \epsilon\}}.$$

Both are Borel. The backward induction below uses the angular score.

<span id="page-14-0"></span>

## 5.2 Borel versions and the original randomized experiment

The fresh continuations require kernels defined even at inputs and states absent from the original run. The model permits transition coordinates measurable in a completed sigma field. Under a dominated fresh-pair law, these coordinates admit everywhere-defined Borel versions that preserve the prior experiment. The following statement keeps the prior general for the later cube application.

<span id="page-14-2"></span>**Lemma 5.2** (Borel versions under a dominated sample law). *Let  $d \geq 2$ , let  $\pi$  be a Borel probability measure on  $S^{d-1}$ , and let  $X \sim \gamma_1 = N(0, I_d)$  be independent of  $S \sim \pi$ . Suppose that*

<span id="page-14-1"></span>
$$\mathcal{L}(X, \langle X, S \rangle) \ll \lambda, \quad \lambda(dx, dy) = \gamma_1(dx) dy \quad (26)$$

*on  $\mathbb{R}^d \times \mathbb{R}$ . Fix an integer horizon  $T \geq 0$  and finite state sets at every sample index. For each state and index, suppose every coordinate of the finite vector of transition and stopping probabilities is measurable in the  $\lambda$ -completion of the Borel sigma field. A terminal output law is a Borel probability*

<!-- page 16 -->

measure on  $S^{d-1}$  indexed only by its terminal state and stopping index. Decisions made without a new sample also depend only on the state and index.

There are everywhere-defined Borel transition and stopping kernels, with the same state sets and terminal output laws, whose  $\pi$ -prior joint law of the signal, state path, stopping index and output is the same as for the original rules. The domination (26) holds when  $\pi = \sigma$  is uniform spherical probability, for every  $d \geq 2$ .

*Proof.* We first construct versions for a fixed set of rules. If  $f : \mathbb{R}^d \times \mathbb{R} \rightarrow [0, 1]$  is measurable in the  $\lambda$ -completion, each dyadic superlevel set  $\{f \geq k2^{-n}\}$ ,  $1 \leq k \leq 2^n$ , agrees with a Borel set outside a Borel  $\lambda$ -null set, by the description of completion in Tao [17, Exercise 1.4.26]. Replace these superlevel sets by their Borel representatives in

$$f_n = 2^{-n} \sum_{k=1}^{2^n} \mathbf{1}_{\{f \geq k2^{-n}\}}.$$

The resulting Borel functions have a Borel lim sup equal to  $f$  outside the union of the countably many null sets, since  $f_n \rightarrow f$ . Thus each coordinate of each finite kernel has a Borel version. For one state and index, choose all of its coordinate versions simultaneously. The Borel set on which the resulting vector is not nonnegative with sum one is null; on this set replace the vector by a fixed point mass. The result is a Borel probability vector at every sample pair. There are finitely many coordinates, states and indices, so one Borel  $\lambda$ -null set  $Z$  contains every pair where any coordinate was changed. Sample-free decisions and terminal output laws require no such modification.

Pre-generate all  $T$  input rows, including rows after an early stop. Every pair  $(X_t, \langle X_t, S \rangle)$  has the marginal law in (26), so

$$\mathbb{P}\{(X_t, \langle X_t, S \rangle) \in Z\} = 0.$$

For a state  $u$  chosen from earlier observations, the event that the learner is in  $u$  before sample  $t$  and this pair lies in  $Z$  is a subset of the displayed null event. We do not need a density for a sample conditioned on a particular state. A finite union over  $t$  shows that no changed pair is visited almost surely. Couple the original and modified finite choices by the same uniform random numbers. Starting from the same initial state, induction makes their states and stopping decisions equal almost surely. At an equal terminal state and index the output laws are identical, so use their diagonal coupling. This proves the asserted joint-law equality. When  $T = 0$  there is no sample pair to modify and the same conclusion is immediate.

It remains to check the spherical prior. Conditional on a nonzero  $X = x$ , rotate coordinates so that  $x/\|x\|$  is the first coordinate vector. Write a uniform sphere point as  $G/\|G\|$  for a standard Gaussian vector  $G = (G_1, G_{\perp})$ . When  $d \geq 2$ ,  $R = \|G_{\perp}\| > 0$  almost surely and is independent of  $G_1$ . For each fixed  $R > 0$ , the map

$$g \mapsto \frac{g}{\sqrt{g^2 + R^2}}$$

is a smooth strictly increasing bijection from  $\mathbb{R}$  to  $(-1, 1)$  with nonzero derivative. The image of the Gaussian law of  $G_1$  therefore has a Lebesgue density. Mixing over  $R$  and then multiplying by  $\|x\|$  shows that  $\langle x, S \rangle$  is absolutely continuous for every  $x \neq 0$ . The point  $x = 0$  has  $\gamma_1$ -measure zero. Fubini's theorem applied to the sections of a  $\lambda$ -null Borel set now proves (26).  $\square$ 

The equality in Lemma 5.2 concerns the experiment under the chosen prior. It need not preserve behavior at every exceptional individual signal. In particular, an every-signal success premise will be averaged over the prior before versions are chosen.

We now return to the model's original jointly measurable randomized experiment. Fix any Borel prior  $\pi$  satisfying (26), and draw the signal from  $\pi$  independently of the rows and the model's

<!-- page 17 -->

data-independent randomness. The preceding lemma supplies the domination condition for the uniform-sphere prior. Write W for the shared rule seed, taking W constant when no seed is used, and I for its initial state. The observable signal, rows, state path, stopping index, and output take values in standard Borel spaces. For a Borel terminal score ℓ, its original conditional expectation is a measurable function of W and integrates to the mixed expected score. Since (I, W) is jointly independent of the signal and all pre-generated rows, conditional on almost every W = w those inputs retain their joint law and I is independent of them. The dependence allowed between I and W does not affect this conclusion.

Fix such a seed value for which the model's per-seed kernel hypotheses also hold. Lemma 5.2 replaces its completed transition and stopping coordinates by everywhere-defined Borel kernels while preserving the original conditional  $\pi$ -prior law. Keep its terminal output laws. At index  $T$ , force the sample-free action to stop at every state, retaining each prescribed state/index output law. Assign a fixed unit output only where no law was specified, a case absent from original terminating paths. This does not change the original conditional experiment, which already stops by  $T$ . It makes the horizon convention in the continuation construction valid even at states absent from that experiment.

The preceding continuation lemma now applies to this fixed-seed Borel learner with any Borel terminal score ℓ. A numerical score bound uniform over its initial states can be averaged against the conditional law of I. If the bound is also uniform in the fixed seed, the final seed average uses the original conditional expected scores. Borel versions may be chosen separately for each seed; no jointly measurable choice of these replacements is required.

<span id="page-16-0"></span>

## 5.3 The quantitative success bound

We apply the block bound to the fresh continuations just constructed. At every step, all terminal destinations have the original terminal local bound, and all continuing destinations have the inductive bound at that boundary. The following statement records the resulting finite-horizon estimate before we extract the sample lower bound.

<span id="page-16-2"></span>**Proposition 5.3** (Success after a bounded number of samples). *There are absolute constants  $C, d_0 > 0$  with the following property. For  $d \geq d_0$ , every learner in the stated finite-state model with  $M \geq 0$  bits and an integer deterministic horizon  $T \geq 0$  has, for  $S \sim \sigma$  independent of its fresh Gaussian rows,*

<span id="page-16-1"></span>
$$\mathbb{P}\{\arccos\langle \hat{s}, S \rangle \leq \epsilon\} \leq \min \left\{ 1, \left[ 2\epsilon \exp\left( C \left( 1 + \frac{M}{d^2} \right) \left[ \frac{T}{q} \right] \right) \right]^a \right\}, \quad (27)$$
where  $0 < \epsilon \leq 1/10$  and  $a = (d - 1)/2$ ,  $q = \lfloor (d - 1)/8 \rfloor$  as in (4). The probability includes data-independent initialization, the shared seed, and fresh random choices.

*Proof.* Use the angular score in Lemma 5.1. Fix a seed and a prior-preserving Borel replacement as in Section 5.2, with prior  $\sigma$ . If  $T = 0$ , its output is a signal-independent mixture of terminal laws. Lemma 2.1 gives local mass at scale  $\epsilon$ . The radius-two ball about a sphere point covers  $S^{d-1}$ , so total success is at most  $(2\epsilon)^a$ , as required when  $\lceil T/q \rceil = 0$ . We may now suppose  $T \geq 1$ .

Increase the absolute threshold  $d_0$  so that  $q \geq 2$ ,  $q \geq d/16$ , and  $a \geq d/3$ . Partition the  $T$  sample indices into  $B = \lceil T/q \rceil$  consecutive nonempty blocks, each of length at most  $q$ . At the final boundary every continuation is a terminal output function and obeys (5) at scale  $\epsilon$ . Suppose that at the end of one block, all continuing functions obey that bound at a common scale  $R \geq \epsilon$ . Its terminal destinations also obey the bound at scale  $R$ , by Lemma 2.1 and monotonicity in the scale.

<!-- page 18 -->

For a block of length  $m \leq q$ , Lemma 5.1 places every preceding continuation in the form required by Lemma 4.1, with  $N \leq (m+2)2^M \leq (q+2)2^M$ . That block lemma multiplies the scale by at most

$$\exp(C_0 d/a) N^{1/(aq)}$$

for an absolute C0. Its logarithm is at most

$$\frac{C_0 d}{a} + \frac{M \log 2 + \log(q+2)}{aq} \leq C \left( 1 + \frac{M}{d^2} \right) =: \Lambda, \quad (28)$$

where  $d/a \leq 3$ ,  $1/(aq) \leq 48/d^2$ , and  $\log(q+2)/(aq) \leq 48 \log(d+2)/d^2$  allow an absolute  $C$ . Backward induction gives (5) at scale  $R = \epsilon e^{\Lambda B}$  for every initial state. Averaging over the conditional initial-state law preserves this bound, because that law is independent of the signal and rows. Taking the radius-two ball gives total success at most  $(2\epsilon e^{\Lambda B})^a$ , and a probability is also at most one.

By the reduction in Section 5.2, this is a uniform bound on the original conditional success probabilities for almost every seed. Averaging them proves (27); no joint choice of the Borel replacements is used.

<span id="page-17-0"></span>

## 6 Constant accuracy and the main lower bound

Rounding the horizon up to a whole number of blocks loses less than one block. At fine accuracy this loss is negligible. For the remaining accuracies, even an estimator retaining all the data needs a linear number of equations. Reflection across their row span proves this without identifying the full conditional law of the signal.

<span id="page-17-4"></span>**Lemma 6.1** (Reflection with full data). *Let  $d \geq 1$  be an integer and  $T \geq 0$ . Let  $S$  be uniform on  $S^{d-1}$ . Let a matrix  $A$  with  $d$  columns, independent of  $S$ , have row span  $U$  of dimension at most  $T$ . Suppose an output  $\hat{S}$  is drawn from a probability kernel depending only on  $(A, AS)$ . Put  $u = P_U S$  and  $v = (I - P_U)S$ . For an arbitrary output in  $\mathbb{R}^d$  and  $0 < \epsilon < 1$ ,*

<span id="page-17-1"></span>
$$\Pr\{\|\hat{S} - S\| \leq \epsilon\} \leq \frac{1}{2} + \frac{T}{2d(1 - \epsilon^2)}. \quad (29)$$
*More generally, for  $0 < b_0 < 1$  and  $0 \leq \epsilon < \sqrt{1 - b_0}$ ,*

$$\Pr\{\|\hat{S} - S\| \leq \epsilon\} \leq \frac{1}{2} + \frac{1}{2} \Pr\{\|u\|^2 \geq b_0\} \leq \frac{1}{2} + \frac{T}{2b_0d}. \quad (30)$$

<span id="page-17-2"></span>For a unit output one also has

$$\mathbb{E}\langle \hat{S}, v \rangle = 0, \quad \mathbb{E}\langle \hat{S}, S \rangle \leq \mathbb{E}\|u\| \leq \sqrt{T/d}. \quad (31)$$
*Proof.* The projection  $P_U$  is a Borel function of  $A$ , since  $P_U = \lim_{\eta \downarrow 0} A^{\text{T}}(AA^{\text{T}} + \eta I)^{-1} A$ ; for a matrix with no rows it is zero. Conditional on  $A$ , reflection across  $U$  sends  $S = u + v$  to  $u - v$ . It preserves uniform spherical measure and the data  $(A, AS)$ , because  $Av = 0$ , so the output kernel is the same at both signals. If  $\|v\| > \epsilon$ , the reflected signals have distance greater than  $2\epsilon$ ; a fixed estimate can succeed for at most one of them. Averaging the common output kernel over the reflected pair gives success at most one half on this event. On its complement use the bound one. Therefore

<span id="page-17-3"></span>
$$\Pr\{\|\hat{S} - S\| \leq \epsilon\} \leq \frac{1}{2} + \frac{1}{2} \Pr\{\|u\|^2 \geq 1 - \epsilon^2\}.$$

<!-- page 19 -->

## Spherical isotropy and independence of A give

$$\mathbb{E}(\|u\|^2 \mid A) = \frac{\dim U}{d} \leq \frac{T}{d}.$$

Markov's inequality proves (29). The same pairing on the event  $\|u\|^2 < b_0$ , where  $\|v\| > \sqrt{1 - b_0} > e$ , proves (30). For unit outputs, reflection cancels  $\mathbb{E}\langle \hat{S}, v \rangle$ , whereas  $\langle \hat{S}, u \rangle \leq \|u\|$ . Cauchy–Schwarz and the same second-moment identity prove (31).  $\square$ 

For almost every fixed shared seed, use the prior-preserving Borel rules justified in Section 5. Pre-generate all  $T$  Gaussian rows and grant the learner the full matrix and labels. After averaging its signal-independent initial state and fresh choices, its stopped output law is a Borel kernel of those data. Angular error at most  $\epsilon$  implies Euclidean error at most  $\epsilon$ . If  $T \leq d/4$  and  $\epsilon \leq 1/10$ , then (29) gives success probability at most

$$\frac{1}{2} + \frac{1}{8(1 - \epsilon^2)} \leq \frac{62}{99} < \frac{2}{3}.$$

This uniform bound also holds for the original conditional success probabilities and hence for their average over the seed. Thus any learner with the stipulated average success must satisfy

<span id="page-18-0"></span>
$$T > d/4. \quad (32)$$

*Proof of Theorem 1.2.* Fix the finite constant  $A > 0$  in the theorem. Take  $d$  above the absolute threshold in Proposition 5.3, and large enough that  $a \geq 1$  and  $q \geq d/16$ . Put

$$K_A = \exp(C(1 + A)) > 1, \quad L = \log(1/\epsilon), \quad B = \lceil T/q \rceil,$$

where  $C$  is the absolute constant in that proposition. Since  $M \leq Ad^2$  and prior success is at least  $2/3$ ,

Taking the  $a$ th root gives  $\epsilon K_A^B \geq 1/3$ . Since  $B \leq T/q + 1$ ,

$$\frac{2}{3} \leq (2\epsilon K_A^B)^a.$$

$$T \geq q \left( \frac{L - \log 3}{\log K_A} - 1 \right). \quad (33)$$

Let  $H_A = 2(\log 3 + \log K_A)$ . If  $L \geq H_A$ , this gives

$$T \geq \frac{qL}{2 \log K_A} \geq \frac{dL}{32 \log K_A}.$$
If  $L < H_A$ , (32) instead gives  $T > d/4 > dL/(4H_A)$ . Thus the same choice

$$c_A = \min \left\{ \frac{1}{32 \log K_A}, \frac{1}{4H_A} \right\} > 0$$
works uniformly over  $0 < \epsilon \leq 1/10$  and  $M \leq Ad^2$  for this fixed  $A$ . No positive constant uniform as  $A$  tends to infinity is asserted.  $\square$ 

*Proof of Corollary 1.3.* Since  $M(d) = o(d^2)$ , there is a dimension  $d_M$  after which  $M(d) \leq d^2$ . Apply Theorem 1.2 with the numerical choice  $A = 1$  at every  $d \geq d_M$ , so  $K_1 = e^{2C}$  in the preceding proof. Its constant  $c_1$  is absolute, and the eventual dimension threshold may depend on the memory sequence through  $d_M$ . The argument applies separately at every accuracy  $0 < \epsilon(d) \leq 1/10$ , so it requires neither monotonicity of that sequence nor a relation between memory and accuracy.  $\square$ 

<!-- page 20 -->

*Proof of Corollary 1.4.* Average the original fixed-signal experiment over  $S \sim \sigma$  before choosing Borel versions. Its measurability makes the resulting success probability the integral of the fixed-signal success probabilities. A success probability at least  $2/3$  for every signal therefore gives uniform-prior success at least  $2/3$ . Theorem 1.2 and Corollary 1.3 give the corresponding conclusions with their unchanged constants and dimension thresholds. Lemma 5.2 preserves the average used in those arguments even if a version changes behavior at exceptional individual signals.  $\square$ 

<span id="page-19-0"></span>

## 7 Selection on a common data domain

The two applications use the same analytic selection step: several continuation measures are supported on one data domain, and a measurable route chooses among them. The strong density estimate of Theorem 3.1 is sufficient, but a bound for measurable tests already gives the required  $N^{1/p}$  cost.

We state this common step before applying the projection theorem to a lower-dimensional cube prior in Section 8. The later sections examine additional exact-label interfaces and alternative coefficient normalizations; they do not assert a stronger main theorem.

<span id="page-19-4"></span>**Lemma 7.1** (Selection on a common data domain). *Let  $(E, \mathcal{E}, \lambda)$  be a measure space, let  $\mathcal{D} \in \mathcal{E}$  have finite measure, let  $p > 1$ , let  $U \geq 0$ , and let  $N \geq 1$  be an integer. Suppose finite nonnegative measures  $\eta_1, \dots, \eta_N$  are supported on  $\mathcal{D}$ , and that for every measurable  $0 \leq g \leq 1$ ,*

For measurable routes  $g_j \geq 0$  with  $\sum_j g_j \leq 1$ ,

<span id="page-19-2"></span><span id="page-19-1"></span>

| \$\int g d \eta _ j \leq U \left ( \int _ { D } g d \lambda \right ) ^ { 1 - 1 / p } \quad ( 1 \leq j \leq N ) .\$ |      |
|--------------------------------------------------------------------------------------------------------------------|------|
| X N Z gj dηj ≤ N 1/pU λ(D) 1−1/p                                                                                   | (35) |

*A sufficient condition for (34) is  $\eta_j = f_j \lambda$ , where  $f_j \geq 0$  vanishes outside  $\mathcal{D}$  and  $\|f_j\|_{L^p(\lambda)} \leq U$ .*

In particular, if  $r > 0$ ,  $m, \beta \in \mathbb{R}$ , and positive constants  $H, V, L$  satisfy

$$U \leq H L r^{\beta - m(1 - 1/p)}, \quad \lambda(\mathcal{D}) \leq V r^m,$$

## then the right side of (35) is at most

<span id="page-19-3"></span>
$$N^{1/p} H V^{1-1/p} L r^\beta. \quad (36)$$

| Proof. Each \$g _ j\$ lies in [0,1]. Put \$b _ j = \int _ D g _ j d \lambda\$. Equation (34) and Hölder on the finite index set give |                       |                        |        |
|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------|------------------------|--------|
| Z gj j X                                                                                                                             | dηj ≤ U j X b j 1−1/p | ≤ UN1/p   j X bj   | 1 −1/p |

Since  $\sum_j g_j \leq 1$ , we have  $\sum_j b_j \leq \lambda(\mathcal{D})$ , proving (35). Under the density condition, Hölder gives

$$\int g d\eta_j \leq U \left( \int_{\mathcal{D}} g^{p/(p-1)} d\lambda \right)^{1-1/p} \leq U \left( \int_{\mathcal{D}} g d\lambda \right)^{1-1/p},$$
because  $0 \leq g \leq 1$ . Finally the powers of  $r$  in the two assumed bounds add to  $\beta$ , giving (36).  $\square$ 

The test formulation accommodates a direct open-set limit even when one chooses not to infer a strong  $L^p$  density from that limit. The density formulation applies to the other passages. In both cases, the reference measure and the common support must be the ones specified by the corresponding projection estimate.

<!-- page 21 -->

<span id="page-20-0"></span>

## 8 A paired-coordinate cube application

The exact-density theorem for finite measures also applies to a prior supported on a lower-dimensional subset of the sphere. We illustrate this with a cube embedded by coordinate pairs. Its first coordinates transfer the local mass bound to ambient Euclidean balls, and its Lipschitz bound supplies a common support for the projected labels. These are the hypotheses needed by the general projection and selection estimates.

The resulting success bound concerns the cube prior. It gives a sample lower bound at fine accuracy from cube-average success alone. To cover the remaining accuracies for a learner that succeeds at every unit signal, we use the uniform-sphere endpoint from the main proof.

<span id="page-20-1"></span>

## 8.1 The prior and its terminal mass

Let  $d \geq 16$  be an integer, set  $n = \lfloor d/2 \rfloor$ , and give

$$Q = [-1/2, 1/2]^n$$

Lebesgue probability measure du. The cube has volume one. Define

$$\iota(u) = \frac{1}{\sqrt{n}}(u_1, \dots, u_n, \sqrt{1-u_1^2}, \dots, \sqrt{1-u_n^2}, 0, \dots, 0) \in \mathbb{R}^d, \quad (37)$$

with  $d - 2n$  zero coordinates. Each coordinate pair contributes  $1/n$  to the squared norm, so  $\iota(Q) \subset S^{d-1}$ . The signal prior is  $\iota_{\#} du$ .

Write  $\text{pr} : \mathbb{R}^d \rightarrow \mathbb{R}^n$  for projection onto the first  $n$  coordinates. Then  $\text{pr} \iota(u) = u/\sqrt{n}$ . On  $[-1/2, 1/2]$ , the derivative of  $a \mapsto \sqrt{1 - a^2}$  has absolute value at most  $1/\sqrt{3}$ . The mean value theorem therefore gives

$$\|\iota(u) - \iota(v)\| \leq \frac{2}{\sqrt{n}} \|u - v\| \quad (u, v \in Q). \quad (38)$$
Set

$$\alpha = \frac{n}{4}, \quad \beta = n - \alpha = \frac{3n}{4}, \quad p = \left\lfloor \frac{n}{4} \right\rfloor \geq 2. \quad (39)$$

For  $z \in \mathbb{R}^n$  and  $r > 0$ , abbreviate

<span id="page-20-3"></span><span id="page-20-2"></span>
$$\mathcal{B}(z, r) = Q \cap B_n(z, \sqrt{n} r),$$

where  $B_j(x, t)$  is the closed Euclidean ball in  $\mathbb{R}^j$ . The local bound for a function  $f : Q \rightarrow [0, 1]$  will be

$$\int_{B(z, r)} f(u) du \leq Lr^\beta \quad (z \in \mathbb{R}^n, r > 0). \quad (40)$$
We will propagate the coefficient L backward through the stream.

Fix a terminal state and stopping index, after fixing the independent rule seed. Its output law is independent of the signal. Let  $f_{\text{term}}(u)$  be the probability that this output has angular error at most  $\epsilon$  at  $\iota(u)$ . For a fixed unit output  $\hat{s}$ , angular error at most  $\epsilon$  implies chordal error at most  $\epsilon$ . Projection onto the first coordinates then gives

$$\|u - \sqrt{n} \operatorname{pr} \hat{s}\| \leq \sqrt{n} \epsilon.$$

Let  $\omega_j$  be the volume of the unit ball in  $\mathbb{R}^j$ . The Gaussian integral gives  $\omega_j j^{j/2} \leq (2\pi e)^{j/2}$ : integrate  $e^{-|x|^2/2}$  over the ball of radius  $\sqrt{j}$  and compare with its integral over  $\mathbb{R}^j$ . The successful part of

<!-- page 22 -->

 $\mathcal{B}(z, r)$  lies in two parameter balls, so its volume is at most the smaller of their volumes. With  $C_0 = \sqrt{2\pi e}$ , the terminal success function consequently satisfies

<span id="page-21-4"></span>
$$\int_{\mathcal{B}(z, r)} f_{\text{term}}(u) du \leq C_0^n \min(r, \epsilon)^n \leq C_0^n \epsilon^\alpha r^\beta. \quad (41)$$

The last inequality uses  $\alpha + \beta = n$ ; the same estimate for a random output follows by integration against its signal-independent law.

<span id="page-21-0"></span>

## 8.2 Transferring local mass to the embedded measure

Let  $\gamma_k$  be the law of a  $k$ -by- $d$  matrix with independent standard Gaussian entries, and put

$$\lambda_k(dA, dy) = \gamma_k(dA) dy.$$

The following specialization supplies both the exact density and its common support. A parameter function measurable in the Lebesgue completion can first be replaced by a Borel version under  $du$ , without changing any local integral.

<span id="page-21-3"></span>**Lemma 8.1** (Exact density and a common projected ellipsoid). *Let  $k$  be an integer with  $1 \leq k \leq p$ , and let a Borel function  $f : Q \rightarrow [0, 1]$  satisfy (40) with  $L \geq 0$ . For  $z \in \mathbb{R}^n$  and  $r > 0$ , define the finite joint measure*

<span id="page-21-2"></span>
$$\eta_{f, z, r}(E) = \int \int_{\mathcal{B}(z, r)} \mathbf{1}_E(A, A\iota(u)) f(u) du \gamma_k(dA) \quad (42)$$

for Borel  $E \subseteq \mathbb{R}^{k \times d} \times \mathbb{R}^k$ . There is a universal  $C_2 \geq 1$  such that  $\eta_{f, z, r} = h_{f, z, r} \lambda_k$  for a nonnegative density with

<span id="page-21-1"></span>
$$\|h_{f, z, r}\|_{L^p(\lambda_k)} \leq C_2^m L r^{\beta-k(1-1/p)}. \quad (43)$$

If  $\mathcal{B}(z, r) \neq \emptyset$ , fix any  $u_* \in \mathcal{B}(z, r)$  and set

$$\mathcal{E}_{u_*, r} = \{(A, y) : y \in A\iota(u_*) + AB_d(0, 4r)\}. \quad (44)$$

Every such density, for this same  $z, r, u_*,$  vanishes almost everywhere outside  $\mathcal{E}_{u_*, r}$ , and

$$\lambda_k(\mathcal{E}_{u_*, r}) \leq C_2^n r^k. \quad (45)$$

*Proof.* An empty  $\mathcal{B}(z, r)$  gives the zero measure. Otherwise fix  $u_* \in \mathcal{B}(z, r)$ , and let

$$\mu = \iota_\#(\mathbf{1}_{\mathcal{B}(z, r)} f(u) du).$$

<span id="page-21-5"></span>For any  $x \in \mathbb{R}^d$  and  $t > 0$ , projection onto the first coordinates gives

$$\begin{aligned} \mu(B_d(x, t)) &\leq \int_{\mathcal{B}(\sqrt{n} \text{ pr } x, t)} f(u) du \\ &\leq Lt^\beta. \end{aligned} \quad (46)$$

For  $u \in \mathcal{B}(z, r)$ , the distance from  $u$  to  $u_*$  is at most  $2\sqrt{n}r$ . Thus (38) puts  $\mu$  inside  $B_d(\iota(u_*), 4r)$ .

If  $L = 0$ , (40) applied to a ball containing  $Q$  gives  $f = 0$  almost everywhere, and the zero density suffices. Suppose now that  $L > 0$ . Apply the general finite-measure result Theorem 3.1 with

$$H = L, \quad R = 4r, \quad m = k, \quad \beta = 3n/4, \quad p = \lfloor n/4 \rfloor.$$

<!-- page 23 -->

For its factors  $J_j$ , the required margin and their uniform bounds are

<span id="page-22-2"></span>
$$\beta - j - k \geq \frac{3n}{4} - 2p + 2 \geq \frac{n}{4} + 2, \quad J_j = 1 + 3^j 2^\beta \frac{k}{\beta - j - k} \leq 1 + 3^{n/4} 2^{3n/4} \quad (0 \leq j \leq p-2). \quad (47)$$

In particular  $\beta > k+p-2$ . We use the general parameter range of that theorem, not the specialization to exponents near half the ambient dimension. Its exact norm bound is

$$(2\pi)^{-k(p-1)/(2p)} L(4r)^{\beta-k(1-1/p)} \left( \prod_{j=0}^{p-2} J_j \right)^{1/p}.$$

The first factor is at most one, each  $J_j \leq C^n$ , and  $0 < \beta - k(1-1/p) \leq \beta$ . Absorbing  $4^{\beta-k(1-1/p)} \leq 4^\beta$  into  $C_2^n$  proves (43). This is the density of the exact joint measure (42); no density relative to spherical area is assumed.

The set  $\mathcal{E}_{u_*,r}$  is the exact projected image of the enclosing ball  $B_d(\iota(u_*), 4r)$ . Lemma 3.7 makes this set Borel and gives the asserted common support. The same lemma gives

$$\lambda_k(\mathcal{E}_{u_*,r}) \leq C_E^d(4r)^k \leq C_2^n r^k,$$

after one universal increase of  $C_2$ , since  $d \leq 2n + 1$  and  $k \leq n/4$ . This calculation also covers the zero-density case.  $\square$ 

<span id="page-22-0"></span>

### 8.3 The block bound and the streaming consequence

The power of  $r$  lost in the density norm is restored by the common support volume. Selection then costs only the  $p$ th root of the number of continuations.

<span id="page-22-1"></span>**Corollary 8.2** (A block on the paired-coordinate prior). *Let  $k, N$  be integers with  $1 \leq k \leq p$  and  $N \geq 1$ , and let Borel  $f_1, \dots, f_N : Q \rightarrow [0, 1]$  satisfy (40) with the same  $L \geq 0$ . Suppose Borel functions  $g_v : \mathbb{R}^{k \times d} \times \mathbb{R}^k \rightarrow [0, \infty)$  obey  $\sum_{v=1}^N g_v(A, y) \leq 1$ . Then*

$$F(u) = \mathbb{E}_{A \sim \gamma_k} \sum_{v=1}^N g_v(A, A\iota(u)) f_v(u)$$

satisfies (40) with  $C_3^n N^{1/p} L$  in place of  $L$ , for a universal  $C_3 \geq 1$ .

*Proof.* Fix  $z, r$ . An empty  $\mathcal{B}(z, r)$  is immediate. Otherwise choose the same  $u_* \in \mathcal{B}(z, r)$  for all  $v$ . The exact joint densities from Lemma 8.1 share its region  $\mathcal{E}_{u_*,r}$ . Apply Lemma 7.1 with density norm at most  $C_2^n L r^{\beta-k(1-1/p)}$  and domain measure at most  $C_2^n r^k$ . The image-measure identity and that lemma give

$$\int_{\mathcal{B}(z, r)} F(u) du \leq N^{1/p} C_2^n (C_2^n)^{1-1/p} L r^\beta \leq C_3^n N^{1/p} L r^\beta. \quad (48)$$

The radius powers cancel, and the same  $C_3$  works for every  $1 \leq k \leq p$ .  $\square$ 

To apply this bound to the model's completed-measurable rules, first observe that  $f = 1$  satisfies

$$|\mathcal{B}(z, r)| \leq \min\{1, C_0^n r^n\} \leq C_0^n r^\beta.$$

Take  $k = 1$  in Lemma 8.1 and a parameter ball containing  $Q$ . The fresh pair  $(X, \langle X, \iota(u) \rangle)$ , for  $u \sim du$ , is therefore absolutely continuous relative to  $\gamma_1(dx) dy$ . We may consequently use the seedwise Borel reduction and fresh-state continuations of Section 5.2 under this cube prior. As there, the conditional numerical estimates are averaged using the original measurable experiment; no jointly chosen family of Borel replacements is required.

<!-- page 24 -->

**Proposition 8.3** (Precision bound for the cube prior). *There are universal constants  $D \geq c$ ,  $d_0 \geq 16$ , and  $c > 0$  with the following property. Let  $d \geq d_0$ ,  $M \geq 0$ , and  $T \geq 0$  be integers, with  $M \leq d^2$  and  $0 < \epsilon \leq 1/10$ . Every learner in Definition 1.1 with these memory and sample bounds has angular success probability under  $s = \iota(u)$ ,  $u \sim du$ , at most*

<span id="page-23-0"></span>
$$\min \left\{ 1, D^{n(m+1)} \epsilon^{n/4} \right\}, \quad m = \left\lceil \frac{T}{k_0} \right\rceil, \quad k_0 = \left\lfloor \frac{n}{4} \right\rfloor. \quad (49)$$

*The probability averages over  $u$ , the fresh Gaussian samples, and the learner's randomness. If that same learner has angular success probability at least  $2/3$  for every  $s \in S^{d-1}$ , then*

<span id="page-23-1"></span>
$$T \geq c d \log(1/\epsilon). \quad (50)$$

*Proof.* Use the seedwise convention just established, and first start from any prescribed initial state. For  $T > 0$ , partition the stream into  $m = \lceil T/p \rceil$  consecutive blocks, each of length at most  $p = k_0$ . Lemma 5.1, with angular terminal score and signal  $\iota(u)$ , represents the preceding success function by the exact block formula in Corollary 8.2. For a block of length  $k$ , its Borel routes have at most

$$N \leq (k + 2)2^M \quad (51)$$
destinations. The stopping offsets are local to this block, including an immediate stop; its continuing functions use fresh future samples. These are the same phase and terminal-state conventions as in that lemma.

For  $n \geq 8$ ,  $p \geq n/8$ ,  $d \leq 2n + 1$ , and  $M \leq d^2$ ,

$$\frac{\log N}{p} \leq \frac{d^2 \log 2 + \log(p+2)}{p} \leq C_4 n$$

with a universal  $C_4$ . Choose a universal  $D \geq e$  so that  $D \geq C_0$  and  $C_3^n N^{1/p} \leq D^n$ . The terminal coefficient is  $C_0^n \epsilon^{n/4}$  by (41). Backward induction, applying the block bound and retaining the terminal estimate at earlier stops, gives coefficient

$$L = D^{n(m+1)} \epsilon^{n/4}$$

for every initial state. The ball B(0, 1) contains Q, so this coefficient bounds total cube-average success. For T = 0, the terminal bound gives the same statement with m = 0. All constants are uniform over the seedwise Borel rules and prescribed states. The independent conditional initialization and the averaging of original conditional success probabilities from Section 5.2 therefore prove (49) for the original learner, including every short last block.

Suppose now only that the cube-average success is at least  $2/3$ . Taking natural logarithms in (49) and using  $m \leq T/k_0 + 1$  gives

$$\frac{T}{k_0} \geq \frac{\log(1/\epsilon)}{4 \log D} - 2 - \frac{\log(3/2)}{n \log D}. \quad (52)$$

If  $\log(1/\epsilon) \geq 24 \log D$ , its right side is at least  $\log(1/\epsilon)/(8 \log D)$ . Since  $k_0 \geq n/8$  and  $n \geq d/3$ , this already gives  $T \geq d \log(1/\epsilon)/(192 \log D)$  in that accuracy range.

For the all-accuracy conclusion (50), assume the stated every-signal guarantee. It gives the cube-average premise just used. It also gives uniform-sphere average success at least  $2/3$  for the same original learner. The reflection consequence (32) therefore forces  $T > d/4$ . For  $\log(1/\epsilon) < 24 \log D$ , this implies

## T > d 4 > d log(1/ϵ) .

## 96 log D

Combining the two ranges proves (50), for example with  $c = 1/(192 \log D)$ , after increasing the universal dimension threshold as needed. The memory condition  $M \leq d^2$  in particular holds eventually for every sequence  $M(d) = o(d^2)$ .  $\square$ 

<!-- page 25 -->

<span id="page-24-0"></span>

## 8.4 An affine-distance interpretation

The application is complete. The embedding also gives a direct interpretation of the Gram moment behind its projection bound. This alternative calculation isolates what the first coordinates guarantee about affine spans. For  $u, u_1, \dots, u_j \in Q$ ,  $j \geq 1$ ,

<span id="page-24-2"></span>
$$\text{dist}(\iota(u), \text{aff}(\iota(u_1), \dots, \iota(u_j))) \geq \frac{1}{\sqrt{n}} \text{dist}(u, \text{aff}(u_1, \dots, u_j)). \quad (53)$$

Indeed, for  $\sum_i c_i = 1$ , projection of  $\iota(u) - \sum_i c_i \iota(u_i)$  is  $(u - \sum_i c_i u_i)/\sqrt{n}$ . Projection cannot increase norm, and taking the infimum proves the claim, including dependent points.

**Lemma 8.4** (Affine inverse moments). *Let  $f : Q \rightarrow [0, 1]$  be Borel and satisfy (40) with  $L \geq 0$ . Let  $k$  be an integer with  $1 \leq k \leq p$ , and let  $V \subseteq \mathbb{R}^n$  be a nonempty affine subspace of dimension  $j \leq p - 2$ . There is a universal  $C_1 \geq 1$  such that, for every  $z \in \mathbb{R}^n$ ,  $r > 0$ , and  $0 < t \leq 1$ ,*

<span id="page-24-1"></span>
$$\int_{\mathcal{B}(z,r)} f(u) \mathbf{1}_{\{\operatorname{dist}(u,V) \leq \sqrt{n}tr\}} du \leq C_1^m L r^\beta t^{\beta-j}, \quad (54)$$
$$\int_{\mathcal{B}(z,r)} f(u) \left( \frac{\operatorname{dist}(u,V)}{\sqrt{n}} \right)^{-k} du \leq C_1^m L r^{\beta-k}. \quad (55)$$

The second integrand is nonnegative and extended-valued on V .

*Proof.* The cases  $L = 0$  and an empty parameter ball are immediate as above. Apply Proposition 3.2 in parameter dimension  $n$  to  $\mathbf{1}_{\mathcal{B}(z,r)}f(u)du$ , with

$$H = Ln^{-\beta/2}, \quad R = \sqrt{n} r, \quad m = k.$$

The growth hypothesis follows because a parameter ball of radius  $a > 0$  is  $\mathcal{B}(x, a/\sqrt{n})$  after intersection with  $Q$ . Its tube bound, evaluated at  $\sqrt{n}tr$ , is

$$3^j 2^{\beta} (L^{-1/2}) (\sqrt{n} r)^j (\sqrt{n} t r)^{\beta-j} = 3^j 2^{\beta} L r^{\beta} t^{\beta-j}.$$

Its inverse-distance bound is  $J_j L n^{-k/2} r^{\beta-k}$ . Multiplication by  $n^{k/2}$  gives the normalization in (55).

The bounds (47) absorb both constants into a universal C 1 n .

For example, let  $G$  be the Gram matrix of the  $p - 1$  differences  $\iota(u_i) - \iota(u_1)$ ,  $2 \leq i \leq p$ . Almost every parameter tuple is affinely independent, since proper affine subspaces of  $\mathbb{R}^n$  have zero Lebesgue measure. Writing  $V_{i-1} = \text{aff}(u_1, \dots, u_{i-1})$ , Gram–Schmidt and (53) give

$$\det G \geq \prod_{i=2}^p \left( \frac{\text{dist}(u_i, V_{i-1})}{\sqrt{n}} \right)^2 > 0. \quad (56)$$

Integrating in the order  $u_p, \dots, u_2$ , followed by  $u_1$ , therefore yields

$$\int_{\mathcal{B}(z, r)^p} \det G^{-k/2} \prod_{i=1}^p f(u_i) du_1 \cdots du_p \leq C_1^{n(p-1)} L^p r^{\beta p - k(p-1)}.$$

Thus one can also obtain the projection bound by inserting this Gram estimate into the Gaussian difference identity and compact-test passage of Section 3. The main application instead uses the general finite-measure theorem through the ambient ball bound (46).

<!-- page 26 -->

An enclosing-ball alternative. The common ellipsoid may instead be enclosed in the larger label ball

$$\mathcal{R}_A = B_k(A\iota(u_*), 4r\|A\|_{\text{op}}).$$

(57)

Thus every density in Lemma 8.1, with the same  $z, r, u_*,$  also vanishes almost everywhere outside  $\{(A, y) : y \in \mathcal{R}_A\}$ . Its volume has the bound

$$\mathbb{E}_{A \sim \gamma_{\kappa}} | \mathcal{R}_A | = (4r)^k \mathbb{E} \text{ vol}_k B_k(0, \|A\|_{\text{op}}) \leq 4^k e^{Cd} r^k \leq C_2^n r^k, \quad (58)$$

after a universal increase of C2, where |RA| is k-dimensional Lebesgue volume. This estimate follows independently from the Gaussian net bound in Lemma B.3, not from the smaller ellipsoid’s volume. It gives the same block bound, although the direct proof above uses the exact projected ellipsoid and does not require this enlargement.

<span id="page-25-0"></span>

## A Other exact-label interfaces

Theorem 3.1 supplies the strong joint  $L^p$  density used in both applications. We now separate three additional conclusions that need not be built into that theorem. A direct difference-kernel argument proves the measurable-test estimate needed for selection without using compact-test duality. For spherical restrictions, joint  $L^1$  convergence identifies the limiting density; a specified pointwise version works for every full-row-rank matrix, rather than only almost every matrix.

We retain the notation  $\eta_\mu, \lambda_m, \mathcal{E}_{z,R}$  of Section 3 and the exact norm scale  $\mathcal{B}$  in (10). The coefficient  $H$  controls mass in all ambient balls, while  $R$  is the radius of a supporting ball; neither measure is normalized to a posterior.

<span id="page-25-1"></span>

## A.1 A direct bound for measurable tests

<span id="page-25-5"></span>Proposition A.1 (A direct inequality for measurable tests). Under the assumptions of Proposition 3.2, the exact image measure satisfies

<span id="page-25-3"></span>
$$\eta_{\mu}(E) \leq \mathcal{B} \lambda_m(E)^{1-1/p}$$

for every Borel set  $E$  of finite  $\lambda_m$ -measure. In particular  $\eta_\mu \ll \lambda_m$ , and the same inequality holds on the  $\lambda_m$ -completion after extending  $\eta_\mu$  to that completion. For every  $\lambda_m$ -completed-measurable  $0 \leq \varphi \leq 1$ ,

<span id="page-25-4"></span>
$$\eta_\mu(E) \leq \mathcal{B} \lambda_m(E)^{1-1/p} \quad (59)$$
 $\lambda_m$ -measure. In particular  $\eta_\mu \ll \lambda_m$ , and the same inequality holds ending  $\eta_\mu$  to that completion. For every  $\lambda_m$ -completed-measurable

$$\int \varphi d\eta_\mu \leq \mathcal{B} \left( \int_{\mathcal{E}_{z,B}} \varphi d\lambda_m \right)^{1-1/p}. \quad (60)$$

An infinite integral on the right is allowed.

*Proof.* Let  $\rho_\delta = (v_m \delta^m)^{-1} \mathbf{1}_{B(0, \delta)}$  be the uniform probability density of the radius- $\delta$  ball in  $\mathbb{R}^m$ , and set  $U_\delta(A, y) = \int \rho_\delta(y - As) d\mu(s)$ . After translating the common label variable by  $As_1$ , the tuple kernel in its  $p$ th moment becomes

$$K_{\delta}(v_2, \dots, v_p) = \int_{\mathbb{R}^m} \rho_{\delta}(b) \prod_{i=2}^p \rho_{\delta}(b - v_i) \, db, \quad v_i = A(s_i - s_1).$$

It is nonnegative, and Tonelli’s theorem gives the exact normalization

<span id="page-25-2"></span>
$$\int_{\mathbb{R}^{m(p-1)}} K_{\delta}(v_2, \dots, v_p) dv_2 \cdots dv_p = 1. \quad (61)$$

<!-- page 27 -->

In particular the kernel depends on  $A$  only through the differences; no independence of  $As_1$  from those differences is used.

For a full-rank  $V$ , the rows of  $AV$  are independent centered Gaussian vectors with covariance  $V^T V$ . Their joint density has supremum  $(2\pi)^{-m(p-1)/2} \det(V^T V)^{-m/2}$ . Multiplying this density by the unit-mass kernel (61) bounds the expected tuple kernel by that supremum. Expand  $\int U_\delta^p d\lambda_m$ , discard only the product-null rank exceptions, and apply (14). This gives

$$\|U_\delta\|_{L^p(\lambda_m)} \leq \mathcal{B} \quad (\delta > 0). \quad (62)$$

The measure  $\lambda_m$  is Borel and finite on compact sets in a Euclidean space. The Radon extension theorem [13, Corollary 2.11] applies and gives outer regularity on Borel sets. If  $O$  is open, then for each  $(A, As) \in O$ , all sufficiently small label perturbations remain in  $O$ . Fatou's lemma followed by Hölder's inequality gives

$$\eta_\mu(O) \leq \liminf_{\delta \downarrow 0} \int_O U_\delta d\lambda_m \leq \mathcal{B} \lambda_m(O)^{1-1/p}.$$

For a Borel  $E$  with finite  $\lambda_m(E)$ , take open supersets whose  $\lambda_m$ -measures decrease to  $\lambda_m(E)$ . The last inequality proves (59). Applied to null sets, it gives  $\eta_\mu \ll \lambda_m$ . Extending  $\eta_\mu$  by zero on  $\lambda_m$ -null sets gives the asserted version on the  $\lambda_m$ -completion.

The measure  $\eta_\mu$  is supported on the Borel set  $\mathcal{E}_{z,R}$ . If  $\int_{\mathcal{E}_{z,R}} \varphi d\lambda_m < \infty$ , apply (59) to  $\{\varphi > t\} \cap \mathcal{E}_{z,R}$  for  $t > 0$ . Layer cake and concavity of  $x^{1-1/p}$  yield

$$\begin{aligned} \int \varphi d\eta_\mu &\leq \mathcal{B} \int_0^1 \lambda_m(\{\varphi > t\} \cap \mathcal{E}_{z,R})^{1-1/p} dt \\ &\leq \mathcal{B} \left( \int_0^1 \lambda_m(\{\varphi > t\} \cap \mathcal{E}_{z,R}) dt \right)^{1-1/p}, \end{aligned}$$

which is (60). The case of an infinite right side is immediate. This proof supplies the measurable-test estimate directly; it does not infer a strong  $L^p$  bound from the set inequality alone.  $\square$ 

<span id="page-26-0"></span>

## A.2 Spherical absolute continuity and compatible fibers

The remaining constructions use an additional hypothesis:  $\mu \ll \sigma_d$  and  $m < d$ . It provides absolute continuity for each full-row-rank matrix separately. This hypothesis is not needed by the general finite-measure theorem or the preceding direct-test bound.

<span id="page-26-1"></span>**Lemma A.2** (Absolute continuity of spherical projections). *Let  $d \geq 2$  and  $1 \leq m < d$ . If  $A : \mathbb{R}^d \rightarrow \mathbb{R}^m$  has full row rank, then  $A_\# \sigma_d$  is absolutely continuous with respect to Lebesgue measure. The same holds for  $A_\# \mu$  whenever  $\mu$  is a finite Borel measure with  $\mu \ll \sigma_d$ .*

*Proof.* Rotate the row space of  $A$  to the first  $m$  coordinates. The restriction of  $A$  to that row space is an invertible map onto  $\mathbb{R}^m$ , so it suffices to consider the orthogonal projection onto those coordinates. Write a uniform sphere point as

$$\frac{(Z, W)}{\sqrt{\|Z\|^2 + \|W\|^2}},$$

where  $Z$  and  $W$  are independent standard Gaussian vectors in  $\mathbb{R}^m$  and  $\mathbb{R}^{d-m}$ . Almost surely  $c = \|W\| > 0$ . Conditional on  $c$ , the projection is the image of  $Z$  under

$$z \mapsto \frac{z}{\sqrt{\|z\|^2 + c^2}}.$$

<!-- page 28 -->

This is a smooth diffeomorphism from  $\mathbb{R}^m$  onto the open unit ball; its inverse is  $u \mapsto cu/\sqrt{1 - \|u\|^2}$ . Thus the conditional projection law has a Lebesgue density, and integrating in  $c$  preserves absolute continuity. Applying the invertible row-space map proves the assertion for  $A_{\#}\sigma_d$ . Absolute continuity of  $A_{\#}\mu$  follows from  $\mu \ll \sigma_d$ .  $\square$ 

*A second proof by hemisphere graphs.* The two open hemispheres of  $S^{d-1}$  are the graphs

$$x \mapsto (x, \pm\sqrt{1 - \|x\|^2}), \quad \|x\| < 1, \quad x \in \mathbb{R}^{d-1}.$$

Their surface-area element is  $(1 - \|x\|^2)^{-1/2}dx$ , and the omitted equator has surface measure zero. Projection of  $\sigma_d$  onto the first  $d - 1$  coordinates therefore has a Lebesgue density. Integrating that density in the last  $d - 1 - m$  coordinates proves the same for projection onto the first  $m$  coordinates. Rotation, the invertible row-space map, and  $\mu \ll \sigma_d$  finish the argument as in the first proof.  $\square$ 

<span id="page-27-1"></span>**Lemma A.3** (A joint density and its fibers). *Let  $d \geq 2$ ,  $1 \leq m < d$ , and let  $\mu$  be a finite nonnegative Borel measure with  $\mu \ll \sigma_d$ . Then  $\eta_{\mu}$  has a nonnegative jointly Borel density  $F(A, y)$  with respect to  $\lambda_m$ . For  $\gamma_m$ -almost every  $A$ ,  $F(A, \cdot)$  is a density of  $A_{\#}\mu$ .*

*If  $\mu$  is supported on  $B(z, R)$ , the density can be chosen to vanish outside the Borel set  $\mathcal{E}_{z,R} \subseteq \mathcal{S}_{z,R}$  defined in (8).*

*Proof.* For a Borel set  $E$  in the matrix-label space, put  $E_A = \{y : (A, y) \in E\}$ . If  $\lambda_m(E) = 0$ , Fubini's theorem gives  $|E_A| = 0$  for  $\gamma_m$ -almost every  $A$ . Such a matrix has full row rank almost surely, and Lemma A.2 therefore gives  $(A_{\#}\mu)(E_A) = 0$ . A second application of Fubini shows that  $\eta_{\mu}(E) = 0$ . Thus the finite measure  $\eta_{\mu}$  is absolutely continuous with respect to the  $\sigma$ -finite measure  $\lambda_m$ . The ordinary Radon–Nikodym theorem [6, Theorem 6.27], applied on the product Borel  $\sigma$ -algebra, gives a nonnegative jointly Borel density  $F$ .

We verify that one common full-measure set of matrices has the asserted fiber property. Let  $\mathcal{C}$  be the countable  $\pi$ -system of half-open boxes with rational endpoints, the empty set, and  $\mathbb{R}^m$  itself. It generates the Borel sets of  $\mathbb{R}^m$ . For  $C \in \mathcal{C}$  and every Borel matrix set  $D$ , the density identity applied to  $D \times C$  gives

$$\int_D (A_{\#}\mu)(C) d\gamma_m(A) = \int_D \int_C F(A, y) dy d\gamma_m(A).$$

Both integrands are measurable functions of  $A$ . Since this equality holds for every  $D$ , they agree almost everywhere. Remove the union of these exceptional sets over the countable class  $\mathcal{C}$ . For every remaining  $A$ , the two finite measures agree on  $\mathcal{C}$ , and hence on every Borel set by the uniqueness theorem for measures. This proves the fiber assertion.

When  $\mu$  is supported on  $B(z, R)$ , its image is carried by the Borel set  $\mathcal{E}_{z,R}$ . Multiplying  $F$  by the indicator of that set preserves the density identity.  $\square$ 

<span id="page-27-0"></span>

### A.3 Convergence and an everywhere-full-rank version

The next result asserts actual convergence in the joint  $L^1$  space. The final proposition specifies a single Borel version whose fiber is a density for every full-row-rank matrix, with a separate Lebesgue-null exceptional set of labels allowed for each matrix.

<span id="page-27-2"></span>**Proposition A.4** (Joint  $L^1$  convergence). *In addition to the assumptions of Proposition 3.2, suppose that  $d \geq 2$ ,  $1 \leq m < d$ , and  $\mu \ll \sigma_d$ . Let  $F$  be the joint density from Lemma A.3, and let  $F_{\delta}$  be the Gaussian regularization in Lemma 3.4. Then*

$$\|F_{\delta} - F\|_{L^1(\lambda_m)} \longrightarrow 0 \quad \text{as } \delta \downarrow 0, \quad \|F\|_{L^p(\lambda_m)} \leq \mathcal{B}. \quad (63)$$

<!-- page 29 -->

*Proof.* For almost every  $A$ , the function  $F_A = F(A, \cdot)$  is a nonnegative  $L^1$  density of  $A_{\#}\mu$ , of mass  $\mu(\mathbb{R}^d)$ , and  $F_{\delta}(A, \cdot) = F_A * \phi_{\delta}$ . Tao's continuity theorem for translations in  $L^1(\mathbb{R}^m)$  [17, Proposition 1.6.13] gives

$$\|F_A * \phi_\delta - F_A\|_1 \leq \int \phi_\delta(z) \|F_A(\cdot - z) - F_A\|_1 dz \longrightarrow 0.$$

For completeness, fix a small translation radius on which the translation norm is small. The integral inside that radius is then small, and the remaining part is at most  $2\|F_A\|_1$  times the Gaussian mass outside that radius, which tends to zero. This proves the displayed limit.

The fiber difference norm is at most  $2\mu(\mathbb{R}^d)$ . Because  $F$  and  $F_\delta$  are jointly measurable, these norms are measurable functions of  $A$ . Dominated convergence in  $\gamma_m$  therefore proves the joint  $L^1$  limit. Choose a sequence  $\delta_i \downarrow 0$  for which  $\sum_i \|F_{\delta_i} - F\|_{L^1(\lambda_m)} < \infty$ . Tonelli's theorem implies  $F_{\delta_i} \rightarrow F$  almost everywhere. Fatou's lemma and (16) then give  $\int F^p d\lambda_m \leq \mathcal{B}^p$ . The density identity from Lemma A.3 now applies to arbitrary bounded  $\lambda_m$ -completed-measurable functions of the exact matrix-label pair.  $\square$ 

<span id="page-28-2"></span>Proposition A.5 (A pointwise joint density version). Assume the same hypotheses as in Proposition A.4. For the Gaussian density ϕδ, define

$$w_\delta(r) = v_m r^m \frac{r}{\delta^2} \phi_\delta(r e_1), \quad r > 0, \quad (64)$$

*where  $e_1$  is a unit coordinate vector. This is a probability density on  $(0, \infty)$ , and  $\phi_\delta$  is the corresponding mixture of uniform ball densities. Define*

<span id="page-28-0"></span>

| F ♯ (A, y) =   i→ li F1/i(A, y), if h this limit exists and is finite, m ∞ | (65) |
|------------------------------------------------------------------------------|------|
|------------------------------------------------------------------------------|------|

*Then  $F^{\sharp}$  is jointly Borel. For every full-row-rank  $A$ ,  $F^{\sharp}(A, \cdot)$  is a density of  $A_{\#}\mu$  up to a Lebesgue null set, and it is a density of  $\eta_{\mu}$  with respect to  $\lambda_m$ . Moreover*

| Z (F ♯ ) p dλm ≤ Bp                                                                                                                                                | (66) |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|------|
| Proof. The negative radial derivative of the Gaussian is \$- \frac { d } { d r } \phi _ \delta ( r e _ 1 ) = ( r / \delta ^ 2 ) \phi _ \delta ( r e _ 1 )\$. Hence |      |

<span id="page-28-1"></span>
$$\int_{\|y\|}^{\infty} \frac{w_{\delta}(r)}{v_m r^m} dr = \phi_{\delta}(y).$$

This is precisely the claimed ball mixture. Integrating it in  $y$  and using Tonelli proves  $\int_0^\infty w_\delta(r) dr = 1$ . Also  $w_\delta(r) = \delta^{-1}w_1(r/\delta)$ ; its probability mass therefore concentrates at radius zero as  $\delta \downarrow 0$ .

Fix a full-row-rank  $A$ . Lemma A.2 gives a nonnegative  $L^1$  density  $f_A$  of  $A_{\#}\mu$ . At a Lebesgue point  $y$  of  $f_A$ , its ball averages

$$a_r(y) = \frac{1}{v_m r^m} \int_{B(y,r)} f_A(x) \, dx$$

tend to  $f_A(y)$  as  $r \downarrow 0$ , by the Lebesgue differentiation theorem [17, Theorem 1.6.19]. The mixture formula gives

$$F_\delta(A, y) = (f_A * \phi_\delta)(y) = \int_0^\infty w_\delta(r) a_r(y) dr.$$

<!-- page 30 -->

Given an error tolerance, choose  $r_0 > 0$  such that  $a_r(y)$  is within that tolerance of  $f_A(y)$  for  $0 < r < r_0$ . For  $r \geq r_0$ , the averages are bounded by  $\mu(\mathbb{R}^d)/(v_m r_0^m)$ . The part of the mixture on  $[r_0, \infty)$  thus tends to zero after subtracting  $f_A(y)$ , while the part on  $(0, r_0)$  has the chosen error bound. It follows that  $F_\delta(A, y) \rightarrow f_A(y)$  at every Lebesgue point.

Each  $F_{1/i}$  is jointly Borel. The set where its sequence has a finite limit is Borel, so (65) is jointly Borel as well. The preceding fixed- $A$  argument shows that its fiber is a density for every full-row-rank  $A$ , outside a null set of labels. Full row rank holds  $\gamma_m$ -almost surely, and Fubini therefore identifies  $F^\#$  with a joint density of  $\eta_\mu$ . Finally  $(F^\#)^p \leq \liminf_i F_{1/i}^p$  everywhere by its definition. Fatou's lemma and (16) prove (66).  $\square$ 

The direct-test argument applies to the arbitrary finite measure in Proposition 3.2. The joint  $L^1$  and pointwise constructions use the additional spherical absolute continuity, which holds for every restriction  $\mu = \mathbf{1}_{B(z, R)} h \sigma_d$  with  $0 \leq h \leq 1$ . In each case the resulting test or density identity is for exact observations.

<span id="page-29-0"></span>

## B Coefficient recurrences and support alternatives

The main block estimate propagated a scale inside a fixed radius power. An equivalent formulation propagates the coefficient of that power. Keeping the exponent variable makes the different terminal accuracy powers visible, while one recurrence handles all of them. The density and exact ellipsoid estimates have already been proved. We first record their spherical specialization and two optional calculations, then give the common coefficient recurrence.

Write  $\sigma = \sigma_d$  and  $n = d - 1$ . For unit vectors  $u, v$ , put  $\angle(u, v) = \arccos\langle u, v \rangle$ . The following specialization keeps the local exponent variable while fixing a common moment order.

**Corollary B.1** (The dimension-scale parameter regime). *Under the hypotheses of Proposition 3.2, suppose that*

<span id="page-29-2"></span>
$$d \geq 16, \quad p = \lfloor d/8 \rfloor, \quad 1 \leq m \leq p, \quad \frac{d-1}{2} \leq \beta \leq \frac{d}{2}, \quad (67)$$

*Then, for every  $0 \leq j \leq p - 2$ ,*

<span id="page-29-3"></span>
$$\beta - j - m \geq \frac{d-1}{2} - 2p + 2 \geq \frac{d}{4} + \frac{3}{2}, \quad J_j \leq C^d, \quad (68)$$

*where  $C \geq 1$  is an absolute constant. Thus the right side of (14) is at most  $C^{d(p-1)} H^p R^{\beta p - m(p-1)}$ , uniformly also for short blocks  $m < p$ .*

*Proof.* Under (67),  $p \leq d/8$  gives the displayed margin. Also  $m/(\beta - j - m) \leq 1/2$ , while  $3^j 2^\beta \leq 3^{d/8} 2^{d/2}$ . Enlarging one absolute  $C$  gives  $J_j \leq C^d$ , and multiplying over the  $p - 1$  values of  $j$  proves the specialization.  $\square$ 

Here  $p \geq d/16$  is the moment order and maximum block length, whereas  $m$  is the current number of rows. The constants below are absolute unless a dependence is stated.

<span id="page-29-1"></span>

### B.1 Spherical restrictions and a second moment calculation

<span id="page-29-4"></span>**Lemma B.2** (Exact projection density from an ambient ball bound). *Assume (67), and let  $H, R > 0$  and  $z \in \mathbb{R}^d$ . Let  $f : S^{d-1} \rightarrow [0, 1]$  be Borel measurable, let  $\nu = f\sigma$ , and suppose  $\nu(B(x, r)) \leq H r^\beta$  for every  $x \in \mathbb{R}^d$  and  $r > 0$ . For  $\mu = \mathbf{1}_{B(z, R)} \nu$ , the pushforward  $A_\# \mu$  has, for almost every  $A$ , a*

<!-- page 31 -->

*Lebesgue density  $F(A, \cdot)$ . There is an absolute  $C_D \geq 1$  for which a jointly measurable nonnegative choice of these densities satisfies*

<span id="page-30-0"></span>
$$\int F(A, y)^p \, d\lambda_m(A, y) \leq C_{\text{D}}^{d(p-1)} H^p R^{\beta p - m(p-1)}. \quad (69)$$

The density represents the exact labels As.

*Proof.* The restriction  $\mu$  is supported on  $B(z, R)$  and inherits the all-radius bound. Theorem 3.1, together with (68), gives its strong joint  $L^p$  density and (69). The fiber identification in Lemma A.3 gives the asserted common almost-everywhere choice of projection densities.  $\square$ 

The same bound can be obtained from ball averages with a less sharp explicit prefactor. This calculation is independent of the choice of terminal coefficient or support domain.

For  $\delta > 0$ , set

$$F_{\delta}^{\text{ball}}(A, y) = \frac{1}{v_m \delta^m} \int \mathbf{1}_{\{\|As-y\| \leq \delta\}} d\mu(s).$$

These functions are jointly measurable. For almost every  $A$  they are the ball averages of the exact density  $F(A, \cdot)$ ; hence Lebesgue differentiation and Fubini give  $F_\delta^{\text{ball}} \rightarrow F$  for  $\lambda_m$ -almost every  $(A, y)$  along  $\delta = 1/k$ . In particular this limit, set to zero where it does not exist finitely, is a jointly measurable density version. Expand the  $p$ th moment and apply Tonelli's theorem. The intersection of the  $p$  balls of radius  $\delta$  about  $As_1, \dots, As_p$  has volume at most  $v_m \delta^m$ , and is empty unless  $\|A(s_i - s_1)\| \leq 2\delta$  for every  $i \geq 2$ . Therefore

$$\int (F_\delta^{\text{ball}})^p d\lambda_m \leq (v_m \delta^m)^{-(p-1)} \int_A \Pr \{ \|A(s_i - s_1)\| \leq 2\delta, 2 \leq i \leq p \} d\mu^{\otimes p}. \quad (70)$$

For a full-column-rank  $V = [s_2 - s_1, \dots, s_p - s_1]$ , the rows of  $AV$  are independent centered Gaussian vectors with covariance  $V^T V$ . Their joint density is bounded above by

<span id="page-30-1"></span>
$$(2\pi)^{-m(p-1)/2} \det(V^\top V)^{-m/2}.$$

In the difference variables  $AV$ , the event in (70) lies in the product of  $p - 1$  radius- $2\delta$  balls in  $\mathbb{R}^m$ , whose  $m(p - 1)$ -dimensional volume is  $(v_m(2\delta)^m)^{p-1}$ . The exceptional rank-deficient tuples are null by (14). It follows that

<span id="page-30-2"></span>
$$\int (F_\delta^{\text{ball}})^p d\lambda_m \leq 2^{m(p-1)} (2\pi)^{-m(p-1)/2} \int \det(V^\top V)^{-m/2} d\mu^{\otimes p}. \quad (71)$$

All factors  $v_m \delta^m$  have canceled. Combining (71) with (14), absorbing  $2^{m(p-1)}$  into an absolute constant to the power  $d(p-1)$ , and using Fatou's lemma proves (69).

For the full-block choice  $\beta = (d-1)/2$  and  $m = p = \lfloor d/8 \rfloor$ , (71) retains the factor  $2^{p(p-1)}$ . The margin in (68) is in particular at least  $d/8$ . Taking the  $p$ th root gives the form

$$\|F\|_{L^p(\lambda_p)} \leq C_{\text{ball}}^d H R^{\beta-p(1-1/p)}. \quad (72)$$

For Gaussian averages no new identity is needed: (15) with  $k = p$  and (16) give the exact covariance  $V^\top V + \delta^2(I_{p-1} + \mathbf{1} \mathbf{1}^\top)$  and prefactor  $(2\pi)^{-m(p-1)/2}$ . The compact-test, joint- $L^1$ , and pointwise passages all give the same moment estimate under their respective hypotheses. In particular, setting  $\beta = d/2$  in (69) gives, for every  $1 \leq m \leq p$ ,

$$\mathbb{E}_A \int F(A, y)^p dy \leq C_D^{d(p-1)} H^p R^{(d/2)p-m(p-1)}. \quad (73)$$

<!-- page 32 -->

<span id="page-31-0"></span>

## B.2 Enclosing balls as an alternative support

The exact image domain  $\mathcal{E}_{z,R}$  has the volume in Lemma 3.7. The larger operator-norm ball  $\mathcal{S}_{z,R}$  from (8) also suffices; the following proof records its uniformity for short blocks.

<span id="page-31-2"></span>**Lemma B.3** (Projected support volume). *For a standard Gaussian  $m$ -by- $d$  matrix  $A$ , where  $1 \leq m \leq d$ ,*

<span id="page-31-3"></span>
$$\mathbb{E} \operatorname{vol}_m B(0, \|A\|_{\text{op}}) \leq \exp(Cd).$$

(74)

*Proof.* Choose 1/4-nets of the unit spheres in  $\mathbb{R}^d$  and  $\mathbb{R}^m$  with at most  $9^d$  and  $9^m$  points. Approximating both arguments in the bilinear supremum loses at most  $\|A\|_{\text{op}}/2$ , so

$$\|A\|_{\text{op}} \leq 2 \max_{u,v} |v^{\top} Au|$$

over the net pairs. Each scalar is standard Gaussian. For such a scalar  $Z$ ,  $\mathbb{E}|Z|^m \leq (C\sqrt{m})^m$ : use  $|z|^m e^{-z^2/4} \leq (2m/e)^{m/2}$  and  $\mathbb{E}e^{Z^2/4} = \sqrt{2}$ . Bounding the maximum's  $m$ -th power by the sum gives

$$\mathbb{E}\|A\|_{\text{op}}^m \leq 2^m 9^{m+d} (C\sqrt{m})^m.$$
The unit  $m$ -ball volume  $v_m$  obeys  $v_m \leq (2\pi e/m)^{m/2}$ : integrate  $e^{-\|y\|^2/2}$  over the ball of radius  $\sqrt{m}$  and compare with its full Gaussian integral. Multiplication cancels  $m^{m/2}$ , proving (74) uniformly even for a short block.  $\square$ 

Since  $\lambda_m(S_{z,R}) = v_m R^m \mathbb{E} \|A\|_{\text{op}}^m$ , this proves

<span id="page-31-4"></span>
$$\lambda_m(\mathcal{S}_{z,R}) \leq C_V^d R^m \quad (1 \leq m \leq d). \quad (75)$$

There is a second net calculation with a different explicit factor. Maximal 1/2-separated subsets of the unit spheres in  $\mathbb{R}^d$  and  $\mathbb{R}^m$  are 1/2-nets of sizes at most  $5^d$  and  $5^m$ . Approximating the supremum of a linear form in each argument in turn gives  $\|A\|_{\text{op}} \leq 4 \max |v^{\top} A u|$  over the net pairs. Each scalar in this maximum is a standard Gaussian  $Z$ , and

$$\mathbb{E}|Z|^m \leq \sqrt{2}(2m/e)^{m/2},$$

because  $|t|^m e^{-t^2/4} \leq (2m/e)^{m/2}$  and  $\mathbb{E}e^{Z^2/4} = \sqrt{2}$ . Bounding the maximum's  $m$ th power by the sum therefore gives

$$\mathbb{E}\|A\|_{\text{op}}^m \leq 4^m 5^{d+m} \sqrt{2} (2m/e)^{m/2}. \quad (76)$$
Again multiplying by  $v_m R^m$  proves (75), with a possibly larger absolute constant. This calculation retains the 1/2-net factor 4.

<span id="page-31-1"></span>

## B.3 Terminal coefficients

The geometric exponent  $\beta$  may be chosen before either of the following terminal estimates. The hemisphere proof keeps the explicit coefficient  $4^n$ ; the polar proof records two useful denominator bounds.

<span id="page-31-6"></span>**Lemma B.4** (An ambient ball bound from a hemisphere). *Let  $d \geq 2$ ,  $n = d - 1$ , and let  $\sigma_d$  be uniform probability on  $S^{d-1}$ . Then*

<span id="page-31-5"></span>
$$\sigma_d(B(z, r)) \leq (4r)^n \quad (z \in \mathbb{R}^d, r > 0). \quad (77)$$

<!-- page 33 -->

Let  $\epsilon > 0$ , let  $\kappa$  be any probability law on  $S^{d-1}$ , independent of the target, and put  $h(s) = \int \mathbf{1}_{\{\|s-u\| \leq \epsilon\}} \kappa(du)$ . For  $0 < \beta < n$ , every  $z \in \mathbb{R}^d$ , and every  $r > 0$ ,

<span id="page-32-1"></span>
$$\int_{B(z,r)} h d\sigma_d \leq 4^n \min\{r^n, \epsilon^n\} \leq 4^n \epsilon^{n-\beta} r^\beta. \quad (78)$$

The same upper bound holds for the angular-success function, since angular distance at most  $\epsilon$  implies chordal distance at most  $\epsilon$ .

*Proof.* Suppose first that  $0 < r \leq 1/4$  and that  $B(z,r)$  meets the sphere. Choose a point  $a$  of the intersection and rotate it to a coordinate axis. Every other point of the intersection is within chordal distance  $2r$  of  $a$ , lies in the corresponding open hemisphere, and projects into the radius- $2r$  ball in  $\mathbb{R}^n$ . On that projected ball the graph area element is at most 2, because  $2r \leq 1/2$ . Thus the area of the patch is at most  $2v_n(2r)^n$ , where  $v_n$  is the volume of the unit  $n$ -ball. The two hemisphere graphs together have area at least  $2v_n$ . The resulting probability is at most  $(2r)^n$ , and hence at most  $(4r)^n$ . An empty intersection is harmless. For  $r > 1/4$ , the bound  $\sigma_d(B(z,r)) \leq 1 < (4r)^n$  proves (77).

For fixed  $u$ , the successful part of  $B(z,r)$  is contained both in  $B(z,r)$  and in  $B(u, \epsilon)$ . Apply (77) to each ball, take the smaller bound, and integrate in  $\kappa$ . Finally  $\min\{r^n, \epsilon^n\} \leq \epsilon^{n-\beta} r^\beta$ , by considering  $r \leq \epsilon$  and  $r \geq \epsilon$  separately.  $\square$ 

**Lemma B.5** (Polar cap estimates). *Let  $d \geq 2$ ,  $n = d - 1$ , and let  $\sigma$  be uniform on  $S^{d-1}$ . There is an absolute  $C_0 \geq 1$  such that  $\sigma(B(z, R)) \leq C_0^d R^n$  for every ambient center  $z$  and every  $R > 0$ . Let  $\epsilon > 0$ . If a unit output is drawn from a law independent of the signal, its success function  $h(s)$ , for either angular error at most  $\epsilon$  or chordal error at most  $\epsilon$ , satisfies*

<span id="page-32-0"></span>
$$\int_{B(z,R)} h d\sigma \leq C_0^d \min(R^n, \epsilon^n) \leq C_0^d \epsilon^{n-\beta} R^\beta \quad (0 < \beta < n). \quad (79)$$

*Proof.* In spherical polar coordinates, the area element at polar angle  $t$  is  $\sin^{d-2} t dt$  times the area element on  $S^{d-2}$ . Dividing the cap area by the total area therefore shows that a cap of angular radius  $0 \leq \theta \leq \pi$  has mass

$$\frac{\int_0^\theta \sin^{d-2} t dt}{\int_0^\pi \sin^{d-2} t dt}.$$

The numerator is at most  $\theta^n/n$ , since  $\sin t \leq t$ . Restricting the denominator to two different intervals gives

$$\begin{aligned} \int_0^\pi \sin^{d-2} t dt &\geq \frac{\pi}{3} \left( \frac{\sqrt{3}}{2} \right)^{d-2} & \text{from } [\pi/3, 2\pi/3], \\ \int_0^\pi \sin^{d-2} t dt &\geq \frac{2\pi}{3} 2^{-(d-2)} & \text{from } [\pi/6, 5\pi/6]. \end{aligned} \quad (80)$$

Either estimate gives an upper bound  $C^d \theta^n$  for the cap.

If  $B(z, R)$  meets the sphere, choose  $s_0$  in the intersection. Every other point in it has chordal distance at most  $2R$  from  $s_0$ . The angle between two unit vectors is at most  $\pi/2$  times their chordal distance. Thus their angle is at most  $\pi R$  when  $R \leq 1$ ; for  $R \leq 1/4$  the bound  $2 \arcsin R \leq 4R$  is also available. The cap estimate and the trivial mass bound one for  $R \geq 1$  give the asserted ambient-ball bound after enlarging  $C_0$ .

For a fixed unit output, angular error at most  $\epsilon$  implies chordal error at most  $\epsilon$ , because  $2 \sin(\theta/2) \leq \theta$ . The global success mass is therefore at most  $C_0^d \epsilon^n$ , while its mass in  $B(z, R)$  is at most the ambient-ball bound  $C_0^d R^n$ . Averaging these bounds over the output law proves the minimum in (79). If  $R \leq \epsilon$ , then  $R^n \leq \epsilon^{n-\beta} R^\beta$ ; if  $R \geq \epsilon$ , then  $\epsilon^n \leq \epsilon^{n-\beta} R^\beta$ .  $\square$ 

<!-- page 34 -->

Lemma B.4 gives the alternative coefficient

<span id="page-33-1"></span>
$$\int_{B(z,R)} h d\sigma \leq 4^n \min(R^n, \epsilon^n) \leq 4^n \epsilon^{n-\beta} R^\beta. \quad (81)$$

For  $\beta = n/2$ , the looser coefficient  $L_0 = 4^d \epsilon^\beta$  follows immediately from (81). For  $\beta = d/2$ , (79) gives

$$H_0 = C_0^d \epsilon^{d-1-d/2} = C_0^d \epsilon^{d/2-1}. \quad (82)$$

<span id="page-33-0"></span>

## B.4 One coefficient recurrence

<span id="page-33-2"></span>**Proposition B.6** (Backward coefficient step). *Assume (67). Let  $H > 0$  and let  $N \geq 1$  be an integer. Let  $h_1, \dots, h_N : S^{d-1} \rightarrow [0, 1]$  be Borel functions satisfying*

$$\int_{B(x,r)} h_w d\sigma \leq H r^\beta \quad (x \in \mathbb{R}^d, r > 0, 1 \leq w \leq N).$$

Let  $g_w(A, y) \geq 0$  be Borel functions with  $\sum_w g_w \leq 1$ , and define

$$h(s) = \mathbb{E}_A \sum_{w=1}^N g_w(A, As) h_w(s).$$

There is an absolute  $C_{\text{step}} \geq 1$  such that

$$\int_{B(z,R)} h d\sigma \leq C_{\text{step}}^d N^{1/p} H R^\beta \quad (z \in \mathbb{R}^d, R > 0). \quad (83)$$

*Proof.* For the fixed ball  $B(z, R)$ , take  $\mu_w = \mathbf{1}_{B(z,R)} h_w \sigma$  in Lemma B.2. Its exact density  $F_w$  is supported on the common domain  $\mathcal{E}_{z,R}$  of Lemma 3.7. The image identity gives

$$\int_{B(z,R)} h d\sigma = \int_{\mathcal{E}_{z,R}} \sum_w g_w(A, y) F_w(A, y) d\lambda_m(A, y).$$

The density condition of Lemma 7.1 applies on this domain with its norm parameter equal to

$$\mathcal{U} = C_{\text{D}}^{d(1-1/p)} H R^{\beta-m(1-1/p)}.$$

Its conclusion and Lemma 3.7 give

$$\begin{aligned} \int_{B(z,R)} h d\sigma &\leq N^{1/p} \mathcal{U} \lambda_m(\mathcal{E}_{z,R})^{1-1/p} \\ &\leq N^{1/p} C_{\text{D}}^{d(1-1/p)} H R^{\beta-m(1-1/p)} (C_{\text{E}}^d R^m)^{1-1/p} \\ &\leq C_{\text{step}}^d N^{1/p} H R^\beta. \end{aligned}$$

The maximum-density proof of the same estimate observes pointwise that  $\sum_w g_w F_w \leq \max_w F_w$  and  $(\max_w F_w)^p \leq \sum_w F_w^p$ , then applies Hölder on  $\mathcal{E}_{z,R}$ . It gives  $\lambda_m(\mathcal{E}_{z,R})^{1-1/p} (\sum_w \int F_w^p d\lambda_m)^{1/p}$ , bounded by the same expression. The radius exponents are  $m(1-1/p) + \beta - m(1-1/p) = \beta$ . The densities in this calculation represent exact observations, so the measurable routing functions are evaluated at the exact labels.  $\square$ 

The exact density can be replaced in this step by Proposition A.1 and the test form of Lemma 7.1. For spherical restrictions, Propositions A.4 and A.5 give the same norm. Likewise, either enclosing-ball calculation can replace the exact ellipsoid volume. These choices change only the absolute constant, not the coefficient or radius powers.

<!-- page 35 -->

<span id="page-34-0"></span>**Proposition B.7** (A common finite success bound). *Assume  $d \geq 16$ , set  $n = d - 1$ ,  $p = \lfloor d/8 \rfloor$ , and let  $n/2 \leq \beta \leq d/2$ . Let  $M, T \geq 0$  be integers,  $0 < \epsilon \leq 1/10$ , and consider a learner in Definition 1.1. Under the uniform-sphere signal prior, write  $P_{\text{succ}}$  for its success probability with either angular or chordal error at most  $\epsilon$ , and put  $b = \lceil T/p \rceil$ . Then*

<span id="page-34-1"></span>
$$P_{\text{succ}} \leq \min \left\{ 1, 4^n \epsilon^{n-\beta} \left[ C_{\text{step}}^d ((p+2)2^M)^{1/p} \right]^b \right\}. \quad (84)$$

*The same assertion holds with the initial factor  $4^n$  replaced by the polar-cap constant  $C_0^d$ .*

*Proof.* Use the seedwise conditional experiment and Borel replacement from Section 5.2. Conditional on almost every shared seed, the initial state remains independent of the signal and rows. Lemma 5.1 supplies, from every specified boundary state, including an unreachable one, Borel routes to fresh continuations. In a block of  $m$  rows their number is at most  $(m+2)2^M$ : continuing states and terminal states tagged with one of the  $m+1$  local stopping indices. The lemma applies to either Borel terminal score.

The terminal bound (78) starts the all-radius coefficient at  $H_0 = 4^n \epsilon^{n-\beta}$ . With  $N = (p+2)2^M$ , Proposition B.6 gives one recurrence for all actual block lengths  $1 \leq m \leq p$ :

<span id="page-34-2"></span>
$$H_j = H_0 (C_{\text{step}}^d N^{1/p})^j. \quad (85)$$

Each multiplier is at least one, so terminal options, whose coefficient is  $H_0$ , satisfy every later bound. The ball  $B(0, 1)$  contains the whole sphere; hence the initial coefficient bounds total success. Average first over the independent conditional initialization and then over the original seed experiment. As in Section 5.2, this averages original conditional probabilities and requires no jointly measurable choice of the seedwise replacements. The trivial probability bound gives the minimum with one. For  $T = 0$  this is the terminal estimate. Starting instead from (79) proves the polar version.

One may instead pad the last block of actual length  $m < p$  with independent Gaussian rows and extend each route by ignoring them. Its matrix-label marginal on the first  $m$  rows is unchanged. Thus full padded blocks give exactly the same estimate and count.  $\square$ 

The two endpoint exponents recover the following bounds.

**Corollary B.8** (Finite success bounds for the two coefficients). *Assume  $d \geq 16$  and  $p = \lfloor d/8 \rfloor$ . Let  $M, T \geq 0$  be integers, let  $0 < \epsilon \leq 1/10$ , and consider a learner in Definition 1.1 with these parameters. Draw  $S \sim \sigma$  independently of its Gaussian rows  $x_1, \dots, x_T$  and its data-independent randomness, and set the exact labels  $y_t = \langle x_t, S \rangle$ . Write  $\Pr_\sigma$  for the resulting joint law and put  $b = \lceil T/p \rceil$ . With an absolute  $C_{\text{step}} \geq 1$ , the uniform-prior angular success probability satisfies*

<span id="page-34-3"></span>
$$\Pr_{\sigma} \{ \angle(\widehat{S}, S) \leq \epsilon \} \leq \min \left\{ 1, 4^d \epsilon^{(d-1)/2} \left[ C_{\text{step}}^d ((p+2)2^M)^{1/p} \right]^b \right\}. \quad (86)$$

*The uniform-prior chordal success probability satisfies*

$$\Pr_{\sigma} \{ \|\widehat{S} - S\| \leq \epsilon \} \leq \min \left\{ 1, C_0^d \epsilon^{d/2-1} \left[ C_{\text{step}}^d ((2p+4)2^M)^{1/p} \right]^b \right\}. \quad (87)$$

*The second event contains the angular success event.*

*Proof.* In Proposition B.7, set  $\beta = n/2$  and use  $4^n \leq 4^d$  for the first formula. For the second, set  $\beta = d/2$ , use the polar terminal coefficient, and enlarge the category bound to  $N = (2p+4)2^M$ . The same recurrence then reads

$$H_j = C_0^d \epsilon^{d/2-1} (C_{\text{step}}^d N^{1/p})^j. \quad (88)$$

The final ball  $B(0, 1)$  gives the second formula. Angular success implies chordal success.  $\square$ 

<!-- page 36 -->

<span id="page-35-0"></span>

## C Normalizations and quantitative consequences

The common recurrence separates choices that need not be coupled: the local exponent, the exact-label passage, the common support, and the use of actual or padded blocks. This section records their substitutions and extracts the sample bounds once. Throughout,  $d \geq 16$ ,  $n = d - 1$ ,  $p = \lfloor d/8 \rfloor$ , and  $b = \lceil T/p \rceil$ . The nearby integer  $p$  need not equal the moment order  $q$  used in the main proof. All success probabilities average the uniform signal, Gaussian rows, and learner randomness. A success guarantee for every signal implies these premises by averaging.

<span id="page-35-1"></span>

## C.1 The density interfaces in the same recurrence

For  $n/2 \leq \beta \leq d/2$ , a restricted continuation measure  $\mu_w = \mathbf{1}_{B(z,R)} h_w \sigma_d$  with ambient coefficient  $H$  has an exact joint density satisfying

$$\int F_w^p \, d\lambda_m \leq C_D^{d(p-1)} H^p R^{\beta p - m(p-1)} \quad (1 \leq m \leq p). \quad (89)$$

This is Lemma B.2; the joint- $L^1$  or pointwise construction gives the same bound. Either  $\lambda_m(\mathcal{E}_{z,R}) \leq C_{\text{E}}^d R^m$  or  $\lambda_m(\mathcal{S}_{z,R}) \leq C_{\text{V}}^d R^m$  restores  $R^\beta$  in Lemma 7.1. Thus no normalization to a posterior and no repeated backward induction is needed.

**Direct measurable tests.** At  $\beta = d/2, m = p$ , the inverse-distance bound for an affine  $j$ -plane,  $0 \leq j \leq p-2$ , has the explicit form

$$\int \operatorname{dist}(s, L)^{-p} d\mu(s) \leq \left(1 + 3^j 2^{d/2} \frac{p}{d/2 - j - p}\right) H R^{d/2-p}, \quad d/2 - j - p \geq d/4.$$

**Proposition A.1** therefore supplies the test scale  $C^d H R^{d/2-p(1-1/p)}$ , without using a strong density conclusion. The full-block volume (21) and the test form of Lemma 7.1 give the same coefficient step. The hemisphere terminal coefficient and count  $(p+2)2^M$  give (84) at this exponent, and hence the base-two bounds below for either success event.

**Joint  $L^1$  convergence.** At  $\beta = n/2$ , Proposition A.4 applies for every actual row count  $1 \leq m \leq p$  since  $\mu_w \ll \sigma_d$  and  $m < d$ . With the polar terminal coefficient, either support estimate and the common recurrence give

for an absolute CL1. Neither the quarter-net proof nor a particular polar denominator interval is required for this density passage.

**Factored accuracy.** Writing  $H = D\epsilon^{n-\beta}$  moves the fixed accuracy factor outside (85); the recurrence simply multiplies  $D$  by  $C^d N^{1/p}$ . For example, at  $\beta = n/2, m = p$ , the specified pointwise density of Proposition A.5 satisfies

<span id="page-35-2"></span>

| Pr σ {angle(S, b S ) ≤ ϵ} ≤ C 0 d ϵ n/2 h C L1 d (p + 2)2M1/pib | (90) |
|-------------------------------------------------------------------|------|
| Z (F w) ♯ p dλp ≤  Dϵn/2R n/2 p C 3R d −p p−1                 | (91) |

This follows by substituting  $H = D\epsilon^{n/2}$  in (66). The corresponding inverse-distance bound is  $C_3^d D\epsilon^{n/2} R^{n/2-p}$ , with margin at least  $d/4$ . Either net volume or the ellipsoid volume cancels the

<!-- page 37 -->

negative radius power. The valid looser category count  $\mathcal{N} = 2(p+1)2^M \geq (p+2)2^M$  consequently gives

$$\Pr_{\sigma}\{\text{angle}(\hat{S}, S) \leq \epsilon\} \leq C_0^d (C^d \mathcal{N}^{1/p})^b \epsilon^{n/2}.$$

This enlargement has no connection to the pointwise fiber quantifier; all category counts concern only local stopping offsets, not T.

<span id="page-36-0"></span>

## C.2 One logarithmic extraction

Suppose an upper bound obtained above has the form

$$P_{\text{succ}} \leq K \epsilon^\kappa e^{db\Lambda}, \quad K > 0, \quad \kappa, \Lambda > 0.$$

If  $P_{\text{succ}} \geq 2/3$ , taking natural logarithms and using  $b \leq T/p + 1$  gives

<span id="page-36-2"></span>
$$b \geq \frac{\kappa \log(1/\epsilon) - \log K - \log(3/2)}{d\Lambda}, \quad \frac{T}{p} \geq \frac{\kappa \log(1/\epsilon) - \log K - \log(3/2)}{d\Lambda} - 1. \quad (92)$$

All the exponents above satisfy  $\kappa = n - \beta \geq d/3$ . The negative constant in this inequality is the rounded-block loss. The full-data reflection estimate handles the remaining bounded logarithms; the following elementary consequences retain several useful numerical endpoints.

For a learner with a deterministic sample limit  $T$ , use the fixed-seed Borel experiment of Section 5.2. Pre-generate all  $T$  Gaussian rows and grant it the full data; its stopped output law is then a kernel of those rows and labels. Apply Lemma 6.1 conditionally and average the original conditional probabilities and expectations, as in the main endpoint argument. If its angular success probability is at least  $2/3$  and  $\epsilon \leq 1/10$ , then

$$\mathbb{E}\langle \hat{S}, S \rangle \geq \frac{2}{3} \cos(1/10) - \frac{1}{3} > \frac{1}{4}.$$

Together with (31) this proves

$$T > d/16.$$
For chordal success,  $T \leq d/8$  and  $b_0 = 3/4$  in (30) give

<span id="page-36-4"></span><span id="page-36-3"></span>
$$T > d/16. \quad (93)$$
and  $b_0 = 3/4$  in (30) give

$$\Pr\{\|\widehat{S} - S\| \leq \epsilon\} \leq \frac{7}{12} \quad (\epsilon \leq 1/10). \quad (94)$$

Equivalently, Markov's inequality bounds  $\Pr\{\|u\|^2 \geq 3/4\}$  by  $1/6$ ; on its complement the reflected points have distance greater than one, and at most half of that mass can succeed. The choices  $b_0 = 1/2$  and  $T \leq d/8$  give  $5/8$ . Formula (29) also shows that  $T \leq d/5$  is incompatible with success  $2/3$  when  $\epsilon \leq 1/10$ .

<span id="page-36-1"></span>

## C.3 Explicit constants and thresholds

All statements here assume  $0 < \epsilon \leq 1/10$  and success at least  $2/3$ , with angular success sufficient whenever the displayed upper bound uses chordal success. Constants may be enlarged to cover any of the preceding density or support calculations.

<!-- page 38 -->

**Half the spherical dimension.** For  $M \leq d^2$ , the count satisfies

$$((p+2)2^M)^{1/p} \leq 2^{32d},$$

since  $p+2 \leq 2^p$  and  $M/p+1 \leq 16d+1 \leq 32d$ . Choose  $D \geq \max\{4, e\}$  so that the per-block factor in (86) is at most  $D^d$ . Then

$$\Pr_{\sigma}\{\text{angle}(\widehat{S}, S) \leq \epsilon\} \leq D^{d(b+1)}\epsilon^{n/2}. \quad (95)$$

Set  $L = \log(1/\epsilon)$  and  $c_0 = (3 \log D)^{-1}$ . Substitution of  $K = D^d$ ,  $\Lambda = \log D$ ,  $\kappa = n/2$  into (92) gives  $b \geq c_0L - 2$  and  $T \geq p(c_0L - 3)$ . Hence

$$L \geq 6/c_0 \implies T \geq \frac{d}{16} \frac{c_0}{2} L. \quad (96)$$

For  $L < 6/c_0$ , (93) gives  $T > (c_0/96)dL$ .

Equivalently, absorb the initial and block factors into  $e^{C_*d}$ ,  $C_* \geq \max\{1, \log 4\}$ . The substitution  $K = e^{C_*d}$ ,  $\Lambda = C_*$ ,  $\kappa = n/2$  gives

$$\frac{T}{p} \geq \frac{L}{3C_*} - 3, \quad L \geq 18C_* \implies T \geq \frac{dL}{96C_*}. \quad (97)$$

This also applies to (90) when  $M = o(d^2)$ : its logarithmic category cost is  $o(d)$ , so an absolute  $C_*$  works after a dimension threshold depending on that memory sequence. The direct residual estimate rules out  $T \leq d/5$  for the bounded complementary range.

**Half the ambient dimension.** For  $M = o(d^2)$ ,  $\log((2p+4)2^M)/p = o(d)$ . Thus an absolute  $A \geq e$ , after an eventual dimension threshold depending on the memory sequence, gives

$$\Pr_{\sigma}\{\|\widehat{S} - S\| \leq \epsilon\} \leq A^{d(b+1)}\epsilon^{d/2-1}. \quad (98)$$

With  $a_0 = (3 \log A)^{-1}$ , substitute  $K = A^d$ ,  $\Lambda = \log A$ ,  $\kappa = d/2 - 1$  in (92) to obtain

$$b \geq a_0L - 2, \quad T \geq p(a_0L - 3), \quad (99)$$

and therefore

$$L \geq 6/a_0 \implies T \geq \frac{d}{16} \frac{a_0}{2} L. \quad (100)$$

For  $L < 6/a_0$ , (94) forces  $T > d/8 > (a_0/48)dL$ .

For the base-two form, use instead the hemisphere coefficient  $4^{d-1}\epsilon^{d/2-1}$  and the count  $(p+2)2^M$ . When  $M \leq d^2$ , an absolute  $C_1 \geq 1$  bounds the block factor by  $2^{C_1d}$ . With  $L_2 = \log_2(1/\epsilon)$ , the same logarithmic extraction, using  $2(d-1) - \log_2(2/3) \leq 3d$ , gives

$$\Pr_{\sigma}\{\|\widehat{S} - S\| \leq \epsilon\} \leq 2^{C_1db}4^{d-1}\epsilon^{d/2-1}, \quad \frac{T}{p} \geq \frac{L_2/3 - 3}{C_1} - 1. \quad (101)$$

In particular,

$$L_2 \geq 6(3 + C_1) \implies T \geq \frac{dL_2}{96C_1}. \quad (102)$$

Here  $L_2/3 - 3 - C_1 \geq L_2/6$  and  $p \geq d/16$ . In the complementary range, the antipodal choice  $b_0 = 1/2$  gives  $5/8 < 2/3$  when  $T \leq d/8$ . These formulas also apply to the direct-test route above.

<!-- page 39 -->

**The accuracy-factored form.** For  $M = o(d^2)$ , the count in the factored recurrence obeys  $\mathcal{N}^{1/p} \leq e^d$  eventually. For absolute constants  $C_4, C_5$  it follows that

$$\Pr_{\hat{\sigma}}\{\angle(\hat{S}, S) \leq \epsilon\} \leq e^{C_4 d(b+1)} \epsilon^{(d-1)/2}, \quad \log(1/\epsilon) \leq C_5(T/p + 2). \quad (103)$$

The second inequality is (92), with  $n/2 \geq d/3$  and the fixed  $\log(3/2)$  absorbed into  $C_5$ . Reflection gives  $T > d/8$ , and  $p \geq d/16$  then gives  $T/p + 2 < 32T/d$ . Consequently  $T \geq d \log(1/\epsilon) / (32C_5)$  over the entire accuracy range, without a relation between precision and memory.

For each fixed  $A_0 > 0$ , replacing the memory condition by  $M \leq A_0 d^2$  changes only the constants and bounded-logarithm thresholds, which may depend on  $A_0$ . These arguments do not give a uniform positive constant for unbounded  $A_0 = A_0(d)$ .

<span id="page-38-0"></span>

## D A sharper full-data residual bound

The reflection estimate suffices for the main theorem. The following bound gives a sharper success probability by identifying the full conditional residual sphere. It allows arbitrary data-based Euclidean outputs, including randomized ones.

**Lemma D.1** (A memory-independent constant-accuracy bound). *For all sufficiently large  $d$ , let  $0 \leq T \leq d/4$  be an integer. Let  $S$  be uniform on  $S^{d-1}$ , let  $X$  be an independent  $T$ -by- $d$  standard Gaussian matrix, and put  $Y = XS$ . For every  $0 < \epsilon \leq 1/10$ , any possibly randomized estimator  $W \in \mathbb{R}^d$  based on the entire pair  $(X, Y)$  satisfies*

<span id="page-38-1"></span>
$$\mathbb{P}\{\|W - S\| \leq \epsilon\} \leq \frac{1}{3} + \left(\frac{2}{5}\right)^{3d/4-1} < \frac{2}{3}. \quad (104)$$

*Consequently, a learner with uniform-sphere angular success at least  $2/3$  at accuracy  $\epsilon \leq 1/10$  must have  $T > d/4$ , even with unlimited memory and access to all pre-generated samples.*

*Proof.* Let  $U$  be the row span of  $X$ , write  $r = \dim U \leq T$ , and put  $k = d - r$ . The labels determine  $u = P_U S$ : the restriction of  $X$  to  $U = (\ker X)^\perp$  is injective. More explicitly, when  $T > 0$ , diagonalizing  $XX^\top$  shows that the consistent label  $Y$  determines

$$u = \lim_{\eta \downarrow 0} X^\top (XX^\top + \eta I_T)^{-1} Y.$$

This also shows that u is a measurable function of the data. The analogous limit

$$P_U = \lim_{n \downarrow 0} X^\top (XX^\top + \eta I_T)^{-1} X$$

shows that the projection is measurable in  $X$ . For the empty horizon  $T = 0$ ,  $X$  has no rows and  $U = \{0\}$ ,  $u = 0$ . The same values hold whenever the row span is zero, including an all-zero matrix. In all these cases the residual radius  $\rho = \sqrt{1 - \|u\|^2}$  equals one.

Standard Borel disintegration supplies a conditional probability kernel for the actual joint law and the Borel data map  $(X, S) \mapsto (X, XS)$  [5, Theorem 2.3]. To identify it almost everywhere, condition first on any fixed matrix  $X$  with  $r < d$ , and generate  $S$  as  $G/\|G\|$  from an independent standard Gaussian vector. Its orthogonal components  $G_U$  and  $G_{U^\perp}$  are independent. In polar coordinates on  $U^\perp$ , the Gaussian volume element factors as a constant times  $e^{-\varrho^2/2} \varrho^{k-1} d\varrho d\omega$  for  $\varrho > 0$ , where  $d\omega$  is spherical area. Hence

$$V = \frac{G_{U^\perp}}{\|G_{U^\perp}\|}$$

<!-- page 40 -->

is uniform on the unit sphere of  $U^\perp$  and is independent of  $(G_U, \|G_{U^\perp}\|)$ . Here  $\|G_{U^\perp}\| > 0$  almost surely because  $k = d - r \geq d - T > 0$ . The decomposition

$$S = u + \rho V, \quad u = \frac{G_U}{\sqrt{\|G_U\|^2 + \|G_{U^\perp}\|^2}}, \quad \rho = \frac{\|G_{U^\perp}\|}{\sqrt{\|G_U\|^2 + \|G_{U^\perp}\|^2}}$$

shows that  $V$  is independent of  $(u, \rho)$  conditional on  $X$ . Since  $u$  and  $\rho$  are determined by  $(X, Y)$ , the conditional law of the residual signal given the data is uniform on the sphere of radius  $\rho$  in  $U^\perp$ , for almost every data pair. When  $U = \{0\}$  this is the whole unit sphere and  $\rho = 1$ . This argument uses the Gaussian direction directly, including that zero-rank case.

Independence of  $X$  and  $S$ , together with  $\mathbb{E}SS^\top = I_d/d$ , gives

$$\mathbb{E}\|u\|^2 = \mathbb{E}\frac{\dim U}{d} \leq \frac{T}{d} \leq \frac{1}{4}.$$

Markov's inequality therefore yields

<span id="page-39-3"></span>
$$\mathbb{P}\{\rho < 1/2\} = \mathbb{P}\{\|u\|^2 > 3/4\} \leq \frac{1}{3}. \quad (105)$$

On data with  $\rho \geq 1/2$ , fix any proposed estimate  $w \in \mathbb{R}^d$ . If  $\|w - S\| \leq \epsilon$ , orthogonal projection onto  $U^\perp$  and division by  $\rho$  imply

$$\left\| V - \frac{P_{U^\perp} w}{\rho} \right\| \leq \frac{\epsilon}{\rho} \leq \frac{1}{5}.$$

If this ball meets the unit sphere of  $U^\perp$ , choose a point of the intersection. The entire intersection lies in the ball of radius 2/5 about that sphere point. Lemma 2.1, applied in ambient dimension  $k \geq d - T \geq 3d/4$ , bounds its conditional spherical probability by

$$\left(\frac{2}{5}\right)^{k-1} \leq \left(\frac{2}{5}\right)^{3d/4-1}.$$

An empty intersection has probability zero. This bound holds for each  $w$ , so it also holds after averaging any output probability kernel based on the data. Combining it with (105) proves (104) for large  $d$ . Finally, for unit vectors angular error at most  $\epsilon$  implies Euclidean error at most  $\epsilon$ , since  $2\sin(\theta/2) \leq \theta$ . Granting all pre-generated rows lets a full-data estimator simulate any earlier stopping rule, which proves the stated consequence.  $\square$ 

<span id="page-39-2"></span><span id="page-39-1"></span><span id="page-39-0"></span>

## References

- [1] Yuval Dagan, Gil Kur, and Ohad Shamir. Space lower bounds for linear prediction in the streaming model. In *Proceedings of the Thirty-Second Conference on Learning Theory*, volume 99 of *Proceedings of Machine Learning Research*, pages 929–954, 2019. <https://proceedings.mlr.press/v99/dagan19b.html>; Theorems 3 and 10 refer to the published PMLR version.
- [2] S. W. Drury. Generalizations of Riesz potentials and  $L^p$  estimates for certain  $k$ -plane transforms. *Illinois Journal of Mathematics*, 28(3):495–512, 1984.
- [3] D. H. Fremlin. Measure theory, chapter 24: Function spaces. University of Essex, author-hosted online development extract. Chapter version November 15, 2013; Section 241/244 locators refer to <https://www1.essex.ac.uk/maths/people/fremlin/chap24.pdf>; accessed September 27, 2026.

<!-- page 41 -->

[4] D. H. Fremlin. Measure theory, chapter 41: Topologies and measures I. University of Essex, author-hosted online development extract. Section 416 version December 28, 2017 / July 3, 2020; https://www1.essex.ac.uk/maths/people/fremlin/chap41.pdf; accessed September 27, 2026. [5] Nicolas Gagné and Prakash Panangaden. A categorical characterization of relative entropy on standard Borel spaces. Logical Methods in Computer Science, 19(4):10:1–10:18, 2023. Theorem 2.3 and Section 2.3 refer to https://arxiv.org/abs/1703.08853v6, November 8, 2023. [6] John K. Hunter. Measure theory. Department of Mathematics, University of California at Davis, lecture notes, 2011. Theorem 6.27, pp. 75–77, refers to https://www.math.ucdavis. edu/~hunter/measure\_theory/measure\_notes.pdf; accessed September 27, 2026. [7] Stefan Kaczmarz. Angenäherte Auflösung von Systemen linearer Gleichungen. Bulletin International de l’Académie Polonaise des Sciences et des Lettres. Classe des Sciences Mathématiques et Naturelles. Série A, Sciences Mathématiques, pages 355–357, 1937. [8] Pertti Mattila. Hausdorff dimension, orthogonal projections and intersections with planes. Annales Academiae Scientiarum Fennicae, Series A I, Mathematica, 1(2):227–244, 1975. https: //geodesic.mathdoc.fr/articles/10.5186/aasfm.1975.0110/. [9] Ran Raz. Fast learning requires good memory: A time-space lower bound for parity learning,  
2016. https://arxiv.org/abs/1602.05161v1, version 1, 16 February 2016. [10] Ran Raz. A time-space lower bound for a large class of learning problems. In Proceedings of the 58th Annual IEEE Symposium on Foundations of Computer Science, pages 732–742, 2017. https://eccc.weizmann.ac.il/report/2017/020/. [11] Ohad Shamir. Fundamental limits of online and distributed algorithms for statistical learning and estimation. In Advances in Neural Information Processing Systems, volume 27, pages 163–171, 2014. https://proceedings.neurips.cc/paper\_files/paper/2014/hash/ cc427d934a7f6c0663e5923f49eba531-Abstract.html. [12] Vatsal Sharan, Aaron Sidford, and Gregory Valiant. Memory-sample tradeoffs for linear regression with small error. In Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing, pages 890–901, 2019. Full version https://arxiv.org/abs/1904. 08544v2, 10 October 2020; theorem and section locators refer to that version. [13] Stanford Mathematics Department. Borel regular and Radon measures. Math 205A Lecture Supplement 4. Undated institutional course supplement; https://web.stanford.edu/class/ math205a/radon-13.pdf; accessed September 27, 2026. [14] Jacob Steinhardt and John Duchi. Minimax rates for memory-bounded sparse linear regression. In Proceedings of the 28th Conference on Learning Theory, volume 40 of Proceedings of Machine Learning Research, pages 1564–1587, 2015. https://proceedings.mlr.press/v40/ Steinhardt15.html. [15] Jacob Steinhardt, Gregory Valiant, and Stefan Wager. Memory, communication, and statistical queries. In 29th Annual Conference on Learning Theory, volume 49 of Proceedings of Machine Learning Research, pages 1490–1516, 2016. https://proceedings.mlr.press/v49/ steinhardt16.html.

<!-- page 42 -->

[16] Thomas Strohmer and Roman Vershynin. A randomized Kaczmarz algorithm with exponential convergence. Journal of Fourier Analysis and Applications, 15:262–278, 2009. Algorithm 1 and Theorem 2 refer to https://arxiv.org/abs/math/0702226v1, 8 February 2007. [17] Terence Tao. An Introduction to Measure Theory, volume 126 of Graduate Studies in Mathematics. American Mathematical Society, 2011. Theorem and page locators refer to the author’s AMS-permitted preliminary version, https://terrytao.wordpress.com/wp-content/ uploads/2012/12/gsm-126-tao5-measure-book.pdf; accessed September 27, 2026.

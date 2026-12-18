<!-- Converted from OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Outperforming Monte Carlo in the average case using mechanistic estimators

Asha Basu∗†, James Brownlie, Paul Christiano, Jacob Hilton, Victor Lecomte‡ , Daniel Lee∗ , Eric Neyman∗ , Yuqi Pan∗§, George Robinson∗ , Neekon Vafa∗§ , Michael Winer, and Wilson Wu¶

Alignment Research Center

August 2026

## Abstract

We investigate mechanistic algorithms for the task of estimating the expectation of a function f over random inputs. Instead of evaluating f on a random sample of inputs, these algorithms analyze the structure of f directly, breaking its expectation down into independent contributions and evaluating the most important ones first. We conjecture that mechanistic estimators can always outperform Monte Carlo estimation—specifically, that they incur a finite cumulative squared error as the computational budget increases.

To support this, we show that the improvement can be achieved in very general communication and query complexity settings. We also demonstrate the improvement in various individual average-case instances including CNF formulas and tensor contractions.

## 1 Introduction

Consider the following problem: given a function  $f: X \rightarrow [-1, 1]$  and a distribution  $P$  over the input space  $X$ , estimate the average output  $E_{x \sim P}[f(x)]$ . We evaluate a proposed estimator  $\text{Est}(f)$  by its squared error  $(E_x[f(x)] - \text{Est}(f))^2$ .

Suppose that to compute  $\text{Est}(f)$ , we evaluate  $f$  on  $m$  random inputs  $x_1, \dots, x_m \sim P$ . Then the average squared error is

$$\mathbb{E}_{x_1, \dots, x_m} \left[ \left( \mathbb{E}_x[f(x)] - \frac{1}{m} \sum_i f(x_i) \right)^2 \right] = \frac{\text{Var}_x[f(x)]}{m} \leq \frac{1}{m}.$$

∗Work done while at the Alignment Research Center. †McGill University ‡Corresponding author: victor@alignment.org §Harvard University ¶Authors ordered alphabetically.

<!-- page 2 -->

We conjecture that for any function  $f$ , we can analyze  $E_x[f(x)]$  more efficiently than this for almost all values of  $m$  by analyzing the structure of  $f$ .

As the simplest example, let  $P$  be the uniform distribution over  $X := [n]$ , and suppose that  $f$  behaves like a uniformly random oracle with outputs in  $\{\pm 1\}$ . Then the mean of  $f$  will be about  $\pm \Theta(1/\sqrt{n})$ , which means that a squared error of  $O(1/n)$  can be achieved before querying  $f$  even once. This is much better than the  $O(1/m)$  bound obtained by random sampling until  $m \geq \Omega(n)$ , and once  $m$  becomes larger than  $n$  we can get the answer exactly by querying  $f$  on every input. Thus the  $O(1/m)$  bound is tight only in the narrow regime where  $m$  is within a constant factor of  $n$ —and this is also where all the “action” happens.

We conjecture that this situation is universal: for *any* average-case distribution<sup>1</sup> of functions  $f$ , we hypothesize that there is a family of estimators  $(\text{Est}_m)_{m=1}^{\infty}$  taking the time of  $m$  executions of  $f$ , such that the *cumulative squared error*<sup>2</sup> they incur as  $m$  increases is a constant:

$$\sum_{m=1}^{\infty} (\mathrm{E}_x[f(x)] - \mathrm{Est}_m(f))^2 \leq O(1).$$

In the above example, this is achieved because the error  $(\mathrm{E}x[f(x)] - \mathrm{Est}_m(f))^2$  is  $O(1/n)$  when  $m < n$  and 0 for  $m \geq n$ . Assuming that errors only decrease with  $m$ , this conjecture implies not only that the error of  $\mathrm{Est}_m$  is at most  $O(1/m)$ , but also that it cannot be  $\Theta(1/m)$  for more than a bounded multiplicative range of  $m$ .

This strategy generalizes to a slightly more complex example where the distribution P is not uniform over the input set X = [n], which we cover in Section 2.1. When the distribution is non-uniform, the optimal estimator queries the inputs in descending order of probability, and we show that this achieves cumulative squared error at most 1 regardless of the probabilities. This is a example of a principle that we think is core to mechanistic analysis: identifying independent contributions to the mean of f and evaluating the most important ones first. This case is a particularly simplistic one, though: since f behaves like a random oracle, the “independent contributions” are simply the values of f on each input. In general, mechanistic analysis will require identifying simple considerations that affect the mean of f by affecting many (or all) inputs at once.

## 1.1 Contributions

Computational error sum conjectures. Throughout this work we make a number of conjectures that the cumulative squared error of a sequences of estimators is a constant, which we to as error sum conjectures. Our main conjecture is the averagecase computational error sum conjecture (Conjecture 2.1), which essentially states

<span id="page-1-0"></span>

1 and more generally, for any functions that are not chosen in a covert adversarial way—more on this in Section 6.1

<span id="page-1-1"></span>

2 for more intuition about cumulative squared error is the right quantity, see Section 2.1

<!-- page 3 -->

that any computable function has a sequence of computationally bounded estimators with constant cumulative squared error. In Section 2, we give some intuition for why cumulative squared error is the right quantity to consider, provide a formal statement of this conjecture, and discuss its deep complexity-theoretic connections.

Communication and query complexity results. Before turning to the computational setting directly, we study analogous settings where instead of limiting computation time, we bound the number of bits of communication exchanged or the number of queries to a random oracle. In those settings, we obtain broad results that we think provide significant positive evidence for our conjecture.

In Section 3, which covers the communication complexity setting, we show constant cumulative squared error for all one-way communication protocols:

<span id="page-2-0"></span>Theorem 1.1. Let $M(f, g, x)$ be any function taking values in $[-1, 1]$ that is computable by a $k$-bit one-way communication protocol where $f$ is provided to Alice, $g$ to Bob, and $x$ to both parties. Then for any distributions $G, P$ over finite sets, there exist estimators $\text{Est}_m$ computable by $mk$-bit one-way communication protocols such that for any $f$,

$$\sum_{m=1}^{\infty} \mathbb{E}_{g \sim G} \left[ (\mathbb{E}_{x \sim P} [M(f, g, x)] - \text{Est}_m(f, g))^2 \right] \leq O(1).$$

In Section 4, which covers the query complexity setting, we show constant cumulative squared error when the output is determined by following a path in a directed acyclic graph (DAG) where a random oracle determines where to go next:

<span id="page-2-1"></span>**Theorem 1.2.** *Let  $G$  be any depth- $k$  DAG with source set  $X$  and sink set  $\{\pm 1\}$ . Let  $F$  be the set of functions mapping each non-sink node in  $G$  to one of its children, and for any  $x \in X$  and  $f \in F$ , let  $f^*(x) \in \{\pm 1\}$  be the sink reached from  $x$  by repeatedly applying  $f$ . Then there exist procedures  $\text{Est}_m(f)$  making  $mk$  queries to  $f$  such that*

$$\sum_{m=1}^{\infty} \mathrm{E}_{f \in F} \left[ (\mathrm{E}_{x \sim X} [f^*(x)] - \mathrm{Est}_m(f))^2 \right] \leq O(1).$$

Computational instances. To provide further evidence for our main conjecture, we prove several special cases of it in which the function whose expectation being estimated is a simple mathematical formula. These give rise to familiar averagecase estimation problems, for which we provide new algorithms. Specifically, we give mechanistic estimators achieving a constant cumulative squared error for the following problems:

• estimating the fraction of satisfying assignments to a random $k$-CNF formula (Section 5.1);

<!-- page 4 -->

• estimating the value of a contraction of random tensors (Section 5.2);  
• estimating the covariance of the output of a composition of linear operators in the worst case (Section 5.3).

Beyond average case. While most of our results in this paper concern averagecase functions f, we conjecture that constant cumulative squared error is also achievable in the worst case under certain conditions. If we are given an arbitrary function f, it could be obfuscated in a way that makes mechanistic analysis impossible; in this setting it seems likely that Monte Carlo sampling would be essentially optimal. However, we conjecture that for any algorithm that samples a function f, there is an estimator that achieves low cumulative error sum if it can see the random coins used to produce f. We formalize this conjecture in Section 6.1, and discuss how it applies to neural network interpretability in Section 6.2.

<span id="page-3-0"></span>

## 1.2 Related work

Mechanistic analysis can be understood as a particular type of white-box derandomization, that is, derandomization which instead of blindly fooling an entire class of computations using a pseudorandom generator, uses information about the specific instance to fool [Gol11]. In the broad complexity-theoretic sense, white-box derandomization has been studied conditionally as part of the “hardness-versusrandomness” paradigm [CT24], as well as unconditionally for low-space computation [SZ99], for example. It has also been used for mean estimation of specific computations, with [Wil18] standing out as quite similar in spirit to our computational results in Section 5 (but without a speedup compared to random sampling). Our main conjecture—that one can estimate the mean of any computation faster that random sampling—can also be compared to white-box circuit analysis methods which have shown that one can determine satisfiability of some types of simple circuits significantly faster than brute-force enumeration [Wil14b, Wil14a], leading to breakthrough lower bounds for those circuit classes.

Another type of estimation method which attempts to strictly improve upon Monte Carlo sampling is the *quasi-Monte Carlo method*, which solves mean estimation (or generally, numerical integration) using carefully crafted set of evaluation points that give surprisingly low error as long as the function being estimated satisfies some regularity properties. The squared error those techniques achieve as a function of the number of evaluation points  $m$  is  $\tilde{O}\left(\frac{1}{m^2}\right)$  instead of  $O\left(\frac{1}{m}\right)$  (see e.g. [AG07]), which leads to a constant cumulative error. However, this method only applies in very particular situations and is still based on a black-box understanding of the function.

<!-- page 5 -->

<span id="page-4-2"></span>

## 1.2.1 k-CNF formulas

Approximate counting for random k-CNF formulas has been studied extensively. Montanari and Shah [MS07] use belief propagation to approximate a weighted count that includes unsatisfying assignments, for sufficiently sparse random formulas. Their error guarantee concerns the logarithm of this weighted count, rather than the satisfying fraction. Moitra [Moi19] obtain relative approximations for arbitrary formulas under a width–degree condition: the clause width must be sufficiently large compared with the logarithm of the maximum variable occurrence. Their polynomial running time has an exponent depending on these parameters. Further work [GGGY21, CLW+25] also guarantees relative accuracy with high probability over the formula. Our work instead controls the additive squared error, resulting in finite cumulative squared error.

Trevisan [Tre04] gives an algorithm to estimate the satisfying fraction of every k-CNF formula within additive error ε; however its polynomial running time has exponent depending on k.

Among practical counters, Wei and Selman’s ApproxCount [WS05] estimates counts from samples of satisfying assignments; its performance is established empirically. Chakraborty et al.’s ApproxMC [CMV13] proves relative-error guarantees for arbitrary CNF formulas. Its polynomial complexity is measured relative to that oracle, whose computational cost is not bounded by the formula-evaluation cost used in our work.

Xue et al. [XEL+16] describe a related but distinct Fourier truncation algorithm for k-CNF and demonstrate its performance empirically. They show low-degree Fourier concentration of products of bounded-width clauses but do not control error from intermediate contractions.

## 1.2.2 Tensor contractions

<span id="page-4-0"></span>**Wick/Isserlis and random tensors.** The Wick decomposition rests on the classical orthogonal expansion of  $L^2$  functionals of Gaussian variables [CM47]. In random tensor theory, Bonzom and Combes [BC14] used Wick’s theorem to express expectations of Gaussian tensor polynomials as sums over meandric systems, and Gurau [Gur14] proved large- $N$  universality results for random tensors, including tensors with i.i.d. entries. Our contribution is to use the Wick structure not merely to compute expectations, but to build a variance-reduced estimator.

<span id="page-4-1"></span>Hermite expansions for variance reduction. The idea of using Hermite polynomial expansions to reduce Monte Carlo variance dates to Chorin [Cho71] and was developed for multivariate settings by Maltz and Hitzl [MH79]. Our algorithm applies this technique to the specific algebraic structure of tensor network contractions, where the decomposition has a natural combinatorial interpretation in terms of pairing patterns.

<!-- page 6 -->

<span id="page-5-3"></span>Approximate tensor network contraction. Exact contraction of general tensor networks is #P-hard, and this hardness persists on average for PEPS [HHEG20]. Approximation methods include hyperoptimized bond compression [GC24] and MCMCbased approaches [Tod24]. Jiang et al. [JCSH25] show that, in suitable parameter regimes, a small positive mean in the tensor entries makes approximate contraction of random tensor networks quasi-polynomially tractable, while Chen et al. [CJHS25] study the sign-problem transition between easy and hard regimes. Our focus is the zero-mean, i.i.d. Gaussian setting, where we exploit the algebraic structure of the contraction to improve the MSE of estimation.

<span id="page-5-1"></span>

## 2 Computational error sum conjectures

In this Section, we give some intuition for why cumulative squared error is the right quantity to consider, provide a formal statement of our main conjecture, and discuss its complexity-theoretic connections.

<span id="page-5-0"></span>

## 2.1 Why cumulative squared error?

To understand why cumulative squared error is the right quantity, let us come back to the case of a function  $f$  acting like a random oracle<sup>3</sup> with input set  $X := [n]$  and output set  $\{\pm 1\}$ .

Suppose without loss of generality that the distribution  $P$  gives nonincreasing probabilities  $p_1 \geq p_2 \geq \cdots \geq p_n$  to the  $n$  inputs. Then the obvious strategy is for  $\text{Est}_m$  to query  $f$  on the first  $m$  inputs and output the partial sum  $\sum_{i=1}^m p_i f(i)$ . The most intuitive way to show that this achieves constant cumulative squared error is the following simple potential argument.

<span id="page-5-2"></span>Let the potential be  $\Phi(m) := \sum_{i>m} p_i$ : that is, the total probability weight of values not queried by  $\text{Est}_m$ . This potential is bounded between 0 and 1, so if we can show that the squared error of  $\text{Est}_m$  is bounded by the decrease in potential  $\Phi(m) - \Phi(m + 1)$ , that would immediately tell us that the cumulative squared error

---

<sup>3</sup>Alternatively, it is fine to think of  $f$  as being some off-the-shelf pseudorandom function provided with a random seed—the reasoning would be analogous. For more on the link between computational and random-oracle versions of our conjecture, see [Section 4.1](#).

<!-- page 7 -->

is  $\leq 1$ . And indeed, if we model  $f$  as a uniformly random function, then on average

$$\begin{aligned} \mathrm{E}_f\left[(\mathrm{E}_{i \sim P}[f(i)] - \mathrm{Est}_m(f))^2\right] &= \mathrm{E}_f\left[\left(\sum_{i>m} p_i f(i)\right)^2\right] \\ &= \sum_{i>m} p_i^2 \\ &\leq p_{m+1} \sum_{i>m} p_i \\ &\leq p_{m+1} \\ &= \Phi(m) - \Phi(m+1). \end{aligned}$$

Our conjecture is that a similar phenomenon always occurs: if the squared error is currently large, then there are some computations to perform which deplete some finite resource at a fast rate.

<span id="page-6-2"></span>

## 2.2 Main conjecture

We now give our main conjecture, which considers the case where we are estimating a function $f$ sampled at random from a simple distribution. In Section 6.1 we will generalize this to consider functions sampled in an arbitrary way, including adversarially.

We make our notion of average case more precise by introducing a program  $M$  to describe the class of functions we are interested in evaluating: in addition to the input  $x$ ,  $M$  receives parameters  $\theta$  describing the specific function we are interested in evaluating. For example, if we are interested in the task of evaluating the fraction of assignments satisfying a  $k$ -CNF formula, then  $M(\theta, x)$  needs to decode the random parameters  $\theta$  into a  $k$ -CNF formula and evaluate that formula on the input  $x$ . Our conjecture can then be expressed in the following way:

<span id="page-6-0"></span>Conjecture 2.1 (average-case computational error sum). Fix a Universal Turing Machine. For any program $M$ (the “model”) with outputs in $[-1, 1]$ and any $n > 0$, there exists a (possibly randomized) program Est (the “estimator”) with program length $|\text{Est}| = O(|M|+\log n)$ such that $\text{Est}(\theta, m)$ runs in time $m \cdot \text{time}(M(\theta, \cdot))$ and<sup>4</sup>

$$\sum_{m=1}^{\infty} \mathbb{E}_{\theta \in \{0,1\}^n, \Omega} [(\mathbb{E}_{x \in \{0,1\}^n} [M(\theta, x)] - \text{Est}(\theta, m))^2] \leq O(1).$$

Here $\Omega$ plays the role of the randomness of Est.

<span id="page-6-1"></span>*Remark 2.2.* In the above, we need to allow the estimator  $\text{Est}$  to depend on the input size  $n$ , because otherwise an adversary could pick the value of  $n$  on which

---

<sup>4</sup>Note that the sizes of  $\theta$  and  $x$  can be made non-equal by padding one or the other.

<!-- page 8 -->

it performs the worst, breaking the average case assumption, and this can actually make the conjecture false for some very contrived cases.5

Dyadic and iterative versions. While the most natural way to write the conjecture is as a sum over integers m, it is not crucial to let Est employ a different strategy for every single value of m. In fact, it is equivalent to let Est round m down to the previous power of two, giving the following “dyadic version” of the conjecture:

<span id="page-7-1"></span>Conjecture 2.3. Fix a Universal Turing Machine. For any program $M$ with outputs in $[-1, 1]$ and any $n > 0$, there exists a program Est with program length $|\text{Est}| = O(|M| + \log n)$ such that $\text{Est}(\theta, m)$ runs in time $m \cdot \text{time}(M(\theta, \cdot))$ and

$$\sum_{k=0}^{\infty} 2^k \cdot \text{E}_{\theta \in \{0,1\}^n} \left[ \left( \text{E}_{x \in \{0,1\}^n} [M(\theta, x)] - \text{Est} \left( \theta, 2^k \right) \right)^2 \right] \leq O(1).$$

Relatedly, one might want to require Est to be *iterative*, in the sense of letting there be a single continuous computation  $\text{Est}(\theta, \cdot)$  outputting increasingly precise estimates, and letting  $\text{Est}(\theta, m)$  be its  $m^{\text{th}}$  output. Indeed, Monte Carlo estimators have this structure. On the surface, this is slightly stronger than what is required in [Conjecture 2.1](#), but the dyadic version shows that the two formulations are equivalent: one can simply let  $\text{Est}(\theta, \cdot)$  compute the estimates corresponding to  $m = 2^k$  for increasing  $k \in \mathbb{N}$  in sequence, and keep reporting the previous estimate while working on the next one. This incurs only a constant factor slowdown.

## 2.3 Complexity-theoretic connections

Among estimators that treat a function  $f : \{0,1\}^n \rightarrow \{0,1\}$  as a black-box, the optimal error sum is  $\Theta(n)$ . Indeed, suppose that  $f$  is drawn by first picking a uniformly random bias  $\mu \in [0,1]$  then drawing each output  $f(x)$  as a Bernoulli variable with mean  $\mu$ . Then for  $m < o(2^n)$  the mean estimation problem approximately reduces to the problem of estimating of a random Bernoulli using random samples, for which the optimal squared error is  $\Theta(\frac{1}{m})$ , and this sums up to  $\Theta(n)$ . In contrast, **Conjecture 4.2** suggests that a cumulative error of  $O(1)$  is possible, implying that *every* average case estimation problem gets an asymptotic advantage from white-box access. In other words, no problem in #P is maximally hard to approximate on the uniform distribution.

<span id="page-7-0"></span>Going further on the random bias example above, suppose that  $(M(\theta, \cdot))_{\theta \in \{0,1\}^n}$  produces a family of biased *pseudorandom* functions which mimics this same distribution (where a random bias  $\mu$  gets picked uniformly in  $[0, 1]$  based on  $\theta$  and then each output  $M(\theta, x)$  is an independent Bernoulli of mean  $\mu$ ). In order to satisfy **Conjecture 2.1**,  $\text{Est}(\theta, \cdot)$  needs to be able to extract some information about the

---

<sup>5</sup>Consequently, we need to make Turing machines have a universally bounded alphabet size, so that Est cannot save time just by cramming more computation into one step.

<!-- page 9 -->

bias from θ. Therefore, if Conjecture 2.1 is true, it must be the case that for any family of biased pseudorandom functions, there must be an efficient way to extract information about the bias from the random seed. Put another way, one cannot “obliviously” sample a uniformly biased pseudorandom function.

## 2.4 Respecting the structure of the computation

Several times in the remainder of this paper, we will be interested in mechanistic analysis algorithms which not only achieve the performance required in Conjecture 2.1, but in fact do this while respecting in some ways the structure of the equivalent Monte Carlo computation.

- • In **Section 3**, we consider cases where the computation of  $M(\theta, x)$  can be split across two parties, each of which is in possession of one part of the parameters  $\theta = (\theta_1, \theta_2)$ , and only a small number of bits is transmitted from one party to the other for each sample. We show that constant cumulative error can be achieved while respecting this communication constraint.
- • In **Section 5.3**, we will consider what is essentially a data structures problem. The Monte Carlo estimation method we seek to emulate first draws the first part of the parameters  $\theta = (\theta_1, \theta_2)$  as well as the  $m$  sample inputs, and then performs some precomputation. Once that is done, it is able to quickly estimate the mean of  $M((\theta_1, \theta_2), x)$  for a random second part  $\theta_2$ —essentially, achieving a fast query time for random queries  $\theta_2$ .
- • Finally, in **Section 6.1**, we are interested in computations which, instead of drawing the parameters  $\theta$  uniformly at random, produce them through an initial training process. In this case, we conjecture that there always exists an analogous initial *explanation* process taking the same amount of time, and which produces an “advice” string of similar length to  $\theta$  that will help the main estimator perform mean analysis in  $\theta$  (see **Section 6.1** for a more complete explanation).

<span id="page-8-0"></span>

## 3 Communication complexity

In this section we study mean estimation for functions that can be computed by communicating parties, none of whom knows the entire description of the function. As central examples, consider the cases where the randomly chosen parameters  $\theta = (f, g)$  describe a function  $f$  given to Alice and a function  $g$  given to Bob, and the computation whose mean we want to compute is  $M(f, g, x) := f(x)g(x)$ , or  $M(f, g, x) := g(f(x))$ , with outputs in  $\{\pm 1\}$ .

Suppose that Alice and Bob have access to shared randomness. In both of the examples above, Monte Carlo estimation suggests that Alice draw m random inputs

<!-- page 10 -->

 $x_1, \dots, x_m$  and send the outputs  $f(x_1), \dots, f(x_m)$  of her draws to Bob, which he can then use to compute  $M(f, g, x_i)$  for each  $i \in [m]$  and return an estimate which will have squared error  $\leq \frac{1}{m}$ .

In light of **Conjecture 2.1**, it is natural to ask whether one can improve on this bound of  $\leq \frac{1}{m}$  and get finite cumulative squared error *while respecting the communication structure of  $M$* . Specifically, let us ignore computation time and ask whether the cumulative error can be made constant as we increase the *number of bits* that Alice can send. For example, we can ask the following questions:

- • In the  $M(f, g, x) := f(x)g(x)$  case, if  $f$  and  $g$  have outputs in  $\{\pm 1\}$ , each sample costs 1 bit of communication. So if we let  $\epsilon_m^2$  be the mean squared error of the best  $m$ -bit communication protocol, Monte Carlo estimation gives  $\epsilon_m^2 \leq \frac{1}{m}$ . Do we in fact have  $\sum_{m=1}^{\infty} \epsilon_m^2 \leq O(1)$ ?
- • In the  $M(f, g, x) := g(f(x))$  case, if  $f$  has  $2^k$  possible outputs, then each sample costs  $k$  bits of communication. So if we let  $\epsilon_m^2$  be the mean squared error of the best  $mk$ -bit communication protocol, Monte Carlo still gives  $\epsilon_m^2 \leq \frac{1}{m}$ . Do we in fact have  $\sum_{m=1}^{\infty} \epsilon_m^2 \leq O(1)$ ?

The answer to both of these questions is yes, and this extends to *all* functions  $M$  computed by a similar protocol. In fact we will see that these problems can be solved *in the worst case* over the choice of Alice’s parameters  $f$  (but still in the average case over Bob’s), as we state in [Theorem 1.1](#). Because of this, we will occasionally talk about these results in the language of sketching: informally, we will show that for any distribution  $G$  over Bob’s parameters, one can compress  $f$  cheaply in a way that still lets one estimate  $E_x[M(f, g, x)]$  with low error for a typical  $g \sim G$ .

<span id="page-9-0"></span>Theorem 1.1. Let $M(f, g, x)$ be any function taking values in $[-1, 1]$ that is computable by a $k$-bit one-way communication protocol where $f$ is provided to Alice, $g$ to Bob, and $x$ to both parties. Then for any distributions $G, P$ over finite sets, there exist estimators $\text{Est}_m$ computable by $mk$-bit one-way communication protocols such that for any $f$,

$$\sum_{m=1}^{\infty} \mathbb{E}_{g\sim G} \left[ (\mathbb{E}_{x\sim P} [M(f, g, x)] - \text{Est}_m(f, g))^2 \right] \leq O(1).$$

To see that this is a nontrivial result, note that even in the special case of  $M(f, g, x) := f(x)g(x)$ , if Alice merely sends the outputs of  $f$  on a random sample of points  $x_1, \dots, x_m$ , then the cumulative error will be  $\omega(1)$  even if Bob acts optimally. To see why, suppose that  $g$  is always the all-ones function, that the distribution  $X$  is uniform over a set of  $N$  points, and  $f$  is distributed as a uniformly biased random oracle (i.e.  $f$  is drawn by first drawing a bias  $\mu$  uniformly in  $[-1, 1]$ , then drawing each value  $f(x)$  as an independent biased Rademacher with mean  $\mu$ ). The optimal strategy for Bob is to report the posterior mean of  $E_x[f(x)g(x)]$  conditioned on

<!-- page 11 -->

seeing  $f(x_1), \dots, f(x_m)$ . Until  $m$  gets close to  $N$ , the mean squared error of this estimate is  $\Theta\left(\frac{1}{m}\right)$ , so the cumulative squared error would be  $\Omega(\log N)$ .

Intuitively, this means that Alice’s strategy must be tailored to the distribution  $G$  of Bob’s input, identify the most important contributions to the variance in  $\mathbb{E}_x[f(x)g(x)]$  over a random  $g \sim G$ , and report those early.

The rest of this section is structured as follows:

• In Section 3.1 we will start with the special case of Theorem 1.1 where M(f, g, x) := f(x)g(x), which we call “product sketching”. It is of independent interest because the solution is both simpler and also more helpful algorithmically than the general result (despite the fact that we were only looking for low communication bandwidth). In fact, product sketching is a key ingredient in our algorithm for estimating the fraction of satisfying assignments to k-CNF formulas.  
• Then in Section 3.2, we will prove the general sketching result using a technique called generic chaining [Tal05].

<span id="page-10-0"></span>

## 3.1 Sketching for a product of two functions

Following our general approach for mechanistic estimators, we will see that the right way for Alice to sketch  $f$  is to identify independent (or more precisely, uncorrelated) contributions to the mean  $E_x[f(x)g(x)]$  and then project  $f$  in a way that allows Bob to evaluate the most important ones.

To see where those uncorrelated contributions come from, let us compute the square error one gets if Alice were to approximate  $f$  by some other function  $\tilde{f} := f - \Delta f$ . Without loss of generality, suppose that we are considering functions  $f, g : [N] \rightarrow \{\pm 1\}$ , let  $p_i$  be the probability of input  $i \in [N]$ . For convenience, let us define the inner product  $\langle f, g \rangle := \mathbb{E}_{x \sim P} [f(x)g(x)]$ , and let this extend to matrix multiplication and norms in the natural way (e.g.  $f^\top g := \langle f, g \rangle$  and  $\|f\|^2 := \langle f, f \rangle$ ). Then the mean squared error from replacing  $f$  by  $f + \Delta f$  would take the form

$$E_{g\sim G} \left[ \left( \langle f, g \rangle - \langle \tilde{f}, g \rangle \right)^2 \right] = E_{g\sim G} \left[ \langle \Delta f, g \rangle^2 \right]$$

$$\begin{aligned} &= \mathbf{E}_{g\sim G} \left[ (\Delta f)^\top g g^\top \Delta f \right] \\ &= (\Delta f)^\top \mathbf{E}_{g\sim G} \left[ g g^\top \right] \Delta f. \end{aligned}$$

In other words, the mean squared error incurred by replacing  $f$  with  $\tilde{f}$  is precisely the distance between  $f$  and  $\tilde{f}$  under the pseudometric induced by the matrix  $A := \mathbb{E}_{g \sim G} [gg^\top]$ .

For every  $g$ , the matrix  $gg^T$  is PSD and has trace 1. Indeed, the indicator

<!-- page 12 -->

functions  $e_i(x) := \mathbb{1}(x = i)$  are orthogonal to each other, so

$$\begin{aligned}
\mathrm{tr}(gg^\top) &= \sum_{i=1}^N \frac{e_i^\top (gg^\top) e_i}{\|e_i\|^2} \\
&= \sum_{i=1}^N \frac{\langle e_i, g \rangle^2}{\langle e_i, e_i \rangle} \\
&= \sum_{i=1}^N \frac{(p_i g(i))^2}{p_i} \\
&= \sum_{i=1}^N p_i \\
&= 1.
\end{aligned}$$

Thus  $A$  is also PSD with trace 1, meaning it can be eigendecomposed as

$$A = U\Lambda U^\top = \sum_{i=1}^N \lambda_i u_i u_i^\top$$

with eigenvalues  $\lambda_1 \geq \cdots \geq \lambda_N \geq 0$  and  $\sum_{i=1}^N \lambda_i = 1$  and orthonormal eigenfunctions  $(u_i)_{i \in [N]}$ . Plugging this into the expression for the squared error, we obtain

$$\begin{aligned}
\mathrm{E}_{g \sim G} \left[ \left( \langle f, g \rangle - \langle \tilde{f}, g \rangle \right)^2 \right] &= (\Delta f)^\top A \Delta f \\
&= \sum_{i=1}^N \lambda_i \langle u_i, \Delta f \rangle^2.
\end{aligned}$$

Now, let us assume for a moment that Alice could send the projection of  $f$  onto an  $m$ -dimensional subspace in just  $m$  bits. By the reasoning above, the best space to project  $f$  onto would be the space of the  $m$  top eigenfunctions of  $A$ . If Alice did this, the difference  $\Delta f = f - \tilde{f}$  between  $f$  and its projection would satisfy

$$\langle u_i, \Delta f \rangle = \begin{cases} \langle u_i, f \rangle & \text{if } i > m \\ 0 & \text{otherwise,} \end{cases}$$

<!-- page 13 -->

and therefore the squared error would be

$$\begin{aligned}\sum_{i=1}^N \lambda_i \langle u_i, \Delta f \rangle^2 &= \sum_{i>m} \lambda_i \langle u_i, f \rangle^2 \\&\leq \lambda_{m+1} \sum_{i>m} \langle u_i, f \rangle^2 \\&\leq \lambda_{m+1} \sum_{i=1}^N \langle u_i, f \rangle^2 \\&= \lambda_{m+1} \|f\|^2 \\&= \lambda_{m+1}\end{aligned}$$

if  $m < N$  and 0 if  $m \geq N$ . This gives a cumulative squared error of  $\leq \sum_{m=1}^{N-1} \lambda_{m+1} \leq 1$  as desired (and in fact the only thing we used about  $f$  is that its average squared output  $\|f\|^2 = \mathbb{E}_{x \sim P} [f(x)^2]$  is bounded).

A full solution to the  $M(f, g, x) := f(x)g(x)$  case of [Theorem 1.1](#) requires constant cumulative squared error as we increase the number of *bits* sent by Alice, not the number of real numbers. Hopefully, it is not too hard to believe that we can achieve this by sending an *approximate* projection of  $f$  onto the top eigenfunctions of  $A$ , where bits of precision are appropriately assigned to the most important directions, and indeed we can prove this. However, given that this is a special case of [Theorem 1.1](#) which we prove in [Section 3.2](#), we defer the proof of this approximate projection scheme to [Section B](#) of the appendix.

More importantly, while we found it by studying a problem of pure communication complexity, this technique of projecting a function down to the most important eigenspace proved extremely useful algorithmically: it is the core of the algorithm for estimating the mean of k-CNF formulas which we present in Section 5.1.

<span id="page-12-0"></span>

## 3.2 General sketching

To prove Theorem 1.1, it is useful to consider different possible values of f in terms of the only thing that matters: what is the mean of M(f, g, x) for different values of g. Concretely, we will represent f by a vector that encodes those means for all possible g.

**Definition 3.1.** Let  $v_f := \left( \sqrt{G(g)} \mathbb{E}_{x \sim P} [M(f, g, x)] \right)_g$ , where  $G(g)$  is the probability weight of  $g$  under  $G$ .

This definition was crafted so that the squared Euclidean distance between $\bar{v}_f$

<!-- page 14 -->

and  $\bar{v}_{\tilde{f}}$  is precisely the mean squared error one gets if  $f$  is replaced by  $\tilde{f}$ :

$$\begin{aligned} d(v_f, v_{\tilde{f}})^2 &:= \|v_f - v_{\tilde{f}}\|^2 \\ &= \sum_g ((v_f)_g - (v_{\tilde{f}})_g)^2 \\ &= \sum_g G(g) \left( \mathbb{E}_x[M(f, g, x)] - \mathbb{E}_x[M(\tilde{f}, g, x)] \right)^2 \\ &= \mathbb{E}_{g \sim G} \left[ \left( \mathbb{E}_x[M(f, g, x)] - \mathbb{E}_x[M(\tilde{f}, g, x)] \right)^2 \right]. \end{aligned}$$

Now, let us consider the set of all possible encodings:

<span id="page-13-1"></span>**Definition 3.2.** Let  $V := \{v_f \mid f\}$  be the set of encodings of all possible values of  $f$ .

If Alice has a budget of  $b$  bits, one natural strategy is for her to fix some kind of “net”  $V_b$  of  $2^b$  vectors in advance, and let the sketch of  $f$  be the vector  $v \in V_b$  that is closest to  $v_f$ . Bob can then use this vector  $v$  to produce an answer, and get mean squared error  $d(v_f, v)^2$ . In order to minimize this, Alice should try to pick a net  $V_b$  that has good coverage of  $V$  for its size.

*Generic chaining* [Tal05] is one strategy for picking these sets  $V_b$ . More precisely, generic chaining relates the difficulty of covering a set  $V$  of points by increasingly refined nets to the average diameter that the set  $V$  has when projected onto a random dimension. Formally, Talagrand showed the following:

<span id="page-13-0"></span>**Theorem 3.3.** *For any finite set  $V$  of vectors in Euclidean space, there exist sets  $(V_{2^r})_{r=1}^{\infty}$  of size  $|V_{2^r}| \leq 2^{2^r}$  such that  $V_{2^r} \subseteq V_{2^{r+1}}$  and*

$$\mathbb{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_{v \in V} \langle z, v \rangle \right] = \Theta \left( \max_{v \in V} \sum_{r=1}^{\infty} \sqrt{2^r} \cdot d(v, V_{2^r}) \right)$$

where  $d(v, V') := \min_{v' \in V'} d(v, v')$ .

While this result is most often used to upper bound the left-hand side (which is the easy direction, following from simple concentration bounds), we will use it to upper bound the right-hand side.

*Proof of Theorem 1.1.* First, let us restate the theorem in a slightly different way for convenience: instead of letting  $\text{Est}_m$  be computed by an  $mk$ -bit communication protocol, let it be computed by an  $m$ -bit communication protocol but instead bound the cumulative squared error by  $O(k)$ : for any  $f$ ,

$$\sum_{m=1}^{\infty} \mathbb{E}_{g \sim G} \left[ (\mathbb{E}_{x \sim P}[M(f, g, x)] - \text{Est}_m(f, g))^2 \right] \leq O(k).$$

<!-- page 15 -->

As long as for any  $f$ , the average squared error  $\mathrm{E}_{g \sim G}[(\mathrm{E}_{x \sim P}[M(f, g, x)] - \mathrm{Est}_m(f, g))^2]$  is a nonincreasing function of  $m$ , this implies the original statement.

Suppose that Alice uses a dyadic strategy defined by sets  $(V_{2^r})_{r=1}^\infty$  of size  $|V_{2^r}| \leq 2^{2^r}$ . That is, if the communication budget is  $m$  bits, then Alice rounds  $m$  down to the closest power of two  $2^r$ , sends to Bob the vector  $v \in V_{2^r}$  that is closest to  $v_f$ , then Bob uses  $v$  to produce an answer. When the budget satisfies  $2^r \leq m < 2^{r+1}$ , which happens for  $2^r$  values of  $m$ , this incurs the error associated with  $V_{2^r}$ . So the worst-case cumulative squared error is

$$\begin{aligned} \max_f \sum_{r=1}^{\infty} 2^r d(v_f, V_{2^r})^2 & \\ & \leq O\left(\max_{v \in V} \sum_{r=1}^{\infty} 2^r d(v, V_{2^r})^2\right) \\ & \leq O\left(\left(\max_{v \in V} \sum_{r=1}^{\infty} \sqrt{2^r} \cdot d(v_f, V_{2^r})\right)^2\right) \end{aligned}$$

(where the last inequality very brutally bounds a sum of squares by the square of the sum).

The last expression is precisely the square of the bound in [Theorem 3.3](#), so we conclude that there exist  $(V_{2^r})_{r=1}^\infty$  of the desired sizes such that  $V_{2^r} \subseteq V_{2^{r+1}}$  (which ensures that the square error is nonincreasing as required) and the cumulative squared error is bounded by

$$O\left(\mathrm{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_{v \in V} \langle z, v \rangle \right]^2\right).$$

It now only remains to prove that

$$\mathrm{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_{v \in V} \langle z, v \rangle \right] \stackrel{?}{\leq} O(\sqrt{k}).$$

To show this, we will use the fact that  $M$  could be computed with a  $k$ -bit one-way communication protocol. However, this protocol gives the input  $x$  to both Alice and Bob, so we only have information-theoretic constraints for a fixed inputs  $x$ . To bridge the gap, let us define the vectors  $w_f(x) := (\sqrt{G(g)} M(f, g, x))_g$ , which encode the behavior of  $M$  for a particular  $f$  and input  $x$  and average out to  $v_f$ . We

<!-- page 16 -->

have

$$\begin{aligned}
\mathbb{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_{v \in V} \langle z, v \rangle \right] &= \mathbb{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_f \langle z, v_f \rangle \right] \\
&= \mathbb{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_f \langle z, \mathbb{E}_{x \sim P} [w_f(x)] \rangle \right] \\
&= \mathbb{E}_{z \sim \mathcal{N}(0, I)} \left[ \max_f \mathbb{E}_{x \sim P} [\langle z, w_f(x) \rangle] \right] \\
&\leq \mathbb{E}_{z \sim \mathcal{N}(0, I), x \sim P} \left[ \max_f \langle z, w_f(x) \rangle \right].
\end{aligned}$$

We will conclude by bounding  $\mathbb{E}_{z \sim \mathcal{N}(0, I)} [\max_f \langle z, w_f(x) \rangle]$  for every  $x$ . We need to prove the following properties of  $w_f(x)$ :

<span id="page-15-1"></span>**Lemma 3.4.** *For any given  $x$ , there are only  $2^k$  possible values for  $w_f(x)$ . For any  $f$  and  $x$ ,  $\|w_f(x)\|^2 \leq 1$ .*

*Proof of Lemma 3.4.* The first property is a direct consequence of the existence of the  $k$ -bit communication protocol for  $M$ : the limited number of Alice’s messages shows that for any given  $x$  there are only  $\leq 2^k$  possible different behaviors for  $M(f, \cdot, x)$  as a function of  $g$ . The second property is because  $\|w_f(x)\|^2 = \mathbb{E}_{g \sim G} [M(f, g, x)^2]$  and  $M(f, g, x)$  lies in  $[-1, 1]$ .  $\square$ 

This means that  $\max_f \langle z, w_f(x) \rangle$  is the maximum of  $\leq 2^k$  centered Gaussians of variance  $\leq 1$ . By standard tail and union bounds, this has expectation at most  $O(\sqrt{k})$ .  $\square$ 

<span id="page-15-0"></span>

## 4 Query complexity

What if the function whose mean we want to compute depends on costly queries to some black-box random oracle  $A$ ? If the distribution of  $A$  is arbitrary, one clearly cannot hope to improve significantly upon Monte Carlo estimation. Indeed, as we already saw in [Section 2.2](#), if one tries to estimate a random function that has an underlying bias chosen uniformly in  $[-1, 1]$ , then the best achievable squared error after  $m$  queries is  $\Theta(1/m)$  until one gets close to querying every input. But the question does appear to make sense for a uniformly random oracle.

Formally, [Conjecture 2.1](#) has a natural “relativized” analogue, by simply replacing the uniformly random parameters  $\theta$  by a uniformly random oracle  $A$ :

**Conjecture 4.1 (random oracle error sum).** *For any oracle Turing machine  $M$  (the “model”) and any  $n > 0$ , there is a Turing machine  $\text{Est}$  (the “estimator”) such that  $\text{Est}^A(m)$  runs in time  $m \cdot \max_A \max_{x \in \{0,1\}^n} \text{time}(M^A(x))$  and*

$$\sum_{m=1}^{\infty} \mathbb{E}_A [(\mathbb{E}_{x \in \{0,1\}^n} [M^A(x)] - \text{Est}^A(m))^2] \leq O(1),$$

<!-- page 17 -->

where A is a uniformly random oracle.

However, if we think of the queries to A as the overwhelming cost of computing M, as would be the case if A were replaced by a costly pseudorandom function, then it makes sense to ignore the computation time of M entirely. The only relevant quantity then becomes the maximum number of queries that M makes to the oracle A, so the conjecture becomes more convenient to state in terms of decision trees.

<span id="page-16-1"></span>**Conjecture 4.2.** *For any family  $(M_x)_{x \in \{0,1\}^n}$  of decision trees where each  $M_x : \{0,1\}^N \rightarrow \{\pm 1\}$  has depth  $k$ , there is a family of decision trees  $(\text{Est}_m)_{m \geq 1}$  such that  $\text{Est}_m : \{0,1\}^N \rightarrow [-1, 1]$  has depth  $mk$  and<sup>6</sup>*

$$\sum_{m=1}^{\infty} \mathbb{E}_{a \sim \{0,1\}^N} \left[ \left( \mathbb{E}_{x \sim \{0,1\}^n} [M_x(a)] - \text{Est}_m(a) \right)^2 \right] \leq O(1).$$

Despite the naturalness and apparent simplicity of Conjecture 4.2, we have as of yet not been able to resolve it either way, or to link it to any existing results in query complexity.

We devote the remainder of this section to further motivation of this question as well as proofs for a broad family of special cases. In [Section 4.1](#), we show that not only is [Conjecture 4.1](#) a natural relativized analogue to our main conjecture [Conjecture 2.1](#), in fact it is directly *implied* by it under some strong cryptographic assumptions, meaning that this decision tree question is a likely prerequisite for outperforming Monte Carlo in computational settings. Then in [Section 4.2](#), we show that [Conjecture 4.2](#) is true in the special case where the decision trees  $M_x$  for different values of  $x$  can be merged into a single DAG structure.

<span id="page-16-0"></span>

## 4.1 Relation to the computational version

While the computational version (Conjecture 2.1) and query versions (Conjecture 4.1 and Conjecture 4.2) measure different complexity metrics, a natural question is how they are formally related. In general, computational complexity and query complexity behave very differently, and it would be surprising to show equivalence between them. However, the only form of query complexity appearing in Conjecture 4.1 is with respect to a random oracle, which has significantly more structure than an arbitrary oracle. Below, we explain how under sufficiently strong cryptographic assumptions, Conjecture 2.1 implies Conjecture 4.1, i.e., the computational version implies the version relativized to a random oracle.

To show that Conjecture 2.1 implies Conjecture 4.1, it suffices to make two conversions.

<span id="page-16-2"></span>

<sup>6</sup>Mind the slight counterintuitiveness here: the estimator  $\text{Est}_m$  is *not* estimating the average output of a decision tree  $M_x$ . Instead,  $\text{Est}_m(a)$  is estimating the expectation of  $M_x(a)$  over a random  $x$ , given query access to a *fixed* input  $a$  which represents the random oracle  $A$ .

<!-- page 18 -->

1. Convert an arbitrary oracle Turing machine  $M^A$  (where  $A$  is a uniformly random oracle) into a plain model Turing machine  $M'$  that has access to the parameters  $\theta$ .
2. Conversely, convert the resulting plain model Turing machine  $\text{Est}'$  for  $M'$  that has access to  $\theta$  (as guaranteed by [Conjecture 2.1](#)) into an oracle Turing machine  $\text{Est}^A$  for  $M^A$ .

<span id="page-17-1"></span><span id="page-17-0"></span>As long as these conversions preserve the relevant efficiency and error notions, the implication follows.

**Cryptographic heuristics.** The practice of cryptography has developed tools to heuristically instantiate random oracles in the plain model. Most concretely one could simply plug in a keyless cryptographic hash function, such as SHA, as the random oracle  $A$ . In such a case, the conversion from  $M^A$  to  $M'$  (Item 1) is direct: simply replace oracle calls to  $A$  with the code of SHA. The other direction (Item 2), however, is the bigger heuristic leap. Specifically, the assumption would be that any Turing machine  $\text{Est}'$  using the code of SHA can be converted into a (similarly efficient) oracle Turing machine  $\text{Est}^{\text{SHA}}$ , which itself is indistinguishable from  $\text{Est}^A$ , where  $A$  is a uniformly random oracle. This reasoning would give the desired implication but only under sufficiently strong random oracle heuristics.

<span id="page-17-2"></span>Obfuscation. To put the reduction on stronger cryptographic footing, a natural place to look is obfuscation [BGI+12]. At a high level, an obfuscator is a randomized algorithm that converts the code of a function into an “obfuscated” implementation of the same function, with the main property being that access to the obfuscated code (so-called “white-box” access to the function) is only as useful as oracle access (i.e., black-box access) to the function.

Definitions of obfuscation are usually either simulation-based (stronger) or indistinguishability-based (weaker). While some simulation-based definitions are impossible, indistinguishability obfuscation exists under well-founded cryptographic assumptions [JLS26]. For our application, it seems that we need the simulationbased definition, as the target of Conjecture 4.1 (i.e., Item 2) is directly an oracle algorithm EstA. However, our application needs obfuscation only for random (or pseudorandom) functions (and in fact, as we will see later, just for one pseudorandom function).

Putting aside the feasibility of simulation-based obfuscation, a salient question is how obfuscation would appear in the setting of **Conjecture 2.1**. Since the estimator  $\text{Est}'$  can depend arbitrarily on the model  $M'$ , one cannot meaningfully let  $M'$  do the obfuscation, as  $\text{Est}'$  can directly hard-code an un-obfuscated implementation. Thus, the only place where obfuscation can meaningfully apply is in the uniformly random parameters  $\theta$ . The resulting question is therefore the following:

<!-- page 19 -->

## Can uniformly random parameters θ encode obfuscations of random-looking functions?

<span id="page-18-2"></span>Such an object is called *pseudorandom obfuscation* in the literature, and it was first systematically studied in [BDJ<sup>+</sup>25], where they showed some possibility and imposibility results. More recently, [AMR26, Theorem 15] shows that uniformly random parameters  $\theta$  can encode an indistinguishability obfuscation of *any* (puncturable) pseudorandom function, under some plausible cryptographic assumptions.<sup>7</sup> This construction nearly suffices for our intended reduction, but it needs to be strengthened in two notable ways:

1. Existing results only guarantee indistinguishability obfuscation, not any form of simulation-based obfuscation.  
2. Furthermore, the simulation-based guarantee needs to have nearly tight efficiency preservation, in the sense that any Turing machine running in time T that uses the obfuscated code needs to be converted into an oracle Turing machine running in time O(T).8 For convenience, we make the simplifying assumption that the total time needed to evaluate the obfuscated (pseudorandom) function is at most O(T), so that it is a lower order term.

<span id="page-18-3"></span>Given appropriate formalizations of the above two strengthenings, one can formally show an implication from Conjecture 2.1 to Conjecture 4.1, as shown below.

**Hybrid argument.** For a pseudorandom obfuscation scheme, let  $\text{Eval}(\theta, x)$  denote the function that parses a binary string  $\theta$  as an obfuscated circuit and evaluates it on input  $x$ . Let  $\text{Obf}(C; r)$  denote the corresponding pseudorandom obfuscation of a circuit  $C$  with uniformly random string  $r$ . Let  $\text{PRF}_k : \{0, 1\}^* \rightarrow \{0, 1\}$  denote a circuit implementing a (puncturable) pseudorandom function with uniformly random secret key  $k$ .

Recall that it suffices to show [Item 1](#) and [Item 2](#). For [Item 1](#), we can define  $M'$  to be the plain model Turing machine that simulates the oracle machine  $M$ , except that for each oracle query  $x$  to  $A$ ,  $M'$  instead runs  $\text{Eval}(\theta, x)$ .

For Item 2, we invoke the following hybrid argument to produce an oracle Turing machine Est from the Turing machine Est′ (that Conjecture 2.1 guarantees for M′ ).

<span id="page-18-0"></span>

7More specifically, the assumptions are subexponentially secure indistinguishability obfuscation and subexponential security of the decomposed learning with errors assumption [AMR25] (or equivalently, the succinct learning with errors assumption [Wee24, AAC+26]).

<span id="page-18-1"></span>

8This requirement can be slightly weakened quantitatively, but for simplicity we state it this way.

<!-- page 20 -->

**Hybrid $\mathcal{H}_0$ (as in [Conjecture 2.1](#)):**

- • Sample  $\theta$  uniformly at random.
- • Run  $\text{Est}'$  on input  $(\theta, m)$ .

**Hybrid $\mathcal{H}_1$ :**

- • Sample uniformly random strings  $r$  and  $k$ .
- • Define  $\hat{\theta} = \text{Obf}(\text{PRF}_k(\cdot); r)$ .
- • Run  $\text{Est}'$  on input  $(\hat{\theta}, m)$ .

**Hybrid $\mathcal{H}_2$ :**

- • By simulation-based obfuscation guarantees of  $\text{Obf}(\cdot)$ , let  $\text{Est}(\cdot)$  be the corresponding efficient oracle Turing machine of  $\text{Est}'$ . (See [Item 1](#) for more details.)
- • Define the function  $\hat{A} = \text{PRF}_k(\cdot)$ .
- • Run  $\text{Est}^{\hat{A}}$  on input  $m$ .

**Hybrid $\mathcal{H}_3$ (as in [Conjecture 4.1](#)):**

- • Sample a uniformly random function  $A$ .
- • Run  $\text{Est}^A$  on input  $m$ .

<span id="page-19-0"></span>**Lemma 4.3** (informal). *Hybrids  $\mathcal{H}_0$  and  $\mathcal{H}_3$  are computationally indistinguishable.*

*Proof (sketch).* Hybrids  $\mathcal{H}_0$  and  $\mathcal{H}_1$  are computationally indistinguishable due to the pseudorandomness property of the pseudorandom obfuscation scheme. More precisely, the distributions of  $\theta$  and  $\hat{\theta}$  are computationally indistinguishable, and everything else is an identical efficient function of these distributions.

Hybrids  $\mathcal{H}_1$  and  $\mathcal{H}_2$  are computationally indistinguishable due to the simulation-based obfuscation property of (pseudorandom) obfuscation, as explained in [Item 1](#).

Hybrids  $\mathcal{H}_2$  and  $\mathcal{H}_3$  are computationally indistinguishable due to the pseudorandomness of the pseudorandom function  $\text{PRF}_k$ .

By the transitive property of computational indistinguishability, it follows that  $\mathcal{H}_0$  and  $\mathcal{H}_3$  are computationally indistinguishable.  $\square$ 

Moreover, [Item 2](#) guarantees that  $\text{Est}$  is asymptotically as efficient as  $\text{Est}'$ . Since security parameters for the pseudorandom obfuscation scheme and the pseudorandom function can be set sufficiently high, squared error for each  $m$  is efficiently

<!-- page 21 -->

computable (with sufficiently small additive error, e.g.,  $1/2^n$ ). Therefore, because the cumulative squared error for  $\text{Est}'$  (i.e., as in Hybrid  $\mathcal{H}_0$ ) converges, it follows that the cumulative squared error for  $\text{Est}$  (i.e., as in Hybrid  $\mathcal{H}_3$ ) converges too, in the sense that

$$\sum_{m=1}^{\infty} \mathbb{E}_A \left[ \left( \mathbb{E}_{x \in \{0,1\}^n} [M^A(x)] - \text{Est}^A(m) \right)^2 \right] \leq O(1).$$

<span id="page-20-0"></span>Circumventing obfuscation impossibility. As previously mentioned, simulation-based obfuscation is impossible in general [BGI+12]. Specifically, virtual black-box (VBB) obfuscation has the rough form that there exists an obfuscation scheme Obf such that for all efficient Turing machines A, there exists an efficient oracle Turing machine S such that for all circuits C,

$$\Pr[\mathcal{A}(\text{Obf}(C; r)) = 1] \approx \Pr[\mathcal{S}^C(1^{|C|}) = 1].$$

That is, any single bit that the adversary learns by looking at the obfuscated code should not be more informative than looking only at black-box behavior of C. Unfortunately, such a definition is impossible, in the sense that there exist contrived circuits C for which no such obfuscation scheme exists [BGI+12]. In fact, to summarize, there are three additional properties needed in the reduction above that make the requirements even more aggressive than ordinary VBB obfuscation:

• We require that the description of the obfuscated code be pseudorandom when C is a (puncturable) pseudorandom function, as elaborated above.  
• We require the oracle Turing machine S to be asymptotically as efficient as the Turing machine A (see Item 2).  
• We require not only that a single bit be preserved, but also that the mean squared error be preserved. This is stronger than standard single-bit VBB, but it seems weaker than ideal obfuscation, which preserves arbitrarily many bits about the obfuscated circuit.

However, there is one important point which prevents known impossibility results from applying to our setting, to the best of our knowledge:

• We need there to exist at least one pseudorandom function for which such an obfuscation exists. We do not need an obfuscation scheme that works for all (puncturable) pseudorandom functions.

As the functions witnessing the impossibility of VBB are contrived, there is plausibly some hope that such a VBB would exist for at least one pseudorandom function.

<!-- page 22 -->

<span id="page-21-0"></span>

## 4.2 Computations on directed acyclic graphs

Recall that our random oracle error sum conjecture can be expressed in terms of decision trees, per Conjecture 4.2. While this conjecture remains open, we are able to prove the special case in which the decision tree is a directed acyclic graph (DAG), which we believe provides substantial evidence for the general conjecture.

To evaluate a DAG, each vertex  $v$  independently chooses one of its children according to disjoint queries to an oracle  $f$ . We call this random child  $f(v)$ . Each decision tree corresponds to one of a set  $X$  of source vertices in the DAG and follows the chosen children until encountering a terminal sink, which we require to be one of  $\{\pm 1\}$ , and takes that value. We write  $f^*(v)$  for the terminal sign reached from  $v$ , and for a source  $x$  we write  $x^f$  for the path of chosen children from  $x$  under  $f$ . Just as we set a max depth for decision trees, we set a maximum path length of  $k$ .

We wish to estimate the average sign

$$E^f := \mathbb{E}_{x \sim X} [f^*(x)].$$

Note that DAGs permit a partial ordering by their maximum distance to the sinks. Further, by adding vertices with deterministic children we can arrange the layers

$$V_0 = X, \ V_1, \ V_2, \ \dots, \ V_k = \{\pm 1\},$$

with every edge going from  $V_i$  to  $V_{i+1}$ . The inserted transitions are known, so this does not increase the real query cost.

The main result of this section is an algorithm that achieves constant cumulative squared error for DAGs:

**Theorem 1.2.** *Let  $G$  be any depth- $k$  DAG with source set  $X$  and sink set  $\{\pm 1\}$ . Let  $F$  be the set of functions mapping each non-sink node in  $G$  to one of its children, and for any  $x \in X$  and  $f \in F$ , let  $f^*(x) \in \{\pm 1\}$  be the sink reached from  $x$  by repeatedly applying  $f$ . Then there exist procedures  $\text{Est}_m(f)$  making  $mk$  queries to  $f$  such that*

$$\sum_{m=1}^{\infty} \mathbb{E}_{f \in F} \left[ (\mathbb{E}_{x \sim X} [f^*(x)] - \text{Est}_m(f))^2 \right] \leq O(1).$$

<span id="page-21-1"></span>

## 4.2.1 Updating on random runs does not suffice

A natural strategy is to pick sources uniformly at random, follow their path under f querying all unseen vertices along the way then do a Bayesian update on all queries seen. This is essentially sampling with the natural affordances of the query complexity setting given to it. We show a simple counterexample where this has unbounded cumulative squared error.

Consider a complete layered DAG where f(v) is chosen uniformly from the next layer down and with

$$w_i := |V_i| = 10^{k+1-i} \quad (0 \leq i < k),$$

<!-- page 23 -->

What will happen is that roughly equal fractions of each layer will flow into each vertex of lower layers. This means each layer contributes  $\Omega(1/w_i)$  to the squared error, takes  $\Omega(w_i)$  samples to resolve which each take  $\Omega(i)$  new queries. This combines to  $\Omega(1)$  cumulative squared error per layer.

*Proof.* Fix a layer  $V_i$ . After  $\leq 10^{k-i}$  completed samples, a simple union bound using the probabilities of intersecting earlier samples at each layer gives  $\Pr[\text{a new sample queries new vertices up to } V_i] > 1 - \frac{1}{9}$ . Therefore

<span id="page-22-2"></span>
$$\mathbb{E}[C_i] > \frac{8}{9}i(w_{i+1} - w_{i+2}) \quad (1)$$

Where

$$C_i := \# \text{ of queries above } V_i \text{ from } w_{i+2} \text{ to } w_{i+1} \text{ samples}$$

We can then charge these samples with the error purely down to the unqueried of  $V_i$ , giving all oracle values above and below for free. The unknown part of  $E^f$  is now independent uniform samples from  $V_{i+1}$  weighted by  $M(v)$ , the proportion of sources that are ancestors of v, so the squared error is

$$\mathbb{E} \left[ \text{Var}_{u \sim V_{i+1}}[f^*(u)] \sum_{v \in V_i \text{ unqueried}} M(v)^2 \right]$$

The first term is dependent on only the oracle below  $V_i$  and the second only on the upper oracle so they factor and we can consider them separately. For the second term we note from before that

$$\mathbb{E} \left[ \sum_{v \in V_i \text{ unqueried}} M(v) \right] > \frac{8}{9}$$

Therefore

<span id="page-22-0"></span>
$$\mathbb{E} \left[ \sum_{v \in V_i \text{ unqueried}} M(v)^2 \right] > \frac{8}{9w_i} \quad (2)$$

Whereas the first term is equal to the chance of two randomly chosen vertices in  $V_{i-1}$  terminating in different signs. So by a similar argument

<span id="page-22-1"></span>
$$\mathbb{E}[\text{Var}_{u \sim V_{i+1}}[f^*(u)]] > 1 - \frac{1}{2} - \frac{1}{9} \quad (3)$$

First we split the cumulative squared error into the stages based on layer.

$$\sum_{m=1}^{\infty} \mathbb{E}_{f \in F} [(\mathbb{E}_{x \sim X} [f^*(x)] - \text{Est}_m(f))^2]$$

<!-- page 24 -->

$$> \sum_{i=1}^k \mathbb{E} \left[ \left\lfloor \frac{C_{k-i}}{k} \right\rfloor \cdot \left( \text{Var}_{u \sim V_{k-i+1}}[f^*(u)] \sum_{v \in V_{k-i} \text{unqueried}} M(v)^2 \right) \right]$$

Then note that (2)(3) are still true when conditioned on the upper parts of the  $w_{i+1}$  runs which determines the cost bounded in (1). Therefore we can factor the expectation and re-index to get

$$\geq \sum_{i=0}^{k-1} \Omega \left( \left\lfloor \frac{iw_i}{k} \right\rfloor \cdot 1 \cdot \frac{1}{w_i} \right) = \Omega(k). \quad \square$$

#### 4.2.2 Proof for general DAGs

We now use a different strategy to successfully prove Theorem 1.2.

**One  $\alpha$ -stage.** Our algorithm runs in dyadic stages, where in each stage we target a given mean squared error  $\alpha \in (0, 1]$ . We do this by constructing a hybrid oracle, partly from the true oracle  $f$  and partly from a simulated oracle  $\tilde{f}$ . Here  $\tilde{f}$  is generated from the same known distribution as  $f$ , so that the two are i.i.d. Because it is a simulation, we will only have to pay for the parts of the hybrid oracle drawn from  $f$ . We construct the hybrid oracle  $H = H_\alpha$  by sending mass through the DAG. Initially each source carries mass  $1/|V_0|$ . Process the layers from top to bottom. If total mass  $M(v)$  reaches an internal vertex  $v$ , let

$$H(v) = \begin{cases} f(v), & M(v) > \alpha, \\ \tilde{f}(v), & M(v) \leq \alpha, \end{cases}$$

and send all of  $M(v)$  to  $H(v)$ . We call  $v$  *heavy* in the first case and *light* in the second. The stage queries exactly the heavy vertices. If it runs to completion, we can compute the average sign under the hybrid oracle

$$E^H = \mathbb{E}_{x \sim X}[H^*(x)]$$

and output this as an estimate. We also give the stage a query budget of

$$B(\alpha) := \lceil 3(\mu_\alpha + k \log(e/\alpha)) \rceil,$$

where  $\mu_\alpha$  is the expected number of queries needed to complete the stage. If it hits the budget before completion, it simply outputs 0. This is motivated by the following lemma, showing that the risk of hitting the budget only adds an additional  $\alpha$  to the squared error.

**Lemma 4.4** (budget cap). *Let  $C_\alpha$  be the number of queries needed to complete a stage. Then for every  $0 < \nu \leq 1$ ,*

$$\Pr[C_\alpha > 3(\mu_\alpha + k \log(e/\nu))] \leq \nu.$$

<!-- page 25 -->

*Proof.* Let  $H_v$  denote the event that  $v$  is heavy and  $N_\ell$  the number of heavy vertices in layer  $\ell$ , so that  $C_\alpha = \sum_{\ell=0}^{k-1} N_\ell$  and  $\mu_\alpha = \sum_{\ell=0}^{k-1} \mathbb{E}[N_\ell]$ . First we note that the heaviness of vertices on the same layer has non-positive correlation,<sup>9</sup> and therefore for every integer  $r \geq 0$ ,

$$\begin{aligned} \mathbb{E} \binom{N_\ell}{r} &= \sum_{\{v_1, \dots, v_r\} \in V_\ell^{(r)}} \Pr[H_{v_1} \cap \dots \cap H_{v_r}] \\ &\leq \sum_{\{v_1, \dots, v_r\} \in V_\ell^{(r)}} \prod_{i=1}^r \Pr[H_{v_i}] \leq \frac{1}{r!} \left( \sum_{v \in V_\ell} \Pr[H_v] \right)^r = \frac{\mathbb{E}[N_\ell]^r}{r!}. \end{aligned}$$

This result gives

$$\begin{aligned} \mathbb{E}[e^{N_\ell}] &= \mathbb{E}[(1 + (e - 1))^{N_\ell}] = \sum_{r \geq 0} (e - 1)^r \mathbb{E} \binom{N_\ell}{r} \\ &\leq \sum_{r \geq 0} \frac{(e - 1)^r}{r!} \mathbb{E}[N_\ell]^r = \exp((e - 1) \mathbb{E}[N_\ell]). \end{aligned}$$

Now we can use Hölder's inequality to combine layers and then apply this result to get

$$\begin{aligned} \mathbb{E}[e^{C_\alpha/k}] &= \mathbb{E} \left[ \prod_{\ell=0}^{k-1} e^{N_\ell/k} \right] \leq \prod_{\ell=0}^{k-1} (\mathbb{E}[e^{N_\ell}])^{1/k} \\ &\leq \prod_{\ell=0}^{k-1} \exp \left( \frac{(e - 1) \mathbb{E}[N_\ell]}{k} \right) = \exp \left( \frac{(e - 1) \mathbb{E}[C_\alpha]}{k} \right). \end{aligned}$$

Then by using Markov's inequality we get, for any  $s \geq 0$ ,

$$\Pr[C_\alpha > s] \leq e^{-s/k} \mathbb{E}[e^{C_\alpha/k}] \leq \exp \left( \frac{(e - 1) \mu_\alpha - s}{k} \right).$$

In particular, taking

$$s = 3(\mu_\alpha + k \log(e/\nu))$$

gives

$$\begin{aligned} \Pr[C_\alpha > s] &\leq \exp \left( \frac{(e - 1 - 3) \mu_\alpha}{k} - 3 \log(e/\nu) \right) \\ &\leq \exp(-3 \log(e/\nu)) = e^{-3} \nu^3 \leq \nu. \quad \square \end{aligned}$$

<span id="page-24-1"></span><span id="page-24-0"></span>

---

<sup>9</sup>Every pair of minimal configurations of paths that make distinct vertices heavy ( $\alpha$  paths from sources to each vertex) are either disjoint and thus independent or intersect then split apart thus inconsistent.

<!-- page 26 -->

Lemma 4.5 (stage error).

$$\mathbb{E} \left[ \left( E^f - E^{H_\alpha} \right)^2 \right] \leq 6\alpha,$$

hence a stage (with its budget cap at  $\nu = \alpha$ ) has mean squared error  $\leq 7\alpha$ .

*Proof.* First we note that  $H \stackrel{d}{=} f$ , because oracle values are independent between vertices and the choice of oracle in  $H$  depends only on prior vertices. Further, we can consider the probability of the values of  $f$  and  $H$  at sets of vertices, and so long as these sets are disjoint for each oracle, we can swap between the two oracles at any vertex without changing the probability.

For a source  $x$ , recall  $x^f$  denotes the path traced from  $x$  under  $f$ , and similarly  $x^H$  under  $H$ . Now we begin and say, for  $X, Y$  independent uniform sources,

$$\mathbb{E} \left[ \left( E^f - E^H \right)^2 \right] = 2(\mathbb{E}[H^*(X) H^*(Y)] - \mathbb{E}[H^*(X) f^*(Y)]).$$

Enumerating over all paths of X, Y , we find that when they do not intersect, each path pair has the same probability whether Y runs under f or under H. When they do intersect, the first term is 1, and when they intersect at a heavy vertex, so is the second. This leaves us with

$$2 \, \mathbb{E} \left[ \mathbb{1} \{ X^H \text{ first intersects } Y^f \text{ at a light vertex} \} (1 - H^*(X) f^*(Y)) \right].$$

Also, once at that first light intersection,  $H^*(X)$  and  $f^*(Y)$  have non-negative correlation, giving

$$\leq 2\Pr\left[X^H \text{ first intersects } Y^f \text{ at a light vertex}\right].$$

We say a path has been spiked once it simultaneously encounters, for the first time, an α-fraction of the source paths. In particular, once spiked, a path must be heavy from then on, and therefore we have

$$\leq 2 \Pr \left[ Y^f \text{ intersects } X^H \text{ before } X^H \text{ gets spiked} \right].$$

Now this concerns only first intersections, so it can be determined without ever needing to know  $f$  and  $H$  at any vertex simultaneously. Therefore, as noted above, we can exchange  $Y^f$  with  $Y^H$  and get

$$= 2 \Pr[Y^H \text{ intersects } X^H \text{ before } X^H \text{ gets spiked}].$$

We now focus on bounding this quantity. We split it into  $\Pr[X^H$  intersects  $Y^H$  while light], which by definition is at most  $\alpha$ , and  $\Pr[X^H$  intersects  $Y^H$  while heavy but before being spiked], which implies that  $Y^H$  is light just before the intersection, where it gets spiked. This means that for

<!-- page 27 -->

a fixed  $Y$  there is at most one vertex  $v$  — the one where  $Y^H$  is spiked — that all the corresponding unspiked  $X$ ’s are upstream of. To find all the unspiked sources, we traverse the inflow tree of  $v$  upwards: while the current vertex has mass  $> 2\alpha$ , all but the heaviest parent get spiked at the current vertex, so we go up through the heaviest parent until we reach mass  $< 2\alpha$ . All the unspiked sources are still upstream, giving a bound of  $2\alpha$  on the second probability, and

$$\Pr[Y^H \text{ intersects } X^H \text{ before } X^H \text{ gets spiked}] \leq \alpha + 2\alpha = 3\alpha.$$

Therefore

$$\mathbb{E}\left[(E^f - E^H)^2\right] \leq 6\alpha.$$

For the capped stage, by [Lemma 4.4](#) with  $\nu = \alpha$ , the budget is exceeded with probability at most  $\alpha$ , and on that event the stage outputs 0 while  $E^f \in [-1, 1]$ , adding at most  $\alpha$  to the squared error, for a total of  $7\alpha$ .  $\square$ 

**Proof of Theorem 1.2.** Take  $\alpha_j = 2^{-j}$  and  $B_j = B(\alpha_j)$ ,  $\mu_j = \mu_{\alpha_j}$ . We run the  $\alpha_j$ -stages sequentially for  $j = 0, 1, 2, \dots$ , outputting 0 at first and then the estimate of the most recent stage to have completed. Since during the  $B_{j+1}$  queries of stage  $j + 1$  we suffer the squared error of stage  $j$ , this gives an error sum of

$$\leq B_0 + \sum_{j \geq 0} 7\alpha_j \cdot B_{j+1}.$$

We notice that

$$\sum_{j \geq 0} \alpha_j \mu_j = \sum_{\ell} \sum_{v \in V_{\ell}} \mathbb{E} \left[ \sum_{j: \alpha_j < M(v)} 2^{-j} \right] \leq \sum_{\ell} \sum_{v \in V_{\ell}} \mathbb{E}[2M(v)] = 2k,$$

with the last equality due to the total mass in each layer being 1.

Using this, we can substitute in the definition of  $B_j$ , together with  $\lceil x \rceil \leq x + 1$ ,  $\alpha_j = 2\alpha_{j+1}$ , and  $\mu_0 \leq 2k$ , and get

$$\begin{aligned} B_0 + \sum_{j \geq 0} 7\alpha_j B_{j+1} &\leq 3\mu_0 + 3k + 1 + 7 \sum_{j \geq 0} \alpha_j (3\mu_{j+1} + 3k \log(e/\alpha_{j+1}) + 1) \\ &\leq 6k + 3k + 1 + 42 \sum_{j \geq 0} \alpha_{j+1} \mu_{j+1} + 21k \sum_{j \geq 0} 2^{-j} (1 + (j + 1) \log 2) + 14 \\ &\leq 9k + 1 + 42 \cdot 2k + 21k \cdot 6 + 14 \\ &= O(k) \end{aligned}$$

<span id="page-26-0"></span>Normalizing the query cost by the path length  $k$  — that is, letting  $\text{Est}_m$  be the output after  $mk$  queries — gives cumulative squared error  $O(1)$ , as claimed.  $\square$ 

<!-- page 28 -->

Remark 4.6. We note that the algorithm described here can be run on a larger class than DAGs: in fact, it can run on any family of decision trees for which there is a partial ordering of queries to the oracle respected by the order in which each decision tree makes its queries. We conjecture that this algorithm achieves finite error sum in this larger class. However, we note that a version of Lemma 4.4 is not true there, and Lemma 4.5 alone would not imply finite error sum, so a new approach would likely be needed.

<span id="page-27-1"></span>

## 5 Computational instances

Having studied the communication and query complexity settings, we return to our original computational complexity setting, and our average-case computational error sum conjecture, Conjecture 2.1. By varying the model M, we can produce a wide array of different average-case estimation problems. In this section, we study three of these: k-CNF formulas, tensor contractions, and linear networks. In each case, we exhibit a sequence of estimators with constant cumulative squared error.

<span id="page-27-0"></span>

## 5.1 k-CNF formulas

One special case of our average-case computational error sum conjecture concerns the class of  $k$ -CNFs, viewed as functions from  $\{\pm 1\}^N$  to  $\{0, 1\}$ . We take  $L = \Theta(N)$  independent clauses, each formed by choosing  $k$  distinct variables uniformly and assigning them independent uniform signs. Let  $V_i$  be the set of variables used in the  $i$ th clause, and  $\epsilon_{iv} \in \{\pm 1\}$  the sign of  $v \in V_i$ . Let  $c_i(\theta, x)$  be the satisfaction indicator of clause  $i$ . The overall function is

$$M(\theta, x) := \prod_{i=1}^L c_i(\theta, x).$$

An evaluation examines  $kL$  literals, so  $m$  independent samples takes time  $O(mkL)$ .

**Theorem 5.1** (Error sum bound for random  $k$ -CNFs). *For every  $1 \leq k \leq N$ , there exists an estimator  $A_m(\theta)$  computable in  $O(mkL)$  time such that*

$$\sum_{m \geq 1} \mathbb{E}_\theta \left[ (A_m(\theta) - \widehat{M(\theta, \cdot)}(\emptyset))^2 \right] \leq (1 - 2^{-k})^L \leq 1.$$

Moreover,  $A_m(\theta)$  is exact when  $m \geq 2^N$ .

The structure of A is inspired by the ideas of subsection 3.1: that a product of functions can be approximated by projecting the earlier functions onto the eigenbasis of the second moment of the later functions. In this case, that eigenbasis has a simple description: the low degree Fourier modes/monomials in the xs. In other words, our

<!-- page 29 -->

algorithm is simple: treat each clause as a polynomial, multiply in one at a time, and truncate to the most important Fourier modes (which often happen to be the lowest-degree modes).

A proof of Theorem 5.1 can thus be decomposed into two lemmas: one confirming that the multiplication and project can indeed be performed in time $O(mkL)$, and one confirming that the proposed $A$ has the error sum property (because $M$ is a product of $L$ functions and subsection 3.1 only applies to pairs of functions, this doesn’t hold automatically).

For  $S \subseteq [N]$ , write

$$\chi_S(x) := \prod_{v \in S} x_v, \quad \hat{f}(S) := 2^{-N} \sum_{x \in \{\pm 1\}^N} f(x) \chi_S(x).$$

We will make use of the convolution theorem

$$\widehat{fg}(S) = \sum_{T \subseteq [N]} \widehat{f}(T) \widehat{g}(S \triangle T).$$

Define

$$\omega_i(S) := \prod_{v \in S \cap V_i} (-\epsilon_{iv}),$$

with the empty product equal to 1. Then the Fourier transform of a single clause can be written

$$\hat{c}_i(S) = \mathbf{1}_{\{S=\emptyset\}} - 2^{-k} \mathbf{1}_{\{S \subseteq V_i\}} \omega_i(S).$$

In particular, with

$$p := 1 - 2^{-k},$$

we have

$$\hat{c}_i(\emptyset) = p, \quad |\hat{c}_i(S)| = 2^{-k} \quad (\emptyset \neq S \subseteq V_i), \quad \sum_{S \subset [N]} \hat{c}_i(S)^2 = p.$$

For  $0 \leq i < L$ , define the second-moment kernel of the unseen suffix by

$$K_i(x, y) := \mathbb{E}_{\theta_{>i}} \left[ \prod_{j=i+1}^{L} c_j(\theta, x) \prod_{j=i+1}^{L} c_j(\theta, y) \right].$$

The Fourier characters diagonalize the associated kernel operator. We define its eigenvalues  $\Lambda_{L-i}(S)$  by

$$2^{-N} \sum_{y \in \{\pm 1\}^N} K_i(x, y) \chi_S(y) = \Lambda_{L-i}(S) \chi_S(x).$$

 $\Lambda_q(S)$  is the expected squared Fourier weight of  $\chi_S$  in a  $q$ -clause suffix. Note that by symmetry  $\Lambda_q(S)$  should depend on  $S$  only through its size  $|S|$ .

<!-- page 30 -->

Fix a deterministic total order on Fourier labels to break ties. For any function  $a$  on Fourier labels, let  $\text{Top}_m(a)$  denote the first  $\min\{m, 2^N\}$  labels when labels are ordered by decreasing  $a$ , with ties resolved by this fixed order. For  $1 \leq i < L$ , define

$$\mathcal{C}_i^{(m)} := \text{Top}_m(\Lambda_{L-i}),$$

and define the final retained set separately by

$$\mathcal{C}_L^{(m)} := \{0\}.$$

Thus each internal layer retains the  $m$  characters with greatest expected squared weight in the unseen suffix; the final layer retains only the constant character.

For width  $m$ , let  $f_i^{(m)}$  denote the retained polynomial after examining the first  $i$  clauses. Beginning with

$$f_0^{(m)} := 1,$$

the estimator performs

$$f_i^{(m)} = P_{\mathcal{C}_i^{(m)}}(c_i f_{i-1}^{(m)}), \quad 1 \leq i \leq L,$$

where Fourier projection is defined by

$$\widehat{P_{\mathcal{C}} g}(S) := \mathbf{1}_{\{S \in \mathcal{C}\}} \widehat{g}(S).$$

The returned estimate is

$$\widehat{f}_L^{(m)}(0).$$

Set  $A_m(\theta) := \hat{f}_L^{(m)}(\emptyset)$ . For  $m \geq 2^N$ , every internal Fourier label is retained, so this estimate is exact.

<span id="page-29-0"></span>**Lemma 5.2 (runtime).** *For fixed precomputed sets  $\mathcal{C}_i^{(m)}$ , the estimator  $A_m(\theta)$  can be evaluated in  $O(mkL)$  time.*

*Proof.* Although  $c_i$  has  $2^k$  Fourier coefficients, we apply it using the De Morgan decomposition

$$c_i(\theta, x) = 1 - 2^{-k} \prod_{v \in V_i} (1 - \epsilon_{iv} x_v).$$

For a Fourier polynomial  $g$ , write

$$\text{supp}(\widehat{g}) := \{S \subseteq [N] : \widehat{g}(S) \neq 0\}.$$

Define

$$\widehat{H}_i^{(m)}(R) := \sum_{\substack{A \subseteq V_i \\ R \cup A \in \text{supp}(\widehat{f}_{i-1}^{(m)})}} \omega_i(A) \widehat{f}_{i-1}^{(m)}(R \cup A), \quad R \subseteq [N] \setminus V_i.$$

<!-- page 31 -->

Thus  $\widehat{H}_i^{(m)}(R)$  is the  $R$ th Fourier coefficient of  $f_{i-1}^{(m)}$  after the variables in  $V_i$  have been fixed to the assignment rejected by  $c_i$ . Each retained coefficient of  $f_{i-1}^{(m)}$  appears in exactly one such sum.

Assume the sets  $\mathcal{C}_i^{(m)}$  are precomputed and Fourier coefficients are stored sparsely. Computing the outside label and sign costs  $O(k)$  per retained coefficient, so all nonzero values of  $\widehat{H}_i^{(m)}$  are obtained in  $O(mk)$  time.

Once  $\widehat{H}_i^{(m)}$  has been constructed,

$$\widehat{f_{i-1}^{(m)} c_i}(T) = \widehat{f_{i-1}^{(m)}}(T) - 2^{-k} \omega_i(T \cap V_i) \widehat{H}_i^{(m)}(T \setminus V_i).$$

The next retained polynomial therefore has coefficients

$$\widehat{f}_i^{(m)}(T) = \mathbf{1}_{\{T \in \mathcal{C}_i^{(m)}\}} \left( \widehat{f}_{i-1}^{(m)}(T) - 2^{-k} \omega_i(T \cap V_i) \widehat{H}_i^{(m)}(T \setminus V_i) \right).$$

The update costs  $O(mk)$  per clause and hence  $O(mkL)$  overall.  $\square$ 

**Lemma 5.3 (error).** *The estimator above satisfies*

$$\sum_{m \geq 1} \mathbb{E}_\theta \left[ (A_m(\theta) - \widehat{M(\theta, \cdot)}(\varnothing))^2 \right] \leq (1 - 2^{-k})^L.$$

*Proof.* Expanding the constant coefficient gives

$$\widehat{M(\theta, \cdot)}(\varnothing) = \sum_{T_1, \dots, T_{L-1}} \prod_{i=1}^L \widehat{c}_i(T_i \triangle T_{i-1}), \quad T_0 = T_L = \varnothing.$$

The estimator keeps precisely the histories with  $T_i \in \mathcal{C}_i^{(m)}$  for  $i < L$ . Distinct histories are orthogonal: independence and the diagonal second moments force their increments, hence the histories themselves, to be uncorrelated. Define the probability distribution

$$\beta(S) := \frac{1}{p} \mathbb{E}_\theta [\widehat{c}_i(S)^2] = \begin{cases} p, & S = \varnothing, \\ \frac{4^{-k} \binom{k}{|S|}}{p} \frac{1}{|S|}, & 1 \leq |S| \leq k, \\ 0, & |S| > k. \end{cases}$$

Let  $Z_1, Z_2, \dots$  be independent Fourier labels with law  $\beta$ , and set

$$X_0 := \varnothing, \quad X_q := Z_1 \triangle \cdots \triangle Z_q.$$

Write  $\mathbb{P}_{\text{rw}}$  and  $\mathbb{E}_{\text{rw}}$  for this walk. Repeated use of the convolution theorem gives

$$\Lambda_q(S) = p^q \beta^{*q}(S) = p^q \mathbb{P}_{\text{rw}}(X_q = S),$$

<!-- page 32 -->

where  $*$  denotes XOR convolution. In words, the eigenvalue of a Fourier mode  $S$  when there are  $q$  monomials left is precisely the probability that the Fourier-space walk lands on  $S$  after  $q$  steps. A history has expected squared weight

$$\prod_{i=1}^L p\beta(T_i \triangle T_{i-1}) = p^L \prod_{i=1}^L \beta(T_i \triangle T_{i-1}),$$

namely  $p^L$  times its random-walk probability. Therefore

<span id="page-31-0"></span>
$$\begin{aligned} \mathbb{E}_\theta \left[ \left( \widehat{f}_L^{(m)}(0) - \widehat{M(\theta, \cdot)}(0) \right)^2 \right] \\ = p^L \mathbb{P}_{\text{rw}} \left( X_L = 0, \quad \exists i < L : X_i \notin \mathcal{C}_i^{(m)} \right). \end{aligned} \quad (1)$$

Let  $r_i(S)$  be the rank of  $S$  in the layer- $i$  ordering by decreasing  $\Lambda_{L-i}$ . Define

$$R := \max_{1 \leq i < L} r_i(X_i)$$

The event in **1** is precisely  $\{X_L = 0, R > m\}$ . We thus obtain

<span id="page-31-3"></span>
$$\begin{aligned} \sum_{m=1}^{\infty} \mathbb{E}_\theta \left[ \left( \widehat{f}_L^{(m)}(0) - \widehat{M(\theta, \cdot)}(0) \right)^2 \right] \\ = p^L \mathbb{E}_{\text{rw}} [(R - 1) \mathbf{1}_{X_L=0}]. \end{aligned} \quad (2)$$

For  $y \neq \emptyset$ , let  $A_y$  be the event that  $X_i \triangle y$  precedes  $X_i$  at some layer  $i < L$ . Equivalently, it is the event that after some number  $i$  steps of the random walk, it is more likely that the walk will terminate at  $y$  than at  $\emptyset$ . At the first prefix where this occurs, the definition of the ordering gives

$$\mathbb{P}_{\text{rw}}(X_L = y \mid \text{prefix}) \geq \mathbb{P}_{\text{rw}}(X_L = \emptyset \mid \text{prefix}).$$

The first-occurrence prefixes are disjoint, so

<span id="page-31-1"></span>
$$\mathbb{P}_{\text{rw}}(X_L = \emptyset, A_y) \leq \mathbb{P}_{\text{rw}}(X_L = y). \quad (3)$$

At a layer attaining rank  $R$ , its  $R - 1$  predecessors correspond to distinct nonempty labels  $y$ . Hence

<span id="page-31-2"></span>
$$R - 1 \leq \sum_{y \neq \emptyset} \mathbf{1}_{A_y}. \quad (4)$$

Combining equations **3** and **4** gives

$$\mathbb{E}_{\text{rw}} [(R - 1) \mathbf{1}_{\{X_L=\emptyset\}}] \leq \sum_{y \neq \emptyset} \mathbb{P}_{\text{rw}}(X_L = y) = 1 - \mathbb{P}_{\text{rw}}(X_L = \emptyset).$$

<!-- page 33 -->

Combining this with (2) and

$$\Lambda_L(0) = p^L \mathbb{P}_{\text{rw}}(X_L = 0),$$

we obtain the slightly stronger bound

$$\begin{aligned} \sum_{m=1}^{\infty} \mathbb{E}_{\theta} \left[ \left( \widehat{f_L^{(m)}(0) - \widehat{M(\theta, \cdot)}(0)} \right)^2 \right] \\ \leq p^L - \Lambda_L(0) \leq p^L = (1 - 2^{-k})^L \leq 1. \end{aligned}$$

□

The theorem follows by combining the runtime and error lemmas with the exactness observation above.

<span id="page-32-0"></span>

## 5.2 Tensor contractions

For our purposes, a *tensor contraction* is a function from a collection of input tensors to a scalar evaluated by summing over products of entries of the input tensors along shared indices. We graphically represent tensor contraction as a *tensor network*: each input tensor is drawn as a node, and edges between tensors represent shared summed indices between them.

In this section, we consider the problem of estimating the evaluation of a tensor network where each input tensor has i.i.d. standard Gaussian entries. We exhibit a simple mechanistic estimator that uses the *Wick decomposition* to achieve finite cumulative squared error relative to the per-sample variance<sup>10</sup> of the Monte Carlo estimator that draws indices uniformly at random. We also show that a modification of this algorithm again achieves finite cumulative squared error in a richer setting where a subset of the input tensors themselves are sampled and the rest are contracted in optimal order.

Sections 5.2.1 to 5.2.4 introduce the basic concepts. Section 5.2.5 presents and proves the main result for index sampling and Section 5.2.6 introduces the tensor-sampled result, with proof deferred to Section A.

<span id="page-32-2"></span>

### 5.2.1 Tensor networks

As an example, let  $A \in \mathbb{R}^{n \times n \times n}$  and  $B \in \mathbb{R}^{n \times n}$  both with i.i.d. entries drawn from  $\mathcal{N}(0, 1)$ . Consider the function  $M: \mathbb{R}^{n \times n \times n} \times \mathbb{R}^{n \times n} \rightarrow \mathbb{R}$  defined by

<span id="page-32-3"></span>
$$M(A, B) := \sum_{\iota_1, \iota_2, \iota_3, \iota_4=1}^n A_{\iota_1 \iota_2 \iota_3} A_{\iota_1 \iota_2 \iota_4} B_{\iota_3 \iota_4}. \quad (5)$$

<span id="page-32-1"></span>

---

<sup>10</sup>The most natural choice of input tensor distribution is Gaussian, so the function whose mean we wish to estimate is unbounded, contrasting with the  $[-1, 1]$ -valued functions elsewhere in this paper. Thus it only makes sense to ask for finite cumulative squared error relative to per-sample variance.

<!-- page 34 -->

This can be thought of as a multilinear map on two copies of A and one of B.

To represent  $M$  as a tensor network, we draw a node for each of the input tensors  $(A, A, B)$ , and draw an edge for each summed index  $\iota_1, \iota_2, \iota_3, \iota_4$ , with edges incident to precisely the tensors that share that index in the sum defining  $M$ . That is,

<span id="page-33-0"></span>

*[Diagram: $M(A, B) =$ a tensor network with nodes $A$ (top), $A^{\mathsf{T}}$ (bottom) and $B$; the edge $\iota_1$ is an outer arc joining the left sides of $A$ and $A^{\mathsf{T}}$, the edge $\iota_2$ an inner arc joining them, the edge $\iota_3$ joins $A$ to $B$, and the edge $\iota_4$ joins $B$ to $A^{\mathsf{T}}$. Equation (6).]*

Since the input tensors are not symmetric, we attempt to represent each *slot* (index argument) of each tensor by consistent visual placement of incident edges. In this example, the bottom  $A$  is transposed to denote that its first two slots (the left two incident edges) are swapped: both copies of  $A$  have  $\iota_1$  and  $\iota_2$  in the first and second slots, respectively, as defined in (5), but in (6) the top  $A$  has  $\iota_1$  above  $\iota_2$  on the left, while the bottom  $A$  has  $\iota_2$  above  $\iota_1$ .

## 5.2.2 The Monte Carlo estimator

The natural Monte Carlo estimator  $\text{Est}_{\text{samp}}$  of  $M(A, B)$  draws independent uniform samples of the index tuple  $\iota = (\iota_1, \iota_2, \iota_3, \iota_4) \in [n]^4$  in order to estimate the mean of the summand of (5) over  $\iota$ , then rescales by  $n^4$  (the number of index tuples) to get an estimate for the sum. That is,

$$\begin{aligned} M(A, B) &= \mathbb{E}_{\iota_1,\iota_2,\iota_3,\iota_4 \sim \text{Unif}([n])} \Big[ \underbrace{n^4 A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4} B_{\iota_3\iota_4}}_{=: M(A, B, \iota_1,\iota_2,\iota_3,\iota_4)} \Big], \\ \text{Est}_{\text{samp}}(A, B, m) &= \frac{n^4}{m} \sum_{t=1}^m A_{\iota_1^{(t)}\iota_2^{(t)}\iota_3^{(t)}} A_{\iota_1^{(t)}\iota_2^{(t)}\iota_4^{(t)}} B_{\iota_3^{(t)}\iota_4^{(t)}} \\ & \qquad \iota_1^{(t)}, \iota_2^{(t)}, \iota_3^{(t)}, \iota_4^{(t)} \sim \text{Unif}([n]) \text{ i.i.d.} \end{aligned}$$

Note that we define  $M(A, B, \iota)$  to include the rescaling factor  $n^4$ , so that its expectation over  $\iota$  is exactly  $M(A, B)$ .

What is the mean squared error of this  $\text{Est}_{\text{samp}}$ , in expectation over the input tensors  $A, B$ ? Intuitively, since all entries of  $A, B$  are  $\Theta(1)$ , the variance of  $n^{-4}M(A, B, \iota)$  over  $\iota$  with  $A, B$  held fixed is also  $\Theta(1)$ , and

$$\begin{aligned} \mathbb{E}_{A,B,\iota^{(t)}}\big[(M(A, B) - \text{Est}_{\text{samp}}(A, B, m))^2\big] &= \frac{1}{m} \mathbb{E}_{A,B}\big[\text{Var}_\iota[M(A, B, \iota) | A, B]\big] \\ &= \Theta\left(\frac{n^8}{m}\right). \end{aligned}$$

In general, the per-sample variance is always  $\Theta(n^{2|E|})$ , where  $|E|$  is the number of edges (Lemma 5.14).

<!-- page 35 -->

<span id="page-34-2"></span>

## 5.2.3 The Wick decomposition as a mechanistic estimator

Our mechanistic estimator decomposes $M$ into a sum of Wick terms and greedily sums up all that can be computed in the given computation budget. In the example of (5), there are two terms: we decompose the product of the $A$ copies into its mean and its fluctuation

$$A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4} = \underbrace{\delta_{\iota_1\iota_1} \delta_{\iota_2\iota_2} \delta_{\iota_3\iota_4}}_{= \mathrm{E}[A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4}]} + \underbrace{A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4} - \delta_{\iota_3\iota_4}}_{:= \langle A_{\iota_1\iota_2\iota_3}, A_{\iota_1\iota_2\iota_4} \rangle}.$$

(Here  $\delta$  is the Kronecker delta. Since  $A$  has i.i.d. standard Gaussian entries, two entries have covariance one if all their indices match, else zero. Of course  $\delta_{\iota_1 \iota_1} = 1$ , but we include it to illustrate the general pattern. ) We say that  $\langle A_{\iota_1 \iota_2 \iota_3}, A_{\iota_1 \iota_2 \iota_4} \rangle$  is the *Wick product* of  $A_{\iota_1 \iota_2 \iota_3}$  and  $A_{\iota_1 \iota_2 \iota_4}$ .

Substituting back into (5) gives

$$\begin{aligned} M(A, B) &= \sum_{\iota_1,\iota_2,\iota_3,\iota_4} (\delta_{\iota_1\iota_1} \delta_{\iota_2\iota_2} \delta_{\iota_3\iota_4} + A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4} - \delta_{\iota_3\iota_4}) B_{\iota_3\iota_4} \\ &= \underbrace{n^2 \sum_{\iota_3} B_{\iota_3\iota_3}}_{=: W_1} + \underbrace{\sum_{\iota_1,\iota_2,\iota_3,\iota_4} \langle A_{\iota_1\iota_2\iota_3}, A_{\iota_1\iota_2\iota_4} \rangle B_{\iota_3\iota_4}}_{=: W_2}, \end{aligned}$$

and we say that  $M(A, B) = W_1 + W_2$  is the Wick decomposition of  $M$  into Wick terms  $W_1$  and  $W_2$ .

Diagrammatically,

*[Diagram: an equation of three tensor networks. Left: a loop starting at the leg $\iota_1$ passes through $A$, the inner edge $\iota_2$ and $A^{\mathsf{T}}$; $A$ is joined to $B$ by the edge $\iota_3$, and $B$ is joined back to $A^{\mathsf{T}}$ by the edge $\iota_4$. Middle (after the equals sign): the $A$ pair is removed and replaced by closed loops for $\iota_1$ and $\iota_2$ and an edge pairing the $\iota_3$ slot with the $\iota_4$ slot of $B$. Right (after the plus sign): the same network as on the left, with angle brackets drawn around the $A$, $A^{\mathsf{T}}$ pair.]*

Notationally, two things have happened:

- • In  $W_1$ , we removed the  $A$  pair and replaced it with three new edges pairing each of the three  $A$ -slots, representing the Kronecker deltas from the mean. (Indeed *any* edge can be thought of as a Kronecker delta, saying that its corresponding slots are tied in the sum.) Each closed loop is a sum over an  $\iota_i \in [n]$  that appears nowhere else in the term, contributing a factor of  $n$ .
- • In  $W_2$ , we drew angle brackets around the  $A$  pair to denote the Wick product applied entrywise.

<span id="page-34-0"></span>

## 5.2.4 Isserlis’ theorem

<span id="page-34-1"></span>We now would like to bound the second moment of each Wick term. The following classical result is useful for such calculations.

<!-- page 36 -->

Theorem 5.4 (Isserlis). Let $Z_1, \dots, Z_{2k}$ be jointly Gaussian with mean zero. Then

$$\mathrm{E}[Z_1 \cdots Z_{2k}] = \sum_{\substack{\text{perfect matchings} \\ \sigma \text{ of } [2k]}} \prod_{\{i,j\} \in \sigma} \mathrm{E}[Z_i Z_j].$$

An obvious special case is the covariance of two standard Gaussians: in our running example, for  $\iota_3, \iota'_3 \in [n]$ ,

$$\mathrm{E}[B_{\iota_3\iota_3} B_{\iota_3'\iota_3'}] = \delta_{\iota_3\iota_3'}.$$

For fourth moments, there are three pairings $(12)(34), (13)(24), (14)(23)$, corresponding to three terms

$$\begin{aligned} \mathrm{E}[A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4} A_{\iota_1'\iota_2'\iota_3'} A_{\iota_1'\iota_2'\iota_4'}] = {} & \delta_{\iota_1\iota_1} \delta_{\iota_2\iota_2} \delta_{\iota_3\iota_4} \delta_{\iota_1'\iota_1'} \delta_{\iota_2'\iota_2'} \delta_{\iota_3'\iota_4'} \\ & + \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_3\iota_3'} \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_4\iota_4'} \\ & + \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_3\iota_4'} \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_4\iota_3'}. \end{aligned}$$

Note that the Wick product, by subtracting the mean from $A_{\iota_1\iota_2\iota_3} A_{\iota_1\iota_2\iota_4}$, cancels precisely the first term, corresponding to the pairing within the Wick product:

$$\begin{aligned} \mathrm{E}[\langle A_{\iota_1\iota_2\iota_3}, A_{\iota_1\iota_2\iota_4} \rangle \langle A_{\iota_1'\iota_2'\iota_3'}, A_{\iota_1'\iota_2'\iota_4'} \rangle] = {} & \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_3\iota_3'} \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_4\iota_4'} \\ & + \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_3\iota_4'} \delta_{\iota_1\iota_1'} \delta_{\iota_2\iota_2'} \delta_{\iota_4\iota_3'}. \end{aligned}$$

In fact, this is always the case. In general, when there are multiple factors, we form the Wick product by subtracting out not only the mean but also all lower-order interactions.

<span id="page-35-0"></span>Theorem 5.5 (Wick-Isserlis). Let $Z_1, \dots, Z_{2k}$ be jointly Gaussian with mean zero.

Define the Wick product to satisfy

$$\prod_{i=1}^l Z_i = \sum_{S \subseteq [l]} \mathbb{E}\Big[\prod_{i \in S} Z_i\Big] \langle Z_i : i \in [l] \setminus S \rangle$$

for any product of $l$ factors. Note that this uniquely defines a Wick product in terms of Wick products of strictly fewer factors. Then

$$\mathbb{E}[\langle Z_1, \dots, Z_k \rangle \langle Z_{k+1}, \dots, Z_{2k} \rangle] = \sum_{\sigma} \prod_{\{i,j\} \in \sigma} \mathbb{E}[Z_i Z_j],$$

where the sum is over perfect matchings  $\sigma$  of  $[2k]$  such that, if  $\sigma$  pairs  $i$  with  $j$ , then  $i \leq k < j$  or  $j \leq k < i$ .

<!-- page 37 -->

These calculations, along with the independence of  $A$  and  $B$ , immediately give

$$E_{A,B}[W_1^2] = n^4 \sum_{\iota_3, \iota'_3} \delta_{\iota_3 \iota'_3} = n^5$$

and

$$\begin{aligned} E_{A,B}[W_2^2] &= \sum_{\substack{\iota_1, \dots, \iota_4, \\ \iota'_1, \dots, \iota'_4}} \underbrace{\delta_{\iota_3 \iota'_3} \delta_{\iota_4 \iota'_4}}_{\mathrm{E}[B_{\iota_3 \iota_4} B_{\iota'_3 \iota'_4}]} \frac{(\delta_{\iota_1 \iota'_1} \delta_{\iota_2 \iota'_2} \delta_{\iota_3 \iota'_3} \delta_{\iota_4 \iota'_4} + \delta_{\iota_1 \iota'_1} \delta_{\iota_2 \iota'_2} \delta_{\iota_3 \iota'_4} \delta_{\iota_4 \iota'_3})}{\mathrm{E}[\langle A_{\iota_1 \iota_2 \iota_3}, A_{\iota_1 \iota_2 \iota_4} \rangle \langle A_{\iota'_1 \iota'_2 \iota'_3}, A_{\iota'_1 \iota'_2 \iota'_4} \rangle]} \\ &= n^4 + n^3. \end{aligned}$$

Diagrammatically,

$$E_{A,B} \left[ \begin{array}{cc} \iota'_1 & (\circ_2) & \text{---} B & \iota'_4 \\ & \iota'_3 & \\ & & \text{---} B & \\ \iota_1 & (\circ_2) & & \iota_4 \end{array} \right] = \begin{array}{c} (\circ_1) \\ \text{---} \\ (\circ_1) \end{array}$$

and

$$E_{A,B} \left[ \begin{array}{cc} \langle \iota'_1 & (\circ_2) & \text{---} A & \text{---} \iota'_4 \\ & \iota'_2 & \\ & & A^\top & \text{---} B \\ & & & \iota'_3 \end{array} \right] = \begin{array}{c} (\circ_1) \\ \text{---} \\ (\circ_1) \end{array} + \begin{array}{c} (\circ_2) \\ \text{---} \\ (\circ_2) \end{array},$$

where again we draw  $\delta$ 's as edges and now color-code them by slot for clarity. By Cauchy-Schwarz,<sup>11</sup> the second moment of  $W_1 + W_2$  is also  $O(n^5)$ .

We can now wrap up our warmup example. Given  $A$  and  $B$ , the term  $W_1 = n^2 \mathrm{tr}(B)$  takes  $\Theta(n)$  time to compute, while  $W_2$  (a sum over four indices) takes another  $\Theta(n^4)$ . Our mechanistic estimator is then

$$\mathrm{Est}(A, B, m) = \begin{cases} 0 & m < Cn, \\ W_1 & Cn \leq m < Cn^4, \\ W_1 + W_2 & m \geq Cn^4 \end{cases}$$

<span id="page-36-0"></span>

<sup>11</sup>In fact,  $W_1$  and  $W_2$  are orthogonal, though we do not need this fact.

<!-- page 38 -->

for a sufficiently large constant  $C > 0$ . For the first  $O(n)$  steps, its expected squared error is  $\mathrm{E}[(W_1 + W_2)^2] = O(n^5)$ ; for the next  $O(n^4)$  steps, its expected squared error is  $\mathrm{E}[W_2^2] = O(n^4)$ ; after that, it has enough time to compute  $M(A, B)$  exactly, and gets zero squared error. Thus its cumulative squared error is

$$\sum_{m=1}^{\infty} \mathbb{E}_{A,B}[(M(A, B) - \text{Est}(A, B, m))^2] = O(n \cdot n^5 + n^4 \cdot n^4) = O(n^8)$$

$$= O(\mathbb{E}_{A,B}[\text{Var}_\iota[M(A, B, \iota)|A, B]]),$$

finite relative to the per-sample variance.

Meanwhile, the näive estimator that computes  $M(A, B)$  all at once incurs  $\Theta(n^5)$  squared error for each of the  $\Theta(n^4)$  steps it takes to compute. Hence its cumulative squared error is  $\Theta(n^9)$ , exceeding the per-sample variance by a factor of  $n$ .

<span id="page-37-0"></span>

## 5.2.5 Main result for index sampling

Our main result is that, for arbitrary tensor networks, the estimator that performs the Wick decomposition and greedily computes as many Wick terms as it has time to achieves finite cumulative squared error relative to the per-sample variance of Monte Carlo index sampling.

To precisely state this result, we first formally define tensor networks.

<span id="page-37-1"></span>**Definition 5.6.** A *tensor network*  $M = (V, E, k, (d_i)_{i \in [k]}, a, (s_v)_{v \in V})$  comprises

- • a vertex set  $V$  and an edge set  $E$ ,
- • a number of inputs  $k$ ,
- • a *label* map  $a: V \rightarrow [k]$ ,
- • for each  $i \in [k]$  an *arity*  $d_i \in \mathbb{N}_{>0}$ ,
- • and for each  $v \in V$ , a *slot* map  $s_v: [d_{a(v)}] \rightarrow E$ .

Denote the label preimages  $V_i := \{v \in V : a(v) = i\}$ .

For input tensors  $T = (T_1, \dots, T_k)$  satisfying  $T_i \in (\mathbb{R}^n)^{\otimes d_i}$ , the evaluation of  $M$  on  $T$  is

$$M(T) := \sum_{\iota: E \rightarrow [n]} \prod_{v \in V} T_{a(v)}(\iota(s_v(1)), \dots, \iota(s_v(d_{a(v)}()))), \\ =: n^{-|E|} M(T, \iota)$$

so that  $M(T) = \mathbf{E}_\iota[M(T, \iota)]$ , with  $\iota$  drawn uniformly from  $[n]^E$ .

Going forward, all tensors  $T_1, \dots, T_k$  have i.i.d. standard Gaussian entries. All notation is relative to  $M$ , which we fix once and for all in this section. Asymptotics are in  $n \rightarrow \infty$  with constants depending on  $M$ .

<!-- page 39 -->

$$\begin{aligned}
V &= \{v_1, v_2, v_3\} \\
E &= \{e_1, e_2, e_3, e_4\} \\
k &= 2 \\
a(v_1) &= a(v_3) = 1, \quad a(v_2) = 2 \\
d_1 &= 3, \quad d_2 = 2 \\
s_{v_1}(1) &= s_{v_3}(1) = e_1, \quad s_{v_1}(2) = s_{v_3}(2) = e_2, \\
s_{v_1}(3) &= s_{v_2}(1) = e_3, \quad s_{v_2}(2) = s_{v_3}(3) = e_4,
\end{aligned}$$

with inputs $T = (A, B)$.

We systematize the ad-hoc calculations of Section 5.2.4 in the following notation.

<span id="page-38-0"></span>**Definition 5.7** (Matchings and induced partitions). Denote by  $\Sigma$  the set of all (possibly partial) matchings of  $V$  between vertices of the same label: i.e., for  $\sigma \in \Sigma$ , if  $(v, v') \in \sigma$ , then  $a(v) = a(v')$ . The *support* of a matching  $\sigma$ , denoted  $\text{supp}(\sigma)$ , is the set of vertices that are matched in  $\sigma$ . Each  $\sigma \in \Sigma$  induces an equivalence relation on  $E$  generated by  $e \sim e'$  whenever there exists a pair  $(v, v') \in \sigma$  and a slot  $j \in [d_{a(v)}]$  such that  $s_v(j) = e$  and  $s_{v'}(j) = e'$ .

We denote by  $\Pi(\sigma)$  the set of induced equivalence classes on  $E$ . Further, we say a class  $X \in \Pi(\sigma)$  is *open* if there exists a vertex in  $V \setminus \text{supp}(\sigma)$  incident to some edge in  $X$ , and *closed* otherwise. Write  $\Pi_{\text{open}}(\sigma)$  and  $\Pi_{\text{closed}}(\sigma)$  for the restriction of  $\Pi(\sigma)$  to open and closed classes, respectively. For convenience, write

$$\begin{aligned}\ell(\sigma) &:= |\Pi_{\text{closed}}(\sigma)|, \\ p(\sigma) &:= |\Pi_{\text{open}}(\sigma)|, \\ r(\sigma) &:= \ell(\sigma) + p(\sigma), \\ \text{weight}(\sigma) &:= p(\sigma) + 2\ell(\sigma) = r(\sigma) + \ell(\sigma).\end{aligned}$$

Since each class has at least one edge in it,

<span id="page-38-1"></span>
$$\text{weight}(\sigma) = 2r(\sigma) - p(\sigma) \leq 2|E| - p(\sigma). \quad (7)$$

**Definition 5.8.** Given  $\sigma \in \Sigma$ , denote by  $M_\sigma$  the tensor network formed by replacing pairs of tensors specified by  $\sigma$  with their covariance (which is 1 on matching indices, else 0). That is, construct vertices  $V_\sigma$  and edges  $E_\sigma$  by

$$V_\sigma := V \setminus \text{supp}(\sigma), \\ E_\sigma := \Pi_{\text{open}}(\sigma),$$

<!-- page 40 -->

and write  $\tilde{M}_\sigma = (V_\sigma, E_\sigma, k, (d_i)_{i \in [k]}, a, (s_v)_{v \in V_\sigma})$  with labels the same as in  $M$  and slots pushed forward along the quotient map  $E \rightarrow \Pi(\sigma)$ . Then,  $M_\sigma := n^{\ell(\sigma)} \tilde{M}_\sigma$ . We call  $(M_\sigma)_{\sigma \in \Sigma}$  the *plain basis*.<sup>12</sup>

<span id="page-39-3"></span>**Lemma 5.9.**

$$E_T[M(T)] = \sum_{\substack{\sigma \in \Sigma \\ p(\sigma)=0}} M_\sigma.$$

*Proof.* Application of [Theorem 5.4](#) entrywise. The condition  $p(\sigma) = 0$  says that  $\sigma$  is a perfect matching, and for such  $\sigma$ ,

$$\begin{aligned} M_\sigma(T) &= \sum_{\iota: E \rightarrow [n]} \prod_{(v_1, v_2) \in \sigma} \prod_{j=1}^{d_{a(v_1)}} \delta_{\iota(s_{v_1}(j))} \iota(s_{v_2}(j)) \\ &= \sum_{\iota: E \rightarrow [n]} \prod_{(v_1, v_2) \in \sigma} E[T_{a(v_1)}(\iota(v_1)) T_{a(v_2)}(\iota(v_2))], \end{aligned}$$

where  $\iota(v)$  is shorthand for  $(\iota(s_v(1)), \dots, \iota(s_v(d_{a(v)})))$ .  $\square$ 

In the example of [Section 5.2.3](#),  $A$  had only two copies, so we decomposed into two terms. In general, the decomposition is a sum over all matchings  $\sigma \in \Sigma$ .

**Definition 5.10.** For  $\sigma \in \Sigma$ , define  $W_\sigma$  by

<span id="page-39-4"></span>
$$M_\sigma = \sum_{\tau \supseteq \sigma} W_\tau. \quad (8)$$

(This uniquely determines  $W_\sigma$ ; see (10) below.) We call  $(W_\sigma)_{\sigma \in \Sigma}$  the *Wick basis*. Each  $W_\sigma$  is precisely the Wick product of the remaining unmatched tensors in  $M_\sigma$  applied entrywise.

In particular,  $M = \sum_{\sigma \in \Sigma} W_\sigma$ .<sup>13</sup>

**Lemma 5.11.** For  $\sigma \in \Sigma$ ,

<span id="page-39-1"></span>
$$W_\sigma = \sum_{\tau \supseteq \sigma} (-1)^{|\tau \setminus \sigma|} M_\tau. \quad (10)$$

$$\deg(\sigma) := (|V_i \cap \text{supp}(\sigma)|)_{i \in [k]} \quad (9)$$

is orthogonal.

<span id="page-39-0"></span>

---

<sup>12</sup>By “basis”, we mean only that the  $M_\sigma$  are (tautologically) a basis for the formal linear combinations of themselves. They may fail to be linearly independent in  $L^2(T)$ .

<span id="page-39-2"></span>

<sup>13</sup>This is not an orthogonal decomposition as written; the  $W_\sigma$  individually may fail to be orthogonal in  $L^2(T)$ . However, the grading by *Wick degree*

<!-- page 41 -->

*Proof.* By Möbius inversion on  $\Sigma$  ordered by inclusion. Each interval  $[\sigma, \tau]$  is a Boolean lattice (isomorphic to the lattice of subsets of  $\tau \setminus \sigma$ ), so the Möbius function is  $\mu(\sigma, \tau) = (-1)^{|\tau \setminus \sigma|}$  (i.e., do inclusion-exclusion).<sup>14</sup>  $\square$ 

<span id="page-40-2"></span>**Lemma 5.12.** *For  $\sigma \in \Sigma$ ,*

$$\mathbb{E}_T[W_\sigma(T)^2] = \Theta(n^{\text{weight}(\sigma)}).$$

*Proof.* Consider the doubled tensor network  $M_{\text{doub}} := M \sqcup M'$ , where  $M'$  is a copy of  $M$ . All concepts in  $M$  from [Definition 5.7](#) have their analogues in  $M'$ , denoted by  $\bullet'$ , and in  $M_{\text{doub}}$ , denoted by  $\bullet_{\text{doub}}$ .

Write  $\sigma'$  for the copy of  $\sigma$  in  $M'$ . Applying [Theorem 5.5](#) entrywise,

$$\mathbb{E}_T[W_\sigma(T)^2] = \sum_{\nu \text{ pure-crossing}} n^{\ell_{\text{doub}}((\sigma \sqcup \sigma') \cup \nu)},$$

where the sum is over  $\nu \in \Sigma_{\text{doub}}$  that match each  $\sigma$ -unmatched vertex in  $V$  to one in  $V'$ . The closed classes of  $(\sigma \sqcup \sigma') \cup \nu$  are either internal (a closed class of  $\sigma$  inside either copy of  $M$ ) or crossing (and thus including at least one open class of  $\sigma$  in each copy of  $M$ ), whence

$$\ell_{\text{doub}}((\sigma \sqcup \sigma') \cup \nu) \leq \ell(\sigma) + \ell'(\sigma') + p(\sigma) = \text{weight}(\sigma).$$

The upper bound is achieved by taking  $\nu$  to match each  $\sigma$ -unmatched vertex in  $V$  to its double in  $V'$ .  $\square$ 

<span id="page-40-3"></span>**Lemma 5.13.** *The Wick term  $W_\sigma$  takes time  $O(n^{p(\sigma)})$  to compute.*

*Proof.* A plain term  $M_\tau$  is defined as a sum over  $p(\tau)$  indices, so it takes  $O(n^{p(\tau)})$  time to compute. By (10) we can compute  $W_\sigma$  as a linear combination of  $M_\tau$  for  $\tau \supseteq \sigma$ . Now note that  $p(\tau)$  is non-increasing in  $\tau$ .  $\square$ 

<span id="page-40-0"></span>**Lemma 5.14.** *The expected per-sample variance of the Monte Carlo estimator is*

$$\mathbb{E}_T[\text{Var}_\iota[M(T, \iota)|T]] = \Theta(n^{2|E|}).$$

*Proof.* For each fixed  $\iota$ , the random variable  $n^{-|E|} M(T, \iota)$  is a product of powers of independent standard Gaussians, so its second moment and variance are both  $\Theta(1)$ . (For the lower bound on variance, observe that the expectation of the square always admits strictly more Isserlis pairings than the square of the expectation.) Hence,

$$\mathbb{E}_T[\text{Var}_\iota[M(T, \iota)|T]] \leq \mathbb{E}_{T, \iota}[M(T, \iota)^2] = O(n^{2|E|}).$$

<span id="page-40-1"></span>

---

<sup>14</sup>Note that  $\Sigma$  equipped with the inclusion order is not itself a lattice. Given two matchings, their union may not be a matching, so the join may not exist.

<!-- page 42 -->

Now for the lower bound. First,

$$\mathrm{Var}_{T,\iota}[M(T, \iota)] \geq \mathrm{E}_\iota[\mathrm{Var}_T[M(T, \iota) | \iota]] = \Omega(n^{2|E|}).$$

Further, by [Lemma 5.9](#) and (8),

$$M(T) - \mathrm{E}[M(T)] = \sum_{\substack{\sigma \in \Sigma \\ p(\sigma) \geq 1}} W_\sigma(T),$$

so [Lemma 5.12](#) and Cauchy-Schwarz give

$$\mathrm{Var}_T[M(T)] = O\left(\max_{\substack{\sigma \in \Sigma \\ p(\sigma) \geq 1}} \mathrm{E}[W_\sigma(T)^2]\right) \stackrel{(7)}{=} O(n^{2|E|-1}).$$

Thus

$$\mathrm{E}_T[\mathrm{Var}_\iota[M(T, \iota) | T]] = \mathrm{Var}_{T,\iota}[M(T, \iota)] - \mathrm{Var}_T[M(T)] = \Omega(n^{2|E|}).$$

□

**Theorem 5.15.** *There exists a mechanistic estimator  $\mathrm{Est}(T, m)$  running in time  $O(m)$  such that*

$$\sum_{m=1}^{\infty} \mathrm{E}_T[(M(T) - \mathrm{Est}(T, m))^2] = O(\mathrm{E}_T[\mathrm{Var}_\iota[M(T, \iota) | T]]). \quad (11)$$

*Proof.*  $\mathrm{Est}(T, m)$  sorts the Wick terms in the decomposition

$$M(T) = \sum_{\sigma \in \Sigma} W_\sigma(T)$$

by their time to compute and computes them one by one in that order, outputting the sum of as many terms as it can compute in time  $m$ .

Combining [Lemma 5.12](#) and [Lemma 5.13](#), each  $W_\sigma$  in the decomposition of  $M$  takes  $O(n^{p(\sigma)})$  time to compute and contributes squared error

$$O(n^{\mathrm{weight}(\sigma)}) \stackrel{(7)}{=} O(n^{2|E|-p(\sigma)})$$

at each step it is not computed. (By Cauchy-Schwarz, the cross-covariances between  $W_\sigma$  in the residual are dominated by the weight of the heaviest term.) Its total contribution to the cumulative squared error is thus  $O(n^{2|E|})$ . The number of matchings  $\sigma \in \Sigma$  is  $O(1)$ , depending only on  $M$ , so the total cumulative squared error is again  $O(n^{2|E|})$ . □

<!-- page 43 -->

<span id="page-42-1"></span>

## 5.2.6 Main result for treewidth sampling

The Monte Carlo baseline above can be thought of in the following way: for each  $e \in E$ , let  $d_e$  be the number of slots incident to  $e$ . Sample  $x_e \in \mathbb{R}^n$  uniformly from the basis vectors scaled up by  $n^{1/d_e}$ , set  $S = (x_e)_{e \in E}$ , and define a new tensor network  $M_S(T, S)$  where each edge of  $M$  has been replaced by  $x_e^{\otimes d_e}$ . Since  $E[x_e^{\otimes d_e}]$  is the  $d_e$ -ary Kronecker delta tensor,

$$\mathbb{E}_S[M_S(T, S) \mid T] = M(T),$$

and our Monte Carlo estimator is precisely the one that resamples S independently while holding T fixed.

Instead of sampling all edges, we may consider sampling a subset of the edges, and contracting the rest of  $M$  using the optimal pairwise contraction order. For simplicity, we may also replace the discretely distributed  $x_e$  with standard Gaussian vectors.<sup>15</sup> Indeed, this strategy can achieve lower variance per unit time, resulting in a lower benchmark value for the cumulative squared error of our mechanistic estimator to meet.

More generally, we may ask whether we achieve constant cumulative squared error relative to sampling on any tensor network taking inputs (T, S), where the S tensors are sampled with T held fixed, and for simplicity both S and T tensors have i.i.d. standard Gaussian entries. The theorem below answers this question in the affirmative.

Theorem 5.16. Let M be a tensor network taking as input tensors

$$T = (T_1, \dots, T_{k_T}), \quad S = (S_{k_T+1}, \dots, S_{k_T+k_S}).$$

There exists a mechanistic estimator Est(T, m) running in the time of O(m) evaluations of M(T, S) such that

$$\sum_S^S E_T[(E_S[M(T, S)] - \text{Est}(T, m))^2] = O(E_T[\text{Var}_S[M(T, S)|T]]). \quad (12)$$

The proof is deferred to Section A.

<span id="page-42-0"></span>

## 5.3 Linear Networks

The error-sum phenomenon seems to persist even in settings where different parts of  $\theta$  are revealed at different times. In other words, if  $M(\theta, x) = M_L(\theta_L, M_{L-1}(\theta_{L-1}, \dots, M_1(\theta_1, x)))$ , we expect to achieve bounded cumulative error (with a possibly  $L$ -dependent but not  $n$ - or  $M$ -dependent overhead). More formally, we make the following conjecture:

<span id="page-42-2"></span>

<sup>15</sup>When  $x_e \sim \mathcal{N}(0, I_n)$ , we still have  $E[xx^\top] = I_n$ , so this construction still gives the correct

expectation for edges with  $d_e = 2$ . An edge with  $d_e > 2$  can be handled by replacing it with a tree on  $d_e$  leaves and assigning an independent Gaussian vector to each tree edge.

<!-- page 44 -->

**Conjecture 5.17 (average-case segmented error sum).** *Fix a Universal Turing Machine. For any pair of programs  $M_1, M_2$  where  $M_2$  has outputs in  $\{\pm 1\}$  and any  $n > 0$ , there exists a pair of (possibly randomized) programs  $\text{Est}_1, \text{Est}_2$  with program lengths  $|\text{Est}_i| = O(|M_i| + \log n)$  such that each*

$$\sum_{m=1}^{\infty} \mathbb{E}_{\theta_1, \theta_2 \in \{0,1\}^n} \left[ \left( \mathbb{E}_{x \in \{0,1\}^n} [M_2(\theta_2, M_1(\theta_1, x))] - \text{Est}_2(\theta_2, \text{Est}_1(\theta_1, m), m) \right)^2 \right] \leq O(1).$$

This is a rigorous version of the claim that the estimator respects the structure of the sampler.

In this subsection, we deal with an example of the same phenomenon, estimating the covariance of two outputs in a deep linear network. This can be naturally decomposed into an  $M_1$  which runs random inputs through the network, and an  $M_2$  which, upon being told which two outputs are encoded in  $\theta_2$ , calculates their covariance. We achieve error sum using an Est<sub>1</sub> which approximates the most important singular vectors of the linear network, and an Est<sub>2</sub> which, upon being told which two outputs are encoded in  $\theta_2$ , calculates their inner product.

More precisely,  $M_1$  has parameters  $W_1, W_2, \dots, W_L$  (with each  $W_i$  having dimension  $N_i \times N_{i+1}$ ) and outputs  $y = W_L^T W_{L-1}^T \dots W_1^T x$ . The runtime of a single sample is  $\sum_i N_i N_{i+1}$ . For conciseness, write  $N_L = N$ 

 $M_2$  takes in two indices  $1 \leq a, b \leq N$  and outputs  $y_a y_b$ . The runtime of a single sample is simply  $O(1)$ .

If we define  $Q := W_L^T W_{L-1}^T \dots W_1^T$ , this is an estimate of  $C_{ab} = (QQ^T)_{ab}$ .

This section proves the following

<span id="page-43-0"></span>**Theorem 5.18.** *There exist randomized programs  $\text{Est}_1$  and  $\text{Est}_2$  with runtimes  $O(m(\sum_i N_i N_{i+1}))$ ,  $O(m)$  such that for all choices of the  $W$  s*

$$\sum_1^{\infty} \mathbb{E}_{a,b} \mathbb{E}_{\Omega} (\text{Est}_2(a, b, \text{Est}_1(W_1 \dots W_L, m), m) - C_{ab})^2 \leq \frac{1}{N^2} (\text{tr } C)^2.$$

 $\frac{1}{N^2} (\text{tr } C)^2$ , the expected squared error of a single sample, sets the error scale in this problem.

Note that this theorem applies for any  $\theta_1$ , not just on average, thus making it stronger than what is required.

The sampling baseline. Before proving theorem 5.18, it is helpful to better understand the performance of sampling on this problem. In expectation over a and b as well as the randomness of sampling, the MSE of this algorithm after m samples is

$$\mathbb{E}_{a,b} \mathbb{E}_x (\text{Est}_{\text{samp}}(W_1 \dots W_L, m) - (C)_{ab})^2 = \frac{1}{mN^2} (\text{tr } C)^2 + \text{tr}(C^2). \quad (13)$$

<!-- page 45 -->

**Low-rank approximation.** The sampling estimator implies (but never materializes) a matrix  $\hat{C}$  of rank  $O(m)$ : the message is a factorization of  $\hat{C}$ , and answering a query is taking an inner product of two  $O(m)$ -vectors to find the  $abth$  entry of  $\hat{C}$ . Whatever  $\hat{C}$  is, its error is the mean squared entry of  $\hat{C} - C$ ,

$$\mathbb{E}_{a,b} \left( \hat{C}_{ab} - C_{ab} \right)^2 = \frac{1}{N^2} \left\| \hat{C} - C \right\|_F^2. \quad (14)$$

Sampling is the case  $\hat{C} = \frac{1}{m}FF^T$ , where  $F = QX \in \mathbb{R}^{N \times m}$  is the message and  $X \in \mathbb{R}^{N_1 \times m}$  has iid standard Gaussian (or Rademacher) entries: the  $m$  samples produce  $F$ , and  $\hat{C}$  is an unbiased rank- $m$  estimate of  $C$ .

The sampling estimator aims to produce a near-optimal low-rank sketch of  $Q$ , allowing a near-optimal estimate of  $C$ . Eckart–Young gives  $\|C - C^{(r)}\|_F^2 = \sum_{k>r} \sigma_k^2$  for the best rank- $r$  approximation, leaving two questions: do these tails have a convergent error sum, and can the top of the spectrum be approximated on budget?

<span id="page-44-1"></span>**Lemma 5.19.** *Let  $\sigma_1 \geq \cdots \geq \sigma_N \geq 0$  and  $S = \sum_k \sigma_k$ . Then  $\sum_{m=1}^{\infty} \sum_{k>m} \sigma_k^2 \leq S^2$ .*

*Proof.* Take the potential  $\Phi(m) \equiv S \sum_{k>m} \sigma_k$ , so that  $\Phi(0) = S^2$  and  $\Phi(N) = 0$ . Monotonicity of the  $\sigma_k$  gives  $\sum_{k>m} \sigma_k^2 \leq \sigma_{m+1} \sum_{k>m} \sigma_k \leq \sigma_{m+1} S = \Phi(m) - \Phi(m+1)$ , and summing telescopes.  $\square$ 

This is the potential argument of the introductory example with the spectrum in place of the probability weights, and  $\Phi(0) = (\text{tr } C)^2$  is again the scale of a single sample.

Exactly computing the top-m eigenspace on budget isn’t necessary, there is a simple randomized approximator that does almost as well.

Draw a Gaussian  $\Omega \in \mathbb{R}^{N \times 2m}$ , form  $Y = C\Omega$ , let  $U \in \mathbb{R}^{N \times 2m}$  be an orthonormal basis for its column space, and send the pair  $(U, U^T C)$ , so that  $\hat{C} = UU^T C$  and each query is an inner product of two  $2m$ -vectors. Every column of  $Y$  and row of  $U^T C$  costs one application of  $Q^T = W_1 \cdots W_L$  and one of  $Q$ ; the  $O(m^2 N)$  orthogonalization is dominated by these for  $m \lesssim N$ , and for  $m \geq N$  one may simply form  $C$  exactly. Oversampling by the target rank in the analysis of Halko, Martinsson and Tropp [HMT10] then gives, for every  $C$ ,

$$\mathbb{E}_\Omega \left\| C - \hat{C} \right\|_F^2 \leq 3 \sum_{k>m} \sigma_k^2. \quad (15)$$

Combining this fact with lemma 5.19 proves theorem 5.18.

## 6 Discussion

<span id="page-44-0"></span>6.1 Beyond the average case: trained and adversarial parameters While this paper primarily focuses on mean estimation in the average case, we conjecture that mechanistic analysis can be performed on any computation, even when

<!-- page 46 -->

there is some amount of selection on the parameters. However, mechanistic analysis is about understanding the structure in a computation, so if there is structure in parameters themselves, the estimators need to be made aware of it one way or another in order to achieve the right accuracy.

To take a concrete example, suppose that we consider the problem of estimating the mean value of a boolean circuit, encoded into some parameter bitstring  $\theta$ . If  $\theta$  is chosen uniformly at random, then this is covered by our average-case conjecture **Conjecture 2.1**: we believe that an estimator should be able to make accurate predictions in the average case without any additional resources. On the other hand, if  $\theta$  is produced by picking some structured circuit (for example, a biased pseudo-random function with a uniformly chosen bias) and then obfuscating it, then it is clear that an estimator cannot tractably perform meaningful mechanistic analysis unless it is told about the structure of the original unobfuscated circuit.

Generally, we only believe that mechanistic analysis—and by extension, constant cumulative squared error—is only achievable when the estimator is shown the entire computation being performed, and given access to all of the same resources. Concretely,

- • if the parameters  $\theta$  are drawn from some easily samplable (but not uniform) distribution, then the estimator should have visibility into the drawing process (including any random seeds);
- • if the parameters are the result of some costly training process, then the estimator should be given proportional (one-time) computational time to produce its estimate;
- • on the flip side, if the parameters  $\theta$  is encoded in few bits, then we conjecture that the information that the estimator needs to know about its sampling or training process can be made similarly succinct.

We can formalize some of these intuitions as a game between a *trainer* who selects  $\theta$ , and an *explainer* who “watches the training process” and produces an “advice” string  $\pi$  containing any information necessary for analyzing  $\theta$ .

Conjecture 6.1 (train-and-explain error sum). For any program $M$ with outputs in $[-1, 1]$, there exists a program Est such that for any randomized program $T$ (the “trainer”) there is a randomized program $E$ (the “explainer”) such that

- • for any  $s \in \{0, 1\}^{\mathbb{N}}$  representing the source of randomness,  $E(s)$  runs in time  $O(\text{time}(T(s)))$  and  $|E(s)| \leq O(|T(s)|)$ ;
- •  $\text{Est}(\theta, \pi, m)$  runs in time  $m \cdot \text{time}(M(\theta, \cdot))$ ;
- •  $|\text{Est}|$  is  $O(|M| + \log n)$ ,  $|E|$  is  $O(|T| + \log n)$

<!-- page 47 -->

and

$$\sum_{m=0}^{\infty} \left( E_{x \in \{0,1\}^{|T(s)|}} [M(T(s), x)] - \text{Est}(T(s), E(s), m) \right)^2 \leq O(1).$$

Note that, unlike in [Conjecture 2.1](#), we do not need to let Est depend on some fixed parameter length  $n$ . This is because if  $T$  chooses the parameter length  $|\theta| = |T(s)|$  in an adversarial way, then this can be noticed by  $E$ , who can use the advice string  $\pi = E(s)$  to communicate to Est any relevant information about the way the length was selected.

As a particularly simplistic example of the usefulness of an explainer  $E$ , suppose that  $M$  is a pseudorandom function family, where  $M(\theta, x)$  runs the function on seed  $\theta$  and input  $x$ , both of the same length  $n$ . If  $\theta$  were a typical seed, then the bias of  $M$  would be about  $\pm \Theta\left(\sqrt{\frac{1}{2^n}}\right)$ , and Est could get constant squared error simply by answering 0 if  $m < 2^n$  and computing the exact mean if  $m \geq 2^n$ . One thing that  $T$  could do to thwart this is to manually compute this mean for all possible seeds  $\theta \in \{0, 1\}^n$  and output one such that the mean  $E_{x \in \{0, 1\}^n}[M(\theta, x)]$  is particularly large. The range of means one can obtain when looking through  $2^n$  possible seeds is about  $\pm \Theta\left(\sqrt{\frac{n}{2^n}}\right)$ , so the naive strategy above (which answers 0 until  $m \geq 2^n$ ) would get  $\Omega(n)$  cumulative squared error. But given that the explainer  $E$  is able to simulate  $T$ , it is able to compute the mean for seed  $\theta = T(s)$  exactly and use the advice string  $\pi = E(s)$  to communicate that mean to the estimator, who can then get zero error by outputting this without even looking at  $\theta$ .

We can now also deduce a natural worst-case analogue of our conjecture if we think of adversarial selection as the limit of arbitrarily powerful training processes  $T$ . Indeed, if we believe that for any arbitrarily powerful selection process  $T$  selecting  $\theta$ , there exists an equally powerful process  $E$  producing short advice  $\pi$ , then it's a small step towards believing that *for any  $\theta$ , there exists* such a  $\pi$ . This would give the following statement:

**Conjecture 6.2 (worst case computational error sum, initial attempt).** *For any program  $M$  with outputs in  $[-1, 1]$ , there exists a program Est such that for any  $n > 0$  and any parameter  $\theta \in \{0, 1\}^n$  there is an advice string  $\pi$  with  $|\pi| \leq O(n)$  such that Est( $\theta, \pi, m$ ) runs in time  $m \cdot \text{time}(M(\theta, \cdot))$  and*

$$\sum_{m=0}^{\infty} (E_{x \in \{0,1\}^n} [M(\theta, x)] - \text{Est}(\theta, \pi, m))^2 \leq O(1).$$

However, the above is trivially true as stated, since the advice string  $\pi$  could encode the exact mean  $E_{x \sim \{0,1\}^n}[M(\theta, x)]$ . One way to make this a nontrivial statement is to split the model parameters into the adversarially chosen part  $\theta$  and a randomly chosen part  $\theta'$  which is chosen after the advice  $\pi$ .

Conjecture 6.3 (worst case computational error sum). For any program $M$ with outputs in $[-1, 1]$, there exists a program Est with description length $O(|M|)$

<!-- page 48 -->

$$\sum_{n=0}^{\infty} \mathbf{E}_{\theta' \sim \{0,1\}^n} \left[ (\mathbf{E}_{x \in \{0,1\}^n} [M(\theta, \theta', x)] - \text{Est}(\theta, \theta', \pi, m))^2 \right] \leq O(1).$$

While we present several interesting solved instances of the average-case Conjecture 2.1, we have almost no nontrivial solved instances of its analogues for trained or adversarial parameters presented here (Conjecture 6.1 and Conjecture 6.3). Out of all of the open questions we present in this paper, we think this is the most pressing area for further study.

<span id="page-47-0"></span>

## 6.2 Applications to neural network interpretability and safety

Estimating the expectation of a function is extremely common in machine learning, and this is almost always performed using Monte Carlo sampling. For example, this is how stochastic gradient descent estimates the expected loss of a neural network, and hence its gradient. However, our strongest conjectures, such as Conjecture 6.1, would imply that Monte Carlo sampling is suboptimal in such settings. Exhibiting an estimator satisfying this conjecture could therefore have profound implications for neural network training.

The most significant applications of such an estimator would be in cases where Monte Carlo sampling is computationally inefficient: that is, in cases where relevant behavior is exceptionally rare. In such cases, a mechanistic estimator may be able to exploit conjunctive structure in the network to produce dramatically better estimates. This would make it easier to identify the possibility of rare but catastrophic failures, greatly improving safety [WH25].

The advice string  $\pi$  in [Conjecture 6.1](#) might also enable further applications. Intuitively,  $\pi$  encodes structure that appears in the parameters  $\theta$ , which could be used to answer additional questions about how the network generalizes. For example, it may be possible to estimate the output distribution of a “catastrophe” classifier applied to network outputs *conditional* on the output of a “realism” classifier, or to detect anomalies at inference time that might indicate dangerous misgeneralization. In such applications,  $\pi$  plays a role analogous to an explanation from the field of mechanistic interpretability [Ola22], which is partly what inspires our use of the adjective “mechanistic”.

## 7 Conclusion

We have presented an array of error sum conjectures, which assert the existence of a sequence of estimators for the expectation of a function with constant cumulative squared error. In the average-case setting, we have proven broad results for

<!-- page 49 -->

both communication complexity and query complexity, and presented mechanistic estimators (which analyze the structure of the function instead of evaluating it on random inputs) with constant cumulative squared error for a variety of computational problems. Both the average case and cases with trained or adversarial parameters are fruitful areas for further study.

<span id="page-48-7"></span><span id="page-48-6"></span><span id="page-48-5"></span><span id="page-48-4"></span><span id="page-48-3"></span><span id="page-48-2"></span><span id="page-48-1"></span><span id="page-48-0"></span>

## References

[AAC+26] Damiano Abram, Gal Arnon, Valerio Cini, Paul Lou, Giulio Malavolta, and Lawrence Roy. Decomposed LWE is equivalent to succinct LWE. Cryptology ePrint Archive, Paper 2026/1829, 2026. 7 [AG07] Søren Asmussen and Peter W Glynn. Stochastic simulation: algorithms and analysis, volume 57. Springer, 2007. 1.2 [AMR25] Damiano Abram, Giulio Malavolta, and Lawrence Roy. Keyhomomorphic computations for RAM: fully succinct randomised encodings and more. In Yael Tauman Kalai and Seny F. Kamara, editors, Advances in Cryptology - CRYPTO 2025 - 45th Annual International Cryptology Conference, Santa Barbara, CA, USA, August 17-21, 2025, Proceedings, Part III, volume 16002 of Lecture Notes in Computer Science, pages 236–268. Springer, 2025. 7 [AMR26] Damiano Abram, Giulio Malavolta, and Lawrence Roy. How to authenticate a non-deterministic computation. Cryptology ePrint Archive, Paper 2026/741, 2026. 4.1 [BC14] Valentin Bonzom and Frédéric Combes. The calculation of expectation values in Gaussian random tensor theory via meanders. Annales de l’Institut Henri Poincaré D, 1(4):443–485, 2014. 1.2.2 [BDJ+25] Pedro Branco, Nico Döttling, Abhishek Jain, Giulio Malavolta, Surya Mathialagan, Spencer Peters, and Vinod Vaikuntanathan. Pseudorandom obfuscation and applications. In Yael Tauman Kalai and Seny F. Kamara, editors, Advances in Cryptology - CRYPTO 2025 - 45th Annual International Cryptology Conference, Santa Barbara, CA, USA, August 17-21, 2025, Proceedings, Part V, volume 16004 of Lecture Notes in Computer Science, pages 663–698. Springer, 2025. 4.1 [BGI+12] Boaz Barak, Oded Goldreich, Russell Impagliazzo, Steven Rudich, Amit Sahai, Salil P. Vadhan, and Ke Yang. On the (im)possibility of obfuscating programs. J. ACM, 59(2):6:1–6:48, 2012. 4.1, 4.1 [Cho71] Alexandre Joel Chorin. Hermite expansions in Monte-Carlo computation. Journal of Computational Physics, 8(3):472–482, 1971. 1.2.2

<!-- page 50 -->

[CJHS25] Jielun Chen, Jiaqing Jiang, Dominik Hangleiter, and Norbert Schuch. Sign problem in tensor-network contraction. PRX Quantum, 6(1):010312, 2025. 1.2.2 [CLW+25] Zongchen Chen, Aditya Lonkar, Chunyang Wang, Kuan Yang, and Yitong Yin. Counting random k-SAT near the satisfiability threshold. In Proceedings of the 57th Annual ACM Symposium on Theory of Computing, pages 867–878, 2025. 1.2.1 [CM47]  
R. H. Cameron and W. T. Martin. The orthogonal development of nonlinear functionals in series of Fourier-Hermite functionals. Annals of Mathematics, 48(2):385–392, 1947. 1.2.2 [CMV13] Supratik Chakraborty, Kuldeep S. Meel, and Moshe Y. Vardi. A scalable approximate model counter. In Principles and Practice of Constraint Programming, volume 8124 of Lecture Notes in Computer Science, pages 200–216, 2013. 1.2.1 [CT24] Lijie Chen and Roei Tell. Hardness vs. randomness, revised: uniform, non-black-box, and instance-wise. SIAM Journal on Computing, pages FOCS21–323, 2024. 1.2 [GC24] Johnnie Gray and Garnet Kin-Lic Chan. Hyperoptimized approximate contraction of tensor networks with arbitrary geometry. Physical Review X, 14(1):011009, 2024. 1.2.2 [GGGY21] Andreas Galanis, Leslie Ann Goldberg, Heng Guo, and Kuan Yang. Counting solutions to random CNF formulas. SIAM Journal on Computing, 50(6):1701–1738, 2021. 1.2.1 [Gol11] Oded Goldreich. In a world of p= bpp. In Studies in Complexity and Cryptography. Miscellanea on the Interplay between Randomness and Computation: In Collaboration with Lidor Avigad, Mihir Bellare, Zvika Brakerski, Shafi Goldwasser, Shai Halevi, Tali Kaufman, Leonid Levin, Noam Nisan, Dana Ron, Madhu Sudan, Luca Trevisan, Salil Vadhan, Avi Wigderson, David Zuckerman, pages 191–232. Springer, 2011. 1.2 [Gur14] Razvan Gurau. Universality for random tensors. Annales de l’Institut Henri Poincaré, Probabilités et Statistiques, 50(4):1474–1525, 2014. 1.2.2 [HHEG20] Jonas Haferkamp, Dominik Hangleiter, Jens Eisert, and Marek Gluza. Contracting projected entangled pair states is average-case hard. Physical Review Research, 2(1):013010, 2020. 1.2.2 [HMT10] Nathan Halko, Per-Gunnar Martinsson, and Joel A. Tropp. Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions, 2010. 5.3

<!-- page 51 -->

[JCSH25] Jiaqing Jiang, Jielun Chen, Norbert Schuch, and Dominik Hangleiter. Positive bias makes tensor-network contraction tractable. In *Proceedings of the 57th Annual ACM Symposium on Theory of Computing*, STOC '25, pages 471–482. Association for Computing Machinery, 2025. 1.2.2

[JLS26] Aayush Jain, Huijia Lin, and Amit Sahai. Indistinguishability obfuscation from well-founded assumptions. *J. ACM*, 73(1):1:1–1:30, 2026. 4.1

[MH79] F. H. Maltz and D. L. Hitzl. Variance reduction in Monte Carlo computations using multi-dimensional Hermite polynomials. *Journal of Computational Physics*, 32(3):345–376, 1979. 1.2.2

[Moi19] Ankur Moitra. Approximate counting, the Lovász Local Lemma, and inference in graphical models. *Journal of the ACM*, 66(2):10:1–10:25, 2019. 1.2.1

[MS07] Andrea Montanari and Devavrat Shah. Counting good truth assignments of random  $k$ -SAT formulae. In *Proceedings of the Eighteenth Annual ACM-SIAM Symposium on Discrete Algorithms*, pages 1255–1264, 2007. 1.2.1

[MS08] Igor L. Markov and Yaoyun Shi. Simulating quantum computation by contracting tensor networks. *SIAM Journal on Computing*, 38(3):963–981, 2008. A.2

[Ola22] Chris Olah. Mechanistic interpretability, variables, and the importance of interpretable bases. *Transformer Circuits Thread*, 2(4), 2022. 6.2

[SZ99] Michael Saks and Shiyu Zhou. bphspace (s)  $\subseteq$  dspace (s3/2). *Journal of computer and system sciences*, 58(2):376–403, 1999. 1.2

[Tal05] Michel Talagrand. *The generic chaining: upper and lower bounds of stochastic processes*. Springer, 2005. 3, 3.2

[Tod24] Synge Todo. Markov chain Monte Carlo in tensor network representation. arXiv preprint arXiv:2412.02974, 2024. 1.2.2

[Tre04] Luca Trevisan. A note on approximate counting for  $k$ -DNF. In *Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques*, volume 3122 of *Lecture Notes in Computer Science*, pages 417–426, 2004. 1.2.1

[Wee24] Hoeteck Wee. Circuit ABE with sfpoly( depth, $\lambda$  )-sized ciphertexts and keys from lattices. In Leonid Reyzin and Douglas Stebila, editors, *Advances in Cryptology - CRYPTO 2024 - 44th Annual International Cryp*.

<!-- page 52 -->

tology Conference, Santa Barbara, CA, USA, August 18-22, 2024, Proceedings, Part III, volume 14922 of Lecture Notes in Computer Science, pages 178–209. Springer, 2024. 7 [WH25] Gabriel Wu and Jacob Hilton. Estimating the probabilities of rare outputs in language models. In International Conference on Learning Representations, volume 2025, pages 82678–82706, 2025. 6.2 [Wil14a] Ryan Williams. New algorithms and lower bounds for circuits with linear threshold gates. In Proceedings of the forty-sixth annual ACM symposium on Theory of computing, pages 194–202, 2014. 1.2 [Wil14b] Ryan Williams. Nonuniform acc circuit lower bounds. Journal of the ACM (JACM), 61(1):1–32, 2014. 1.2 [Wil18] Richard Ryan Williams. Counting solutions to polynomial systems via reductions. 1st Symposium on Simplicity in Algorithms (SOSA 2018), 61:6:1–6:15, 2018. 1.2 [WS05] Wei Wei and Bart Selman. A new approach to model counting. In Theory and Applications of Satisfiability Testing, volume 3569 of Lecture Notes in Computer Science, pages 324–339, 2005. 1.2.1 [XEL+16] Yexiang Xue, Stefano Ermon, Ronan Le Bras, Carla P. Gomes, and Bart Selman. Variable elimination in the Fourier domain. In Proceedings of the 33rd International Conference on Machine Learning, volume 48 of Proceedings of Machine Learning Research, pages 285–294, 2016. 1.2.1

<span id="page-51-6"></span><span id="page-51-5"></span><span id="page-51-4"></span><span id="page-51-3"></span><span id="page-51-2"></span><span id="page-51-1"></span><span id="page-51-0"></span>

## A Tensor networks with treewidth sampling

## A.1 Problem statement

Let M be a tensor network taking as input

(T1, . . . , TkT | {z } =:T , SkT+1, . . . , SkT+kS | {z } =:S )

with the  $i$ th tensor in  $(\mathbb{R}^n)^{\otimes d_i}$  for  $1 \leq i \leq k_{\text{T}} + k_{\text{S}}$  and where each entry of each tensor is drawn i.i.d. from  $\mathcal{N}(0, 1)$ . Going forward, all notation implicitly depends on  $M$ . All asymptotics are in the limit  $n \rightarrow \infty$ , with constants depending on the network topology of  $M$  but not on  $n$ .

We wish to estimate the expectation of M(T, S) with respect to the sampled tensors S, holding T fixed:

$$Y(T) := \mathbb{E}_S[M(T, S) | T].$$

<!-- page 53 -->

Let  $\Theta(n^{cs})$  be the time required to evaluate  $M(T, S)$  using the optimal pairwise contraction order (see [Lemma A.6](#)). Our goal is a mechanistic estimator *Est* for  $Y$  with cumulative squared error

$$\sum_{m=1}^{\infty} \mathbb{E}_T[(Y(T) - \text{Est}(T, m))^2] = O(\mathbb{E}_T[\text{Var}_S(M(T, S)|T)])$$

and such that  $\text{Est}(T, m)$  takes time  $O(mn^{cs})$  to compute.

## A.2 Setup

In this section we find the Wick decomposition of the target $Y$ and compute the per-sample time complexity and variance of the Monte Carlo estimator.

Definition A.1. Recall the definition of a tensor network $M$ from Definition 5.6.

The set of $S$-copies in $M$ is

$$V_S := \bigcup_{i=k_T+1}^{k_T+k_S} V_i.$$

We assume throughout that $V_S$ is nonempty.

The set of $S$-covering matchings is

$$\Sigma_S := \{\sigma \in \Sigma : \text{supp}(\sigma) \supseteq V_S\}.$$

Lemma A.2.

<span id="page-52-0"></span>
$$Y = \sum_{\sigma \in \Sigma_S} W_{\sigma}. \quad (16)$$

Proof. Applying Isserlis to the $S$-copies in $M$,

$$Y = \mathbb{E}_S[M(T, S)|T] = \sum_{\substack{\sigma \in \Sigma_S \\ \text{supp } \sigma \subseteq V_S}} M_\sigma = \sum_{\substack{\sigma \in \Sigma_S \\ \text{supp } \sigma \subseteq V_S}} \sum_{\tau \supseteq \sigma} W_\tau = \sum_{\tau \in \Sigma_S} W_\tau,$$

where the first sum is over perfect matchings of $S$-copies not touching any $T$-copies.

Lemma A.3.

$$E_T[\text{Var}_S(M(T, S)|T)] = \Theta(n^{w_S}), \quad w_S := \max_{\sigma \in \Sigma \setminus \Sigma_S} \text{weight}(\sigma).$$

Proof. Let $M_{\text{doub}}$ be the doubled tensor network as in the proof of Lemma 5.12. By Isserlis,

$$\mathbb{E}_{T,S}[M(T, S)^2] = \sum_{\substack{\sigma_{\text{doub}} \in \Sigma_{\text{doub}} \\ \text{perfect}}} n^{\ell_{\text{doub}}(\sigma_{\text{doub}})},$$

<!-- page 54 -->

where the sum is over perfect matchings of  $M_{\text{doub}}$ , i.e. those whose support includes all vertices. (The closed classes counted by  $\ell_{\text{doub}}(\sigma_{\text{doub}})$  are precisely the loops induced by the Wick pairing  $\sigma_{\text{doub}}$ .)

If instead we first apply Isserlis to  $S$ -copies in  $M$ , square the result, then apply Isserlis to  $T$ -copies, we get

$$\mathbb{E}_T[\mathbb{E}_S[M(T, S)|T]^2] = \sum_{\substack{\sigma_{\text{doub}} \in \Sigma_{\text{doub}} \\ \text{perfect, } S\text{-internal}}} n^{\ell_{\text{doub}}(\sigma_{\text{doub}})},$$

where the sum is over matchings where all  $S$ -copies in  $M$  are matched internally in  $M$  (and thus likewise for  $M'$ ). Subtracting,

$$\mathbb{E}_T[\text{Var}_S(M(T, S)|T)] = \sum_{\substack{\sigma_{\text{doub}} \in \Sigma_{\text{doub}} \\ \text{perfect, } S\text{-crossing}}} n^{\ell_{\text{doub}}(\sigma_{\text{doub}})} = \Theta(n^{\max \ell_{\text{doub}}(\sigma_{\text{doub}})}),$$

where the sum and max are over matchings where at least one  $S$ -copy in  $M$  is matched to an  $S$ -copy in  $M'$ .

Now, consider an  $S$ -crossing perfect matching  $\sigma_{\text{doub}}$  that attains the maximum. The restriction of  $\sigma_{\text{doub}}$  to  $M$  (resp.  $M'$ ) cannot match all  $S$ -copies in  $M$  (resp.  $M'$ ) internally, since otherwise  $\sigma_{\text{doub}}$  would be  $S$ -internal. Thus,  $\sigma_{\text{doub}}$  comprises a partial matching  $\sigma \in \Sigma \setminus \Sigma_S$ , another partial matching  $\sigma' \in \Sigma' \setminus \Sigma'_S$  (not necessarily a copy of  $\sigma$ ), and the crossing matching

$$\tau = \sigma_{\text{doub}} \setminus (\sigma \sqcup \sigma').$$

Without loss of generality, suppose  $\ell(\sigma) \geq \ell'(\sigma')$ . Each closed class of  $\sigma_{\text{doub}}$  is either internal (a closed class of  $\sigma$  or  $\sigma'$ ) or crossing (and thus includes at least one open class of  $\sigma$  and one open class of  $\sigma'$ ). Thus,

$$\ell_{\text{doub}}(\sigma_{\text{doub}}) \leq \ell(\sigma) + \ell'(\sigma') + \min\{p(\sigma), p'(\sigma')\} \leq p(\sigma) + 2\ell(\sigma) = \text{weight}(\sigma).$$

Setting  $\sigma'$  to be a copy of  $\sigma$  and  $\tau$  to match each  $\sigma$ -unmatched vertex in  $V$  to its double in  $V'$  achieves equality (each open class of  $\sigma$  corresponds to exactly one crossing class of  $\sigma_{\text{doub}}$ ), so we conclude

$$\mathbb{E}_T[\text{Var}_S(M(T, S)|T)] = \Theta(n^{\max_{\sigma \in \Sigma \setminus \Sigma_S} \text{weight}(\sigma)}).$$

□

**Definition A.4.** For  $\sigma \in \Sigma$ , the *cost* of  $M_\sigma$ , denoted  $\text{cost}(\sigma)$ , is the integer such that the time complexity of evaluating  $M_\sigma$  with optimal contraction order is  $\Theta(n^{\text{cost}(\sigma)})$ .<sup>16</sup>

The *sample cost* of  $M$  is

$$c_S := \text{cost}(\emptyset).$$

That is, the time complexity of evaluating  $M$  for one sample of  $S$  is  $\Theta(n^{c_S})$ .

<span id="page-53-0"></span>

<sup>16</sup>We assume no fast matrix multiplication, so e.g. computing  $\text{tr}(ABC)$  takes  $\Theta(n^3)$  time.

<!-- page 55 -->

**Definition A.5.** Given  $\sigma \in \Sigma$ , its *line graph*  $\Lambda(\sigma)$  is the graph with vertex set  $\Pi_{\text{open}}(\sigma)$  and edges between each  $e_1, e_2 \in \Pi_{\text{open}}(\sigma)$  satisfying  $s_v(j_1) \in e_1$  and  $s_v(j_2) \in e_2$  for some common  $\sigma$ -unmatched vertex  $v$  and slots  $j_1 \neq j_2$ .

We denote the *treewidth* of the graph  $\Lambda(\sigma)$  by  $\text{tw}(\Lambda(\sigma))$ .

<span id="page-54-0"></span>**Lemma A.6** (Cost is treewidth). *For every  $\sigma \in \Sigma$ ,*

$$\text{cost}(\sigma) = \text{tw}(\Lambda(\sigma)) + 1.$$

*Proof.* This is a slight generalization of [MS08].  $\square$ 

### A.3 The estimator

Fix an integer budget parameter  $K \geq c_S$ .

**Definition A.7.** Let  $j := K - c_S$ . That is, a time budget of  $\Theta(n^K)$  allows for  $\Theta(n^j)$  samples of  $M$ . We say  $\sigma \in \Sigma_S$  is *j-heavy* if

$$\text{weight}(\sigma) \geq w_S - j.$$

We say  $\sigma$  is *minimal j-heavy* if it is j-heavy and no  $S$ -covering proper subset of  $\sigma$  is j-heavy. Write  $\mathcal{F}_j \subseteq \Sigma_S$  for the set of minimal j-heavies.

Define the estimator

$$\hat{Y}_K := \sum_{\sigma \in \Sigma_S} \mathbf{1}[\exists \tau \in \mathcal{F}_j : \tau \subseteq \sigma] W_\sigma.$$

**Lemma A.8.** *In the plain basis,*

<span id="page-54-1"></span>
$$\hat{Y}_K = \sum_{\substack{\emptyset \neq \mathcal{G} \subseteq \mathcal{F}_j \\ \bigcup \mathcal{G} \in \Sigma_S}} (-1)^{|\mathcal{G}|+1} M_{\bigcup \mathcal{G}}. \quad (17)$$

*Proof.* For  $\sigma \in \Sigma_S$ , denote  $\mathcal{F}_{j,\sigma} := \{\tau \in \mathcal{F}_j : \tau \subseteq \sigma\}$ . Using (8),

$$\begin{aligned} \sum_{\substack{\emptyset \neq \mathcal{G} \subseteq \mathcal{F}_j \\ \bigcup \mathcal{G} \in \Sigma_S}} (-1)^{|\mathcal{G}|+1} M_{\bigcup \mathcal{G}} &= \sum_{\substack{\emptyset \neq \mathcal{G} \subseteq \mathcal{F}_j \\ \bigcup \mathcal{G} \in \Sigma_S}} (-1)^{|\mathcal{G}|+1} \sum_{\sigma \supseteq \bigcup \mathcal{G}} W_\sigma \\ &= \sum_{\sigma \in \Sigma_S} \left( \sum_{\emptyset \neq \mathcal{G} \subseteq \mathcal{F}_{j,\sigma}} (-1)^{|\mathcal{G}|+1} \right) W_\sigma \\ &= \sum_{\sigma \in \Sigma_S} \mathbf{1}[\mathcal{F}_{j,\sigma} \neq \emptyset] W_\sigma, \end{aligned}$$

where the last equality is by inclusion-exclusion.  $\square$ 

<!-- page 56 -->

We will later show that each term of  $\hat{Y}_K$  in the plain basis is cheap:

**Lemma A.9.** *For  $\mathcal{G} \subseteq \mathcal{F}_j$  with  $\bigcup \mathcal{G} \in \Sigma_S$ ,*

$$\text{cost}(\bigcup \mathcal{G}) \leq K.$$

Proof. Deferred to Section A.6.

Since  $\hat{Y}_K$  includes every  $j$ -heavy term in the Wick basis, we are done:

<span id="page-55-0"></span>**Lemma A.10.** *For every integer  $K \geq c_S$ , the estimator  $\hat{Y}_K$  can be evaluated in  $O(n^K)$  time and has MSE*

$$E_T[(Y(T) - \hat{Y}_K(T))^2] = O(n^{w_s - j - 1}) = O(n^{c_s - K - 1} E_T[\text{Var}_S(M(T, S)|T)]).$$

Proof. The time complexity bound is Lemma A.9.

To bound the MSE, define the residual set

$$\mathcal{R}_K := \{\sigma \in \Sigma_S : (\not \exists \tau \in \mathcal{F}_j : \tau \subseteq \sigma)\}, \quad Y - \hat{Y}_K = \sum_{\sigma \in \mathcal{R}_K} W_\sigma.$$

If  $\sigma \in \mathcal{R}_K$ , then  $\sigma$  does not contain a minimal  $j$ -heavy, and thus cannot be  $j$ -heavy itself. (By finite descent, every  $j$ -heavy contains a minimal  $j$ -heavy.) That is, since weight is integer-valued,

$$\text{weight}(\sigma) \leq w_S - j - 1.$$

We apply Cauchy–Schwarz and Lemma 5.12 to deduce

$$\tau \in \mathcal{R}_i$$

$$\begin{aligned} \mathbb{E}_T[(Y(T) - \hat{Y}_K(T))^2] &= \sum_{\sigma, \tau \in \mathcal{R}_K} \mathbb{E}_T[W_\sigma(T) W_\tau(T)] \\ &\leq \sum_{\sigma, \tau \in \mathcal{R}_K} (\mathbb{E}_T[W_\sigma^2(T)] \mathbb{E}_T[W_\tau^2(T)])^{1/2} \\ &= O(n^{ws-j-1}). \end{aligned}$$

Theorem 5.16. There exists a mechanistic estimator Est(T, m) running in the time of O(m) evaluations of M(T, S) such that

$$\sum_{m=1}^{\infty} \mathbb{E}_T[(\mathbb{E}_S[M(T, S)] - \text{Est}(T, m))^2] = O(\mathbb{E}_T[\text{Var}_S[M(T, S)|T]]). \quad (12)$$

*Proof.* Since weight is nonnegative, every  $\sigma \in \Sigma_S$  is  $w_S$ -heavy, so  $\hat{Y}_{cs+w_S} = \sum_{\sigma \in \Sigma_S} W_\sigma = Y$  by (16). Also,  $\hat{Y}_{cs+w_S}$  takes  $O(n^{cs+w_S})$  time to compute by **Lemma A.9**. That is, once  $m \geq n^{w_S}$ , we have time to exactly compute  $Y$ , and squared error is zero.

<!-- page 57 -->

Group the remaining integers  $1 \leq m < n^{w_S}$  into intervals  $[n^{K-c_S}, n^{K+1-c_S})$  for  $K = c_S, \dots, c_S + w_S - 1$ . For  $m$  in the  $K$ th interval,  $\hat{Y}_K$  can be computed in  $O(mn^{c_S})$  time, so

$$\mathbb{E}_T[(Y(T) - \text{Est}(T, m))^2] = O(n^{cs-K-1} \mathbb{E}_T[\text{Var}_S(M(T, S)|T)]).$$

There are  $O(n^{K+1-cs})$  values of  $m$  in this interval, so its contribution to the cumulative squared error is  $O(E_T[\text{Var}_S(M(T, S)|T)])$ . There are finitely many intervals, so the sum of their contributions is asymptotically no larger.  $\square$ 

Remark A.11. Naïvely, one might try working purely in the Wick basis (16) and either

- • taking all Wick terms  $W_\sigma$  that are required by the MSE requirement (i.e., all  $j$ -heavy terms),
- • or taking all Wick terms  $W_\sigma$  that can be individually computed within the time budget (via separately computing each plain term in the inverse decomposition (10)).

In fact, both of these approaches fail. In general, there may exist  $j$ -heavy Wick terms that decompose into plain terms some of which are too expensive to compute; thus, the former exceeds the time budget while the latter does not meet the MSE requirement (Section A.7). Our estimator  $\hat{Y}_K$  may in general take terms that are neither  $j$ -heavy nor individually cheap. After transforming back to the plain basis (17), we find that all expensive plain terms cancel out, thus avoiding a cost overrun.

## A.4 Weight is supermodular

**Definition A.12.** Let  $\sigma, \tau \in \Sigma$ . We say  $\sigma$  and  $\tau$  are *compatible* if  $\sigma \cup \tau \in \Sigma$ . (It is always the case that  $\sigma \cap \tau \in \Sigma$ ; the intersection of two matchings is a matching.)

**Definition A.13.** A function  $f: \Sigma \rightarrow \mathbb{R}$  is *supermodular* if, for all compatible  $\sigma, \tau \in \Sigma$ ,

$$f(\sigma \cap \tau) + f(\sigma \cup \tau) \geq f(\sigma) + f(\tau).$$
Recall the definitions of  $p, \ell, r$ , weight from [Definition 5.7](#).

Lemma A.14. The total class count r : Σ → R is supermodular.

*Proof.* Given a partition  $\pi \vdash E$  and a pair of edges  $t = (e_1, e_2) \in E^2$ , denote by  $\pi^t$  the partition obtained by merging (“gluing”) the classes of  $\pi$  containing  $e_1$  and  $e_2$ . Observe that

$$|\pi^t| - |\pi| = - \mathbf{1}[e_1 \text{ and } e_2 \text{ are in different classes of } \pi].$$

<!-- page 58 -->

Thus, if  $\pi_1$  is a refinement of  $\pi_2$ , denoted  $\pi_1 \leq \pi_2$ , then

<span id="page-57-0"></span>
$$|\pi_1^t| - |\pi_1| \leq |\pi_2^t| - |\pi_2|, \quad (18)$$

since if  $e_1$  and  $e_2$  are in different classes of  $\pi_2$ , then they are also in different classes of  $\pi_1$ . Also, it is clear that

$$\pi_1 \leq \pi_2 \implies \pi_1^t \leq \pi_2^t,$$

so (18) can be applied repeatedly to a sequence of edge-gluing operations.

Now, note that if  $\sigma_1 \subseteq \sigma_2$  then  $\Pi(\sigma_1) \leq \Pi(\sigma_2)$ . Start with  $\pi_1 = \Pi(\sigma \cap \tau)$  and  $\pi_2 = \Pi(\sigma)$  and add in pairs of vertices from  $\tau \setminus \sigma$  one at a time to form  $\tau$ , resp.  $\sigma \cup \tau$ . Each pair glues together some number of edges in  $E$  (one gluing operation per slot). Summing (18) over all edge-gluing operations from all pairs in  $\tau \setminus \sigma$  gives the desired inequality

$$r(\sigma \cup \tau) - r(\tau) \geq r(\sigma) - r(\sigma \cap \tau).$$

□

<span id="page-57-3"></span>**Lemma A.15.** *If  $\sigma, \tau \in \Sigma$  are compatible, then*

$$(i.) \quad \Pi_{\text{closed}}(\sigma) \cup \Pi_{\text{closed}}(\tau) \subseteq \Pi_{\text{closed}}(\sigma \cup \tau).$$

$$(ii.) \quad \Pi_{\text{closed}}(\sigma) \cap \Pi_{\text{closed}}(\tau) \subseteq \Pi_{\text{closed}}(\sigma \cap \tau).$$

(iii.) *The closed class count  $\ell: \Sigma \rightarrow \mathbb{R}$  is supermodular.*

*Proof.* (i.) Let  $X \in \Pi_{\text{closed}}(\sigma)$ . (The argument is symmetric for  $X \in \Pi_{\text{closed}}(\tau)$ .) Then every vertex incident to any edge in  $X$  has already been matched in  $\sigma$ . By compatibility, new pairs from  $\tau \setminus \sigma$  cannot touch vertices already matched by  $\sigma$ , so cannot glue edges in  $X$  to any new edges. Hence,  $X \in \Pi_{\text{closed}}(\sigma \cup \tau)$ .

(ii.) Let  $X \in \Pi_{\text{closed}}(\sigma) \cap \Pi_{\text{closed}}(\tau)$ . Then, by compatibility, every vertex incident to any edge in  $X$  is matched to the same partner in both  $\sigma$  and  $\tau$ , and thus matched in  $\sigma \cap \tau$ . Since the edge gluings arising from these  $X$ -incident pairs suffice to connect  $X$  in  $\sigma$ , the same gluings also suffice to connect  $X$  in  $\sigma \cap \tau$ . Also,  $X$  clearly cannot be enlarged by removing pairs from  $\sigma$ . Hence,  $X \in \Pi_{\text{closed}}(\sigma \cap \tau)$ .

(iii.) By (i.),

<span id="page-57-1"></span>
$$\ell(\sigma \cup \tau) \geq |\Pi_{\text{closed}}(\sigma) \cup \Pi_{\text{closed}}(\tau)| = \ell(\sigma) + \ell(\tau) - |\Pi_{\text{closed}}(\sigma) \cap \Pi_{\text{closed}}(\tau)|. \quad (19)$$

By (ii.),

<span id="page-57-2"></span>
$$|\Pi_{\text{closed}}(\sigma) \cap \Pi_{\text{closed}}(\tau)| \leq \ell(\sigma \cap \tau). \quad (20)$$

Combining (19) and (20) gives the desired inequality

$$\ell(\sigma \cup \tau) + \ell(\sigma \cap \tau) \geq \ell(\sigma) + \ell(\tau).$$

□

<!-- page 59 -->

**Corollary A.16.** *Weight is supermodular.*

*Proof.* Recall weight =  $r + \ell$  and sum Lemmas A.14 and A.15.

<span id="page-58-1"></span>*Remark A.17.* Weight restricted to  $\Sigma_S \subseteq \Sigma$  inherits supermodularity. Further, whenever  $\sigma, \tau \in \Sigma_S$  are compatible as elements of  $\Sigma$ , both  $\sigma \cup \tau \in \Sigma_S$  (the union of compatible  $S$ -covering matchings is  $S$ -covering) and  $\sigma \cap \tau \in \Sigma_S$  (both  $\sigma$  and  $\tau$  cover  $V_S$ , so, by compatibility, their restriction to  $S$ -copies must agree, whence the intersection is also  $S$ -covering).

<span id="page-58-2"></span>

## A.5 Payment bound

This subsection is devoted to proving the following payment bound.

**Theorem A.18** (Main payment bound). *For  $\sigma \in \Sigma$ , define*

$$\Delta(\sigma) := \max_{\tau \subseteq \sigma} \text{weight}(\tau) - \text{weight}(\sigma) \geq 0.$$

*Then, for every  $\sigma \in \Sigma$ ,*

$$\text{cost}(\sigma) \leq c_S + \Delta(\sigma).$$

The idea is as follows: given a tree decomposition of the line graph  $\Lambda := \Lambda(\emptyset)$  corresponding to the cost  $c_S$  of  $M$ , we explicitly construct a decomposition of the quotient graph  $\Lambda(\sigma)$  (Lemma A.22). Then, we bound the width of this decomposition using Lemma A.23 below.

**Definition A.19.** Given a graph  $G$ , let  $V(G)$  denote the vertex set of  $G$  and let  $E(G)$  denote the edge set of  $G$ . A *tree decomposition* of  $G$  is a tree  $H$  with bags  $B_u \subseteq V(G)$  at each vertex  $u \in V(H)$  such that every vertex of  $G$  lies in some bag, every edge  $\{g_1, g_2\} \in E(G)$  is a subset of some bag, and the *occurrence set*  $\{u \in V(H) : g \in B_u\}$  of each  $g \in V(G)$  is connected in  $H$ . The *treewidth* of  $G$  is

$$\text{tw}(G) := \min_H \max_{u \in V(H)} |B_u| - 1.$$
By convention, the empty graph (which arises as  $\Lambda(\sigma)$  exactly when  $\sigma$  matches every vertex) admits the tree decomposition with a single empty bag, so its treewidth is  $-1$ ; correspondingly,  $M_\sigma$  is then a power of  $n$  and  $\text{cost}(\sigma) = 0$ , consistent with [Lemma A.6](#).

<span id="page-58-0"></span>**Lemma A.20** (Territories). *Let  $H$  be a tree decomposition of a graph  $G$  with bags  $(B_u)_{u \in V(H)}$ , let  $h \in V(H)$ , and let  $H_1, \dots, H_d$  be the connected components of  $H \setminus h$ , with territories*

$$U_i := \left( \bigcup_{u \in V(H_i)} B_u \right) \setminus B_h.$$

Then the Ui are pairwise disjoint, and G has no edge between Ui and Uj for  $i \neq j$ . Consequently, every connected component of G \ Bh lies within a single territory.

<!-- page 60 -->

*Proof.* Suppose  $g \in U_i \cap U_j$  with  $i \neq j$ . The occurrence set of  $g$  is connected and meets both  $H_i$  and  $H_j$ , so it contains  $h$  (every path in  $H$  from  $H_i$  to  $H_j$  passes through  $h$ ); then  $g \in B_h$ , a contradiction.

Next, suppose  $\{g_1, g_2\}$  is an edge of  $G$  with  $g_1 \in U_i$  and  $g_2 \in U_j$ ,  $i \neq j$ . The occurrence set of  $g_1$  is connected, meets  $H_i$ , and avoids  $h$  (as  $g_1 \notin B_h$ ), so it is contained in  $H_i$ ; likewise, the occurrence set of  $g_2$  is contained in  $H_j$ . Then no bag contains both  $g_1$  and  $g_2$ , a contradiction.

Finally, every vertex of  $G$  lies in some bag, so every vertex of  $G \setminus B_h$  lies in some territory. A connected component of  $G \setminus B_h$  has no edges leaving any territory, so it lies within a single one.  $\square$ 

**Definition A.21.** Write  $\Lambda := \Lambda(\emptyset)$  for the line graph of  $M$ .<<sup>17</sup> For  $B \subseteq E$ , let  $\Lambda \setminus B$  denote the graph obtained by deleting members of  $B$  from the vertex set of  $\Lambda$ . Denote by  $\pi_B$  the partition of  $E \setminus B$  into connected components of  $\Lambda \setminus B$ . For  $X \subseteq E$ , write

$$\text{parts}_B(X) := |\{P \in \pi_B : P \cap X \neq \emptyset\}|.$$

<span id="page-59-0"></span>**Lemma A.22** (Tree decomposition of  $\Lambda(\sigma)$ ). *Let  $\sigma \in \Sigma$ , and let  $H$  be a tree decomposition of  $\Lambda$  with bags  $(B_u)$ . For each  $X \in \Pi_{\text{open}}(\sigma)$ , let  $O_X := \{u \in V(H) : B_u \cap X \neq \emptyset\}$ , and let Steiner( $O_X$ ) be the minimal subtree of  $H$  containing  $O_X$ .<sup>18</sup> Then the bags*

$$\hat{B}_u := \{X \in \Pi_{\text{open}}(\sigma) : u \in \text{Steiner}(O_X)\}$$

*make  $H$  a tree decomposition of  $\Lambda(\sigma)$ , with*

<span id="page-59-3"></span>
$$|\hat{B}_u| \leq |\{X \in \Pi_{\text{open}}(\sigma) : X \cap B_u \neq \emptyset\}| + \sum_{\substack{X \in \Pi_{\text{open}}(\sigma) \\ X \cap B_u = \emptyset}} (\text{parts}_{B_u}(X) - 1) \quad (21)$$

*for every  $u \in V(H)$ .*

*Proof.* We first verify that  $(\hat{B}_u)$  is a tree decomposition of  $\Lambda(\sigma)$ . Every  $X \in \Pi_{\text{open}}(\sigma)$  is a nonempty subset of  $E$ , and every member of  $E$  lies in some bag of  $H$ , so  $O_X \neq \emptyset$  and  $X \in \hat{B}_u$  for any  $u \in O_X$ . If  $X$  and  $X'$  are adjacent in  $\Lambda(\sigma)$ , there is a  $\sigma$ -unmatched vertex  $v$  and slots  $j_1 \neq j_2$  with  $e_1 := s_v(j_1) \in X$  and  $e_2 := s_v(j_2) \in X'$ ; since  $X \neq X'$  forces  $e_1 \neq e_2$ , the edges  $e_1$  and  $e_2$  are adjacent in  $\Lambda$ , so some bag  $B_u$  contains both, whence  $X, X' \in \hat{B}_u$ . Finally, the occurrence set of each  $X$  is Steiner( $O_X$ ), which is connected.

<span id="page-59-1"></span>

<sup>17</sup>Technically speaking, the vertex set of  $\Lambda$  is the set of singleton classes of  $\Pi_{\text{open}}(\emptyset)$ . For convenience we identify each singleton with the member of  $E$  it contains, so that  $\Lambda$  is a graph on the edge set of  $M$ .

<span id="page-59-2"></span>

<sup>18</sup>The intersection of all subtrees of  $H$  containing the nonempty set  $O_X$  is again such a subtree (for any two vertices in the intersection, every subtree in the family contains the unique  $H$ -path between them).

<!-- page 61 -->

It remains to bound  $|\hat{B}_u|$ . The elements of  $\hat{B}_u$  are classes  $X \in \Pi_{\text{open}}(\sigma)$ ; thus, to prove (21), it suffices to show for  $X \in \hat{B}_u$  that, if  $X \cap B_u = \emptyset$ , then parts  $B_u(X) \geq 2$ .

We do this now.

If  $O_X$  were contained in a single component  $H_i$  of  $H \setminus u$ , then  $\text{Steiner}(O_X) \subseteq H_i$  (as  $H_i$  is a subtree containing  $O_X$ ), contradicting  $u \in \text{Steiner}(O_X)$ . Hence,  $O_X$  meets two distinct components  $H_i$  and  $H_j$  of  $H \setminus u$ . Since  $X \cap B_u = \emptyset$ , the class  $X$  meets the corresponding territories  $U_i$  and  $U_j$ . By [Lemma A.20](#) applied to  $\Lambda$  (with  $h = u$ ), any vertex of  $U_i$  lies in a different connected component of  $\Lambda \setminus B_u$  than any vertex of  $U_j$ . Hence,  $\text{parts}_{B_u}(X) \geq 2$ .  $\square$ 

<span id="page-60-0"></span>**Lemma A.23.** *Let  $\sigma \in \Sigma$  and  $B \subseteq E$ . Say a pair  $(v_1, v_2) \in \sigma$  is  $B$ -crossing if it induces a gluing  $s_{v_1}(j) \sim s_{v_2}(j)$  between two edges outside  $B$  lying in distinct parts of  $\pi_B$ , and let  $\tau_B \subseteq \sigma$  be the subset of pairs that are not  $B$ -crossing.*

Then,

$$\sum_{\substack{X \in \Pi_{\text{open}}(\sigma) \\ X \cap B = \emptyset}} (\text{parts}_B(X) - 1) \leq |\{X' \in \Pi_{\text{closed}}(\sigma) : X' \cap B \neq \emptyset\}| + \text{weight}(\tau_B) - \text{weight}(\sigma). \quad (22)$$

*Proof.* First, since  $\tau_B \subseteq \sigma$ , the partition  $\Pi(\tau_B)$  refines  $\Pi(\sigma)$ . We claim that, moreover, for each  $X \in \Pi(\sigma)$  with  $X \cap B = \emptyset$ , every class  $X' \in \Pi(\tau_B)$  with  $X' \subseteq X$  lies within a single part of  $\pi_B$ . Indeed, any two edges of  $X'$  are joined by a chain of gluings induced by pairs of  $\tau_B$  between edges of  $X'$ ; each such gluing joins two edges outside  $B$  (as  $X' \cap B \subseteq X \cap B = \emptyset$ ) induced by a pair that is not  $B$ -crossing, so it stays within a single part of  $\pi_B$ . Since the classes of  $\Pi(\tau_B)$  contained in  $X$  cover  $X$ , which meets $\text{parts}_B(X)$ parts, there are at least $\text{parts}_B(X)$ of them. Hence,

<span id="page-60-3"></span>

$$\begin{aligned} r(\tau_B) &= \sum_{X \in \Pi(\sigma)} \sum_{\substack{X' \in \Pi(\tau_B) \\ X' \subseteq X}} 1 \\ &\geq r(\sigma) + \sum_{\substack{X \in \Pi(\sigma) \\ X \cap B = \emptyset}} \left( -1 + \sum_{\substack{X' \in \Pi(\tau_B) \\ X' \subseteq X}} 1 \right) \\ &\geq r(\sigma) + \sum_{\substack{X \in \Pi(\sigma) \\ X \cap B = \emptyset}} (\text{parts}_B(X) - 1). \end{aligned} \quad (23)$$

Now, by [Lemma A.15\(i.\)](#), every closed class of  $\tau_B$  remains closed in  $\sigma$ . Say that a class  $X \in \Pi(\sigma)$  *meets* a pair  $(v_1, v_2) \in \sigma$  if some edge of  $X$  is incident to  $v_1$  or  $v_2$ . Any newly closed  $X \in \Pi_{\text{closed}}(\sigma) \setminus \Pi_{\text{closed}}(\tau_B)$  must meet some pair in  $\sigma \setminus \tau_B$ ; otherwise, every  $\sigma$ -gluing between edges of  $X$  is also a  $\tau_B$ -gluing, so  $X$  closed by  $\sigma$  would already be closed by  $\tau_B$ . That is,

<span id="page-60-2"></span><span id="page-60-1"></span>
$$\ell(\sigma) - \ell(\tau_B) \leq |\{X \in \Pi_{\text{closed}}(\sigma) : X \text{ meets some pair in } \sigma \setminus \tau_B\}|. \quad (24)$$

<!-- page 62 -->

We further show that any class  $X \in \Pi(\sigma)$  that meets some pair in  $\sigma \setminus \tau_B$  and satisfies  $X \cap B = \emptyset$  must meet more than one part of  $\pi_B$ . Indeed, suppose  $X$  meets the pair  $(v_1, v_2) \in \sigma \setminus \tau_B$ , say  $\text{wlog } e_1 := s_{v_1}(j_1) \in X$ . Since  $(v_1, v_2)$  is  $B$ -crossing, it induces a gluing  $e'_1 := s_{v_1}(j_0) \sim s_{v_2}(j_0) =: e'_2$  with  $e'_1, e'_2 \notin B$  lying in distinct parts  $P_1 \neq P_2$  of  $\pi_B$ . If  $e_1 \neq e'_1$ , then  $e_1$  and  $e'_1$  are adjacent in  $\Lambda$  (they occupy distinct slots of  $v_1$ ) and both lie outside  $B$  (using  $X \cap B = \emptyset$ ), so they are in the same part; either way,  $e_1 \in P_1$ . Similarly, the gluing at slot  $j_1$  puts  $e_2 := s_{v_2}(j_1)$  in  $X$ , so  $e_2 \notin B$ ; if  $e_2 \neq e'_2$ , then  $e_2$  and  $e'_2$  are adjacent in  $\Lambda$  (they occupy distinct slots of  $v_2$ ) and both lie outside  $B$ ; either way,  $e_2 \in P_2$ . Thus,  $X$  meets both  $P_1$  and  $P_2$ , i.e.  $\text{parts}_B(X) \geq 2$ .

<span id="page-61-1"></span>Hence,

$$\begin{aligned}\ell(\sigma) - \ell(\tau_B) &\stackrel{(24)}{\leq} |\{X \in \Pi_{\text{closed}}(\sigma) : X \text{ meets some pair in } \sigma \setminus \tau_B\}| \\ &\leq |\{X \in \Pi_{\text{closed}}(\sigma) : X \cap B \neq \emptyset\}| + \sum_{\substack{X \in \Pi_{\text{closed}}(\sigma) \\ X \cap B = \emptyset}} (\text{parts}_B(X) - 1). \quad (25)\end{aligned}$$

Subtracting (25) from (23) and using weight =  $r + \ell$  gives (22).

*Proof of Theorem A.18.* By Lemma A.6 applied to the empty matching, we may take a tree decomposition  $H$  of  $\Lambda$  of width  $c_5 - 1$ . Fix  $u \in V(H)$  and apply Lemma A.23 with  $B = B_u$ : since  $\tau_{B_u} \subseteq \sigma$ , the definition of  $\Delta$  gives weight( $\tau_{B_u}$ ) - weight( $\sigma$ )  $\leq \Delta(\sigma)$ , whence

$$\sum_{\substack{X \in \Pi_{\text{open}}(\sigma) \\ X \cap B_u = \emptyset}} (\text{parts}_{B_u}(X) - 1) \leq |\{X' \in \Pi_{\text{closed}}(\sigma) : X' \cap B_u \neq \emptyset\}| + \Delta(\sigma).$$

Combining with (21), and noting that distinct classes of  $\Pi(\sigma)$  are disjoint subsets of  $E$ ,

$$|\hat{B}_u| \leq |\{X \in \Pi(\sigma) : X \cap B_u \neq \emptyset\}| + \Delta(\sigma) \leq |B_u| + \Delta(\sigma) \leq c_S + \Delta(\sigma).$$
Hence, [Lemma A.22](#) exhibits a tree decomposition of  $\Lambda(\sigma)$  of width at most  $c_S + \Delta(\sigma) - 1$ , and [Lemma A.6](#) gives

$$\text{cost}(\sigma) = \text{tw}(\Lambda(\sigma)) + 1 \leq c_S + \Delta(\sigma). \quad \square$$

<span id="page-61-0"></span>

### A.6 $\hat{Y}_K$ is cheap

Recall that we fix an integer budget parameter  $K \geq c_S$ , set  $j = K - c_S$ , and write  $\mathcal{F}_j$  for the set of minimal  $j$ -heavies as in [Definition A.7](#).

<span id="page-61-2"></span>We first use supermodularity to show that, within a union of minimal  $j$ -heavies, no  $S$ -covering matching outweighs the union itself. Combining with the payment bound then gives the desired bound on the cost of  $\hat{Y}_K$ .

<!-- page 63 -->

**Lemma A.24.** *Let  $\mathcal{G} = \{\sigma_1, \dots, \sigma_l\} \subseteq \mathcal{F}_j$  be nonempty with  $\bigcup \mathcal{G} \in \Sigma$ , and let  $\tau \in \Sigma_S$  satisfy  $\tau \subseteq \bigcup \mathcal{G}$ . Then,*

$$\text{weight}(\bigcup \mathcal{G}) \geq \text{weight}(\tau).$$

*In particular, taking  $\tau = \sigma_1$ , the union  $\bigcup \mathcal{G}$  is  $j$ -heavy.*

*Proof.* Write

$$\mu_i := \tau \cup \bigcup_{i'=1}^i \sigma_{i'},$$

so that  $\mu_0 = \tau$  and  $\mu_l = \bigcup \mathcal{G}$  (the latter because  $\tau \subseteq \bigcup \mathcal{G}$ ). Each  $\mu_i$  is a subset of the matching  $\bigcup \mathcal{G}$ , hence itself a matching; it contains  $\tau$ , hence is  $S$ -covering. We show that  $\text{weight}(\mu_{i+1}) \geq \text{weight}(\mu_i)$  for each  $i$ ; the claim then follows by induction.

If  $\sigma_{i+1} \subseteq \mu_i$ , then  $\mu_{i+1} = \mu_i$  and there is nothing to prove. Otherwise,  $\mu_i$  and  $\sigma_{i+1}$  are compatible (their union is a subset of the matching  $\bigcup \mathcal{G}$ ), so, by [Remark A.17](#),  $\mu_i \cap \sigma_{i+1} \in \Sigma_S$ ; moreover, it is a proper subset of  $\sigma_{i+1}$ . Since  $\sigma_{i+1}$  is minimal  $j$ -heavy, its  $S$ -covering proper subset  $\mu_i \cap \sigma_{i+1}$  is not  $j$ -heavy. So, weight being integer-valued,

$$\text{weight}(\sigma_{i+1}) - \text{weight}(\mu_i \cap \sigma_{i+1}) \geq 1.$$

Thus, by supermodularity of weight,

$$\begin{aligned} \text{weight}(\mu_{i+1}) &= \text{weight}(\mu_i \cup \sigma_{i+1}) \\ &\geq \text{weight}(\mu_i) + \text{weight}(\sigma_{i+1}) - \text{weight}(\mu_i \cap \sigma_{i+1}) \\ &\geq \text{weight}(\mu_i) + 1. \end{aligned} \quad \square$$

**Lemma A.9.** *For  $\mathcal{G} \subseteq \mathcal{F}_j$  with  $\bigcup \mathcal{G} \in \Sigma_S$ ,*

$$\text{cost}(\bigcup \mathcal{G}) \leq K.$$

*Proof.* By [Theorem A.18](#), it suffices to show that if  $\tau \in \Sigma$  with  $\tau \subseteq \bigcup \mathcal{G}$ , then  $\text{weight}(\tau) - \text{weight}(\bigcup \mathcal{G}) \leq j$ . (Note that  $\mathcal{G} \neq \emptyset$ , since  $\bigcup \mathcal{G}$  covers  $V_S \neq \emptyset$ , so [Lemma A.24](#) applies below.) There are two possibilities:

- •  $\tau \in \Sigma_S$ . Then, by [Lemma A.24](#) and  $j \geq 0$ ,

$$\text{weight}(\tau) - \text{weight}(\bigcup \mathcal{G}) \leq 0 \leq j.$$

- •  $\tau \notin \Sigma_S$ . By [Lemma A.3](#),  $\text{weight}(\tau) \leq w_S$ . Also,  $\bigcup \mathcal{G}$  is  $j$ -heavy by [Lemma A.24](#). It follows that

$$\text{weight}(\tau) - \text{weight}(\bigcup \mathcal{G}) \leq w_S - (w_S - j) = j.$$

□

<!-- page 64 -->

<span id="page-63-0"></span>

## A.7 Greedy Wick doesn't work

We evaluate a single Wick term  $W_\sigma$  by expanding into plain terms via (10) and evaluating each separately. Hence, the time to evaluate  $W_\sigma$  has exponent equal to the *Wick cost*

$$\text{wcost}(\sigma) := \max_{\tau \supseteq \sigma} \text{cost}(\tau).$$

We might naïvely hope that, for every  $\sigma \in \Sigma_S$ ,

$$\text{wcost}(\sigma) \stackrel{?}{\leq} c_S + \max\{w_S - \text{weight}(\sigma), 0\},$$

so that whenever  $j \geq 0$  and a Wick term is  $j$ -heavy ( $\text{weight}(\sigma) \geq w_S - j$ ) it must be cheap ( $\text{wcost}(\sigma) \leq c_S + j$ ).

Below, we exhibit a counterexample to this hope. In this counterexample,

- • Taking only cheap Wick terms fails: we are forced to drop some  $j$ -heavy Wicks, which immediately causes our MSE to exceed the limit (by [Lemma A.25](#) below, dropped Wick terms contribute their full second moments to the MSE).
- • Taking only  $j$ -heavy Wick terms fails: some heavy Wicks include expensive plain terms, and we will see that they fail to cancel.

<span id="page-63-1"></span>**Lemma A.25** (Nonnegative covariances). *For all  $\sigma, \tau \in \Sigma_S$ ,*

$$\mathbb{E}_T[W_\sigma(T)W_\tau(T)] \geq 0.$$

*Proof.* Same idea as the proof of [Lemma 5.12](#). Draw the doubled diagram  $M_{\text{doub}} = M \sqcup M'$ , and let  $\tau'$  be the copy of  $\tau$  in  $M'$ . By Isserlis for products of Wick products,

$$\mathbb{E}_T[W_\sigma(T)W_\tau(T)] = \sum_{\nu \text{ pure-crossing}} n^{\ell_{\text{doub}}((\sigma \sqcup \tau') \cup \nu)},$$

where the sum is over  $\nu \in \Sigma_{\text{doub}}$  matching each  $\sigma$ -unmatched vertex in  $V$  to a  $\tau'$ -unmatched vertex in  $V'$ . (If  $\sigma$  and  $\tau'$  leave differing numbers of unmatched copies of some tensor, no such  $\nu$  exists, the sum is empty, and the expectation is zero.) Every term is a nonnegative power of  $n$ , so the sum is nonnegative.  $\square$ 

For the counterexample, take  $j = 0$  (i.e.  $K = c_S$ ), set

$$T := (A, B, C, t), \quad S := s,$$

where  $t, s \in \mathbb{R}^n$  and  $A, B, C \in \mathbb{R}^{n \times n}$  all have i.i.d.  $\mathcal{N}(0, 1)$  entries, and define

$$\begin{aligned} M(T, S) &:= \sum_{\iota_1, \iota_2, \iota_3, \iota_4 \in [n]} s_{\iota_1} s_{\iota_1} t_{\iota_1} A_{\iota_1 \iota_2} B_{\iota_2 \iota_3} C_{\iota_3 \iota_4} t_{\iota_4} \\ &= \sum_{\iota_1 \in [n]} s_{\iota_1}^2 t_{\iota_1} (ABCt)_{\iota_1}. \end{aligned}$$

<!-- page 65 -->

We name the edges $\iota_1, \iota_2, \iota_3, \iota_4$ after the summation indices. Diagrammatically,

*[Diagram: $M(T, S) =$ a tensor network in which three legs labelled $s$, $s$, $t$ (top to bottom) meet at a vertex $A$, the middle $s$ leg being the edge $\iota_1$; $A$ is joined to $B$ by the edge $\iota_2$, $B$ to $C$ by the edge $\iota_3$, and $C$ to a leg $t$ by the edge $\iota_4$.]*

Let  $t_1, t_2$  denote the two copies of  $t$ , and likewise  $s_1, s_2$  for the two copies of  $s$ .

Since $A, B, C$ appear once each, they can never be matched. Hence,

$$\Sigma = \{\emptyset, \{(t_1, t_2)\}, \sigma^*, \tau^*\}, \quad \sigma^* := \{(s_1, s_2)\}, \quad \tau^* := \{(s_1, s_2), (t_1, t_2)\},$$
with  $\Sigma_S = \{\sigma^*, \tau^*\}$ . The pair  $(s_1, s_2)$  glues  $\iota_1$  to itself, leaving the partition of  $E$  unchanged, while  $(t_1, t_2)$  glues  $\iota_1$  to  $\iota_4$ . Moreover, every class is open for every matching, since every edge is incident to one of the never-matched  $A, B, C$ ; thus  $\text{weight}(\sigma) = p(\sigma) = r(\sigma)$ . We tabulate:

| $\sigma$ | $\Pi(\sigma)$ | $\text{weight}(\sigma)$ | $M_\sigma(T, S)$ | $\text{cost}(\sigma)$ |
|----------|---------------|-----------|------------------|---------|
| $\emptyset$ | $\{\iota_1\}, \{\iota_2\}, \{\iota_3\}, \{\iota_4\}$ | 4 | $M(T, S)$ | 2 |
| $\{(t_1, t_2)\}$ | $\{\iota_1, \iota_4\}, \{\iota_2\}, \{\iota_3\}$ | 3 | $\sum_{\iota_1} s_{\iota_1}^2 (ABC)_{\iota_1\iota_1}$ | 3 |
| $\sigma^*$ | $\{\iota_1\}, \{\iota_2\}, \{\iota_3\}, \{\iota_4\}$ | 4 | $t^{\top} ABC t$ | 2 |
| $\tau^*$ | $\{\iota_1, \iota_4\}, \{\iota_2\}, \{\iota_3\}$ | 3 | $\text{tr}(ABC)$ | 3 |

Reading off the table,  $c_S = 2$  and  $w_S = \max\{4, 3\} = 4$  (maximizing over the two rows outside  $\Sigma_S$ ).

Hence  $\sigma^*$  is 0-heavy, but

$$\begin{aligned}\text{wcost}(\sigma^*) &= \max\{\text{cost}(\sigma^*), \text{cost}(\tau^*)\} = 3 \\ &> c_S + \max\{w_S - \text{weight}(\sigma^*), 0\} = 2,\end{aligned}$$

so the hope fails. Explicitly, by (10) and (16),

$$\begin{aligned} W_{\tau^*}(T) &= \text{tr}(ABC), \\ W_{\sigma^*}(T) &= t^{\top} ABC t - \text{tr}(ABC), \\ Y(T) &= W_{\sigma^*}(T) + W_{\tau^*}(T) = t^{\top} ABC t. \end{aligned}$$

At  $j = 0$ , the time budget is  $O(n^{cs}) = O(n^2)$  and the MSE limit of [Lemma A.10](#) is  $O(n^{ws-1}) = O(n^3)$ . Now:

- • Neither Wick term is cheap ( $\text{wcost}(\tau^*) = \text{cost}(\tau^*) = 3$  as well), so taking only cheap Wick terms yields the zero estimator. In particular, we drop the 0-heavy  $W_{\sigma^*}$ , so, by [Lemma A.25](#), the MSE is at least  $E_T[W_{\sigma^*}^2] = \Theta(n^{\text{weight}(\sigma^*)}) = \Theta(n^4)$  by [Lemma 5.12](#), exceeding the limit.

<!-- page 66 -->

- • The only 0-heavy matching is  $\sigma^*$ , since  $\text{weight}(\tau^*) = 3 < w_S$ . Taking only 0-heavy Wick terms thus yields  $W_{\sigma^*}$  alone, whose plain-basis expansion contains the expensive term  $\text{tr}(ABC)$  with coefficient  $-1$ ; nothing cancels it, so this estimator takes  $\Theta(n^3) = \Theta(n^{K+1})$  time.

By contrast, since  $\sigma^* \subseteq \tau^*$ , we have  $\mathcal{F}_0 = \{\sigma^*\}$ , and our estimator takes both Wick terms:

$$\hat{Y}_{cs}(T) = W_{\sigma^*}(T) + W_{\tau^*}(T) = M_{\sigma^*}(T) = t^{\top} ABCt,$$

where the expensive  $\text{tr}(ABC)$  has cancelled, as promised by (17). This runs in  $\Theta(n^{cs}) = \Theta(n^2)$  time; in this example it moreover equals  $Y$  exactly, so the MSE is zero.

<span id="page-65-0"></span>**B Approximate sketching for a product of two functions**

In [Section 3.1](#), we saw that if Alice could send real numbers at a cost of one bit each, then projecting  $f$  onto the top eigenfunctions of  $A := \mathbb{E}_{g \sim G} [gg^T]$  would achieve constant cumulative squared error. In this appendix we prove that a rounded version of that projection works with genuine bits, establishing the  $M(f, g, x) := f(x)g(x)$  case of [Theorem 1.1](#) with an explicit protocol. (In [Theorem 1.1](#), that case has  $k = 1$ , for  $f$  and  $g$  with values in  $\{\pm 1\}$ ; the theorem we prove here allows values in  $[-1, 1]$ .) The proof does not go through generic chaining: the nets it implicitly constructs are plain uniform  $\epsilon$ -nets, of the kind used in Dudley’s entropy bound, in contrast with the adaptive nets that the argument of [Section 3.2](#) requires in general. We comment on this contrast in [Remarks B.6](#) and [B.7](#) at the end of the appendix.

We keep the notation of [Section 3.1](#):  $P$  is the distribution over inputs and  $\langle f, g \rangle := \mathbb{E}_{x \sim P}[f(x)g(x)]$ ; we assume without loss of generality that  $P$  has full support (inputs of probability zero can be dropped), so that this is a genuine inner product. We fix an eigendecomposition of  $A := \mathbb{E}_{g \sim G}[gg^\top]$ , with eigenvalues  $\lambda_1 \geq \cdots \geq \lambda_N \geq 0$  and orthonormal eigenfunctions  $u_1, \dots, u_N$ , and write  $\sigma_i := \sqrt{\lambda_i}$ . The trace computation in [Section 3.1](#) gives  $\sum_i \lambda_i = \text{tr } A \leq 1$ , with equality when  $g$  takes values in  $\{\pm 1\}$ .

**Theorem B.1.** *For any distributions  $P$  over  $[N]$  and  $G$  over functions  $g: [N] \rightarrow [-1, 1]$ , there are one-way protocols  $(\text{Est}_m)_{m \geq 1}$ , where in  $\text{Est}_m$  Alice sends at most  $m$  bits, such that for every  $f: [N] \rightarrow [-1, 1]$ ,*

$$\sum_{m=1}^{\infty} \mathbb{E}_{g \sim G} [(\langle f, g \rangle - \text{Est}_m(f, g))^2] \leq C$$

for a universal constant C.

As in [Section 3.1](#), the only property of  $f$  we will use is  $\|f\| \leq 1$ . Bob's answer will always have the form  $\text{Est}_m(f, g) = \langle \hat{f}, g \rangle$ , where  $\hat{f}$  is an approximation of  $f$ 

<!-- page 67 -->

that he decodes from Alice’s message, and as computed in Section 3.1, the mean squared error of such an answer is

<span id="page-66-0"></span>
$$E_{g\sim G} \left[ \left( \langle f, g \rangle - \langle \hat{f}, g \rangle \right)^2 \right] = \sum_{i=1}^N \lambda_i \langle u_i, f - \hat{f} \rangle^2 = \sum_{i=1}^N (\sigma_i \alpha_i - \sigma_i \hat{\alpha}_i)^2, \quad (26)$$
where  $\alpha_i := \langle u_i, f \rangle$  and  $\hat{\alpha}_i := \langle u_i, \hat{f} \rangle$  are the coordinates of  $f$  and  $\hat{f}$  in the eigenbasis. So the numbers Alice needs to communicate are the rescaled coordinates  $\sigma_i \alpha_i$ , and the price of approximating them is the squared Euclidean distance in the rescaled coordinates. Since  $\sum_i \alpha_i^2 = \|f\|^2 \leq 1$ , the vector  $(\sigma_i \alpha_i)_i$  lies in the ellipsoid with semi-axes  $\sigma_1, \dots, \sigma_N$ .

**The protocol.** The protocol has a tolerance parameter  $\epsilon > 0$ , which we will later set based on the bit budget. Let

$$I_\epsilon := \{i \mid \sigma_i > \epsilon\}, \quad s := |I_\epsilon|, \quad \delta := \frac{\epsilon}{\sqrt{s}}.$$

(If  $I_\epsilon$  is empty, the message is empty and  $\hat{f} = 0$ ; assume  $s \geq 1$  in what follows.) Alice rounds each rescaled coordinate in  $I_\epsilon$  to precision  $\delta$ : she computes the integers

$$k_i := \text{round} \left( \frac{\sigma_i \alpha_i}{\delta} \right), \quad i \in I_\epsilon,$$
and sends them in increasing order of  $i$ , each encoded by the code of [Lemma B.3](#) below. Bob splits the message back into the  $k_i$  (the code is prefix-free, and he knows he is receiving exactly  $s$  integers) and answers  $\langle \hat{f}, g \rangle$  where

$$\hat{f} := \sum_{i \in I_\epsilon} \frac{\delta k_i}{\sigma_i} u_i, \quad \text{i.e.} \quad \sigma_i \hat{\alpha}_i = \begin{cases} \delta k_i & \text{if } i \in I_\epsilon \\ 0 & \text{otherwise.} \end{cases}$$

Both parties know  $G$  and therefore  $A$ , so the eigendecomposition we fixed,  $I_\epsilon$ ,  $s$  and  $\delta$  are shared knowledge and cost nothing to communicate. Everything here is also cheap to compute: the eigendecomposition of  $A$  depends only on  $G$  and can be computed by both parties in advance, after which producing a sketch amounts to  $s$  inner products and roundings.

**Error analysis.**

**Lemma B.2.** *For any  $f$  with  $\|f\| \leq 1$ , the protocol with tolerance  $\epsilon$  has mean squared error at most  $\frac{5}{4}\epsilon^2$ .*

Proof. By Equation (26), the error splits over coordinates:

$$E_{g\sim G} \left[ \left( \langle f, g \rangle - \langle \hat{f}, g \rangle \right) \right]^2 = \sum_{i \in L_c} (\sigma_i \alpha_i - \delta k_i)^2 + \sum_{i \notin L_c} \sigma_i^2 \alpha_i^2.$$

Rounding moves each number by at most  $\delta/2$ , so the first sum is at most  $s \cdot \delta^2/4 = \epsilon^2/4$ . In the second sum  $\sigma_i \leq \epsilon$ , so it is at most  $\epsilon^2 \sum_i \alpha_i^2 \leq \epsilon^2$ .  $\square$ 

<!-- page 68 -->

**Message length.**

**Lemma B.3.** *There is a prefix-free binary code for  $\mathbb{Z}$  in which the encoding of  $k$  has length at most  $2\log_2(|k| + 1) + 3$ .*

*Proof.* First identify  $k$  with a distinct positive integer  $k' := 2|k| + \mathbb{1}(k > 0) + 1 \leq 2|k| + 2$ . Then encode  $k'$  by its binary representation, which has  $\lfloor \log_2 k' \rfloor + 1$  bits, preceded by  $\lfloor \log_2 k' \rfloor$  zeros. The number of leading zeros tells the decoder how many bits to read next, so the code is prefix-free, and its length is  $2\lfloor \log_2 k' \rfloor + 1 \leq 2\log_2(|k| + 1) + 3$ .  $\square$ 

The lengths of the individual codewords depend on  $f$ : a coordinate  $\sigma_i \alpha_i$  that happens to be small is cheap to send even when  $\sigma_i / \epsilon$  is large. It is only the *total* length that we can bound uniformly in  $f$ .

**Lemma B.4.** *For any  $f$  with  $\|f\| \leq 1$ , the protocol with tolerance  $\epsilon$  sends at most  $B(\epsilon)$  bits, where*

$$B(\epsilon) := \sum_{i: \sigma_i > \epsilon} \left( 8 + 2\log_2 \frac{\sigma_i}{\epsilon} \right).$$

*Proof.* By [Lemma B.3](#), the message length is at most  $\sum_{i \in I_\epsilon} (2\log_2(|k_i| + 1) + 3)$ . Since rounding changes a number by at most  $\frac{1}{2}$ ,

$$|k_i| + 1 \leq \frac{|\sigma_i \alpha_i|}{\delta} + \frac{3}{2} = |\alpha_i| \sqrt{s} \cdot \frac{\sigma_i}{\epsilon} + \frac{3}{2} \leq \left( |\alpha_i| \sqrt{s} + \frac{3}{2} \right) \left( \frac{\sigma_i}{\epsilon} + 1 \right),$$

using  $ab + \frac{3}{2} \leq (a + \frac{3}{2})(b + 1)$  for  $a, b \geq 0$  in the last step. The second factor satisfies  $\log_2(\sigma_i / \epsilon + 1) \leq 1 + \log_2(\sigma_i / \epsilon)$  since  $\sigma_i / \epsilon \geq 1$  on  $I_\epsilon$ . The first factor can be large for a few coordinates (when  $f$  is concentrated on them), but not for many at once: since  $t \mapsto \log_2(t + \frac{3}{2})$  is concave and  $\sum_{i \in I_\epsilon} |\alpha_i| \leq \sqrt{s} \|f\| \leq \sqrt{s}$  by Cauchy–Schwarz,

$$\sum_{i \in I_\epsilon} \log_2 \left( |\alpha_i| \sqrt{s} + \frac{3}{2} \right) \leq s \log_2 \left( \frac{\sqrt{s}}{s} \sum_{i \in I_\epsilon} |\alpha_i| + \frac{3}{2} \right) \leq s \log_2 \frac{5}{2}.$$

The total length is therefore at most

$$\sum_{i \in I_\epsilon} \left( 3 + 2\log_2 \frac{5}{2} + 2 + 2\log_2 \frac{\sigma_i}{\epsilon} \right) \leq \sum_{i \in I_\epsilon} \left( 8 + 2\log_2 \frac{\sigma_i}{\epsilon} \right). \quad \square$$

**From tolerances to bit budgets.** Given a budget of  $m$  bits, Alice runs the protocol with the finest dyadic tolerance she can afford:

$$\epsilon(m) := 2^{-\ell(m)}, \quad \ell(m) := \max \left\{ \ell \in \mathbb{Z} \mid B(2^{-\ell}) \leq m \right\}.$$

<!-- page 69 -->

The maximum exists:  $B(2^{-\ell}) = 0$  when  $2^{-\ell} \geq \sigma_1$ , while  $B(2^{-\ell}) \geq 2 \log_2(\sigma_1 2^{\ell}) \rightarrow \infty$  as  $\ell \rightarrow \infty$ . (This assumes  $\sigma_1 > 0$ ; if  $A = 0$  then  $\langle f, g \rangle = 0$  almost surely and Bob can always answer 0.) By [Lemma B.4](#), the message fits in the budget for every  $f$ , and by [Lemma B.2](#), the cumulative squared error is at most  $\frac{5}{4} \sum_m 4^{-\ell(m)}$ . It remains to bound this sum.

$$\mathbf{Lemma B.5.} \quad \sum_{m=1}^{\infty} 4^{-\ell(m)} \leq 57 \sum_{i=1}^N \sigma_i^2 \leq 57.$$

*Proof.* If  $\ell(m) = \ell$ , then  $B(2^{-\ell-1}) > m$  by maximality, so at most  $B(2^{-\ell-1})$  values of  $m$  have  $\ell(m) = \ell$ . Grouping the budgets by their value of  $\ell(m)$  and then exchanging sums,

$$\sum_{m=1}^{\infty} 4^{-\ell(m)} \leq \sum_{\ell \in \mathbb{Z}} 4^{-\ell} B(2^{-\ell-1}) = \sum_{i=1}^N \sum_{\ell: 2^{-\ell-1} < \sigma_i} 4^{-\ell} (8 + 2 \log_2(2^{\ell+1} \sigma_i)).$$

Fix  $i$  with  $\sigma_i > 0$  and let  $\ell_i := \min\{\ell \mid 2^{-\ell-1} < \sigma_i\}$ , so that  $\sigma_i \leq 2^{-\ell_i} < 2\sigma_i$ . Writing  $\ell = \ell_i + j$  with  $j \geq 0$ , we have  $4^{-\ell} \leq 4\sigma_i^2 \cdot 4^{-j}$  and  $\log_2(2^{\ell+1} \sigma_i) \leq 1 + j$ , so direction  $i$  contributes at most

$$4\sigma_i^2 \sum_{j=0}^{\infty} 4^{-j} (10 + 2j) = \frac{512}{9} \sigma_i^2 < 57\sigma_i^2$$

to the double sum: the coarsest relevant scale  $2^{-\ell} \approx \sigma_i$  contributes  $O(\sigma_i^2)$ , and the finer scales decay geometrically from there. Summing over  $i$  finishes the proof.  $\square$ 

*Proof of Theorem B.1.* At budget  $m$ , Alice and Bob run the protocol with tolerance  $\epsilon(m)$ ; the message has at most  $B(\epsilon(m)) \leq m$  bits. By [Lemmas B.2](#) and [B.5](#), the cumulative squared error is at most  $\frac{5}{4} \cdot 57 < 72$ , so the theorem holds with  $C = 72$ .  $\square$ 

*Remark B.6* (the nets are uniform and explicit). Since the integer code is prefix-free and every message has length at most  $B(\epsilon)$ , the protocol with tolerance  $\epsilon$  has at most  $2^{B(\epsilon)+1}$  possible messages (there are fewer than  $2^{B+1}$  binary strings of length at most  $B$ ), and hence at most  $2^{B(\epsilon)+1}$  possible reconstructions  $\hat{f}$ . In the language of [Section 3.2](#): in the product case, the encoding  $v_f$  is linear in  $f$  and  $\|v_f - v_h\|^2 = (f - h)^\top A(f - h)$ , so the set  $V$  of [Definition 3.2](#) is contained in the ellipsoid  $E := \{v_h \mid \|h\| \leq 1\}$  with semi-axes  $\sigma_1, \dots, \sigma_N$ , and by [Lemma B.2](#), the reconstructions form an  $\epsilon\sqrt{5/4}$ -net of  $E$  of size at most  $2^{B(\epsilon)+1}$ . If we define

$$e_b(T) := \inf \left\{ \epsilon > 0 \mid T \text{ has an } \epsilon\text{-net of size at most } 2^b \right\},$$

<!-- page 70 -->

then [Lemmas B.4](#) and [B.5](#), via the budget rule  $\epsilon(m)$ , together say that for every ellipsoid  $E$  with semi-axes  $\sigma_i$ ,

$$\sum_{b=1}^{\infty} e_b(E)^2 = O\left(\sum_i \sigma_i^2\right),$$

witnessed by explicit, *uniform* nets: a fixed sequence of nets whose resolution is the same everywhere in  $E$ , with no adaptation to the point being encoded.

<span id="page-69-0"></span>*Remark B.7* (for ellipsoids, squared error does not need chaining). The proof of [Theorem 1.1](#) in [Section 3.2](#) obtains cumulative squared error from the crude bound  $\sum_r 2^r d(v, V_{2^r})^2 \leq (\sum_r \sqrt{2^r} d(v, V_{2^r}))^2$ , and then invokes Talagrand’s theorem to produce nets making the right-hand side  $O(E_{z \sim \mathcal{N}(0, I)}[\max_{v \in V} \langle z, v \rangle])$  — which is  $O(1)$  for the ellipsoids of the product case. Those nets are non-uniform: how well  $V_{2^r}$  covers the neighborhood of  $v$  is allowed to depend on  $v$ , and only the weighted sum along each chain is controlled. For the *unsquared* functional, this non-uniformity is genuinely needed, even for the ellipsoids of the product case. Take  $\lambda_i \propto 1/i$  (normalized so that  $\sum_i \lambda_i = 1$ ): covering  $E$  at resolution  $\epsilon$  costs  $\Theta(\epsilon^{-2}/\log N)$  bits for every  $\epsilon$  between  $\sigma_N$  and  $\sigma_1$ , so each of the  $\Theta(\log N)$  dyadic scales in that range contributes  $\Theta(1/\sqrt{\log N})$  to  $\sum_r \sqrt{2^r} e_{2^r}(E)$ , which is therefore  $\Theta(\sqrt{\log N})$ . The non-uniform nets of Talagrand’s theorem, by contrast, achieve  $O(1)$  — as they must, since  $E_z[\max_{v \in E} \langle z, v \rangle] \leq \sqrt{\sum_i \lambda_i} \leq 1$  by Cauchy–Schwarz. (Bounding the chaining functional with uniform nets is exactly Dudley’s entropy bound, and this ellipsoid is the standard example of its slack.) After squaring, the uniform-net version of the argument of [Section 3.2](#) would therefore only give  $O(\log N)$ .

This appendix avoids the loss not by using better nets — they are the same uniform nets — but by never passing through the unsquared functional. Summing squared radii is more forgiving than squaring a sum of radii: in  $\sum_b e_b(E)^2$ , direction  $i$  contributes  $O(\sigma_i^2)$  at the coarsest scale  $\epsilon \approx \sigma_i$  and geometrically less at each finer scale (this is the computation in [Lemma B.5](#)), so the scales decouple, and no logarithm can accumulate across them. In the unsquared functional, the weights  $\sqrt{2^r}$  make all  $\Theta(\log N)$  scales of the ellipsoid above contribute equally; that is the slack which admissible sequences exist to repair, and cumulative squared error never needed the repair.

This is a feature of ellipsoids, not of squared error alone. For general sets — and [Section 3.2](#) must handle the sets  $V$  arising from arbitrary  $M$ , not just ellipsoids — uniform nets lose logarithmic factors even in the squared sum: from the known entropy numbers of the unit ball  $T$  of  $\ell_1^n$  (namely  $e_b(T) \asymp \sqrt{\log(1+n/b)}/b$  for  $\log n \leq b \leq n$ ), one can check that  $\sum_b e_b(T)^2 = \Theta(\log^2 n)$ , while chaining gives  $O(E_z[\max_{v \in T} \langle z, v \rangle]^2) = O(\log n)$ . So generic chaining is doing real work in the argument of [Section 3.2](#); it just happens to be unnecessary for a product.

<!-- page 71 -->

## C AI disclosure

Various AI tools (ChatGPT 5.5 and 5.6, Claude Opus 5 and Fable 5, and Gemini 2) made substantial contributions to the content of this paper. The primary use of these tools was to discuss ideas, solve subproblems, find relevant literature, and so on, similar to a human collaborator. This kind of usage is entangled with author contributions and affects most of the paper. In a few specific cases, an AI tool discovered the main idea behind a result, as follows:

- • GPT 5.5 identified that generic chaining could be used to solve the “distribution sketching” special case of Theorem 1.1 in which  $M(f, g, x) := g(f(x))$ , and went on to provide a provide a proof sketch of the full result based on the same idea.
- • GPT 5.6 proved the budget cap lemma, Lemma 4.4, used in the proof of Threorem 1.2.
- • Gemini 2 proved the result in Section 4.2.1 that updating on random runs does not suffice.
- • GPT 5.6 and Claude Fable 5 proved the technical treewidth lemma in Appendix A.5 and the counterexample to greedy Wick in A.7.
- • Claude Fable 5 came up with the protocol used in the proof of Theorem B.1.

These results were all digested by an author before the proof was written. The large majority of the paper was written by an author with minimal AI assistance, such as for minor rephrasings and creating diagrams. However, in a few cases, an AI draft was used that was then carefully verified and edited by an author:

• Claude Fable 5 produced an initial draft of Section 5.2.  
• GPT 5.6 and Claude Fable 5 produced an initial draft of Appendices A.5 and A.7.  
• Claude Fable 5 produced an initial draft of Appendix B.

The authors verified the correctness and originality of all content including references.

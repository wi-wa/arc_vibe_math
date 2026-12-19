<!-- Converted from TENSOR_PROGRAMS_IVB_ADAPTIVE_OPTIMIZATION_IN_THE_INFINITE-WIDTH_LIMIT.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

# **Tensor Programs IVb: Adaptive Optimization in the $\infty$ -Width Limit**

arXiv:2308.01814v2 [cs.LG] 7 Aug 2023

Greg Yang xAI

Etai Littwin Apple

## Abstract

Going beyond stochastic gradient descent (SGD), what new phenomena emerge in wide neural networks trained by adaptive optimizers like Adam? Here we show: The same dichotomy between feature learning and kernel behaviors (as in SGD) holds for general optimizers as well, including Adam — albeit with a nonlinear notion of “kernel.” We derive the corresponding “neural tangent” and “maximal update” limits for any architecture. Two foundational advances underlie the above results: 1) A new Tensor Program language, N E ⊗OR ⊤, that can express how adaptive optimizers process gradients into updates. 2) The introduction of bra-ket notation (borrowed from quantum physics) to drastically simplify expressions and calculations in Tensor Programs. This work summarizes and generalizes all previous results in the Tensor Programs series of papers.

*[Diagram: "Space of $\infty$-Width Neural Networks Trained by Adaptive Optimizers". A grey square contains a shaded region labeled "Operator Regime" whose top vertex is the point "Maximal Update", whose left vertex is near the point "Standard", and whose bottom edge passes through the point "Neural Tangent". The upper-right boundary of the region is drawn thick and labeled "Feature Learning". The area to the upper left, outside the region, is labeled "Unstable, Unfaithful, or Trivial".]*

<!-- page 2 -->

## Contents

1 Introduction 5 1.1 Related Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7 1.2 Notations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7 1.2.1 The Tensor Program Ansatz: Representing Vectors via Random Variables . 8 10 1.2.2 IID Copies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1.2.3 Big-O Notation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 2 Exposition of Main Results 12 2.1 Optimizers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12 2.2 abcd-Parametrizations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13 2.3 Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 2.4 Neural Tangent . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15 2.4.1 Continuous Time Intuition . . . . . . . . . . . . . . . . . . . . . . . . . . 16 2.4.2 Infinite-Width Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16 2.4.3 Lack of Feature Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . 18 2.5 Maximal Update . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18 2.5.1 Shallow Infinite-Width Limit . . . . . . . . . . . . . . . . . . . . . . . . . 19 2.6 NE⊗OR⊤: Tensor Program with Nonlinear Outer Products . . . . . . . . . . . . . 19 2.6.1 The NE⊗OR⊤ Language . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 2.6.2 Setups . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 2.6.3 Limit Objects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21 2.6.4 The Master Theorem . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 2.7 Maximal Update for Deep MLP . . . . . . . . . . . . . . . . . . . . . . . . . . 23 2.8 Dynamical Dichotomy: The Classification of abcd-Parametrizations . . . . . . . 24 2.8.1 Technical Assumptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 2.8.2 Size of Feature Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 2.8.3 Stability and Faithfulness . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 2.8.4 Nontriviality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27 2.8.5 Feature Learning and Operator Regimes . . . . . . . . . . . . . . . . . . . 27 2.8.6 Classification of abcd-Parametrizations . . . . . . . . . . . . . . . . . . . 27 2.9 Infinite-Width Limits for Any Architecture . . . . . . . . . . . . . . . . . . . . . . 29

<!-- page 3 -->

2.9.1 Representating Architectures via Tensor Programs . . . . . . . . . . . . . 29 2.9.2 abcd-Parametrization for Any Architecture . . . . . . . . . . . . . . . . . 30 2.9.3 Interlude: Backpropagation and Total Programs . . . . . . . . . . . . . . . 31 2.9.4 Training Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32 2.9.5 Neural Tangent Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32 2.9.6 Maximal Update Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34 2.10 Extensions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36 2.10.1 Weight Decay . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36 2.10.2 Update Clipping and Normalization . . . . . . . . . . . . . . . . . . . . . 37 2.10.3 Second Moment Factoring ala Adafactor . . . . . . . . . . . . . . . . . . 40 2.10.4 Future Optimizers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40 2.11 Proof Sketch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40 3 Proofs of Infinite-Width Limits 42 3.1 Proof of Classification of abcd-Parametrizations . . . . . . . . . . . . . . . . . . . 42 3.1.1 Program Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43 3.1.2 Program Construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45 3.1.3 The Infinite-Width Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . 48 3.1.4 r = 0 Implies Feature Learning . . . . . . . . . . . . . . . . . . . . . . . 49 3.2 Proof of Maximal Update Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . 51 3.3 Proof of Neural Tangent Limit . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52 4 Proof of Master Theorem 54 4.1 Basic Tools . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54 4.1.1 Review of Moore-Penrose Pseudo-Inverse . . . . . . . . . . . . . . . . . . 55 4.1.2 Baranyai’s Theorem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56 4.2 Basic Objects and Operations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56 4.2.1 Fixed-Dimensional Random Variables and Vectors . . . . . . . . . . . . . 56 56 4.2.2 Space of Random Sequences . . . . . . . . . . . . . . . . . . . . . . . . . 4.2.3 Multi-Tensors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57 4.2.4 Constant Tensors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57 4.2.5 IID Tensors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58  $4 . 2 . 6 \; \; \; \mathrm { A v e r a g i n g } \; \mathrm { o v e r } \, n \,$  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58 4.2.7 Implicit Broadcasting of Nonlinearities on Multi-Tensors . . . . . . . . . . 58 4.2.8 Nonlinear Outer Products . . . . . . . . . . . . . . . . . . . . . . . . . . 59 4.3 Vanishing and Bounded Moments . . . . . . . . . . . . . . . . . . . . . . . . . . 60 60 4.3.1 Moment-Bounded Multi-Tensors . . . . . . . . . . . . . . . . . . . . . . . 4.3.2 Vanishing Multi-Tensors . . . . . . . . . . . . . . . . . . . . . . . . . . . 61 4.3.3 Equivalence Modulo Vanishing Multi-Tensors . . . . . . . . . . . . . . . . 62 4.3.4 Distributional Equivalence (aka Dequivalence) . . . . . . . . . . . . . . . 65

<!-- page 4 -->

| 4.4      | Getting Equivalence From Distributional Equivalence . . . . .           | 67        |
|----------|-------------------------------------------------------------------------|-----------|
| 4.4.1    | Proof of Lemma 4.4.5 . . . . .                                          | 70        |
| 4.5      | Matrix Pseudo-Inverse . . . . .                                         | 72        |
| 4.6      | Uniformized Tensor Programs . . . . .                                   | 73        |
| 4.6.1    | Uniformized NETSOR $\top$ . . . . .                                     | 73        |
| 4.6.2    | Uniformized NE $\otimes$ OR $\top$ . . . . .                            | 73        |
| 4.6.3    | Setup and Constructions . . . . .                                       | 73        |
| 4.7      | NETSOR $\top$ Master Theorem, Vectorwise Convergence . . . . .          | 74        |
| 4.7.1    | Proof Setup . . . . .                                                   | 74        |
| 4.7.2    | Proof Plan . . . . .                                                    | 75        |
| 4.7.3    | Exact Formulas . . . . .                                                | 76        |
| 4.7.4    | Showing 3) . . . . .                                                    | 77        |
| 4.7.5    | Showing 2) . . . . .                                                    | 77        |
| 4.7.6    | Showing 1) . . . . .                                                    | 77        |
| 4.8      | NE $\otimes$ OR $\top$ Master Theorem, Vectorwise Convergence . . . . . | 77        |
| 4.9      | Proof of NE $\otimes$ OR $\top$ Master Theorem Theorem 2.6.10 . . . . . | 79        |
| 4.9.1    | Relaxing Initial Scalar Requirement . . . . .                           | 79        |
| 4.9.2    | Proof of Non-Gaussian NE $\otimes$ OR $\top$ Master Theorem . . . . .   | 79        |
| <b>5</b> | <b>Experiments</b>                                                      | <b>81</b> |
| 5.1      | Numerical Verification . . . . .                                        | 81        |

<!-- page 5 -->

<span id="page-4-0"></span>

## Chapter 1

## Introduction

While historically the deep learning theory literature has by-and-large (carelessly in hindsight) identified “infinite-width neural networks” with “neural tangent kernel” [3, 21] or “gaussian process” [14, 20, 29, 33], by now we understand these are just particular kinds of infinite-width limit with simple mathematics. Indeed, there also exists a “feature learning regime” with much more complex mathematics but also all the actually desired properties of a neural network [7, 8, 31, 32, 34, 36]. Yang & Hu [45] precisely characterized this so-called Dynamical Dichotomy: there is no other regime that can happen for MLPs trained by SGD in finite time.

Does Adaptive Optimization Create New Large Width Behavior? In practice, of course, most neural networks of importance are trained by adaptive optimizers like Adam [19]. Can new phenomenon arise in the infinite-width limit of adaptive optimizers? For example, if one invokes the (not-quite-correct) intuition that neural network trained with small learning rate exhibits kernel behavior, then one might suppose that these optimizers may adaptively enforce large effective learning rates. This prevents kernel behavior and may even “supercharge” feature learning.

But it turns out there’s nothing special about adaptive optimizers in this regard. Essentially the exact dichotomy of feature learning vs kernel regime plays out for any adaptive optimizer. This means there is also a “neural tangent kernel” limit for any adaptive optimizer, where the network evolution can be captured solely by some kind of evolution equation in the function space — albeit no longer a linear equation. This also means that “maximal update” parametrization can be defined for e.g., Adam, that maximizes feature learning in a suitable sense. Indeed, [47] already contained an intuitive derivation of this µP for Adam, and showed it preserves optimal hyperparameters as ones scales the width of a model (e.g., Transformer [39]). Part of this work serves to fill the gap in [47]’s theoretical foundations.

Tensor Program with Nonlinear Outer Products To achieve this result, we leverage the Tensor Programs framework: express the adaptive optimization of a network in any parametrization in a Tensor Program, and invoke the Master Theorem to take the infinite-width limit of the whole computation, obtaining in particular the limit at the end of training.

Yet, there is one problem: no previous Tensor Program language can express adaptive optimization! The main issue is the expression of the entrywise “normalization” of the gradient done by the optimizer: For example, in the first step of training, Adam essentially just takes the sign of the gradient; while previous Tensor Program languages like NETSOR⊤ can express this operation for the input and output weights, they cannot do so for the hidden weights.1

Thus, we extend NETSOR⊤ (pronounced “NETS-ert”) to a new language NE⊗OR⊤ (pronounced “NEK-zort”) by allowing such operations. More precisely, this operation can be construed as a “nonlinear outer product” of vectors.2 For example, a nonlinear outer product z of two vectors

<span id="page-4-1"></span>

1More generally, NETSOR⊤ can only express this for vector-like (1 dimension tends to infinity) parameters but not matrix-like (2 dimensions).

<span id="page-4-2"></span>

2This was called “nonlinear tensor product” in [47], but here we adopt the term outer to avoid over-using the word tensor.

<!-- page 6 -->

 $x, y \in \mathbb{R}^n$  has  $z_{\alpha\beta} = \phi(x_\alpha, y_\beta)$  for some  $\phi : \mathbb{R}^2 \rightarrow \mathbb{R}$ . In its full generality, nonlinear outer products express the the gradient processing done by Adam and other optimizers.  $\text{NE} \otimes \text{OR} \top$  can be just thought of as “NETSOR  $\top$  + nonlinear outer products.”

We prove the Master Theorem for NE⊗OR⊤ (i.e., how to take the infinite width limit for any NE⊗OR⊤ program), for both the classical Gaussian case (where matrices are sampled from Gaussians) as well as the general non-Gaussian case, following the strategy of [12].

**Infinite Width Limits for Any Architecture** The Tensor Programs series is known for *architecturally universal* results — results that hold for all “natural deep learning architectures”, past and future. For example, [41] established the architectural universality of Neural Network-Gaussian Process (NNGP) Correspondence, [43, 46] established the same for the Neural Network-Tangent Kernel Correspondence, and [44] likewise for Free Independence Principle. Yet, [45]’s theoretical development of maximal update parametrization only focused on multi-layer perceptrons.<sup>3</sup>

Here we write down the  $\mu$ -limit (as well as the neural tangent limit) for any architecture and any adaptive optimizer. The key innovation here is the *definition* of what “any architecture” means, while the proofs follow essentially the MLP examples.

Notational Advances Prior works did not write down the µ-limits for all “natural” architectures mainly because the Tensor Programs notation was not efficient enough to deal with this arbitrary complexity. The mundane looking but vital innovation of this work is a new set of Tensor Programs notations that enables concise expression of all of the above: the bra-ket (aka Dirac) notation, borrowed from quantum physics. For readers familiar with prior Tensor Programs papers, in short:

$$\|x\rangle = Z^x, \quad \langle x|y\rangle = \mathbb{E} Z^x Z^y.$$

The expectation inner product becomes notably succinct in the new notation, which also enables much more efficient expressions of the nonlinear outer product that is at the center of adaptive optimization.

## Contributions

• We formalize a general notion of adaptive optimization in deep learning, called entrywise updates — the property that gradients are processed entrywise — satisfied by common optimizers like SGD and Adam [19].  
• We define the neural tangent and maximal update parametrizations for entrywise optimizers and derive their infinite-width limits. While we focus on MLPs in most of this paper for pedagogical purposes, we eventually write down the limits for any “reasonable” architecture.  
• More generally, like [45], we identify all “natural” infinite-width limits in this setting and dichotomize them into feature learning vs a nonlinear version of kernel regime. The maximal update limit remains the “optimal” feature learning limit for all entrywise optimizers.  
• All of the above results are made possible by a new version of Tensor Program, called NE⊗OR⊤, that can express the adaptive updates using the new instruction of nonlinear outer product. This forms the bulk of the technical advances made in this work.  
• Even so, the most vital contribution of this work is perhaps introducing the bra-ket notation to drastically simplify expressions and calculations common in Tensor Programs.

The infinite-width limits of adaptive optimizers take the headline for this paper and may be what piques readers’ interest in the near term. But the new Tensor Program and the new notation will likely have longer lasting impact, pushing forward our fundamental knowledge of large neural network behavior and lowering the translation tax between how this knowledge is stored on paper and in our heads.

<span id="page-5-0"></span>The Tensor Programs Series In a way, this work gathers and generalizes all previous results in the Tensor Programs series about infinite-width limits: Theorem 2.9.19 generalizes the architecturally universal Neural Network-Gaussian Process correspondence [41] and Neural Network-Tangent Kernel correspondence [43, 46]; the new Tensor Program, NE⊗OR⊤ (Definition 2.6.1), generalizes the 3with a brief discussion of defining µP for any architecture in the appendix, but nothing about its limit; [47] did a thorough empirical investigation of muP for a variety of architectures but nothing theoretical

<!-- page 7 -->

NETSOR $^+$  of [44]; its Master Theorem (Theorem 2.6.10) holds for both Gaussian and non-Gaussian matrices, generalizing [12]; the Dynamical Dichotomy for entrywise updates (Corollary 2.8.20) generalizes that for SGD [45]; our  $\mu$ -limit equations generalize those of [45] for SGD and, for the first time, we even write down the general  $\mu$ -limit equations for any architecture (Theorem 2.9.25).

<span id="page-6-0"></span>

## 1.1 Related Work

Infinite-Width Neural Networks Here we briefly overview past works on infinite-width neural networks, but we recommend the reader to refer to [45, Sec 2] for a more comprehensive review. A large body of literature exists on both the kernel (NTK) limit [3, 18, 21, 43, 46] and the mean field limit for 2-layer neural network [7, 31, 32, 34, 36]. Various papers describe the kernel and feature learning regimes more generally without taking an infinite-width limit. [8] describes the “lazy training” regime in arbitrary differentiable programs, and is controlled by a single parameter α which scales the output. It is shown that when α is large, the weight need only move slightly to fit the training data, and network essentially performs kernel learning. Many papers [2, 16, 30] view the kernel and feature learning regimes as learning in different timescales, explicitly incorporating the time dependence in the infinite-width limit, and others derive finite width corrections to the NTK for finite width networks [13, 22]. In this paper, as in [45], we consider training time to be constant, and take only the width to infinity.

**Tensor Programs** Tensor Programs, first introduced in [42] and expanded upon in [41, 43, 44], were developed as a theoretical framework to analyze the infinite-width limits of any architecture expressible in a simple formal language, in an attempt to unify the per-architecture analysis prevalent in the literature [1, 10, 15, 23]. [45] defined a natural space of neural network parametrizations (abc-parametrizations), and classified all resulting infinite-width limits into two possible catagories: 1) the kernel regime, in which the neural network function evolves as a linear model, and 2) the feature learning regime, in which the representations change and adapt to data over the course of training. The  $\mu$  parametrization was then identified as the “optimal” parametrization for arbitrary architectures, in which all layers learn features, and was later heuristically extended to adaptive optimizers [47].

Adaptive Optimizers Adaptive optimizers [11, 19, 52] and their variants were developed to accelerate learning by adapting the learning rate on a per parameter basis, and currently is a critical component of large scale pretraining of transformer models [17, 25, 51]. No previous work has developed their theory for infinite-width neural network, but a concurrent work has derived the infinite-width NTK for SignSGD in the batch-size 1 setting [28] (which is not equivalent to the general batch-size setting).

<span id="page-6-1"></span>

## 1.2 Notations

One of the the key innovations of this work is a set of much cleaner notations to express ideas in Tensor Programs. While this sizeable section may be off-putting to some readers, it’s better to explain the notation sooner than later. We recommend skimming until the end of the Outer Product subsection and then move on, coming back to read other parts when necessary.

**Multi-vectors and Multi-scalars** Throughout this paper, we expect  $n$  to be large. If  $x \in \mathbb{R}^n$ , then we say  $x$  is an  $n$ -vector, or just *vector*. If  $x \in \mathbb{R}^{n \times k}$  where  $k$  is fixed as  $n \rightarrow \infty$ , then we say  $x$  is a *multi-vector*, with the intuition that  $x$  can be thought of as a  $k$ -tuple of vectors. Likewise,  $c \in \mathbb{R}$  is a *scalar*, but we will call  $c \in \mathbb{R}^k$  (where  $k$  is fixed as  $n \rightarrow \infty$ ) a *multi-scalar* (not a vector), with the intuition that  $c$  can be thought of as a  $k$ -tuple of scalars. A more formal definition is given in [Section 4.2.3](#).

**Averaging over  $n$**  When  $x \in \mathbb{R}^n$ , we always use greek subscript  $\alpha, \beta, \dots \in [n]$  to index its entries. Then  $\langle x_\alpha \rangle_\alpha$  denotes its average entry. This notation will only be used to average over  $n$ -dimensions, but not over constant dimensions.

<!-- page 8 -->

<span id="page-7-0"></span>

## 1.2.1 The Tensor Program Ansatz: Representing Vectors via Random Variables

As we will see, as width becomes large, the entries of the (pre-)activation vectors and their gradients will become roughly iid (just like in the SGD case), both at initialization (which is easy to see) and training (which is harder to see). Hence any such vector’s behavior can be tracked via a random variable that reflects the distribution of its entries. While we call this the “Tensor Program Ansatz”, it is a completely rigorous calculus as seen below in Section 2.6 (as well as in previous papers in the Tensor Programs series for SGD).

## Ket Notation

Concretely, if  $x \in \mathbb{R}^n$  is one such vector, then we write  $\|x\} \in \mathbb{R}$  (called a *ket*) for such a random variable, such that  $x$ 's entries look like iid samples from  $\|x\}$ .<sup>4</sup> For any two such vectors  $x, y \in \mathbb{R}^n$ ,  $(x_\alpha, y_\alpha) \in \mathbb{R}^2$  for each  $\alpha$  will look like iid samples from the random vector  $(\|x\}, \|y\})$ , such that, for example,  $\lim_{n \rightarrow \infty} \frac{x^\top y}{n} = \mathbb{E} \|x\} \cdot \|y\}$ , which we write succinctly as just  $\langle x\|y\}$ . Here  $\langle x\|$  is called a *bra*, interpreted as a sort of “transpose” to  $\|x\}$ . In our convention,  $\|x\}$  is always a random variable independent of  $n$  and  $x$  always has  $\Theta(1)$  typical entry size.<sup>5</sup>

**Multi-Vector Kets** Furthermore, this notation cleanly handles the multi-vector case when  $\mathbf{x} = (x^1, \dots, x^k)$  is an  $n \times k$  matrix where  $k$  is fixed as  $n \rightarrow \infty$ :

$$\|\mathbf{x}\} = (\|x^1\rangle, \dots, \|x^k\rangle) \in \mathbb{R}^k, \quad \langle \mathbf{x} | \mathbf{y} \rangle \in \mathbb{R}^{k \times l},$$
if  $\mathbf{y}$  has shape  $n \times l$ . Here  $\|\mathbf{x}\}$ , a ket, should be thought of as a row vector (and its “transpose”  $\langle \mathbf{x} |$ , a bra, as a column vector), so that  $\|\mathbf{x}\} \mathbf{v} = \sum_i \|x^i\rangle v^i$  for any vector  $(v^1, \dots, v^k) \in \mathbb{R}^k$ . Generally, the intuition is that in the expression  $\|\mathbf{x}\}$ , the  $\|$  side represents the  $n$ -dimension (in the limit as  $n \rightarrow \infty$ ) while the  $\rangle$  side represents the  $k$ -dimension. Thus

<span id="page-7-4"></span>
$$\langle x \| y \rangle$$
 represents the limit of  $x^\top y/n$ .<sup>6</sup>

Because we will often need to multiply a ket with a diagonal matrix, we introduce a shorthand:

$$|\mathbf{x}\rangle_{\mathbf{\chi}} = |\mathbf{x}\rangle \text{Diag}(\mathbf{\chi}), \quad (1.1)$$
if  $\mathbf{x}$  is  $n \times k$  and  $\mathbf{\chi}$  is a  $k$ -dimensional vector.

<span id="page-7-5"></span>

## Outer Product

Likewise, if both  $\mathbf{x}$  and  $\mathbf{y}$  have shape  $n \times k$ , the expression

$$\|\mathbf{x}\rangle\langle\mathbf{y}\| \text{ represents the limit of } \mathbf{xy}^\top \in \mathbb{R}^{n \times n}.$$
More formally,  $\|\mathbf{x}\rangle\langle\mathbf{y}\|$  is defined as an operator that takes a ket  $\|z\rangle \in \mathbb{R}^j$  and return the ket

$$(\|\mathbf{x}\rangle\langle\mathbf{y}\|)\|z\rangle = \|\mathbf{x}\rangle(\langle\mathbf{y}\|z\rangle) \in \mathbb{R}^j$$
i.e., it returns the random vector  $\|\mathbf{x}\rangle \in \mathbb{R}^k$  multiplied by the deterministic matrix  $\langle\mathbf{y}\|z\rangle \in \mathbb{R}^{k \times j}$  on the right. This corresponds to the limit of  $\mathbf{xy}^\top z/n$ . Likewise,  $\|\mathbf{x}\rangle\langle\mathbf{y}\|$  acts on a bra  $\langle\mathbf{w}\| \in \mathbb{R}^j$  by

$$\langle\mathbf{w}\|(\|\mathbf{x}\rangle\langle\mathbf{y}\|) = (\langle\mathbf{w}\|\mathbf{x}\rangle)\langle\mathbf{y}\| \in \mathbb{R}^j.$$
which corresponds to the limit of  $\frac{1}{n} w^\top x y^\top$ . This definition of  $\|x\| \langle y \|$  makes the expressions

$$\|x\| \langle y \| z \rangle, \quad \langle w \| x \rangle \langle y \|, \quad \langle w \| x \rangle \langle y \| z \rangle$$
unambiguous (since any way of ordering the operations give the same answer).

<span id="page-7-1"></span>

<sup>4</sup>The reader may wonder why we write  $\|x\rangle$  instead of the more conventional  $|x\rangle$  in quantum mechanics. This is mainly because later (Definition 2.6.7) we want to write  $\|W\|$  for the “limit” of a matrix  $W$  so that  $\|W\||x\rangle = \|Wx\rangle$ , but if we used  $|$  instead of  $\|$ , then  $|W|$  looks too much like some norm of  $W$ .

<sup>5i.e.,  $\|x\|^2/n = \Theta(1)$  as  $n \rightarrow \infty$</sup> 

<span id="page-7-3"></span><span id="page-7-2"></span>

<sup>6</sup>Note that later, we will consider  $\mathbf{x}$  of shape  $n \times k_1 \times \cdots \times k_r$ , in which case  $\llbracket \mathbf{x} \rrbracket$  and  $\langle \mathbf{x} \|$  both have shape  $k_1 \times \cdots \times k_r$ , and  $\langle \mathbf{x} \| \mathbf{x} \rangle$  has shape  $k_1 \times \cdots \times k_r \times k_1 \times \cdots \times k_r$ .

<!-- page 9 -->

**Remark 1.2.1 (Potential Confusion).** One should *not* interpret  $\|x\rangle\langle y\|$  as the scalar random variable  $\|x\rangle\cdot\|y\rangle = \sum_{i=1}^k \|x^i\rangle\langle y^i\rangle$ , which would act on a ket  $\|z\rangle$  to produce  $(\langle x\| \cdot \langle y\|) \|z\rangle = \mathbb{E}(\|x\rangle\cdot\|y\rangle) \|z\rangle$ , which is deterministic. On the other hand,  $\|x\rangle\langle y\| \|z\rangle$  is always a linear combination of  $\|x\rangle$ , a nondeterministic random variable in general. In particular, any correlation between  $\|x\rangle$  and  $\|y\rangle$  does not directly play a role in their outer product  $\|x\rangle\langle y\|$ : we always have  $\|x\rangle\langle y\| \|z\rangle = \|x\rangle\langle y\|^{\square} \|z\rangle^{\square}$ , where  $(\|y\|^{\square}, \|z\rangle^{\square})$  is an iid copy of  $(\|y\rangle, \|z\rangle)$  independent from  $\|x\rangle$ . (See [Section 1.2.2](#) below for more comment on this notation).

**Outer Product with Diagonal Inserted** Finally, if  $\chi \in \mathbb{R}^k$  is deterministic, then (consistent with Eq. (1.1)) we define  $\|x\rangle_{\chi}\langle y\|$  as the operator that acts on kets  $\|z\rangle \in \mathbb{R}^j$  by

$$(\|x\rangle_{\chi}\langle y\|) \|z\rangle = \|x\rangle_{\chi}\langle y\| \|z\rangle = \|x\rangle \text{Diag}(\chi)(\langle y\| \|z\rangle) \in \mathbb{R}^j.$$

Morally,  $\|x\rangle_{\chi}\langle y\|$  is just a shorter way of writing  $\|x\rangle \text{Diag}(\chi)\langle y\|$  and represents the limit of  $x\text{Diag}(\chi)y^{\top}$ . In particular,  $\|x\rangle_1\langle y\| = \|x\rangle\langle y\|$ .

### Nonlinear Outer Product

If  $xy^{\top} \in \mathbb{R}^{n \times n}$  is the (linear) outer product of two vectors  $x \in \mathbb{R}^n$  and  $y \in \mathbb{R}^n$ , then  $\phi(xy^{\top})$ , the entrywise application of nonlinear  $\phi : \mathbb{R} \rightarrow \mathbb{R}$  to  $xy^{\top}$ , is a kind of *nonlinear outer product*.<sup>7</sup> Passing to the ket notation, in general we define  $\phi(\|x\rangle_{\chi}\langle y\|)$  as the operator that acts on kets as

$$\phi(\|x\rangle_{\chi}\langle y\|) \|z\rangle \stackrel{\text{def}}{=} \mathbb{E}_{\square} \phi\left( \sum_{i=1}^k \chi^i \|x^i\rangle\langle y^i\|^{\square} \right) \|z\rangle^{\square}$$

where  $(\|y^1\|^{\square}, \dots, \|y^k\|^{\square}, \|z\rangle^{\square})$  is an iid copy of  $(\|y^1\rangle, \dots, \|y^k\rangle, \|z\rangle)$  independent from  $\|x\rangle$  and the expectation is taken only over the former. This is just like, in the finite  $n$  case,

$$\phi(x\text{Diag}(\chi)y^{\top}) z/n = \phi\left( \sum_{i=1}^k \chi^i x^i y^{i\top} \right) z/n.$$

Moreover, if  $\|w\rangle \in \mathbb{R}^j, \|z\rangle \in \mathbb{R}^k$ , then

$$\begin{aligned} \langle w\| \phi(\|x\rangle_{\chi}\langle y\|) \|z\rangle &= \langle w\| \phi(\|x\rangle_{\chi}\langle y\|^{\square}) \|z\rangle^{\square} \in \mathbb{R}^{j \times k} \\ &= \mathbb{E} \phi\left( \sum_{i=1}^k \chi^i \|x^i\rangle\langle y^i\|^{\square} \right) (\|w\rangle \otimes \|z\rangle^{\square}) \end{aligned}$$

where  $\otimes$  denotes outer product of vectors and expectation is taken over everything.

More generally, if  $\phi : \mathbb{R}^t \rightarrow \mathbb{R}$ , then  $\phi(\|x_1\rangle_{\chi_1}\langle y_1\|, \dots, \|x_t\rangle_{\chi_t}\langle y_t\|)$  is an operator taking kets to kets, defined by

$$\phi(\|x_1\rangle_{\chi_1}\langle y_1\|, \dots, \|x_t\rangle_{\chi_t}\langle y_t\|) \|z\rangle \stackrel{\text{def}}{=} \mathbb{E}_{\square} \phi\left( \sum_{i=1}^k \chi_1^i \|x_1^i\rangle\langle y_1^i\|^{\square}, \dots, \sum_{i=1}^k \chi_t^i \|x_t^i\rangle\langle y_t^i\|^{\square} \right) \|z\rangle^{\square}$$

**Remark 1.2.2 (Potential Confusion).** Note  $\phi(\|x\rangle\langle y\|)$  is not the image of the operator  $\|x\rangle\langle y\|$  under  $\phi$  in the continuous function calculus of operators, but rather a “coordinatewise application” of  $\phi$ . For example, if  $\phi(t) = t^2$ , then  $\phi(\|x\rangle\langle y\|)$  *is not*  $\|x\rangle\langle y\| \|x\rangle\langle y\|$ , the latter being what typically “squaring an operator” means, but rather  $\|x\rangle^2\langle y\|^2 = \|x \odot x\rangle\langle y \odot y\|$ .

<span id="page-8-0"></span>

<sup>7</sup>The general definition of *nonlinear outer product* is given in [Definition 4.2.12](#), but for the most part here we will only be concerned with this particular type of nonlinear outer product and its generalization below.

<!-- page 10 -->

## Bar Notation

In later applications, when  $\phi$  is an update function (such as  $Q_t$  in Eq. (2.1)), this will be clear from context.<sup>8</sup> Then we use the much lighter “bar” notation

<span id="page-9-5"></span>
$$\begin{aligned}\overline{\langle x \rangle v} &= \phi(\|x\rangle v) \\ \overline{\langle x \rangle \chi \langle y \|} &= \phi(\|x\rangle \chi \langle y \|) \\ \overline{\langle x \rangle \chi \langle y \| z} &= \phi(\|x\rangle \chi \langle y \|) \|z\rangle \\ \langle w \overline{\|x\rangle \chi \langle y \|} z \rangle &= \langle w \| \phi(\|x\rangle \chi \langle y \|) \|z\rangle.\end{aligned}\tag{1.2}$$

## Random Vector Calculation

In contrast to the cases above, when an expression involves only kets (or bras), then the usual calculus of kets as random variables or vectors apply, e.g.,  $\|x\rangle \odot \|y\rangle$  is just the random vector formed from entrywise product of  $\|x\rangle$  and  $\|y\rangle$ .<sup>9</sup>

## Comparison with Previous $Z^\bullet$ Notation

For readers familiar with the *Tensor Programs* papers, this new “bra-ket” notation (aka Dirac notation) relates to the old  $Z^\bullet$  notation by

$$\|x\rangle = Z^x, \quad \langle x \| y \rangle = \mathbb{E} Z^x Z^y.$$

The new notation’s succinctness of expectation inner product should already be apparent. Furthermore, the old notation is not very compatible with multi-vectors whereas  $\|x\rangle$  makes it clear that  $\rangle$  represents the constant dimension side. Consequently, (nonlinear) outer product is awkward to express in it, especially when its contraction with random variables requires an explicit expectation symbol  $\mathbb{E}$ .

<span id="page-9-0"></span>

### 1.2.2 IID Copies

As already seen above, if  $\mathbf{X}$  is any random object, then  $\mathbf{X}^{\square 1}, \mathbf{X}^{\square 2}, \dots$  denote iid copies of  $\mathbf{X}$ :  $\mathbf{X}^{\square 2} \stackrel{d}{=} \mathbf{X}$  for all  $i$  and  $\mathbf{X}, \mathbf{X}^{\square 1}, \mathbf{X}^{\square 2}, \dots$  are mutually independent. If  $\mathbf{Y}$  is another random object, then  $\mathbf{Y}^{\square 1}, \mathbf{Y}^{\square 2}, \dots$  are iid copies of  $\mathbf{Y}$  that furthermore satisfy  $(\mathbf{X}^{\square 2}, \mathbf{Y}^{\square 2}) \stackrel{d}{=} (\mathbf{X}, \mathbf{Y})$  for each  $i$ .  $\mathbb{E}_{\square 2}$  means taking the expectation over the iid copies with superscript  $\square 2$ .

<span id="page-9-1"></span>

### 1.2.3 Big-O Notation

*Remark 1.2.3* (Potential Confusion). Following previous papers of the Tensor Programs series, we adopt the following semantics of big-O notation, which concerns the “typical size” of entries of a tensor rather than the norm of the tensor (as is the more common usage of big-O notation). Therefore, the reader *must* internalize this notation sooner rather than later to avoid confusion.

**Definition 1.2.4** (Big-O Notation). Given a sequence  $\mathbf{x} = \{\mathbf{x}(n)\}_{n=1}^{\infty}$  of random tensors, where  $\mathbf{x}(n)$  can have different shapes for different  $n$ , we write  $\mathbf{x} = \Theta(n^{-a})$  and say  $\mathbf{x}$  *has coordinates (or entries) of size  $\Theta(n^{-a})$*  if there exist constants  $A, B > 0$  such that almost surely,<sup>10</sup> for sufficiently large  $n$ ,

$$A \leq \frac{1}{\#\mathbf{x}(n)} \sum_{\alpha} \mathbf{x}(n)_{\alpha}^2 \leq B\tag{1.3}$$

where  $\#\mathbf{x}(n)$  is the number of entries in  $\mathbf{x}(n)$ . We make similar definitions for  $O(n^{-a})$  and  $\Omega(n^{-a})$ .

Note the constants  $A, B$  can depend on everything except  $n$ ; in concrete contexts below, such constants can, for example, depend on neural network architecture, training time, optimizer, etc, but just not width.

<span id="page-9-3"></span><span id="page-9-2"></span>

<sup>8</sup> For example, the bar notation in  $\overline{\|d\mathbf{h}_t^l\} \chi_t \langle \mathbf{x}_t^{l-1} \|}$  abbreviates  $Q_t^l$  where  $l, t$  are the same as in  $d\mathbf{h}_t^l$  inside.

<sup>9</sup> From readers with quantum mechanics background, beware that  $\|x\rangle \|y\rangle$  in our context is the *product of random variables*  $\|x\rangle$  and  $\|y\rangle$ , which is *not equal* to their “tensor product” (which would be written  $\|x\rangle \|y\rangle^{\square 1}$ ).

<span id="page-9-4"></span>

<sup>10</sup> Here “almost surely” is with respect to the probability of the entire sequence  $\mathbf{x}$ .

<!-- page 11 -->

Most often,  $\mathbf{x}$  will have “approximately iid” coordinates, so the notation  $\mathbf{x} = \Theta(n^{-a})$  can be interpreted intuitively to say  $\mathbf{x}$  has coordinates of “empirical standard deviation”  $\Theta(n^{-a})$ , which justifies the name.

We also define  $\tilde{O}$  in a slightly nonstandard manner that is more suitable for our usage.

<span id="page-10-0"></span>**Definition 1.2.5.** For a random sequence  $\mathbf{c} = \{c(n)\}_{n \geq 1}$  of fixed-sized vectors, we write  $\mathbf{c} = \tilde{O}(n^k)$  if  $n^{-k-\varepsilon} \mathbf{c} \xrightarrow{\text{a.s.}} 0$  for every  $\varepsilon > 0$ .

Morally,  $\tilde{O}(1)$  objects are those that are typically poly-logarithmic in norm, thus coinciding with the more conventional definition of  $\tilde{O}(1)$  in computational complexity theory. However, technically our notion is a bit more general since they allow any growth slower than any polynomial.

<!-- page 12 -->

<span id="page-11-0"></span>

## Chapter 2

## Exposition of Main Results

Here we explain our main results while later chapters will prove them. We begin by isolating a concept that captures most of adaptive optimizers, namely *entrywise optimizers* (Section 2.1), which forms the focus of this work. By considering how to scale the learning rate, initialization, and multipliers (a so-called *abcd-parametrization*), we catalogue all natural ways of taking infinite-width limits (Section 2.2). We study the archetypical examples, the (canonical generalizations of) neural tangent (NT) (Section 2.4) and the maximal update ( $\mu$ ) (Sections 2.5 and 2.7) parametrizations, and describe their infinite-width limits. More generally, we classify all possible limits of abcd-parametrizations (Section 2.8): while most parametrizations are degenerate in one way or another, the rest can be divided into the *feature learning* and the *operator* regimes, the latter being the nonlinear counterpart of kernel regime. The  $\mu$  and NT limits are respectively the “maximal” elements of each regime in that all parameters contribute to the function evolution. Nevertheless, like in the SGD case, all operator regime limits, including the NT limit, do not learn features and trivialize transfer learning. While all of the above stars the MLP as the instructional architecture, finally we write down the NT and  $\mu$  limits for any architecture (Section 2.9).

Underlying these results is the new Tensor Program language, NE⊗OR⊤, that expresses the so-called nonlinear outer products (Section 2.6). We formulate the algorithm, aka the Master Theorem, to compute the infinite-width limit of any NE⊗OR⊤ program. New techniques, such as new notions of equivalence of random vectors, are needed to prove the Master Theorem; we overview the proof in Section 2.11 before giving it in full in Chapter 4.

<span id="page-11-1"></span>

## 2.1 Optimizers

What does one mean by adaptive optimization? Both SGD and Adam, prototypical optimizers in deep learning, have entrywise updates, where parameter updates take the form of a function of the current and/or past gradients. This turns out to be a concept that captures most of adaptive optimizers.

**Entrywise Updates** Generally, if  $g_0, g_1, \dots, g_t \in \mathbb{R}$  denote the gradients of some scalar parameter  $w \in \mathbb{R}$  at steps 0, 1, ...,  $t$ , a general notion of an update at step  $t$  takes the form

$$w_t - w_{t-1} = -\eta Q_t(g_0, \dots, g_t) \quad (2.1)$$
for some function  $Q_t : \mathbb{R}^{t+1} \rightarrow \mathbb{R}$  which we call the *update function*, where  $\eta$  is the learning rate. We call Eq. (2.1) an *entrywise update* and the corresponding optimizer an *entrywise optimizer*. For example, for SGD,  $Q_t$  just returns  $g_t$ . For SGD with momentum  $\beta$ ,  $Q_t(g_0, \dots, g_t) = \beta^t g_0 + \dots + \beta^0 g_t$ . These are examples of *linear* entrywise updates, where  $Q_t$  is linear. On the other hand, “adaptive updates” are generally nonlinear, where  $Q_t$  typically takes the form<sup>1</sup>

<span id="page-11-4"></span><span id="page-11-2"></span>

$$Q_t(g_0, \dots, g_t) = \frac{m}{\sqrt{v + \epsilon^2}} \quad (2.2)$$

<span id="page-11-3"></span>

<sup>1</sup>Sometimes, the denominator is  $\sqrt{v} + \epsilon$  instead. For practical purposes, there is no difference between these two versions. However, Eq. (2.2) is differentiable at  $v = 0$ , satisfying our smoothness assumption Assumption 2.3.2 while the alternative is not.

<!-- page 13 -->

where  $m$  and  $v$  are both functions of the past gradients  $g_0, \dots, g_t$  and  $\epsilon > 0$  is there for numerical stability. For example, in Adam [19],  $m$  and  $v$  are respectively the exponential moving averages of them and their squares, resulting in the following unwieldy expression:

$$Q_t(g_0, \dots, g_t) = \frac{\frac{1-\beta_1^{t+1}} \sum_{s=0}^{(1-\beta_1) \beta_1} g_s}{\sqrt{\frac{1}{1-\beta_2^{t+1}} \sum_{s=0}^t (1-\beta_2) \beta_2^{t-s} g_s^2 + \epsilon^2}}, \quad (\text{Adam})$$
where  $\beta_1, \beta_2$  are Adam's momentum hyperameters. We can also consider a simpler “memoryless” version of this, namely SignSGD [4]:

<span id="page-12-3"></span>
$$Q_t(g_0, \dots, g_t) = Q_t(g_t) = \frac{g_t}{\sqrt{a_t^2 + \epsilon^2}}.$$

(SignSGD)

In the context of an  $L$ -hidden-layer MLP, we can more generally consider a collection  $\mathbf{Q} = \{Q_t^l\}$ .

<span id="page-12-4"></span>**Definition 2.1.1.** We say  $Q_t^l : \mathbb{R}^{t+1} \rightarrow \mathbb{R}$  is *memoryless* if  $Q_t^l(g_0, \dots, g_t)$  only depends on  $g_t$  for any  $(g_0, \dots, g_t) \in \mathbb{R}^{t+1}$ . We say  $\mathbf{Q}$  is *memoryless* if all  $Q_t^l$  are memoryless.

**Definition 2.1.2.** We say a memoryless  $\mathbf{Q}$  is *stationary* if  $Q_t^l$  does not depend on  $l$  or  $t$ . In this case, we just write  $Q : \mathbb{R} \rightarrow \mathbb{R}$  instead of  $\mathbf{Q}$ .

We will also write memoryful and nonstationary for the opposite of memoryless and stationary. In this sense, SGD and SignSGD are both memoryless and stationary but Adam is neither. We will always present the memoryless stationary versions of our theorems first, as they carry across the main ideas. The full version (i.e., memoryful nonstationary) will always be a straightforward modification, though often requiring more notations.

Optimizer Coverage Many other optimizers are covered by this entrywise update framework Eq. (2.1), including RMSProp, Adagrad, Adadelta, NAdam, Adamax, etc [9, 19, 27, 35, 52]. However, some other ingredients of “adaptive” optimization, such as gradient clipping, weight decay, or momentum factoring as in Adafactor [35], are not directly covered. Nevertheless, using our new extension of Tensor Programs discussed in Section 2.6, it is straightforward to derive and classify the infinite-width limits including such ingredients, and we do so in Section 2.10. Such theorems will be by-and-large the same as what we have here (e.g., Dynamical Dichotomy Corollary 2.8.20 still holds), but the definitions of neural tangent and maximal update parametrizations (Definition 2.4.1,2.5.1) can change, as well as, e.g., the equations characterizing feature learning. See [47, Sec B.3] for further intuitive discussions.

Insufficient Expressivity of Previous Tensor Programs If Qt in Eq. (2.1) is nonlinear, then NETSOR⊤+, the most advanced version of Tensor Programs before this work, is unable to express Eq. (2.1) for hidden weights of a network (weight matrices where both dimensions tend to infinity). In this work, we extend NETSOR⊤ to NE⊗OR⊤ that can express it and develop its Master Theorem.

<span id="page-12-0"></span>

## 2.2 abcd-Parametrizations

In this work, we consider how such optimization should be parametrized wrt the width of a neural network, generalizing the the abc-parametrization of [45].

For concreteness, consider an  $L$ -hidden-layer biasless perceptron: For weight matrices  $W^1 \in \mathbb{R}^{n \times d}$  and  $W^2, \dots, W^L \in \mathbb{R}^{n \times n}$ , and nonlinearity  $\phi: \mathbb{R} \rightarrow \mathbb{R}$ , such a neural network on input  $\xi \in \mathbb{R}^d$  is given by

<span id="page-12-1"></span>
$$h^l(\xi) = W^l x^{l-1}(\xi) \in \mathbb{R}^n, \quad x^l(\xi) = \phi(h^l(\xi)) \in \mathbb{R}^n, \quad \text{for } l = 1, \dots, L, \quad (2.3)$$

where  $x^0(\xi) = \xi$  and the network output is  $f(\xi) = W^{L+1\top} x^L(\xi)$  for  $W^{L+1} \in \mathbb{R}^{n \times 1}$ .

<span id="page-12-2"></span>

**Definition 2.2.1.** Fix a set of update functions  $Q = \{Q_t^l : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_{t \geq 0, l \in [L+1]}$ . An *abcd parametrization* of the MLP in Eq. (2.3) is specified by a set of numbers  $\{a_l, \bar{b}_l, c_l, d_l\}_l$  such that

- (a) We parametrize each weight as  $W^l = n^{-a_l} w^l$  for actual trainable parameter  $w^l$

<!-- page 14 -->

- (b) We initialize each  $w_{\alpha\beta}^l \sim \mathcal{N}(0, n^{-2b_l})$
- (c) The learning rate is  $\eta n^{-c_l}$  for some width-independent  $\eta$
- (d) The gradients of  $w^l$  are multiplied by  $n^{d_l}$  before being processed by  $Q_t^l$ : i.e., the update at time  $t$  is
  $$w^l \leftarrow w^l - \eta n^{-c_l} Q_t^l(n^{d_l} g_0, \dots, n^{d_l} g_t) \quad (2.4)$$
  where  $g_s, s = 0, \dots, t$ , are the gradients of  $w^l$  at time  $s$  and  $Q_t^l$  is applied entrywise.

A simple example is the “standard parametrization” that is the default for, e.g., PyTorch, where nothing scales with width other than the initialization.

<span id="page-13-1"></span>Example 2.2.2. The standard abcd-parametrization (SP) is defined by

<span id="page-13-4"></span>

| l  | [2, L] | 1 | L + 1 |
|----|--------|---|-------|
| al | 0      | 0 | 0     |
| bl | 1/2    | 0 | 1/2   |
| cl | 0      | 0 | 0     |
| dl | 0      | 0 | 0     |

In Definition 2.2.1, beyond the obvious addition of scaling exponent dl , compared to abcparametrization of [45], we also now have layer dependent cl . This is without loss of generality, because of the redundancy in al , bl , cl , as shown in [45, Eq 5]. This takes the more general form as follows for abcd-parametrization:

**Proposition 2.2.3** (abcd Redundancy). *For every  $l \in [L + 1]$ ,*

<span id="page-13-3"></span><span id="page-13-2"></span>for all  $\theta \in \mathbb{R}$ , at any finite width  $n$ ,  $f_t(\xi)$  stays fixed for all  $t$  and  $\xi$  if we set

$$a_l \leftarrow a_l + \theta, \quad b_l \leftarrow b_l - \theta, \quad c_l \leftarrow c_l - \theta, \quad d_l \leftarrow d_l + \theta. \quad (2.5)$$

*Remark 2.2.4* (Reduction to abc-Parametrization for SGD). In the case of SGD (i.e., when  $Q_t^l(g_0, \dots, g_t) = g_t$ ), an abcd-parametrization reduces to an abc-parametrization with the mapping

$$(a_l, b_l, c_l) \leftarrow (a_l, b_l, c_l - d_l). \quad (2.6)$$

Remark 2.2.5 (Omitted Constants). As in [45], our concern here is the correct way to scale with width. In practice, there should be tunable hyperparameters in front of the powers of n in Definition 2.2.1, as investigated in [47].

**Remark 2.2.6** (Alternative Definition of  $d_l$  for Adam). In the idealized case of Adam and similar adaptive optimizers where the  $\epsilon$  in [Eq. \(2.2\)](#) is 0,  $Q_t^l$  is degree-0 homogeneous and  $d_l$  itself is redundant. When  $\epsilon > 0$ , this is no longer true. But the *almost homogeneity* yields an alternative but equivalent way to define  $d_l$ : instead of  $g_s$  being multiplied by  $n^{d_l}$ , we let  $\epsilon$  be multiplied by  $n^{-d_l}$ .

*Remark 2.2.7* (For Adam, SP with Tuned LR Learns Features). If one sets the global learning rate for SP (Example 2.2.2) to its largest stable value, then for SGD, SP is in the kernel regime [45]. But for SignSGD and Adam, assuming perfect scale invariance, SP's largest stable learning rate is  $\Theta(1/n)$ , so that with this setting (i.e., setting  $c_l = 1$  for every  $l$ ), SP is actually in the feature learning regime. The reader is not expected to understand the underlying reasoning at this point, but the claim above can be derived by calculating  $r = 0$  from Definition 2.8.5 and invoking Theorem 2.8.12 and Theorem 2.8.19. This difference in default scaling may be a contributing factor to the success of Adam compared to SGD.

<span id="page-13-0"></span>

## 2.3 Setup

Here we set up the notation and conventions regarding the data, (pre)activations, and training of the network as well as the main technical assumptions for our rigorous results.

**Data and (Pre)Activations** Consider a set of  $\mathcal{M}$  inputs  $\boldsymbol{\xi} \subseteq \mathbb{R}^d$  considered as a  $d \times \mathcal{M}$  matrix whose columns  $\boldsymbol{\xi}^a, a = 1, \dots, \mathcal{M}$  represent individual inputs. Then we write  $\boldsymbol{f}_t \in \mathbb{R}^{\mathcal{M}}$  for the function outputs on these inputs, and write  $\boldsymbol{h}_t^l$  and  $\boldsymbol{x}_t^l$  (with shape  $n \times \mathcal{M}$ ) for the pre- and post-activations of all of such inputs in layer  $l$  at time  $t$ . Similarly, let  $d\boldsymbol{h}_t^l$  and  $d\boldsymbol{x}_t^l$  (with shape  $n \times \mathcal{M}$ ).

<!-- page 15 -->

represent the scaled gradients  $n^{a_L + b_L} \nabla_{h_t^l} f_t$  and  $n^{a_L + b_L} \nabla_{x_t^l} f_t$  at time  $t$  (this scaling ensures that  $dh_t^l$  and  $dx_t^l$  have typical size  $\Theta(1)$  entrywise at initialization  $t = 0$ ).<sup>2</sup>

Error Signal and Training Routine While [45] considered only the batch-size-1 case to simplify notation, here, because of our notational advance, we can afford to consider the following more general setting.

<span id="page-14-6"></span>**Setup 2.3.1.** *We consider the function evolution under an abcd-parametrization and a sequence of error signal functions  $\varepsilon_t : \mathbb{R}^M \rightarrow \mathbb{R}^M \ (t \geq 0)$ , that returns the output error signal given the function values. A training routine is the package of 1) the learning rate  $\eta$ , 2) collection  $\mathbf{Q}$  of update functions (as in [Definition 2.2.1](#)) and 3) a sequence of  $\varepsilon_t$  as above.*

The  $\varepsilon_t$  error signals simultaneously encapsulate both full batch as well as mini-batch training. For example, we can set  $\varepsilon_t(\mathbf{f}) = \mathcal{L}'(\mathbf{f}, \mathbf{y}) \odot \text{batchmask}_t$  for some loss function  $\mathcal{L}$  and a target vector  $\mathbf{y} \in \mathbb{R}^{\mathcal{M}}$ , where  $\text{batchmask}_t$  is the vector that is 1 on elements in the batch at time  $t$  and 0 otherwise. Furthermore, we can implement train-test split via  $\varepsilon_t$ : For example,  $\boldsymbol{\xi}$  can be split into two parts,  $\boldsymbol{\xi} = (\boldsymbol{\xi}^{\text{train}}, \boldsymbol{\xi}^{\text{test}})$  such that  $\varepsilon_t$  is always 0 on the  $\boldsymbol{\xi}^{\text{test}}$ . Then the evolution of  $\mathbf{f}_t$  can track the evolution of function values on the test set due to changes from the training set.

The  $\epsilon_t$  framework more generally covers settings like reinforcement and online learning where the error signal is not obtained from just a simple loss function.

<span id="page-14-1"></span>Technical Assumptions For all rigorous results in this work, we will consider the following smoothness assumption. This is sufficient for deriving the NTK and µP limits but more assumptions, stated later, are required for Dynamical Dichotomy, i.e., the classification of abcd-parametrizations. Assumption 2.3.2 (Smoothness). Assume ϕ ′ , εt, and Ql t for all l, t are pseudo-Lipschitz.3 This is a very weak assumption satisfied by typical loss functions (e.g., MSE or cross entropy), update functions (e.g., SGD or Adam4 ), and nonlinearities (e.g., tanh or gelu). The notable exception here is that relu itself is not covered because its derivative has a discontinuity. But this is a common technicality not treated in the theoretical literature. Nevertheless, we expect all theorems in this work should apply to relu as well and can be proven rigorously in the future.

With this setup in mind, we next describe the two prototypical infinite-width limits, the neural tangent and maximal update limits, for nonlinear entrywise updates before completely classifying the space of abcd-parametrization.

<span id="page-14-0"></span>

## 2.4 Neural Tangent

The “classical” neural tangent (abc-)parametrization (NTP) can be generalized easily to an abcdparametrization using the intuition that the input to any nonlinear update function should be Θ(1) (we won’t go through this calculation here but c.f. Definition 2.8.8 and Lemma 2.8.11). After defining this generalization next, we adapt the well-known continuous-time heuristic for deriving the NTK limit to the nonlinear updates case (Eq. (2.7)), before writing down a succinct expression of the infinite-width limit made possible by our new bra-ket notation (Eqs. (2.8) and (2.9)).

<span id="page-14-2"></span>

Definition 2.4.1. The neural tangent abcd-parametrization (NTP) is defined (modulo Eq. (2.5)) by

| l  | [2, L] | 1   | L + 1 |
|----|--------|-----|-------|
| al | 1/2    | 0   | 1/2   |
| bl | 0      | 0   | 0     |
| cl | 1      | 1/2 | 1/2   |
| dl | 1      | 1/2 | 1/2   |

<span id="page-14-3"></span>

<sup>2</sup>Notation-wise, we do not bold the  $d$  in  $d\mathbf{h}_t^l$  unless the output dimension  $e$  is larger than 1, in which case

<span id="page-14-5"></span><sup>4</sup>specifically, Adam in the form Eq. (2.2) with 
$$\epsilon > 0$$

 $dh_t^l$  represents  $n^{a_L+b_L} J_{h_+^l} f_t \in \mathbb{R}^{n \times e \times \mathcal{M}}$ . See [Definition 2.9.14](#).

<span id="page-14-4"></span>

<sup>3</sup>Recall a function  $f : \mathbb{R}^k \rightarrow \mathbb{R}$  is called *pseudo-Lipschitz* if  $|f(x) - f(y)| \leq C\|x - y\|(1 + \sum_{i=1}^k |x_i|^d + |y_i|^d)$  for some  $C, d > 0$ . This is morally the same as saying  $f$  has a polynomially bounded derivative.

<!-- page 16 -->

Recovering “Classical” NTP Reducing to abc-parametrization in the SGD case via Eq. (2.6) (i.e., subtracting the last 2 rows), we recover exactly the classical NTP [45, Table 1].

<span id="page-15-0"></span>

## 2.4.1 Continuous Time Intuition

If we consider  $\mathbf{f}_t \in \mathbb{R}^{\mathcal{M}}$  as a function of parameters  $\Theta_t$  over continuous time  $t$ , then, for SGD, we have the typical equation

$$f'_t = -\eta \left\langle \frac{\partial f_t}{\partial \Theta_t}, \frac{\partial \mathcal{L}_t}{\partial \Theta_t} \right\rangle = -\eta \left\langle \frac{\partial f_t}{\partial \Theta_t}, \frac{\partial \mathcal{L}_t}{\partial f_t} \frac{\partial f_t}{\partial \Theta_t} \right\rangle$$

where  $\mathcal{L}_t = \mathcal{L}(\mathbf{f}_t)$  and  $\mathcal{L}$  is the loss function. For a general (memoryless stationary) update function  $Q$ , this just becomes<sup>5</sup>

<span id="page-15-2"></span>
$$\mathbf{f}'_t = -\eta \left\langle \frac{\partial \mathbf{f}_t}{\partial \Theta_t}, Q \left( \frac{\partial \mathcal{L}_t}{\partial \mathbf{f}_t} \frac{\partial \mathbf{f}_t}{\partial \Theta_t} \right) \right\rangle, \quad (2.7)$$

with  $Q$  applied entrywise. In both cases, when width is large in NTP (Definition 2.4.1), the weights essentially move so little that  $\frac{\partial \mathbf{f}_t}{\partial \Theta_t}$  is invariant to  $t$  (in so far as this contraction in Eq. (2.7) is concerned). What changes from  $Q = \text{id}$  (SGD case) to the general case is that  $\mathbf{f}'_t$  is no longer linear in the error signal  $\varepsilon_t(\mathbf{f}_t) = \frac{\partial \mathcal{L}_t}{\partial \mathbf{f}_t}$ ; instead, it is the result of a *nonlinear* operator  $\mathcal{K}_Q$  mapping the error signal to the function update:

$$\mathbf{f}'_t = -\eta \mathcal{K}_Q \left( \frac{\partial \mathcal{L}_t}{\partial \mathbf{f}_t} \right) = -\eta \mathcal{K}_Q(\varepsilon_t(\mathbf{f}_t)).$$

When  $Q = \text{id}$ ,  $\mathcal{K}_Q$  reduces to the linear operator represented by the NTK. But note that  $\mathbf{f}'_t$  is still linear in the learning rate  $\eta$  for general  $Q$ .

Now we turn to make this intuition rigorous.

<span id="page-15-1"></span>

## 2.4.2 Infinite-Width Limit

We can associate random vectors  $\|\mathbf{x}_t^l\|, \|\mathbf{h}_t^l\|$  to  $\mathbf{x}_t^l$  and  $\mathbf{h}_t^l$  as discussed in [Section 1.2.1](#) (and similar to the SGD case studied in [45]). But as in the case with SGD, these random vectors will turn out to be independent of  $t$  (because of the lack of feature learning). Therefore, we will drop the subscript  $t$  in the notation below. The construction of  $\|\mathbf{x}_t^l\|, \|\mathbf{h}_t^l\|$  follow from the general rules of the NE $\otimes$ OR program we develop below,<sup>6</sup> but here they can be stated simply as follows:

**Definition 2.4.2.** For each  $l = 1, \dots, L$ , the  $\text{ket} \langle \|h^l\rangle \in \mathbb{R}^M$  is constructed as a mean-zero Gaussian vector with covariance matrix  $\langle x^{l-1} \| x^{l-1} \rangle$  when  $l > 1$  or  $\xi^\top \xi$  when  $l = 1$ . Simultaneously,  $x^l \stackrel{\text{def}}{=} \phi(\|h^l\rangle) \in \mathbb{R}^M$  for  $l = 1, \dots, L$ .<sup>7</sup>

Likewise, we can associate random vectors |dx l ⟩, |dh l ⟩ to gradients dx l , dh l (again, suppressing subscript t because it will turn out the kets are independent of t).

**Definition 2.4.3.** For each  $l = L, \dots, 1$ , the ket  $\|dx^l\| \in \mathbb{R}^M$  is independent from  $\{\|x^l\|, \|h^l\|\}_{l=1}^L$  and is a mean-zero Gaussian vector with covariance matrix  $\langle dh^{l+1} \|dh^{l+1} \rangle$  when  $l < L$  or the all-1s matrix when  $l = L$ . Simultaneously,  $\|dh^l\| \stackrel{\text{def}}{=} \phi'(\|h^l\|) \odot \|dx^l\| \in \mathbb{R}^M$  for all  $l$ .

Memoryless Stationary Case Finally, having constructed these kets, we can define the generalization of NTK we need. To make the formula short, we employ the following convention:

we write  $\|x^0\} \stackrel{\text{def}}{=} \boldsymbol{\xi} \in \mathbb{R}^{d \times \mathcal{M}}$  and  $\|dh^{L+1}\} \stackrel{\text{def}}{=} \mathbf{1} \in \mathbb{R}^{1 \times \mathcal{M}}$  is the row vector of 1s. Then we set  $\langle x^0 \| = \|x^0\}^\top$  and  $\langle x^0 \| x^0 \} = \boldsymbol{\xi}^\top \boldsymbol{\xi} \in \mathbb{R}^{M \times \mathcal{M}}$ .<sup>8</sup> likewise for  $\langle dh^{L+1} \| dh^{L+1} \}$ . At this point, the reader may find it helpful to review [Section 1.2.1](#), especially on *Bar Notation*.

<span id="page-15-7"></span><span id="page-15-6"></span><span id="page-15-5"></span><span id="page-15-4"></span><span id="page-15-3"></span>

<sup>5</sup>Technically, we should include terms involving  $d_l$  from [Definition 2.2.1](#) in [Eq. \(2.7\)](#), but for simplicity, let's just assume that  $Q$  is temporarily redefined to have already included them

<sup>6</sup>Actually they are the same random vectors as constructed in [43] since this can be done in  $\text{NETSOR}^\top$ .

<sup>7</sup> $\{\mathbf{h}^1, \mathbf{x}^1\}, \dots, \{\mathbf{h}^L, \mathbf{x}^L\}$  are mutually independent by construction as well, but we will not need this fact.

<sup>8</sup>One perhaps would be inclined to rescale  $\langle \mathbf{x}^0 \| \mathbf{x}^0 \rangle = \boldsymbol{\xi}^\top \boldsymbol{\xi} / d$ , but in our context,  $d$  is a constant while we only focus on scaling with  $n$ . So we choose to be slightly more brief by omitting this scaling with  $d$ .

<!-- page 17 -->

<span id="page-16-0"></span>**Definition 2.4.4** (Neural Tangent Operator, Memoryless Stationary Case). For any function $Q : \mathbb{R} \rightarrow \mathbb{R}$, we define the *neural tangent $Q$-operator* $\mathcal{K}_Q : \mathbb{R}^{\mathcal{M}} \rightarrow \mathbb{R}^{\mathcal{M}}$ by the following: for any $\boldsymbol{\chi} \in \mathbb{R}^{\mathcal{M}}$,

$$\mathcal{K}_Q(\boldsymbol{\chi}) \stackrel{\text{def}}{=} \text{Diag} \sum_{l=1}^{L+1} \langle d\boldsymbol{h}^l \overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}^{l-1} \|} \boldsymbol{x}^{l-1} \rangle \quad (2.8)$$

where the “bar” notation abbreviates application of Q as in Eq. (1.2).

Let's digest the notation a bit: In Eq. (2.8), 1) the subscript  $\boldsymbol{\chi} \in \mathbb{R}^{\mathcal{M}}$  represents multiplication by  $\text{Diag}(\boldsymbol{\chi})$ , 2)  $\overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}^{l-1} \|}$  is a random scalar variable, and 3)  $\langle d\boldsymbol{h}^l \overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}^{l-1} \|} \boldsymbol{x}^{l-1} \rangle$  is a deterministic  $\mathcal{M} \times \mathcal{M}$  matrix. The Diag in Eq. (2.8) takes its diagonal. Thus,  $\mathcal{K}_Q(\boldsymbol{\chi})$  has entries

$$\mathcal{K}_Q(\boldsymbol{\chi})^a = \sum_{l=1}^{L+1} \langle dh^{l a} \overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}^{l-1} \|} x^{l-1,a} \rangle$$

for each  $a \in [\mathcal{M}]$ .

*Example 2.4.5 (SGD Example).* As an example, when $Q$ is identity, the “bar” can be removed, and $\mathcal{K}_Q$ reduces to the linear operator represented by the NTK:<sup>9</sup>

$$\begin{aligned} \mathcal{K}_{\text{id}}(\boldsymbol{\chi}) &= \boldsymbol{\chi} K, \quad \text{where } K \in \mathbb{R}^{\mathcal{M} \times \mathcal{M}} \text{ is the NTK} \\ K &\stackrel{\text{def}}{=} \sum_{l=1}^{L+1} \langle d\boldsymbol{h}^l \| d\boldsymbol{h}^l \rangle \odot \langle \boldsymbol{x}^{l-1} \| \boldsymbol{x}^{l-1} \rangle. \end{aligned}$$

*Example 2.4.6 (SignSGD Example).* As another example, consider $Q = \text{sign}$ (Eq. (SignSGD) with $\epsilon = 0$). If the batch size is 1, i.e., $\boldsymbol{\chi}$ is nonzero on exactly one input, say $\xi^b, b \in [\mathcal{M}]$, then Eq. (2.8) is linear in $\text{sign}(\boldsymbol{\chi})$ because $\text{sign}(xy) = \text{sign}(x) \text{sign}(y)$. Thus,

$$\begin{aligned} \mathcal{K}_Q(\boldsymbol{\chi}) &= \text{sign}(\boldsymbol{\chi}) K_{\text{sign}}, \quad \text{where } K_{\text{sign}} \in \mathbb{R}^{\mathcal{M} \times \mathcal{M}} \text{ is} \\ K_{\text{sign}} &= \sum_{l=1}^{L+1} \langle d\boldsymbol{h}^l \overline{\|d\boldsymbol{h}^l\rangle} \odot \langle \boldsymbol{x}^{l-1} \overline{\|\boldsymbol{x}^{l-1}\rangle} \end{aligned}$$

for each  $a \in [\mathcal{M}]$ . This expression was concurrently derived in [28]. However, when batch size is larger than 1,  $\mathcal{K}_Q(\boldsymbol{\chi})$  is no longer linear in  $\text{sign}(\boldsymbol{\chi})$  generally, and there is no simplification like this. In particular, in the continuous time gradient flow setting, SignSGD with a large batch size is *not* equivalent to that with batch size 1 but very small learning rate, in contrast to SGD.

We can now state the generalized Neural Tangent limit for memoryless stationary updates. In particular, this covers SGD and SignSGD (Eq. (SignSGD)).

<span id="page-16-3"></span>Theorem 2.4.7 (Neural Tangent Limit, Memoryless Stationary Case). Consider any training routine (Setup 2.3.1) with memoryless stationary update function $Q$ (Definition 2.1.1). Adopt Assumption 2.3.2. Then

<span id="page-16-1"></span>
$$\boldsymbol{f}_0 \xrightarrow{\text{d}} \mathcal{N}(0, \langle \boldsymbol{x}^L \| \boldsymbol{x}^L \rangle)$$

*and for every  $t$ ,  $\boldsymbol{f}_t$  converges almost surely to random function  $\mathring{\boldsymbol{f}}_t \in \mathbb{R}^{\mathcal{M}}$  satisfying*

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_t = -\eta \mathcal{K}_Q(\varepsilon_t(\mathring{\boldsymbol{f}}_t)), \quad \text{for all } t. \quad (2.9)$$

The proof can be found in [Section 3.3](#). Note, as in the SGD case,  $\mathring{\boldsymbol{f}}_t$  is deterministic conditioned on  $\mathring{\boldsymbol{f}}_0$ . We remind the reader that [Eq. \(2.9\)](#) simultaneously covers full batch, mini-batch, train-test split, and other schemes by changing  $\varepsilon_t$ , as discussed under [Setup 2.3.1](#). This will be the same for all theorems in this work.

<span id="page-16-2"></span>

<sup>9</sup>Again,  $\boldsymbol{\chi}$  is a row vector. In prior works, it's usually treated as a column vector in which case one would write  $K\boldsymbol{\chi}$  instead.

<!-- page 18 -->

Memoryful Nonstationary Case The memoryless stationary condition allowed a clean mathematical formulation of the NT limit. But we can remove it easily at the cost of some more notation.

**Definition 2.4.8** (Neural Tangent Operator, Memoryful Nonstationary Case). For memoryless but nonstationary update functions  $\boldsymbol{Q}_t = \{Q_t^l: \mathbb{R} \rightarrow \mathbb{R}\}_l$ , we define  $\mathcal{K}_{\boldsymbol{Q}_t}: \mathbb{R}^{\mathcal{M}} \rightarrow \mathbb{R}^{\mathcal{M}}$  with the same equation as Eq. (2.8), except the bar notation abbreviates  $Q_t^l$  where  $l$  is the same as in the  $d\boldsymbol{h}^l$  under the bar.

For general update functions  $\boldsymbol{Q}_t = \{Q_t^l : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_l$ , we define  $\mathcal{K}_{\boldsymbol{Q}_t} : \mathbb{R}^{(t+1) \times \mathcal{M}} \rightarrow \mathbb{R}^{\mathcal{M}}$ ,

$$\mathcal{K}_{\boldsymbol{Q}_t}(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) \stackrel{\text{def}}{=} \text{Diag} \sum_{l=1}^{L+1} \langle d\boldsymbol{h}^l \overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{x}^{l-1} \|} \boldsymbol{x}^{l-1} \rangle \quad (2.10)$$

where  $\overline{\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{x}^{l-1} \|}$  is shorthand for  $Q_t^l \left(\|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}_0} \langle \boldsymbol{x}^{l-1} \|, \dots, \|d\boldsymbol{h}^l\rangle_{\boldsymbol{\chi}_t} \langle \boldsymbol{x}^{l-1} \|\right)$ .

<span id="page-17-3"></span>With this in mind, the following theorem yields the NT limit of Adam (Eq. (Adam)) as a corollary. **Theorem 2.4.9** (Neural Tangent Limit, Memoryful Nonstationary Case). *If the update functions  $\boldsymbol{Q}$  are memoryless but not necessarily stationary, then Theorem 2.4.7 holds with Eq. (2.9) replaced by*

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_t = -\eta \mathcal{K}_{\boldsymbol{Q}_t}(\varepsilon_t(\mathring{\boldsymbol{f}}_t)), \quad \text{for all } t. \quad (2.11)$$
For general $\boldsymbol{Q}$, not necessarily memoryless, *Theorem 2.4.7* holds with *Eq. (2.9)* replaced by

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_t = -\eta \mathcal{K}_{\boldsymbol{Q}_t}(\varepsilon_0(\mathring{\boldsymbol{f}}_0), \dots, \varepsilon_t(\mathring{\boldsymbol{f}}_t)), \quad \text{for all } t. \quad (2.12)$$
The proof is a straightforward adaptation of the proof of Theorem 2.4.7 in Section 3.3.

<span id="page-17-0"></span>

## 2.4.3 Lack of Feature Learning

Just as for the SGD case, the neural tangent limit cannot learn features, for example, in the sense that the feature kernel (the Gram matrix of the input representations) does not evolve during training (Theorem 2.8.19). Likewise, pretraining is futile in this limit as finetuning it would be no different than finetuning a randomly initialized network (Remark 2.8.22). Nevertheless, the NT limit is “maximal” among all nondegenerate limits without feature learning in that all other limits are just given by a neural tangent operator that involves a subsum of Eq. (2.8) (Remark 2.8.21).

<span id="page-17-1"></span>

## 2.5 Maximal Update

As for NTP, the “classical” maximal update (abc-)parametrization can be generalized easily to an abcd-parametrization using the intuition that the input to any nonlinear update function should be Θ(1) (c.f. Definition 2.8.8 and Lemma 2.8.11). After defining this generalization next, we study its limit for shallow MLP. The deep case will have to wait until we develop the new Tensor Program theory in the next section.

<span id="page-17-2"></span>Definition 2.5.1. The maximal update abcd-parametrization (µP) is defined (modulo Eq. (2.5)) by

| l  | [2, L] | 1 | L + 1 |
|----|--------|---|-------|
| al | 0      | 0 | 1     |
| bl | 1/2    | 0 | 0     |
| cl | 1      | 0 | 0     |
| dl | 1      | 1 | 1     |

**Recovering “Classical”  $\mu$ P** If we assume that the Adam update function (Eq. (Adam)) is perfectly scale-invariant, then the  $d_l$  row can be dropped, yielding [47, Table 8] regarding Adam LR scaling. To recover the abc version of  $\mu$ P in [45, Table 1] for SGD, just apply Eq. (2.5) to the  $l = 1, L + 1$  columns with  $\theta = -1/2$  and then apply Eq. (2.6) (i.e., subtracting the last 2 rows).

<!-- page 19 -->

<span id="page-18-0"></span>

### 2.5.1 Shallow Infinite-Width Limit

We focus on the shallow case first because its  $\mu$ -limit is fairly easy to describe. We shall cover the general case after we describe the outer product tensor program NE $\otimes$ OR $\top$  in [Section 2.6](#). Adopt the following leaner notation:

<span id="page-18-3"></span>
$$f(\xi) = (1/n)v^\top x(\xi), \quad x(\xi) = \phi(h(\xi)), \quad h(\xi) = u\xi, \quad (2.13)$$

for trainable parameters  $u \in \mathbb{R}^{n \times d}, v \in \mathbb{R}^{n \times 1}$  with initialization  $u, v \sim \mathcal{N}(0, I)$ .<sup>10</sup>

The following general theorem covers the  $\mu$ -limit for SGD ( $Q = \text{id}$ ) and SignSGD (Eq. (SignSGD)).

<span id="page-18-4"></span>**Theorem 2.5.2** (Shallow  $\mu$ -Limit, Memoryless Stationary Case). *Consider any training routine (Setup 2.3.1) with memoryless stationary update function  $Q$  (Definition 2.1.1). Adopt Assumption 2.3.2. As  $n \rightarrow \infty$ ,  $\mathbf{f}_t$  for the network in Eq. (2.13) converges almost surely to some  $\mathring{\mathbf{f}}_t$  for every  $t$ , which is recursively defined from  $t = 0$  by the following dynamics:*

#### 1. (Forward and Backward Propagation)

$$\mathring{\chi}_t = \varepsilon_t(\mathring{\mathbf{f}}_t) \in \mathbb{R}^{\mathcal{M}}, \quad \mathring{\mathbf{f}}_t = \langle v_t | \mathbf{x}_t \rangle \in \mathbb{R}^{\mathcal{M}}, \quad \|\mathbf{x}_t\| = \phi(\|\mathbf{h}_t\|) \in \mathbb{R}^{\mathcal{M}}, \quad \|\mathbf{h}_t\| = \|u_t\| \xi \in \mathbb{R}^{\mathcal{M}}$$

#### 2. (Parameter Updates)

$$\|u_{t+1}\| = \|u_t\| - \eta \overline{\|v_t\| \phi'(\|\mathbf{h}_t\|)_{\mathring{\chi}_t} \xi^\top} \in \mathbb{R}^d \quad (2.14)$$

$$\|v_{t+1}\| = \|v_t\| - \eta \overline{\|\mathbf{x}_t\| \cdot \mathring{\chi}_t} \in \mathbb{R} \quad (2.15)$$

where the bar notation (Eq. (1.2)) abbreviates application of  $Q$  and  $\cdot$  denotes dot product.

#### 3. (Initialization)

<span id="page-18-6"></span><span id="page-18-5"></span>
$$(\|v_0\|, \|u_0\|) = \mathcal{N}(0, I)$$

Again, one can note that if  $Q$  is identity, then we recover the SGD equations from [45, Theorem 6.1].

The proof of [Theorem 2.5.2](#) is given in [Section 3.2](#). This can be adapted straightforwardly to cover the nonstationary or memoryful cases:

<span id="page-18-7"></span>**Theorem 2.5.3** (Shallow  $\mu$ -Limit, Memorful Nonstationary Case). *If  $Q$  is memoryless but not stationary, then [Theorem 2.5.2](#) holds if the bar in Eq. (2.15) (resp. Eq. (2.14)) is interpreted as  $Q_t^2$  (resp.  $Q_t^1$ ).*

If  $Q$  is not memoryless, then [Theorem 2.5.2](#) holds if Eqs. (2.14) and (2.15) are replaced with

$$\begin{aligned} \|u_{t+1}\| &= \|u_t\| - \eta \overline{\|v_{\leq t}\| \phi'(\|\mathbf{h}_{\leq t}\|)_{\mathring{\chi}_{\leq t} \xi^\top} \xi^\top} \in \mathbb{R} \\ \|v_{t+1}\| &= \|v_t\| - \eta \overline{\|\mathbf{x}_{\leq t}\| \cdot \mathring{\chi}_{\leq t} \xi^\top} \in \mathbb{R} \end{aligned}$$

where the bar notations abbreviate

$$\begin{aligned} \overline{\|v_{\leq t}\| \phi'(\|\mathbf{h}_{\leq t}\|)_{\mathring{\chi}_{\leq t} \xi^\top} \xi^\top} &= Q_t^1 (\|v_0\| \phi'(\|\mathbf{h}_0\|)_{\mathring{\chi}_0} \xi_0^\top, \dots, \|v_t\| \phi'(\|\mathbf{h}_t\|)_{\mathring{\chi}_t} \xi_t^\top) \\ \overline{\|\mathbf{x}_{\leq t}\| \cdot \mathring{\chi}_{\leq t} \xi^\top} &= Q_t^2 (\|\mathbf{x}_0\| \cdot \mathring{\chi}_0, \dots, \|\mathbf{x}_t\| \cdot \mathring{\chi}_t) \end{aligned}$$

*Remark 2.5.4.* [Theorem 2.5.2](#) and 2.5.3 also hold if the output dimension is greater than 1, in which case the equations should be interpreted slightly differently; see Eq. (2.35).

<span id="page-18-1"></span>

## 2.6 NE $\otimes$ OR $\top$ : Tensor Program with Nonlinear Outer Products

As mentioned above, the gradient processing done by entrywise optimizers in general cannot be expressed previously by even the most expressive Tensor Program language. Here we fix this issue by adding “nonlinear outer products” to Tensor Programs. Like in previous works, we algebraically construct such programs’ limit objects (“kets”, in our new notation) and link them to the analytic properties of vectors in the corresponding programs via a *Master Theorem*. Unlike previous works, we also construct the limits of matrices, which are operators on kets. This is purely a conceptual change, but this perspective helps express the deep  $\mu$ -limit much more efficiently than possible before.

<span id="page-18-2"></span>

<sup>10</sup>Again, more generally, we can insert constants in this parametrization, like  $h(\xi) = \frac{1}{\sqrt{d}}u\xi$  or  $u_\alpha \sim \mathcal{N}(0, 1/d)$ , but we omit them here for simplicity.

<!-- page 20 -->

<span id="page-19-0"></span>

### 2.6.1 The $\text{NE} \otimes \text{OR} \top$ Language

<span id="page-19-2"></span>**Definition 2.6.1.** A  $\text{NE} \otimes \text{OR} \top$  program generates a sequence  $\mathbf{x}$  of  $\mathbb{R}^n$ -vectors and a sequence  $\mathbf{c}$  of  $\mathbb{R}$ -scalars inductively defined via one of the following ways from an initial set  $\mathbf{c}^0 \subseteq \mathbf{c}$  of random scalars, an initial set  $\mathbf{x}^0 \subseteq \mathbf{x}$  of random  $\mathbb{R}^n$  vectors, and an initial set  $\mathcal{W}$  of random  $\mathbb{R}^{n \times n}$  matrices.<sup>11</sup> We will think of  $\mathbf{c}$  as a vector and  $\mathbf{x}$  as a matrix with the  $\mathbb{R}^n$  vectors as columns; then  $\mathbf{c}^0$  is just a subvector of  $\mathbf{c}$  and  $\mathbf{x}^0$  is a submatrix of  $\mathbf{x}$ . At each step of the program, one can

<span id="page-19-8"></span>Avg choose a vector  $\mathbf{x} \in \mathbf{x}$  (think of  $\mathbf{x}$  as a column in  $\mathbf{x} \in \mathbb{R}^{n \times |\mathbf{x}|}$ ) and append to  $\mathbf{c}$  a scalar<sup>12</sup>

<span id="page-19-12"></span>
$$\frac{1}{n} \sum_{\alpha=1}^n x_{\alpha} \in \mathbb{R} \quad (2.16)$$

<span id="page-19-6"></span>MatMul choose a matrix  $W \in \mathcal{W}$  and vector  $\mathbf{x} \in \mathbf{x}$ , and append to  $\mathbf{x}$  the vector

$$Wx \in \mathbb{R}^n \quad \text{or} \quad W^{\top} \mathbf{x} \in \mathbb{R}^n$$

<span id="page-19-7"></span>OuterNonlin choose integer  $r \geq 0$  and function  $\psi : \mathbb{R}^{|\mathbf{x}|(r+1)+l} \rightarrow \mathbb{R}$ ; append to  $\mathbf{x}$  the vector<sup>13</sup>

<span id="page-19-13"></span>
$$y \in \mathbb{R}^n, \quad y_{\alpha} = \frac{1}{n^r} \sum_{\beta_1, \dots, \beta_r=1}^n \psi(\mathbf{x}_{\alpha}; \mathbf{x}_{\beta_1}; \dots; \mathbf{x}_{\beta_r}; \mathbf{c}) \quad (2.17)$$

where  $\mathbf{x}_{\gamma}$  is the  $\gamma$ th row in  $\mathbf{x}$  as a matrix and  $|\mathbf{x}|$  is the number of vectors in  $\mathbf{x}$ . We call  $r+1$  the *order* of  $\psi$  in this context.

Note that while [Definition 2.6.1](#) doesn't directly give an instruction to transform scalars into scalars (in contrast to [MATMUL](#) and [OUTERNONLIN](#) that transforms vectors into vectors), this can be done by combining instructions.

<span id="page-19-14"></span>**Lemma 2.6.2.** *If  $\psi : \mathbb{R}^{|\mathbf{c}|} \rightarrow \mathbb{R}$  and  $\mathbf{c}$  are the scalars in a  $\text{NE} \otimes \text{OR} \top$  program, then  $\psi(\mathbf{c}) \in \mathbb{R}$  can be introduced as a new scalar in the program.*

*Proof.* Think of  $\psi$  as a function that ignores vector arguments and depend only on scalars, and use it in [OUTERNONLIN](#) to create the vector whose entries are identically equal to  $\psi(\mathbf{c})$ . Applying [AVG](#) to this vector gives the desired result.  $\square$ 

<span id="page-19-1"></span>

### 2.6.2 Setups

We are interested in the behavior of  $\text{NE} \otimes \text{OR} \top$  programs in two typical settings:

<span id="page-19-10"></span>**Setup 2.6.3** (Gaussian). *Assume<sup>14</sup>*

1. *Every entry of every  $W \in \mathcal{W}$  is sampled iid from  $\mathcal{N}(0, 1/n)$ .*
2. *Every entry of every initial vector  $\mathbf{x} \in \mathbf{x}^0$  is sampled iid from  $\mathcal{N}(0, 1)$ .*
3. *The initial scalars  $\mathbf{c}^0$  converge almost surely to 0.*
4. *All functions  $\psi$  used in [OUTERNONLIN](#) are pseudo-Lipschitz.*

<span id="page-19-11"></span>**Setup 2.6.4** (Non-Gaussian). *Assume the same as [Setup 2.6.3](#) but replace 1) and 4) with*

<span id="page-19-4"></span><span id="page-19-3"></span>

<sup>11</sup>which will be sampled with iid Gaussian entries in [Setup 2.6.3](#) or general non-Gaussian entries in [Setup 2.6.4](#).

<sup>12</sup>We replaced the Moment instruction of  $\text{NETSOR} \top^{+}$  with Avg here, but there is no loss of expressivity since Moment is just a composition of Avg and Nonlin<sup>+</sup>

<span id="page-19-5"></span>

<sup>13</sup>We can equivalently allow  $\mathbf{x}$  in each slot below to be different multi-vectors (which are subsets of  $\mathbf{x}$ ), since  $\psi$  here can just be chosen to ignore the irrelevant subsets of  $\mathbf{x}$ . For notational simplicity, we don't do this.

<span id="page-19-9"></span>

<sup>14</sup>Compared to [44], we have WLOG simplified the setup by assuming 1)  $\sigma_W = 1$  for every  $W$ , 2)  $Z^{\mathbf{x}^0} = \|\mathbf{x}^0\} = \mathcal{N}(0, I)$ , and 3)  $\mathring{\theta} = 0$  for every  $\theta \in \mathbf{c}^0$ . This is WLOG because  $\sigma_W$ ,  $\mathring{\theta}$ , and the mean and covariance of  $\|\mathbf{x}^0\}$  can all be absorbed into [OUTERNONLIN](#) via the appropriate linear functions.

<!-- page 21 -->

1\*. there exists a sequence  $\nu_3, \nu_4, \dots > 0$  such that all matrices have independent entries<sup>15</sup> drawn from distributions with zero mean, variance  $n^{-1}$ , and all higher  $k$ th moment bounded by  $\nu_k n^{-k/2}$ ; and<sup>16</sup>

4\*. All functions  $\psi$  used in **OUTERNONLIN** are polynomially smooth.<sup>17</sup>

We further require initial scalars  $c^0$  to have moments of all orders bounded in  $n$ .<sup>18</sup>

While **Setup 2.6.4** allows more general distributions for matrix entries, its nonlinearities need to have more smoothness than **Setup 2.6.3**. See [12] for more discussions on these setups.

<span id="page-20-0"></span>

### 2.6.3 Limit Objects

As before, when the width  $n$  of the program goes to infinity, one can infer how the program behaves via a calculus of random variables. We define them below via the new ket notation instead of the earlier  $Z$  notation.

<span id="page-20-10"></span>**Definition 2.6.5** (Ket Construction). We recursively define the random variable  $\|x\rangle$  (called a *ket*) for each vector  $x$  and deterministic number  $\mathring{\theta}$  for each scalar  $\theta$  in the program. For a vector  $Wx$  produced by **MATMUL**, we also define random variables  $\|Wx\hat{\cdot}\rangle$  and  $\|Wx\hat{\cdot}\rangle$  (called *hat-ket* and *dot-ket* respectively) such that  $\|Wx\hat{\cdot}\rangle = \|Wx\hat{\cdot}\rangle + \|Wx\hat{\cdot}\rangle$ . Their recursive definitions are given below.

Init  $\|x^0\rangle \stackrel{\text{def}}{=} \mathcal{N}(0, I) \in \mathbb{R}^{|x^0|}$  and  $\mathring{c} \stackrel{\text{def}}{=} 0 \in \mathbb{R}^{|c^0|}$ .<sup>19</sup>

Avg If  $\theta$  is generated by **Avg** as in **Eq. (2.16)**, then  $\mathring{\theta} \stackrel{\text{def}}{=} \mathbb{E} \|x\rangle = \langle 1\|x\rangle$ .

OuterNonlin If  $x$  is generated by **OUTERNONLIN** as in **Eq. (2.17)**, then

$$\|x\rangle \stackrel{\text{def}}{=} f(\|x\rangle) \quad \text{where} \quad f : \mathbb{R}^{|x|} \rightarrow \mathbb{R}, f(\mathbf{y}) \stackrel{\text{def}}{=} \mathbb{E} \psi(\mathbf{y}; \|x\rangle^{\square}; \dots; \|x\rangle^{\square}; \mathring{c}).<sup>20</sup>$$

Hat All hat-kets are jointly Gaussian with zero-mean and covariance<sup>21</sup>

$$\text{Cov}(\|Wx\hat{\cdot}\rangle, \|Uy\hat{\cdot}\rangle) = \mathbb{I}(W = U) \langle x\|y\rangle \quad (2.18)$$

Dot Every dot-ket is a linear combination of previous kets, expressed by the following equation

<span id="page-20-9"></span><span id="page-20-8"></span>
$$\|Wx\hat{\cdot}\rangle \stackrel{\text{def}}{=} \|x\rangle \langle \nabla_{W^\top x} \|x\rangle \quad (2.19)$$

**Eq. (2.19)** is the same equation [45, Zdot] but formulated much more succinctly in the bra-ket notation:

$$[45, Zdot], \quad \dot{Z}^{Wx} = \sum_{y \in x} Z^y \mathbb{E} \frac{\partial Z^x}{\partial \dot{Z}^{W^\top y}},$$

$$\text{or, in scalar ket notation,} \quad \|Wx\hat{\cdot}\rangle = \sum_{y \in x} \|y\rangle \mathbb{E} \frac{\partial \|x\rangle}{\partial \|W^\top y\hat{\cdot}\rangle}.$$

<span id="page-20-1"></span>

<sup>15</sup>For all of our results, it does not matter how the matrices for different  $n$  are correlated, e.g., whether they are independent or the matrices are all upper left submatrix of fixed infinite iid matrix. This is because our proof only depends on how moments of vectors behave with  $n$ , which does not care about such inter- $n$  correlations.

<span id="page-20-3"></span><span id="page-20-2"></span>

<sup>16</sup>Initial vectors are still sampled from  $\mathcal{N}(0, 1)$ , as in [12].

<sup>17</sup>Recall from [12] that  $f : \mathbb{R}^k \rightarrow \mathbb{R}$  is *polynomially smooth* if it is  $C^\infty$  and its partial derivatives of any order are polynomially bounded. See [12].

<span id="page-20-5"></span><span id="page-20-4"></span>

<sup>18</sup>But the moments do not need to be bounded as a function of the order.

<sup>19</sup>These Init rules depend on the fact that, in **Setup 2.6.3** and **Setup 2.6.4**, initial vectors are sampled with variance 1 and initial scalars converge to 0.

<span id="page-20-7"></span><span id="page-20-6"></span>

<sup>20</sup>recall (**Section 1.2.2**)  $\|x\rangle^{\square}, \dots, \|x\rangle^{\square}$  are iid copies of  $\|x\rangle$ , which is the tuple  $(\|x^1\rangle, \|x^2\rangle, \dots)$ 

<sup>21</sup>In **Eq. (2.18)**,  $\mathbb{I}(W = U)$  is the deterministic number that is 1 iff  $W$  and  $U$  are the same matrix (as symbols in the program) and 0 otherwise. This should *not* be interpreted as a random variable that is 1 precisely when  $W$  and  $U$  take the same values.

<!-- page 22 -->

To arrive at the presentation Eq. (2.19), we think of  $\mathbb{E} \frac{\partial \|x\rangle}{\partial \|W^\top y \hat{\rangle}}$  as  $\langle \partial_{\|W^\top y \hat{\rangle}} \| x \rangle$  for a “generalized bra”  $\langle \partial_{\|W^\top y \hat{\rangle}} \|$ , and group together 1) all kets  $\|y\rangle$  as  $\|\boldsymbol{x}\rangle$  and 2) all the bras  $\langle \partial_{\|W^\top y \hat{\rangle}} \|$  (over all  $y \in \boldsymbol{x}$ ) as a multidimensional bra written simply as  $\langle \nabla_{W^\top \boldsymbol{x}} \|$ . Then the sum  $\sum_y$  can be straightforwardly rewritten as the “ket outer product” described in Section 1.2.1.

**Remark 2.6.6 (Alternative Notation).** The bra  $\langle \nabla_{W^\top \boldsymbol{x}} \|$  is really the “dual” of  $\hat{\langle} W^\top \boldsymbol{x} \|$  in the sense that<sup>22</sup>

$$\begin{aligned} \text{for any ket } \|y\rangle, \quad \langle \boldsymbol{x} \| \boldsymbol{x} \rangle \langle \nabla_{W^\top \boldsymbol{x}} \| y \rangle &= \hat{\langle} W^\top \boldsymbol{x} \| y \rangle, \\ \text{or, in short,} \quad \langle \boldsymbol{x} \| \boldsymbol{x} \rangle \langle \nabla_{W^\top \boldsymbol{x}} \| &= \hat{\langle} W^\top \boldsymbol{x} \| \end{aligned}$$
This follows from Stein's lemma.<sup>23</sup> Thus, a more appropriate notation for  $\langle \nabla_{W^\top \boldsymbol{x}} \|$  is perhaps

$$\check{\langle} W^\top \boldsymbol{x} \| \stackrel{\text{def}}{=} \langle \nabla_{W^\top \boldsymbol{x}} \|,$$

so that

$$\langle \boldsymbol{x} \| \boldsymbol{x} \rangle \check{\langle} W^\top \boldsymbol{x} \| = \hat{\langle} W^\top \boldsymbol{x} \|$$

and Eq. (2.19) reads

$$\|W x \dot{\rangle} \stackrel{\text{def}}{=} \|\boldsymbol{x}\rangle \check{\langle} W^\top \boldsymbol{x} \| x \rangle = \|\boldsymbol{x}\rangle \langle \boldsymbol{x} \| \boldsymbol{x} \rangle^+ \hat{\langle} W^\top \boldsymbol{x} \| x \rangle.$$

However, this “duality” is not essential for understanding this paper, so we keep the more intuitive notation  $\langle \nabla_{W^\top \boldsymbol{x}} \|$  instead.

<span id="page-21-0"></span>**Definition 2.6.7.** Let  $W$  be an initial matrix in a  $\text{NE} \otimes \text{OR} \top$  program. We define  $\llbracket W \rrbracket$  to be the linear operator on kets<sup>24</sup> that acts by

$$\llbracket W \rrbracket \|x\rangle \stackrel{\text{def}}{=} \|W x\rangle = \|W x \hat{\rangle} + \|W x \dot{\rangle}.$$

Any linear operator that is equal to  $\llbracket W \rrbracket$  for some initial matrix  $W$  is called an *initial operator*. A set of initial operators is called *independent* if their corresponding initial matrices are distinct.25

We have already seen an example of a linear operator on kets: expressions like  $\overline{\|y\rangle_\chi \langle z \|}$ .

**Definition 2.6.7** puts  $\llbracket W \rrbracket$  in the same space as  $\overline{\|y\rangle_\chi \langle z \|}$ . This allows us to add them in the sequel, which simplifies the presentation of the  $\mu$ -limit.

We can immediately see a few properties of  $\llbracket W \rrbracket$  by considering the counterpart when  $n$  is finite.

**Proposition 2.6.8.** *For any initial matrix $W$, the operator $\llbracket W \rrbracket$ is bounded.*<sup>26</sup>

*Proof.* This follows from the classical operator norm tail bounds on iid random matrices (see, e.g., [38]), which passes to the limit via Theorem 2.6.10 below.

**Proposition 2.6.9.** *For any initial matrix, the operator $\llbracket W^\top \rrbracket$ is the adjoint*<sup>27</sup> *of the operator $\llbracket W \rrbracket$.*

*Proof.* By Theorem 2.6.10 below, $\frac{1}{n} \langle x, Wy \rangle \xrightarrow{\text{a.s.}} \langle x \| Wy \rangle$ and $\frac{1}{n} \langle W^\top x, y \rangle \xrightarrow{\text{a.s.}} \langle W^\top x \| y \rangle$. Since $\langle x, Wy \rangle = \langle W^\top x, y \rangle$ for any $n$, we have

$$\langle x \| W y \rangle = \langle W^\top x \| y \rangle,$$

i.e.,  $\llbracket W^\top \rrbracket$  is the adjoint of  $\llbracket W \rrbracket$ .

<span id="page-21-3"></span><sup>23</sup>In the language of Riemannian geometry, if we think of  $\langle \boldsymbol{x} \| \boldsymbol{x} \rangle$  as a metric tensor in a Riemannian manifold, then  $\langle \nabla_{W^\top \boldsymbol{x}} \|$  is obtained from  $\hat{\langle} W^\top \boldsymbol{x} \|$  by “lowering the index.”

<sup>24</sup>To be rigorous, we need to specify the “Hilbert space” of kets. This is somewhat pedantic and not crucial to the key points of this paper, but the Hilbert space can be constructed as follows: Let  $\sigma(\pi)$  be the  $\sigma$ -algebra generated by the kets of the program  $\pi$ . Let  $\Sigma(\pi) \stackrel{\text{def}}{=} \bigcup_{\pi' \supseteq \pi} \sigma(\pi)$  be the union (more precisely, the direct limit) of  $\sigma(\pi')$  over all programs  $\pi'$  extending  $\pi$ . Then the Hilbert space in question is the  $L^2$  space of random variables over the  $\Sigma$  of our program.

<span id="page-21-2"></span><span id="page-21-1"></span>

<sup>22</sup> But note this identity only holds when  $\boldsymbol{x}$  contains all vectors  $z$  where  $\|y\rangle$  depends on  $\|W^\top z \hat{\rangle}$ .

<span id="page-21-4"></span>

<sup>25</sup>i.e., independently sampled in Setup 2.6.3 or Setup 2.6.4.

<span id="page-21-5"></span>

<sup>26</sup>i.e., there exists real number  $L > 0$  such that for any ket  $\|x\rangle$ ,  $\langle W x \| W x \rangle \leq L \langle x \| x \rangle$ .

<span id="page-21-6"></span>

<sup>27</sup>“adjoint” in the sense of Hilbert space operators; see Footnote 24.

<!-- page 23 -->

<span id="page-22-0"></span>

## 2.6.4 The Master Theorem

Our key foundational result is that the Master Theorem of earlier Tensor Programs generalizes to NE⊗OR⊤ programs. This underlies all of our theorems about adaptive optimization.

<span id="page-22-2"></span>**Theorem 2.6.10** (NE $\otimes$ OR $\top$  Master Theorem). *Consider a NE $\otimes$ OR $\top$  program with (Gaussian) Setup 2.6.3 or (non-Gaussian) Setup 2.6.4. Then, as  $n \rightarrow \infty$ , its scalars  $\boldsymbol{c}$  satisfy*

$$\boldsymbol{c} \xrightarrow{\text{a.s.}} \mathring{\boldsymbol{c}}.$$

In **Setup 2.6.4**, this convergence also happens in  $L^p$  for every  $p \in [1, \infty)$ . In either setup, if the initial scalars are all  $\tilde{O}(n^{-1/2})$  (**Definition 1.2.5**), then

$$\boldsymbol{c} - \mathring{\boldsymbol{c}} = \tilde{O}(n^{-1/2})$$

as well.

*Remark 2.6.11.* If the initial scalars are  $\tilde{O}(n^{-1/2})$ , then we can *almost* say that the distribution of  $\boldsymbol{c}$  converge to the delta distribution on  $\mathring{\boldsymbol{c}}$  in Wasserstein distance, at a rate of  $\tilde{O}(n^{-1/2})$ . See [Section 4.3.4](#). An analogous  $\tilde{O}(n^{-1/2})$ -convergence result also holds for vectors converging to their kets (in a suitable sense). See [Lemma 4.8.2](#).

<span id="page-22-1"></span>

## 2.7 Maximal Update for Deep MLP

In this section we describe the infinite-width limit of $\mu$P for arbitrarily deep MLP. The main difference here compared to the shallow case (Section 2.5.1) is the presence of $n \times n$ iid matrices in the middle of the network, which behaves like initial operators (Definition 2.6.7) in the limit.

<span id="page-22-5"></span>**Theorem 2.7.1** (Deep  $\mu$ -Limit, Memoryless Stationary Case). *Consider any training routine (Setup 2.3.1) with memoryless stationary update function  $Q$  (Definition 2.1.1). Adopt Assumption 2.3.2. As  $n \rightarrow \infty$ ,  $\boldsymbol{f}_t$  converges almost surely to some  $\mathring{\boldsymbol{f}}_t$  for every  $t$ , which is recursively defined from  $t = 0$  by the following dynamics:<sup>28</sup>*

1. (Forward and Backward Propagation)

<span id="page-22-6"></span><span id="page-22-4"></span>
$$\mathring{\boldsymbol{f}}_t = \langle w_t^{L+1} \| \boldsymbol{x}_t^L \rangle, \quad \mathring{\boldsymbol{\chi}}_t = \varepsilon_t(\mathring{\boldsymbol{f}}_t)$$

$$\begin{aligned} &\|\boldsymbol{h}_t^1\rangle = \|w_t^1\rangle \boldsymbol{\xi}, \qquad \|\boldsymbol{h}_t^l\rangle = \llbracket W_t^l \rrbracket \|\boldsymbol{x}_t^{l-1}\rangle, \qquad \|\boldsymbol{x}_t^l\rangle = \phi(\|\boldsymbol{h}_t^l\rangle), \\ &\|d\boldsymbol{x}_t^L\rangle = \|w_t^{L+1}\rangle \otimes \mathbf{1}_{\mathcal{M}}, \qquad \|d\boldsymbol{x}_t^{l-1}\rangle = \llbracket W_t^{l\top} \rrbracket \|d\boldsymbol{h}_t^l\rangle, \qquad \|d\boldsymbol{h}_t^l\rangle = \|d\boldsymbol{x}_t^l\rangle \odot \phi'(\|\boldsymbol{h}_t^l\rangle). \end{aligned}$$

2. (Parameter Updates)

<span id="page-22-7"></span>
$$\begin{aligned} \|w_{t+1}^1\rangle &= \|w_t^1\rangle - \eta \overline{\|d\boldsymbol{h}_t^1\rangle_{\mathring{\boldsymbol{\chi}}_t} \boldsymbol{\xi}^\top} && (2.20) \\ \llbracket W_{t+1}^l \rrbracket &= \llbracket W_t^l \rrbracket - \eta \overline{\|d\boldsymbol{h}_t^l\rangle_{\mathring{\boldsymbol{\chi}}_t} \langle \boldsymbol{x}_t^{l-1} \|}, \quad \forall l \in [2, L] && (2.21) \\ \|w_{t+1}^{L+1}\rangle &= \|w_t^{L+1}\rangle - \eta \overline{\|\boldsymbol{x}_t^L\rangle \cdot \mathring{\boldsymbol{\chi}}_t}. && (2.22) \end{aligned}$$

3. (Initialization)  $\llbracket W_0^2 \rrbracket, \dots, \llbracket W_0^L \rrbracket$  are independent initial operators (Definition 2.6.7), and

$$(\|w_0^1\rangle, \|w_0^{L+1}\rangle) = \mathcal{N}(0, I).$$
One can check that when $L = 1$, we recover Theorem 2.5.2.

<span id="page-22-3"></span><sup>28</sup>We remind the reader that, in  $\mu$ P (Definition 2.5.1),  $w_t^{L+1}$  is the output layer weights normalized so that  $w_t^{L+1}$  has  $\Theta(1)$ -sized entries (whereas  $W_t^{L+1} = \frac{1}{n} w_t^{L+1}$ ). The same point applies to  $w_t^1$  (but  $W_t^1 = w_t^1$ ). We use lower case  $w$  for input and output weights while upper case  $W$  for other layers to emphasize that the former are *vector-like* parameters (one dimension going to  $\infty$ ) while others are *matrix-like* (two dimensions going to  $\infty$ ).

<!-- page 24 -->

Here, Eq. (2.21) uses the operator semantics discussed in and below Definition 2.6.7 to cleanly express the parameter update. When unwinded, Eq. (2.21) is equivalent to

$$\begin{aligned} \|\boldsymbol{h}_t^l\rangle &= \|W_0^l \boldsymbol{x}_t^{l-1}\rangle - \eta \sum_{s=0}^{t-1} \overline{\|d\boldsymbol{h}_s^l\rangle_{\mathring{\boldsymbol{\chi}}_s} \langle \boldsymbol{x}_s^{l-1} \|} \boldsymbol{x}_t^{l-1}\rangle \\ \|d\boldsymbol{x}_t^{l-1}\rangle &= \|W_0^{l\top} d\boldsymbol{h}_t^l\rangle - \eta \sum_{s=0}^{t-1} \overline{\|\boldsymbol{x}_s^{l-1}\rangle_{\mathring{\boldsymbol{\chi}}_s} \langle d\boldsymbol{h}_s^l \|} d\boldsymbol{h}_t^l\rangle. \end{aligned}$$

The proof of Theorem 2.7.1 and Theorem 2.5.2 can be found in Section 3.2.

<span id="page-23-2"></span>Remark 2.7.2 (µP is Most Natural). Observe that all of the equations above are essentially the “ket” versions of what one does in a finite network. This holds for general architectures: the µ-limit can always be obtained straightforwardly transcribing the tensor operations in a finite network to their counterparts acting on kets in the infinite-width limit. See Theorem 2.9.25. In this sense, µP is the most natural parametrization.

As before, the general case without stationarity or memorylessness is straightforward given Theorem 2.7.1, albeit with some more notation.

<span id="page-23-3"></span>Theorem 2.7.3 (Deep $\mu$-Limit, Memoryful Nonstationary Case). If $\boldsymbol{Q}$ is memoryless but not stationary, then Theorem 2.7.1 holds if the bars in Eqs. (2.20) to (2.22) are interpreted as $Q_t^l$ (where $l$ is the same as the layer index appearing in $W_{t+1}^l$ or $w_{t+1}^l$ on the LHS).

If $\boldsymbol{Q}$ is not memoryless, then Theorem 2.7.1 holds if Eqs. (2.20) to (2.22) are replaced with

$$\begin{aligned} \|w_{t+1}^1\rangle &= \|w_t^1\rangle - \eta \overline{\|d\boldsymbol{h}_{\leq t}^1\rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \boldsymbol{\xi}^\top} \\ \llbracket W_{t+1}^l \rrbracket &= \llbracket W_t^l \rrbracket - \eta \overline{\|d\boldsymbol{h}_{\leq t}^l\rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \langle \boldsymbol{x}_{\leq t}^{l-1} \|}, \quad \forall l \in [2, L] \\ \|w_{t+1}^{L+1}\rangle &= \|w_t^{L+1}\rangle - \eta \overline{\|\boldsymbol{x}_{\leq t}^L\rangle \cdot \mathring{\boldsymbol{\chi}}_{\leq t}} \end{aligned}$$

where the bar notations abbreviate

$$\begin{aligned}\overline{\|d\boldsymbol{h}_{\leq t}^1\rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \boldsymbol{\xi}^\top} &= Q_t^1 \left(\|d\boldsymbol{h}_0^1\rangle_{\mathring{\boldsymbol{\chi}}_0} \boldsymbol{\xi}^\top, \dots, \|d\boldsymbol{h}_t^1\rangle_{\mathring{\boldsymbol{\chi}}_t} \boldsymbol{\xi}^\top\right) \\ \overline{\|d\boldsymbol{h}_{\leq t}^l\rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \langle \boldsymbol{x}_{\leq t}^{l-1} \|} &= Q_t^l \left(\|d\boldsymbol{h}_0^l\rangle_{\mathring{\boldsymbol{\chi}}_0} \langle \boldsymbol{x}_0^{l-1} \|, \dots, \|d\boldsymbol{h}_t^l\rangle_{\mathring{\boldsymbol{\chi}}_t} \langle \boldsymbol{x}_t^{l-1} \|\right) \\ \overline{\|\boldsymbol{x}_{\leq t}^L\rangle \cdot \mathring{\boldsymbol{\chi}}_{\leq t}} &= Q_t^{L+1} \left(\|\boldsymbol{x}_0^L\rangle \cdot \mathring{\boldsymbol{\chi}}_0, \dots, \|\boldsymbol{x}_t^L\rangle \cdot \mathring{\boldsymbol{\chi}}_t\right).\end{aligned}$$

Remark 2.7.4. Theorem 2.5.2 and 2.5.3 also hold if the output dimension is greater than 1, but the equations need to be interpreted slightly differently. See Eq. (2.35).

<span id="page-23-1"></span>Remark 2.7.5 (What is µP “maximal” in?). For SGD, [45] showed µP is the unique stable parametrization where every weight matrix is updated maximally [45, Defn 5.2] and the output weight matrix is also initialized maximally [45, Defn 5.4]. These definitions still make sense here and this statement holds as well if “stable” is replaced with “stable and faithful” (Definition 2.8.7, 2.8.8).

<span id="page-23-0"></span>

## 2.8 Dynamical Dichotomy: The Classification of abcd-Parametrizations

In this section, we characterize the infinite-width limits of all possible abcd-parametrizations under reasonable assumptions of the optimizer and network nonlinearity, generalizing the work done for SGD in [45]. First, we filter out the uninteresting limits: the unstable (training blows up), the trivial (training gets stuck at initialization), and the unfaithful (the update functions  $\mathbf{Q}$  and/or nonlinearities  $\phi$  are trivialized). We sort all other limits into a *Dynamical Dichotomy* (Corollary 2.8.20) between feature learning and operator regimes (the latter being the nonlinear version of *kernel regime* in the SGD case). The  $\mu$  and NT limits are respectively their archetypes (indeed, the *maximal* parametrizations in these regimes (Remark 2.8.21)). Like in the SGD case, this dichotomy is not tautological: it implies certain network training dynamics cannot be the infinite-width limit of any abcd-parametrization (Remark 2.8.24). Likewise, pretraining is still futile in the operator regime even with adaptive optimizers (Remark 2.8.22).

<!-- page 25 -->

<span id="page-24-0"></span>

## 2.8.1 Technical Assumptions

**Definition 2.8.1.** We say a function  $F : \mathbb{R} \rightarrow \mathbb{R}$  *preserves positivity* if  $F(x) > 0$  whenever  $x > 0$ . We say it *preserves sign* if  $\text{sign } F(x) = \text{sign}(x)$  for all  $x$  (where sign takes value in  $\{-1, 0, 1\}$ ).

For proving the Dynamical Dichotomy Theorem for entrywise updates, we will make the following technical assumptions. Roughly speaking, we will focus only on “relu-like” nonlinearities and sign-preserving update functions with mild smoothness.

<span id="page-24-4"></span>

## Assumption 2.8.2. Suppose

1.  $\phi$  and  $\phi'$  are nonnegative and pseudo-Lipschitz.
2.  $\phi$  preserves positivity.
3. There exists  $\delta > 0$  such that  $t^\delta \phi(x/t)$  converges uniformly (as a function in  $x \in \mathbb{R}$ ) to  $\operatorname{relu}(x)^\delta$  as  $t \rightarrow 0$ .
4.  $Q_t^l$  is pseudo-Lipschitz for all  $l, t$ , and  $Q_0^l$  preserves sign for all  $l$ .

**Remark 2.8.3 (Sufficiency).** As in [45], the pseudo-Lipschitzness of  $\phi, \phi', Q_t^l$  are sufficient for letting us use our new Master Theorem (Theorem 2.6.10) to take the limits of any parametrization, get the operator limits, and prove their properties. Any assumptions beyond such is required only for proving that  $r = 0$  implies feature learning (Theorem 3.1.3). In particular, the reason we only require  $Q_0^l$  to preserve signs (instead of for all  $t$ ) is because we will only need to show that features evolve in the first step.

*Remark 2.8.4 (Necessity).* Assumption 2.8.2 is satisfied by typical smooth versions of relu like gelu and its powers. However, note that these are only a specific set of conditions that allow us to easily prove our desired result and are likely very far from a necessary set of conditions. For example, 1) the pseudo-Lipschitz conditions can likely be relaxed to allow  $\phi = \text{relu}$  and  $Q_t^l = \text{sign}$ , and 2) the uniform convergence in Assumption 2.8.2 certainly can be relaxed to some measure-theoretic convergence. In fact, we expect all theorems below in this section to hold for *generic* activations and update functions. We leave this to future work.

<span id="page-24-1"></span>

## 2.8.2 Size of Feature Learning

In [45], the number r of an abc-parametrization measures how much the features change over training. We adapt its definition to abcd-parametrizations.

<span id="page-24-3"></span>Definition 2.8.5. Define

<span id="page-24-5"></span>
$$r_l \stackrel{\text{def}}{=} \begin{cases} c_l + a_l - 1 & \text{if } l > 1 \\ c_l + a_l & \text{if } l = 1 \end{cases}, \quad r_{\leq l} \stackrel{\text{def}}{=} \min_{m=1}^l r_l, \quad r \stackrel{\text{def}}{=} r_{\leq L}$$

Morally, in any “reasonable” abcd-parametrization (in the sense of stable (Definition 2.8.7) and faithful (Definition 2.8.8) discussed below), we have  $\Delta W_t^l x_t^{l-1} = \Theta(n^{-r_l})$  and  $\Delta x_t^L = \Theta(n^{-r})$ , where  $\Delta \bullet_t = \bullet_t - \bullet_0$  is the cumulative change of  $\bullet_t$ . Concretely, for NTP and  $\mu$ P we have, for all  $l \in [1, L]$ ,

$$r = r_l = 1/2 \quad \text{in NTP (Definition 2.4.1)} \quad r = r_l = 0 \quad \text{in } \mu\text{P (Definition 2.5.1)} \quad (2.23)$$
The reader should sanity check that  $r_l$  and  $r$  are invariant to the symmetry in Eq. (2.5).  
*Remark 2.8.6.* Ostensibly, **Definition 2.8.5** is different from and much simpler than [45, Defn 3.2] for abc-parametrizations. But, in fact, they are equivalent for stable and faithful abcd-parametrizations (under the reduction Eq. (2.6) to abc-parametrizations). The comparative simplicity of **Definition 2.8.5** is also due to the faithfulness.

<span id="page-24-2"></span>

## 2.8.3 Stability and Faithfulness

We will only care about any parametrization satisfying two basic properties: 1) does not blow up during at initialization or during training as width  $\rightarrow \infty$  and 2) does not trivialize the update functions  $Q_t^l$ . The former property is known as *stability* and has already been studied in [45] for SGD. The latter is specific to nonlinear entrywise updates, and we will call this the *faithful* property. By “trivialize.”

<!-- page 26 -->

we mean that the input to  $Q_t^l$  is either i) too small and thus linearizing  $Q_t^l$  around the origin or ii) too large and only depends on  $Q_t^l$ ’s behavior “around infinity”. Both scenarios ignore the bulk of  $Q_t^l$ ’s values as a function. If such behaviors are actually desired, then one can change  $Q_t^l$  to such effects. For example, the linearizing behavior in case i) can be implemented by choosing a linear  $Q_t^l$  and modifying  $c_l, d_l$  appropriately so that the input to  $Q_t^l$  has constant typical size (wrt width).

Recall from [Section 1.2.3](#) the *entry-wise semantics* of big-O notation. We formalize the *stability* and *faithfulness* properties below.

<span id="page-25-3"></span>**Definition 2.8.7** (Stability). We say an abcd-parametrization of an  $L$ -hidden layer MLP is

1. *stable at initialization* if

<span id="page-25-4"></span>
$$\mathbf{h}_0^l, \mathbf{x}_0^l = \Theta(1), \forall l \in [L], \quad \text{and} \quad \mathbf{f}_0 = O(1). \quad (2.24)$$

2. *stable during training* if for any training routine, any time  $t \geq 0, l \in [L]$ , we have

$$\Delta \mathbf{h}_t^l, \Delta \mathbf{x}_t^l = O(1), \forall l \in [L], \quad \text{and} \quad \Delta \mathbf{f}_t = O(1).$$

We say the parametrization is *stable* if it is stable both at initialization and during training.

<span id="page-25-1"></span>**Definition 2.8.8.** We say an abcd-parametrization is *faithful at time*  $t$  if the input to  $Q_t^l$  is  $\Theta(1)$  for every  $l \in [L]$ . We also say it is *faithful at initialization* if this is true at  $t = 0$ .

*Remark 2.8.9.* The condition  $\mathbf{h}_0^l, \mathbf{x}_0^l = \Theta(1)$  in [Eq. \(2.24\)](#) is in truth more of a “faithfulness to  $\phi$ ” condition than just stability (which would strictly speaking be more like  $O(1)$  than  $\Theta(1)$ ). But we never need to distinguish these notions, so following [45], we will keep the definition as is.

<span id="page-25-5"></span>**Lemma 2.8.10.** *Adopt [Assumption 2.8.2](#). An abcd-parametrization is stable at initialization iff*

<span id="page-25-10"></span>
$$a_1 + b_1 = 0; \quad a_l + b_l = 1/2, \forall l \in [2, L]; \quad \text{and} \quad a_{L+1} + b_{L+1} \geq 1/2. \quad (2.25)$$

This condition is the same as [45, Thm H.6(1)]. For example, SP, NTP, and  $\mu$ P are all stable at initialization. In this situation, some easy calculation shows that, at initialization, the last layer gradients have entry size  $\Theta(n^{-a_{L+1}})$  and while all other layers’ gradients have entry size  $\Theta(n^{-a_l - a_{L+1} - b_{L+1}})$ . Hence,

<span id="page-25-2"></span>**Lemma 2.8.11.** *In [Lemma 2.8.10](#), the abcd-parametrization is furthermore faithful at initialization iff*

<span id="page-25-7"></span>
$$d_l = a_l + a_{L+1} + b_{L+1} \text{ for } l \leq L \text{ and } d_{L+1} = a_{L+1}. \quad (2.26)$$

For example, NTP and  $\mu$ P are faithful at initialization but SP ([Example 2.2.2](#)) is not (but if  $\mathbf{Q}$  is scale invariant then SP is equivalent to a faithful parametrization).

<span id="page-25-0"></span>**Theorem 2.8.12** (Stability and Faithfulness Characterization). *Adopt [Assumption 2.8.2](#). Suppose, at initialization, an abcd-parametrization is both faithful and stable. Then it remains so for all  $t \geq 1$  iff*

<span id="page-25-8"></span>
$$r_l \geq 0 \text{ for all } l \in [L+1] \text{ and } a_{L+1} + b_{L+1} + r \geq 1 \text{ and } b_{L+1} \leq c_{L+1}. \quad (2.27)$$

In words: 1)  $r_l \geq 0$  for all  $l \in [L]$  ensures the features do not blow up, while 2)  $r_{L+1} \geq 0$  and  $a_{L+1} + b_{L+1} + r \geq 1$  resp. ensure that  $W_t^{L+1} \mathbf{x}_t^L, W_0^{L+1} \Delta \mathbf{x}_t^L = O(1)$ , so  $\mathbf{f}_t$  does not blow up;<sup>29</sup> finally, 3)  $b_{L+1} \leq c_{L+1}$  ensures that  $W^{L+1}$  does not change scale after updates, since otherwise the  $d_l$  in [Eq. \(2.26\)](#) is no longer faithful.

<span id="page-25-9"></span>*Remark 2.8.13.* One can check that [Theorem 2.8.12](#) reduces to [45, Thm 3.3] (the stability characterization of abc-parametrizations) plus the additional constraint that  $W_t^{L+1} = O(W_0^{L+1})$  for all  $t$  (which is imposed by  $b_{L+1} \leq c_{L+1}$  in [Eq. \(2.27\)](#)). As remarked above, this constraint is due to the faithfulness requirement. But in fact, if we allow  $d_l$  to vary during training, then this constraint can be removed and the appropriate version of [Theorem 2.8.12](#) would be equivalent to [45, Thm 3.3].

<span id="page-25-6"></span>

<sup>29</sup>Recall  $\Delta \bullet_t = \bullet_t - \bullet_0$  is the cumulative change of  $\bullet_t$ .

<!-- page 27 -->

<span id="page-26-0"></span>

## 2.8.4 Nontriviality

Even among stable and faithful parametrizations, we are only interested in nontrivial parametrizations (as in [45]), where in the infinite width limit the network will not be stuck at initialization during training.

**Definition 2.8.14** (Nontrivality). We say an abcd-parametrization of an  $L$ -hidden layer MLP is *trivial* if for every training routine and any time  $t \geq 1$ ,  $\boldsymbol{f}_t - \boldsymbol{f}_0 \xrightarrow{\text{a.s.}} 0$  as  $n \rightarrow \infty$  (i.e., the function does not evolve in the infinite-width limit). We say the parametrization is *nontrivial* otherwise.

Nontriviality is characterized by a disjunction of equations in $a_l, b_l, c_l$, just as for SGD in [45].

<span id="page-26-4"></span><span id="page-26-3"></span>**Theorem 2.8.15.** Adopt [Assumption 2.8.2](#). A stable and faithful abcd-parametrization is nontrivial iff

$$a_{L+1} + c_{L+1} = 1 \quad or \quad a_{L+1} + b_{L+1} + r = 1. \quad (2.28)$$
This is essentially equivalent to [45, Thm 3.4]. For example, NTP and µP are both nontrivial.

<span id="page-26-1"></span>

## 2.8.5 Feature Learning and Operator Regimes

Finally, we ask: what are the different possible behaviors among the nontrivial, stable, and faithful parametrizations? As in [45], we will see a dichotomy between feature learning and a nonlinear version of the kernel regime which we call the operator regime.

**Definition 2.8.16** (The Operator Regime). For memoryless stationary updates, we say an abcd-parametrization of an  $L$ -hidden layer MLP *is in the operator regime* if there exists a function  $\mathcal{K}: \mathbb{R}^{\mathcal{M}} \rightarrow \mathbb{R}^{\mathcal{M}}$ , which we call an *operator*, such that for all training routines and every  $t \geq 0$ , as width  $n \rightarrow \infty$ ,

$$\boldsymbol{f}_{t+1} - \boldsymbol{f}_t - \eta \mathcal{K}(\boldsymbol{f}_t) \xrightarrow{\text{a.s.}} 0. \quad (2.29)$$
For memoryless, nonstationary updates, we allow $\mathcal{K}$ to depend on $t$. For general entrywise updates, we make the same definition if for all t,

<span id="page-26-5"></span>

$$\boldsymbol{f}_{t+1} - \boldsymbol{f}_t - \eta \mathcal{K}_t(\boldsymbol{f}_0, \dots, \boldsymbol{f}_t) \xrightarrow{\text{a.s.}} 0. \quad (2.30)$$

for some $\mathcal{K}_t : \mathbb{R}^{(t+1) \times \mathcal{M}} \rightarrow \mathbb{R}^{\mathcal{M}}$.

Notice that the operator regime is defined solely in the function space, without talking about the internals of the network, in contrast to feature learning.

**Definition 2.8.17** (Feature Learning). We say an abcd-parametrization of an  $L$ -hidden layer MLP *admits feature learning in the  $l$ th layer* if there exists some training routine such that

$$\Delta \mathbf{x}_t^l = \Omega(1) \quad (2.31)$$
for some  $t \geq 0$ . We say the parametrization *admits feature learning* if it does so in any layer.

We say the parametrization *fixes the  $l$ th layer features* if for all training routine,

$$\|\Delta \mathbf{x}_t^l\|^2 / n \xrightarrow{\text{a.s.}} 0$$
for all  $t \geq 0$ . We say the parametrization *fixes all features* if it does so in every layer.

We make similar definitions as above replacing *feature* with *prefeature* and  $\mathbf{x}^l$  with  $\mathbf{h}^l$ .

**Definition 2.8.18** (Feature Kernel Evolution). We say an abcd-parametrization of an  $L$ -hidden layer MLP *evolves the  $l$ th layer feature kernel* if there exists some training routine such that

$$\mathbf{x}_t^l \mathbf{x}_t^{l\top} / n - \mathbf{x}_0^{l\top} \mathbf{x}_0^l / n = \Omega(1)$$
for some  $t \geq 0$ . We say the parametrization *evolves feature kernels* if it does so in any layer.

We say the parametrization *fixes the  $l$ th layer feature kernel* if for all training routine,

$$\mathbf{x}_t^{l\top} \mathbf{x}_t^l / n - \mathbf{x}_0^{l\top} \mathbf{x}_0^l / n \xrightarrow{\text{a.s.}} 0, \quad \text{as} \quad n \rightarrow \infty,$$
for all  $t \geq 0$ . We say the parametrization *fixes all feature kernels* if it does so in every layer.

<span id="page-26-2"></span>We make similar definitions as above replacing *feature* with *prefeature* and  $x^l$  with  $h^l$ .

## 2.8.6 Classification of abcd-Parametrizations

<!-- page 28 -->

<span id="page-27-6"></span><span id="page-27-5"></span><span id="page-27-1"></span>

The classification of abcd-parametrizations is similar to that of abc-parametrizations [45, Thm H.13]. We remind the reader that this holds for not only memoryless stationary but more generally memoryful nonstationary updates.

Theorem 2.8.19. *Adopt Assumption 2.8.2. Consider a nontrivial, stable, and faithful abcd-parametrization of an $L$-hidden layer MLP. Then*

1. *The following are equivalent to $r = 0$*
   - *(a) feature learning*
   - *(b) feature learning in the $L$th layer*
   - *(c) feature kernels evolution*
   - *(d) feature kernel evolution in the $L$th layer*
   - *(e) prefeature learning*
   - *(f) prefeature learning in the $L$th layer*
   - *(g) prefeature kernels evolution*
   - *(h) prefeature kernel evolution in the $L$th layer*
2. *The following are equivalent to $r > 0$*
   - *(a) the operator regime*
   - *(b) fixes all features*
   - *(c) fixes features in the $L$th layer*
   - *(d) fixes all feature kernels*
   - *(e) fixes feature kernel in the $L$th layer*
   - *(f) fixes all prefeatures*
   - *(g) fixes prefeatures in the $L$th layer*
   - *(h) fixes all prefeature kernels*
   - *(i) fixes prefeature kernel in the $L$th layer*
3. *If there is feature learning or feature kernel evolution or prefeature learning or prefeature kernel evolution in layer $l$, then there is feature learning and feature kernel evolution and prefeature learning and prefeature kernel evolution in layers $l, \dots, L$.*
4. *If $r = 0$, then $\boldsymbol{f}_0 \xrightarrow{\text{a.s.}} 0$ and $\boldsymbol{f}_t \xrightarrow{\text{a.s.}} \mathring{\boldsymbol{f}}_t$ for some deterministic $\mathring{\boldsymbol{f}}_t$. However, the converse is not true.*

*[Diagram: Figure 2.1, "A Caricature of abcd-Parametrizations", titled "Space of abcd-Parametrizations". A grey region labelled "Unstable, Unfaithful, or Trivial" contains a pentagon-like polygon labelled "Operator Regime". Its upper-right edge, from the vertex "Maximal Update" down to the right vertex, is drawn thick and labelled "Feature Learning". A dot "Neural Tangent" lies at the bottom edge and a dot "Standard" lies outside the polygon to the lower left.]* Figure 2.1: **A Caricature of abcd-Parametrizations.** The nontrivial stable faithful parametrizations form a high dimensional polyhedron. Those on a part of its boundary admit feature learning, while all others are in the operator regime. $\mu$P is a vertex in the former, while NTP, latter. The overall shape is similar to [45, Fig. 2]

Consequently, we can generalize Dynamical Dichotomy to (nonlinear) entrywise updates.

<span id="page-27-0"></span>Corollary 2.8.20 (Dynamical Dichotomy). A nontrivial, stable, and faithful abcd-parametrization either admits feature learning or is in the operator regime, but not both.

<span id="page-27-3"></span>Of course, the canonical examples here are  $\mu$ P in the feature learning regime and NTP in the operator regime. In the SGD case, [Theorem 2.8.19](#) and [Corollary 2.8.20](#) are equivalent to their counterparts [45, Thm H.13, Cor H.14] other than a minor technical difference as discussed in [Remark 2.8.13](#). *Remark 2.8.21* (Maximality). The  $\mu$  and NT limits are resp. the “maximal” limits in the feature learning and operator regimes, in the sense that all parameter tensors contribute to the function update, and that any other limits in those regimes are just “downgrades” of  $\mu$  and NT limits by zeroing out the initialization or learning rate of some parameters. See also [Remark 2.7.5](#).

<span id="page-27-4"></span><span id="page-27-2"></span>Remark 2.8.22 (Pretraining is still futile in the operator regime even with adaptive optimizers). [45, Thm H.17] holds almost verbatim in our case as well, after replacing “stable” with “stable and faithful” and “kernel regime” with “operator regime”: Finetuning any pretrained network in the operator regime would be equivalent to finetuning a randomly initialized network. Thus, pretraining in the operator regime is useless.

<!-- page 29 -->

<span id="page-28-2"></span>**Remark 2.8.23** (Function Space Picture). In the memoryless stationary case, an operator regime limit resides solely in the *function space picture*, i.e.  $\mathbf{f}_{t+1}$  being solely determined by the function value:  $\mathbf{f}_t$  themselves (as opposed to the internal activations of  $f$  as well) along with learning rate  $\eta$  and error signals  $\varepsilon_t$ . However, as in [45, Remark 3.11], this is not true of any feature learning limit because one can construct counterexamples where  $\mathbf{f}_t$  are close for two infinite-width limits but  $\mathbf{f}_{t+1}$  are far. **Remark 2.8.24** (Not All Dynamics are Infinite-Width Limits). Compared to the kernel regime in the SGD case, the operator regime now allows nonlinear evolution in the function space picture. Nevertheless, in such dynamics,  $\mathbf{f}_{t+1} - \mathbf{f}_t$  *must be linear in*  $\eta$  for every  $t$ . Thus, any function space evolution nonlinear in  $\eta$  cannot be the infinite-width limit of any entrywise optimizer.<sup>30</sup> For example,  $\mathbf{f}_{t+1} - \mathbf{f}_t = -\eta \mathbf{f}_t - \eta^2 \mathbf{f}_t^2$  is not a valid limit.

**Remark 2.8.25 (Uniform Parametrization).** [45, Sec G] identified a subclass of abc-parametrizations, called *uniform parametrizations*, where all layers “learn the same amount of features” and the output layer is initialized and updated maximally. This is used in [40] to give an alternative presentation of  $\mu\text{P}$  as well as discussion of joint width-depth limit. This notion also makes sense for abcd-parametrizations: For every  $s \in [0, 1/2]$ , there is a unique stable and faithful abcd-parametrization, called  $UP_s$  such that  $r_l = s$  for all  $l = 1, \dots, L$  and  $r_{L+1} = 1$  and  $a_{L+1} + b_{L+1} = 1 - s$ . For example,  $\text{UP}_0$  is  $\mu\text{P}$  and  $\text{UP}_{1/2}$  is NTP.

<span id="page-28-0"></span>

## 2.9 Infinite-Width Limits for Any Architecture

Having written down the infinite-width limits of adaptive optimizers for MLPs, we now turn to general architectures. An astute reader may have already absorbed the key insights from the previous sections and can use them to derive the NT or  $\mu$  limits for each new architecture in an *ad hoc* fashion. In contrast, here we describe the algorithm to do this once and for all, uniformly for all “reasonable” architectures. This uniformity of course requires abstraction, which is not conducive to quick comprehension; on the flip side, this algorithm will always be here for someone to fall back to if the *ad hoc* approach does not work out.

The main work here is not the proofs (which can be easily adapted from the MLP case and so are omitted), but the definitions: What is an architecture? What architecture counts as “reasonable”? How to define abcd-parametrization for any such architecture? What are their infinite-width limits? Answering these questions in the most generality requires careful thought.

<span id="page-28-1"></span>

## 2.9.1 Representating Architectures via Tensor Programs

<span id="page-28-5"></span>**Definition 2.9.1** (Architecture and Representability). Let  $\mathcal{T}_n = (\mathbb{R})^j \oplus (\mathbb{R}^n)^k \oplus (\mathbb{R}^{n \times n})^l$ . We shall call this the *parameter space with  $l$  matrix,  $k$  vector, and  $j$  scalar parameters*.

A function family  $f = \{f_n(-; -) : \mathbb{R}^d \times \mathcal{T}_n \rightarrow \mathbb{R}^e\}_{n=1}^{\infty}$  (with fixed input and output dimensions  $d$  and  $e$  independent of  $n$ ) is called an *architecture*. It has  $l$  matrix,  $k$  vector, and  $j$  scalar parameters. We say an architecture  $f$  is *representable* if there is a  $\text{NE} \otimes \text{OR} \top$  program  $\pi$  and vectors  $x^1, \dots, x^e$  in  $\pi$  such that 1)  $\pi$  has  $j + d$  initial scalars,  $k$  initial vectors, and  $l$  initial matrices; and 2) for any  $n$ , when they are instantiated with  $\xi \in (\mathbb{R})^d$  and  $\Theta \in \mathcal{T}_n$ ,<sup>31</sup> the sum of  $x^i$ 's entries yields  $f_n(\xi; \Theta)_i$  for each  $i \in [e]$ . In this case,  $(\pi, x^1, \dots, x^e)$  is called a *representation* of  $f$ , and  $\pi$  is called a *representation program* of  $f$ .

As demonstrated in [41, 43], Definition 2.9.1 covers essentially every architecture in practice: RNNs, residual network, transformers, etc.

Remark 2.9.2. In this definition, only the symbolic structure of the program matters; the random sampling of Setup 2.6.3 and Setup 2.6.4 plays no role.

Remark 2.9.3. For simplicity, we only considered the case when the notion of “width” is the same throughout the network. Nevertheless, this definition can be easily modified to cover the nonuniform case, but stating it would be much more complex.

Remark 2.9.4. In truth, we could have phrased Definition 2.9.1 using NETSOR⊤ instead of NE⊗OR⊤, since we do not know of any neural network in the wild that is not NETSOR⊤-representable 30The same holds for any adaptive optimizer with ingredients discussed under Optimizer Coverage of Section 2.1.

<span id="page-28-4"></span><span id="page-28-3"></span><sup>31</sup>In particular, the first 
$$j$$
 initial scalars are set to the  $(\mathbb{R})^j$  part of  $\Theta$  and the last  $d$  scalars are set to  $\xi$ .

<!-- page 30 -->

(NE⊗OR⊤ is only required for expressing adaptive optimization like Adam). But there is little cost in stating the more general version, which can potentially matter in the future.

Remark 2.9.5. [46] also defined a notion of representable functions using NETSOR⊤. In comparison, our definition is much more general: Beyond the superficial difference of NE⊗OR⊤ here vs NETSOR⊤ there, [46] dealt with input and output layer weights in special ways, whereas here we do not, instead opting to uniformly deal with scalar, vector, and matrix parameters. The input and output weights of [46] are vector parameters in this view.

**Example 2.9.6.** The  $L$ -hidden-layer MLP in Eq. (2.3) has  $d + 1$  vector parameters (where  $d$  corresponds to input dimension and 1 corresponds to output dimension) and  $L - 1$  matrix parameters. It is represented by the program that generates 1)  $h^1$  using **OUTERNONLIN** and  $h^l, l \geq 2$ , using **MATML**; 2)  $x^l$  using **OUTERNONLIN**; and 3) generate function output by summing  $W^{L+1} \odot x^L$  (so we can take  $x^1$  in **Definition 2.9.1** to be  $W^{L+1} \odot x^L$ ).

<span id="page-29-0"></span>

## 2.9.2 abcd-Parametrization for Any Architecture

<span id="page-29-3"></span>**Definition 2.9.7** (abcd-Parametrization for Representable Architectures). Consider a representable architecture with representation program  $\pi$ . Fix a set of update functions  $\mathcal{Q} = \{\mathcal{Q}_t^W : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_{t \geq 0, W}$  where  $W$  ranges over every matrix, vector, and scalar parameters. An *abcd-parametrization* of this architecture is specified by  $a_W, b_W, c_W, d_W$  for each such  $W$ , along with an additional number  $a_{\text{out}}$ , such that

- (a) We parametrize  $W$  as  $W = n^{-aW} w$  for actual trainable parameter  $w$ ;
- (b) We initialize each entry of  $w$  iid from  $\mathcal{N}(0, n^{-2bW})$ ;
- (c) The learning rate is  $\eta n^{-cW}$  for some width-independent  $\eta$ ;
- (d) The gradients of  $w$  are multiplied by  $n^{dW}$  before being processed by  $Q_t^W$ : i.e., the update at time  $t$  is
  $$w \leftarrow w - \eta n^{-cW} Q_t^W (n^{dW} g_0, \dots, n^{dW} g_t)$$
  where  $g_s, s = 0, \dots, t$ , are the gradients of  $w$  at time  $s$  and  $Q_t^W$  is applied entrywise;

and the function output is multiplied by  $n^{-a_{\text{out}}}$ .<sup>32</sup>

**Remark 2.9.8.** In the MLP case, the  $a_{\text{out}}$  was absorbed into  $a_{L+1}$ . But in the generality of [Definition 2.9.1](#), output weights are not singled out,<sup>33</sup> so we need to separately specify  $a_{\text{out}}$ .

**Remark 2.9.9.** As always, we are only concerned with scaling with  $n$  here, but there can be a tunable constant hyperparameter in front of every power of  $n$  in [Definition 2.2.1](#).

*Remark 2.9.10.* The random initialization in [Definition 2.9.7](#) is always mean-zero. For some applications, such as layernorm/batchnorm weights  $W$  (that is initialized as all 1s), this may seem insufficient. However, one can just refactor the parameter: For this particular example, we can refactor  $W = 1 + W'$  where  $W'$  is the initial vector of the program  $\pi$ .  $W'$  can then be initialized as  $\mathcal{N}(0, \sigma n^{-2b_{W'}})$  for some tunable constant hyperparameter  $\sigma$  (which is set to 0 by practitioners typically).

NTP and µP naturally generalize to general representable architectures.

<span id="page-29-4"></span>**Definition 2.9.11** (NTP for general architecture). For any representable architecture, its *Neural Tangent Parametrization* (NTP) is defined by the following setting of  $a, b, c, d$  for matrix, vector, and scalar parameters as well as the output multiplier  $a_{\text{out}}$ .

|   | matrix | vector | scalar | out |
|---|--------|--------|--------|-----|
| a | 1/2    | 0      | 0      | 1/2 |
| b | 0      | 0      | 0      |     |
| c | 1      | 1/2    | 0      |     |
| d | 1      | 1/2    | 0      |     |

<span id="page-29-5"></span><span id="page-29-1"></span>

<sup>32</sup>i.e.,  $f_n(\xi; \Theta)_i = n^{-a_{\text{out}}} \sum_{\alpha=1}^n x_{\alpha}^i$  instead of just a plain sum.

<span id="page-29-2"></span><sup>33</sup>In fact, output weights may be ill defined in some architectures, such as if 
$$f(\xi) = \sum_{\alpha} x^L(\xi)_{\alpha}$$
.

<!-- page 31 -->

Definition 2.9.12 (µP for general architecture). For any representable architecture, its Maximal Update Parametrization (µP) is defined by the following setting of a, b, c, d for matrix, vector, and scalar parameters as well as the output multiplier aout.

|   | matrix | vector | scalar | out |
|---|--------|--------|--------|-----|
| a | 0      | 0      | 0      | 1   |
| b | 1/2    | 0      | 0      |     |
| c | 1      | 0      | 0      |     |
| d | 1      | 1      | 0      |     |

Remark 2.9.13. In comparison to their counterparts for MLP, the NTP and µP above consider scalar parameters (which are not present in the MLP in Eq. (2.3)). Otherwise, Definition 2.4.1 can be recovered from Definition 2.9.11 by mapping the columns [2, L] to “matrix,” 1 to “vector,” and L + 1 to “vector” but with the value of a taken from the “out” column. Definition 2.5.1 can be recovered likewise from Definition 2.9.12.

Before we formulate their limits, we need to discuss how to construct the “backpropagation” of an arbtrary of NE⊗OR⊤ program.34

<span id="page-30-0"></span>

## 2.9.3 Interlude: Backpropagation and Total Programs

Recall that when  $x \in \mathbb{R}^n$ , the notation  $\langle x_\alpha \rangle_\alpha$  denotes its average entry; this applies more generally to tensors, such as  $\langle x_{\alpha_1 \dots \alpha_r} \rangle_{\alpha_1 \dots \alpha_r}$  when  $x \in \mathbb{R}^{n \times \cdots \times n} = (\mathbb{R}^n)^{\otimes r}$ .

<span id="page-30-1"></span>**Definition 2.9.14** (Backpropagation Program). Consider any  $\text{NE} \otimes \text{OR} \top$  program  $\pi$  and a vector  $x$  in  $\pi$ . Then  $\pi$ 's *backpropagation program wrt*  $x$  is an extension of  $\pi$  defined by constructing the following objects on top of  $\pi$ : (Intuitively, one should interpret  $d^x y = n \frac{\partial \langle x_\alpha \rangle_\alpha}{\partial y}$  if  $y$  is a vector and  $d^x c = \frac{\partial \langle x_\alpha \rangle_\alpha}{\partial c}$  if  $c$  is a scalar.)

- •  $d^x x := 1_n \in \mathbb{R}^n$
- • For any **MATMUL** instruction  $z := Wy$  in  $\pi$ , we construct  $d^{x|z}y := W^\top d^x z$  (via another **MATMUL**)
- • For any **AVG** instruction  $c := \langle z_\alpha \rangle_\alpha$  in  $\pi$ , we construct  $d^{x|c}z := (d^x c)1_n \in \mathbb{R}^n$  (via **OUTERNONLIN**)

- • Suppose  $y = \langle \psi(x; x_{\beta_1}; \cdots; x_{\beta_r}; c) \rangle_{\beta_1 \cdots \beta_r}$ . For each  $i = 0, \dots, r$ , let 
  $$g_{\beta_0 \cdots \beta_r}^i = d^x y_{\alpha} \psi_i(x_{\beta_0}; \cdots; x_{\beta_r}; c) \in \mathbb{R}^{|x|},$$

where  $\psi_i : \mathbb{R}^{|\mathbf{x}|^(r+1)+l} \rightarrow \mathbb{R}^{|\mathbf{x}|}$  yields the derivative of  $\psi$  against  $\mathbf{x}$  in the  $i$ th slot. When  $i = r+1$ , we make the analogous definition for  $\mathbf{g}_{\beta_0 \dots \beta_r}^{r+1} \in \mathbb{R}^{|\mathbf{c}|}$ . We write  $\boldsymbol{\beta} = (\beta_0, \dots, \beta_r)$ ,  $\boldsymbol{\beta}[i \mapsto \alpha] = (\beta_0, \dots, \beta_{i-1}, \alpha, \beta_{i+1}, \dots, \beta_r)$ , and  $\boldsymbol{\beta}_{-i} = (\beta_0, \dots, \beta_{i-1}, \beta_{i+1}, \dots, \beta_r)$ .

Then we construct  $d^{x|y} \mathbf{c} = (d^{x|y} c^1, \dots, d^{x|y} c^{|c|})$  and  $d^{x|y} \mathbf{x} = (d^{x|y} x^1, \dots, d^{x|y} x^{|x|})$  by

$$d^{x|y} \mathbf{c} := \langle \mathbf{g}_\beta^{r+1} \rangle_\beta \in \mathbb{R}^{|c|} \quad \text{OUTERNONLIN + AVG}$$
$$d^{x|y} \mathbf{x}_\alpha := \sum_{i=0}^r \langle \mathbf{g}_{\beta[i \rightarrow \alpha]}^i \rangle_{\beta_{-i}} \in \mathbb{R}^{|x|} \quad \text{OUTERNONLIN}$$
Explicitly,

$$d^{x|y} \mathbf{x}_\alpha = \langle \mathbf{g}_{\alpha \beta_1 \dots \beta_r}^0 \rangle_{\beta_1 \dots \beta_r} + \langle \mathbf{g}_{\beta_0 \alpha \beta_2 \dots \beta_r}^1 \rangle_{\beta_0 \beta_2 \dots \beta_r} + \dots + \langle \mathbf{g}_{\beta_0 \dots \beta_{r-1} \alpha}^r \rangle_{\beta_0 \dots \beta_{r-1}}$$
Explicitly,

- • Finally, for every vector or scalar  $y$  in  $\pi$  other than  $x$ ,

d x y := X d x|u y

where  $u$  ranges over all vector or scalar in  $\pi$  whose construction used  $y$ .<sup>35</sup>

<span id="page-30-2"></span>

34This has been constructed previously for NETSOR⊤ programs in [12].

<span id="page-30-3"></span>

35If this sum is empty, then the RHS is set to 0.

<!-- page 32 -->

The subprogram<sup>36</sup> constructing all of these new objects is denoted  $d^x \pi$  (so that the backpropagation program is  $\pi | d^x \pi$ ).

Recall ([44, Defn I.1]) that “$|$” (as in “$\pi | \pi'$”) signifies the concatenation of programs.

Remark 2.9.15. If $r = 0$ in OuterNonlin (i.e., we just have a `Nonlin+` instruction), then the formulas simplify to

$$\begin{aligned} d^{x|y}\boldsymbol{c} &:= \langle d^x y_\alpha \boldsymbol{\psi}_1(\boldsymbol{x}_\alpha; \boldsymbol{c}) \rangle_\alpha \\ d^{x|y}\boldsymbol{x}_\alpha &:= y_\alpha \boldsymbol{\psi}_0(\boldsymbol{x}_\alpha; \boldsymbol{c}). \end{aligned}$$

<span id="page-31-3"></span>**Definition 2.9.16** (Total Program  $\boldsymbol{d\pi}$ ). Consider a representable architecture  $f$  with representation  $(\pi, x^1, \dots, x^e)$ . Gather all of  $\pi$ 's backpropagation programs wrt  $x^i$  into a single (large) program:

$$\boldsymbol{d}\pi \stackrel{\text{def}}{=} \pi | d^{x^1} \pi | \cdots | d^{x^e} \pi.$$

Let  $\xi \in \mathbb{R}^d$  be an input to  $f$ . Then  $\boldsymbol{d}\pi(\xi)$  will denote the program  $\boldsymbol{d}\pi$  with  $\xi$  inserted as the appropriate initial scalars. (c.f. [Definition 2.9.1](#)). As in [Section 2.3](#), we consider a set of  $\mathcal{M}$  inputs  $\boldsymbol{\xi} = \{\xi^1, \dots, \xi^{\mathcal{M}}\} \subseteq \mathbb{R}^d$ . Then we set

$$\boldsymbol{d\pi} \stackrel{\text{def}}{=} \boldsymbol{d}\pi(\xi^1) | \cdots | \boldsymbol{d}\pi(\xi^{\mathcal{M}}),$$

whose initial data are the  $j$  scalars,  $k$  vectors, and  $l$  matrices corresponding to  $\mathcal{T}_n$  in [Definition 2.9.1](#); they are shared among all subprograms  $\boldsymbol{d}\pi(\xi^i)$ . We call  $\boldsymbol{d\pi}$  the *total program* of  $f$ .

For any vector  $y$  in  $\pi$ , we write  $\boldsymbol{y} = (y(\xi^1), \dots, y(\xi^{\mathcal{M}})) \in \mathbb{R}^{n \times \mathcal{M}}$  to denote the multi-vector of its counterparts in  $\boldsymbol{d\pi}$ . We also write  $\boldsymbol{dy} = (d^{x^j} y(\xi^a))_{j \in [e], a \in [\mathcal{M}]} \in \mathbb{R}^{n \times e \times \mathcal{M}}$  for the multi-vector in  $\boldsymbol{d\pi}$  of its error signals.

<span id="page-31-0"></span>

## 2.9.4 Training Setup

The setup in [Section 2.3](#) is defined with the MLP in mind, but can be generalized easily to deal with general architectures, as we do here for clariy: 1) Because we consider multi-dimensional outputs here the error signal functions  $\varepsilon_t$  obviously need to take the more general signature  $\varepsilon_t : \mathbb{R}^{e \times \mathcal{M}} \rightarrow \mathbb{R}^{e \times \mathcal{M}}$ . 2) The update functions  $\boldsymbol{Q}$  now contain a  $Q_t^\Theta : \mathbb{R}^{t+1} \rightarrow \mathbb{R}$  for every matrix, vector, and scalar parameter  $\Theta$ . *Memoryless* still means  $Q^{\Theta_t}$  only depends on its last argument, and *stationary* still means  $Q_t^\Theta$  is the same regardless of  $\Theta$  and  $t$ . 3) The smoothness assumption we require is the natural adaptation of [Assumption 2.3.2](#):

<span id="page-31-6"></span>Assumption 2.9.17 (Smoothness). Assume $\varepsilon_t$ and $Q_t^\Theta$ for all $\Theta, t$ are pseudo-Lipschitz and all nonlinearities used in the representing program has pseudo-Lipschitz derivatives.

<span id="page-31-1"></span>

## 2.9.5 Neural Tangent Limit

## Memoryless Stationary Case

<span id="page-31-8"></span><span id="page-31-4"></span>

Definition 2.9.18 (Neural Tangent Operator for General Architecture). Fix a representable architecture $f$ with representation $(\pi, x^1, \dots, x^e)$. For any function $Q : \mathbb{R} \rightarrow \mathbb{R}$, we define the *neural tangent $Q$-operator* $\mathcal{K}_Q : \mathbb{R}^{e \times \mathcal{M}} \rightarrow \mathbb{R}^{e \times \mathcal{M}}$ by the following: for any $\boldsymbol{\chi} \in \mathbb{R}^{e \times \mathcal{M}}$,

$$\mathcal{K}_Q^W(\boldsymbol{\chi}) \stackrel{\text{def}}{=} \text{Diag}_{\mathcal{M}} \sum_{\substack{h = Wz \\ g = Wy}} \left\langle d\boldsymbol{g} \overline{\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{z} \|} \boldsymbol{y} \right\rangle \quad (2.32)$$

$$\mathcal{K}_Q^v(\boldsymbol{\chi}) \stackrel{\text{def}}{=} \langle d\boldsymbol{v} \overline{\| d\boldsymbol{v} \rangle \cdot \boldsymbol{\chi}} \quad (2.33)$$

$$\mathcal{K}_Q(\boldsymbol{\chi}) \stackrel{\text{def}}{=} \sum_W \mathcal{K}_Q^W(\boldsymbol{\chi}) + \sum_v \mathcal{K}_Q^v(\boldsymbol{\chi}) \quad (2.34)$$
<span id="page-31-7"></span><span id="page-31-5"></span>

where the “bar” notation abbreviates application of Q as in Eq. (1.2) and all kets and bras are evaluated in $\boldsymbol{d\pi}$ (Definition 2.9.16) via Definition 2.6.5. To interpret these formulas, we need to tell you two things:

<span id="page-31-2"></span>

36The notion of subprogram is formally defined in [44, Defn I.1]. Roughly it means a contiguous subset of instructions in the program.

<!-- page 33 -->

*I) Ranges of arguments.* Here,  $W$  ranges over all matrix parameters and  $v$  over all vector parameters of  $f$ , and all kets are calculated from  $\boldsymbol{d\pi}$  by sampling matrix parameters from  $\mathcal{N}(0,1/n)$  and vector parameters from  $\mathcal{N}(0,1)$ .<sup>37</sup> The sum in Eq. (2.32) sums over all vectors  $h, z, g, y$  in  $\pi$  satisfying  $h = Wz$  and  $g = Wy$  (potentially  $h = g$  and  $z = y$ ).

2) *Tensor operations.* Here  $\|d\boldsymbol{g}\rangle, \|d\boldsymbol{h}\rangle, \boldsymbol{\chi} \in \mathbb{R}^{e \times \mathcal{M}}$  while  $\|\boldsymbol{z}\rangle, \|\boldsymbol{y}\rangle \in \mathbb{R}^{\mathcal{M}}$ . First, we take the convention that each bra has the same shape as the corresponding ket:<sup>38</sup>  $\langle d\boldsymbol{g}\|, \langle d\boldsymbol{h}\| \in \mathbb{R}^{e \times \mathcal{M}}$ . Second, the meaning of  $\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{z}\|$  is

<span id="page-32-1"></span>
$$\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{z}\| = \sum_{a \in [\mathcal{M}], i \in [e]} \chi^{ai} \|d^{x^i} h(\xi^a)\rangle \langle z(\xi^a)\| \quad (2.35)$$

(i.e., contraction of all matching indices), which generalizes the case of e = 1 in Theorem 2.9.19.

Likewise, in Eq. (2.33),  $\|d\boldsymbol{v}\rangle \cdot \boldsymbol{\chi} \in \mathbb{R}$  contracts all indices. Finally,  $\text{Diag}_{\mathcal{M}}$  in Eq. (2.32) takes its argument tensor of shape  $e \times \mathcal{M} \times \mathcal{M}$  and returns a tensor of shape  $e \times \mathcal{M}$  by “taking the diagonal over the  $\mathcal{M}$  dimension.”

<span id="page-32-6"></span><span id="page-32-0"></span>Theorem 2.9.19 (Neural Tangent Limit for General Architecture). Consider a representable architecture $f$ with representation $(\pi, x^1, \dots, x^e)$ and any training routine in NTP (Definition 2.9.11) with memoryless stationary update function $Q$. Adopt Assumption 2.9.17. Further assume

1. f has no scalar parameters, and

<span id="page-32-5"></span>2.  $\langle 1 \| x^i(\xi) \rangle = 0$  for every input  $\xi$  and output index  $i \in [e]$  at initialization.<sup>39</sup>

Recall  $\boldsymbol{f}_t$  denotes the function after  $t$  steps of updates from random initialization. Then

$$\boldsymbol{f}_0 \xrightarrow{\text{d}} \mathcal{N}(0, \langle \boldsymbol{x} \| \boldsymbol{x} \rangle)$$

where  $\boldsymbol{x}$  is the multi-vector consisting of  $x^1, \dots, x^e$  evaluated on all  $\mathcal{M}$  inputs. Additionally, for every  $t \geq 0$ ,  $\boldsymbol{f}_t$  converges almost surely to a random function  $\mathring{\boldsymbol{f}}_t \in \mathbb{R}^{e \times \mathcal{M}}$  satisfying

<span id="page-32-7"></span>
$$\mathring{\boldsymbol{f}}_{s+1} - \mathring{\boldsymbol{f}}_s = -\eta \mathcal{K}_Q(\varepsilon_s(\mathring{\boldsymbol{f}}_s)), \quad \text{for all } s. \quad (2.36)$$

<span id="page-32-8"></span>*Remark 2.9.20.* Note Simple GIA Check [43] may not be satisfied in general architectures, so that we cannot necessarily calculate kets like  $\|d\boldsymbol{h}\rangle$  by assuming matrix parameters and their transposes are independent (even if no transposes occur in  $\pi$ ), e.g., ignoring  $\|d\boldsymbol{h}\dot{\rangle}$  in our calculations. Nevertheless **Theorem 2.9.19** still holds if one calculates  $\|d\boldsymbol{h}\rangle$  correctly using the rules of **Definition 2.6.5**.

*Remark 2.9.21.* Assumption 2 ( $\boldsymbol{x}$  being mean zero) in **Theorem 2.9.19** is obviously necessary for us to arrive at a Gaussian Process limit at initialization. Assumption 1 is also necessary for two reasons: 1) at initialization, random initialization of scalar parameters would make the initial process a mixture of Gaussian processes (or a GP conditioned on the values of scalar parameters). Even if the scalar parameters are deterministic, the gradient wrt scalar parameters will also be a random process (possibly correlated to the process of the function) at initialization. 2) Function space picture (c.f. **Remark 2.8.23** and [45, Remark 3.11]) would no longer hold: One cannot track the evolution of the  $\mathring{f}_t$  solely by knowing what it is at time  $t = 0$ . Instead, one would need to track the values of the scalar parameters and their gradients as well. So in a sense we will have a “function space + scalar parameters” picture. The complete evolution of  $\mathring{f}_t$  can then be described by a) the joint process of the function output, scalar parameters, and their gradients at initialization, together with b) an evolution equation involving how they evolve given their previous values in time. This is similar to [24].

## Memoryful Nonstationary Case

As before, with some more notation we can write down the NT limit for any representable architecture.

Definition 2.9.22 (Neural Tangent Operator, Memoryful Nonstationary Case). For memoryless but

<span id="page-32-2"></span>

nonstationary update functions  $\boldsymbol{Q}_t = \{Q_t^\theta : \mathbb{R} \rightarrow \mathbb{R} : \text{parameter } \theta\}$ , we define  $\mathcal{K}_{\boldsymbol{Q}_t} : \mathbb{R}^{e \times \mathcal{M}} \rightarrow$ 

---

<sup>37</sup>Again, we can insert hyperparameters like  $\sigma_W$  and  $\sigma_v$ , but for simplicity we omit them here.

<sup>38</sup>Intuitively,  $\|d\boldsymbol{g}\rangle$  corresponds to  $d\boldsymbol{g} \in \mathbb{R}^{n \times e \times \mathcal{M}}$  while  $\langle d\boldsymbol{g} \|$  corresponds to  $d\boldsymbol{g}$ 's “transpose” with shape

<span id="page-32-3"></span>

$\mathbb{R}^{e \times \mathcal{M} \times n}$.

<span id="page-32-4"></span>

<sup>39</sup>More precisely, the ket  $\|x^i(\xi)\rangle$  is evaluated in  $\boldsymbol{d\pi}$  (Definition 2.9.16) via Definition 2.6.5.

<!-- page 34 -->

 $\mathbb{R}^{e \times \mathcal{M}}$  with the same equation as Eqs. (2.32) to (2.34), except the bar notation abbreviates  $Q_t^W$  or  $Q_t^v$ .

For general update functions  $\mathbf{Q}_t = \{Q_t^\theta : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_\theta$ , we define  $\mathcal{K}_{\mathbf{Q}_t} : \mathbb{R}^{(t+1) \times e \times \mathcal{M}} \rightarrow \mathbb{R}^{e \times \mathcal{M}}$ ,

$$\mathcal{K}_{\boldsymbol{Q}_t}^W(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) \stackrel{\text{def}}{=} \text{Diag}_{\mathcal{M}} \sum_{\substack{h=Wz \\ g=Wy}} \langle d\boldsymbol{g} \overline{\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{z} \|} \boldsymbol{y} \rangle \quad (2.37)$$

$$\mathcal{K}_{\boldsymbol{Q}_t}^v(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) \stackrel{\text{def}}{=} \langle d\boldsymbol{v} \overline{\|d\boldsymbol{v}\rangle \cdot \boldsymbol{\chi}_{\leq t}} \quad (2.38)$$

$$\mathcal{K}_{\boldsymbol{Q}_t}(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) \stackrel{\text{def}}{=} \sum_W \mathcal{K}_{\boldsymbol{Q}_t}^W(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) + \sum_v \mathcal{K}_{\boldsymbol{Q}_t}^v(\boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_t) \quad (2.39)$$

where  $\overline{\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{z} \|}$  is shorthand for  $Q_t^W \left(\|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}_0} \langle \boldsymbol{z} \|, \dots, \|d\boldsymbol{h}\rangle_{\boldsymbol{\chi}_t} \langle \boldsymbol{z} \|\right)$  and  $\overline{\|d\boldsymbol{v}\rangle \cdot \boldsymbol{\chi}_{\leq t}}$  is shorthand for  $Q_t^v \left(\|d\boldsymbol{v}\rangle \cdot \boldsymbol{\chi}_0, \dots, \|d\boldsymbol{v}\rangle \cdot \boldsymbol{\chi}_t\right)$

With this in mind, the following theorem yields the NT limit of Adam (Eq. (Adam)) as a corollary.

<span id="page-33-3"></span>**Theorem 2.9.23** (Neural Tangent Limit, Memoryful Nonstationary Case). *If the update functions  $\mathbf{Q}$  are memoryless but not necessarily stationary, then Theorem 2.9.19 holds with Eq. (2.36) replaced by*

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_t = -\eta \mathcal{K}_{\boldsymbol{Q}_t}(\varepsilon_t(\mathring{\boldsymbol{f}}_t)), \quad \text{for all } t. \quad (2.40)$$

For general  $\mathbf{Q}$ , not necessarily memoryless, Theorem 2.9.19 holds with Eq. (2.36) replaced by

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_t = -\eta \mathcal{K}_{\boldsymbol{Q}_t}(\varepsilon_0(\mathring{\boldsymbol{f}}_0), \dots, \varepsilon_t(\mathring{\boldsymbol{f}}_t)), \quad \text{for all } t. \quad (2.41)$$

<span id="page-33-0"></span>

## 2.9.6 Maximal Update Limit

Given a representable architecture, the representing program describes the symbolic procedure for computing the output of the network given an *assignment of* the input and parameters to concrete values. This procedure is well defined for any network width (by construction). Naturally, it remains well defined as explicitly spelled out below even when we “pass to the infinite-width limit.” In short, Definition 2.9.24 specifies what it means for a program to compute something given *an assignment of* the input and parameters to concrete infinite-width limits (e.g., kets and operators).

<span id="page-33-1"></span>**Definition 2.9.24.** For any program  $\pi$  and a vector  $y$  in  $\pi$ ,  $\|y\rangle$  can be thought of as a function, defined via Definition 2.6.5, of  $\{\|W\|\}_W$ ,  $\{\|v\rangle\}_v$ ,  $\{\mathring{c}\}_c$  where  $W, v, c$  range over the initial matrices, vectors, and scalars respectively. Consider an assignment  $\Theta$  that assigns an operator  $\Theta\{W\}$  to each initial matrix  $W$ , ket  $\Theta\{v\}$  to each initial vector  $v$ , and a deterministic number  $\Theta\{c\}$  to each initial scalar  $c$ . Then we write

$$\Theta\{\|x\rangle_{\mathring{\boldsymbol{\chi}}} \langle y \|\}, \quad \Theta\{\|y\rangle\}, \quad \Theta\{\langle y \| z \rangle\}, \quad \Theta\{\mathring{\theta}\}$$

for  $\|x\rangle_{\mathring{\boldsymbol{\chi}}} \langle y \|$ ,  $\|y\rangle$ ,  $\langle y \| z \rangle$  and  $\mathring{\theta}$  computed using this assignment (i.e., swapping out  $\|W\|$  for  $\Theta\{W\}$ ,  $\|v\rangle$  for  $\Theta\{v\}$ , and  $\mathring{c}$  for  $\Theta\{c\}$ ).

More precisely, we recursively define

$$\begin{aligned} \|\Theta\{x\}\rangle &\stackrel{\text{def}}{=} \Theta\{\|x\rangle\} \\ \Theta\{\langle x \| y \rangle\} &\stackrel{\text{def}}{=} \langle \Theta\{x\} \| \Theta\{y\} \rangle \\ \Theta\{\|x\rangle_{\mathring{\boldsymbol{\chi}}} \langle y \|\} &\stackrel{\text{def}}{=} \|\Theta\{x\}\rangle_{\Theta\{\mathring{\boldsymbol{\chi}}\}} \langle \Theta\{y\} \| \\ \Theta\{\|W\| x\rangle\} &\stackrel{\text{def}}{=} \|\Theta\{W\}\| \Theta\{x\}\rangle \\ \Theta \left\{ \mathbb{E}_{\boxed{1} \cdots \boxed{r}} \psi(\|\boldsymbol{x}\rangle; \|\boldsymbol{x}\rangle^{\boxed{1}}; \cdots; \|\boldsymbol{x}\rangle^{\boxed{r}}; \mathring{\boldsymbol{c}}) \right\} &\stackrel{\text{def}}{=} \mathbb{E}_{\boxed{1} \cdots \boxed{r}} \psi(\|\tilde{\boldsymbol{x}}\rangle; \|\tilde{\boldsymbol{x}}\rangle^{\boxed{1}}; \cdots; \|\tilde{\boldsymbol{x}}\rangle^{\boxed{r}}; \Theta\{\mathring{\boldsymbol{c}}\}) \quad \text{where } \tilde{\boldsymbol{x}} = \Theta\{\boldsymbol{x}\} \end{aligned}$$

where we write  $\|\Theta\{W\}\| = \Theta\{W\}$  for each initial matrix  $W$ ,  $\|\Theta\{v\}\rangle = \Theta\{v\}$  for each initial vector  $v$ , and  $\Theta\{\mathring{c}\} = \Theta\{c\}$  for each initial scalar  $c$ .<sup>40</sup>

<span id="page-33-2"></span>

<sup>40</sup>so that  $\|\Theta\{\bullet\}\|$  and  $\|\Theta\{\bullet\}\rangle$  are just redundant affirmations of the “shape” of  $\Theta\{\bullet\}$ , rather than saying  $\Theta\{\bullet\}$  is some object in some program and  $\|\Theta\{\bullet\}\|$  or  $\|\Theta\{\bullet\}\rangle$  are their “limits.”

<!-- page 35 -->

## Memoryless Stationary Case

<span id="page-34-0"></span>**Theorem 2.9.25** ( $\mu$ -Limit for General Architecture). *Consider a representable architecture  $f$  with representation  $(\pi, x^1, \dots, x^e)$  and any training routine in  $\mu$ P (Definition 2.9.12) with memoryless stationary update function  $Q$ . Adopt Assumption 2.9.17.*

Then for each  $t \geq 0$ ,  $\mathbf{f}_t$  converges almost surely to  $\mathring{\mathbf{f}}_t$  computed from the following.

1. (Forward and Backward Propagation) Let  $\Theta_t$  be the assignment that assigns  $\|W_t\|$  to each matrix parameter  $W$ ,  $\|v\rangle$  to each vector parameter  $v$ , and  $\mathring{c}_t$  to each scalar parameter  $c$ .

<span id="page-34-3"></span><span id="page-34-2"></span>
$$\mathring{\mathbf{f}}_t = \Theta_t\{\langle 1\|\mathbf{x}\rangle\} \in \mathbb{R}^{e \times \mathcal{M}} \quad \mathring{\chi}_t = \varepsilon_t(\mathring{\mathbf{f}}_t) \in \mathbb{R}^{e \times \mathcal{M}} \quad (2.42)$$

$$\|\mathbf{y}_t\rangle = \Theta_t\{\|\mathbf{y}\rangle\} \in \mathbb{R}^{\mathcal{M}} \quad \|\mathbf{d}\mathbf{y}_t\rangle = \Theta_t\{\|\mathbf{d}\mathbf{y}\rangle\} \in \mathbb{R}^{e \times \mathcal{M}} \quad \text{for any vector } y \text{ in } \pi \quad (2.43)$$

<span id="page-34-1"></span>
$$\mathring{\mathbf{a}}_t = \Theta_t\{\mathring{\mathbf{a}}\} \in \mathbb{R}^{\mathcal{M}} \quad \mathbf{d}\mathring{\mathbf{a}}_t = \Theta_t\{\mathbf{d}\mathring{\mathbf{a}}\} \in \mathbb{R}^{e \times \mathcal{M}} \quad \text{for any scalar } a \text{ in } \pi \quad (2.44)$$

Here  $\mathbf{x}$  is the multi-vector consisting of  $x^1, \dots, x^e$  evaluated on all  $\mathcal{M}$  inputs, and all kets and limits are calculated in  $\mathbf{d}\pi$  via Definition 2.6.5.

1. (Parameter Updates)

$$\|W_{t+1}\| = \|W_t\| - \eta \overline{\sum_{h=Wx} \|d\mathbf{h}_t\rangle_{\mathring{\chi}_t} \langle \mathbf{x}_t\|} \quad \text{for every matrix parameter } W \quad (2.45)$$

$$\|v_{t+1}\rangle = \|v_t\rangle - \eta \|d\mathbf{v}_t\rangle \cdot \mathring{\chi}_t \quad \text{for every vector parameter } v \quad (2.46)$$

$$\mathring{c}_{t+1} = \mathring{c}_t - \eta \overline{d\mathring{c}_t} \quad \text{for every scalar parameter } c \quad (2.47)$$

where the tensor operations and summation over  $h = Wx$  should be interpreted as in Definition 2.9.18.

1. (Initialization)  $\{\|W_0\| : \text{matrix parameter } W\}$  is a set of independent initial operators. Additionally,

$$\|v_0\rangle = \mathcal{N}(0, 1) \quad \text{for every vector parameter } v \quad (2.48)$$

<span id="page-34-6"></span><span id="page-34-5"></span><span id="page-34-4"></span>
$$\mathring{c}_0 \sim \mathcal{N}(0, 1) \quad \text{for every scalar parameter } c \quad (2.49)$$

all independent from one another.

Here, we used the notation  $W, v, c$  for matrix, vector, and scalar parameters, in contrast to  $y$  and  $a$  for vector and scalar generated by the program  $\pi$ . The former are exemplified by weights while the latter by (pre)activations.

*Example 2.9.26.* In the MLP case with program  $\pi$  given in Eq. (2.3), there are no generated scalars, so we can ignore Eq. (2.44). The generated vectors (in  $\mathbf{d}\pi$ ) are  $\mathbf{h}^1, \dots, \mathbf{h}^L$  and  $\mathbf{x}^1, \dots, \mathbf{x}^L$  as well as their error signals  $d\mathbf{h}^l, dx^l$ . So Eq. (2.43) reduces to the 2nd and 3rd rows in Theorem 2.7.1(1). Finally, the function output is given by averaging  $w^{L+1} \odot x^L$ , so the  $\mathring{\mathbf{f}}_t = \Theta_t\{\langle 1\|\mathbf{x}\rangle\}$  in Eq. (2.42) reduces to  $\mathring{\mathbf{f}}_t = \langle w_t^{L+1} \|x_t^L\rangle$  in Theorem 2.7.1(1).

*Remark 2.9.27* (Scalar Parameters). In contrast to the NT limit (Theorem 2.9.19), here we allow scalar parameters. The sampling of  $\mathring{c}_0 \sim \mathcal{N}(0, 1)$  in Eq. (2.49) for every scalar parameter  $c$  is just a consequence of the sampling in Definition 2.9.7. But in fact for any deterministic initialization  $C \in \mathbb{R}$  of  $c$ , we can set  $\mathring{c}_0 = C$  in Eq. (2.49), and Theorem 2.9.25 still holds. Indeed, for scalar parameters, the most natural initialization is probably either 0 (for additive parameters like bias) or 1 (for multiplicative parameters like layernorm weights). When scalar parameters have deterministic initializations,  $\mathring{\mathbf{f}}_t$  is always deterministic as well; however, in Theorem 2.9.25, as written,  $\mathring{\mathbf{f}}_t$  is only deterministic conditioned on  $\mathring{c}_0$  for every scalar parameter  $c$ .

*Remark 2.9.28* ( $\mu$ P is Most Natural). As discussed in Remark 2.7.2,  $\mu$ P is in a sense the most natural parametrization because its infinite-width limit is just a direct “ket-translation” of the finite-width computations, no matter the architecture. Compare this with NTP, where the Gaussian process and kernel behaviors can only happen under some relative restrictive conditions, like “no scalar parameters” (Theorem 2.9.19 and Remark 2.9.21).

*Remark 2.9.29.* In the  $\mu$ -limit for a general architecture,  $\mathring{\mathbf{f}}_0$  no longer needs to be 0, unlike Theorem 2.7.1. For example, if in an MLP with relu activation, the output is given by the average entry of the last layer activation vector, then obviously  $\mathring{\mathbf{f}}_0$  will always be positive.

<!-- page 36 -->

## Memoryful Nonstationary Case

<span id="page-35-3"></span>**Theorem 2.9.30** ( $\mu$ -Limit for General Architecture, Memoryful Nonstationary Updates). *If  $\mathbf{Q}$  is memoryless but not stationary, then Theorem 2.9.25 holds if the bars in Eqs. (2.45) to (2.47) are interpreted as  $Q_t^W$ ,  $Q_t^v$ , and  $Q_t^c$ .*

*If  $\mathbf{Q}$  is not memoryless, then Theorem 2.9.25 holds if Eqs. (2.45) to (2.47) are replaced with*

$$\begin{aligned}\|W_{t+1}\| &= \|W_t\| - \eta \sum_{h=Wx} \|dh_{\leq t} \rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \langle \mathbf{x}_{\leq t} \| & \text{for every matrix parameter } W \\ \|v_{t+1} \rangle &= \|v_t\rangle - \eta \overline{\|dv_{\leq t} \rangle \cdot \mathring{\boldsymbol{\chi}}_{\leq t}} & \text{for every vector parameter } v \\ \mathring{c}_{t+1} &= \mathring{c}_t - \eta \overline{\mathring{c}_{\leq t}} & \text{for every scalar parameter } c\end{aligned}$$

where the bar notations abbreviate

$$\begin{aligned}\overline{\sum_{h=Wx} \|dh_{\leq t} \rangle_{\mathring{\boldsymbol{\chi}}_{\leq t}} \langle \mathbf{x}_{\leq t} \|} &= Q_t^W \left( \sum_{h=Wx} \|dh_0 \rangle_{\mathring{\boldsymbol{\chi}}_0} \langle \mathbf{x}_0 \|, \dots, \sum_{h=Wx} \|dh_t \rangle_{\mathring{\boldsymbol{\chi}}_t} \langle \mathbf{x}_t \| \right) \\ \overline{\|dv_{\leq t} \rangle \cdot \mathring{\boldsymbol{\chi}}_{\leq t}} &= Q_t^v (\|dv_0 \rangle \cdot \mathring{\boldsymbol{\chi}}_0, \dots, \|dv_t \rangle \cdot \mathring{\boldsymbol{\chi}}_t) \\ \overline{\mathring{c}_{\leq t}} &= Q_t^c (\mathring{c}_0, \dots, \mathring{c}_t).\end{aligned}$$

<span id="page-35-0"></span>

## 2.10 Extensions

<span id="page-35-1"></span>

### 2.10.1 Weight Decay

Consider the update equation (Eq. (2.4)) with *decoupled* weight decay  $\lambda$ :<sup>41</sup>

<span id="page-35-6"></span>
$$w_t^l = (1 - \lambda)w_{t-1}^l - \eta n^{-c_l} Q_t^l (n^{d_l} g_0, \dots, n^{d_l} g_t). \quad (2.50)$$

This decoupled weight decay  $\lambda$  is equivalent to a traditional weight decay value  $\lambda/\eta n^{-c_l}$ . It's obvious that  $\lambda$  should be invariant to the width  $n$ : if  $\lambda \rightarrow \infty$  with  $n$ , then  $1 - \lambda < 0$  eventually; if  $\lambda \rightarrow 0$  with  $n$ , then weight decay has no effect in the limit.

The theory in this section covers AdamW [27], SGD with weight decay, and so on.

### Maximal Update Limit

Theorem 2.7.1 holds with Eqs. (2.20) to (2.22) replaced with

<span id="page-35-4"></span>
$$\|w_{t+1}^1 \rangle = (1 - \lambda) \|w_t^1 \rangle - \eta \overline{\|dh_t^1 \rangle_{\mathring{\boldsymbol{\chi}}_t} \xi^\top} \quad (2.51)$$

<span id="page-35-5"></span>
$$\|W_{t+1}^l\| = (1 - \lambda) \|W_t^l\| - \eta \overline{\|dh_t^l \rangle_{\mathring{\boldsymbol{\chi}}_t} \langle \mathbf{x}_t^{l-1} \|}, \quad \forall l \in [2, L] \quad (2.52)$$

$$\|w_{t+1}^{L+1} \rangle = (1 - \lambda) \|w_t^{L+1} \rangle - \eta \overline{\|x_t^L \rangle \cdot \mathring{\boldsymbol{\chi}}_t}. \quad (2.53)$$

All other  $\mu$ -limit theorems (Theorem 2.5.2, 2.5.3, 2.7.3, and 2.9.30) hold with similar modifications. In particular, if we interpret the bars in Eqs. (2.45), (2.51) and (2.53) as Eq. (Adam) and replace the  $\bullet_t$  subscripts under the bars to  $\bullet_{\leq t}$  (c.f. the notation in Theorem 2.7.3), then we get the equations for AdamW's  $\mu$ -limit.

### Neural Tangent

Fix decoupled weight decay  $\lambda$ .

**Definition 2.10.1.** For each  $l = 1, \dots, L$  and  $s = 0, 1, \dots$ , the ket  $\|h_s^l\} \in \mathbb{R}^{\mathcal{M}}$  is constructed as a mean-zero Gaussian vector with covariance matrix  $(1 - \lambda)^{2s} \langle \mathbf{x}_s^{l-1} \| \mathbf{x}_s^{l-1} \rangle$  when  $l > 1$  or  $\xi^\top \xi$  when  $l = 1$ . Simultaneously,  $\mathbf{x}_s^l \stackrel{\text{def}}{=} \phi(\|h_s^l\}) \in \mathbb{R}^{\mathcal{M}}$  for  $l = 1, \dots, L$ . Furthermore, for any  $s, t \geq 0$ ,  $\|h_s^l\}$  and  $\|h_t^l\}$  are jointly Gaussian with covariance  $(1 - \lambda)^{s+t} \langle \mathbf{x}_s^{l-1} \| \mathbf{x}_t^{l-1} \rangle$ .

<span id="page-35-2"></span>

<sup>41</sup>We will assume all layers have the same  $\lambda$ , for simplicity. The generalization to layer-specific  $\lambda$  is straightforward.

<!-- page 37 -->

**Definition 2.10.2.** For each  $l = L, \dots, 1$  and  $s = 0, 1, \dots$ , the ket  $\|d\boldsymbol{x}_s^l\rangle \in \mathbb{R}^{\mathcal{M}}$  is independent from  $\{\|\boldsymbol{x}_t^l\rangle, \|\boldsymbol{h}_t^l\rangle\}_{l=1}^L$  for any  $t$  and is a mean-zero Gaussian vector with covariance matrix  $(1 - \lambda)^{2s} \langle d\boldsymbol{h}_s^{l+1} \| d\boldsymbol{h}_s^{l+1} \rangle$  when  $l < L$  or the all-1s matrix when  $l = L$ . Simultaneously,  $\|d\boldsymbol{h}_s^l\rangle \stackrel{\text{def}}{=} \phi'(\|\boldsymbol{h}_s^l\rangle) \odot \|d\boldsymbol{x}_s^l\rangle \in \mathbb{R}^{\mathcal{M}}$  for all  $l$ . Furthermore, for any  $s, t \geq 0$ ,  $\|d\boldsymbol{x}_s^l\rangle$  and  $\|d\boldsymbol{x}_t^l\rangle$  are jointly Gaussian with covariance  $(1 - \lambda)^{s+t} \langle d\boldsymbol{h}_s^{l+1} \| d\boldsymbol{h}_t^{l+1} \rangle$ .

<span id="page-36-1"></span>Theorem 2.10.3. With decoupled weight decay $\lambda$, Theorem 2.4.7 holds with the update equation Eq. (2.9) replaced by

$$\mathring{\boldsymbol{f}}_{t+1} - \mathring{\boldsymbol{f}}_0 = -\eta \sum_{s=0}^t (1 - \lambda)^{t-s} \text{Diag} \sum_{l=1}^{L+1} \left\langle d\boldsymbol{h}_{t+1}^l \overline{\|d\boldsymbol{h}_s^l\rangle_{\boldsymbol{\chi}_s} \langle \boldsymbol{x}_s^{l-1} \|} \boldsymbol{x}_{t+1}^{l-1} \right\rangle.$$

For memoryless nonstationary updates, interpret the bar as  $Q_t^l$ . For memoryful nonstationary updates, replace the nonlinear outer product with  $\overline{\|d\boldsymbol{h}_{\leq s}^l\rangle_{\boldsymbol{\chi}_{\leq s}} \langle \boldsymbol{x}_{\leq s}^{l-1} \|}$  (c.f. [Theorem 2.7.3](#) for the notation).

Note that when  $\lambda = 0$ ,  $\boldsymbol{h}_s^l$  is invariant to  $s$  as are  $\boldsymbol{x}_s^l$ ,  $d\boldsymbol{h}_s^l$ ,  $d\boldsymbol{x}_s^l$ , and this exponentially weighted sum just reduces to a simple sum and thus to Eq. (2.9).

In the memoryful case, interpreting the bar in Theorem 2.10.3 as Eq. (Adam) yields the NT limit of AdamW. The limit theorems (Theorem 2.9.19 and Theorem 2.9.23) for general architecture also hold with analogous modifications.

<span id="page-36-0"></span>

## 2.10.2 Update Clipping and Normalization

We now add update clipping or normalization to Eq. (2.50): 42

<span id="page-36-4"></span>
$$w_t^l = (1 - \lambda)w_{t-1}^l - \eta n^{-c_l} \cdot \nu^{-1} Q_t^l(n^{d_l} g_0, \dots, n^{d_l} g_t), \quad (2.54)$$
where

- • if we are doing update normalization, then we set  $\nu \leftarrow \|Q_t^l(n^{d_l} g_0, \dots, n^{d_l} g_t)\|$ ;
- • if we are doing update clipping, then calculate additionally  $\nu \leftarrow \min(\nu, \theta^l)$  where  $\theta^l$  is a threshold hyperparameter for layer  $l$ .

Some recent works [5, 6, 26, 35, 49, 50] normalize the update by the current weight (Frobenius) norm instead of by the update norm. We explore its implications in Section 2.10.2. For now we focus on the formulation above.

The key questions we explore here are:

1. How should the abcd values adjust to update clipping and normalization?
2. What do the neural tangent and maximal update limits look like?
3. How should the threshold hyperparameter  $\theta^l$  scale with width  $n$ ?

The key intuition is as follows: In all “reasonable” parametrizations (more precisely, **faithful ones** (Definition 2.8.8)),  $Q_t^l(n^{d_l}g_0, \dots, n^{d_l}g_t)$  is entrywise  $\Theta(1)$ . Thus, its norm  $\nu$  scales like  $\sqrt{\#\text{entries}}$ , as can be verified via the Master Theorem (Theorem 2.6.10). For example, for the input and output weights of the MLP (Eq. (2.3)), this is  $\sqrt{n}$ , while for the hidden weights, this is  $n$ . Therefore, for update clipping, the threshold should be

<span id="page-36-3"></span>
$$\theta^l = \theta_0^l n^{e_l} \quad \text{where} \quad e_l = \begin{cases} 1/2 & \text{if } l = 1, L+1 \\ 1 & \text{otherwise,} \end{cases} \quad (2.55)$$

for some tunable hyperparameter  $\theta_0^l$  independent of width. Otherwise, either the clipping has no effect (if  $\theta^l$  is larger than this) or  $\nu$  after update clipping is always equal to the threshold  $\theta^l$  (if  $\theta^l$  is smaller than this).

<span id="page-36-2"></span><sup>42</sup>Traditionally, *gradient clipping* for SGD clips the norm of the entire gradient (for the whole network). Naively, one would just do this before applying the update function  $Q$ . However, in Adam, for example, this would be meaningless because of Adam's normalization. For general  $Q$ , the  $d_t$  terms can be trivially adjusted according to how the global gradient norm scales. So this notion of clipping or normalization (before  $Q$ ) is not very interesting.

<!-- page 38 -->

At the same time,  $c_l$  should be  $e_l$  smaller than if there is no update normalization or clipping (i.e., the learning rate should be larger). Thus, for example,

<span id="page-37-0"></span>**Definition 2.10.4.** The NTP with update normalization or clipping is

| $l$   | $[2, L]$ | 1     | $L + 1$ |
|-------|----------|-------|---------|
| $a_l$ | $1/2$    | 0     | $1/2$   |
| $b_l$ | 0        | 0     | 0       |
| $c_l$ | 0        | 0     | 0       |
| $d_l$ | 1        | $1/2$ | $1/2$   |

where update clipping thresholds  $\theta^l$  scale as in Eq. (2.55).

<span id="page-37-1"></span>**Definition 2.10.5.** The  $\mu$ P with update normalization or clipping is

| $l$   | $[2, L]$ | 1      | $L + 1$ |
|-------|----------|--------|---------|
| $a_l$ | 0        | 0      | 1       |
| $b_l$ | $1/2$    | 0      | 0       |
| $c_l$ | 0        | $-1/2$ | $-1/2$  |
| $d_l$ | 1        | 1      | 1       |

where update clipping thresholds  $\theta^l$  scale as in Eq. (2.55).

Likewise, the classification of parametrizations in Section 2.8 hold for update normalization or clipping if we replace all mentions of  $c_l$  in Section 2.8 with  $c_l + e_l$ . For example,

**Definition 2.10.6.** With update clipping or normalization, we redefine

$$r_l \stackrel{\text{def}}{=} \begin{cases} c_l + e_l + a_l - 1 & \text{if } l > 1 \\ c_l + e_l + a_l & \text{if } l = 1 \end{cases}, \quad r_{\leq l} \stackrel{\text{def}}{=} \min_{m=1}^l r_l, \quad r \stackrel{\text{def}}{=} r_{\leq L}$$

Then  $\mathbf{x}_t^L - \mathbf{x}_0^L = \Theta(n^{-r})$  still and it remains that  $r = 1/2$  for NTP (Definition 2.10.4) and  $r = 0$  for  $\mu$ P (Definition 2.10.5) with the new definitions above.

**General Architectures** For general architectures, there is one  $e_w$  for every parameter tensor  $w$ , and should be set to 0,  $1/2$ , and 1 respectively for scalar, vector, and matrix parameters. Then the obvious generalization of the above discussion holds.

### Maximal Update Limit

**Definition 2.10.7.** For any random vector  $\mathbf{X}$ , let  $|\mathbf{X}| \stackrel{\text{def}}{=} \sqrt{\mathbb{E} \|\mathbf{X}\|^2}$ . Then let  $\tilde{\mathbf{X}} \stackrel{\text{def}}{=} \mathbf{X} / |\mathbf{X}|$ .

Then Theorem 2.7.1 holds with Eqs. (2.20) to (2.22) replaced with (essentially, compared to Eqs. (2.51) to (2.53) we added a tilde  $\tilde{\cdot}$  to all bars.)<sup>43</sup>

<span id="page-37-3"></span>
$$\|w_{t+1}^1\rangle = (1 - \lambda) \|w_t^1\rangle - \eta \overset{\sim}{\overline{\|d\boldsymbol{h}_t^1\rangle_{\boldsymbol{\chi}_t} \boldsymbol{\xi}^\top}} \quad (2.56)$$

<span id="page-37-4"></span>
$$\|W_{t+1}^l\| = (1 - \lambda) \|W_t^l\| - \eta \overset{\sim}{\overline{\|d\boldsymbol{h}_t^l\rangle_{\boldsymbol{\chi}_t} \langle \boldsymbol{x}_t^{l-1} \|}}, \quad \forall l \in [2, L] \quad (2.57)$$

$$\|w_{t+1}^{L+1}\rangle = (1 - \lambda) \|w_t^{L+1}\rangle - \eta \overset{\sim}{\overline{\|\boldsymbol{x}_t^L\rangle \cdot \boldsymbol{\chi}_t}}. \quad (2.58)$$

Here, we think of  $\|\boldsymbol{h}_t^l\rangle_{\mathring{\chi}_t} \langle \boldsymbol{x}_t^{l-1} \|$  as a scalar random variable with the same distribution as  $\sum_{i=1}^{\mathcal{M}} \mathring{\chi}_t(\xi_i) \|h_t^l(\xi_i)\rangle \|x_t^{l-1}(\xi_i)\rangle^{\boxed{1}} \in \mathbb{R}$ .

If doing update clipping, then interpret  $\tilde{\mathbf{X}} \stackrel{\text{def}}{=} \mathbf{X} / \min(\theta_0, |\mathbf{X}|)$  for  $\theta_0$  being the  $\theta_0^l$  (Eq. (2.55)) for appropriate layer  $l$ .

Similar statements hold for other  $\mu$ -limit theorems, including those in general architectures.

<span id="page-37-2"></span>

<sup>43</sup>Unfortunately, LaTeX breaks  $\mathring{\chi}_t$  in the subscripts, so here we just write  $\chi_t$  instead.

<!-- page 39 -->

**Neural Tangent Limit Theorem 2.10.3** holds with a tilde added to all bars, where the tilde should be interpreted according to  $\tilde{\mathbf{X}} \stackrel{\text{def}}{=} \mathbf{X} / |\mathbf{X}|$  if doing update normalization or  $\tilde{\mathbf{X}} \stackrel{\text{def}}{=} \mathbf{X} / \min(\theta_0, |\mathbf{X}|)$  if doing update clipping. Similar statements hold for other NT limit theorems, including those in general architectures.

<span id="page-38-0"></span>

## Normalization by Current Weight Norm

Now suppose in Eq. (2.54), we normalizd by the current weight norm instead, i.e.,

$$\nu \leftarrow \|w_{t-1}^l\|_F.$$

For simpicity, assume the weight decay λ is zero; our conclusion will turn out to hold even when this is not the case.

Let's consider what happens to the hidden weights. Consider  $W^l$  for  $l \in [2, L]$ . The Frobenius norm of its initialization  $W_0^l \in \mathbb{R}^{n \times n}$  (a random Gaussian matrix with  $W_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ ) scales like  $\Theta(\sqrt{n})$  (in fact, asymptotically  $\sqrt{n} + O(1)$ ). But, in a stable parametrization (**Definition 2.8.7**), the Frobenius norm of  $\delta W_t^l = W_t^l - W_{t-1}^l$ , a nonlinear outer product with  $O(1/n)$  entries, scales like  $O(1)$ . This means that

$$\frac{\|\delta W_t^l\|_F}{\|W_0^l\|_F} = \frac{\|\delta w_t^l\|_F}{\|w_0^l\|_F} = O(1/\sqrt{n}).$$

Therefore,

$$\frac{\|W_0^l + \delta W_1^l + \cdots + \delta W_t^l\|_F}{\|W_0^l\|_F} = \frac{\|W_t^l\|_F}{\|W_0^l\|_F} = \frac{\|w_t^l\|_F}{\|w_0^l\|_F} \rightarrow 1$$

for any  $t$  as  $n \rightarrow \infty$ .<sup>44</sup> So  $\nu = \|w_{t-1}^l\|_F = \Theta(\|w_0^l\|_F) = \Theta(n^{1-b_l})$  (in fact,  $\nu/n^{-b_l} \rightarrow 1$ ).

In contrast, for the input layer weight  $W = W^1$ , we have  $\Delta W_t = O(W_0)$  (entrywise and in Frobenius norm) in a stable parametrization. If the parametrization is furthermore faithful (Definition 2.8.8), then for  $W = W^{L+1}$ , this is true as well (c.f. Remark 2.8.13). So  $\|w_t^1\|_F / \|w_0^1\|_F$  and  $\|w_t^{L+1}\|_F / \|w_0^{L+1}\|_F$  are both  $\Theta(1)$  (but  $\not\to 1$  generally) and  $\nu = \Theta(n^{1/2-b_l})$  in both cases.

Therefore, if we subtract  $b_l$  from  $e_l$  in [Eq. \(2.55\)](#), then all discussion above applies. For example, the parametrizations for current weight norm can be obtained by adding the  $b_l$  row to the  $c_l$  row.

**Definition 2.10.8.** The NTP with update normalization or clipping with current weight norm is the same as [Definition 2.10.4](#).

Definition 2.10.9. The µP with update normalization or clipping with current weight norm is

| $l$ | $[2, L]$ | $1$ | $L + 1$ |
|----|--------|------|-------|
| $a_l$ | $0$ | $0$ | $1$ |
| $b_l$ | $1/2$ | $0$ | $0$ |
| $c_l$ | $1/2$ | $-1/2$ | $-1/2$ |
| $d_l$ | $1$ | $1$ | $1$ |

where the clipping thresholds  $\theta^l$  scale as  $n^{1/2}$ .

The limit equations for $\mu$P in this case is just Eqs. (2.56) to (2.58) but with the tilde interpreted as dividing by $\sqrt{\langle w_t^1 \| w_t^1 \rangle}$, $1$, and $\sqrt{\langle w_t^{L+1} \| w_t^{L+1} \rangle}$ respectively. Similar modifications apply to the NT limits.

Likewise, the classification of parametrizations hold if we replace each  $c_l$  with  $c_l + e_l - b_l$ .

We have assumed that the weight decay  $\lambda$  is 0 at the beginning. In the general case, define  $\delta W_t = W_t - (1 - \lambda)W_{t-1}$  instead, but the same calculations will yield the same conclusions.

<span id="page-38-1"></span>

<sup>44</sup>The fact that  $\|w_t\|_F$  is essentially  $\|w_0\|_F$  really implies that this is *not the right quantity* to normalize or clip the update by. For example, other norms (like spectral norm) does not have this property and could be better suited (if we ignore the computational issues for the moment). As another example, if Frobenius norm is desired, we should perhaps want to normalize by  $\|\Delta w_t\|_F$  instead of  $\|w_t\|_F$ .

<!-- page 40 -->

<span id="page-39-0"></span>

## 2.10.3 Second Moment Factoring ala Adafactor

The key observation here is that, even though the factored update function  $Q$  is not entrywise anymore, the update itself is still a nonlinear outer product of  $dh_{\leq t}$  and  $dx_{\leq t}$  (with some scalars variables inserted in an appropriate  $\text{NE} \otimes \text{OR} \top$  program), All of our theory in fact holds as-is for this more general kind of update function, since they all factor through the **OUTERNONLIN** instruction of  $\text{NE} \otimes \text{OR} \top$ .

<span id="page-39-1"></span>

## 2.10.4 Future Optimizers

As technology advances, we may get better optimizers of very different forms than we discussed here. But we can quite reasonably expect them to continue to efficiently utilize GPUs, i.e., perform large matrix-multiplies. As such, these optimizers can always be analyzed in a Tensor Program. So the lesson is: as long as one understands Tensor Programs, one can always derive the correct way of scaling an optimizer (with width).

<span id="page-39-2"></span>

## 2.11 Proof Sketch

NE⊗OR⊤ programs equipped with their Master Theorem (Theorem 2.6.10) provide the main tool to all of our rigorous results. For example, to prove the neural tangent or µ limit equations, one can: express the optimization dynamics using a NE⊗OR⊤ program, mechanically compute the kets according to Definition 2.6.5, and apply Theorem 2.6.10 to compute the limit (see full proofs in Sections 3.2 and 3.3). What remains is to prove Theorem 2.6.10 using a strategy which we now outline.

In a program, all vectors can be collected into an  $n \times M$  matrix  $V$  where  $n$  is the dimension of each vector, and  $M$  is the total number of vectors. The Master Theorem can be interpreted as saying that each row of  $V$  (i.e., the slice for each  $\alpha \in [n]$ ) is roughly an iid sample from some distribution  $\mathcal{D}$  on  $\mathbb{R}^M$  (the distribution of some multivariate ket computed from [Definition 2.6.5](#)). Specifically, [Theorem 2.6.10](#) and all previous versions of the Master Theorem formalize this by saying: this matrix  $V$  of vectors looks similar to a matrix  $V'$  of iid samples from  $\mathcal{D}$ , as measured by applying arbitrary pseudo-Lipschitz “test function  $\psi$ ” to both sides and taking averages (the scalars in [Theorem 2.6.10](#) are exactly of this form by [Avg](#)).

**Core Insight** Our core insight here is that  $V$  is in fact similar to  $V'$  in a stronger sense without needing to refer to any test function  $\psi$ : There is a “small” matrix  $\delta V$  of the same shape as  $V$  such that  $V - \delta V$  is distributed exactly the same as  $V'$ . In general, if this happens, then we say  $V$  is *distributionally equivalent, or dequivalent, to*  $V'$  (Definition 4.3.15). The definition of “small” roughly means that  $\delta V$  is  $\tilde{O}(1)$  in  $L^2$  norm, so that dequivalence is morally just “close in Wasserstein distance.” This “Wasserstein” notion is a stronger sense of closeness of  $V$  to  $V'$  than the “test function” notion described in the previous paragraph because the test function  $\psi$  is (by assumption) smooth enough that  $\delta V$  contributes a vanishing amount to the average (Proposition 4.3.11).

To prove this core insight, there are two parts.

Part 1: We show that, in any NETSOR⊤ program (i.e., a program with no scalar variables and no TENSOR operation), V is dequivalent to V ′ . This can be done by re-analyzing the proof of the NETSOR⊤ Master Theorem in [44] in a fairly straightforward way.

**Part 2:** For any  $\text{NE} \otimes \text{OR} \top$  program  $\pi$  (the subject of our work here), we construct a *parallel*  $\text{NETSOR} \top$  program (Definition 4.8.1) and show, by induction, that the vectors of the two programs are dequivalent (i.e., distributed exactly the same after subtracting “small” vectors). This parallel program essentially replaces 1) all scalar variables in the original program by their deterministic limits, as computed in Definition 2.6.5(Avg), and 2) all  $\text{OUTERNONLIN}$  operations by  $\text{Nonlin}$  operations, as computed in Definition 2.6.5(OuterNonlin), so that the corresponding vectors of these programs share their kets. Then, by Part 1 above, we will have proven  $V$  dequivalent to  $V'$  for the original  $\text{NE} \otimes \text{OR} \top$  program  $\pi$ .

In this induction, we need to prove and use a lemma that, in the simplest case as an illustration, says the following: For any pseudo-Lipschitz function  $\psi : \mathbb{R}^k \rightarrow \mathbb{R}$  and random vector  $x \in \mathbb{R}^n$  with iid

<!-- page 41 -->

standard Gaussian entries, the following two tensors  $T$  and  $T'$  are equivalent: 1) the tensor  $T$  with entries  $T_{\beta_1 \dots \beta_k} = \psi(x_{\beta_1}, \dots, x_{\beta_k})$ , and 2) the tensor  $T'$  with entries  $T'_{\beta_1 \dots \beta_k} = \psi(x_{\beta_1}^1, \dots, x_{\beta_k}^k)$  where  $x^1, \dots, x^k$  are iid copies of  $x$ . The proof of this lemma interestingly requires Baranyai's theorem (Theorem 4.1.5), a classical theorem from the theory of combinatorial design about perfect matching in complete hypergraphs.

<!-- page 42 -->

<span id="page-41-0"></span>

## Chapter 3

## Proofs of Infinite-Width Limits

Here we prove the classification of abcd-parametrizations as well as the NT and  $\mu$ -limit equations, assuming the NE $\otimes$ OR $^\top$  Master Theorem (Theorem 2.6.10).

<span id="page-41-1"></span>

## 3.1 Proof of Classification of abcd-Parametrizations

Here we seek to prove the main claims of Section 2.8: Theorem 2.8.19, 2.8.15, and 2.8.12.

Overview The proof is a straightforward modification of the proof of [45, H.13]. The main subtle point is how r = 0 implies Item 1 of Theorem 2.8.19 (Item 4(a)iii in the proof outline below). The reasoning for this in [45] is very specific to SGD and the activation functions tanh and (smoothed) relu. Here, we adopt a different logic, given in Section 3.1.4 and Theorem 3.1.3, based on the “asymptotic relu-ness” of the nonlinearity.

On the other hand, the implication of Item 2 in Theorem 2.8.19 by r > 0 is similar to [45], adapted naturally to general Ql t functions, so we omit the full proof here. However, we provide the derivation of the NT limit in Section 2.4, which gives an instructive example of the proof for general operator regime parametrizations.

<span id="page-41-4"></span>Proof Outline In the sequel, we provide full details of Items 4(a)i and 4(a)iii of the outline below. All other steps in this outline are straightforward adaptations of [45] or easy in a self-contained way.

4. Otherwise  $b_{L+1} \leq c_{L+1}$ .

1. The characterization of stability at initialization (Lemma 2.8.10) is already proven in [45, Thm H.19]. So assume stability at initialization from here on.
2. Some simple calculations then verifies the characterization of faithfulness at initialization (Lemma 2.8.11). So assume faithfulness at initialization from here on.<sup>1</sup>
3. If  $b_{L+1} > c_{L+1}$ , then it's easy to see that we lose faithfulness after 1 step of update (because the input to  $Q_t^l$  is  $\omega(1)$ ).
4. Otherwise  $b_{L+1} \leq c_{L+1}$ .
   1. (a) First, assume that  $r_l \geq 0$  for all  $l \in [L+1]$  and  $a_{L+1} + b_{L+1} + r \geq 1$ . (i.e., we assume Eq. (2.27))
      1. i. Then we can build a  $\text{NE} \otimes \text{OR} \top$  program computing the network evolution (which we do in Sections 3.1.1 and 3.1.2). The Master Theorem yields its infinite-width limit, described in Section 3.1.3, which will be obviously stable and faithful (Lemma 3.1.2).
      2. ii. If  $r > 0$ , then, by adapting the corresponding reasoning in [45], it's easy to derive all properties in Theorem 2.8.19(2), as well as the validity of Theorem 2.8.15 (assuming  $r > 0$ ). We derive the NT limit in Section 3.3 as an example.

<span id="page-41-3"></span><span id="page-41-2"></span>

<sup>1</sup>Note this effectively fixes  $d_l$  given  $a_l, b_l$ , so that the abcd-parametrization now has the same degrees of freedom as an abc-parametrization. This is a sanity check for why we can adapt most of the arguments from [45].

<!-- page 43 -->

iii. If  $r = 0$ , then the reasoning in [45] cannot be straightforwardly adapted. In [Section 3.1.4](#), using a different method based on “asymptotic relu-ness” of the nonlinearity  $\phi$  ([Assumption 2.8.2](#)), we prove all properties in [Theorem 2.8.19](#)(1,3,4), the validity of [Theorem 2.8.15](#) (assuming  $r = 0$ ), and the fact that we are not in operator regime.

(b) Suppose  $r_l < 0$  for some  $l \in [L]$ , and  $l^*$  is the smallest such  $l$ . Then the infinite-width limit derived above up to time 1, layer  $l^*$  shows that  $\Delta \mathbf{x}_1^l = \omega(1)$  for some choice of  $\boldsymbol{\xi}$  and training routine, so we lose stability.

(c) Otherwise, if  $a_{L+1} + b_{L+1} + r < 1$  or  $r_{L+1} < 0$ , then the infinite-width limit derived above up to time 1 shows that  $\Delta \mathbf{f}_1 = \omega(1)$ , so we lose stability as well.

(d) Combining all caseworks, we 1) derive the nontriviality condition [Theorem 2.8.15](#); 2) see [Eq. \(2.27\)](#) is necessary for faithfulness and stability as well, proving [Theorem 2.8.12](#); and 3) prove [Theorem 2.8.19](#).

<span id="page-42-1"></span><span id="page-42-0"></span>

## 3.1.1 Program Setup

In Sections 3.1.1 to 3.1.3, we implement Item 4(a)i: we construct the Tensor Program that encodes the training of an $L$-hidden layer MLP under an abcd-parametrization satisfying Eqs. (2.25) to (2.27) and take its infinite-width limit. For the most part, they are straightforward adaptations of [45, Sec. H.3-H.5]; nevertheless, we show full details to demonstrate the usage of the new NE⊗OR⊤ language and its Master Theorem (Theorem 2.6.10).

In this section, we first describe the initial matrices, vectors, and scalars of the program, along with necessary notations.

For ease of presentation, we assume the input dimension $d = 1$. The general $d$ case is a trivial adaptation.

## Initial Matrices, Vectors, Scalars

1. Initial matrices:  $W_0^2, \dots, W_0^L$ , sampled like  $(W_0^l)_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ .
2. Initial vectors: input layer matrix  $W_0^1 \in \mathbb{R}^{n \times 1}$  and *normalized* output layer matrix  $\widehat{W}_0^{L+1} \stackrel{\text{def}}{=} W_0^{L+1} n^{a_{L+1} + b_{L+1}} \in \mathbb{R}^{n \times 1}$ , sampled like  $(W_0^1)_{\alpha}, (\widehat{W}_0^{L+1})_{\alpha} \sim \mathcal{N}(0, 1)$ .
3. Initial scalars: We define the following scalars (where we explain the intuition in parenthesis). The reader can skip this part on a first read but come back when referred to.
   1. (a) ( $n$  times the scale of coordinates of  $\Delta W_t^l$ ) For  $l \geq 2$ , define

$$\theta_{W^l} \stackrel{\text{def}}{=} n^{-r_l} = n^{1-c_l-a_l}$$

(b) (scale of coordinates of  $\Delta W_t^1$  and  $\Delta h_t^1$ ) Define

$$\theta_1 = \theta_{W^1} \stackrel{\text{def}}{=} n^{-r_1} = n^{-c_1 - a_1}$$
(c) (scale of coordinates of  $\Delta W_t^{L+1}$ )

<span id="page-42-3"></span>
$$\theta_{L+1} = \theta_{W^{L+1}} \stackrel{\text{def}}{=} n^{-a_{L+1} - c_{L+1}}$$

(d) (scale of  $\Delta h_t^l$  and  $\Delta x_t^l$ ) For  $l \in [L]$ , define

$$\theta_{h^l} = \theta_{x^l} = \theta_l \stackrel{\text{def}}{=} \max_{m \leq l} \theta_{W^m} = \max(\theta_{W^l}, \theta_{l-1}) = n^{-r_{\leq l}} \quad (3.1)$$

Note that  $\theta_L = n^{-r}$  with  $r$  defined in [Definition 2.8.5](#).

(e) (scale of  $W_t^{L+1}$ )

<span id="page-42-2"></span>
$$\theta_f \stackrel{\text{def}}{=} n^{-(a_{L+1}+b_{L+1})} \quad (3.2)$$

<!-- page 44 -->

(f) (convenience scalars)

$$\begin{aligned}\theta_{x^{l-1}/h^l} &= \theta_{x^{l-1}}/\theta_{h^l} = n^{r_{\leq l}-r_{\leq l-1}} \\ \theta_{W^l/h^l} &= \theta_{W^l}/\theta_{h^l} = n^{r_{\leq l}-r_l} \\ \theta_{W^l x^{l-1}/h^l} &= \theta_{W^l} \theta_{x^{l-1}}/\theta_{h^l} = n^{r_{\leq l}-r_l-r_{\leq l-1}} \\ \theta_{L+1/f} &= \theta_{L+1}/\theta_f = n^{b_{L+1}-c_{L+1}} \\ \theta'_{L+1} &= n\theta_{L+1} = n^{1-a_{L+1}-c_{L+1}} \\ \theta'_{Lf} &= n\theta_L\theta_f = n^{1-(r+a_{L+1}+b_{L+1})}\end{aligned}$$
(g) Depending on the the value of  $a_{L+1} + b_{L+1}$ , we will also construct the values of  $f$  at initialization as initial scalars. See [Section 3.1.2](#) for an explanation.

Eq. (2.27) implies all of these  $\theta s$  either converge to 0 or stay constant at 1. This means that, assuming appropriate regularity conditions on the nonlinearities and rank stability, we can apply the Master Theorem (if  $\theta$  blows up to  $\infty$  then we can't do that).

Notations We use $:=$ to more clearly denote assignment happening in the program, as opposed to mathematical equality. To clearly demonstrate the application of OuterNonlin, we will rewrite expressions in the form

$$y = \texttt{Nonlin}^2(\boldsymbol{x}; \boldsymbol{z}; \boldsymbol{c})$$
for vector  $y \in \mathbb{R}^n$ , multi-vectors  $\boldsymbol{x} \in \mathbb{R}^{n \times k}$ ,  $\boldsymbol{z} \in \mathbb{R}^{n \times j}$ , and multi-scalar  $\boldsymbol{c} \in \mathbb{R}^l$  if there exists a function  $\psi : \mathbb{R}^{k+j+l} \rightarrow \mathbb{R}$  such that

<span id="page-43-1"></span><span id="page-43-0"></span>
$$y_\alpha = \frac{1}{n} \sum_{\beta=1}^n \psi(\boldsymbol{x}_\alpha; \boldsymbol{z}_\beta; \boldsymbol{c}). \quad (3.3)$$

This is the order-2 form of Eq. (2.17). We also write

$$y = \texttt{Nonlin}^1(\boldsymbol{x}; \boldsymbol{c})$$
if there exists a function  $\psi : \mathbb{R}^{k+l} \rightarrow \mathbb{R}$  such that

$$y_\alpha = \psi(\boldsymbol{x}_\alpha; \boldsymbol{c}). \quad (3.4)$$

This is the order-1 form of Eq. (2.17). All usages of OuterNonlin in the program below will be through Nonlin1 (majority of cases) and Nonlin2 (only when weight updates are involved). This program will not use OuterNonlin order higher than 2.

<span id="page-43-2"></span>**Preview of Names for Vectors** In the program, for each  $\boldsymbol{z} \in \{\boldsymbol{x}^l, \boldsymbol{h}^l\}_l$ , we will construct vectors  $\delta\boldsymbol{z}_t$  to mathematically represent  $\theta_z^{-1}(\boldsymbol{z}_t - \boldsymbol{z}_{t-1})$  (intuition: change in  $z$  scaled to have  $\Theta(1)$  coordinates). Similarly, for  $w \in \{W^{L+1}, W^1\}$ , we will construct  $\delta w_t$  to mathematically represent  $\theta_w^{-1}(w_t - w_{t-1})$  (intuition: change in  $w$  scaled to have  $\Theta(1)$  coordinates). Then, mathematically,  $\boldsymbol{z}_t = \boldsymbol{z}_{t-1} + \theta_z \delta\boldsymbol{z}_t, w_t = w_{t-1} + \theta_w \delta w_t$ .

We will also construct  $dz$  to mathematically represent  $\theta_f^{-1} \nabla_{\boldsymbol{z}} \boldsymbol{f}$  (intuition: gradient  $\nabla_{\boldsymbol{z}} \boldsymbol{f}$  scaled to have  $\Theta(1)$  coordinates). For weight changes, we have the following identity

$$\begin{aligned} W_t^l - W_{t-1}^l &= -\eta \theta_{W^l} \frac{1}{n} Q_t^l (n^{d_l-a_l} \boldsymbol{\chi}_{t-1} \boldsymbol{x}_{t-1}^{l-1\top}) \\ &= -\eta \theta_{W^l} \frac{1}{n} Q_t^l (\boldsymbol{\chi}_{t-1} \boldsymbol{x}_{t-1}^{l-1\top}) \end{aligned} \quad (3.5)$$

for $l = L + 1$,

$$\begin{aligned} W_t^l - W_{t-1}^l &= -\eta \theta_{W^l} \frac{1}{n} Q_t^l (n^{d_l-a_l} \theta_f d\boldsymbol{h}_{t-1}^l \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{x}_{t-1}^{l-1\top}) \\ &= -\eta \theta_{W^l} \frac{1}{n} Q_t^l (d\boldsymbol{h}_{t-1}^l \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{x}_{t-1}^{l-1\top}) \end{aligned} \quad (3.6)$$

for  $l \in [2, L]$ , and for  $l = 1$ ,

$$\begin{aligned} W_t^l - W_{t-1}^l &= -\eta \theta_{W^l} Q_t^l (n^{d_l-a_l} \theta_f d\boldsymbol{h}_{t-1}^l \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{\xi}_{t-1}^\top) \\ &= -\eta \theta_{W^l} Q_t^l (d\boldsymbol{h}_{t-1}^l \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{\xi}_{t-1}^\top). \end{aligned} \quad (3.7)$$

Here, the 2nd equality of each block is due to our assumption of Eqs. (2.25) to (2.27) (see discussion at the start of this section), which means  $n^{d_l - a_l} \theta_f = 1$  for all  $l \leq L$  above and  $n^{d_{L+1} - a_{L+1}} = 1$ .

<!-- page 45 -->

<span id="page-44-0"></span>

## 3.1.2 Program Construction

Here we construct the NE⊗OR⊤ Program encoding the training of an MLP. We separately describe the first forward and backward passes followed by the later forward and backward passes.

<span id="page-44-1"></span>

## First Forward Pass

We compute  $h_0^1 := W_0^1 \xi$  via `Nonlin`<sup>1</sup> and then construct the following multi-vectors via `Nonlin`<sup>1</sup> and `MatMul` respectively:

$$\mathbf{x}_0^l := \phi(h_0^l) \in \mathbb{R}^{n \times \mathcal{M}}, \quad h_0^{l+1} := W_0^{l+1} \mathbf{x}_0^l \in \mathbb{R}^{n \times \mathcal{M}}, \quad \text{for } l = 1, \dots, L-1, \quad (3.8)$$
**Function Output** The first output is  $\mathbf{f}_0 = W_0^{L+1\top} \mathbf{x}_0^L \in \mathbb{R}^{\mathcal{M}}$ , but we will define  $\mathbf{f}_0$  in the program slightly differently.

**Case when**  $a_{L+1} + b_{L+1} > 1/2$  Then  $f_0 \xrightarrow{\text{a.s.}} 0$ . In the program, we will construct  $f_0$  as an *initial (multi-)scalar* mathematically defined by  $W_0^{L+1\top} \mathbf{x}_0^L$ <sup>2</sup>.

**Case when**  $a_{L+1} + b_{L+1} = 1/2$  If  $a_{L+1} + b_{L+1} = 1/2$ , then  $\mathbf{f}_0$  converges to a nontrivial Gaussian via CLT [41], so we will condition on  $\mathbf{f}_0$ :

<span id="page-44-3"></span>Given values  $\mathbf{c} \in \mathbb{R}^{\mathcal{M}}$ , we will condition on the event  $\mathcal{E}$  that  $\mathbf{f}_0 = \frac{1}{\sqrt{n}} \widehat{\mathbf{W}}_0^{L+1\top} \mathbf{x}_0^L$  equals  $\mathbf{c}$ . (3.9)

The distribution of  $\widehat{\mathbf{W}}_0^{L+1}$  conditioned on  $\mathcal{E}$  is given by

$$\widehat{\mathbf{W}}_0^{L+1} \stackrel{\text{d}}{=} _{\mathcal{E}} \sqrt{n} \mathbf{x}^{+\top} \mathbf{c} + \Pi \widehat{\mathbf{W}}_0^{L+1}$$
where  $\mathbf{x}$  is shorthand for  $\mathbf{x}_0^L$ ,  $\widehat{\mathbf{W}}_0^{L+1}$  is an iid copy of  $\widehat{\mathbf{W}}_0^{L+1}$ , and  $\Pi$  is the orthogonal projection into the orthogonal complement of the column space of  $\mathbf{x}$  (and  $\bullet^{+\top}$  denotes the pseudo-inverse transpose as usual).

By standard formulas for pseudo-inverse and orthogonal projection, we can write

$$\mathbf{x}^{\top+} = \frac{1}{n} \mathbf{x} \mathbf{\Sigma}^+, \quad \Pi = I - \frac{1}{n} \mathbf{x} \mathbf{\Sigma}^+ \mathbf{x}^{\top}, \quad \text{where } \mathbf{\Sigma} \stackrel{\text{def}}{=} \mathbf{x}^{\top} \mathbf{x} / n \in \mathbb{R}^{\mathcal{M} \times \mathcal{M}}.$$
If we further define  $\gamma \stackrel{\text{def}}{=} x^\top \widetilde{W}_0^{L+1} / n$ , then

$$\Pi \widetilde{W}_0^{L+1} = \widetilde{W}_0^{L+1} - x \Sigma^+ \gamma \quad \text{and} \quad \sqrt{n} x^{+\top} c = \frac{1}{\sqrt{n}} x \Sigma^+ c.$$
By the Master Theorem,  $\gamma \xrightarrow{\text{a.s.}} 0$  because  $\widehat{W}_0^{L+1}$  is independent from  $\mathbf{x}$ , and  $\Sigma \xrightarrow{\text{a.s.}} \mathring{\Sigma}$  for some PSD matrix  $\mathring{\Sigma}$ . At this point in the program, all (multi-)scalars we used (like  $c$ ) are constant with  $n$  and can be absorbed into nonlinearities. By the rank stability property of any program without scalars [44], the rank of  $\Sigma$  is fixed for large enough  $n$ , almost surely, so  $\Sigma^+ \xrightarrow{\text{a.s.}} \mathring{\Sigma}^+$  by the continuity of pseudo-inverse on fixed-rank matrices. Therefore, we have

$$\frac{c}{\sqrt{n}}, \gamma \xrightarrow{\text{a.s.}} 0 \implies \Sigma^+ \frac{c}{\sqrt{n}}, \Sigma^+ \gamma \xrightarrow{\text{a.s.}} 0.$$
Thus, the mathematical conditioning done in Eq. (3.9) is achieved programmatically as follows:

1. We introduce  $\widehat{W}_0^{L+1}$  as an initial vector and  $\mathbf{c}$  (the value of  $\mathbf{f}_0$ ) as initial scalars
2. We introduce  $\Sigma$  as a multi-scalar via  $\Sigma := \mathbf{x}^\top \mathbf{x} / n$  (Nonlin<sup>1</sup> followed by Avg)
3. We introduce  $\gamma$  as a multi-scalar via  $\gamma := \mathbf{x}^\top \widehat{W}_0^{L+1} / n$  (Nonlin<sup>1</sup> followed by Avg)
4. We replace  $\widehat{W}_0^{L+1}$  (an initial vector) in the program with (the non-initial vector)
   $$\widehat{W}_\mathcal{E}^{L+1} := \mathbf{x} \Sigma^+ \frac{\mathbf{c}}{\sqrt{n}} + \widehat{W}_0^{L+1} - \mathbf{x} \Sigma^+ \gamma$$
   constructed using Nonlin<sup>1</sup>( $\mathbf{x}, \widehat{W}_0^{L+1}; \Sigma, \gamma, \mathbf{c}, \theta_f = \frac{1}{\sqrt{n}}$ ).<sup>3</sup>

<span id="page-44-4"></span><span id="page-44-2"></span>

<sup>2</sup>We cannot define it using **AVG** + **OUTERNONLIN** because, intuitively, the mechanism of this convergence is through CLT, not Law of Large Numbers.

<sup>3</sup>recall  $\theta_f$  from [Eq. \(3.2\)](#).

<!-- page 46 -->

Since  $\boldsymbol{\Sigma}^+ \frac{\boldsymbol{c}}{\sqrt{n}}, \boldsymbol{\Sigma}^+ \boldsymbol{\gamma} \xrightarrow{\text{a.s.}} 0$  as above, we have  $\|\widehat{W}_\mathcal{E}^{L+1}\rangle = \|\widetilde{W}_0^{L+1}\rangle$ . Intuitively, this means that even after conditioning on  $\boldsymbol{f}_0 = \boldsymbol{c}$ , the conditional distribution of  $\widetilde{W}_0^{L+1}$  is practically the same as the original distribution. We can then proceed exactly as in the case when  $a_{L+1} + b_{L+1} > 1/2$ , with  $\widehat{W}_\mathcal{E}^{L+1}$  taking the role of  $\widehat{W}_0^{L+1}$ . The program then encodes the evolution of  $\boldsymbol{f}$  *conditioned on*  $\boldsymbol{f}_0 = \boldsymbol{c}$ .<sup>4</sup>

<span id="page-45-3"></span>**Assumption 3.1.1.** *For the above reason, we will assume  $a_{L+1} + b_{L+1} > 1/2$ , and remark whenever the case  $a_{L+1} + b_{L+1} = 1/2$  involves subtleties.*

## First Backward Pass

Next, we write the backward pass

$$\begin{array}{rcll} d\boldsymbol{x}_0^L &:=& \widehat{W}_0^{L+1} \otimes \mathbf{1}_{\mathcal{M}} & \texttt{Nonlin}^1 \\ d\boldsymbol{h}_0^l &:=& d\boldsymbol{x}_0^l \odot \phi'(\boldsymbol{h}_0^l) & \texttt{Nonlin}^1 \\ d\boldsymbol{x}_0^{l-1} &:=& W_0^{l\top} d\boldsymbol{h}_0^l & \texttt{MatMul} \end{array}$$

where  $\mathbf{1}_\mathcal{M}$  is the  $\mathcal{M}$ -dimensional vector of all 1s, recall,  $dz$  mathematically equals  $\theta_f^{-1} \nabla_{\boldsymbol{z}} f$ . The error signal at the output is expressed using [Nonlin<sup>1</sup>](#) followed by [Avg](#) as in [Lemma 2.6.2](#).<sup>5</sup>

$$\boldsymbol{\chi}_0 := \varepsilon_0(\boldsymbol{f}_0).$$
Mirroring Eq. (3.5), we also define

$$\delta W_1^{L+1} := -\eta Q_0^{L+1}(\boldsymbol{x}_0^L \boldsymbol{\chi}_0) \qquad \texttt{Nonlin}^1$$

to represent the (normalized) change in $W^{L+1}$ due to the first gradient step.

## ***t*th Forward Pass, $t \geq 1$**

**Overview** We iteratively define  $\delta\boldsymbol{z}_t$  to mathematically represent  $\theta_z^{-1}(\boldsymbol{z}_t - \boldsymbol{z}_{t-1})$ , for  $z \in \{x^l, h^l\}_l$ . Then we eventually set

$$\begin{aligned} \boldsymbol{z}_t &:= \boldsymbol{z}_0 + \theta_z \delta\boldsymbol{z}_1 + \cdots + \theta_z \delta\boldsymbol{z}_t \\ &= \texttt{Nonlin}^1(\boldsymbol{z}_0, \delta\boldsymbol{z}_1, \dots, \delta\boldsymbol{z}_t; \theta_z) \end{aligned}$$
Likewise, we will define  $\delta W_t^{L+1}$  so that  $W_t^{L+1} = \theta_f \widehat{W}_0^{L+1} + \theta_{L+1}(\delta W_1^{L+1} + \cdots + \delta W_t^{L+1})$ . In the program, we will not directly use  $W_t^{L+1}$  but instead use its normalized version

$$\begin{aligned} \widehat{W}_t^{L+1} &:= \widehat{W}_0^{L+1} + \theta_{L+1/f}(\delta W_1^{L+1} + \cdots + \delta W_t^{L+1}) \quad (3.10) \\ &= \texttt{Nonlin}^1(\widehat{W}_0^{L+1}, \delta W_1^{L+1}, \dots, \delta W_t^{L+1}; \theta_{L+1/f}) \quad (3.11) \end{aligned}$$
<span id="page-45-2"></span>where  $\theta_{L+1/f} = \theta_{L+1}/\theta_f$ . Mathematically,  $\widehat{W}_t^{L+1} = \theta_f^{-1} W_t^{L+1}$ .

**The Construction of (Pre)Activations** We start with  $h = h^1$ : By Eq. (3.7), we have

$$\delta\boldsymbol{h}_t := -\eta Q_t^1(d\boldsymbol{h}_{t-1} \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{\xi}^\top) \boldsymbol{\xi} = \texttt{Nonlin}^1(d\boldsymbol{h}_{t-1}; \boldsymbol{\xi}, \eta, \boldsymbol{\chi}_{t-1}).$$
For higher layers, if for brevity we write  $h = h^l$ ,  $x = x^{l-1}$ , and  $W = W^l$ , then  $h = Wx$ . By Eq. (3.6), we have, mathematically,

$$\begin{aligned} \theta_h \delta\boldsymbol{h}_t &= \theta_x W_{t-1} \delta\boldsymbol{x}_t + (W_t - W_{t-1}) \boldsymbol{x}_t \\ &= \theta_x \left( W_0 \delta\boldsymbol{x}_t + \sum_{s=1}^{t-1} (W_s - W_{s-1}) \delta\boldsymbol{x}_t \right) + (W_t - W_{t-1}) \boldsymbol{x}_t \\ &= \theta_x \left( W_0 \delta\boldsymbol{x}_t - \eta \theta_W \sum_{s=1}^{t-1} Q_{s-1}^l (d\boldsymbol{h}_{s-1} \text{Diag}(\boldsymbol{\chi}_{s-1}) \boldsymbol{x}_{s-1}^\top) \frac{\delta\boldsymbol{x}_t}{n} \right) \\ &\quad - \eta \theta_W Q_{t-1}^l (d\boldsymbol{h}_{t-1} \text{Diag}(\boldsymbol{\chi}_{t-1}) \boldsymbol{x}_{t-1}^\top) \frac{\boldsymbol{x}_t}{n}. \end{aligned}$$
<span id="page-45-1"></span><span id="page-45-0"></span>

<sup>4</sup> Formally, we can also have  $\boldsymbol{c}$  as initial scalars, but since they are fixed with  $n$ , they can be absorbed into the Nonlin that defines  $\widehat{W}_\mathcal{E}^{L+1}$ . <sup>5</sup>Here,  $\mathring{\boldsymbol{f}}_0 = 0$  if  $a_{L+1} + b_{L+1} > 1/2$ ; otherwise,  $\boldsymbol{f}_0 = \mathring{\boldsymbol{f}}_0$  is the  $\boldsymbol{c}$  we conditioned on in Eq. (3.9).

<!-- page 47 -->

Recall  $\theta_{x/h} = \theta_h^{-1} \theta_x$ ,  $\theta_{W/h} = \theta_h^{-1} \theta_W$ ,  $\theta_{Wx/h} = \theta_h^{-1} \theta_W \theta_x$ . We construct

$$\begin{aligned}\delta \mathbf{h}_t &:= \theta_{x/h} W_0 \delta \mathbf{x}_t - \eta \theta_{Wx/h} \sum_{s=1}^{t-1} Q_{s-1}^l (d\mathbf{h}_{s-1} \text{Diag}(\boldsymbol{\chi}_{s-1}) \mathbf{x}_{s-1}^\top) \frac{\delta \mathbf{x}_t}{n} \\ &\quad - \eta \theta_{W/h} Q_{t-1}^l (d\mathbf{h}_{t-1} \text{Diag}(\boldsymbol{\chi}_{t-1}) \mathbf{x}_{t-1}^\top) \frac{\mathbf{x}_t}{n} \\ &= \mathbf{Nonlin}^2(\mathbf{MAtMUL}(W_0, \delta \mathbf{x}_t), d\mathbf{h}_0, \dots, d\mathbf{h}_{t-1}; \\ &\quad \mathbf{x}_0, \dots, \mathbf{x}_{t-1}, \delta \mathbf{x}_t; \\ &\quad \eta, \theta_{x/h}, \theta_{Wx/h}, \theta_{W/h}, \boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_{t-1})\end{aligned}$$

If  $x = x^l$ ,  $h = h^l$ , then  $x = \phi(h)$ , and (using  $\theta_x = \theta_h$  (Eq. (3.1))),

<span id="page-46-1"></span>
$$\begin{aligned}\delta \mathbf{x}_t &:= \theta_h^{-1} (\phi(\mathbf{h}_{t-1} + \theta_h \delta \mathbf{h}_t) - \phi(\mathbf{h}_{t-1})) \\ &= \mathbf{Nonlin}^1(\mathbf{h}_{t-1}, \delta \mathbf{h}_t; \theta_h)\end{aligned}\tag{3.12}$$

where the function in  $\mathbf{Nonlin}^1$  is precisely the difference quotient for the function  $\phi$ .<sup>6</sup>

**The Function Outputs** We do not construct  $\mathbf{f}_t$  directly, but rather through scalars  $\delta \mathbf{f}_t = \mathbf{f}_t - \mathbf{f}_{t-1}$ , so that

$$\mathbf{f}_t := \mathbf{f}_0 + \delta \mathbf{f}_1 + \dots + \delta \mathbf{f}_t. \quad \mathbf{Nonlin}^1$$

Mathematically,  $\delta \mathbf{f}_t = \theta_{L+1} \delta W_t^{L+1\top} \mathbf{x}_t^L + W_{t-1}^{L+1\top} \theta_L \delta \mathbf{x}_t^L$ , but we shall write it slightly differently in the program:

$$\begin{aligned}\delta \mathbf{f}_t &:= \theta'_{L+1} \frac{\delta W_t^{L+1\top} \mathbf{x}_t^L}{n} + \theta'_{Lf} \frac{\widehat{W}_{t-1}^{L+1\top} \delta \mathbf{x}_t^L}{n} \\ &= \mathbf{Avg}(\mathbf{Nonlin}^1(\delta W_t^{L+1}, \mathbf{x}_t^L, \widehat{W}_{t-1}^{L+1}, \delta \mathbf{x}_t^L; \theta'_{L+1}, \theta'_{Lf}))\end{aligned}$$

where  $\theta'_{L+1} = n\theta_{L+1}$ ,  $\theta'_{Lf} = n\theta_L \theta_f$  and  $\widehat{W}_{t-1}^{L+1}$  is constructed in Eq. (3.10).

***t*th Backward Pass,**  $t \geq 1$ 

In the last layer, we construct

$$d\mathbf{x}_t^L := \widehat{W}_t^{L+1} \otimes \mathbf{1}_N. \quad \mathbf{Nonlin}^1$$

(i.e., outer product between the vector  $\widehat{W}_t^{L+1}$  and the vector  $\mathbf{1}_N$ ).

For each  $l = L, \dots, 1$  for  $dh^l$  and  $l = L, \dots, 2$  for  $dx^{l-1}$ , we also calculate

$$\begin{aligned}dh_t^l &:= d\mathbf{x}_t^l \odot \phi'(\mathbf{h}_t^l) = \mathbf{Nonlin}^1(d\mathbf{x}_t^l, \mathbf{h}_t^l) \\ d\mathbf{x}_t^{l-1} &:= W_0^{l\top} d\mathbf{h}_t^l - \eta \theta_{W^l} \sum_{s=0}^{t-1} Q_s^l (\mathbf{x}_s^{l-1} \text{Diag}(\boldsymbol{\chi}_s) d\mathbf{h}_s^{l\top}) d\mathbf{h}_t^l / n \\ &= \mathbf{Nonlin}^2(\mathbf{MAtMUL}(W_0^{l\top}, d\mathbf{h}_t^l), \mathbf{x}_0^{l-1}, \dots, \mathbf{x}_{t-1}^{l-1}; \\ &\quad d\mathbf{h}_0^l, \dots, d\mathbf{h}_{t-1}^l, d\mathbf{h}_t^l; \\ &\quad \eta, \theta_{W^l}, \boldsymbol{\chi}_0, \dots, \boldsymbol{\chi}_{t-1})\end{aligned}$$

Using Lemma 2.6.2, we define the error signal

$$\boldsymbol{\chi}_t := \varepsilon_t(\mathbf{f}_t) = \mathbf{Avg}(\mathbf{Nonlin}^1(; \mathbf{f}_t)).$$

Finally, we compute the (normalized) change in  $W^{L+1}$  after this update as in Eq. (3.5).

$$\delta W_{t+1}^{L+1} := -\eta Q_t^{L+1} (\mathbf{x}_t^L \boldsymbol{\chi}_t) = \mathbf{Nonlin}^1(\mathbf{x}_t^L; \boldsymbol{\chi}_t, \eta)$$

<span id="page-46-0"></span>

<sup>6</sup>The pseudo-Lipschitzness of  $\phi'$  assumed in Assumption 2.8.2 implies that the nonlinearity (the difference quotient function) represented by  $\mathbf{Nonlin}^1$  here is pseudo-Lipschitz, so that we can ultimately apply our Master Theorem.

<!-- page 48 -->

## 3.1.3 The Infinite-Width Limit

<span id="page-47-0"></span>In this section, we describe the kets (Definition 2.6.5) corresponding to the vectors of the program constructed above. According to the Master Theorem, each such vector  $z$  will have roughly iid coordinates distributed like  $\|z\rangle$  in the large  $n$  limit.

<span id="page-47-2"></span>Let $\mathring{\theta}_\bullet$ denote the limit of any $\theta_\bullet$ in Section 3.1.1. If pseudostability holds, then $\mathring{\theta}_\bullet$ is either 0 or 1, as one can easily verify. We can construct the kets for each vector in the program, as follows.

1. For the first forward and backward passes, we have,

$$\begin{aligned} &\|\boldsymbol{h}_0^1\rangle = \|W_0^1\rangle \boldsymbol{\xi}, \qquad \|\boldsymbol{x}_0^l\rangle = \phi(\|\boldsymbol{h}_0^l\rangle), \qquad \|\boldsymbol{h}_0^{l+1}\rangle = \|W_0^{l+1}\boldsymbol{x}_0^l\rangle, \\ &\|d\boldsymbol{x}_0^L\rangle = \|\widehat{W}_0^{L+1}\rangle \otimes \mathbf{1}_{\mathcal{M}}, \qquad \|d\boldsymbol{h}_0^l\rangle = \|d\boldsymbol{x}_0^l\rangle \odot \phi'(\|\boldsymbol{h}_0^l\rangle), \qquad \|d\boldsymbol{x}_0^{l-1}\rangle = \|W_0^{l\top} d\boldsymbol{h}_0^l\rangle \end{aligned}$$

2. For  $z \in \{x^l, h^l\}_l$ , we have

$$\|\boldsymbol{z}_t\rangle = \|\boldsymbol{z}_0\rangle + \mathring{\theta}_z \|\delta\boldsymbol{z}_1\rangle + \cdots + \mathring{\theta}_z \|\delta\boldsymbol{z}_t\rangle \quad (3.13)$$
where  $\mathring{\theta}_{x^l} = \mathring{\theta}_{h^l} = \mathbb{I}(r_{\leq l} = 0)$ .

3. For  $l \in [L]$ ,  $x = x^l$ ,  $h = h^l$ , we have  $\|\delta\boldsymbol{x}_t\rangle = \Psi(\|\boldsymbol{h}_{t-1}\rangle, \|\delta\boldsymbol{h}_t\rangle; \mathring{\theta}_h)$  where  $\Psi$  is the nonlinearity represented by [Nonlin<sup>1</sup>](#) in Eq. (3.12). If  $\mathring{\theta}_h = 0$  (e.g. if  $r_{\leq l} > 0$ ), then

$$\|\delta\boldsymbol{x}_t\rangle = \phi'(\|\boldsymbol{h}_{t-1}\rangle) \odot \|\delta\boldsymbol{h}_t\rangle. \quad (3.14)$$
Otherwise,  $\mathring{\theta}_h = 1$  (e.g. if  $r_{\leq l} = 0$ ), and

$$\|\delta\boldsymbol{x}_t\rangle = \phi(\|\boldsymbol{h}_t\rangle) - \phi(\|\boldsymbol{h}_{t-1}\rangle). \quad (3.15)$$
4. For  $h = h^1$ , we have

$$\|\delta\boldsymbol{h}_t\rangle = -\eta \overline{\|d\boldsymbol{h}_{t-1}\rangle_{\mathring{\boldsymbol{\chi}}_{t-1}} \boldsymbol{\xi}^\top} \boldsymbol{\xi}. \quad (3.16)$$
where the bar notation abbreviates  $Q_{t-1}^1$ .

5. For  $l \geq 2, h = h^l, x = x^{l-1}, W = W^l$ , we have

<span id="page-47-7"></span><span id="page-47-4"></span>
$$\begin{aligned} \|\delta\boldsymbol{h}_t\rangle &= \mathring{\theta}_{x/h} \|W_0\delta\boldsymbol{x}_t\rangle - \eta \mathring{\theta}_{Wx/h} \sum_{s=0}^{t-1} \overline{\|d\boldsymbol{h}_s\rangle_{\mathring{\boldsymbol{\chi}}_s} \langle \boldsymbol{x}_s \| \delta\boldsymbol{x}_t\rangle} \\ &\quad - \eta \mathring{\theta}_{W/h} \overline{\|d\boldsymbol{h}_{t-1}\rangle_{\mathring{\boldsymbol{\chi}}_{t-1}} \langle \boldsymbol{x}_{t-1} \| \boldsymbol{x}_t\rangle}. \end{aligned} \quad (3.17)$$

<span id="page-47-5"></span>Here, as is everywhere else, the bar notation abbreviates $Q_t^l$ where $l, t$ are the same as the super/subscripts in $\|d\boldsymbol{h}_t^l\rangle$ or $\langle d\boldsymbol{h}_t^l \|$ contained inside. Note at least one of $\mathring{\theta}_{x/h}$ and $\mathring{\theta}_{W/h}$ equals 1; the exact formulas are

<span id="page-47-6"></span>
$$\begin{aligned}\mathring{\theta}_{x/h} &= \mathbb{I}(r_l \geq r_{\leq l-1}) \\ \mathring{\theta}_{W/h} &= \mathbb{I}(r_l \leq r_{\leq l-1}) \\ \mathring{\theta}_{Wx/h} &= \mathbb{I}(r_l = 0 \ \& \ r_{\leq l-1} = 0).\end{aligned}$$

As usual, we can decompose  $\|W_0 \delta\boldsymbol{x}_t\rangle$  by [Definition 2.6.5](#).

$$\begin{aligned}\|W_0 \delta\boldsymbol{x}_t\rangle &= \|W_0 \delta\boldsymbol{x}_t \hat{\rangle} + \|W_0 \delta\boldsymbol{x}_t \dot{\rangle} \\ &= \|W_0 \delta\boldsymbol{x}_t \hat{\rangle} + \|d\boldsymbol{h}_{<t}\rangle \langle \nabla_{d\boldsymbol{h}_{<t}} \| \delta\boldsymbol{x}_t\rangle.\end{aligned}$$

where  $d\boldsymbol{h}_{<t}$  is the multi-vector  $(d\boldsymbol{h}_0, \dots, d\boldsymbol{h}_{t-1})$ . Here we simplified  $\|W_0\delta\boldsymbol{x}_t \dot{\rangle}$  because  $\|\delta\boldsymbol{x}_t\rangle$  only depends on  $d\boldsymbol{h}_{<t}$  among previous vectors.

6. For last layer weight

$$\|\delta W_t^{L+1}\rangle = -\eta \overline{\|\boldsymbol{x}_{t-1}^L\rangle \mathring{\boldsymbol{\chi}}_{t-1}} \quad (3.18)$$
(where the bar notation abbreviates  $Q_{t-1}^{L+1}$ ) and

<span id="page-47-3"></span>

$$\|\widehat{W}_t^{L+1}\rangle = \|\widehat{W}_0^{L+1}\rangle + \mathring{\theta}_{L+1/f}(\|\delta W_1^{L+1}\rangle + \cdots + \|\delta W_t^{L+1}\rangle) \quad (3.19)$$
where  $\mathring{\theta}_{L+1/f} = \mathbb{I}(b_{L+1} = c_{L+1}).^7$ 

<span id="page-47-1"></span>

<sup>7</sup>This equation here assumes  $b_{L+1} \leq c_{L+1}$  as in [Item 4](#).

<!-- page 49 -->

7. The output deltas have limits

<span id="page-48-5"></span>
$$\delta \mathring{\boldsymbol{f}}_t = \mathring{\theta}'_{L+1} \langle \delta W_t^{L+1} \| \boldsymbol{x}_t^L \rangle + \mathring{\theta}'_{Lf} \langle \widehat{W}_{t-1}^{L+1} \| \delta \boldsymbol{x}_t^L \rangle \quad (3.20)$$
where  $\mathring{\theta}'_{L+1} = \mathbb{I}(a_{L+1} + c_{L+1} = 1)$  and  $\mathring{\theta}'_{Lf} = \mathbb{I}(r + a_{L+1} + b_{L+1} = 1)$ , and

$$\mathring{\boldsymbol{f}}_t = \mathring{\boldsymbol{f}}_0 + \delta \mathring{\boldsymbol{f}}_1 + \cdots + \delta \mathring{\boldsymbol{f}}_t,$$
where  $\mathring{\boldsymbol{f}}_0 = 0$  if  $a_{L+1} + b_{L+1} > 1/2$  (Assumption 3.1.1); otherwise ( $a_{L+1} + b_{L+1} = 1/2$ ),  $\mathring{\boldsymbol{f}}_0$  equals the value (from the initial NNGP) we conditioned on (as specified in the discussion above Assumption 3.1.1).

<span id="page-48-4"></span>8. For gradients:

$$\begin{aligned} \|d\boldsymbol{x}_t^L\rangle &= \|\widehat{W}_t^{L+1}\rangle \otimes \mathbf{1}_{\mathcal{M}} \\ \|d\boldsymbol{h}_t^l\rangle &= \|d\boldsymbol{x}_t^l\rangle \odot \phi'(\|\boldsymbol{h}_t^l\rangle) \\ \|d\boldsymbol{x}_t^{l-1}\rangle &= \|W_0^{l\top} d\boldsymbol{h}_t^l\rangle - \eta \mathring{\theta}_{W^l} \sum_{s=0}^{t-1} \overline{\|\boldsymbol{x}_s^{l-1}\rangle_{\mathring{\boldsymbol{\chi}}_s} \langle d\boldsymbol{h}_s^l \| d\boldsymbol{h}_t^l \rangle} \end{aligned} \quad (3.21)$$
where  $\mathring{\theta}_{W^l} = \mathbb{I}(r_l = 0)$ .

9. Error signal

$$\mathring{\boldsymbol{\chi}}_t = \varepsilon_t(\mathring{\boldsymbol{f}}_t).$$

From this description of the infinite-width limit, it’s clear that the resulting dynamics is both faithful and stable.

<span id="page-48-2"></span>Lemma 3.1.2. Eqs. (2.25) to (2.27) imply stability and faithfulness.

<span id="page-48-0"></span>

## 3.1.4 r = 0 Implies Feature Learning

In this section, we implement Item 4(a)iii of the proof outline.

<span id="page-48-1"></span>Theorem 3.1.3. Adopt Assumption 2.8.2. Consider a parametrization satisfying Eqs. (2.25) to (2.28). 8 If r = 0, then the following are true of this parametrization:

1. not in the operator regime  
2. feature learning  
3. feature learning in the Lth layer  
4. feature kernels evolution  
5. feature kernel evolution in the Lth layer  
6. prefeature learning  
7. prefeature learning in the Lth layer  
8. prefeature kernels evolution  
9. prefeature kernel evolution in the Lth layer  
10. if there is feature learning or feature kernel evolution or prefeature learning or prefeature kernel evolution in layer l, then there is feature learning and feature kernel evolution and prefeature learning and prefeature kernel evolution in layers l, . . . , L.

*Proof.* WLOG, assume  $\mathcal{M} = 1$  where the sole input is nonzero; our construction will work obviously for general  $\mathcal{M}$  by masking the error signal  $\varepsilon_t$ . Correspondingly, we use notation  $h^l$  instead of  $\mathbf{h}^l$ , etc.

<span id="page-48-3"></span>8 For reader’s convenience, these equations are resp. the proposed conditions for stability at init, faithful at init, stable and faithful throughout training, and nontriviality.

<!-- page 50 -->

**Outline** We will show that as learning rate  $\eta \rightarrow \infty$ ,  $\langle h_1^l \| h_1^l \rangle, \langle x_1^l \| x_1^l \rangle \rightarrow \infty$ , so that  $\langle h_1^l \| h_1^l \rangle \neq \langle h_0^l \| h_0^l \rangle$  and  $\langle x_1^l \| x_1^l \rangle \neq \langle x_0^l \| x_0^l \rangle$  for sufficiently large  $\eta$ . This would imply (pre)feature kernel evolution and (pre)feature learning of the parametrization. In addition, we will show that  $\mathring{f}_1$  (output of function after 1 step of update) asympotically grows like  $\eta^s$  for some  $s > 0$ . If  $s \neq 1$ , then the dynamics cannot satisfy the the operator equation Eq. (2.29), which is linear in  $\eta$ . If  $s = 1$ , then we can calculate that  $\lim_{\eta \rightarrow \infty} \eta^{-1} \mathring{f}_1 \neq \partial_\eta \mathring{f}_1|_{\eta=0}$ , so that the update is not perfectly linear in  $\eta$ , violating Eq. (2.29), so we are not in the operator regime. The other claims will also naturally follow over the course of the proof.

The general reasoning is that, when  $\eta$  is large, by the asymptotic homogeneity of  $\phi$  (Assumption 2.8.2(3)),  $\|h_1^l\rangle$  should roughly be of order  $\eta^{1+\delta+\cdots+\delta^j}$  where  $j$  is the number of  $\ell \leq l$  with  $r_l = 0$ , and the order of  $\|x_1^l\rangle$  is the  $\delta$ th power of that. This would show  $\langle x_1^l \| x_1^l \rangle \rightarrow \infty$ . Some further calculation shows that  $f_1$  is of the same order as  $\|x_1^l\rangle$  or  $\eta$  more than that. This would violate the operator equation Eq. (2.29) either because  $\mathring{f}_1$  does not scale linearly in  $\eta$  or because it's not perfectly linear in  $\eta$ .

This reasoning should work for “generic” activations. However, for concreteness, we impose the conditions of Assumption 2.8.2 to be able to easily prove that certain pathological behavior cannot happen where certain inner products vanish, such as  $\langle x_0^l \| x_1^l \rangle$ , allowing this reasoning to become rigorous.

**Proof of theorem** Let  $s_k = 1 + \delta + \cdots + \delta^{k-1}$  with convention  $s_0 = 0$ . Let  $e_l = s_\sigma$ , where  $\sigma = \sum_{\ell=1}^l \mathbb{I}(r_\ell = 0)$  is the partial count of how many  $r_l$ s are zero up to layer  $l$ . Because  $r = \min_l r_l = 0$ ,  $e_l > 0$  for some  $l$  and is nondecreasing.

Define  $\|\tilde{h}_1^l\rangle \stackrel{\text{def}}{=} \lim_{\eta \rightarrow \infty} \|x_1^l\rangle / \eta^{e_l}$  and  $\|\tilde{x}_1^l\rangle \stackrel{\text{def}}{=} \lim_{\eta \rightarrow \infty} \|x_1^l\rangle / \eta^{e_l \delta}$ . Design  $\varepsilon_0$  so that  $\mathring{\chi}_0 = -1$ . Then we can see that

$$\forall l \in [0, L-1], \ \|\tilde{h}_1^{l+1}\rangle = \begin{cases} \overline{\|dh_0^l\rangle \langle x_0^l \|} \tilde{x}_1^l\rangle & \text{if } r_{l+1} = 0 \\ \|W_0^l \tilde{x}_1^l\rangle & \text{otherwise} \end{cases}$$

$$\forall l \in [1, L], \ \|\tilde{x}_1^l\rangle = \begin{cases} \text{relu}^\delta(\|\tilde{h}_1^l\rangle) & \text{if } r_l = 0 \\ \phi(\|\tilde{h}_1^l\rangle) & \text{else if } r_\ell > 0 \text{ for all } \ell \leq l \\ \text{relu}^\delta(\|\tilde{h}_1^l\rangle) & \text{otherwise} \end{cases}$$

**(Pre)Feature kernel evolution** Using this formula and the lemmas above, we can perform an easy induction to see that 1)  $\|\tilde{x}_1^l\rangle \geq 0$  and is greater than 0 with nonzero probability, and 2)  $\langle \tilde{h}_1^l \| h_0^l \rangle \geq 0$  for all  $l$ .

This already implies that  $\|x_1^L\rangle$  scales like  $\eta^{e_L \delta}$  and  $\|h_1^L\rangle$  scales like  $\eta^{e_L}$  in  $\eta$ , so the (pre)feature kernel evolves.

**Output scaling; violation of the operator equation** By Eq. (2.28), either  $a_{L+1} + c_{L+1} = 1$  (last update is maximal) or  $a_{L+1} + b_{L+1} + r = 1$  (last layer initialization is maximal).

If the last layer update is maximal, then its contribution to the output has the property

$$\lim_{\eta \rightarrow \infty} \eta^{-(e_L \delta + 1)} \langle \widehat{W}_1^{L+1} - \widehat{W}_0^{L+1} \| x_1^L \rangle = \langle x_0^L \| \tilde{x}_1^L \rangle > 0$$

by [Lemma 3.1.5](#) (and the fact that  $\text{relu}^\delta$  and  $\phi$  both preserve positivity). This means that the contribution scales like  $\eta^{e_L \delta + 1}$  in  $\eta$ .

If the last layer initialization is maximal, then its contribution to the output has the property

$$\lim_{\eta \rightarrow \infty} \eta^{-e_L \delta} \langle \widehat{W}_0^{L+1} \| x_1^L \rangle = \langle \widehat{W}_0^{L+1} \| \tilde{x}_1^L \rangle > 0$$

by Stein's lemma and [Lemma 3.1.5](#). This means the contribution scales like  $\eta^{e_L \delta}$  in  $\eta$ .<sup>9</sup>

<span id="page-49-0"></span>

<sup>9</sup>An important role of [Assumption 2.8.2](#) is to prevent pathological cases where the above expectations vanish.

<!-- page 51 -->

Thus, the output of the function scales either like  $\eta^{e_L \delta + 1}$  or  $\eta^{e_L \delta}$ . This means that, if the last layer update is maximal or  $\delta$  is not among the discrete set of values where  $e_L \delta = 1$ , then  $\mathring{f}_1$  does not scale linearly in  $\eta$ .

If the last layer update is not maximal and  $\delta$  takes one of such values (such as  $\delta = 1$  when  $r_l = 0$  for exactly one  $l$ ), then one can calculate

$$\langle \widehat{W}_0^{L+1} \| \tilde{x}_1^L \rangle \neq \partial_\eta \langle \widehat{W}_0^{L+1} \| x_1^L \rangle|_{\eta=0}. \quad (3.22)$$

which means that  $\mathring{f}_1$  is not perfectly linear in  $\eta$ .

In either case, Eq. (2.29) cannot be satisfied.  $\square$ 

The above proof (especially the section on “Output scaling”) in fact also yields the following.

**Theorem 3.1.4.** *If Eq. (2.28) is not satisfied in Theorem 3.1.3 (but  $r$  is still 0), then the parametrization is trivial.*

### Helper Lemmas

The significance of the positivity and sign preservation properties in Assumption 2.8.2 is that they allow us to apply the following lemmas in our reasoning.

<span id="page-50-1"></span>**Lemma 3.1.5.** *If  $F, G : \mathbb{R} \rightarrow \mathbb{R}$  preserve positivity and are nonnegative,<sup>10</sup> then*

$$\mathbb{E} F(X) G(Y) > 0$$

for any nonzero random variables  $X, Y$  with  $\mathbb{E} XY \geq 0$ .

*Proof.* Obviously,  $\mathbb{E} XY \geq 0$  implies there is nonzero probability that both  $X$  and  $Y$ , and thus  $F(X)$  and  $G(Y)$  are positive. Since  $F$  and  $G$  are nonnegative, the conclusion follows.  $\square$ 

**Lemma 3.1.6.** *Let  $X, Y \in \mathbb{R}$  be nonnegative random variables. Suppose  $Q$  preserves sign. Then the function  $F : \mathbb{R} \rightarrow \mathbb{R}$  defined by*

$$F(\mathbf{z}) \stackrel{\text{def}}{=} \mathbb{E} Q(\mathbf{z} X) Y$$

is identically 0 if  $\mathbb{E} XY = 0$ , but otherwise satisfies

$$\text{sign} F(\mathbf{z}) = \text{sign} \mathbf{z}, \forall \mathbf{z} \in \mathbb{R}.$$

Again, here sign takes value in  $\{-1, 0, 1\}$ .

In the language of kets, this implies: For nonnegative kets  $\|x\rangle, \|y\rangle$  and any ket  $\|z\rangle$ ,

$$F(\|z\rangle) \stackrel{\text{def}}{=} Q(\|z\rangle) \langle x\| \|y\rangle$$

is 0 almost surely if  $\langle x\| y \rangle = 0$  but otherwise satisfies

$$\text{sign} F(\|z\rangle) = \text{sign} \|z\rangle$$

*Proof.* If  $\mathbb{E} XY = 0$ , then  $XY$  is almost surely 0 because  $X$  and  $Y$  are nonnegative. Then  $Q(\mathbf{z} X) Y$  is almost surely 0 because  $Q$  preserves sign. So its expectation is 0, hence  $F$  is identically 0.

Otherwise,  $\mathbb{E} XY > 0$  and there is nonzero probability that  $X$  and  $Y$  are both positive. In this event,  $Q(\mathbf{z} X) Y$  has the same sign as  $\mathbf{z}$ ; otherwise  $Q(\mathbf{z} X) Y = 0$ . Taking average, we see that  $\text{sign} F(\mathbf{z}) = \text{sign} \mathbf{z}$  as desired.  $\square$ 

<span id="page-50-0"></span>

## 3.2 Proof of Maximal Update Limit

In  $\mu$ P (Definition 2.5.1), all of the  $\mathring{\theta}$ s in Section 3.1.3 will equal 1. Some straightforward simplifications then lead to Theorem 2.5.2 for the shallow case and Theorem 2.7.1 for the deep case. (We made some simplification in notation as well:  $w_t^{L+1}$  in Theorem 2.7.1 corresponds to  $\widehat{W}_t^{L+1}$  in Section 3.1.3 and  $w_t^1$  in Theorem 2.7.1 corresponds to  $W_t^1$  in Section 3.1.3)

<span id="page-50-2"></span>

<sup>10</sup>Obviously  $F, G$  need to be measurable for the expectation to make sense but let's not get too pedantic; rather all functions in this paper are measurable by default.

<!-- page 52 -->

<span id="page-51-0"></span>

### 3.3 Proof of Neural Tangent Limit

In this section, we prove [Theorem 2.4.7](#) by specializing the limit formula in [Section 3.1.3](#) above for general abcd-parametrizations.

In NTP ([Definition 2.4.1](#)), all  $r_l$  equal  $1/2$  ([Eq. \(2.23\)](#)). In particular, from [Eq. \(3.13\)](#), we see that

$$\|\mathbf{x}_t^l\} = \|\mathbf{x}_0^l\}, \quad \|\mathbf{h}_t^l\} = \|\mathbf{h}_0^l\}$$

for all  $l$  and all  $t$ . Likewise, from [Eq. \(3.19\)](#), we see that

$$\|\widehat{W}_t^{L+1}\} = \|\widehat{W}_0^{L+1}\}$$

and from [Eq. \(3.21\)](#), that

$$\begin{aligned} \|d\mathbf{x}_t^L\} &= \|\widehat{W}_t^{L+1}\} \otimes \mathbf{1}_{\mathcal{M}} \\ \|d\mathbf{h}_t^l\} &= \|d\mathbf{x}_t^l\} \odot \phi'(\|\mathbf{h}_t^l\}) \\ \|d\mathbf{x}_t^{l-1}\} &= \|W_0^{l\top} d\mathbf{h}_t^l\} \end{aligned}$$

so that, inductively,

<span id="page-51-2"></span>
$$\|d\mathbf{x}_t^l\} = \|d\mathbf{x}_0^l\}, \quad \|d\mathbf{h}_t^l\} = \|d\mathbf{h}_0^l\}$$

for all  $l$  and all  $t$ . These consequences justify the notational decision to drop the  $t$  subscript in [Section 2.4](#). We now adopt this notation as well in the rest of this section. However, note that  $\delta \mathring{f}_t$ ,  $\delta W_t^{L+1}$ ,  $\delta \mathbf{h}_t^l$ , and  $\delta \mathbf{x}_t^l$  still vary with  $t$ .

In addition, plugging in the NTP values of abcd to [Eqs. \(3.14\)](#), (3.20) and (3.17) gives

$$\|\delta \mathbf{x}_t^l\} = \phi'(\|\mathbf{h}_t^l\}) \odot \|\delta \mathbf{h}_t^l\}. \quad (3.23)$$

$$\|\delta \mathbf{h}_t^l\} = \|W_0 \delta \mathbf{x}_t^{l-1}\} - \eta \overline{\|d\mathbf{h}_t^l\}_{\mathring{\boldsymbol{\chi}}_{t-1}} \langle \mathbf{x}^{l-1} \| \mathbf{x}^{l-1}} \} \quad (3.24)$$

$$\delta \mathring{\mathbf{f}}_t = \langle \delta W_t^{L+1} \| \mathbf{x}^L \} + \langle \widehat{W}^{L+1} \| \delta \mathbf{x}_t^L \} \quad (3.25)$$

To show [Theorem 2.4.7](#), we need to calculate  $\delta \mathring{\mathbf{f}}_t$  and show it equals  $-\eta \mathcal{K}_Q(\mathring{\boldsymbol{\chi}}_{t-1})$ .

There are two contributions to  $\delta \mathring{\mathbf{f}}_t$  from [Eq. \(3.25\)](#). We first calculate the former. By [Eq. \(3.18\)](#),

<span id="page-51-1"></span>
$$\begin{aligned} \langle \delta W_t^{L+1} \| \mathbf{x}_t^L \} &= -\eta \overline{\mathring{\boldsymbol{\chi}}_{t-1}^\top \langle \mathbf{x}_{t-1}^L \| \mathbf{x}_t^L \}} \\ &= -\eta \overline{\mathring{\boldsymbol{\chi}}_{t-1}^\top \langle \mathbf{x}^L \| \mathbf{x}^L \}} \end{aligned} \quad (3.26)$$

(where the bar notation abbreviates  $Q_{t-1}^{L+1}$ ) which matches with the output weight contribution from [Eq. \(2.8\)](#).

To calculate the latter term from [Eq. \(3.25\)](#), we employ the following lemma.

<span id="page-51-3"></span>**Lemma 3.3.1.** *For any  $l \in [2, L]$ ,*

$$\langle d\mathbf{h}^l \| \delta \mathbf{h}_t^l \} = \langle d\mathbf{h}^{L-1} \| \delta \mathbf{h}_t^{L-1} \} - \eta \langle d\mathbf{h}^l \| \overline{d\mathbf{h}^l} _{\mathring{\boldsymbol{\chi}}_{t-1}} \langle \mathbf{x}^{l-1} \| \mathbf{x}^{l-1} \}.$$

*For  $l = 1$ , we have*

$$\langle d\mathbf{h}^1 \| \delta \mathbf{h}_t^1 \} = -\eta \langle d\mathbf{h}^1 \| \overline{d\mathbf{h}^1} _{\mathring{\boldsymbol{\chi}}_{t-1}} \xi^\top \xi.$$

*Proof.* For  $l = 1$ , this follows trivially from [Eq. \(3.16\)](#). For  $l \in [2, L]$ , by [Eq. \(3.24\)](#),

$$\langle d\mathbf{h}^l \| \delta \mathbf{h}_t^l \} = \langle d\mathbf{h}^l \| W_0^l \delta \mathbf{x}_t^{l-1} \} - \eta \langle d\mathbf{h}^l \| \overline{d\mathbf{h}^l} _{\mathring{\boldsymbol{\chi}}_{t-1}} \langle \mathbf{x}^{l-1} \| \mathbf{x}^{l-1} \}.$$

So it remains to show  $\langle d\mathbf{h}^l \| W_0^l \delta \mathbf{x}_t^{l-1} \} = \langle d\mathbf{h}^{l-1} \| \delta \mathbf{h}_t^{l-1} \}$ . But applying [Lemma 4.8.3](#),

$$\begin{aligned} \langle d\mathbf{h}^l \| W_0^l \delta \mathbf{x}_t^{l-1} \} &= \langle W_0^{l\top} d\mathbf{h}^l \| \delta \mathbf{x}_t^{l-1} \} = \langle d\mathbf{x}^{l-1} \| \delta \mathbf{x}_t^{l-1} \} \\ &= \langle d\mathbf{x}^{l-1} \| \phi'(\mathbf{h}^{l-1}) \odot \delta \mathbf{h}_t^{l-1} \} \\ &= \langle d\mathbf{x}^{l-1} \odot \phi'(\mathbf{h}^{l-1}) \| \delta \mathbf{h}_t^{l-1} \} \\ &= \langle d\mathbf{h}^{l-1} \| \delta \mathbf{h}_t^{l-1} \} \end{aligned}$$

as desired.  $\square$ 

<!-- page 53 -->

Then the latter term from Eq. (3.25) is

$$\langle \widehat{W}^{L+1} \| \delta \mathbf{x}_t^L \rangle = \langle \widehat{W}^{L+1} \| \phi'(\mathbf{h}^L) \odot \delta \mathbf{h}_t^L \rangle = \langle \widehat{W}^{L+1} \odot \phi'(\mathbf{h}^L) \| \delta \mathbf{h}_t^L \rangle = \text{Diag} \langle d \mathbf{h}^L \| \delta \mathbf{h}_t^L \rangle$$
which, by Eq. (3.26) and a trivial induction with Lemma 3.3.1, gives

$$\delta \mathring{\mathbf{f}}_t = -\eta \mathcal{K}_Q(\mathring{\mathbf{x}}_{t-1}) = -\eta \mathcal{K}_Q(\varepsilon_{t-1}(\mathring{\mathbf{f}}_{t-1}))$$
as desired.

<!-- page 54 -->

<span id="page-53-0"></span>

# Chapter 4

## Proof of Master Theorem

To prove our main foundational theorem [Theorem 2.6.10](#), we had an editorial choice: we could bash our way to a proof by repeating (over and over again) *analytical* arguments involving the likes of Holder and Cauchy-Schwarz, or we could encapsulate them into neat objects with neat properties that then make the underlying *algebraic* structure more transparent. Even though the writing is more arduous, we chose the latter way, because of this transparency and because it builds a more extensible foundation for future work.<sup>1</sup> The drawback is perhaps that there can be many long sections building up the underlying structures before the payoff — but that’s the choice we made, and the reader is stuck with it, for better (hopefully) or worse.

<span id="page-53-1"></span>

### 4.1 Basic Tools

Here we just record some basic lemmas that we would use frequently. The reader can skip this on first read and come back when necessary.

<span id="page-53-5"></span>**Lemma 4.1.1.** *For an integer  $m$ , and complex numbers  $a_i \in \mathbb{C}$ ,  $i \in [k]$ ,*

$$\left| \sum_{i=1}^k a_i \right|^m \leq k^{m-1} \sum_{i=1}^k |a_i|^m.$$

*Proof.* Expand the power in the LHS using the multinomial theorem, apply AM-GM to each summand, and finally aggregate using triangle inequality.  $\square$ 

<span id="page-53-3"></span>**Lemma 4.1.2.** *Let  $\{X_n\}_{n \geq 1}$  be a sequence of random variables with zero mean. If for some  $p \in \mathbb{N}$  and for all  $n$ ,  $\mathbb{E} X_n^{2p} \leq cn^{-1-\lambda}$ , for some  $\lambda > 0$ , then  $X_n \rightarrow 0$  almost surely.*

*Proof.* By Markov’s inequality, for any  $\epsilon > 0$ ,

$$\Pr(|X_n| > \epsilon) = \Pr(X_n^{2p} > \epsilon^{2p}) \leq \mathbb{E} X_n^{2p} / \epsilon^{2p} \leq cn^{-1-\lambda} / \epsilon^{2p}$$

$$\sum_n \Pr(|X_n| > \epsilon) \leq \sum_n cn^{-1-\lambda} / \epsilon^{2p} < \infty.$$

By Borel-Cantelli Lemma, almost surely,  $|X_n| \leq \epsilon$  for all large  $n$ . Then, if we pick a sequence  $\{\epsilon_k > 0\}_k$  converging to 0, we have that, almost surely, for each  $k$ ,  $|X_n| \leq \epsilon_k$  for large enough  $n —$  i.e. almost surely,  $X_n \rightarrow 0$ .  $\square$ 

<span id="page-53-4"></span>**Lemma 4.1.3.** *Let  $x \in \mathbb{R}^n$  be a random vector with iid components such that  $\mathbb{E} x_1 = 0$  and  $\mathbb{E} |x_1|^p < \infty$  for all integer  $p \geq 1$ . Then there exist constants  $C_p$ , independent of  $n$ , for all  $p \geq 1$  such that  $S \stackrel{\text{def}}{=} \frac{1}{\sqrt{n}} \sum_{\alpha=1}^n x_\alpha$  satisfies*

$$\mathbb{E} |S|^p < C_p, \quad \forall p \geq 1.$$

<span id="page-53-2"></span>

<sup>1</sup>*extensible* in the sense that properties can be used as black-boxes for more advanced theorems. This is definitely a more *algebraic* style, compared to analysts who tend to open black boxes and constantly tweak the insides.

<!-- page 55 -->

<span id="page-54-1"></span>![](../../figures/TENSOR_PROGRAMS_IVB_ADAPTIVE_OPTIMIZATION_IN_THE_INFINITE-WIDTH_LIMIT/_page_54_Diagram_482.jpeg)

**Figure 4.1: A graphical illustration of Baranyai's Theorem for  $n = 8, r = 2$ .** Here  $G_2^8$  is just the usual complete graph on 8 vertices. A *perfect matching* here reduces to the usual meaning on graphs: a set of 4 edges that covers all 8 vertices. Every edge above is colored, and for each color, the edges with that color form a perfect matching. *Image source:* [wikipedia.org](https://wikipedia.org)

*Furthermore,  $C_p$  can be taken to be  $P_p(\nu_1, \nu_2, \dots, \nu_p)$  where*

- •  $\nu_k$  is an upper bound on the signed  $k$ th moment  $\mathbb{E} x_1^k$  of  $x_1$
- •  $P_p$  is a polynomial that depends only on  $p$ .

*Proof.* See [12, prop H.2]. □

<span id="page-54-0"></span>

#### 4.1.1 Review of Moore-Penrose Pseudo-Inverse

We recall Moore-Penrose pseudo-inverse and some properties of it.

**Definition 4.1.4.** For  $A \in \mathbb{R}^{n \times m}$ , a pseudo-inverse of  $A$  is defined as a matrix  $A^+ \in \mathbb{R}^{m \times n}$  that satisfies all of the following criteria

$$AA^+A = A, \quad A^+AA^+ = A^+, \quad (AA^+)^\top = AA^+, \quad (A^+A)^\top = A^+A.$$

The following facts are standard.

- • If  $A$  has real entries, then so does  $A^+$ .
- • The pseudo-inverse always exists and is unique.
- • When  $A$  is invertible,  $A^+ = A^{-1}$ .
- •  $(A^\top)^+ = (A^+)^\top$ , which we denote as  $A^{+\top}$ .
- •  $A^+ = (A^\top A)^+ A^\top = A^\top (AA^\top)^+$ .
- •  $AA^+$  is the orthogonal projector to the column space of  $A$ ;  $I - A^+A$  is the orthogonal projector to the null space of  $A$ .
- • If  $A$  has singular value decomposition  $A = U\Lambda V$  where  $U$  and  $V$  are orthogonal and  $\Lambda$  has the singular values on its diagonal, then  $A^+ = V^\top \Lambda^+ U^\top$  where  $\Lambda^+$  inverts all nonzero entries of  $\Lambda$ .
- • For any collection of vectors  $\{v_i\}_{i=1}^n$  in a Hilbert space,  $w \mapsto \sum_{i,j=1}^n v_i (\Sigma^+)_{ij} \langle v_j, w \rangle$ , where  $\Sigma_{ij} = \langle v_i, v_j \rangle$ , is the projection operator to the linear span of  $\{v_i\}_{i=1}^n$ .

<!-- page 56 -->

<span id="page-55-0"></span>

## 4.1.2 Baranyai’s Theorem

*The complete hypergraph  $G_r^n$  is a hypergraph containing  $n$  vertices in which every subset of  $r$  vertices forms a hyperedge. A perfect matching of it is a set of  $n/r$  hyperedges that (thought of as subsets of vertices) partitions the vertices of  $G_r^n$ .*

<span id="page-55-4"></span>Theorem 4.1.5 (Baranyai’s Theorem). Suppose integer r divides integer n. The collection of all n r  hyperedges in Gn r can be partitioned into n r  r n perfect matchings.

See **Fig. 4.1** for a graphical illustration. The hyperedges of  $G_r^n$  are just the  $r$ -element subsets of  $[n]$ .

A version of Baranyai’s Theorem also holds for ordered r-element subsets, i.e., length-r sequences of distinct elements of [n].

<span id="page-55-5"></span>**Theorem 4.1.6 (Ordered Baranyai's Theorem).** *Suppose integer  $r$  divides integer  $n$ . The collection of all  $n(n-1) \cdots (n-r+1)$  length- $r$  sequences of distinct elements of  $[n]$  can be partitioned into  $r(n-1) \cdots (n-r+1)$  perfect matchings.*

The proof follows from Theorem 4.1.5 and symmetrization.

<span id="page-55-1"></span>

## 4.2 Basic Objects and Operations

In this section, we define the basic objects and operations on them recurring in our quest to understand Tensor Programs. In the next, we describe their properties.

<span id="page-55-2"></span>

## 4.2.1 Fixed-Dimensional Random Variables and Vectors

**Notation** We will predominantly consider sequences of random objects indexed by an integer  $n$  (see Section 4.2.2 below). In this context, to emphasize objects that do not vary with  $n$ , we will use uppercase letters like  $X, Y, \dots$  for scalar random variables and their bolded versions  $\mathbf{X}, \mathbf{Y}, \dots$  for random vectors, matrices, or tensors. The latter will have components denoted by superscripts, e.g.,  $\mathbf{X} = (X^1, \dots, X^k)$  if  $\mathbf{X} \in \mathbb{R}^k$ .

<span id="page-55-3"></span>

## 4.2.2 Space of Random Sequences

Prior papers in the Tensor Programs series often talk about objects like scalars, vectors, and matrices whose size varies with a global notion of “width” denoted n. Formally, each such object is a sequence (of scalars, vectors, or matrices) in n, but to be intuitive, these works downplay this sequence aspect (for example, by suppressing the dependence on n notationally).

However, here we need to talk about more complex high order tensors who can contain both dimensions that scale with  $n$  and those that do not. In addition, we will formulate a notion of “vanishing” tensors that is really an asymptotic property as  $n \rightarrow \infty$  rather than a nonasymptotic one; this notion turns out to interact cleanly with typical operations like pseudo-Lipschitz nonlinearities that is involved in Tensor Programs. As such, for these reasons, we will be explicit that the objects we play with here are sequences in  $n$ :

**Definition 4.2.1.** For any integer  $s \geq 0$ , denote by  $\mathcal{S}^s$  the set of all random sequences  $x$  of order- $s$  tensors with dimensions  $n \times n \times \cdots \times n$  (i.e., sequences  $x$  with  $x(n) \in {}^s \otimes^s \mathbb{R}^n$  for all  $n = 1, 2, \dots$ ).

We call the objects in  $\mathcal{S}^0$ ,  $\mathcal{S}^1$ ,  $\mathcal{S}^2$  respectively *n-scalars*, *n-vectors*, and *n-matrices*. For general  $s$ , we call the objects in  $\mathcal{S}^s n\text{-tensors}$ . Often, we will drop the prefix “ $n$ ” when the context is clear.

So, for example,  $\mathcal{S}^0$  contains all infinite sequences of scalar random variables, and  $\mathcal{S}^1$  contains all infinite sequences of random vectors of linearly increasing size.

**Notation** We will use Greek letters  $\alpha, \beta, \dots$  (with values in  $[n]$ ) to denote indices of an  $n$ -tensor. For higher order  $n$ -tensors in  $\mathcal{S}^s$ , we also use their bolded counterparts  $\alpha, \beta, \dots$  (with values in  $[n]^s$ ) to denote multi-indices, where (for example)  $\alpha$  is understood to have components  $\alpha = (\alpha_1, \dots, \alpha_s)$ . For example, if  $x \in \mathcal{S}^s$ , then  $x(n)$  has entries  $\{x(n)_{\alpha_1 \dots \alpha_s} : \alpha_1, \dots, \alpha_s \in [n]\} = \{x(n)_{\alpha} : \alpha \in [n]^s\}$ . We can also mix single indices and multi-indices, e.g.,  $\{x(n)_{\alpha\beta} : \alpha \in [n], \beta \in [n]^{s-1}\}$ .

<!-- page 57 -->

As in prior works, even though we will work with sequences of tensors  $(x(n))_{n \geq 1}$ , we will suppress the dependence on  $n$  notationally and talk about  $x$  as if it's a fixed tensor. So, for example, for an  $n$ -matrix  $x$ ,  $x_{\alpha\beta}$  refers to the entry  $x(n)_{\alpha\beta}$  where the  $n$  is from context.

<span id="page-56-0"></span>

## 4.2.3 Multi-Tensors

In many results we shall discuss, we often talk about lists of  $n$ -tensors, e.g.,  $x^1, \dots, x^k \in \mathcal{S}^s$  Going forward, it will be helpful to think of such lists as (a sequence of) a single tensor of shape  $n \times n \times \dots \times n \times k$  (or other arrangements of dimensions, as discussed below) for each  $n$ . We generalize this further in the following definition.

<span id="page-56-2"></span>**Definition 4.2.2** (Multi-Tensors). For any integers  $s \geq 0$  and  $k \geq 0$ , let  $\mathcal{S}^s \otimes \mathbb{R}^k$  denote the set of all random sequences (in  $n$ ) of tensors of shape  $n \times \cdots \times n \times k$ .

In general, suppose  $\mathcal{V} = \mathbb{R}^{k_1 \times \cdots \times k_r}$ . Then  $\mathcal{S}^s \otimes \mathcal{V}$  denotes the same but for shape  $\underbrace{n \times \cdots \times n}_s \times k_1 \times \cdots \times k_r$ . We shall call any element of such a space a *multi-tensor*. When  $s = 0, 1, 2$ , we also call such elements *multi-scalar*, *multi-vector*, and *multi-matrix* respectively.

Intuitively,  $\mathcal{S}^s$  can be read as  $\otimes^s \mathbb{R}^n$ , so that  $\mathcal{S}^s \otimes \mathbb{R}^{k_1 \times \cdots \times k_r}$  can be read as  $\mathbb{R}^n \otimes \cdots \otimes \mathbb{R}^n \otimes \mathbb{R}^{k_1 \times \cdots \times k_r} \cong \mathbb{R}^n \otimes \cdots \otimes \mathbb{R}^n \otimes \mathbb{R}^{k_1} \otimes \cdots \otimes \mathbb{R}^{k_r}$ , which makes the tensor shapes more apparent.

More abstractly, we can let  $\mathcal{V}$  be any finite-dimensional Euclidean space, in which case  $\mathcal{S}^s \otimes \mathcal{V}$  is the space of sequences of tensors with shape  $\underbrace{n \times \cdots \times n}_s$ , taking values in  $\mathcal{V}$ . However, in this work, we will primarily concern ourselves with the  $\mathcal{V}$  being tensor spaces as in [Definition 4.2.2](#).

Definition 4.2.3. In this work, by Euclidean space we mean any finite-dimensional real vector space.

We will use notation V and its cousins to denote such spaces.

In this abstraction, we will also talk about nonlinearities that map between Euclidean spaces (e.g.  $\psi : \mathcal{V} \rightarrow \mathcal{V}'$ ), generalizing the scalar functions (e.g.,  $\psi : \mathbb{R}^k \rightarrow \mathbb{R}$ ) typical of prior works. This generality allows us to compose nonlinearities more naturally, which simplifies our presentation conceptually and our proofs technically.

**Notation** We will always use lower case letters  $x, y, z, \dots$  to denote  $n$ -tensors (i.e., elements of  $\mathcal{S}^\bullet$ ).

On the other hand, we will always use their bolded counterparts x, y, z, . . . to denote multi-tensors (i.e., elements of S • ⊗ V).

We think of a multi-tensor as a (fixed-size) tuple of  $n$ -tensors: for example,  $\mathbf{x} \in \mathcal{S}^s \otimes \mathbb{R}^k$  is thought of as a tuple  $(x^1, \dots, x^k)$  of  $n$ -tensors  $x^i \in \mathcal{S}^s$ . As in this example, we will always use letters  $i, j, k, \dots$  in superscript for “constant-sized” indices (corresponding to  $\mathbb{R}^k$  in the example) to distinguish from the Greek letters  $\alpha, \beta, \dots$  in subscript for the “ $n$ -sized” indices. This is consistent with the notation in [Section 4.2.1](#) for fixed-dimensional objects. So  $\mathbf{x}$  here has elements  $\{x_\alpha^i : \alpha \in [n]^s \text{ and } i \in [k]\}$ . In particular, for any  $\alpha \in [n]^s$ ,  $\mathbf{x}_\alpha = \{x_\alpha^i\}_i \in \mathbb{R}^k$ ; for any  $i \in [k]$ ,  $x^i = \{x_\alpha^i\}_\alpha \in \mathcal{S}^s$ . Note that when we pick the  $i$ th component  $x^i$  of  $\mathbf{x}$ , the letter  $x$  is not bolded.

In contrast, we will need to talk about a list of multi-tensors as well,  $x^1, \dots, x^r$ , where we use the superscript letters  $r, s, t, \dots$  to denote the indices of this list. Each multi-tensor has components  $x^t = \{x^{ti}\}_i = \{x_{\alpha}^{ti}\}_{i, \alpha} = \{x_{\alpha}^t\}_{\alpha}$ . Again, notationally, notice that  $x^t$  means a multi-tensor in a sequence, but  $x^i$  means the  $i$ th component of multi-tensor  $x$ .

<span id="page-56-1"></span>

## 4.2.4 Constant Tensors

<span id="page-56-3"></span>**Definition 4.2.4** (Notation for constant sequences). Often we will need to talk about some sequence (in  $n$ ) that equals a fixed value, say  $\vartheta$ , for all  $n$ . Then we shall denote this sequence by  $\vartheta$  as well, which should not cause confusion in our contexts.

<!-- page 58 -->

<span id="page-57-0"></span>

## 4.2.5 IID Tensors

<span id="page-57-5"></span>**Definition 4.2.5.** Let  $X$  be any random object. Then  $X^{\mathbb{1}}, X^{\mathbb{2}}, \dots$  denote iid copies of  $X$ :  $X^{\mathbb{2}} \stackrel{d}{=} X$  for all  $i$  and  $X, X^{\mathbb{1}}, X^{\mathbb{2}}, \dots$  are mutually independent. If  $Y$  is another random object, then  $Y^{\mathbb{1}}, Y^{\mathbb{2}}, \dots$  are iid copies of  $Y$  that furthermore satisfy  $(X^{\mathbb{2}}, Y^{\mathbb{2}}) \stackrel{d}{=} (X, Y)$  for each  $i$ .

In other words, the collection of all objects with superscript i forms an “isomorphic world” to the collection with superscript j . We will always use the above notation when we want to make a “constant number” (wrt n) of iid copies (except in Definition 4.2.6 below). However, we will also at times need to make n (or powers of n) iid copies, for which we use the following notation instead. We first give the general but abstract definition before substantiating it with examples.

<span id="page-57-3"></span>**Definition 4.2.6.** For every integer  $s \geq 0$ , We define the *iid operator*

$$\text{iid} : \mathcal{S}^s \otimes \mathcal{V} \rightarrow \mathcal{S}^{s+1} \otimes \mathcal{V}$$
as follows. If  $\mathbf{x} \in \mathcal{S}^s \otimes \mathcal{V}$ , then  $\text{iid}(\mathbf{x}) \in \mathcal{S}^{s+1} \otimes \mathcal{V}$  is the multi-tensor satisfying, for any  $\alpha \in [n]$ ,

$$\text{iid}(\mathbf{x})(n)_\alpha = \mathbf{x}^{\overline{\alpha}}(n).$$

*Example 4.2.7.* If  $Z \in \mathbb{R}$  is a (scalar) random variable, we can think of  $Z$  as the sequence in  $\mathcal{S}^0$  identically equal to  $Z$  (c.f. [Definition 4.2.4](#)). Then  $\text{iid}(Z)$  denotes the sequence in  $\mathcal{S}^1$  where, for each  $n \geq 1$ , the  $n$ th element  $\text{iid}(Z)(n)$  is the  $n$ -dimensional random vector where each entry is an iid copy of  $Z$ .<sup>2</sup>

Similarly, if  $\mathbf{Z} \in \mathcal{V}$  for some Euclidean space  $\mathcal{V}$ , then for each  $n$ ,  $\text{iid}(\mathbf{Z})(n)_{\alpha}$  is an iid copy of  $\mathbf{Z}$  for every  $\alpha \in [n]$ .

In general, if  $\mathbf{Z} \in \mathbb{R}^{k_1 \times \cdots \times k_r}$  is a random tensor, then  $\text{iid}(\mathbf{Z}) \in \mathcal{S}^1 \otimes \mathbb{R}^{k_1 \times \cdots \times k_r}$  is the sequence whose  $n$ th element is the shape- $(n \times k_1 \times \cdots \times k_r)$  tensor  $\text{iid}(\mathbf{Z})(n)$  where, for each  $\alpha \in [n]$ ,  $\text{iid}(\mathbf{Z})(n)_{\alpha}$  is an iid copy of  $\mathbf{Z}$ .

*Example 4.2.8.* If  $Z \in \mathbb{R}$  is a random variable, then  $\text{iid}^2(Z) = \text{iid}(\text{iid}(Z))$  is the sequence of  $n \times n$  matrices with iid entries drawn from  $Z$ .

When we iterate iid and want to clarify or emphasize the shape information, we will also write $\text{iid}_n$ for $\text{iid}$, $\text{iid}_{n \times n}$ for $\text{iid}^2$, $\text{iid}_{n \times n \times n}$ for $\text{iid}^3$, and so on. So $\text{iid}_{n \times n}(\mathcal{N}(0, 1))$ is the sequence of $n \times n$ standard Gaussian matrices.

Remark 4.2.9. Note that iid is only well defined up to distributional equality. Thus, if for example one wants to prove almost sure equality and the proof involves iid, then one needs to carefully check that the usage of iid makes sense.

<span id="page-57-1"></span>

## 4.2.6 Averaging over n

**Definition 4.2.10.** Let  $\mathcal{V}$  be a finite-dimensional Euclidean space, and let  $\mathbf{x} \in \mathcal{S}^{s+r} \otimes \mathcal{V}$  be a multi-tensor. For  $\boldsymbol{\alpha} \in [n]^s, \boldsymbol{\beta} \in [n]^r$ , we write

$$\langle x_{\alpha\beta} \rangle_{\beta} \stackrel{\text{def}}{=} \frac{1}{n^r} \sum_{\beta \in [n]^r} x_{\alpha\beta} \in S^s \otimes \mathcal{V}$$

for averaging over multi-index  $\beta$  while fixing multi-index  $\alpha$ .

This notation can be nested, e.g.,  $\left\langle F \left( \langle x_{\alpha\beta} \rangle_{\beta} \right) \right\rangle_{\alpha}$  for some function  $F$ . When  $F$  is identity, this is obviously just  $\langle x_{\gamma} \rangle_{\gamma}$ .

<span id="page-57-2"></span>

## 4.2.7 Implicit Broadcasting of Nonlinearities on Multi-Tensors

<span id="page-57-4"></span>Given a nonlinearity  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$  and  $n$ -vectors  $x^1, \dots, x^k$ , the expression  $y = \phi(x^1, \dots, x^k)$  denotes another  $n$ -vector  $y$  with entries  $y_\alpha = \phi(x_\alpha^1, \dots, x_\alpha^k)$  (with the multi-tensor notation  $\mathbf{x} =$ 

---

<sup>2</sup>Furthermore,  $\text{iid}(Z)(n)$  is identical to the first  $n$  elements of  $\text{iid}(Z)(n + 1)$ . However, we will never use this fact here.

<!-- page 59 -->

 $(x^1, \dots, x^k)$ , we can also write  $y = \phi(\mathbf{x})$ . In the terminology of linear-algebra software (such as numpy), we say “ $\phi$  is implicitly broadcast across the dimension  $n$ .”

In general, this implicit broadcast rule holds for any n-tensors or multi-tensors.

<span id="page-58-3"></span>**Definition 4.2.11.** Let  $\mathcal{V}$  be any finite-dimensional Euclidean space (e.g.,  $\mathcal{V} = \mathbb{R}^{k_1 \times \cdots \times k_r}$ ). For any multi-tensor  $\mathbf{x} \in \mathcal{S}^s \otimes \mathcal{V}$  and  $\phi : \mathcal{V} \rightarrow \mathbb{R}$ , the expression  $\phi(\mathbf{x})$  denotes a new  $n$ -tensor  $y \in \mathcal{S}^s$  with  $y_\alpha = \phi(\mathbf{x}_\alpha)$ .<sup>3</sup>

More generally, if  $\mathcal{V}'$  is another Euclidean space and  $\phi : \mathcal{V} \rightarrow \mathcal{V}'$ , then  $\phi(\mathbf{x}) \in \mathcal{S}^s \otimes \mathcal{V}'$  with  $y_\alpha = \phi(\mathbf{x}_\alpha)$ .

In other words, the implicit broadcasting lifts  $\phi : \mathcal{V} \rightarrow \mathcal{V}'$  to a function  $\phi : \mathcal{S}^s \otimes \mathcal{V} \rightarrow \mathcal{S}^s \otimes \mathcal{V}'$  for any  $s \geq 0$ .

<span id="page-58-0"></span>

## 4.2.8 Nonlinear Outer Products

An outer product of two vectors  $x, y$  is the matrix  $W$  with entries  $W_{\alpha\beta} = x_\alpha y_\beta$ . This can be written trivially as  $W_{\alpha\beta} = \psi(x_\alpha; y_\beta)$  for  $\psi(-; -)$  being the product function. This is generalized by a notion of *nonlinear outer product*, where  $\psi$  can be any function, not just product. We make the definition below in full generality, but for first reading, it may help to mentally set  $\mathcal{V}_1, \dots, \mathcal{V}_r, \mathcal{V}'$  to be  $\mathbb{R}$  to understand the basic idea.

<span id="page-58-1"></span>**Definition 4.2.12** (Nonlinear Outer Product). Let  $\mathcal{V}_1, \dots, \mathcal{V}_r, \mathcal{V}'$  be any finite dimensional Euclidean spaces. Suppose  $\psi : \mathcal{V}_1 \oplus \dots \oplus \mathcal{V}_r \rightarrow \mathcal{V}'$ , where we format  $\psi$ 's arguments in blocks  $\psi(-; -; \dots; -)$ , with the  $t$ th block “ $-$ ” corresponding to  $\mathcal{V}_t$ . Then given  $\mathbf{x}^t \in \mathcal{S}^{s_t} \otimes \mathcal{V}_t$  for  $t = 1, \dots, r$ , we write

$$\psi(\mathbf{x}^1; \dots; \mathbf{x}^r)$$
for the multi-tensor  $\mathbf{y}$  in  $\mathcal{S}^{\sum_t s_t} \otimes \mathcal{V}'$  with entries

$$y_{\alpha_1 \cdots \alpha_r} = \psi(x_{\alpha_1}^1; \cdots; x_{\alpha_r}^r), \quad \text{for all } \alpha_t \in [n]^{s_t}.$$

We call this the ψ-outer product of x 1 , . . . , x r .

Let's unpack the multi-tensor notation a bit. For example, if  $\mathbf{x}^t = (x^{t1}, x^{t2})$  for every  $t = 1, \dots, r$ , then

$$\psi(\mathbf{x}^1; \dots; \mathbf{x}^r)_{\alpha_1 \dots \alpha_r} = \psi(x_{\alpha_1}^{11}, x_{\alpha_1}^{12}; \dots; x_{\alpha_r}^{r1}, x_{\alpha_r}^{r2}).$$
In other words, arguments in the same block have matching (multi-)indices, while arguments in different blocks have freely varying indices. This in particular generalizes [Definition 4.2.11](#), which applies when there is only one block in  $\psi$ . Likewise, the implicit broadcasting in this nonlinear outer product lifts  $\psi : \mathcal{V}_1 \oplus \cdots \oplus \mathcal{V}_r \rightarrow \mathcal{V}'$  to a function  $\psi : \mathcal{S}^{s_1} \otimes \mathcal{V}_1 \oplus \cdots \oplus \mathcal{S}^{s_r} \otimes \mathcal{V}_r \rightarrow \mathcal{S}^{\sum_i s_i} \otimes \mathcal{V}'$ . We isolate the case when  $\psi : \mathcal{V}_1 \oplus \cdots \oplus \mathcal{V}_r \rightarrow \mathcal{V}'$  is the identity function with  $\mathcal{V}' = \mathcal{V}_1 \oplus \cdots \oplus \mathcal{V}_r$ . **Definition 4.2.13.**  $(x^1; \cdots; x^r)$  is called the *semicolon product of  $x^1, \dots, x^r$* . It has entries

$$(x^1; \cdots; x^r)_{\alpha_1 \cdots \alpha_r} = (x_{\alpha_1}^1, \dots, x_{\alpha_r}^r).$$

The importance of this operation is that: for any  $\psi$ , the  $\psi$ -outer product is just the composition of the semicolon product followed by application of  $\psi$  as in [Definition 4.2.11](#).

<span id="page-58-4"></span>
$$\psi(x^1; \dots; x^r) = \psi(x), \quad \text{where} \quad x = (x^1; \dots; x^r). \quad (4.1)$$

This fact simplifies the proofs involving nonlinear outer products.

**Consistency with ‘‘Nonlinearities with Parameters’’** The semicolon notation in nonlinear outer product is consistent with previous papers in the Tensor Programs series. There, the nonlinearities are all of the form  $\psi : \mathbb{R}^k \oplus \mathbb{R}^l \rightarrow \mathbb{R}$ , applied to  $k$   $n$ -vectors  $x^1, \dots, x^k$  and  $l$   $n$ -scalars  $\theta^1, \dots, \theta^l$  of the program to produce a single vector:

$$\psi(x^1, \dots, x^k; \theta^1, \dots, \theta^l).$$

In light of [Definition 4.2.12](#), this is now interpreted as a  $\psi$ -outer product of the multi-vector  $\mathbf{x} = (x^1, \dots, x^k)$  and the multi-scalar  $\boldsymbol{\theta} = (\theta^1, \dots, \theta^l)$ .

<span id="page-58-2"></span>

<sup>3</sup>Unpacking this a bit: for each  $\alpha \in [n]^s$ ,  $\mathbf{x}_\alpha \in \mathcal{V}$ , so  $\phi(\mathbf{x}_\alpha)$  is well-defined and yields a value in  $\mathbb{R}$ 

<!-- page 60 -->

<span id="page-59-0"></span>

## 4.3 Vanishing and Bounded Moments

<span id="page-59-1"></span>

## 4.3.1 Moment-Bounded Multi-Tensors

For the following discussion, let  $\mathcal{V}$  be finite-dimensional Euclidean spaces and let  $\mathbf{x} \in \mathcal{S}^s \otimes \mathcal{V}$  be a multi-tensor. For first time reading, one may mentally set  $\mathcal{V} = \mathbb{R}$ , so that  $\mathcal{S}^s \otimes \mathcal{V} = \mathcal{S}^s$ , to get the basic intuitions more quickly.

In this work, we will especially focus on  $\mathbf{x}$  where each entry of  $\mathbf{x}(n)$  has “typical size  $O(1)$ ” as  $n \rightarrow \infty$ . We formalize this “typical size  $O(1)$ ” criterion as follows.

**Definition 4.3.1.** We say a multi-tensor  $\mathbf{x}$  is *entrywise moment-bounded*, or just *moment-bounded* for short, if the following holds: for every integer  $p \geq 1$ 

$$\langle \|x_\alpha\|_p^p \rangle_\alpha = \tilde{O}(1).$$

with  $\tilde{O}$  from [Definition 1.2.5](#). We write  $\mathcal{S}_b^s \otimes \mathcal{V}$  for the space of such multi-tensors.

Unpacking the big-O notation,  $\mathbf{x}$  is moment-bounded iff, for every integer  $p \geq 1$  and every  $\epsilon > 0$ , we have

$$n^{-\epsilon} \cdot \langle \|\mathbf{x}_\alpha\|_p^p \rangle_\alpha \xrightarrow{\text{a.s.}} 0, \quad \text{as} \quad n \rightarrow \infty.$$
Intuitively, if one thinks of the entries  $\mathbf{x}_\alpha$  as samples from a distribution  $\mathcal{D}$ , then  $\langle \|\mathbf{x}_\alpha\|_p^p \rangle_\alpha$  is the (empirical)  $p$ th moment of  $\mathcal{D}$ . Thus, *moment-boundedness* just means that  $\mathcal{D}$  has bounded empirical moments of every order (ignoring logarithmic factors), i.e., samples from  $\mathcal{D}$  has typical size  $O(1)$ .

## Basic Properties

First, one can note the following trivial property that is useful for simplifying proofs.

**Proposition 4.3.2.**  $\mathbf{x} = (x^1, \dots, x^k)$  is moment-bounded iff each of its components  $x^1, \dots, x^k$  is moment-bounded.

A related property holds for “components along n”:

**Proposition 4.3.3.** *If random  $\mathbf{Z} \in \mathbb{R}^k$  has all moments, then  $\text{iid}^r(\mathbf{Z})$  is moment-bounded for all  $r \geq 0$ .*

Moment-boundedness is closed under applications of polynomially bounded functions: in short,

- •  $\psi(x)$  is moment-bounded if  $x$  is, and
- • more generally,  $\psi(x^1; \dots; x^r)$  is moment-bounded if  $x^1, \dots, x^r$  are.

## We make this formal in the following

<span id="page-59-2"></span>**Proposition 4.3.4.** *Consider moment-bounded multi-tensors  $\mathbf{x}^t \in \mathcal{S}_b^{s_t} \otimes \mathcal{V}_t$  for each  $t = 1, \dots, r$ . Let  $\psi(-; \dots; -) : \mathcal{V}_1 \oplus \dots \oplus \mathcal{V}_r \rightarrow \mathcal{V}'$  be polynomially bounded. Then  $\psi(\mathbf{x}^1; \dots; \mathbf{x}^r)$  is moment-bounded as well:  $\psi(\mathbf{x}^1; \dots; \mathbf{x}^r) \in \mathcal{S}_b^{\sum_t s_t} \otimes \mathcal{V}'$ .*

For example, for  $r = 1$ , when we take  $\psi : \mathbb{R}^2 \rightarrow \mathbb{R}$  as the sum and product functions, we have that  $\mathcal{S}_b^s$  is closed under entrywise sum and product. Similarly, when we take  $\psi : \mathbb{R}^{k \times l + l \times m} \rightarrow \mathbb{R}^{k \times m}$  to be the matrix multiplication function (multiplying matrices of sizes  $k \times l$  and  $l \times m$  to get one of size  $k \times m$ ), we derive the closure of  $\mathcal{S}_b^s \otimes \mathbb{R}^{k \times^k}$  under matrix multiplication (after setting  $l = m = k$ ).

*Proof.* By polynomially-boundedness of  $\psi$ , for any  $q > 0$ , there are  $C, p$  such that, for any  $z^t \in \mathcal{V}_t$ ,  $t = 1, \dots, r$ , we have

$$\|\psi(z^1; \dots; z^r)\|_q^q \leq C(1 + \|z^1\|_p^p + \dots + \|z^r\|_p^p).$$
Therefore, for  $\beta \in [n]^s$ ,

$$\begin{aligned} \langle \|\psi(\mathbf{x}_{\alpha_1}^1; \dots; \mathbf{x}_{\alpha_r}^r)\|_q^q \rangle_{\alpha_1 \dots \alpha_r} &\leq C \langle (1 + \|\mathbf{x}_{\alpha_1}^1\|_p^p + \dots + \|\mathbf{x}_{\alpha_r}^r\|_p^p) \rangle_{\alpha_1 \dots \alpha_r} \\ &= C \left( 1 + \langle \|\mathbf{x}_{\alpha}^1\|_p^p \rangle_{\alpha} + \dots + \langle \|\mathbf{x}_{\alpha}^r\|_p^p \rangle_{\alpha} \right). \end{aligned}$$

<!-- page 61 -->

But, for each  $t \in [r]$ , since  $\mathbf{x}^t$  is moment-bounded, we have  $n^{-\epsilon} \langle \|\mathbf{x}_\alpha^t\|_p^p \rangle_\alpha \xrightarrow{\text{a.s.}} 0$  for any  $\epsilon > 0$ . Therefore,

$$n^{-\epsilon} \langle \|\psi(\mathbf{x}_{\alpha_1}^1; \dots; \mathbf{x}_{\alpha_r}^r)\|_q^q \rangle_{\alpha_1 \dots \alpha_r} \leq n^{-\epsilon} C \left( 1 + \langle \|\mathbf{x}_\alpha^1\|_p^p \rangle_\alpha + \dots + \langle \|\mathbf{x}_\alpha^r\|_p^p \rangle_\alpha \right) \xrightarrow{\text{a.s.}} 0$$

as well. Since  $q$  and  $\epsilon$  are arbitrary in this argument, this shows  $\psi(\mathbf{x}^1; \dots; \mathbf{x}^r)$  is moment-bounded.  $\square$ 

<span id="page-60-0"></span>

### 4.3.2 Vanishing Multi-Tensors

A mentioned above, a notion of “vanishing” will play a central role in what follows:

<span id="page-60-3"></span>**Definition 4.3.5.** We say a multi-tensors  $\mathbf{x}$  is *entrywise vanishing*, or just *vanishing* for short, if

$$\langle \|\mathbf{x}_\alpha\|^2 \rangle_\alpha = \tilde{O}(n^{-1}),$$

with  $\tilde{O}$  from [Definition 1.2.5](#). We write  $\mathcal{S}_0^s \otimes \mathcal{V}$  for the space of such multi-tensors.<sup>4</sup>

Unpacking the big-O notation,  $\mathbf{x}$  is vanishing iff, for every  $\epsilon > 0$ ,

$$n^{1-\epsilon} \cdot \langle \|\mathbf{x}_\alpha\|^2 \rangle_\alpha \xrightarrow{\text{a.s.}} 0, \quad \text{as } n \rightarrow \infty.$$

At first, using the same intuition as above, one may think of vanishing tensors as those whose entries have typical size  $O(1/\sqrt{n})$ .

But notice that “vanishing” is defined only via  $L^2$  norm, while “moment-bounded” is defined via every  $L^p$  norm. This is an important technical distinction. The primary purpose of this distinction is that when  $\mathbf{x}$  is an  $n$ -vector and  $W$  is an iid matrix with (for example)  $\mathcal{N}(0, 1/n)$  entries,

 **$Wx$  is vanishing if  $\mathbf{x}$  is; see [Proposition 4.3.14](#).**

This is because of the well-known almost sure operator-norm bounds [38, 48] on such iid matrices  $W$ . If we defined “vanishing” based on other  $L^p$  norm as well, then we cannot make the same statement as it will be much more difficult to control the  $L^p$  norm of  $Wx$ .

As a result of this difference in the definitions, “vanishing” implies “moment-bounded” *only for scalars and vectors* (i.e.,  $\mathcal{S}_0^s \subseteq \mathcal{S}_b^s$  only for  $s = 0, 1$ ); see [Lemma 4.3.7](#) below. For example, consider the  $n$ -matrix  $\mathbf{x}$  with all-zero entries except the value  $\sqrt{n}$  in its top left corner. It is vanishing (because  $\langle |\mathbf{x}_\alpha|^2 \rangle_\alpha = \Theta(1/n)$ ) but not moment-bounded (e.g.,  $\langle |\mathbf{x}_\alpha|^8 \rangle_\alpha = \Theta(n^2)$ ). The takeaway here is that while moment-bounded tensors can be thought of as “every entry is  $O(1)$ ”, vanishing tensors can have a small number of entries that explode with  $n$ , as long as the quadratic mean of the entries has size  $O(1/\sqrt{n})$ .

We summarize these intuitions succinctly as follows (because they are important to understand sooner than later):

$$\begin{aligned} \text{moment-bounded} &\approx \text{dense entries all of size } O(1) \\ \text{vanishing} &\approx \text{potentially sparse entries, } O(1/\sqrt{n}) \text{ in quadratic mean.} \end{aligned}$$

### Basic Properties

Like for moment-boundedness, the “vanishing” property is reducible to components, which makes proofs a bit simpler.

**Proposition 4.3.6.**  $\mathbf{x} = (x^1, \dots, x^k)$  is vanishing iff each of its components  $x^1, \dots, x^k$  is vanishing.

As mentioned above,  $\mathcal{S}_0^s \subseteq \mathcal{S}_b^s$  only for  $s = 0, 1$ .

<span id="page-60-2"></span><span id="page-60-1"></span>

<sup>4</sup>We emphasize that “vanishing” is a shorthand for “entrywise-vanishing” and *not* interpreted as “normwise-vanishing”. For example, an entrywise-vanishing vector can still have  $\Omega(1)$  norm, such as the vector with entries  $n^{-1/2}$ ; a random Gaussian matrix with iid  $\mathcal{N}(0, 1/n)$  entries will have  $\Theta(1)$  operator norm almost surely as  $n \rightarrow \infty$ . But since we will never talk about “normwise-vanishing,” for our purposes it will not cause confusion to abbreviate “entrywise-vanishing” to just “vanishing.”

<!-- page 62 -->

**Lemma 4.3.7.** Let  $\mathbf{x} \in \mathcal{S}_0^s \otimes \mathcal{V}$  for Euclidean space  $\mathcal{V}$ . Whenever  $s = 0, 1$  or else  $p < \frac{2s}{s-1}$ , we have

$$\langle \|\mathbf{x}_\alpha\|_p^p \rangle_\alpha \xrightarrow{\text{a.s.}} 0.$$

Consequently,  $\mathcal{S}_0^s \otimes \mathcal{V} \subseteq \mathcal{S}_b^s \otimes \mathcal{V}$  for  $s = 0, 1$ . i.e., all vanishing multi-scalars and multi-vectors are moment-bounded. But this is false for  $s \geq 2$ .

*Proof.* For clarity, we prove the claim for  $\mathbf{x} \in \mathcal{S}_0^s$ ; the generalization to  $\mathbf{x} \in \mathcal{S}_0^s \otimes \mathcal{V}$  follows from this case componentwise.

By  $L^p$  norm inequalities, for all  $p \geq 2$ ,

$$\|x(n)\|_p \leq \|x(n)\|_2$$

so

$$\|x(n)\|_p^p / n^s \leq \|x(n)\|_2^p / n^s = K^{p/2}$$

where

$$K \stackrel{\text{def}}{=} \|x(n)\|_2^2 / n^{s \cdot \frac{2}{p}}.$$

When  $s = 0$  or  $1$  or when  $p < \frac{2s}{s-1}$ , we have  $s \cdot \frac{2}{p} > s - 1$ , so that, for any sufficiently small  $\delta > 0$ ,

$$K < n^{1-\delta} \cdot \|x(n)\|_2^2 / n^s \quad \text{for all } n.$$

But since  $\mathbf{x}$  is vanishing, the RHS goes to 0 almost surely, and therefore so does  $K$ . We thus have

$$\|x(n)\|_p^p / n^s = \langle \|\mathbf{x}_\alpha\|_p^p \rangle_\alpha = K^{p/2} \xrightarrow{\text{a.s.}} 0$$

as desired.  $\square$ 

The following yields a sufficient condition for vanishing that is often easier to show than directly showing vanishing itself. Roughly speaking, it says an  $n$ -tensor is vanishing if every entry looks like  $O(1/\sqrt{n})$  as measured by every power mean expectation.

<span id="page-61-1"></span>**Proposition 4.3.8.** Suppose  $v \in \mathcal{S}_b^s$ . If there exist constants  $C_{p,\varepsilon}$  for all  $\varepsilon > 0$  and all integers  $p \geq 1$  such that we have the following inequality

$$n^{-s} \mathbb{E} \|v\|_{2p}^{2p} = \mathbb{E} \langle v_\alpha^{2p} \rangle_\alpha \leq C_{p,\varepsilon} n^{-p+\varepsilon}$$

for all  $p, \varepsilon$  and  $n$ , then  $v$  is vanishing.

*Proof.* WLOG we assume  $s = 1$ , since the general case follows by unrolling  $v$  into a (giant) vector.

To show  $v$  is vanishing, we need to show  $n^{-\varepsilon} \|v\|^2 \xrightarrow{\text{a.s.}} 0$  for any  $\varepsilon > 0$ . By [Lemma 4.1.2](#), we just need to show that for some  $q, \gamma > 0$ , we have  $\mathbb{E}(n^{-\varepsilon} \|v\|^2)^q = O(n^{-1-\gamma})$ . But  $\|v\| \leq n^{1/2-1/2q} \|v\|_{2q}$  for all  $q \geq 1$ . Thus, for any  $q \geq 1$ ,

$$\mathbb{E}(n^{-\varepsilon} \|v\|^2)^q \leq n^{-\varepsilon q} \mathbb{E} n^{q-1} \|v\|_{2q}^{2q} \leq n^{q-\varepsilon q} C_{q,\varepsilon} n^{-q+\varepsilon} = n^{\varepsilon-\varepsilon q} C_{q,\varepsilon}.$$

Whence we can take any small  $\varepsilon > 0$  and  $q > (1 + \varepsilon)/\varepsilon$  to have  $\mathbb{E}(n^{-\varepsilon} \|v\|^2)^q = O(n^{-1-\gamma})$ , as desired.  $\square$ 

<span id="page-61-0"></span>

### 4.3.3 Equivalence Modulo Vanishing Multi-Tensors

**Definition 4.3.9.** Let  $\mathbf{x}, \mathbf{y}$  be multi-tensors of the same shape. We say  $\mathbf{x}$  is *equivalent to  $\mathbf{y}$* , written  $\mathbf{x} \equiv \mathbf{y}$ , if  $\mathbf{x} - \mathbf{y}$  is vanishing.

Since our writing convention suppresses  $n$ , this notation may be ambiguous: To disambiguate, the equivalence  $\mathbf{x} \equiv \mathbf{y}$  is a notion between multi-tensors as sequences, i.e., it should be read as  $\{\mathbf{x}(n)\}_n \equiv \{\mathbf{y}(n)\}_n$ , NOT as a sequence of equivalences  $\mathbf{x}(n) \equiv \mathbf{y}(n)$ , one for each  $n$ .

The  $\mathbf{x}, \mathbf{y}$  here will all have  $\Theta(1)$ -sized entries in our applications. By the discussion above regarding vanishing multi-tensors,  $\mathbf{x} \equiv \mathbf{y}$  just means that  $\mathbf{x}$  and  $\mathbf{y}$  have roughly the same entries. But note that, as vectors, matrices, or tensors,  $\mathbf{x}$  can definitely differ from  $\mathbf{y}$  nontrivially in norm, because e.g., a vanishing vector can have  $\Theta(1)$  norm.

We first note a trivial but useful property.

<!-- page 63 -->

**Proposition 4.3.10.**  $(x^1, \dots, x^k) \equiv (y^1, \dots, y^k)$  iff  $x^1 \equiv y^1, \dots,$  and  $x^k \equiv y^k$ .

Equivalence is preserved under most operations, as summarized below:

1. “smooth” mapping  $\phi$ : (Proposition 4.3.11 and Proposition 4.3.12)
   1. (a) For example, if  $\mathbf{x} \equiv \mathbf{y}$  are both moment-bounded, then  $\phi(\mathbf{x}) \equiv \phi(\mathbf{y})$ . This holds more generally for “smooth” nonlinear outer products.
2. averaging over  $[n]$ : (Lemma 4.3.13)

(a) If  $x \equiv y$ , then  $\langle x_{\alpha\beta} \rangle_{\beta} \equiv \langle y_{\alpha\beta} \rangle_{\beta}$ 

3. multiplication by operator-norm-bounded matrices: (Proposition 4.3.14)

- (a) If  $x \equiv y$  are  $n$ -vectors and  $W$  is an  $n$ -matrix that almost surely has bounded operator norm, then  $Wx \equiv Wy$ . This holds in particular for  $W$  having iid, zero-mean entries of size  $\Theta(1/\sqrt{n})$ .

<span id="page-62-0"></span>

## Preservation under Nonlinear Outer Products

**Proposition 4.3.11.** *Consider multi-tensors  $\mathbf{x}^t, \mathbf{y}^t \in \mathcal{S}_b^{s_t^t} \otimes \mathcal{V}_t$  for each  $t = 1, \dots, r$  and a function  $\psi(-; \dots; -) : \mathcal{V}_1 \oplus \dots \oplus \mathcal{V}_t \rightarrow \mathcal{V}'$ . If  $\psi$  is pseudo-Lipschitz and  $\mathbf{x}^t \equiv \mathbf{y}^t$  for all  $t$ , then*

$$\psi(\mathbf{x}^1; \dots; \mathbf{x}^r) \equiv \psi(\mathbf{y}^1; \dots; \mathbf{y}^r).$$
*Proof.* Note that this holds for the semicolon product (i.e., when  $\psi$  is identity and  $\mathcal{V}' = \mathcal{V}_1 \oplus \cdots \oplus \mathcal{V}_t$ ): If we shorthand  $\Delta = (x^1; \cdots; x^r) - (y^1; \cdots; y^r)$ , then

$$\Delta_{\beta_1 \cdots \beta_r} = (x_{\beta_1}^1 - y_{\beta_1}^1, \dots, x_{\beta_r}^r - y_{\beta_r}^r) \in \mathcal{V}'$$

so that, with  $\alpha = (\beta_1, \dots, \beta_r)$ ,

$$\begin{aligned} \langle \|\Delta_{\alpha}\|^2 \rangle_{\alpha} &= \langle \|x_{\beta_1}^1 - y_{\beta_1}^1\|^2 + \cdots + \|x_{\beta_r}^r - y_{\beta_r}^r\|^2 \rangle_{\beta_1 \cdots \beta_r} \\ &= \langle \|x_{\beta}^1 - y_{\beta}^1\|^2 \rangle_{\beta} + \cdots + \langle \|x_{\beta}^r - y_{\beta}^r\|^2 \rangle_{\beta}. \end{aligned}$$

Then since  $x^1 - y^1, \dots, x^r - y^r$  are all vanishing, so is  $\Delta$ . Thus, we get  $(x^1; \dots; x^r) \equiv (y^1; \dots; y^r)$ .

By Eq. (4.1), this means, for proving [Proposition 4.3.11](#), it suffices to show  $\psi(\mathbf{x}) \equiv \psi(\mathbf{y})$  when  $\psi : \mathcal{V} \rightarrow \mathcal{V}'$  and  $\mathbf{x}, \mathbf{y} \in \mathcal{S}_0^s \otimes \mathcal{V}$  with  $\mathbf{x} \equiv \mathbf{y}$ , where  $\mathcal{V}, \mathcal{V}'$  are arbitrary Euclidean spaces. WLOG, assume  $\mathcal{V} = \mathbb{R}^k$  for some integer  $k \geq 0$ . We can further assume  $\mathcal{V}'$  to be  $\mathbb{R}$ , because the general case follows componentwise from this. We proceed as follows.

By the definition of pseudo-Lipschitz, we have

$$|\psi(\mathbf{x}_\beta) - \psi(\mathbf{y}_\beta)| \leq C \|\mathbf{x}_\beta - \mathbf{y}_\beta\| u_\beta$$
where  $u_\beta \stackrel{\text{def}}{=} 1 + \|\mathbf{x}_\beta\|_p^p + \|\mathbf{y}_\beta\|_p^p$ 

for some constants  $C, p > 0$ . By **Proposition 4.3.4**,  $(u_\beta)_\beta$  form a moment-bounded tensor  $u \in \mathcal{S}_{\mathbb{B}}^p$ .

Thus

$$\langle |\psi(\mathbf{x}_\beta) - \psi(\mathbf{y}_\beta)|^2 \rangle_\beta \leq C \langle \|\mathbf{x}_\beta - \mathbf{y}_\beta\|^2 u_\beta^2 \rangle_\beta = C \sum_{i=1}^K \langle (x_\beta^i - y_\beta^i)^2 u_\beta^2 \rangle_\beta.$$

Now fix  $i$  and let  $v = x^i - y^i$ . By assumption,  $v$  is vanishing. We will show  $n^{1-\epsilon} \langle v_\beta^2 u_\beta^2 \rangle_\beta \xrightarrow{\text{a.s.}} 0$  for any  $\epsilon > 0$ , for any  $i$ . By the above inequality, this will prove the desired result. Below, we shall abbreviate  $\langle \bullet_\beta \rangle_\beta$  as just  $\langle \bullet \rangle$ .

By Holder's inequality, for any  $q, r > 2$  such that  $\frac{2}{q} + \frac{2}{r} = 1$ , we have

$$\langle v^2 u^2 \rangle \leq \langle v^q \rangle^{2/q} \langle u^r \rangle^{2/r} .$$

<!-- page 64 -->

For any  $\epsilon > 0$ , we shall choose  $q$  (and consequently  $r$  by the relation  $\frac{2}{q} + \frac{2}{r} = 1$ ) barely larger than 2 such that

$$n^{1-\epsilon/2} \langle v^q \rangle^{2/q} \xrightarrow{\text{a.s.}} 0 \quad (4.2)$$

<span id="page-63-3"></span><span id="page-63-2"></span>
$$n^{-\epsilon/2} \langle u^r \rangle^{2/r} \xrightarrow{\text{a.s.}} 0 \quad (4.3)$$

from which follows  $n^{1-\epsilon} \langle v^2 u^2 \rangle$  as we wanted. Now, [Eq. \(4.3\)](#) holds for any  $\epsilon > 0$  and  $r > 0$  because  $u$  is moment-bounded.

For [Eq. \(4.2\)](#), notice <sup>5</sup>

$$\langle v^q \rangle^{2/q} = n^{-2s/q} \|v\|_q^2 \leq n^{-2s/q} \|v\|_2^2 = n^{s(1-2/q)} \langle v^2 \rangle$$

by standard  $L^p$  norm inequality. We shall choose  $q$  just slightly above 2 so that  $s(1-2/q) < \epsilon/2$ . Then  $1 - \epsilon/2 + s(1-2/q) < 1 - \delta$  for some positive  $\delta > 0$  and hence

$$n^{1-\epsilon/2} \langle v^q \rangle^{2/q} \leq n^{1-\epsilon/2+s(1-2/q)} \langle v^2 \rangle < n^{1-\delta} \langle v^2 \rangle \xrightarrow{\text{a.s.}} 0$$

where the convergence to 0 is because  $v$  is vanishing.  $\square$ 

While most nonlinearities we encounter will be pseudo-Lipschitz (globally), occasionally we need to work with the functions that are only locally Lipschitz around some point (for example, the matrix inverse function is locally Lipschitz around a nonsingular matrix). Equivalence to deterministic constant is preserved under locally Lipschitz mapping:

<span id="page-63-0"></span>**Proposition 4.3.12.** *Consider moment-bounded multi-scalar  $\theta \in \mathcal{S}_b^0 \otimes \mathcal{V}$  such that  $\theta \equiv \mathring{\theta}$  for some deterministic  $\mathring{\theta} \in \mathcal{V}$ .<sup>6</sup> Let  $\psi : \mathcal{V} \rightarrow \mathcal{V}'$  be locally Lipschitz at  $\mathring{\theta}$ . Then*

$$\psi(\theta) \equiv \psi(\mathring{\theta}).$$

*Proof.* WLOG assume  $\mathcal{V} = \mathbb{R}^k$ . Let  $U$  be the open neighborhood of  $\mathring{\theta}$  in  $\mathbb{R}^k$  such that  $\psi$  is Lipschitz on  $U$  with Lipschitz constant  $L$ . Almost surely,  $\theta \in U$  as  $n \rightarrow \infty$  because  $\theta \equiv \mathring{\theta}$ . Therefore, almost surely,  $\|\psi(\theta) - \psi(\mathring{\theta})\| \leq L\|\theta - \mathring{\theta}\|$  as  $n \rightarrow \infty$ . Since  $\theta - \mathring{\theta}$  is vanishing, we have  $\psi(\theta) - \psi(\mathring{\theta})$  is vanishing as well.  $\square$ 

### Preservation under Averaging

<span id="page-63-1"></span>**Lemma 4.3.13.** *Suppose  $x, y \in \mathcal{S}_b^s \otimes \mathcal{V}$  are equivalent. With  $\beta$  denoting any subset of indices, let  $\langle x_{\bullet\beta} \rangle_\beta$  be the multi-tensor  $x'$  with entries  $x'_\alpha = \langle x_{\alpha\beta} \rangle_\beta$ . Then*

1)  $\langle x_{\bullet\beta} \rangle_\beta, \langle y_{\bullet\beta} \rangle_\beta$  are both moment-bounded;

2) we have

$$\langle x_{\bullet\beta} \rangle_\beta \equiv \langle y_{\bullet\beta} \rangle_\beta.$$

*Proof.* Note 1) follows easily from Jensen's inequality. So we shall focus on 2) in the remainder.

We first make a few simplifications: 1) We assume  $\beta$  is just the single last index and use the unbolded font  $\beta$  instead. The general case follows from the obvious induction. 2) WLOG we can assume  $\mathcal{V} = \mathbb{R}$  because the general case follows componentwise from this. We then use unbolded font  $x, y$  instead of  $x, y$ . 3) By linearity of  $\equiv$ , it suffices to prove this for  $y \equiv 0$  (i.e.,  $x$  and  $y$  are both vanishing).

Let  $\beta' = (\beta_1, \dots, \beta_{s-1}) \in [n]^{s-1}$  denote the first  $s-1$  indices. Then, by power-mean inequality, for every  $\beta'$ ,

$$\langle x_{\beta'\beta} \rangle_\beta^2 \leq \langle x_{\beta'\beta}^2 \rangle_\beta.$$

<span id="page-63-4"></span>

<sup>5</sup>Here, the definition of “vanishing” in terms of L2 norm becomes critical, and if we were to define “vanishing” using general Lp norm, then the proof wouldn't go through.

<span id="page-63-5"></span>

<sup>6</sup>Recall this means the random sequence  $\theta$  is equivalent to the sequence that equals  $\mathring{\theta}$  identically; c.f. [Definition 4.2.4](#).

<!-- page 65 -->

Therefore,

$$\left\| \langle x_{\bullet\beta} \rangle_{\beta} \right\|^2 = \sum_{\beta'} \langle x_{\beta'\beta} \rangle_{\beta}^2 \leq n^{s-1} \langle x_{\beta}^2 \rangle_{\beta}$$

where  $\beta$  ranges over all  $[n]^s$ . Then

$$n^{1-\epsilon} \cdot \left\| \langle x_{\bullet\beta} \rangle_{\beta} \right\|^2 / n^{s-1} \leq n^{1-\epsilon} \langle x_{\beta}^2 \rangle_{\beta} \xrightarrow{\text{a.s.}} 0$$

where the almost sure convergence is because  $x$  is vanishing. Thus we have  $\langle x_{\bullet\beta} \rangle_{\beta}$  is vanishing, as well.  $\square$ 

### **Preservation under Matrix Multiplication**

<span id="page-64-2"></span>**Proposition 4.3.14.** *Given  $n$ -vectors  $x, y \in \mathcal{S}_b^1$  with  $x \equiv y$  and an  $n$ -matrix  $W \in \mathcal{S}_b^2$  with almost surely bounded operator norm, we have*

$$Wx \equiv Wy,$$

*no matter how  $W$  is correlated with  $x$  and  $y$ .*

*In particular, this applies when  $W(n) = \frac{1}{\sqrt{n}} \text{iid}_{n \times n}(Z)$  where  $Z$  is a sub-Gaussian random variable with zero mean and unit variance.<sup>7</sup>*

*Proof.* The first statement is trivial since the definition of “vanishing” only depends on  $L^2$  norm. The second statement follows from well-known operator norm bounds on iid matrices with sub-Gaussian entries.  $\square$ 

<span id="page-64-0"></span>

### **4.3.4 Distributional Equivalence (aka Deequivalence)**

We will also need the distributional version of equivalence. In the simplest case, we have the following definition.

<span id="page-64-1"></span>**Definition 4.3.15.** For any multi-tensor  $x, y$  of the same shape, we say  $x$  and  $y$  are *distributionally equivalent, or deequivalent,* written

$$x \stackrel{d}{=} y,$$

if there exist multi-tensors  $\hat{x}, \hat{y}$  with  $\hat{x} \equiv x$  and  $\hat{y} \equiv y$  such that  $\hat{x} \stackrel{d}{=} \hat{y}$ .

Like for equivalence,  $x \stackrel{d}{=} y$  is a notion between multi-tensors as sequences, i.e., it should be read as  $\{x(n)\}_n \stackrel{d}{=} \{y(n)\}_n$ , NOT as a sequence of equivalences  $x(n) \stackrel{d}{=} y(n)$ , one for each  $n$ .

However, note that, contrary to equality, distributional equality in general is not reducible componentwise:  $(x^1, x^2) \stackrel{d}{=} (y^1, y^2)$  is usually stronger than the conjunction of  $x^1 \stackrel{d}{=} y^1$  and  $x^2 \stackrel{d}{=} y^2$ . Thus, we need to define a more general notion of distributional equivalence of list of objects.

<span id="page-64-4"></span>**Definition 4.3.16.** Suppose we have two lists of multi-tensors  $x^1, \dots, x^r$  and  $y^1, \dots, y^r$ , such that  $x^t$  and  $y^t$  have the same shape for every  $t$ , but their shapes can vary with  $t$ . We say  $(x^1, \dots, x^r)$  and  $(y^1, \dots, y^r)$  are *distributionally equivalent,* written

$$(x^1, \dots, x^r) \stackrel{d}{=} (y^1, \dots, y^r),$$

if there exist  $\hat{x}^t \equiv x^t, \hat{y}^t \equiv y^t$  for all  $t \in [r]$  such that  $(\hat{x}^1, \dots, \hat{x}^r) \stackrel{d}{=} (\hat{y}^1, \dots, \hat{y}^r)$ .

<span id="page-64-3"></span>

<sup>7</sup>We expect this operator norm bound to hold more generally for  $Z$  that is zero-mean, unit variance, and has finite fourth moment, due to [48]. But this result assumes the matrices  $W(n), n \geq 1$ , are upper left blocks of an infinite iid matrix. It should be possible to relax this assumption in [48], but since this is not crucial here, we will just leave this task to future works for which this is more critical.

<!-- page 66 -->

This definition is especially necessary for reasoning about the Gaussian conditioning trick inside the induction proof of the Master Theorem.

Finally, we note that, while Definition 4.3.16 seems to be strictly more general than Definition 4.3.15, in fact they are logically equivalent:

$$(x^1, \dots, x^r) \stackrel{d}{=} (y^1, \dots, y^r) \iff (x^1; \dots; x^r) \stackrel{d}{=} (y^1; \dots; y^r) \quad (4.4)$$
where the RHS uses [Definition 4.3.15](#) on semicolon products.<sup>8</sup> Nevertheless, we explicitly formulated [Definition 4.3.16](#) as it is more transparent.

As discussed above,  $(z, x) \stackrel{d}{=} (z', y)$  is strictly stronger than the conjunction of  $z \stackrel{d}{=} z'$  and  $x \stackrel{d}{=} y$ .

However, they are logically equivalent if we replace  $x \stackrel{d}{=} y$  with the *conditional deequivalence*  $x \stackrel{d}{=}_R y$ , as defined below, where  $R$  is the relation  $z \stackrel{d}{=} z'$ .

**Definition 4.3.17** (Conditional distributional equivalence). The expression  $R : z \stackrel{d}{=} z'$  means “we give the relation  $z \stackrel{d}{=} z'$  the name  $R$ .” In this case, we define  $x \stackrel{d}{=}_R y$  to mean  $(z, x) \stackrel{d}{=} (z', y)$ . This is called a *conditional deequivalence*.

More generally, if  $R : z \stackrel{d}{=}_{R'} z'$  is itself a conditional equivalence, we recursively define  $x \stackrel{d}{=}_R y$  to mean  $(z, x) \stackrel{d}{=}_{R'} (z', y)$ . Finally, when  $R = \emptyset$  is the empty relation (equivalence of nothing to nothing), we define  $x \stackrel{d}{=}_R y$  as just the unconditional deequivalence  $x \stackrel{d}{=} y$ .

For example, we may recursively write  $R_0 : \mathbf{x}_0 \stackrel{d}{=} \mathbf{y}_0$  and  $R_i : \mathbf{x}_i \stackrel{d}{=} _{R_{i-1}} \mathbf{y}_i$ . Then the conditional dequivalence  $R_i$  can be unpacked into  $(\mathbf{x}_0, \dots, \mathbf{x}_i) \stackrel{d}{=} (\mathbf{y}_0, \dots, \mathbf{y}_i)$ .

<span id="page-65-0"></span>

## Wasserstein Distance Interpretation

For two multi-tensors  $\mathbf{x}, \mathbf{y}$  of the same shape, thought of as sequences  $\{\mathbf{x}(n)\}_n, \{\mathbf{y}(n)\}_n$ , we may form a new sequence  $W_2(\mathbf{x}, \mathbf{y})$  of their Wasserstein distances  $\{W_2(\mathcal{D}_{\mathbf{x}(n)}, \mathcal{D}_{\mathbf{y}(n)})\}_n$ , where  $W_2$ 's underlying metric for each  $n$  is the scaled Euclidean distance  $d(\mathbf{x}, \mathbf{y}) = \sqrt{\langle \|\mathbf{x}_\alpha - \mathbf{y}_\alpha\|^2 \rangle_\alpha}$ , and  $\mathcal{D}_{\mathbf{x}(n)}, \mathcal{D}_{\mathbf{y}(n)}$  denote the measures of  $\mathbf{x}(n), \mathbf{y}(n)$ . Then,

$$\text{morally,} \quad \mathbf{x} \stackrel{\text{d}}{=} \mathbf{y} \iff W_2(\mathbf{x}, \mathbf{y}) = \tilde{O}(n^{-1/2}).$$
This is not exactly rigorous because Wasserstein distance is defined using expected movement while equivalence is defined using an almost sure notion of “vanishing.” This is a technical issue that can be sidestepped if one were to define Ousing convergence of expectations rather than almost sure. Since we will not actually use this Wasserstein distance interpretation in this work, we will not attempt to make this more formal. This connection is purely to aid the reader’s intuitive understanding.

## Basic Properties

Conditional dequivalence naturally inherits the basic properties of equivalence. Consider any conditional dequivalence named R. In summary, conditional dequivalence is preserved under:

1. “smooth” mapping  $\phi$ : (Proposition 4.3.18)
   1. (a) For example, if  $R' : \mathbf{x} \stackrel{d}{=}_R \mathbf{y}$  are all moment-bounded, then  $\phi(\mathbf{x}) \stackrel{d}{=}_R \phi(\mathbf{y})$ . This holds more generally for “smooth” nonlinear outer products.
2. averaging over  $[n]$ : (Lemma 4.3.19)

(a) If  $R' : \mathbf{x} \stackrel{d}{=}_R \mathbf{y}$ , then  $\langle \mathbf{x}_{\bullet\beta} \rangle_{\beta} \stackrel{d}{=}_{R'} \langle \mathbf{y}_{\bullet\beta} \rangle_{\beta}$ .

3. multiplication by operator-normed-bounded matrices: (Proposition 4.3.20)

<span id="page-65-1"></span>

<sup>8</sup>When  $\mathbf{x}^t$  all have the same number of  $n$ -dimensions, then  $(\mathbf{x}^1, \dots, \mathbf{x}^r) \stackrel{\text{d}}{=} (\mathbf{y}^1, \dots, \mathbf{y}^r)$  can be interpreted as distributional equivalence ala **Definition 4.3.15** of two multi-tensors fromed from concatenation. But in general  $\mathbf{x}^t$  have different number of  $n$ -dimensions for different  $t$ , where the semicolon product still applies.

<!-- page 67 -->

(a) If  $x, y$  are  $n$ -vectors with  $R' : x \stackrel{d}{=}_R y$  and  $W$  is an  $n$ -matrix that almost surely has bounded operator norm, then  $Wx \equiv_{R'} Wy$ . This holds in particular for  $W$  having iid, zero-mean entries of size  $\Theta(1/\sqrt{n})$ .

The formal statements are as follows. The proofs are all trivial given the corresponding statements in Section 4.3.3.

<span id="page-66-1"></span>**Proposition 4.3.18.** *Consider multi-tensors  $\mathbf{x}^t, \mathbf{y}^t \in \mathcal{S}_{\text{b}}^{s_t} \otimes \mathcal{V}_t$  for each  $t = 1, \dots, r$  and a function  $\psi(-; \dots; -) : \mathcal{V}_1 \oplus \dots \oplus \mathcal{V}_t \rightarrow \mathcal{V}'$ . Let  $R$  be any dequivalence. If  $\psi$  is pseudo-Lipschitz and  $R' : (\mathbf{x}^1, \dots, \mathbf{x}^r) \stackrel{\text{d}}{=}_R (\mathbf{y}^1, \dots, \mathbf{y}^r)$ , then*

$$\psi(\mathbf{x}^1; \dots; \mathbf{x}^r) \stackrel{\text{d}}{=}_{R'} \psi(\mathbf{y}^1; \dots; \mathbf{y}^r).$$
<span id="page-66-2"></span>**Lemma 4.3.19.** *Suppose  $\mathbf{x}, \mathbf{y} \in \mathcal{S}_b^* \otimes \mathcal{V}$  satisfy  $R' : \mathbf{x} \stackrel{d}{=}_R \mathbf{y}$  for some deequivalence  $R$ . Then, with  $\beta$  denoting any subset of indices,*

$$\langle \mathbf{x}_{\bullet\beta} \rangle_{\beta} \stackrel{d}{=}_R \langle \mathbf{y}_{\bullet\beta} \rangle_{\beta} ,$$
where  $\langle \mathbf{x}_{\bullet\beta} \rangle_{\beta}$  is the multi-tensor  $\mathbf{x}'$  with entries  $\mathbf{x}'_{\alpha} = \langle \mathbf{x}_{\alpha\beta} \rangle_{\beta}$ , and likewise for  $\langle \mathbf{y}_{\bullet\beta} \rangle_{\beta}$ .

<span id="page-66-3"></span>**Proposition 4.3.20.** *Given an  $n$ -matrix  $W \in \mathcal{S}_b^2$  with almost surely bounded operator norm and  $n$ -vectors  $x, y \in \mathcal{S}_b^1$  with  $R : x \stackrel{d}{=}_W y$ ,<sup>9</sup> we have*

$$Wx \stackrel{\text{d}}{=}_R Wy.$$

*In particular, this applies when  $W(n) = \frac{1}{\sqrt{n}} \text{iid}_{n \times n}(Z)$  where  $Z$  is a random variable with zero mean, unit variance, and finite fourth moment.*

<span id="page-66-0"></span>

## 4.4 Getting Equivalence From Distributional Equivalence

Here we discuss several situations, in order of easy to hard, that allow us to “upgrade” dequivalence to equivalence. The most important result (Lemma 4.4.5) in this section reads roughly as follows:

If  $\mathbf{x}$  is iid along the  $n$ -dimensions, then  $\langle \phi(\mathbf{x}; \mathbf{x}_{\beta_1}; \dots; \mathbf{x}_{\beta_r}) \rangle_{\beta} \equiv \langle \phi(\mathbf{x}; \mathbf{x}_{\beta_1}^{\mathbb{I}}; \dots; \mathbf{x}_{\beta_r}^{\mathbb{T}}) \rangle_{\beta}$  (where, recall, for each  $i$ ,  $\mathbf{x}^{\mathbb{I}}$  is an iid copy of  $\mathbf{x}$ , such that  $\mathbf{x}, \mathbf{x}^{\mathbb{I}}, \dots, \mathbf{x}^{\mathbb{T}}$  are mutually independent).

<span id="page-66-6"></span>**Trivial Conversion** Sometimes, we can directly convert  $\stackrel{d}{=}$  to  $\equiv$ :

**Proposition 4.4.1.** *If  $x \equiv^d y$  and, for each  $n$ ,  $\mathbf{y}(n)$  is deterministic, then  $x \equiv y$ .*

*Proof.* This just follows from that fact that, for any random vectors  $\mathbf{X}$  and  $\mathbf{Y}$ , if  $\mathbf{X} \stackrel{d}{=} \mathbf{Y}$  and  $\mathbf{Y}$  is deterministic, then  $\mathbf{X} \stackrel{\text{a.s.}}{=} \mathbf{Y}$ .  $\square$ 

Easy Conversion In other times, two objects formed from dequivalent ingredients are actually (absolutely) equivalent. This happens typically when we are averaging over many iid things, essentially because of the Law of Large Numbers. The most basic example is:

<span id="page-66-5"></span>**Lemma 4.4.2.** *Let  $Z \in \mathbb{R}$  be a random variable for whom moments of every order exists. Then, as elements of  $\mathcal{S}_b^0$ ,*

$$\langle \text{iid}(Z)_\alpha \rangle_\alpha \equiv \mathbb{E} Z.$$

Here  $\text{iid}(Z)$  is only well-defined up to distributional equality, so what we mean here is: whenever  $z \stackrel{\text{d}}{=} \text{iid}(Z)$ , we have  $\langle z_\alpha \rangle_\alpha \equiv \mathbb{E} Z$ . In other words, if  $z \stackrel{\text{d}}{=} z' \stackrel{\text{d}}{=} \text{iid}(Z)$ , then we in fact have

 $\langle z_\alpha \rangle_\alpha \equiv \langle z'_\alpha \rangle_\alpha$ , not just  $\equiv$ <sup>d</sup> as from [Lemma 4.3.19](#).

<span id="page-66-4"></span>

<sup>9</sup>  $x \stackrel{d}{=}_W y$  means dequivalence conditional on the trivial equivalence  $W \stackrel{d}{=} W$ .

<!-- page 68 -->

*Proof.* WLOG assume  $\mathbb{E} Z = 0$ . Then because  $Z$  has moments of every order, by [Lemma 4.1.3](#),  $Y \stackrel{\text{def}}{=} \frac{1}{\sqrt{n}} \sum_{\alpha} \text{iid}(Z)_{\alpha}$  has moments of every order  $p$  bounded by some constant  $C_p$  independent of  $n$ . To show  $\langle \text{iid}(Z)_{\alpha} \rangle_{\alpha} = \frac{1}{\sqrt{n}} Y$  is vanishing, we need to show that for every  $\epsilon > 0$ ,  $n^{1-\epsilon} \langle \text{iid}(Z)_{\alpha} \rangle_{\alpha}^2 = n^{-\epsilon} Y^2 \xrightarrow{\text{a.s.}} 0$ . But  $\mathbb{E} |n^{-\epsilon} Y^2|^p \leq C_{2p} n^{-\epsilon p}$  for every  $p > 0$ . In particular, taking  $p > 1/\epsilon$ , we can apply [Lemma 4.1.2](#) to get the desired result.  $\square$ 

<span id="page-67-2"></span>For example, we will frequently use the following corollary of this:

**Lemma 4.4.3.** *If  $\mathbf{x} \in \mathcal{S}_b^1 \otimes \mathbb{R}^k$  and  $\mathbf{y} \in \mathcal{S}_b^1 \otimes \mathbb{R}^l$  satisfy  $(\mathbf{x}, \mathbf{y}) \stackrel{\text{def}}{=} \text{iid}(\mathbf{X}, \mathbf{Y})$  for random vectors  $\mathbf{X} \in \mathbb{R}^k$ ,  $\mathbf{Y} \in \mathbb{R}^l$  with finite joint moments of every order, then*

$$\frac{1}{n} \mathbf{x}^{\top} \mathbf{y} \equiv \mathbb{E} \mathbf{X} \mathbf{Y}^{\top} \in \mathbb{R}^{k \times l}.$$

*In other words, the RHS has entries  $\mathbb{E} X^i Y^j$  for each  $i \in [k]$ ,  $j \in [l]$ .*

*Proof.* The  $(i, j)$ th entry of  $\frac{1}{n} \mathbf{x}^{\top} \mathbf{y}$  is just  $\langle x_{\alpha}^i y_{\alpha}^j \rangle_{\alpha} \stackrel{\text{def}}{=} \langle \text{iid}(X^i Y^j)_{\alpha} \rangle_{\alpha}$  which is equivalent to  $\mathbb{E} X^i Y^j$  by [Lemma 4.4.2](#). Then we can upgrade this to equivalence by [Proposition 4.4.1](#):  $(\frac{1}{n} \mathbf{x}^{\top} \mathbf{y})^{ij} \equiv \mathbb{E} X^i Y^j$ , as desired.  $\square$ 

**Medium Conversion** For our main theorem involving nonlinear outer products, we need the following (much stronger) generalization of [Lemma 4.4.2](#), which roughly says  $\langle \psi(\mathbf{x}; \text{iid}(\mathbf{Z})_{\alpha}) \rangle_{\alpha} \equiv \mathbb{E}_{\mathbf{Z}} \psi(\mathbf{x}; \mathbf{Z})$  in the simplest case.

<span id="page-67-1"></span>**Lemma 4.4.4.** *Let  $\mathbf{x} \in \mathcal{S}_b^{s_0} \otimes \mathcal{V}_0$  be moment-bounded. For each  $t = 1, \dots, r$ , let  $\mathbf{Z}^t \in \mathcal{V}_t$  be a (fixed-dimensional) random vector whose moments exist for all orders. Assume  $\mathbf{Z}^1, \dots, \mathbf{Z}^r$  are all mutually independent. For each  $t$ , define  $s_t \geq 1$  and  $\mathbf{z}^t \in \mathcal{S}^{s_t} \otimes \mathcal{V}_t$  such that  $\mathbf{z}^t \stackrel{\text{def}}{=} \text{iid}^{s_t}(\mathbf{Z}^t)$ . Assume  $\mathbf{x}, \mathbf{z}^1, \dots, \mathbf{z}^r$  are mutually independent. Let  $\psi : \mathcal{V}_0 \oplus \dots \oplus \mathcal{V}_r \rightarrow \mathcal{V}'$  be a pseudo-Lipschitz function. Then, with  $\beta_t \in [n]^{s_t}$  and  $\beta = \beta_1 \cdots \beta_r$ ,*

$$\langle \psi(\mathbf{x}; \mathbf{z}_{\beta_1}^1; \dots; \mathbf{z}_{\beta_r}^r) \rangle_{\beta} \equiv \Psi(\mathbf{x}) \in \mathcal{S}_b^{s_0} \otimes \mathcal{V}'$$

*where*

$$\Psi : \mathcal{V}_0 \rightarrow \mathcal{V}', \quad \Psi(\xi) \stackrel{\text{def}}{=} \mathbb{E} \psi(\xi; \mathbf{Z}^1; \dots; \mathbf{Z}^r),$$

*where the expectation is taken over  $\mathbf{Z}^1, \dots, \mathbf{Z}^r$ .*

As discussed above, this implies

<span id="page-67-0"></span>
$$\langle \psi(\mathbf{x}; \mathbf{z}_{\beta_1}^1; \dots; \mathbf{z}_{\beta_r}^r) \rangle_{\beta} \equiv \langle \psi(\mathbf{x}; \mathbf{z}_{\beta_1}^{1\mathbb{square}}; \dots; \mathbf{z}_{\beta_r}^{r\mathbb{square}}) \rangle_{\beta}, \quad (4.5)$$

which is an upgrade over the  $\stackrel{\text{def}}{=}$  from [Lemma 4.3.19](#).

*Proof.* WLOG assume  $\mathcal{V}' = \mathbb{R}$  since the general case follows from this componentwise. Furthermore, we will assume  $r = 1$  because the general case follows from this by induction. Let

$$\bar{\psi}(\xi; \zeta^1) \stackrel{\text{def}}{=} \psi(\xi; \zeta^1) - \Psi(\xi).$$

Then for any  $\xi$ ,  $\bar{\psi}(\xi; \mathbf{Z}^1)$  has mean zero (over the randomness of  $\mathbf{Z}^1$ ). Let

$$y \stackrel{\text{def}}{=} \langle \bar{\psi}(\mathbf{x}; \mathbf{z}_{\beta_1}^1) \rangle_{\beta_1} \in \mathcal{S}_b^{s_0}.$$

We want to show  $y$  is vanishing.

Notationally, we have usually written  $\mathbf{x}$  when we really mean  $\mathbf{x}(n)$ , the  $n$ th element of  $\mathbf{x}$  as sequence of tensors. This is not ambiguous typically, but here we do want to talk about both semantics. Therefore, in this proof, we will be explicit: for emphasis, we write  $\mathbf{x}[1, \infty) = \{x(n)\}_{n=1}^{\infty}$  for the sequence interpretation and still write just “ $\mathbf{x}$ ” for the  $n$ th element of it (with dependence on  $n$  suppressed as usual).

<!-- page 69 -->

Now, we will prove  $y$  is vanishing by showing that, with probability 1 on the distribution of  $\mathbf{x}[1, \infty)$ ,  $y$  is vanishing conditioned on  $\mathbf{x}[1, \infty)$ .

By [Lemma 4.1.3](#) applied to  $\bar{\psi}(\mathbf{x}_\alpha; \mathbf{z}_{\beta_1}^1)$  with fixed  $\alpha$  (using the independence of  $\mathbf{z}^1$  from  $\mathbf{x}$ ), we have

$$\mathbb{E}[y_\alpha^{2p} | \mathbf{x}_\alpha] \leq D_p(\mathbf{x}_\alpha) n^{-ps_1} \leq D_p(\mathbf{x}_\alpha) n^{-p}$$

for some polynomially-bounded function  $D_p : \mathcal{V}_0 \rightarrow \mathbb{R}$  independent of  $\alpha$ . (More specifically,  $D_p(\mathbf{x}_\alpha)$  is a polynomial in the moments of the random variable  $\psi(\mathbf{x}_\alpha; \mathbf{Z}^1)$  conditioned on  $\mathbf{x}_\alpha$ , which are themselves polynomially bounded functions of  $\mathbf{x}_\alpha$ ). Here we used the assumption that  $s_1 \geq 1$  in the 2nd inequality. Then

$$\mathbb{E}[\langle y_\alpha^{2p} \rangle_\alpha | \mathbf{x}] = \langle \mathbb{E}[y_\alpha^{2p} | \mathbf{x}_\alpha] \rangle_\alpha \leq n^{-p} \langle D_p(\mathbf{x}_\alpha) \rangle_\alpha.$$

Because  $\mathbf{x}$  is moment-bounded, so is  $\langle D_p(\mathbf{x}_\alpha) \rangle_\alpha \in \mathcal{S}^0$ , so that, for every  $\varepsilon > 0$ ,

$$n^{-\varepsilon} \langle D_p(\mathbf{x}_\alpha) \rangle_\alpha \xrightarrow{\text{a.s.}} 0.$$

Thus, for almost every sequence  $\mathbf{x}[1, \infty)$ ,

$$n^{-\varepsilon} \langle D_p(\mathbf{x}_\alpha) \rangle_\alpha \leq C_{p, \varepsilon}(\mathbf{x}[1, \infty)) \quad \text{for all } n$$

for some constant  $C_{p, \varepsilon}(\mathbf{x}[1, \infty))$  dependent on the whole sequence  $\mathbf{x}[1, \infty)$ . Then

$$n^{-\varepsilon} \mathbb{E}[\langle y_\alpha^{2p} \rangle_\alpha | \mathbf{x}[1, \infty)]] \leq C_{p, \varepsilon}(\mathbf{x}[1, \infty)) n^{-p} \quad \text{for all } n$$

satisfying [Proposition 4.3.8](#), implying  $y$  is vanishing conditioned on  $\mathbf{x}[1, \infty)$ . Since this argument holds for every  $\mathbf{x}[1, \infty)$  and every  $\varepsilon > 0$ , we have the desired result.  $\square$ 

**Advanced Conversion** In the most advanced case, we need [Eq. \(4.5\)](#) to hold even when the  $\mathbf{x}$  and  $\mathbf{z}^i$  are strongly correlated. This will turn out to be the most important case, since it forms the induction base for our main theorem.

<span id="page-68-0"></span>**Lemma 4.4.5** (IID Equivalence). *Let  $\mathbf{X} \in \mathbb{R}^k$  be a random vector whose moments exist for all orders. Let  $\mathbf{x} \in \mathcal{S}_b^1 \otimes \mathbb{R}^k$  satisfy  $\mathbf{x} \stackrel{\text{d}}{\equiv} \text{iid}(\mathbf{X})$ . Let  $\mathbf{c} \in \mathcal{S}_b^0 \otimes \mathbb{R}^l$  be such that  $\mathbf{c} \equiv \mathring{\mathbf{c}}$  for some deterministic  $\mathring{\mathbf{c}} \in \mathbb{R}^l$ .*

*Let  $\psi : (\oplus^{s+r} \mathbb{R}^k) \oplus \mathbb{R}^l \rightarrow \mathbb{R}$  be pseudo-Lipschitz. Then, with  $\beta = (\beta_1, \dots, \beta_r)$ <sup>10</sup>*

<span id="page-68-2"></span>
$$\langle \psi(\mathbf{x}; \dots; \mathbf{x}; \mathbf{x}_{\beta_1}; \dots; \mathbf{x}_{\beta_r}; \mathbf{c}) \rangle_\beta \equiv \langle \psi(\mathbf{x}; \dots; \mathbf{x}; \mathbf{x}_{\beta_1}^{\boxed{1}}; \dots; \mathbf{x}_{\beta_r}^{\boxed{r}}; \mathring{\mathbf{c}}) \rangle_\beta \quad (4.6)$$

*as elements of  $\mathcal{S}_b^s$  (where, recalling [Definition 4.2.5](#),  $\mathbf{x}^{\boxed{1}}, \dots, \mathbf{x}^{\boxed{r}}$  are iid copies of  $\text{iid}(\mathbf{X})$ , independent from  $\mathbf{x}$ ).*

We in fact don't need to assume  $\mathring{\mathbf{c}}$  is deterministic, but doing so simplifies the proof.

We remind the reader the notations in [Eq. \(4.6\)](#). To be very explicit, if  $s = 1$  and  $T = \langle \psi(\mathbf{x}; \mathbf{x}_{\beta_1}; \dots; \mathbf{x}_{\beta_r}; \mathbf{c}) \rangle_\beta \in \mathcal{S}_b^1$ , then each entry  $T_\alpha$  is

<span id="page-68-3"></span>
$$T_\alpha = \frac{1}{n^r} \sum_{\beta_1, \dots, \beta_r} \psi(x_\alpha^1, \dots, x_\alpha^k; x_{\beta_1}^1, \dots, x_{\beta_1}^k; \dots; x_{\beta_r}^1, \dots, x_{\beta_r}^k; c^1, \dots, c^l). \quad (4.7)$$

Likewise for  $\langle \psi(\mathbf{x}; \mathbf{x}_{\beta_1}^{\boxed{1}}; \dots; \mathbf{x}_{\beta_r}^{\boxed{r}}; \mathring{\mathbf{c}}) \rangle_\beta$ .

Intuitively, when all the  $\beta_1, \dots, \beta_r$  are distinct, then  $\mathbf{x}_{\beta_1}, \dots, \mathbf{x}_{\beta_r}$  are roughly independent as well, but this is obviously not the case when  $\beta_1, \dots, \beta_r$  are not distinct. However, among all possible values of the tuple  $(\beta_1, \dots, \beta_r)$ , the nondistinct ones constitute a minority, vanishing with  $n$ . Therefore, we hope to say that they contribute vanishingly to the sum [Eq. \(4.7\)](#) so as to establish [Eq. \(4.6\)](#).

By combining with [Lemma 4.4.4](#), we get

<span id="page-68-4"></span>**Lemma 4.4.6.** *In the same scenario as [Lemma 4.4.5](#), if  $s = 1$ , then*

$$\langle \psi(\mathbf{x}; \mathbf{x}_{\beta_1}; \dots; \mathbf{x}_{\beta_r}; \mathbf{c}) \rangle_\beta \equiv \Psi(\mathbf{x})$$

*where*

$$\Psi : \mathbb{R}^k \rightarrow \mathbb{R}, \quad \Psi(\mathbf{x}) \stackrel{\text{def}}{=} \mathbb{E}_{\boxed{1}, \dots, \boxed{r}} \psi(\mathbf{x}; \mathbf{X}^{\boxed{1}}; \dots; \mathbf{X}^{\boxed{r}}; \mathring{\mathbf{c}}), \forall \mathbf{x} \in \mathbb{R}^k,$$

*(with the expectation taken over  $\mathbf{X}^{\boxed{1}}; \dots; \mathbf{X}^{\boxed{r}}$ ).*

<span id="page-68-1"></span>

<sup>10</sup>The iid copies  $\mathbf{x}^{\boxed{1}}, \dots, \mathbf{x}^{\boxed{r}}$  are only well-defined up to distributional equality, so [Eq. \(4.6\)](#) should be read as: for any instantiation of  $\mathbf{x}^{\boxed{1}}, \dots, \mathbf{x}^{\boxed{r}}$ , the equivalence holds.

<!-- page 70 -->

<span id="page-69-0"></span>

## 4.4.1 Proof of Lemma 4.4.5

## Preliminary Reduction and Setup

We assume in the proof that $s = 1$, as the general case is a straightforward modification.

WLOG, we can assume  $\boldsymbol{x}$  is an iid copy of  $\text{iid}(\boldsymbol{X})$  by Proposition 4.3.11. Applying Proposition 4.3.11 again to  $\boldsymbol{c}$ , we see

$$\psi(\boldsymbol{x}; \boldsymbol{x}; \cdots; \boldsymbol{x}; \boldsymbol{c}) \equiv \psi(\boldsymbol{x}; \boldsymbol{x}; \cdots; \boldsymbol{x}; \mathring{\boldsymbol{c}}).$$

So we can assume WLOG  $\boldsymbol{c} = \mathring{\boldsymbol{c}}$  and furthermore just absorb it into  $\psi$  since  $\mathring{\boldsymbol{c}}$  is deterministic. It remains to show

$$\langle \psi(\boldsymbol{x}; \boldsymbol{x}_{\beta_1}; \cdots; \boldsymbol{x}_{\beta_r}) \rangle_{\boldsymbol{\beta}} \equiv \langle \psi(\boldsymbol{x}; \boldsymbol{x}_{\beta_1}^{\boxed{1}}; \cdots; \boldsymbol{x}_{\beta_r}^{\boxed{r}}) \rangle_{\boldsymbol{\beta}}.$$
Let  $\Delta \in \mathcal{S}_{\mathrm{b}}^{r+1}$  be the tensor

$$\Delta_{\alpha\boldsymbol{\beta}} = \Delta_{\alpha\beta_1 \cdots \beta_r} = \psi(\boldsymbol{x}_\alpha; \boldsymbol{x}_{\beta_1}; \cdots; \boldsymbol{x}_{\beta_r}) - \psi(\boldsymbol{x}_\alpha; \boldsymbol{x}_{\beta_1}^{\boxed{1}}; \cdots; \boldsymbol{x}_{\beta_r}^{\boxed{r}}).$$
Note the following properties of  $\Delta$ :

<span id="page-69-1"></span>Proposition 4.4.7. 1) If $\alpha$ does not appear in $\boldsymbol{\beta}$ and all indices in $\boldsymbol{\beta}$ are distinct, then $\mathbb{E} \Delta_{\alpha\boldsymbol{\beta}} = 0$. 2) If $\boldsymbol{\beta}'$ is another multi-index with the same property and that furthermore does not intersect $\boldsymbol{\beta}$, then $\Delta_{\alpha\boldsymbol{\beta}}$ and $\Delta_{\alpha\boldsymbol{\beta}'}$ are independent conditioned on $\boldsymbol{x}_\alpha$.

Then our goal is to show  $\langle \Delta_{\bullet\boldsymbol{\beta}} \rangle_{\boldsymbol{\beta}} \in \mathcal{S}_{\mathrm{b}}^1$  is vanishing, i.e., for any  $\epsilon > 0$ ,

<span id="page-69-3"></span>
$$n^{1-\epsilon} \left\langle \langle \Delta_{\alpha\boldsymbol{\beta}} \rangle_{\boldsymbol{\beta}}^2 \right\rangle_\alpha \xrightarrow{\text{a.s.}} 0.$$

By [Proposition 4.3.8](#), we just need to show there exist constants  $C_p$  for all integers  $p \geq 1$  such that

$$\mathbb{E} \left\langle \langle \Delta_{\alpha\boldsymbol{\beta}} \rangle_{\boldsymbol{\beta}}^{2p} \right\rangle_{\alpha} \leq C_p n^{-p} \quad (4.8)$$
for all n and p.

Fix  $n$  and  $p$ . Below, we shall bound each  $\langle \Delta_{\alpha\boldsymbol{\beta}} \rangle_{\boldsymbol{\beta}}^{2p}$  individually. By symmetry in  $\alpha$ , we WLOG fix  $\alpha = n$ . Let  $n'$  be the largest multiple of  $r$  smaller than  $n$ .

## The Core Insight

We succinctly overview the core insight here, with more explanation below. There are 3 steps of reasoning:

1. For large  $n$ ,  $\sum_{\boldsymbol{\beta}} \Delta_{\alpha\boldsymbol{\beta}}$  is dominated by the subset sum  $\sum_{\boldsymbol{\beta} \in \Gamma} \Delta_{\alpha\boldsymbol{\beta}}$  where  $\Gamma \subseteq [n']^r$  consists of all  $\boldsymbol{\beta}$  that do not contain repeating indices (i.e.,  $\beta_1, \dots, \beta_r$  are all distinct). (Note such  $\boldsymbol{\beta}$  does not contain  $\alpha$  either since  $\alpha = n > n'$  by assumption).

2. But by Ordered Baranyai's Theorem (Theorem 4.1.6), there is a partition of  $\Gamma$  into perfect matchings  $\Gamma_1, \Gamma_2, \dots$  i.e., such that each  $\Gamma_i$  consists of multi-indices  $\Gamma_i = \{\boldsymbol{\beta}^1, \dots, \boldsymbol{\beta}^{n'/r}\}$  and  $\boldsymbol{\beta}^1, \dots, \boldsymbol{\beta}^{n'/r}$  partition  $[n']$  (i.e., each  $\beta \in [n']$  appear in exactly one of  $\boldsymbol{\beta}^j$ ). For example, if  $n' = 4$  and  $r = 2$ , then  $\Gamma = \{(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)\} \cup \{\text{mirror image}\}$ . This is partitioned into the perfect matchings  $\{(1, 2), (3, 4)\} \sqcup \{(1, 3), (2, 4)\} \sqcup \{(1, 4), (2, 3)\}$  along with their mirror images. Back to the general case, we thus have

$$\sum_{\boldsymbol{\beta} \in \Gamma} \Delta_{\alpha\boldsymbol{\beta}} = \sum_i \sum_{\boldsymbol{\beta} \in \Gamma_i} \Delta_{\alpha\boldsymbol{\beta}}. \quad (4.9)$$

3. But, conditioned on  $\boldsymbol{x}_\alpha$ , each  $\sum_{\boldsymbol{\beta} \in \Gamma_i} \Delta_{\alpha\boldsymbol{\beta}}$  is a sum of independent, mean-zero random variables by [Proposition 4.4.7](#). Therefore it has typical size  $O(\sqrt{n'/r})$ which is just  $O(\sqrt{n})$  because  $r$  is constant. As a result, the whole sum [Eq. \(4.9\)](#) is of order  $n^{r-1/2}$  so that

<span id="page-69-2"></span>
$$n^{-r} \sum_{\boldsymbol{\beta} \in \Gamma} \Delta_{\alpha\boldsymbol{\beta}} = O(n^{-1/2}).$$

<!-- page 71 -->

$$\mathbb{E} \langle \Delta_{\alpha\beta} \rangle_{\beta}^{2p} \leq C_p n^{-p}$$

from which Eq. (4.8) would follow.

Of the 3 steps above, only 1 and 3 need further explanation. We do so below.

## Filling in the Details

**1. Sum Decomposition** Let  $R_1$  be the set of  $\beta$  that contains at least one of  $n' + 1, \dots, n$ . Let  $R_2$  be the set of  $\beta$  that contains repeating indices. Then the complement of  $\Gamma$  in  $[n]^r$  is a subset of  $R_1 \cup R_2$ . Now note that  $|R_1 \cup R_2| = \Theta(n^{r-1})$  (where the hidden constant can depend on  $r$  since  $r = \Theta(1)$ ). Furthermore, because  $\mathbf{X}$  (the distribution of  $\mathbf{x}$  and  $\mathbf{y}$ 's  $\alpha$ -slices) has all moments and  $\psi$  is pseudo-Lipschitz and thus polynomially bounded, there exist constants  $D_q$  for every  $q \geq 1$  such that for all  $\alpha, \beta$ , we have  $\mathbb{E}|\Delta_{\alpha\beta}|^q \leq D_q = O(1)$ . Therefore, we have

$$\mathbb{E}\left(\sum_{\beta \notin \Gamma} \Delta_{\alpha\beta}\right)^{2p} \leq |R_1 \cup R_2|^{2p-1} \mathbb{E} \sum_{\beta \notin \Gamma} \Delta_{\alpha\beta}^{2p} = O(n^{(r-1)(2p-1)+(r-1)}) = O(n^{(r-1)2p}).$$

Thus, after multiplying by  $(n^{-r})^{2p}$ , we get

$$\mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \notin \Gamma} \rangle_{\beta}^{2p} = O(n^{-2p}).$$

$$\begin{aligned}\mathbb{E} \langle \Delta_{\alpha\beta} \rangle_{\beta}^{2p} &= \mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \in \Gamma} + \Delta_{\alpha\beta} \mathbb{I}_{\beta \notin \Gamma} \rangle_{\beta}^{2p} \\&\leq C \mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \in \Gamma} \rangle_{\beta}^{2p} + C \mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \notin \Gamma} \rangle_{\beta}^{2p} \\&\leq C \mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \in \Gamma} \rangle_{\beta}^{2p} + O(n^{-2p})\end{aligned}$$

where  $C = 2^{2p-1}$  (by [Lemma 4.1.1](#)). Thus, to show [Eq. \(4.8\)](#), it suffices to show

$$\mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{1}_{\beta \in \Gamma} \rangle_{\beta}^{2p} \leq C_p n^{-p}$$

(for a different set of constants $C_p$ ).

**3. Bounding Moments** Let  $\langle - \rangle_{\beta \in \Gamma}$  denote average over  $\beta \in \Gamma$ . Recall that, by Ordered Baranyai's Theorem, we have partitioned  $\Gamma$  into  $\Gamma_1, \Gamma_2, \dots$  where each  $\Gamma_i$  consists of multi-indices  $\Gamma_i = \{\beta^1, \dots, \beta^{n'/r}\}$  such that  $\beta^1, \dots, \beta^{n'/r}$  partition  $[n']$ . Consequently, for each  $i$ ,  $\{\Delta_{\alpha\beta} : \beta \in \Gamma_i\}$  is mutually independent conditioned on  $\mathbf{x}_\alpha$ . We first deduce

$$\mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \in \Gamma} \rangle_{\beta}^{2p} \leq \mathbb{E} \langle \Delta_{\alpha\beta} \rangle_{\beta \in \Gamma}^{2p} = \mathbb{E} \left\langle \langle \Delta_{\alpha\beta} \rangle_{\beta \in \Gamma_i} \right\rangle_i^{2p} \leq \left\langle \mathbb{E} \langle \Delta_{\alpha\beta} \rangle_{\beta \in \Gamma_i}^{2p} \right\rangle_i$$

where the equality follows from Eq. (4.9) and the last inequality follows from power-mean inequality. Again, conditioned on  $\mathbf{x}_\alpha$ , each  $\langle \Delta_\alpha \beta \rangle_{\beta \in \Gamma_i}$  is a mean of independent, mean-zero random variables by Proposition 4.4.7. But by Lemma 4.1.3, there are real polynomially bounded functions  $F_p$  of  $\mathbf{x}_\alpha$  for each integer  $p$  such that  $\mathbb{E} \left[ \langle \Delta_\alpha \beta \rangle_{\beta \in \Gamma_i}^{2p} \mid \mathbf{x}_\alpha \right] < F_p(\mathbf{x}_\alpha) (n'/r)^{-p}$  simultaneously for every  $i$ .<sup>11</sup> Therefore, altogether,

$$\mathbb{E} \langle \Delta_{\alpha\beta} \mathbb{I}_{\beta \in \Gamma} \rangle_{\beta}^{2p} \leq C_p n^{-p}$$

where  $C_p = 2^p r^p \mathbb{E} F_p(\mathbf{x}_\alpha) = 2^p r^p \mathbb{E} F_p(\mathbf{X})$  (which is finite because  $\mathbf{X}$  has all moments, and where  $2^p \geq (n/n')^p$  is there as a loose conversion factor from  $n'$  to  $n$ ).

<span id="page-70-0"></span>

<sup>11</sup>Specifically, if  $H_\alpha$  is the random variable distributed identically as  $\Delta_{\alpha\beta}, \beta \in \Gamma$  (which have the same distribution for any  $\beta \in \Gamma$ ), then by [Lemma 4.1.3](#),  $F_p$  is a polynomial in the moments of  $H_\alpha$  conditioned on  $\mathbf{x}_\alpha$ , and these moments are themselves polynomially bounded in  $\mathbf{x}_\alpha$  because  $\psi$  is polynomially bounded.

<!-- page 72 -->

<span id="page-71-0"></span>

## 4.5 Matrix Pseudo-Inverse

<span id="page-71-5"></span>**Lemma 4.5.1.** Suppose<sup>12</sup>  $\Lambda \in \mathcal{S}_b^0 \otimes \mathbb{R}^{k \times k}$  such that  $\Lambda \equiv \mathring{\Lambda}$  for a deterministic  $\mathring{\Lambda} \in \mathbb{R}^{k \times k}$ .<sup>13</sup> If  $\mathring{\Lambda}$  is full rank, then

$$\Lambda^+ \equiv \mathring{\Lambda}^{-1}$$

as well.

*Proof.* Apply [Proposition 4.3.12](#) to  $\psi$  being the matrix pseudo-inverse function, which is locally Lipschitz at any full rank matrix.  $\square$ 

Earlier we defined spaces like  $\mathcal{S}^1 \otimes \mathbb{R}^k$  which roughly contains sequences (in  $n$ ) of  $n \times k$  matrices. Likewise, we can define  $\mathbb{R}^k \otimes \mathcal{S}^1$  which contain the transposes of  $\mathcal{S}^1 \otimes \mathbb{R}^k$ , i.e.,  $k \times n$  matrices.

<span id="page-71-7"></span>**Lemma 4.5.2.** Suppose  $\mathbf{X} \in \mathbb{R}^k$  is a random vector and  $\mathbf{x} \stackrel{\text{def}}{=} \text{iid}(\mathbf{X}) \in \mathcal{S}_b^1 \otimes \mathbb{R}^k$ .<sup>14</sup> If  $\mathbf{X}$  has moments of all orders and its covariance  $\Lambda \stackrel{\text{def}}{=} \mathbb{E} \mathbf{X} \mathbf{X}^\top \in \mathbb{R}^{k \times k}$  (which is deterministic, independent of  $n$ ) is full rank, then as elements of  $\mathcal{S}_b^1 \otimes \mathbb{R}^k$ ,<sup>15</sup>

$$n\mathbf{x}^{+\top} \equiv \mathbf{x}\Lambda^{-1} \stackrel{\text{def}}{=} n \text{iid}(\mathbf{X})^{+\top} \stackrel{\text{def}}{=} \text{iid}(\mathbf{X})\Lambda^{-1}. \quad (4.10)$$

Here  $n\mathbf{x}^{+\top}$  is the sequence  $n \mapsto n\mathbf{x}(n)^{+\top}$ , and likewise for  $n \text{iid}(\mathbf{X})^{+\top}$ ;  $\mathbf{x}\Lambda^{-1}$  at index  $n$  is the matrix multiplication between  $\mathbf{x}(n)$  (shape  $n \times k$ ) and  $\Lambda^{-1}$  (shape  $k \times k$ ).

Note that  $n\mathbf{x}^{+\top}$  is the correct scaling with  $n$  so that this matrix has  $\Theta(1)$  sized entries (it is elucidating to consider the example when  $k = 1$  and  $\mathbf{x}$  is just an  $n$ -vector).

*Proof.* Let  $\tilde{\mathbf{x}}$  be an instance of  $\text{iid}(\mathbf{X})$  such that  $\mathbf{x} \equiv \tilde{\mathbf{x}}$ .

By standard pseudo-inverse facts ([Section 4.1.1](#)),  $n\mathbf{x}^+ = (\frac{1}{n} \mathbf{x}^\top \mathbf{x})^+ \mathbf{x}^\top$ . By [Lemma 4.3.13](#),  $\frac{1}{n} \mathbf{x}^\top \mathbf{x} \equiv \frac{1}{n} \tilde{\mathbf{x}}^\top \tilde{\mathbf{x}}$ . By [Lemma 4.4.2](#),  $\frac{1}{n} \tilde{\mathbf{x}}^\top \tilde{\mathbf{x}} \equiv \mathbb{E} \mathbf{X} \mathbf{X}^\top = \Lambda$ . By [Lemma 4.5.1](#) and the nonsingularity of  $\Lambda$ , we have

<span id="page-71-10"></span>
$$\left( \frac{1}{n} \mathbf{x}^\top \mathbf{x} \right)^+ \equiv \Lambda^{-1}. \quad (4.11)$$

Therefore, since equivalence is preserved under matrix multiplication (which is certainly pseudo-Lipschitz; see [Proposition 4.3.11](#)), we have

$$n\mathbf{x}^{+\top} = \mathbf{x} \left( \frac{1}{n} \mathbf{x}^\top \mathbf{x} \right)^+ \equiv \mathbf{x}\Lambda^{-1} \stackrel{\text{def}}{=} \tilde{\mathbf{x}}\Lambda^{-1} \stackrel{\text{def}}{=} \text{iid}(\mathbf{X})\Lambda^{-1}$$

as desired.<sup>16</sup>  $\square$ 

<span id="page-71-11"></span>**Lemma 4.5.3.** In the setting of [Lemma 4.5.2](#), suppose there is additionally  $\mathbf{y} \in \mathcal{S}_b^1 \otimes \mathbb{R}^l$  such that  $(\mathbf{x}, \mathbf{y}) \stackrel{\text{def}}{=} \text{iid}(\mathbf{X}, \mathbf{Y})$  (as sequences in  $\mathcal{S}_b^1 \otimes (\mathbb{R}^k \oplus \mathbb{R}^l)$ ) for some (fixed wrt  $n$ ) random vector  $\mathbf{Y} \in \mathbb{R}^l$ . Then, as elements of  $\mathcal{S}_b^0 \otimes \mathbb{R}^{k \times l}$ ,<sup>17</sup>

$$\mathbf{x}^+ \mathbf{y} \equiv \Lambda^{-1} \Gamma \quad (4.12)$$

where  $\Gamma \in \mathbb{R}^{k \times l}$  is the deterministic matrix with entries  $\Gamma^{ij} \stackrel{\text{def}}{=} \mathbb{E} X^i Y^j$ .<sup>18</sup>

<span id="page-71-2"></span><span id="page-71-1"></span>

<sup>12</sup>i.e.,  $\Lambda(n)$  is a random  $k \times k$  matrix for each  $n$ ; c.f. [Definition 4.2.2](#)

<sup>13</sup>Recall this means the random sequence  $\Lambda$  is equivalent to the sequence that equals  $\mathring{\Lambda}$  identically; c.f. [Definition 4.2.4](#).

<span id="page-71-3"></span>

<sup>14</sup>i.e.,  $X$  is a sequence of random  $\mathbb{R}^{n \times k}$  matrices, distributionally equivalent to  $\text{iid}(\mathbf{X})$ ; c.f. [Definition 4.2.2](#)

<span id="page-71-6"></span><span id="page-71-4"></span>

<sup>15</sup>Recall, as discussed in [Definition 4.2.2](#),  $\mathcal{S}_b^1 \otimes \mathbb{R}^k$  means sequence in  $n$  of moment-bounded  $n \times k$  matrices.

<sup>16</sup>Technically, we need to check that  $\Lambda^{-1}$  and  $\tilde{\mathbf{x}}^\top$  are both moment-bounded for [Proposition 4.3.11](#) to apply. But this check passes trivially.

<span id="page-71-8"></span>

<sup>17</sup>Recall  $\mathcal{S}_b^0 \otimes \mathbb{R}^{k \times l}$  means sequence in  $n$  of moment-bounded  $k \times l$  matrices; c.f. [Definition 4.2.2](#)

<span id="page-71-9"></span>

<sup>18</sup>Note the RHS is just a deterministic  $\mathbb{R}^{k \times l}$  matrix, representing the constant sequence as in [Definition 4.2.4](#).

<!-- page 73 -->

*Proof.* let  $(\tilde{x}, \tilde{y})$  be an instance of  $\text{iid}(\mathbf{X}, \mathbf{Y})$  such that  $(\mathbf{x}, \mathbf{y}) \equiv (\tilde{x}, \tilde{y})$ . Then by standard pseudo-inverse facts (Section 4.1.1),

$$\mathbf{x}^+ \mathbf{y} = \left(\frac{1}{n} \mathbf{x}^\top \mathbf{x}\right)^{-1} \left(\frac{1}{n} \mathbf{x}^\top \mathbf{y}\right) \equiv \Lambda^{-1} \left(\frac{1}{n} \tilde{\mathbf{x}}^\top \tilde{\mathbf{y}}\right) \equiv \Lambda^{-1} \Gamma$$

where the first equivalence follows from Eq. (4.11) and Proposition 4.3.11, and the last equivalence follows from Lemma 4.4.2.  $\square$ 

<span id="page-72-0"></span>

## 4.6 Uniformized Tensor Programs

Here, we “uniformize” different variations of Tensor Programs, in the sense that we squash all the different instructions into a single step. This allows us to streamline the induction in our proofs.

<span id="page-72-1"></span>

### 4.6.1 Uniformized NETSOR $\top$

Given initial matrices  $A^1, \dots, A^L \in \mathbb{R}^{n \times n}$  and initial vectors  $g^1, \dots, g^{M_0} \in \mathbb{R}^n$ , consider the following iteration for  $i = M_0 + 1, \dots, M$  that generates new vectors  $g^{M_0+1}, \dots, g^M \in \mathbb{R}^n$ :

<span id="page-72-4"></span>
$$g_\alpha^i \leftarrow \sum_{\beta=1}^n W_{\alpha\beta}^i x_\beta^i, \quad \text{where } x_\alpha^i = \phi^i(g_\alpha^1, \dots, g_\alpha^{i-1}). \quad (4.13)$$

Here each  $\phi^i$  is a chosen scalar function with  $(i - 1)$  arguments and  $W^i$  is an  $n \times n$  matrix. Each matrix  $W^i$  equals to either some matrix  $A^j$  of the program or its transpose  $A^{j\top}$ . The matrices  $W^i$  for different  $i$  can possibly be the same. Thus each program is entirely determined by the data  $\{A^j\}_{j=1}^L \cup \{g^i\}_{i=1}^{M_0} \cup \{\phi^i\}_{i=M_0+1}^M$  along with the correspondence between  $W^i$  and  $A^j$  or  $A^{j\top}$ .

This type of program is obviously a subset of NETSOR $\top$  ([44]) but it’s also easy to see that they have the same expressive power.

<span id="page-72-2"></span>

### 4.6.2 Uniformized NE $\otimes$ OR $\top$

Now extend the previous formulation to include additionally initial scalars  $c^1, \dots, c^{M_0} \in \mathbb{R}$  and extend Eq. (4.13) to produce both a new vector  $g^i$  and a new scalar  $c^i$  at each step  $i = M_0 + 1, \dots, M$ :

$$g_\alpha^i \leftarrow \sum_{\beta=1}^n W_{\alpha\beta}^i x_\beta^i, \quad c^i \leftarrow \frac{1}{n} \sum_{\beta=1}^n x_\beta^i, \quad (4.14)$$

$$\text{where } x_\alpha^i = \frac{1}{n^i} \sum_{\beta} \phi^i(g_\alpha; g_\beta; \dots; g_{\beta_i}; c) \quad (4.15)$$

<span id="page-72-7"></span><span id="page-72-6"></span>
$$= \langle \phi^i(g_\alpha; g_{\beta_1}; \dots; g_{\beta_i}; c) \rangle_{\beta} \quad (4.16)$$

where  $\phi^i : \underbrace{\mathbb{R}^{i-1} \oplus \dots \oplus \mathbb{R}^{i-1}}_{i+2} \rightarrow \mathbb{R}$ , each  $\beta = (\beta_1, \dots, \beta_i)$  ranges over all tuples in  $[n]^i$ , and  $\mathbf{g} = (g^1, \dots, g^{i-1}), \mathbf{c} = (c^1, \dots, c^{i-1})$  at iteration  $i$ .

Here we are tying together the tensor order of  $\phi^i$  with the iteration index  $i$ , to simplify the formulation. But note that  $\phi^i$  can always ignore all but the first block of inputs, for example, to replicate Eq. (4.13). By the same reasoning as Section 4.6.1, this formulation of NE $\otimes$ OR $\top$  is equivalent to Definition 2.6.1.

<span id="page-72-3"></span>

### 4.6.3 Setup and Constructions

Below, we typically consider the following setup for both uniformized NETSOR $\top$  and uniformized NE $\otimes$ OR $\top$ . It is essentially the same as Setup 2.6.3 except that the initial scalars need to converge at the rate of  $\tilde{O}(n^{-1/2})$ . This is needed to prove the vectorwise convergence results below.

<span id="page-72-5"></span>**Setup 4.6.1.** *Assume*

<!-- page 74 -->

1. Every entry of every  $A^l$  is sampled iid from  $\mathcal{N}(0, 1/n)$ .
2. Every entry of every initial vector  $g^i$  is sampled iid from  $\mathcal{N}(0, 1)$ .
3. Each initial scalar  $c^i$  is  $\tilde{O}(n^{-1/2})$ .
4. All nonlinearities  $\phi^i$  are pseudo-Lipschitz.

In addition, since both uniformized  $\text{NETSOR}\top$  and uniformized  $\text{NE}\otimes\text{OR}\top$  are subsets of the  $\text{NE}\otimes\text{OR}\top$  language, the construction of kets in [Definition 2.6.5](#) make sense for both of them. Finally, in the context of  $n \rightarrow \infty$ , we think of the program's objects as sequences in  $n$ , i.e.,  $A^j \in \mathcal{S}^2$ ,  $g^i \in \mathcal{S}^1$ ,  $c^i \in \mathcal{S}^0$ .

<span id="page-73-0"></span>

## 4.7 NETSOR⊤ Master Theorem, Vectorwise Convergence

**Definition 4.7.1.** Consider a Tensor Program (of any variation). Let  $x^1, \dots, x^k$  be the set of all vectors in the program. Then we define  $(\mathring{x}^1, \dots, \mathring{x}^k)$  as iid  $(\|x^1\rangle, \dots, \|x^k\rangle)$ , i.e., each  $\alpha$ -slice  $(\mathring{x}_\alpha^1, \dots, \mathring{x}_\alpha^k)$  is an iid sample from  $(\|x^1\rangle, \dots, \|x^k\rangle)$ .<sup>19</sup>

Both  $\mathring{x}$  and  $\|x\|$  are “limits” of a vector  $x$  in some sense, but  $\mathring{x}$  always has the same shape as  $x$  (same for  $\mathring{\theta}$  for scalar  $\theta$ ) while  $\|x\|$  collapses the  $n$ -dimension. In this and the next section, we aim to show that  $x \stackrel{\text{d}}{=} \mathring{x}$  in different kinds of Tensor Programs. This essentially means that  $x$  and  $\mathring{x}$ , random vectors with larger and larger dimensions, become closer and closer in distribution as  $n \rightarrow \infty$  (see [Section 4.3.4](#)) — hence the *vectorwise convergence* in the section title.

<span id="page-73-4"></span>Theorem 4.7.2. Consider a NETSOR⊤ program in Setup 4.6.1. Consider any collection of vectors y 1 , . . . , yk in the program. Then they are moment-bounded and

$$(y^1, \dots, y^k) \stackrel{\text{d}}{=} (\mathring{y}^1, \dots, \mathring{y}^k).$$

In other words,  $(y^1, \dots, y^k)$  is distributed like  $n$  iid copies of  $(\|y^1\|, \dots, \|y^k\|)$ , modulo vanishing vectors. This is a stronger result than [44], at the cost of assuming faster convergence of initial scalars in Setup 4.6.1.

Remark 4.7.3. Let us comment that, in this proof, we do not use the property that equivalence is preserved under iid matrix multiplication Proposition 4.3.14 (this property is a crucial reason underlying the definition of “vanishing”), because of NETSOR⊤’s rank stability property. This however will be crucial in Section 4.8 to prove the analogous result for NE⊗OR⊤.

We recall some terminology from prior works.

Definition 4.7.4. A vector is called a G-var if it is an initial vector or generated by MatMul.

<span id="page-73-1"></span>

## 4.7.1 Proof Setup

We will nontrivially leverage parts of the Master Theorem proof in [44]. Our notation differs from there (hopefully improved for first time readers), but a mapping is provided in [Table 4.1](#). By [Proposition 4.3.18](#), it suffices to show this for all G-vars of the program, since other vectors are pseudo-Lipschitz images of G-vars. We furthermore WLOG assume the formulation in [Eq. \(4.13\)](#) and proceed to show this for vectors  $g^1, \dots, g^M$  (all G-vars in the program).

By the NETSOR $\top$  Master Theorem [44], we know that the matrices  $(\frac{1}{n}g^{i\top}g^j)_{i,j=1}^M$  and  $(\frac{1}{n}x^{i\top}x^j)_{i,j=1}^M$  converge almost surely to deterministic matrices  $\Omega \in \mathbb{R}^{M \times M}$  and  $\Xi \in \mathbb{R}^{M \times M}$ . By rank stability [44, see L.5], WLOG, we can assume

<span id="page-73-3"></span>Assumption 4.7.5. WLOG, we assume Ω and Ξ are both full rank.

<span id="page-73-2"></span>

19Note that $(\mathring{x}^1, \dots, \mathring{x}^k)$ is only well defined up to distributional equality, and thus it only makes sense to talk about them up to distributional equality or coarser notions like (conditional) dequivalence, but not up to equivalence.

<!-- page 75 -->

<span id="page-74-1"></span>

| [44] | Here |
|------|------|
| $x^i$ | $g^i$ |
| $y^i$ | $x^i$ |
| $u^j$ | $h^j$ |
| $v^j$ | $y^j$ |
| $h$ | $x$ |
| $g$ | $g$ |
| $\Upsilon$ | $\boldsymbol{x}^\top \boldsymbol{x}/n$ |
| $\mathring{\Upsilon}$ | $\langle \boldsymbol{x} \| \boldsymbol{x} \rangle$ |
| $\Lambda$ | $\boldsymbol{y}^\top \boldsymbol{y}/n$ |
| $\mathring{\Lambda}$ | $\langle \boldsymbol{y} \| \boldsymbol{y} \rangle$ |
| $\Gamma$ | $\boldsymbol{h}^\top \boldsymbol{x}/n$ |
| $\mathring{\Gamma}$ | $\langle \boldsymbol{h} \| \boldsymbol{x} \rangle$ |
| $\gamma$ | $\boldsymbol{x}^\top x/n$ |
| $\mathring{\gamma}$ | $\langle \boldsymbol{x} \| x \rangle$ |
| $\delta$ | $\boldsymbol{h}^\top x/n$ |
| $\mathring{\delta}$ | $\langle \boldsymbol{h} \| x \rangle$ |

Table 4.1: Notation mapping between [44] and here. We improved the notation to be more intuitive, leveraging our new bra-ket notation.

Indeed, [44, sec L.5] says that  $\Xi$  (resp.  $\Omega$ ) is singular iff there are linear dependencies (with constant coefficients) between  $x^i$ s (resp.  $g^i$ s), which we can get rid of by rewriting the program in the obvious way.<sup>20</sup>

We induct on  $i$ , starting from the base case  $i = M_0$ .

**Base Case:**  $i = M_0$ . This holds by [Setup 4.6.1](#) that the initial vectors are sampled iid.

<span id="page-74-3"></span>Inductive Step Here we assume the dequivalence

$$R : (g^1, \dots, g^i) \stackrel{\text{d}}{\equiv} (\mathring{g}^1, \dots, \mathring{g}^i) \quad (4.17)$$
as well as their moment-boundedness and we shall show

$$g^{i+1} {\stackrel{\text{d}}{\equiv}}_R \mathring{g}^{i+1},$$
and their moment-boundedness, where the conditional dequivalence can be unpacked into

$$(g^1, \dots, g^i, g^{i+1}) \stackrel{\text{d}}{\equiv} (\mathring{g}^1, \dots, \mathring{g}^i, \mathring{g}^{i+1}). \quad (4.18)$$

<span id="page-74-5"></span>For brevity, write  $g \stackrel{\text{def}}{=} g^{i+1}, x \stackrel{\text{def}}{=} x^{i+1}, W \stackrel{\text{def}}{=} W^{i+1}$  so that in this notation, by **Eq. (4.13)**,  $g = Wx$ .

<span id="page-74-4"></span>We apply Gaussian conditioning trick to obtain

$$(g^1, \dots, g^i, g) \stackrel{\text{d}}{=} (g^1, \dots, g^i, \omega + \sigma \Pi^\perp z) \quad (4.19)$$
where  $\omega \in \mathcal{S}^1$ ,  $\Pi^\perp \in \mathcal{S}^2$  and  $\sigma \in \mathcal{S}^0$  are functions of  $g^1, \dots, g^i$ , and  $z \in \mathcal{S}^1$ ,  $z \stackrel{\text{d}}{=} \text{iid}(\mathcal{N}(0, 1))$  is a fresh iid standard Gaussian vector, independent from everything else.

<span id="page-74-0"></span>

## 4.7.2 Proof Plan

Below, we will give the exact formulas for  $\omega$ ,  $\Pi^\perp$ ,  $\sigma$  and we will show that

<span id="page-74-2"></span>20Rank stability is a highly nontrivial but technical result of [44]. While seemingly small, it allows us to drastically simplify the proof because we do not have to think about “corner cases” where the rank of a matrix drops suddenly in the limit, which can lead to all kinds of pathological behaviors. Readers interested in full rigor should consult [44] for the proof of this result.

<!-- page 76 -->

1. there is a pseudo-Lipschitz function  $\psi : \mathbb{R}^i \rightarrow \mathbb{R}$  such that  $\omega \equiv \psi(g^1, \dots, g^i)^{21}$
2. there is a deterministic  $\mathring{\sigma} \in \mathbb{R}$  such that  $\sigma \equiv \mathring{\sigma}$ , and
3.  $\Pi^\perp z \equiv z$ .

These claims already imply that $g$ is moment-bounded. Furthermore, applying Eq. (4.17) and Proposition 4.3.18 to Eq. (4.19), the above claims imply

$$(g^1, \dots, g^i, g) \stackrel{\text{d}}{=} (\mathring{g}^1, \dots, \mathring{g}^i, \psi(\mathring{g}^1, \dots, \mathring{g}^i) + \mathring{\sigma}z)$$

Using the exact formulas below, by the same calculations of [44], the RHS can be shown to be $\stackrel{\text{d}}{=} (\mathring{g}^1, \dots, \mathring{g}^i, \mathring{g}^{i+1})$, yielding Eq. (4.18) as desired.22

<span id="page-75-0"></span>

## 4.7.3 Exact Formulas

**Preliminary Definitions** <span id="page-75-6"></span>We define the following objects.

- • Let  $J$  (resp.  $J'$ ) be the set of indices  $j \leq i$  such that  $W^j = W^{i+1}$  (resp.  $W^j = W^{i+1\top}$ ), so that  $g^j = Wx^j$  (resp.  $g^j = W^\top x^j$ ) by construction.
- • Let  $\mathbf{g} \in \mathcal{S}^1 \otimes \mathbb{R}^J$  (resp.  $\mathbf{x} \in \mathcal{S}^1 \otimes \mathbb{R}^J$ ) be the matrix with column vectors  $g^j$  (resp.  $x^j$ ) for all  $j \in J$ , so that  $\mathbf{g} = W\mathbf{x}$ . (Note  $\mathbf{g}$  is a distinct object from and does not contain  $\mathbf{g} = g^{i+1}$ ; likewise for  $\mathbf{x}$  and  $\mathbf{x} = x^{i+1}$ )
- • Likewise, let  $\mathbf{h} \in \mathcal{S}^1 \otimes \mathbb{R}^{J'}$  (resp.  $\mathbf{y} \in \mathcal{S}^1 \otimes \mathbb{R}^{J'}$ ) be the matrix with column vectors  $g^j$  (resp.  $x^j$ ) for all  $j \in J'$ , so that  $\mathbf{h} = W^\top \mathbf{y}$ .

**Exact Formulas** Then, by the same calculations as in [44],  $\omega, \Pi^\perp, \sigma$  have the following exact formulas:

$$\omega = (\boldsymbol{g}\boldsymbol{x}^+ + \boldsymbol{y}^{+\top}\boldsymbol{h}^\top - \boldsymbol{y}^{+\top}\boldsymbol{h}^\top \boldsymbol{x}\boldsymbol{x}^+)x \quad (4.20)$$

and

$$\sigma = \sqrt{\frac{\|\Pi^\perp_{\boldsymbol{x}} x\|^2}{n}} \quad (4.21)$$

with $\Pi^\perp_{\boldsymbol{x}} \stackrel{\text{def}}{=} I - \boldsymbol{x}\boldsymbol{x}^+$ and

$$\Pi^\perp \stackrel{\text{def}}{=} I - \boldsymbol{y}\boldsymbol{y}^+. \quad (4.22)$$

**Further Constructions** Now we further define $\mathring{\boldsymbol{g}}$ to be the matrix with column vectors $\mathring{g}^j$ for all $j \in J$; likewise we define $\mathring{\boldsymbol{x}}, \mathring{\boldsymbol{h}}, \mathring{\boldsymbol{y}}$. By induction hypothesis (Eq. (4.17)), we have

$$(\boldsymbol{g}, \boldsymbol{x}, \boldsymbol{h}, \boldsymbol{y}) {\stackrel{\text{d}}{\equiv}}_R (\mathring{\boldsymbol{g}}, \mathring{\boldsymbol{x}}, \mathring{\boldsymbol{h}}, \mathring{\boldsymbol{y}}) \quad (4.23)$$

because of Proposition 4.3.18 (as this relation is a pseudo-Lipschitz image of Eq. (4.17)).

Now note

<span id="page-75-5"></span><span id="page-75-4"></span><span id="page-75-3"></span>
$$\mathcal{S}^0 \otimes \mathbb{R}^{J \times J} \ni \frac{1}{n} \mathbf{x}^\top \mathbf{x} \equiv \langle \mathbf{x} \| \mathbf{x} \rangle \in \mathbb{R}^{J \times J}$$

by Eq. (4.23) and Lemma 4.4.3, where the RHS is a deterministic object independent of  $n$ . Likewise,

$$\mathcal{S}^0 \otimes \mathbb{R}^{J' \times J'} \ni \frac{1}{n} \mathbf{y}^\top \mathbf{y} \equiv \langle \mathbf{y} \| \mathbf{y} \rangle \in \mathbb{R}^{J' \times J'}.$$
But both  $\langle \mathbf{x} \| \mathbf{x} \rangle$  and  $\langle \mathbf{y} \| \mathbf{y} \rangle$  are principal submatrices of  $\Xi$  by construction, so by Sylvester's Criterion and Assumption 4.7.5,

$$\langle \mathbf{x} \| \mathbf{x} \rangle \text{ and } \langle \mathbf{y} \| \mathbf{y} \rangle \text{ are nonsingular.} \quad (4.24)$$
The significance of this is that now we can use [Lemma 4.5.3](#) on  $x$  and  $y$ .

<span id="page-75-2"></span><span id="page-75-1"></span><sup>21</sup>with  $\psi$  applied coordinatewise as usual

<sup>22</sup>In particular, we do not change any of the formulas for the large  $n$  limit in our induction; we only “upgrade the mode of convergence” to (distributional) equivalence. So it is easy to verify this claim.

<!-- page 77 -->

<span id="page-76-0"></span>

## 4.7.4 Showing 3)

## Using Eq. (4.22) and Lemma 4.5.3, we have

$$\Pi^\perp z = z - z - \mathbf{h} y^+ z \equiv z - \mathbf{h} \langle \mathbf{y} \| \mathbf{y} \rangle^{-1} \langle \mathbf{y} \| z \rangle$$

But  $\|z\|$  is independent from  $\|y\|$  (because  $z$  is independent from  $y$  by construction) and is distributed as  $\mathcal{N}(0, 1)$ , so the  $\langle y|z\rangle$  vanishes. In conclusion,

$$\Pi^\perp z \equiv z$$

as desired. This shows 3).

<span id="page-76-1"></span>

## 4.7.5 Showing 2)

Writing out the definition of  $\sigma^2$  (Eq. (4.21)), we see

$$\begin{aligned}\sigma^2 &= \frac{\|\Pi_{\mathbf{x}}^\perp x\|^2}{n} = \frac{1}{n}x^\top x - \left(\frac{1}{n}x^\top \mathbf{x}\right)(\mathbf{x}^+ x) \\&\equiv \frac{1}{n}x^\top x - \left(\frac{1}{n}x^\top \mathbf{x}\right) \langle \mathbf{x} \| \mathbf{x} \rangle^{-1} \langle \mathbf{x} \| x \rangle \\&\equiv \langle x \| x \rangle - \langle x \| \mathbf{x} \rangle \langle \mathbf{x} \| \mathbf{x} \rangle^{-1} \langle \mathbf{x} \| x \rangle \stackrel{\text{def}}{=} \mathring{\sigma}^2\end{aligned}$$

where the second line follows by Lemma 4.5.3, and the third line follows by Eq. (4.23) and Lemma 4.4.3.

Note that  $\mathring{\sigma}^2$  is deterministic. By [Assumption 4.7.5](#),  $\mathring{\sigma}^2 > 0$  (because  $\mathring{\sigma}$  is a  $1 \times 1$  Schur complement of  $\Xi$ ). Then the square root function is locally Lipschitz around  $\mathring{\sigma}^2$ . So by [Proposition 4.3.12](#), we get

$$\sigma \equiv \mathring{\sigma}.$$
<span id="page-76-2"></span>

## 4.7.6 Showing 1)

Finally, we can apply the same strategy to show  $\omega = Ex$  is equivalent to a linear combination of  $\mathring{g}$  and  $\mathring{y}$  with deterministic coefficients, albeit with slightly more calculations.

By Eq. (4.20), we can decompose

$$\begin{aligned}\omega &= (gx^+ + y^+\top h^\top - y^+\top h^\top xx^+)x \\&= A + B - C\end{aligned}$$

where

$$A \stackrel{\text{def}}{=} \boldsymbol{g}\boldsymbol{x}^+ x, \quad B \stackrel{\text{def}}{=} \boldsymbol{y}(\tfrac{1}{n}\boldsymbol{y}^\top \boldsymbol{y})^+(\tfrac{1}{n}\boldsymbol{h}^\top x), \quad C \stackrel{\text{def}}{=} \boldsymbol{y}(\tfrac{1}{n}\boldsymbol{y}^\top \boldsymbol{y})^+(\tfrac{1}{n}\boldsymbol{h}^\top \boldsymbol{x})(\boldsymbol{x}^+ x).$$

Then the same deduction as before (involving Lemma 4.4.3 and Lemma 4.5.3) shows

$$A \equiv g \langle x|x \rangle^{-1} \langle x|x \rangle, \quad B \equiv y \langle y|y \rangle^{-1} \langle h|x \rangle, \quad C \equiv y \langle y|y \rangle^{-1} \langle h|x \rangle \langle x|x \rangle^{-1} \langle x|x \rangle$$

Thus,  $A, B, C$ , and thus  $\omega$  are clearly equivalent to linear combinations of (the columns of)  $\mathbf{g}$  and  $\mathbf{y}$ . Consequently,  $\omega$  is also a pseudo-Lipschitz image of  $g^1, \dots, g^i$  because  $\mathbf{y}$  is. This proves 1).

<span id="page-76-3"></span>

## 4.8 NE⊗OR⊤ Master Theorem, Vectorwise Convergence

<span id="page-76-4"></span>**Definition 4.8.1** (Integrated Program). Given an uniformized  $\text{NE} \otimes \text{OR} \top$  program  $\pi$  (Eq. (4.14)), we construct a parallel *uniformized*  $\text{NETSOR} \top$  program  $\overline{\pi}$ , called the *integrated program*, as follows.  $\overline{\pi}$ 's vectors will be denoted with an underline  $\underline{g}^1, \dots, \underline{g}^{\overline{M}}$  (which will turn out to be equivalent to their counterparts without underlines).

- • The initial matrices of  $\pi$  and  $\overline{\pi}$  are identical and using the same symbols  $A^1, \dots, A^L$ .
- • The initial vectors  $\underline{g}^1, \dots, \underline{g}^{M_0}$  are the same as those of the original program  $g^1, \dots, g^{M_0}$ .

<!-- page 78 -->

- • new vectors  $\underline{g}^i$  for  $i = M_0 + 1, \dots, M$  are generated iteratively as follows: For each such  $i$ , define  $\underline{\phi}^i : \mathbb{R}^{i-1} \rightarrow \mathbb{R}$  by 
  $$\underline{\phi}^i(\mathbf{x}) \stackrel{\text{def}}{=} \mathbb{E}_{\boxed{1} \dots \boxed{i}} \phi^i(\mathbf{x}; \|\underline{\boldsymbol{g}}\rangle^{\boxed{1}}; \dots; \|\underline{\boldsymbol{g}}\rangle^{\boxed{i}}; \mathring{\boldsymbol{c}})$$
   for any  $\mathbf{x} \in \mathbb{R}^{i-1}$ , where  $\underline{\boldsymbol{g}}$  denotes  $(\underline{g}^1, \dots, \underline{g}^{i-1})$ ,  $\boldsymbol{c}$  denotes  $(c^1, \dots, c^{i-1})$ , and  $\phi^i$  is from Eq. (4.16). Then  $\underline{g}^i$  is generated as 
  $$\underline{g}_\alpha^i \leftarrow \sum_{\beta=1}^n W_{\alpha\beta}^i \underline{x}_\beta^i, \quad \text{where} \quad \underline{x}_\alpha^i = \underline{\phi}^i\left(\underline{\boldsymbol{g}}_\alpha\right).$$

Note all scalars  $c^i$  of  $\pi$  are replaced by their deterministic limits  $\mathring{c}^i \in \mathbb{R}$  as constructed in [Definition 2.6.5](#) and absorbed into the nonlinearities  $\underline{\phi}^i$ .

The name *integrated program* refers to the intuition that we are replacing the averaging  $\langle \phi^i(\boldsymbol{g}_\alpha; \boldsymbol{g}_{\beta_1}; \cdots; \boldsymbol{g}_{\beta_i}; \boldsymbol{c}) \rangle_{\boldsymbol{\beta}}$  with integration  $\mathbb{E}_{\boxed{1} \dots \boxed{i}} \phi^i(\boldsymbol{g}_\alpha; \|\boldsymbol{g}\rangle^{\boxed{1}}; \cdots; \|\boldsymbol{g}\rangle^{\boxed{i}}; \mathring{\boldsymbol{c}})$ .

<span id="page-77-0"></span>Lemma 4.8.2. Consider a uniformized $\text{NE} \otimes \text{OR} \top$ program $\pi$ in Setup 4.6.1 and its integrated $\text{NETSOR} \top$ program $\underline{\pi}$ as constructed above. Then for $\underline{\boldsymbol{g}} = (\underline{g}^1, \dots, \underline{g}^M)$, we have $\|\boldsymbol{g}\rangle \stackrel{\text{d}}{=} \|\underline{\boldsymbol{g}}\rangle$ (as random vectors in $\mathbb{R}^M$) and

$$\boldsymbol{g} \equiv \underline{\boldsymbol{g}} \stackrel{\text{d}}{\equiv} \mathring{\underline{\boldsymbol{g}}} \stackrel{\text{d}}{\equiv} \mathring{\boldsymbol{g}}.$$

In particular, this implies that for (non-uniformized)  $\text{NE} \otimes \text{OR} \top$  programs,  $\boldsymbol{x} \stackrel{\text{d}}{\equiv} \mathring{\boldsymbol{x}}$  for  $\boldsymbol{x}$  being the collection of all vectors, i.e., we have the vectorwise convergent version of the Master Theorem, a strengthening of the 2nd half of [Theorem 2.6.10](#) (which assumes initial scalars are  $\tilde{O}(n^{-1/2})$ ).

<span id="page-77-1"></span>Before we prove this, let us remark that Lemma 4.8.2 automatically tells us that identities of kets, such as [44, Lemma L.3], that hold for $\text{NETSOR} \top$ programs automatically hold for $\text{NE} \otimes \text{OR} \top$ programs: Lemma 4.8.3 ([44, Lemma L.3]). For any vectors $x, y$ and matrix $W$ in a $\text{NE} \otimes \text{OR} \top$ program, the following identities hold.

$$\begin{aligned}\langle x \| W y \rangle &= \langle W^\top x \| y \rangle \\ \langle x \| W y \hat{\rangle} &= \dot{\langle} W^\top x \| y \rangle\end{aligned}$$

*Proof of Lemma 4.8.2.* The distributional equality  $\|\boldsymbol{g}\rangle \stackrel{\text{d}}{=} \|\underline{\boldsymbol{g}}\rangle$  follows straightforwardly from the definition of these random vectors. Thus we also have  $\mathring{\boldsymbol{g}} \stackrel{\text{d}}{=} \mathring{\underline{\boldsymbol{g}}}$  (since they are just iid samples of  $\|\boldsymbol{g}\rangle$  and  $\|\underline{\boldsymbol{g}}\rangle$ ). We also have from Theorem 4.7.2 that  $\underline{\boldsymbol{g}} \stackrel{\text{d}}{\equiv} \mathring{\underline{\boldsymbol{g}}}$ . So it remains to prove that  $\boldsymbol{g} \equiv \underline{\boldsymbol{g}}$ .

We will induct on  $i$  to show that  $(g^1, \dots, g^i) \equiv (\underline{g}^1, \dots, \underline{g}^i)$ . Note that, by [Proposition 4.3.11](#), this implies  $(x^1, \dots, x^{i+1}) \equiv (\underline{x}^1, \dots, \underline{x}^{i+1})$ , and by [Lemma 4.3.13](#), this also implies  $(c^1, \dots, c^{i+1}) \equiv (\mathring{c}^1, \dots, \mathring{c}^{i+1})$ .

The base case of  $i = M_0$  is trivial since both programs share their initial vectors.

Assuming the induction hypothesis for  $i$  (i.e.,  $(g^1, \dots, g^i) \equiv (\underline{g}^1, \dots, \underline{g}^i)$ ), we shall prove it's also true for  $i + 1$ : i.e., we need to show  $g^{i+1} \equiv \underline{g}^{i+1}$  in addition.

For brevity, write  $\phi = \phi^{i+1}, \underline{\phi} = \underline{\phi}^{i+1}, W = W^{i+1}, x = x^{i+1}$ . Let  $\boldsymbol{g}$  denote  $(g^1, \dots, g^i)$ ; likewise for  $\underline{\boldsymbol{g}}$ . Let  $\boldsymbol{c}$  denote  $(c^1, \dots, c^i)$  and  $\mathring{\boldsymbol{c}}$  denote  $(\mathring{c}^1, \dots, \mathring{c}^i)$ . Then since  $\boldsymbol{g} \equiv \underline{\boldsymbol{g}}$  and  $\boldsymbol{c} \equiv \mathring{\boldsymbol{c}}$  by IH, we have by [Proposition 4.3.11](#) that

$$\phi(\boldsymbol{g}; \dots; \boldsymbol{g}; \boldsymbol{c}) \equiv \phi(\underline{\boldsymbol{g}}; \dots; \underline{\boldsymbol{g}}; \mathring{\boldsymbol{c}}) \in \mathcal{S}_{\mathrm{b}}^{i+2}.$$

Finally, by [Lemma 4.4.6](#), we get

$$\langle \phi(\underline{\boldsymbol{g}}; \underline{\boldsymbol{g}}_{\beta_1}; \dots; \underline{\boldsymbol{g}}_{\beta_i}; \mathring{\boldsymbol{c}}) \rangle_{\boldsymbol{\beta}} \equiv \mathbb{E}_{\boxed{1} \dots \boxed{i}} \phi(\underline{\boldsymbol{g}}; \|\underline{\boldsymbol{g}}\rangle^{\boxed{1}}; \dots; \|\underline{\boldsymbol{g}}\rangle^{\boxed{i}}; \mathring{\boldsymbol{c}}) = \underline{\phi}^{i+1}(\underline{\boldsymbol{g}}; \mathring{\boldsymbol{c}}) = \underline{x}.$$

<!-- page 79 -->

So, altogether,

$$x = \langle \phi(\mathbf{g}; \mathbf{g}_{\beta_1}; \dots; \mathbf{g}_{\beta_i}; \mathbf{c}) \rangle_{\beta} \equiv \underline{x}.$$

Finally, by [Proposition 4.3.14](#), we arrive at

$$g^{i+1} = Wx \equiv W\underline{x} = \underline{g}^{i+1}$$

as desired.  $\square$ 

*Remark 4.8.4.* In this proof, the preservation of equivalence under iid matrix multiplication [Proposition 4.3.14](#) (proved using off-the-shelf operator norm tail bounds) is crucial. It allowed us to circumvent a complex (and probably ill-fated) Gaussian conditioning argument inside a larger, more involved induction loop. This preservation property is a key factor behind the [Definition 4.3.5](#) of “vanishing.” The slight downside to this is that initial scalars need to be  $\tilde{O}(n^{-1/2})$  (to get the equivalence going in the first place), but that is satisfied most of the time in practice.

<span id="page-78-0"></span>

## 4.9 Proof of $\text{NE} \otimes \text{OR} \top$ Master Theorem [Theorem 2.6.10](#)

With [Lemma 4.8.2](#), the only things left to prove are: 1) We can weaken the requirement that the initial scalars are  $\tilde{O}(n^{-1/2})$  ([Definition 1.2.5](#)) to just that they converge to 0 almost surely; in turn the conclusion needs to be weakened as well to almost sure convergence instead of the stronger  $\tilde{O}(n^{-1/2})$  convergence. 2) We can swap the Gaussian setup [Setup 2.6.3](#) with the non-Gaussian setup [Setup 2.6.4](#) and not only still obtain all of the above results but also show all scalars converge in  $L^p$  as well, for all  $p \in [1, \infty)$ .

<span id="page-78-1"></span>

### 4.9.1 Relaxing Initial Scalar Requirement

This will follow from the “uniformly locally Lipschitz” property of  $\text{NE} \otimes \text{OR} \top$  programs: For any scalar  $\theta$  in a program, we can treat  $\theta$  as a random function  $\theta_n(c)$  of initial scalars  $c$  (with randomness coming from sampling of initial matrices and vectors) for any finite  $n$ . Then for any  $c$ , there is a neighborhood of  $c$  and a constant  $L > 0$  such that  $\theta_n$  is almost surely Lipschitz for all  $n$  on that neighborhood with Lipschitz constant  $L$ .

This property in particular implies that  $\theta_n$  is equicontinuous over  $n$  almost surely, and thus how fast or slow  $c_n$  converges to  $\mathring{c}$  does not affect the limit  $\lim_{n \rightarrow \infty} \theta_n(c_n)$ .

This “uniformly locally Lipschitz” property can be shown by proving a sub-Weibull<sup>23</sup> tail bound on the convergence of any scalar in a program, and then performing a chaining argument [37]. The full details will be given in a future paper.<sup>24</sup>

<span id="page-78-2"></span>

### 4.9.2 Proof of Non-Gaussian $\text{NE} \otimes \text{OR} \top$ Master Theorem

The non-Gaussian  $\text{NETSOR} \top$  Master Theorem ([12]) states that, under [Setup 2.6.4](#), the scalars of the program converge almost surely and in  $L^p$  for every  $p \in [1, \infty)$ . Our goal here is to adapt its proof to the more general  $\text{NE} \otimes \text{OR} \top$  case.

The overarching proof strategy of the non-Gaussian  $\text{NETSOR} \top$  Master Theorem was to smoothly interpolate between the non-Gaussian program and the Gaussian program (c.f. [12, Defn 5.1]) and to show that for large enough  $n$ , the scalars of the program do not change much along this interpolation. In fact, the total change along this interpolation is  $\tilde{O}(n^{-1/2})$  (see the last chain of equation/inequalities before [12, Sec 5.1]). So if we can adapt all of the reasoning to  $\text{NE} \otimes \text{OR} \top$ , then we can obtain the  $\tilde{O}(n^{-1/2})$  convergence in [Theorem 2.6.10](#) as well under [Setup 2.6.4](#).

The key technical insight enabling all of this is a bound on the moments of mixed derivatives of a non-Gaussian program’s scalars and vectors against the program’s matrices.

<span id="page-78-3"></span>

<sup>23</sup>i.e., the probability of deviating  $t$  away from the limit is bounded by a function of the form  $\exp(-C(nt)^\alpha)$  for some power  $\alpha > 0$  (usually  $< 1$ ).

<span id="page-78-4"></span>

<sup>24</sup>Note that only the Dynamical Dichotomy Theorem (i.e., classification of abcd-parametrizations) needs to deal with initial scalars that converge slower than  $\tilde{O}(n^{-1/2})$ . In particular, the  $\text{NT}$  and  $\mu$ -limits only need the version of the Master Theorem with  $\tilde{O}(n^{-1/2})$  initial scalars.

<!-- page 80 -->

To obtain the non-Gaussian  $\text{NE} \otimes \text{OR} \top$  Master Theorem, the main task is to generalize this key technical insight, with which the interpolation trick carries over to our case easily. This is done in [Lemmas 4.9.2](#) and [4.9.3](#) below, which are useful in their own right beyond this context. The full proof of the non-Gaussian Master Theorem can be then be straightforwardly adapted from [12].

<span id="page-79-2"></span>**Setup 4.9.1.** *Consider [Setup 2.6.4](#), but allow the variances of matrix entries to differ from  $n^{-1}$  but still bounded above by  $\nu_2 n^{-1}$  for some  $\nu_2 > 0$  common to all matrix entries.*

Below, we invoke the notion of *oblivious constants* from [12, Defn I.1]. This is a technical notion needed to finish the proof of the the non-Gaussian Master Theorem, but the first time readers can ignore the comments on oblivious constants.

<span id="page-79-0"></span>**Lemma 4.9.2** (Expected Smoothness of Vectors). *Consider a  $\text{NE} \otimes \text{OR} \top$  program under [Setup 4.9.1](#). Then, for any polynomially smooth  $\psi : \mathbb{R}^{rM+M} \rightarrow \mathbb{R}$ , any  $p \geq 1$ , and any multiset  $\mathcal{P}$  of the program's matrix entries  $\{W_{\alpha\beta}\}_{\alpha, \beta, W \in \mathcal{W}}$ ,*

$$\sup_{\alpha \in [n]^r} \mathbb{E} |\partial^{\mathcal{P}} \psi(\mathbf{g}_{\alpha_1}; \cdots; \mathbf{g}_{\alpha_r}; \mathbf{c})|^p = O(1) \quad \text{as } n \rightarrow \infty. \quad (4.25)$$

where constant in the big-O is  $(p, \mathcal{P})$ -oblivious wrt  $\psi$  and the program.

This generalizes [12, Lemma I.3] to  $\text{NE} \otimes \text{OR} \top$ .

*Proof.* In the original proof in [12, Sec I], replace  $\phi(x^1, \dots, x^k)$  with  $\phi(x^1; \cdots; x^k)$  everywhere. As the original proof essentially factors through arguments about the “supremum” over all indices  $\alpha \in [n]$ , it can be adapted straightforwardly to the “supremum” over all multi-indices  $\alpha \in [n]^r$ .  $\square$ 

<span id="page-79-1"></span>**Lemma 4.9.3** (Expected Smoothness of Scalars). *Consider a program in [Setup 4.9.1](#). Then for any  $p \geq 1$ , any nonempty multiset  $\mathcal{P}$  of the program's matrix entries  $\{W_{\alpha\beta}\}_{\alpha, \beta, W \in \mathcal{W}}$ , and any scalar  $c$  of the program,*

$$\mathbb{E} |\partial^{\mathcal{P}} c|^p = O(n^{-p}) \quad \text{as } n \rightarrow \infty. \quad (4.26)$$

Furthermore, the constant in the big-O is  $(p, \mathcal{P})$ -oblivious wrt the program.

This generalizes [12, Lemma J.6] to  $\text{NE} \otimes \text{OR} \top$ .

*Proof.* Construct the backpropagation program ([Definition 2.9.14](#)), which is another  $\text{NE} \otimes \text{OR} \top$  program. Then proceed as in the proof of [12, Lemma J.6].  $\square$ 

<!-- page 81 -->

<span id="page-80-0"></span>

## Chapter 5

## Experiments

<span id="page-80-1"></span>

## 5.1 Numerical Verification

We perform numerical experiments to validate our theory. It is intractable to compute the exact infinite-width limits for general Q, since the expectations required to evaluate the infinite-width dynamics in both limits do not admit an analytical solution (even for the Neural Tangent Limit). We thus employ Monte Carlo simulations to approximate these expectations.

We test **Theorem 2.4.9** and **Theorem 2.7.3** by training ReLU MLPs ( $L = 4$  for NTP and  $L = 2$  for  $\mu$ P) on  $\mathbb{R}^{10}$  Gaussian inputs and a unit output. We use the standard L2 loss function, regressing to random targets. We train networks with different widths using the Adam optimizer with a learning rate of  $\eta = 0.2$  and  $\epsilon = 10^{-4}$ , using 100 training samples and conducting 10 trials for each width. To account for varying initial outputs and loss derivatives per weight initialization, we subtract the initialized network output from the output for each sample, ensuring that the output is zero at initialization for all inputs.

We approximate the infinite-width training dynamics by estimating the expectations in Definition 2.4.4 and Theorem 2.7.3 using Monte Carlo simulations. As the initial loss derivatives are deterministic with zero outputs, the infinite-width dynamics can be estimated without actually constructing a network. To compare the finite and infinite width neural networks’ evolution, we assess the output on random inputs at each iteration. Our results are summarized in Fig. 5.1 and Fig. 5.2. As anticipated, the training dynamics converge to the infinite-width dynamics as the width increases.

<!-- page 82 -->

<span id="page-81-0"></span>![](../../figures/TENSOR_PROGRAMS_IVB_ADAPTIVE_OPTIMIZATION_IN_THE_INFINITE-WIDTH_LIMIT/_page_81_Figure_30.jpeg)

Figure 5.1: Adam training dynamics of finite and infinite-width networks in NTP. We train networks of widths 64 (a), 512 (b), 7000 (c), and track the outputs for 4 random inputs (one per row) at each iteration as the network trains. We compute the output distribution over 10 independent runs for each network, and compare with the infinite-width dynamics (black curve). As the width grows, the network function converges to that of the infinite-width dynamics captured in [Theorem 2.4.9](#).

<!-- page 83 -->

<span id="page-82-0"></span>![](../../figures/TENSOR_PROGRAMS_IVB_ADAPTIVE_OPTIMIZATION_IN_THE_INFINITE-WIDTH_LIMIT/_page_82_Figure_32.jpeg)

Figure 5.2: Adam training dynamics of finite and infinite-width networks in  $\mu$ P. We train networks of widths 64 (a), 512 (b), 7000 (c), and track the outputs for 4 random inputs (one per row) at each iteration as the network trains. We compute the output distribution over 10 independent runs for each network, and compare with the infinite-width dynamics (black curve). As the width grows, the network function converges to that of the infinite-width dynamics captured in Theorem 2.7.3.

<!-- page 84 -->

## Acknowledgements

In alphabetical order, we would like to thank Jeremy Bernstein, Nikhil Ghosh, Dror Ironi, Ariel Landau, Sadhika Malladi, Jamie Simon, and Josh Susskind for providing insightful comments and discussion.

<!-- page 85 -->

<span id="page-84-16"></span><span id="page-84-15"></span><span id="page-84-14"></span><span id="page-84-13"></span><span id="page-84-12"></span><span id="page-84-11"></span><span id="page-84-10"></span><span id="page-84-9"></span><span id="page-84-8"></span><span id="page-84-7"></span><span id="page-84-6"></span><span id="page-84-5"></span><span id="page-84-4"></span><span id="page-84-3"></span><span id="page-84-2"></span><span id="page-84-1"></span><span id="page-84-0"></span>

## Bibliography

[1] Sina Alemohammad, Zichao Wang, Randall Balestriero, and Richard Baraniuk. The recurrent neural tangent kernel. ArXiv, abs/2006.10246, 2021. [2] Zeyuan Allen-Zhu, Yuanzhi Li, and Zhao Song. A convergence theory for deep learning via over-parameterization. ArXiv, abs/1811.03962, 2019. [3] Sanjeev Arora, S. Du, Wei Hu, Zhiyuan Li, R. Salakhutdinov, and Ruosong Wang. On exact computation with an infinitely wide neural net. In NeurIPS, 2019. [4] Jeremy Bernstein, Yu-Xiang Wang, Kamyar Azizzadenesheli, and Anima Anandkumar. signSGD: Compressed Optimisation for Non-Convex Problems, February 2018. URL https://arxiv.org/abs/1802.04434v3. [5] Jeremy Bernstein, Arash Vahdat, Yisong Yue, and Ming-Yu Liu. On the distance between two neural networks and the stability of learning. arXiv:2002.03432 [cs, math, stat], January 2021. URL http://arxiv.org/abs/2002.03432. [6] Simon Carbonnelle and Christophe De Vleeschouwer. Layer rotation: a surprisingly powerful indicator of generalization in deep networks? arXiv:1806.01603 [cs, stat], July 2019. URL http://arxiv.org/abs/1806.01603. [7] Lénaïc Chizat and Francis R. Bach. On the global convergence of gradient descent for overparameterized models using optimal transport. In NeurIPS, 2018. [8] Lénaïc Chizat, Edouard Oyallon, and Francis R. Bach. On lazy training in differentiable programming. In NeurIPS, 2019. [9] Timothy Dozat. Incorporating nesterov momentum into adam. 2016. [10] Simon Shaolei Du, Kangcheng Hou, Barnabás Póczos, Ruslan Salakhutdinov, Ruosong Wang, and Keyulu Xu. Graph neural tangent kernel: Fusing graph neural networks with graph kernels. ArXiv, abs/1905.13192, 2019. [11] John C. Duchi, Elad Hazan, and Yoram Singer. Adaptive subgradient methods for online learning and stochastic optimization. In J. Mach. Learn. Res., 2010. [12] Eugene Golikov and Greg Yang. Non-Gaussian Tensor Programs. October 2022. URL https://openreview.net/forum?id=AcHUIG2wA8-. [13] Boris Hanin and Mihai Nica. Finite depth and width corrections to the neural tangent kernel. ArXiv, abs/1909.05989, 2020. [14] Geoffrey E. Hinton and R. Neal. Bayesian learning for neural networks. 1995. [15] Jiri Hron, Yasaman Bahri, Jascha Narain Sohl-Dickstein, and Roman Novak. Infinite attention: Nngp and ntk for deep attention networks. In ICML, 2020. [16] Jiaoyang Huang and H. T. Yau. Dynamics of deep neural networks and neural tangent hierarchy. ArXiv, abs/1909.08156, 2020. [17] Xiaoshan Huang, Felipe Pérez, Jimmy Ba, and Maksims Volkovs. Improving transformer optimization through better initialization. In ICML, 2020.

<!-- page 86 -->

[18] Arthur Jacot, Franck Gabriel, and Clément Hongler. Neural tangent kernel: convergence and generalization in neural networks (invited paper). Proceedings of the 53rd Annual ACM SIGACT Symposium on Theory of Computing, 2018. [19] Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. CoRR, abs/1412.6980, 2015. [20] Jaehoon Lee, Y. Bahri, Roman Novak, S. Schoenholz, Jeffrey Pennington, and Jascha Sohl- Dickstein. Deep neural networks as gaussian processes. ArXiv, abs/1711.00165, 2018. [21] Jaehoon Lee, Lechao Xiao, Samuel S. Schoenholz, Yasaman Bahri, Jascha Sohl-Dickstein, and Jeffrey Pennington. Wide neural networks of any depth evolve as linear models under gradient descent. ArXiv, abs/1902.06720, 2019. [22] Etai Littwin, T. Galanti, and L. Wolf. On random kernels of residual architectures. arXiv: Learning, 2020. [23] Etai Littwin, Tomer Galanti, Lior Wolf, and Greg Yang. On infinite-width hypernetworks. arXiv: Learning, 2020. [24] Etai Littwin, Omid Saremi, Shuangfei Zhai, Vimal Thilak, Hanlin Goh, Joshua M. Susskind, and Greg Yang. Implicit Acceleration and Feature Learning in Infinitely Wide Neural Networks with Bottlenecks, July 2021. URL http://arxiv.org/abs/2107.00364. arXiv:2107.00364 [cs]. [25] Liyuan Liu, Xiaodong Liu, Jianfeng Gao, Weizhu Chen, and Jiawei Han. Understanding the difficulty of training transformers. ArXiv, abs/2004.08249, 2020. [26] Yang Liu, Jeremy Bernstein, Markus Meister, and Yisong Yue. Learning by Turning: Neural Architecture Aware Optimisation. arXiv:2102.07227 [cs], September 2021. URL http: //arxiv.org/abs/2102.07227. [27] Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. In International Conference on Learning Representations, 2017. [28] Sadhika Malladi, Alexander Wettig, Dingli Yu, Danqi Chen, and Sanjeev Arora. A Kernel-Based View of Language Model Fine-Tuning, October 2022. URL https://arxiv.org/abs/2210. 05643v3. [29] A. Matthews, M. Rowland, J. Hron, R. Turner, and Zoubin Ghahramani. Gaussian process behaviour in wide deep neural networks. ArXiv, abs/1804.11271, 2018. [30] Song Mei, Andrea Montanari, and Phan-Minh Nguyen. A mean field view of the landscape of two-layer neural networks. Proceedings of the National Academy of Sciences of the United States of America, 115:E7665 – E7671, 2018. [31] Song Mei, Andrea Montanari, and Phan-Minh Nguyen. A mean field view of the landscape of two-layer neural networks. Proceedings of the National Academy of Sciences of the United States of America, 115:E7665 – E7671, 2018. [32] Phan-Minh Nguyen and Huy-Tuan Pham. A rigorous framework for the mean field limit of multilayer neural networks. ArXiv, abs/2001.11443, 2020. [33] Roman Novak, L. Xiao, Y. Bahri, Jaehoon Lee, Greg Yang, J. Hron, D. Abolafia, Jeffrey Pennington, and Jascha Sohl-Dickstein. Bayesian deep convolutional networks with many channels are gaussian processes. In ICLR, 2019. [34] Grant M. Rotskoff and Eric Vanden-Eijnden. Neural networks as interacting particle systems: Asymptotic convexity of the loss landscape and universal scaling of the approximation error. ArXiv, abs/1805.00915, 2018. [35] Noam Shazeer and Mitchell Stern. Adafactor: Adaptive Learning Rates with Sublinear Memory Cost. April 2018. URL https://arxiv.org/abs/1804.04235v1.

<!-- page 87 -->

[36] Justin A. Sirignano and Konstantinos Spiliopoulos. Mean field analysis of neural networks: A law of large numbers. SIAM J. Appl. Math., 80:725–752, 2020. [37] Michel Talagrand. Upper and lower bounds for stochastic processes: modern methods and classical problems. Number 3. Folge, volume 60 in Ergebnisse der Mathematik und ihrer Grenzgebiete : a series of modern surveys in mathematics. Springer, Heidelberg ; New York,  
2014. ISBN 978-3-642-54074-5. OCLC: ocn873529598. [38] Terence Tao. Topics in random matrix theory. Graduate studies in Mathematics, 132, 2012. [39] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez,  
L. Kaiser, and Illia Polosukhin. Attention is all you need. ArXiv, abs/1706.03762, 2017. [40] Sho Yaida. Meta-Principled Family of Hyperparameter Scaling Strategies. Technical Report arXiv:2210.04909, arXiv, October 2022. URL http://arxiv.org/abs/2210.04909. arXiv:2210.04909 [hep-th, stat] type: article. [41] Greg Yang. Tensor programs i: Wide feedforward or recurrent neural networks of any architecture are gaussian processes. ArXiv, abs/1910.12478, 2019. [42] Greg Yang. Scaling Limits of Wide Neural Networks with Weight Sharing: Gaussian Process Behavior, Gradient Independence, and Neural Tangent Kernel Derivation. arXiv:1902.04760 [cond-mat, physics:math-ph, stat], February 2019. [43] Greg Yang. Tensor programs ii: Neural tangent kernel for any architecture. ArXiv, abs/2006.14548, 2020. [44] Greg Yang. Tensor programs iii: Neural matrix laws. ArXiv, abs/2009.10685, 2020. [45] Greg Yang and Edward J. Hu. Feature learning in infinite-width neural networks. ArXiv, abs/2011.14522, 2020. [46] Greg Yang and Etai Littwin. Tensor programs iib: Architectural universality of neural tangent kernel training dynamics. ArXiv, abs/2105.03703, 2021. [47] Greg Yang, Edward J. Hu, Igor Babuschkin, Szymon Sidor, Xiaodong Liu, David Farhi, Nick Ryder, Jakub Pachocki, Weizhu Chen, and Jianfeng Gao. Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer. arXiv:2203.03466 [cond-mat], March 2022. URL http://arxiv.org/abs/2203.03466. arXiv: 2203.03466. [48] Y. Q. Yin, Z. D. Bai, and P. R. Krishnaiah. On the limit of the largest eigenvalue of the large dimensional sample covariance matrix. Probability Theory and Related Fields, 78(4): 509–521, August 1988. ISSN 0178-8051, 1432-2064. doi: 10.1007/BF00353874. URL https://link.springer.com/10.1007/BF00353874. [49] Yang You, Igor Gitman, and Boris Ginsburg. Large Batch Training of Convolutional Networks. arXiv:1708.03888 [cs], September 2017. URL http://arxiv.org/abs/1708.03888. [50] Yang You, Jing Li, Sashank Reddi, Jonathan Hseu, Sanjiv Kumar, Srinadh Bhojanapalli, Xiaodan Song, James Demmel, Kurt Keutzer, and Cho-Jui Hsieh. Large Batch Optimization for Deep Learning: Training BERT in 76 minutes. arXiv:1904.00962 [cs, stat], January 2020. URL http://arxiv.org/abs/1904.00962. [51] J. Zhang, Sai Praneeth Karimireddy, Andreas Veit, Seungyeon Kim, Sashank J. Reddi, Surinder Kumar, and Suvrit Sra. Why adam beats sgd for attention models. ArXiv, abs/1912.03194, 2019. [52] Zhiming Zhou, Qingru Zhang, Guansong Lu, Hongwei Wang, Weinan Zhang, and Yong Yu. Adaptive learning rate methods. 2018.

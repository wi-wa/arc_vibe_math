<!-- Converted from TENSOR_PROGRAMS_I_WIDE_FEEDFORWARD_OR_RECURRENT_NEURAL_NETWORKS_OF_ANY_ARCHITECTURE_ARE_GAUSSIAN_PROCESSES.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Tensor Programs I: Wide Feedforward or Recurrent Neural Networks of Any Architecture are Gaussian Processes

Greg Yang∗

Microsoft Research AI

gregyang@microsoft.com

arXiv:1910.12478v3 [cs.NE] 8 May 2021

## Abstract

Wide neural networks with random weights and biases are Gaussian processes, as originally observed by Neal (1995) and more recently by Lee et al. (2018) and Matthews et al. (2018) for deep fully-connected networks, as well as by Novak et al. (2019) and Garriga-Alonso et al. (2019) for deep convolutional networks. We show that this Neural Network-Gaussian Process correspondence surprisingly extends to all modern feedforward or recurrent neural networks composed of multilayer perceptron, RNNs (e.g. LSTMs, GRUs), (nD or graph) convolution, pooling, skip connection, attention, batch normalization, and/or layer normalization. More generally, we introduce a language for expressing neural network computations, and our result encompasses all such expressible neural networks. This work serves as a tutorial on the tensor programs technique formulated in Yang (2019) and elucidates the Gaussian Process results obtained there. We provide open-source implementations of the Gaussian Process kernels of simple RNN, GRU, transformer, and batchnorm+ReLU network at github.com/thegregyang/GP4A.

## 1 Introduction

Motivated to understand the Bayesian prior in neural networks (NNs), Neal [41] theoretically showed that infinitely wide, shallow neural networks with random weights and biases are Gaussian processes (GPs). He empirically explored this phenomenon over deep networks as well, but this was not proven rigorously until recently [37, 40, 43, 18], with concrete progress made over the intervening years [56, 34, 22, 13]. This neural network-Gaussian process correspondence (NN-GP correspondence) has not only allowed one to transform the implicit prior of NNs into explicit priors that can be understood analytically [46, 49, 63, 59, 65], but has also created new state-of-the-art kernels by converting from deep neural networks [37, 43]. Yet, so far the focus has dwelled entirely on multilayer perceptrons (MLPs) or simple convolutional neural networks (CNNs). As new architectures are created with blistering speed, a question starts to emerge and reverberate:

Do all infinitely wide, randomly initialized neural networks correspond to Gaussian processes? Even if the answer is yes, at the current rate where each new architecture warrants its own NN-GP correspondence paper, theory will never catch up to practice. On a more basic level, what does this question even mean for recurrent neural networks?

Our Contributions In this paper, we formulate the notion of a Gaussian process with variabledimensional output (see Definition 2.1), and show that feedforward and recurrent neural networks of standard architectures converge to Gaussian processes in this sense as their widths or number ∗ Please see https://arxiv.org/abs/1910.12478 for the full version of this paper.

33rd Conference on Neural Information Processing Systems (NeurIPS 2019), Vancouver, Canada.

<!-- page 2 -->

of channels go to infinity, when their weights and biases are randomized. By standard architecture we mean any architecture that is some composition of multilayer perceptrons (MLPs), recurrent neural networks (RNNs) (e.g., Long-Short Term Memory (LSTM) [26] or Gated Recurrent Unit (GRU) [10]), skip connections [24, 27], convolutions [16, 17, 47, 35, 36] or graph convolutions [8, 25, 15, 38, 14, 31], pooling [35, 36], batch normalization (batchnorm) [28], layer normalization [1] and/or attention [2, 55]. Even more broadly, we design a new language, NETSOR, for expressing neural network computations, and show the GP convergence for all such expressible networks. By demonstrating that NETSOR can implement any network of standard architectures, we obtain the aforementioned results as a corollary. The results for RNNs, batchnorm, layernorm, attention, and their combination with other layers are new. We open-source reference implementations2 for the GP kernels of simple RNN, GRU, transformer, and feedforward batchnorm network; see Fig. 3 for an illustration.

Relation of This Paper with [60] This paper serves several purposes. 1) Introduce the reader to the tensor programs technique formulated in [60], using the Neural Network-Gaussian Process Correspondence as motivation. 2) Promote a redesigned set of notations for tensor programs that hopefully makes the understanding and the application of this technique easier. 3) Prove a more general version of the Gaussian Process results first presented in [60]. 4) Provide example calculations and reference implementations2 of the GP kernels for several architectures like the vanilla RNN, GRU, batchnorm network, and transformers.

We assume the reader has not read [60] and seek to explain all results in elementary terms. However, we will provide commentary in footnotes throughout the paper on differences from [60].

Regarding 1), this paper will be the first in a series to explain the tensor programs technique, each covering a more powerful type of tensor programs, and each motivated by specific theorems that can be proved or calculations made possible by these new tensor programs. In particular, here we will only talk about tensor programs without matrix transposes. Regarding 3), the results presented here will supersede all results in [60] concerning Gaussian Processes, with one caveat that here we will not cover architectures using both a weight W and its transpose W> in its forward pass (but this result will come for free in a later paper in this series).

<span id="page-1-4"></span>

## 2 Gaussian Process with Variable-Dimensional Output

We first clarify the notion of a Gaussian process with variable dimension output.

<span id="page-1-0"></span>**Definition 2.1** (Gaussian Process). We say a random function  $f : X \rightarrow \mathbb{R}^m$  (with fixed dimensional output) is a Gaussian process if for any finite subset  $\{x^1, \dots, x^k\} \subseteq X$ , the random vector  $(f(x^1), \dots, f(x^k)) \in \mathbb{R}^{m \times k}$  is distributed as a  $km$ -dimensional Gaussian. If  $f$  has variable dimensional output (e.g.  $f$  is an RNN), such as when  $f(x) \in \mathbb{R}^{l(x)}$  for some length function  $l : X \rightarrow \mathbb{N}^3$ , then we say  $f$  is a Gaussian process if for any finite subset  $\{x^1, \dots, x^k\} \subseteq X$ , the random vector  $(f(x^1), \dots, f(x^k))$  is distributed as a  $(\sum_i l(x^i))$ -dimensional Gaussian.

<span id="page-1-5"></span>To illustrate a GP with variable-dimensional output, consider a simple RNN that runs on two input sequences given by the GloVe embeddings [44] 4 of the words of the two sentences sentence 1 (7 words): “The brown fox jumps over the dog.” sentence 2 (9 words): “The quick brown fox jumps over the lazy dog.” (?)

A pseudocode is given in [Program 2](#) in [Section 4](#) (ignore the type annotations like  $G(n), H(n), A(n)$  for now). The RNN emits a single scalar after reading each token (in [Program 2](#), this is  $v^\top s^{ia} / \sqrt{n}$ , where  $s^{ia}$  is the RNN state after reading the  $i$ th token of the  $a$ th sentence, and  $v$  is the readout layer); this number takes into account all of the word embeddings read so far. Thus, it will output a total of 7 scalars after reading sentence 1, and a total of 9 scalars after reading sentence 2. To say that this RNN is a GP would imply that all  $7 + 9 = 16$  scalars are jointly Gaussian-distributed (corresponding to a  $16 \times 16$  kernel), over the randomness of the weights and biases imbued during initialization. This

---

<sup>2</sup> [github.com/thegregyang/GP4A](https://github.com/thegregyang/GP4A)

<span id="page-1-3"></span><span id="page-1-2"></span><span id="page-1-1"></span>

<sup>3</sup>i.e.  $f : \prod_{x \in X} \mathbb{R}^{l(x)}$  is a dependent function

4The embedding associates each word to a real vector of 100 dimensions such that semantically similar words are mapped to closer vectors

<!-- page 3 -->

is indeed the empirical phenomenon with a width-1000 RNN, and Fig. 2(E) visualizes the the joint distribution of the last scalars output by the RNN at the end of each sentence. It clearly exhibits a Gaussian nature, and perfectly fits the theoretically predicted Gaussian distribution (dashed ovals), which we shall describe in Corollary 5.5.

## 3 Recap: GP Behavior of a Multilayer Perceptron (MLP)

Before explaining our main results, we first review the argument from prior works [37, 40, 43] for the GP convergence of a wide MLP with randomly initialized weights and biases, and we also demonstrate why such an argument is inadequate for RNNs. Consider an MLP with widths  $\{n^l\}_l$ , weight matrices  $\{W^l \in \mathbb{R}^{n^l \times n^{l-1}}\}_l$ , and biases  $\{b^l \in \mathbb{R}^{n^l}\}_l$ , where  $l$  ranges among the layer numbers of the MLP. Its computation is given recursively as

$$h^1(x) = W^1 x + b^1 \quad \text{and} \quad h^l(x) = W^l \phi(h^{l-1}(x)) + b^l \text{ for } l \geq 2. \quad (1)$$

At initialization time, suppose  $W_{\alpha\beta}^l \sim \mathcal{N}(0, \sigma_w^2/n^{l-1})$  for each  $\alpha \in [n^l], \beta \in [n^{l-1}]$ , and  $b_\alpha^l \sim \mathcal{N}(0, \sigma_b^2)$ . Consider two inputs  $x, x'$ . Conditioned on  $h^{l-1}(x)$  and  $h^{l-1}(x')$ , iid for each  $\alpha$ ,  $(h^l(x)_\alpha, h^l(x'))_\alpha$  is distributed as

$$\mathcal{N} \left( 0, \frac{\sigma_w^2}{n^{l-1}} \begin{pmatrix} \|\phi(h^{l-1}(x))\|^2 & \phi(h^{l-1}(x)) \cdot \phi(h^{l-1}(x')) \\ \phi(h^{l-1}(x)) \cdot \phi(h^{l-1}(x')) & \|\phi(h^{l-1}(x'))\|^2 \end{pmatrix} + \sigma_b^2 \right)$$
If  $(h^{l-1}(x)_\alpha, h^{l-1}(x'))_\alpha$  is distributed as  $\mathcal{N}(0, \Sigma^{l-1})$ , iid for each  $\alpha$ , then by a law of large number argument, the covariance matrix above converges to a deterministic limit

Σ l def = σ 2 w E (zz0)∼N(0Σl−1)  φ(z)φ(z φ(z) 2 φ(z)φ(z 0 ) φ(z 0 ) 2 0 )  + σ b 2

as the width  $n^{l-1} \rightarrow \infty$ , making  $(h^l(x)_\alpha, h^l(x')_\alpha)$  Gaussian distributed as  $\mathcal{N}(0, \Sigma^l)$ . Iteratively applying this argument for each  $l$  yields the result for a deep MLP. A similar logic works for feedforward CNNs.

Unfortunately, this argument breaks down if the weights  $\{W^l\}_l$  are tied, i.e. all  $W^l$  are equal to a common matrix  $W$ , as in the case of an RNN. In this case, when we condition on the preactivations  $h^{l-1}(x), h^l-1(x')$  of the previous layer,  $W$  is no longer conditionally an iid random Gaussian matrix, and all subsequent reasoning breaks down. We can repair this situation for RNNs in an ad hoc way via the Gaussian conditioning technique (Lemma G.7), but we prefer to set our sights wider, and deal with all standard architectures, and more, in one fell swoop. To this end, we develop a framework based on our new NETSOR language.

<span id="page-2-0"></span>

## 4 NETSOR : Language for Expressing Neural Network Computation

To show that networks of all standard architectures converge to GPs, we first show that they can be expressed by the following very general NETSOR language (see Programs 1 and 2 for examples)5 , and then show that any computation expressed this way exhibits GP behavior when its dimensions are large.

<span id="page-2-3"></span>Definition 4.1. 6 NETSOR programs are straight-line programs, where each variable follows one of three types, G, H, or A (such variables are called G-vars, H-vars, and A-vars), and after input variables, new variables can be introduced by one of the rules MatMul, LinComb, Nonlin to be discussed shortly. G and H are vector types and A is a matrix type; intuitively, G-vars should be thought of as vectors that are asymptotically Gaussian, H-vars are images of G-vars by coordinatewise nonlinearities, and A-vars are random matrices with iid Gaussian entries. Each type is annotated by dimensionality information:

- • If  $x$  is a (vector) variable of type  $G$  (or  $H$ ) and has dimension  $n$ , we write  $x : G(n)$  (or  $x : H(n)$ ).

<span id="page-2-2"></span><span id="page-2-1"></span>

5NETSOR is a specific kind of tensor program; for other variants, see Appendix E.

6We keep the definition here informal in terms of programming language convention to be accessible to the general machine learning audience. For those with PL background, see Appendix J.

<!-- page 4 -->

<span id="page-3-0"></span>

## NETSOR program 1 MLP Computation on Network Input x

| Input: W1x : G(n 1 )          | . layer 1 embedding of input     |
|-------------------------------|----------------------------------|
| Input: b 1 : G(n 1 )          | . layer 1 bias                   |
| Input: W2 : A(n 2 , n1 )      | . layer 2 weights                |
| Input: b 2 : G(n 2 )          | . layer 2 bias                   |
| Input: v : G(n 2 )            | . readout layer weights          |
| 1: h 1 := W1x + b 1 : G(n 1 ) | . layer 1 preactivation; LinComb |
| 2: x 1 := φ(h 1 ) : H(n 1 )   | . layer 1 activation; Nonlin     |
| 3: h˜2 := W2x 1 : G(n 2 )     | . MatMul                         |

4:  $h^2 := \tilde{h}^2 + b^2 : \mathbf{G}(n^2)$ 

. layer 2 preactivation; LinComb

5:  $x^2 := \phi(h^2) : \underline{\mathbf{H}}(n^2)$ 

. layer 2 activation; Nonlin

**Output:**  $v^\top x^2 / \sqrt{n^2}$ 

- • If  $A$  is a (matrix) variable of type  $A$  and has size  $n_1 \times n_2$ , we write  $A : A(n_1, n_2)$ .

G is a subtype of H, so that x : G(n) implies x : H(n). A NETSOR program consists of the following three parts.

Input A set of input G- or A-vars.

<span id="page-3-1"></span>**Body** New variables can be introduced and assigned via the following rules (with *intuition in italics*)

MatMul if  $A : A(n_1, n_2)$  and  $x : H(n_2)$ , we can form a G-var via matrix-vector product:  
 $Ax : G(n_1)$ , “*random iid matrix times a vector is roughly a Gaussian vector*”<sup>7</sup>

LinComb Suppose  $x^1, \dots, x^k : G(n)$  are G-vars with the same dimension and  $a_1, \dots, a_k \in \mathbb{R}$  are constants. Then we can form their linear combination as a G-var:

<span id="page-3-3"></span><span id="page-3-2"></span>**Nonlin** If  $x^1, \dots, x^k : \mathbf{G}(n)$  are G-vars with the same dimension  $n$  and  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$ , then  $\phi(x^1, \dots, x^k) : \mathbf{H}(n)$ , “image of Gaussian vector is not always Gaussian” where  $\phi$  acts coordinatewise.

**Output** For the purpose of this paper<sup>8</sup>, the output of a NETSOR program can be any tuple of scalars  $(v^1\top y^1/\sqrt{n_1}, \dots, v^k\top y^k/\sqrt{n_k})$ , where  $v^1 : G(n_1); \dots; v^k : G(n_k)$  are some input G-vars not used elsewhere (and possibly with duplicates  $v^i = v^j$ ), and  $y^1 : H(n_1); \dots; y^k : H(n_k)$  are some H-vars (possibly with duplicates  $y^i = y^j$ ).

**Examples** [Program 1](#) gives an example of a NETSOR program representing an MLP computation. Note that *we account for the input  $x$  through its embedding  $W^1x$ , not  $x$  itself*. This is because 1) our theorems concern the case where all input G-vars are random; in the context of expressing neural network computation,  $x$  is a deterministic input, while  $W^1x$  is a Gaussian vector when  $W^1$  has iid Gaussian entries; 2)  $x$  has a fixed dimension, while we intend all dimensions (like  $n^1, n^2$ ) in the NETSOR program to tend to infinity, as we'll describe shortly. Similarly, [Program 2](#) expresses in NETSOR the computation of a simple RNN on two separate input sequences; computation on more input sequences follows the same pattern. Note how weight-sharing is easily expressed in NETSOR because we can re-use A-vars arbitrarily. [Appendix A](#) shows more examples of standard architectures in NETSOR and NETSOR<sup>+</sup>.

More generally, we can allow the nonlinearities in Nonlin to depend on parameters; this will be necessary to express layernorm and attention (see Appendix A). We capture this idea in a new rule:

<span id="page-3-4"></span>

7Beware: in a later paper (and in [60], tensor program general case), we will introduce matrix transpose as a valid operation, and in that case, Ax can be very far from a Gaussian, and this intuition is no longer correct. Thus, this intuition is more subtle than it might seem at face value.

<span id="page-3-5"></span>

8 In general, the output of a tensor program need not be defined, as most of the time we are concerned with how the H-vars produced over the course of the program interact with each other.

<!-- page 5 -->

<span id="page-4-0"></span>

## NETSOR program 2 Simple RNN Computation on Two Input Sequences

<span id="page-4-7"></span><span id="page-4-6"></span><span id="page-4-3"></span>

| // Embeddings of two inputs sequences \$\mathbf { I n p u t : } \ U x ^ { 1 1 } , \ldots , U x ^ { t 1 } : G ( n )\$ Input: \$U x ^ { 1 2 } , \dots , U x ^ { r 2 } : \mathsf { G } ( n )\$                                                                                | \$\tilde { h } ^ { t 1 } : = W s ^ { t - 1 , 1 } : \mathsf { G } ( n )\$ h t1 := h˜t1 + Uxt1 + b : G(n) s t1 := φ(h t1 ) : H(n)                                                                                                                                                                                                          |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| // Weight and bias                                                                                                                                                                                                                                                         | // Computation on sequence 2                                                                                                                                                                                                                                                                                                             |
| Input: W : A(n, n) Input: b : G(n) // Readout weights                                                                                                                                                                                                                      | h 12 := Ux12 + b : G(n) s 12 := φ(h 12) : H(n) h˜22 := W s12 : G(n)                                                                                                                                                                                                                                                                      |
| Input: v : G(n) // Computation on sequence 1 h 11 := Ux11 + b : G(n) s 11 := φ(h 11) : H(n) \$\tilde { h } ^ { 2 1 } : = W s ^ { 1 1 } : \mathsf { G } ( n )\$ \$h ^ { 2 1 } : = \tilde { h } ^ { 2 1 } + U x ^ { 2 1 } + b : \mathsf { G } ( n )\$ s 21 := φ(h 21) : H(n) | h 22 := h˜22 + Ux22 + b : G(n) s 22 := φ(h 22) : H(n) h˜r2 := W sr−1,2 : G(n) \$h ^ { r 2 } : = \tilde { h } ^ { r 2 } + U x ^ { r 2 } + b : { \mathsf { G } } ( n )\$ s r2 := φ(h r2 ) : H(n) Output: (v >s 11/ √ n, . . . , v>s t1/ √ n, \$v ^ { \top } s ^ { 1 2 } / \sqrt { n } , \dots , v ^ { \top } s ^ { r 2 } / \sqrt { n } )\$ |

<span id="page-4-5"></span><span id="page-4-4"></span><span id="page-4-1"></span>**Nonlin<sup>+</sup>** Suppose  $x^1, \dots, x^k : \mathbf{G}(n)$  are G-vars with the same dimension  $n$  and  $\theta_1, \dots, \theta_t \in \mathbb{R}$  possibly depend on G-vars already defined. If  $\phi(-; -) : \mathbb{R}^k \times \mathbb{R}^t \rightarrow \mathbb{R}$ , then

$$\phi(x^1, \dots, x^k; \theta_1, \dots, \theta_t) : \mathbf{H}(n),$$
where  $\phi$  acts coordinatewise.

Definition 4.2. NETSOR+ programs are NETSOR programs allowing Nonlin+ rules.

NETSOR and NETSOR+ specify different kinds of tensor programs; in Appendix E we discuss other kinds that are semantically equivalent. In a future paper, we shall study the effect of allowing matrix transposes as an operation on A-vars.

*Remark 4.3.* In this paper, in **Nonlin<sup>+</sup>**, we will only instantiate  $\theta_j$  with continuous functions of “empirical moments” of the form  $n^{-1} \sum_{i=1}^n \psi(y^1, \dots, y^r)$  for some set of G-vars  $\{y_i\}_i$ . A key consequence of our scaling limit result is that these “empirical moments” converge almost surely to a deterministic limit under very general conditions (Theorems 5.4 and C.4), so that  $\phi(-; \Theta)$  is, under suitable smoothness conditions (Definition C.1), approximately a fixed nonlinearity when  $n$  is large. Thus, we should intuitively treat **Nonlin<sup>+</sup>** as **Nonlin** but with the nonlinearity determined automatically by the NETSOR program itself.

Nonlin+ expands the expressible computation quite broadly, but to keep the main text lean and focused on the key ideas behind tensor programs, we relegate a more thorough discussion of Nonlin+ in the appendix (see Appendices C, D and I).

## 5 Computing the GP Kernel from a NETSOR Encoding of a Neural Network

For readers who wish to be convinced that NETSOR (or NETSOR+ ) can express standard architectures, see Appendix A. In this section, we show that any architecture expressible in NETSOR and satisfies some mild conditions will exhibit Gaussian Process behavior in the large width limit.

In this section, we make the following simplifying assumption on the dimensions of the program and the randomness of the variables.

<span id="page-4-2"></span>**Assumption 5.1.** Fix a NETSOR program. For simplicity, assume all dimensions in the program are equal to  $n$ . Suppose for each  $A$ -var  $W : A(n, n)$ , we sample  $W_{\alpha\beta} \sim \mathcal{N}(0, \sigma_W^2/n)$  for some  $\sigma_W^2 > 0$ , and for each  $\alpha \in [n]$ , we sample, i.i.d.,  $\{x_\alpha : x \text{ is input } G\text{-var}\} \sim \mathcal{N}(\mu^{\text{in}}, \Sigma^{\text{in}})$  for some mean  $\mu^{\text{in}}$  and (possibly singular) covariance  $\Sigma^{\text{in}}$  over input  $G$ -vars.

<!-- page 6 -->

The constraint on the dimensions can be removed easily; see [Appendix F](#). This sampling induces randomness in all variables created in the program, and we shall characterize this randomness shortly. We first review some notation that will be used immediately.

**Notation** In this paper, a *kernel*  $\Sigma$  on a set  $X$  is a symmetric function  $\Sigma : X \times X \rightarrow \mathbb{R}$  such that

$$\sum_{i=1}^m \sum_{j=1}^m c_i c_j \Sigma(x_i, x_j) \geq 0$$

holds for any  $m \in \mathbb{N}$ ,  $x_1, \dots, x_m \in X$ , and  $c_1, \dots, c_m \in \mathbb{R}$ . Given a kernel  $\Sigma$  on a set of G-vars, we will both treat it as matrix and as a function, depending on the context. **Function Notation** As a function,  $\Sigma(g, g')$  is the value of  $\Sigma$  on the pair of G-vars  $(g, g')$ . If  $G = \{g^1, \dots, g^k\}$  is a set of G-vars, then we also denote by  $\Sigma(g, G)$  the row vector  $\{\Sigma(g, g^1), \dots, \Sigma(g, g^k)\}$ . Likewise  $\Sigma(G, g)$  is the column vector with the same values. If  $G' = \{g^{1'}, \dots, g^{l'}\}$  is another set of G-vars (possible with overlap with  $G$ ), then  $\Sigma(G, G')$  is the matrix  $\{\Sigma(g^i, g^{j'}) : i \in [k], j \in [l]\}$ . **Restriction Notation** We also use the “restriction” notation  $\Sigma|_G$  to denote the square matrix  $\Sigma(G, G)$  in a more concise way. **Matrix Notation** When an association of indices to G-vars is clear from context, we will also write  $\Sigma_{ij}$  for the corresponding value of  $\Sigma$  on the pair of  $i$ th and  $j$ th G-vars. Juxtaposition implies matrix multiplication, e.g.  $\Sigma\Omega$  means matrix product if  $\Omega$  is a matrix of appropriate size. **Indices Notation** We will both use superscripts and subscripts for indices. We will never multiply in subscript or superscript, so juxtaposition of indices like  $W_{\alpha\beta}^{ib}$  is the same as  $W_{\alpha, \beta}^{i, b}$ . **H-vars as Both Symbols and Vectors** An H-var will be considered both as a symbol (like in  $\Sigma(g, g')$  above) as well as the corresponding length  $n$  vector (like in [Theorem 5.4](#) below), depending on the context.

<span id="page-5-0"></span>**Definition 5.2.** In the setting of [Assumption 5.1](#), we extend  $\mu^{\text{in}}$  and  $\Sigma^{\text{in}}$  to  $\mu$  and  $\Sigma$  that resp. take a single and a pair of G-vars and both output to  $\mathbb{R}$ . Intuitively,  $\mu$  specifies the mean coordinate of a G-var, and  $\Sigma$  specifies the coordinatewise covariance of a pair of G-vars; this is formalized in [Theorem 5.4](#) below. Index all the G-vars in the program as  $g^1, \dots, g^M$  (including input G-vars), in the order of appearance in the program. For any pair of G-vars  $g, g'$  (among  $g^1, \dots, g^M$ ), we define recursively

$$\mu(g) = \begin{cases} \mu^{\text{in}}(g) & \text{if } g \text{ is input} \\ \sum_i a_i \mu(y^i) & \text{if } g = \sum_i a_i y^i, \text{ introduced by } \text{LinComb}, \\ 0 & \text{otherwise} \end{cases}$$

$$\Sigma(g, g') = \begin{cases} \Sigma^{\text{in}}(g, g') & \text{if } g, g' \text{ are inputs} \\ \sum_i a_i \Sigma(y^i, g') & \text{if } g = \sum_i a_i y^i, \text{ introduced by } \text{LinComb} \\ \sum_i a_i \Sigma(g, y^i) & \text{if } g' = \sum_i a_i y^i, \text{ introduced by } \text{LinComb} \\ \sigma_W^2 \mathbb{E}_Z \phi(Z) \bar{\phi}(Z) & \text{if } g = Wh, g' = Wh', \text{ introduced by } \text{MatMul w/ same A-var } W \\ 0 & \text{otherwise} \end{cases}$$

(2)

where

- •  $y^i$  are G-vars for all  $i$
- •  $(h : H(n))$  was introduced by the **Nonlin** with  $h := \phi(g^1, \dots, g^M)$ ,  $h'$  was introduced by **Nonlin** with  $h' := \bar{\phi}(g^1, \dots, g^M)$  (where WLOG we have padded the input slots of  $\phi$  and  $\bar{\phi}$  to account for all G-vars)
- •  $Z \sim \mathcal{N}(\mu, \Sigma)$  is a random Gaussian vector with 1 entry for each G-var in the program.

Note that since  $\phi$  and  $\bar{\phi}$  only depends on entries of  $Z$  corresponding to previous G-vars, the expectation  $\mathbb{E}_Z \phi(Z) \bar{\phi}(Z)$  only depends on entries of  $\mu$  and  $\Sigma$  already defined, so there is no circular logic in this recursive definition of  $\mu$  and  $\Sigma$ . See [Appendix B.1.1](#) for a simple, worked-out example of how to recursively compute  $\mu$  and  $\Sigma$  for [Program 1](#).

For our main theorems, we isolate a very general class of nonlinearities that we are concerned with.

<span id="page-5-1"></span>**Definition 5.3.** We say a function  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$  is *controlled* if  $|\phi(x)|$  is bounded by a function of the form  $e^{C\|x\|^{2-\epsilon}+c}$  with  $C, c, \epsilon > 0$ 

<!-- page 7 -->

<span id="page-6-3"></span>![](TENSOR_PROGRAMS_I_WIDE_FEEDFORWARD_OR_RECURRENT_NEURAL_NETWORKS_OF_ANY_ARCHITECTURE_ARE_GAUSSIAN_PROCESSES_images/_page_6_Diagram_833.jpeg)

Figure 1: An illustration of the NETSOR Master Theorem [Theorem 5.4](#).

Controlled functions can explode faster than exponential but are still  $L^1$  and  $L^2$ -integrable against Gaussian measures. Additionally, there is no constraint on the smoothness of  $\phi$  here. Thus this definition captures almost all functions we would care about in practice.

The metric structure of the final layer representations of inputs under a deep neural network often reveals semantical information about the inputs. This structure is reflected in the inner products between pairs of such representations, e.g.  $s^{t1\top} s^{r2} / n$  for  $s^{t1}$  and  $s^{r2}$  in [Program 2](#). The following Master Theorem allows one to compute such inner products, and much more, for a wide network at initialization time (take  $\psi$  below to be  $\psi(z^1, \dots, z^M) \stackrel{\text{def}}{=} z^{M-1} z^M$ ).

<span id="page-6-1"></span>**Theorem 5.4** (NETSOR Master Theorem). <sup>9</sup> *Fix any NETSOR program satisfying [Assumption 5.1](#) and with all nonlinearities controlled. If  $g^1, \dots, g^M$  are all of the  $G$ -vars in the entire program, including all input  $G$ -vars, then for any controlled  $\psi : \mathbb{R}^M \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,*

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^M) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z) = \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z^{g^1}, \dots, Z^{g^M}),$$

where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z = (Z^{g^1}, \dots, Z^{g^M}) \in \mathbb{R}^M$ , and  $\mu = \{\mu(g^i)\}_{i=1}^M \in \mathbb{R}^M$  and  $\Sigma = \{\Sigma(g^i, g^j)\}_{i,j=1}^M \in \mathbb{R}^{M \times M}$  are given in [Eq. \(2\)](#). See [Fig. 1](#) for an illustration.

Intuitively, [Theorem 5.4](#) says, for each  $\alpha$ ,  $(g_\alpha^1, \dots, g_\alpha^M) \approx \mathcal{N}(\mu, \Sigma)$  in the large  $n$  limit, and each  $\alpha$ -slice appears to be “iid” from the point of view of the empirical average by any controlled function  $\psi$ . The proof of [Theorem 5.4](#) is given in [Appendix H](#).

Combining [Theorem 5.4](#) with [Proposition G.4](#), we can straightforwardly calculate the output distribution of a NETSOR program.

<span id="page-6-0"></span>**Corollary 5.5** (Computing the GP Kernel). *Adopt the same assumptions and notations as in [Theorem 5.4](#). If the program outputs  $(v^\top x^1 / \sqrt{n}, \dots, v^\top x^k / \sqrt{n})$ , where*

- •  $v : G(n), v_\alpha \sim \mathcal{N}(0, \sigma_v^2)$ , is an input  $G$ -var not used elsewhere in the program and is sampled independently from all other  $G$ -vars, and
- •  $x^i$  was introduced as  $x^i := \phi^i(g^1, \dots, g^M)$

then the output vector converges in distribution to  $\mathcal{N}(0, K)$  where

$$K_{ij} = \sigma_v^2 \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \phi^i(Z) \phi^j(Z), \quad \text{with } \mu, \Sigma \text{ defined in [Eq. \(2\)](#).} \quad (3)$$

Intuitively, this corollary follows from the fact that, for any finite  $n$ , the output vector is some Gaussian  $\mathcal{N}(0, \tilde{K})$  conditioned on  $x^1, \dots, x^k$ , and the covariance  $\tilde{K}$  converges to a deterministic covariance  $K$ , causing the output vector to converge in distribution to  $\mathcal{N}(0, K)$  as well. The case

<span id="page-6-2"></span>

<sup>9</sup>Difference with [60, Thm 4.3]: We have gotten rid of the “rank convergence” assumption by showing that it comes for free. See [CoreSet](#) and [Lemma H.4](#) in [Appendix H](#).

<!-- page 8 -->

<span id="page-7-0"></span>![](TENSOR_PROGRAMS_I_WIDE_FEEDFORWARD_OR_RECURRENT_NEURAL_NETWORKS_OF_ANY_ARCHITECTURE_ARE_GAUSSIAN_PROCESSES_images/_page_7_Figure_623.jpeg)

**Figure 2:** *Infinite-width theory is highly predictive for simple RNN (Program 2) with 1000 neurons and erf activation.* We pass two sentences (“The brown fox jumps over the dog” and “The quick brown fox jumps over the lazy dog”) by their word GloVe embeddings into randomly initialized simple RNNs. (A) Cosine distances between each pair of word GloVe embeddings. (B) Correlation matrix of the limiting Gaussian that Program 2 output vector converges to. Each row/column corresponds to an embedding of of the sentence up to that word. (C) *Covariance* matrix of the same. See Appendix B.2 for algorithm to compute this covariance. (D) Entrywise standard deviation of empirical covariance around (C), as measured from 100 random simple RNNs. Note the deviations are at least an order of magnitude smaller than the limiting values (C), for 1000 neurons. (E) Visualizing the joint distribution of the final outputs of the RNN at the end of each sentence, i.e.  $(v^\top s^{t1} / \sqrt{n}, v^\top s^{r2} / \sqrt{n})$  in Program 2. We sampled 100,000 simple RNNs and plotted the 2d histogram as a heatmap. Simultaneously, we plot the limiting Gaussian level curves predicted by our theory, which fit the simulations perfectly.

when we have multiple distinct  $v^i$  (allowed by Definition 4.1) can be obtained easily as well (see Proposition G.4).

Following Corollary 5.5 and its extensions below, the convergence of standard architectures to Gaussian Processes becomes obvious: Express the marginal of the distribution on every finite set of inputs as a NETSOR (or NETSOR<sup>+</sup>) program, and then apply Corollary 5.5. We summarize the result below.

**Corollary 5.6.** *If its nonlinearities are controlled (Definition 5.3), then a (possibly recurrent) neural network of standard architecture converges to a Gaussian process in finite-dimensional distribution<sup>10</sup> in the sense of Definition 2.1 as its widths go to infinity and each of its weights  $W$  and biases  $b$  are randomized as  $W_{\alpha\beta} \sim \mathcal{N}(0, \sigma_W^2/n), b_\alpha \sim \mathcal{N}(\mu_b, \sigma_b^2)$  for a collection of sampling hyperparameters  $\{\sigma_W\}_W, \{\mu_b, \sigma_b\}_b$ . If its nonlinearities are more generally parametrized and are parameter-controlled (Definition C.1), such as in the case of attention models or where layernorm is involved, then the same result holds as long as Assumption C.3 also holds.*

**An Empirical Demonstration** Despite being about infinite width, our theory is highly predictive for finite-width networks, as shown in Fig. 2. As in Section 2, we randomly initialize a simple RNN (Program 2) with 1000 neurons and erf activation (we choose erf instead of tanh because it simplifies kernel calculations; see Appendix B.2 for the derivation of the algorithm to compute the kernel). We pass the two sentences in (\*) to the random RNN by their GloVe embeddings. After processing each token, the RNN outputs a scalar, as before, and over the two input sequences, the RNN outputs  $7 + 9 = 16$  scalars in total. Our result Corollary 5.5 implies that, as the width of the RNN grows to infinity, these 16 scalars are distributed jointly as a Gaussian. Fig. 2(E) illustrates this is indeed the case for the marginal on 2 scalars, as discussed in Section 2. We also compare our theoretically derived, infinite-width covariance of the 16 scalars (Fig. 2(C)) with the empirical finite-width covariance obtained from multiple random initializations. We find that the empirical covariance, as predicted, concentrates around the theoretical, and the entrywise standard deviation is typically at least an order of magnitude lower than the values themselves (Fig. 2(D)) (with width 1000 RNNs). The random RNN is clearly doing nontrivial context embedding, as seen by comparing the *correlation* matrix of the 16 scalars Fig. 2(B) (context-sensitive) with the matrix of cosine distances (i.e. correlations) between the GloVe embeddings Fig. 2(A) (context-insensitive). A tell-tale sign is the entry corresponding to (“lazy”, “dog”): even though as words, they are not semantically similar

<span id="page-7-1"></span>

<sup>10</sup>Stronger convergence results, such as convergence in distribution with respect to some topology on functions on  $\mathbb{R}^d$ , would be available if one can show additionally the *tightness* of the random neural networks under this topology. However, here we are content with convergence of finite-dimensional marginals of the stochastic processes.

<!-- page 9 -->

<span id="page-8-0"></span>

| (A) | The brown fox jumps over the dog The quick brown fox jumps over the lazy dog | The brown fox over the dog The quick brown fox jumps over the lazy dog (B) jumps | The brown fox jumps over the dog The quick brown fox jumps over the lazy dog | (C) (D (E |
|-----|------------------------------------------------------------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------|-----------|
|-----|------------------------------------------------------------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------|-----------|

**Figure 3:** *Infinite-width GP kernels (more precisely, their correlation matrices) for which we provide reference implementations, and the deviation of finite-width simulations from the corresponding infinite-width limits.* (A) – (C) The correlation matrices of the GP kernels for the simple RNN (same as in Fig. 2; see Program 2 for the architecture and Appendix B.2 for derivation), GRU (Program 5; Appendix B.5), and transformer (Program 10; Appendix D.3), with input sequences given by the GloVe embeddings of (\*). (D) The correlation matrix of the GP kernel for a feedforward, fully-connected network with batchnorm+ReLU (batchnorm followed by ReLU) as nonlinearity (see Appendix B.3 for derivation). The inputs are the first 64 CIFAR10 images, split into two batches of 32 each. The red lines indicate the batch split. (E) For each architecture above, we independently randomly initialize 100 networks for each width among  $[2^5, 2^6, \dots, 2^{13}]$ . We calculate the empirical kernel of the network outputs and plot its (relative) Frobenius distance to the infinite-width kernel. This Frobenius distance drops like  $1/\sqrt{width}$  as one would expect from a central limit intuition. See our code<sup>2</sup> for Python implementations of these kernels and the code for generating this figure.

(so that the entry in Fig. 2(A) is small), the random RNN understands that the two sentences resp. up to “lazy” and “dog” have been very similar (so that the entry in Fig. 2(B) is large). Given the precision of our theoretical predictions, we expect analyses of the equations derived here will lead to many nontrivial insights about recurrent (and other) neural network behavior in practice, which we leave for future work.

Examples and Extensions: A Brief Guide to the Appendix Appendix B contains a plethora of worked-out examples of the kernel computation for different architectures, starting from the known case of MLP to the new results of RNN (as shown in Fig. 2), GRU, batchnorm, and others. At this point, we recommend the reader to follow along some of those examples to solidify the understanding of Theorem 5.4.

A Master Theorem for NETSOR+ can be similarly proved. This is stated in Appendix C and can be proved easily given the proof of Theorem 5.4; see Appendix I. Appendix D works out examples of kernel computations for layernorm and transformer, which can only be expressed through NETSOR+ . Fig. 3 illustrates the kernels of simple RNN, GRU, transformer, and a batchnorm+ReLU network, and confirms that the finite width simulations tend to the infinite-width, theoretical kernels.

We also discuss different variants of NETSOR and NETSOR+ in Appendix E which trade off syntactical simplicity with ease of use, but are semantically equivalent to NETSOR or NETSOR+ . Appendix F discusses the case when the dimensions of a program need not be equal. With the appropriate setup, a Master Theorem in this case can be proved similarly (Theorem F.4).

## 6

## Related Works

## NN-GP Correspondence

Many works have observed the neural network-Gaussian process correspondence (NN-GP correspondence) for subsets of standard architectures [56, 34, 22, 13, 37, 40, 43]. Others have exploited this NN-GP correspondence implicitly or explicitly to build new models [11, 33, 12, 57, 58, 7, 54, 32, 4, 6, 18, 43]. In particular, by directly converting NN to GP using this correspondence, Lee et al. [37] constructed the state-of-the-art (SOTA) permutation-invariant GP on MNIST, and Novak et al. [43] was until recently SOTA on CIFAR10 for any GP with untrainable kernel. Additionally, the NN-GP correspondence has led to new understanding of neural network training and generalization [42, 53, 61].

In this paper, we generalized the NN-GP correspondence to *standard architectures* and very general nonlinearities (controlled functions; see [Definition 5.3](#)). In contrast, Matthews et al. [40] requires  $\phi$  to be linearly bounded in norm; Daniely et al. [13] requires  $\phi$  be twice-differentiable with  $|\phi|, |\phi'|, |\phi''|$ 

<!-- page 10 -->

all bounded, or that  $\phi = \text{ReLU}$ ; and a sufficient condition given in Novak et al. [43] is that  $\phi'$  exists and is bounded by  $\exp(O(x^{2-\epsilon}))$ , though it is unclear how the more general set of 3 conditions given there (in their section E.4) compares with ours.

**Signal Propagation in Neural Networks** A long line of work starting with Glorot and Bengio [20] and He et al. [23] studies the effect of initialization in deep neural networks [46, 50, 63, 62, 21, 9, 64, 45], for example, what is the best initialization scheme to avoid gradient vanishing? These works apply the same calculations of covariances as we do for calculating  $\Sigma$  here, though in a much more restricted set of architectures, and they are typically more concerned with the dynamics of such covariances with depth.

Reservoir Computing In reservoir computing [30, 39, 51], sequence processing is typically done by a randomly initialized recurrent neural network. A sequence of inputs is fed step by step into the network, and a final readout layer transforms the random RNN’s state into an output. The only trainable parameters are the readout layer, but not the random RNN itself. Thus, in the infinite-width limit, reservoir computing corresponds exactly to GP inference with the RNN kernel computed in Appendix B.2.

## 7 Conclusion

We formulated the notion of Gaussian process with variable-dimensional outputs and showed that randomly initialized, wide feedforward and recurrent neural networks of standard architectures converge in distribution to Gaussian processes in such a sense. This significantly generalizes prior work on the NN-GP correspondence. We did so by introducing NETSOR, a language for expressing computation common in deep learning, including neural networks of standard architecture, along with a theorem (Theorem 5.4) characterizing the behavior of a NETSOR program as its tensors are randomized and their dimensions tend to infinity; many examples and extensions are exhibited in the appendix. Finally, we empirically verified our theory for simple RNN, GRU, transformer, and batchnorm (Fig. 3) and open-sourced implementations of the corresponding infinite-width limit kernels at github.com/thegregyang/GP4A. In the next paper in this series, we will introduce a more powerful version of tensor program that allows matrix transposes, and use this tool to compute Neural Tangent Kernel [29] for any architecture.

<!-- page 11 -->

## Acknowlegements

I’m very thankful for my buddy Hadi Salman who is always ready to help and who donated a lot of time helping me write the detailed examples for MLP and RNN kernels. I’d also like to thank Mimee Xu who read the first versions of this paper and provided valuable feedback. Finally, allow me to express my appreciation for myriads of friends and collaborators who have helped me improve this paper in one way or another: Sam Schoenholz, Yihe Dong, Judy Shen, Alessandro Sordoni, Huishuai Zhang, George Phillip, Vinay Rao, Sebastien Bubeck, Zeyuan Allen-Zhu, Kyle Aitkens, Chunyuan Li, Alex Polozov, Ilya Razenshteyn, Jianfeng Gao, Pengchuan Zhang, Jascha Sohl-Dickstein, Jeffrey Pennington, and others.

<span id="page-10-11"></span><span id="page-10-10"></span><span id="page-10-9"></span><span id="page-10-8"></span><span id="page-10-7"></span><span id="page-10-6"></span><span id="page-10-5"></span><span id="page-10-4"></span><span id="page-10-3"></span><span id="page-10-2"></span><span id="page-10-1"></span><span id="page-10-0"></span>

## References

[1] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. Layer Normalization. arXiv:1607.06450 [cs, stat], July 2016. URL http://arxiv.org/abs/1607.06450. 00329 arXiv: 1607.06450. [2] Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural Machine Translation by Jointly Learning to Align and Translate. arXiv:1409.0473 [cs, stat], September 2014. URL http://arxiv.org/abs/1409.0473. arXiv: 1409.0473. [3] Mohsen Bayati and Andrea Montanari. The dynamics of message passing on dense graphs, with applications to compressed sensing. IEEE Transactions on Information Theory, 57(2): 764–785, February 2011. ISSN 0018-9448, 1557-9654. doi: 10.1109/TIT.2010.2094817. URL http://arxiv.org/abs/1001.3448. arXiv: 1001.3448. [4] Kenneth Blomqvist, Samuel Kaski, and Markus Heinonen. Deep convolutional Gaussian processes. arXiv preprint arXiv:1810.03052, 2018. [5] Erwin Bolthausen. An iterative construction of solutions of the TAP equations for the Sherrington-Kirkpatrick model. arXiv:1201.2891 [cond-mat, physics:math-ph], January 2012. URL http://arxiv.org/abs/1201.2891. arXiv: 1201.2891. [6] Anastasia Borovykh. A gaussian process perspective on convolutional neural networks. arXiv preprint arXiv:1810.10798, 2018. [7] John Bradshaw, Alexander G de G Matthews, and Zoubin Ghahramani. Adversarial examples, uncertainty, and transfer testing robustness in gaussian process hybrid deep networks. arXiv preprint arXiv:1707.02476, 2017. [8] Joan Bruna, Wojciech Zaremba, Arthur Szlam, and Yann LeCun. Spectral Networks and Locally Connected Networks on Graphs. arXiv:1312.6203 [cs], December 2013. [9] Minmin Chen, Jeffrey Pennington, and Samuel Schoenholz. Dynamical Isometry and a Mean Field Theory of RNNs: Gating Enables Signal Propagation in Recurrent Neural Networks. In Proceedings of the 35th International Conference on Machine Learning, volume 80 of Proceedings of Machine Learning Research, pages 873–882, Stockholmsmässan, Stockholm Sweden, July 2018. PMLR. URL http://proceedings.mlr.press/v80/chen18i.html. [10] Kyunghyun Cho, Bart van Merrienboer, Caglar Gulcehre, Dzmitry Bahdanau, Fethi Bougares, Holger Schwenk, and Yoshua Bengio. Learning Phrase Representations using RNN Encoder- Decoder for Statistical Machine Translation. arXiv:1406.1078 [cs, stat], June 2014. URL http://arxiv.org/abs/1406.1078. arXiv: 1406.1078. [11] Youngmin Cho and Lawrence K. Saul. Kernel methods for deep learning. In Advances in neural information processing systems, pages 342–350, 2009. URL http://papers.nips. cc/paper/3628-kernel-methods-for-deep-learning. [12] Andreas Damianou and Neil Lawrence. Deep gaussian processes. In Artificial Intelligence and Statistics, pages 207–215, 2013.

<!-- page 12 -->

[13] Amit Daniely, Roy Frostig, and Yoram Singer. Toward Deeper Understanding of Neural Networks: The Power of Initialization and a Dual View on Expressivity. In D. D. Lee,  
M. Sugiyama, U. V. Luxburg, I. Guyon, and R. Garnett, editors, Advances in Neural Information Processing Systems 29, pages 2253–2261. Curran Associates, Inc., 2016. [14] Michaël Defferrard, Xavier Bresson, and Pierre Vandergheynst. Convolutional Neural Networks on Graphs with Fast Localized Spectral Filtering. arXiv:1606.09375 [cs, stat], June 2016. [15] David K Duvenaud, Dougal Maclaurin, Jorge Iparraguirre, Rafael Bombarell, Timothy Hirzel, Alan Aspuru-Guzik, and Ryan P Adams. Convolutional Networks on Graphs for Learning Molecular Fingerprints. In C. Cortes, N. D. Lawrence, D. D. Lee, M. Sugiyama, and R. Garnett, editors, Advances in Neural Information Processing Systems 28, pages 2224–2232. Curran Associates, Inc., 2015. [16] Kunihiko Fukushima. Cognitron: A self-organizing multilayered neural network. Biological cybernetics, 20(3-4):121–136, 1975. [17] Kunihiko Fukushima and Sei Miyake. Neocognitron: A self-organizing neural network model for a mechanism of visual pattern recognition. In Competition and cooperation in neural nets, pages 267–285. Springer, 1982. [18] Adrià Garriga-Alonso, Laurence Aitchison, and Carl Edward Rasmussen. Deep Convolutional Networks as shallow Gaussian Processes. arXiv:1808.05587 [cs, stat], August 2018. URL http://arxiv.org/abs/1808.05587. arXiv: 1808.05587. [19] Alan Genz, Frank Bretz, Tetsuhisa Miwa, Xuefei Mi, Friedrich Leisch, Fabian Scheipl, and Torsten Hothorn. mvtnorm: Multivariate Normal and t Distributions, 2019. URL https: //CRAN.R-project.org/package=mvtnorm. R package version 1.0-11. [20] Xavier Glorot and Yoshua Bengio. Understanding the difficulty of training deep feedforward neural networks. In Yee Whye Teh and Mike Titterington, editors, Proceedings of the Thirteenth International Conference on Artificial Intelligence and Statistics, volume 9 of Proceedings of Machine Learning Research, pages 249–256, Chia Laguna Resort, Sardinia, Italy, May 2010. PMLR. URL http://proceedings.mlr.press/v9/glorot10a.html. 02641. [21] Boris Hanin and David Rolnick. How to Start Training: The Effect of Initialization and Architecture. arXiv:1803.01719 [cs, stat], March 2018. URL http://arxiv.org/abs/1803.  
01719. arXiv: 1803.01719. [22] Tamir Hazan and Tommi Jaakkola. Steps Toward Deep Kernel Methods from Infinite Neural Networks. arXiv:1508.05133 [cs], August 2015. URL http://arxiv.org/abs/1508.05133. arXiv: 1508.05133. [23] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Delving deep into rectifiers: Surpassing human-level performance on imagenet classification. In Proceedings of the IEEE international conference on computer vision, pages 1026– 1034, 2015. URL http://www.cv-foundation.org/openaccess/content\_iccv\_2015/ html/He\_Delving\_Deep\_into\_ICCV\_2015\_paper.html. [24] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep Residual Learning for Image Recognition. pages 770–778, 2016. URL https://www.cv-foundation.org/ openaccess/content\_cvpr\_2016/html/He\_Deep\_Residual\_Learning\_CVPR\_2016\_ paper.html. [25] Mikael Henaff, Joan Bruna, and Yann LeCun. Deep Convolutional Networks on Graph- Structured Data. arXiv:1506.05163 [cs], June 2015. [26] Sepp Hochreiter and Jürgen Schmidhuber. Long Short-Term Memory. Neural Comput., 9 (8):1735–1780, November 1997. ISSN 0899-7667. doi: 10.1162/neco.1997.9.8.1735. URL http://dx.doi.org/10.1162/neco.1997.9.8.1735. [27] Gao Huang, Zhuang Liu, Laurens van der Maaten, and Kilian Q. Weinberger. Densely Connected Convolutional Networks. arXiv:1608.06993 [cs], August 2016. URL http://arxiv.org/ abs/1608.06993. arXiv: 1608.06993.

<!-- page 13 -->

[28] Sergey Ioffe and Christian Szegedy. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift. In PMLR, pages 448–456, June 2015. URL http: //proceedings.mlr.press/v37/ioffe15.html. [29] Arthur Jacot, Franck Gabriel, and Clément Hongler. Neural Tangent Kernel: Convergence and Generalization in Neural Networks. arXiv:1806.07572 [cs, math, stat], June 2018. URL http://arxiv.org/abs/1806.07572. 00000 arXiv: 1806.07572. [30] Herbert Jaeger. Echo state network. Scholarpedia, 2(9):2330, September 2007. ISSN 1941-6016. doi: 10.4249/scholarpedia.2330. [31] Thomas N. Kipf and Max Welling. Semi-Supervised Classification with Graph Convolutional Networks. arXiv:1609.02907 [cs, stat], September 2016. [32] Vinayak Kumar, Vaibhav Singh, PK Srijith, and Andreas Damianou. Deep Gaussian Processes with Convolutional Kernels. arXiv preprint arXiv:1806.01655, 2018. [33] Neil D Lawrence and Andrew J Moore. Hierarchical Gaussian process latent variable models. In Proceedings of the 24th international conference on Machine learning, pages 481–488. ACM, 2007. [34] Nicolas Le Roux and Yoshua Bengio. Continuous neural networks. In Artificial Intelligence and Statistics, pages 404–411, 2007. [35] Yann LeCun, Léon Bottou, Yoshua Bengio, and Patrick Haffner. Gradient-based learning applied to document recognition. Proceedings of the IEEE, 86(11):2278–2324, 1998. [36] Yann LeCun, Patrick Haffner, Léon Bottou, and Yoshua Bengio. Object recognition with gradient-based learning. In Shape, contour and grouping in computer vision, pages 319–345. Springer, 1999. [37] Jaehoon Lee, Yasaman Bahri, Roman Novak, Sam Schoenholz, Jeffrey Pennington, and Jascha Sohl-dickstein. Deep Neural Networks as Gaussian Processes. In International Conference on Learning Representations, 2018. URL https://openreview.net/forum?id=B1EA-M-0Z. [38] Yujia Li, Daniel Tarlow, Marc Brockschmidt, and Richard Zemel. Gated Graph Sequence Neural Networks. arXiv:1511.05493 [cs, stat], November 2015. [39] Wolfgang Maass, Thomas Natschläger, and Henry Markram. Real-Time Computing Without Stable States: A New Framework for Neural Computation Based on Perturbations. Neural Computation, 14(11):2531–2560, November 2002. ISSN 0899-7667, 1530-888X. doi: 10.1162/ 089976602760407955. [40] Alexander G. de G. Matthews, Jiri Hron, Mark Rowland, Richard E. Turner, and Zoubin Ghahramani. Gaussian Process Behaviour in Wide Deep Neural Networks. In International Conference on Learning Representations, 2018. URL https://openreview.net/forum? id=H1-nGgWC-. [41] Radford M Neal. BAYESIAN LEARNING FOR NEURAL NETWORKS. PhD Thesis, University of Toronto, 1995. [42] Roman Novak, Yasaman Bahri, Daniel A. Abolafia, Jeffrey Pennington, and Jascha Sohl- Dickstein. Sensitivity and Generalization in Neural Networks: an Empirical Study. In International Conference on Learning Representations, 2018. URL https://openreview.net/ forum?id=HJC2SzZCW. [43] Roman Novak, Lechao Xiao, Jaehoon Lee, Yasaman Bahri, Daniel A Abolafia, Jeffrey Pennington, and Jascha Sohl-Dickstein. Bayesian Deep Convolutional Networks with Many Channels are Gaussian Processes. arXiv preprint arXiv:1810.05148, 2018. [44] Jeffrey Pennington, Richard Socher, and Christopher Manning. Glove: Global Vectors for Word Representation. pages 1532–1543. Association for Computational Linguistics, 2014. doi: 10.3115/v1/D14-1162. URL http://aclweb.org/anthology/D14-1162. 04219.

<!-- page 14 -->

[45] Jeffrey Pennington, Samuel Schoenholz, and Surya Ganguli. Resurrecting the sigmoid in deep learning through dynamical isometry: theory and practice. In I. Guyon, U. V. Luxburg,  
S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett, editors, Advances in Neural Information Processing Systems 30, pages 4788–4798. Curran Associates, Inc., 2017. 00004. [46] Ben Poole, Subhaneil Lahiri, Maithreyi Raghu, Jascha Sohl-Dickstein, and Surya Ganguli. Exponential expressivity in deep neural networks through transient chaos. In Advances In Neural Information Processing Systems, pages 3360–3368, 2016. 00047. [47] David E Rumelhart, Geoffrey E Hinton, and Ronald J Williams. Learning internal representations by error propagation. Technical report, California Univ San Diego La Jolla Inst for Cognitive Science, 1985. [48] Nico Schlömer. QuadPy: Numerical integration (quadrature, cubature) in Python, 2016–. URL https://github.com/nschloe/quadpy. [Online; accessed <today>]. [49] Samuel S. Schoenholz, Justin Gilmer, Surya Ganguli, and Jascha Sohl-Dickstein. Deep Information Propagation. arXiv:1611.01232 [cs, stat], November 2016. URL http://arxiv.org/ abs/1611.01232. arXiv: 1611.01232. [50] Samuel S. Schoenholz, Justin Gilmer, Surya Ganguli, and Jascha Sohl-Dickstein. Deep Information Propagation. 2017. URL https://openreview.net/pdf?id=H1W1UN9gg. [51] Benjamin Schrauwen. An overview of reservoir computing: Theory, applications and implementations. page 12, 2007. [52] Elias M. Stein and Rami Shakarchi. Functional analysis: introduction to further topics in analysis. Princeton University Press, 2011. [53] Guillermo Valle-Pérez, Chico Q. Camargo, and Ard A. Louis. Deep learning generalizes because the parameter-function map is biased towards simple functions. arXiv:1805.08522 [cs, stat], May 2018. [54] Mark van der Wilk, Carl Edward Rasmussen, and James Hensman. Convolutional Gaussian Processes. In Advances in Neural Information Processing Systems 30, pages 2849–2858, 2017. [55] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, \Lukasz Kaiser, and Illia Polosukhin. Attention is All You Need. In Advances in Neural Information Processing Systems, pages 5998–6008, 2017. [56] Christopher K I Williams. Computing with Infinite Networks. In Advances in neural information processing systems, page 7, 1997. [57] Andrew G Wilson, Zhiting Hu, Ruslan R Salakhutdinov, and Eric P Xing. Stochastic Variational Deep Kernel Learning. In Advances in Neural Information Processing Systems, pages 2586– 2594, 2016. [58] Andrew Gordon Wilson, Zhiting Hu, Ruslan Salakhutdinov, and Eric P Xing. Deep kernel learning. In Artificial Intelligence and Statistics, pages 370–378, 2016. [59] Lechao Xiao, Yasaman Bahri, Jascha Sohl-Dickstein, Samuel Schoenholz, and Jeffrey Pennington. Dynamical Isometry and a Mean Field Theory of CNNs: How to Train 10,000- Layer Vanilla Convolutional Neural Networks. In Proceedings of the 35th International Conference on Machine Learning, volume 80 of Proceedings of Machine Learning Research, pages 5393–5402, Stockholmsmässan, Stockholm Sweden, July 2018. PMLR. URL http://proceedings.mlr.press/v80/xiao18a.html. [60] Greg Yang. Scaling Limits of Wide Neural Networks with Weight Sharing: Gaussian Process Behavior, Gradient Independence, and Neural Tangent Kernel Derivation. arXiv:1902.04760 [cond-mat, physics:math-ph, stat], February 2019. [61] Greg Yang and Hadi Salman. A Fine-Grained Spectral Perspective on Neural Networks. July 2019.

<!-- page 15 -->

[62] Greg Yang and Sam S. Schoenholz. Deep Mean Field Theory: Layerwise Variance and Width Variation as Methods to Control Gradient Explosion. February 2018. URL https: //openreview.net/forum?id=rJGY8GbR-. [63] Greg Yang and Samuel S. Schoenholz. Mean Field Residual Network: On the Edge of Chaos. In Advances in neural information processing systems, 2017. [64] Greg Yang, Jeffrey Pennington, Vinay Rao, Jascha Sohl-Dickstein, and Samuel S. Schoenholz. A Mean Field Theory of Batch Normalization. September 2018. URL https://openreview. net/forum?id=SyMDXnCcF7. [65] Greg Yang, Jeffrey Pennington, Vinay Rao, Jascha Sohl-Dickstein, and Samuel S. Schoenholz. A Mean Field Theory of Batch Normalization. arXiv:1902.08129 [cond-mat], February 2019. URL http://arxiv.org/abs/1902.08129. arXiv: 1902.08129.

<!-- page 16 -->

<span id="page-15-1"></span>

## --- **NETSOR program 3** Batchnorm (with Fully Connected Layers) over Multiple Batches ---

```
// For  $\phi : \mathbb{R} \rightarrow \mathbb{R}, h \in \mathbb{R}^B$ ,
// let  $\tilde{\phi}(h) = \phi((h - \nu(h))/\sigma(h))$ ,
// where  $\nu(h) = \frac{1}{B} \sum_{i=1}^B h_i$ ,
//  $\sigma(h) = \sqrt{\frac{1}{B} \sum_{i=1}^B (h_i - \nu(h))^2}$ .
// Let  $\tilde{\phi}_i, i \in [B]$ , be the ith coordinate of  $\tilde{\phi}$ .
// Embeddings of k batches of inputs
// with ath batch having size  $B_a$ 
Input:  $\{W^1 x^{ia} : G(n)\}_{a \in [k], i \in [B_a]}$ 
Input:  $W^2, \dots, W^L : A(n, n)$ 
// Readout layer
Input:  $v : G(n)$ 

for  $a \in [k]$  and  $i \in [B_a]$  do
   $x^{1ia} := \tilde{\phi}_i(W^1 x^{1a}, \dots, W^l x^{Baa})$ 
  :  $H(n)$ 
end for for  $l = 2, \dots, L$  do for  $a \in [k]$  and  $i \in [B_a]$  do
     $h^{lia} := W^l x^{l-1,ia} : G(n)$ 
  end for for  $a \in [k]$  and  $i \in [B_a]$  do
     $x^{lia} := \tilde{\phi}_i(h^{l1a}, \dots, h^{lBaa}) : H(n)$ 
  end for end for Output:  $\{v^\top x^{Lia} / \sqrt{n}\}_{a \in [k], i \in [B_a]}$
```

---

<span id="page-15-0"></span>

## A Writing Standard Architectures in NETSOR

In this section, we showcase example programs for batchnorm, skip connection, convolution, pooling, GRU/LSTM, and (scaled) attention. In most cases, we demonstrate the computation on a single input batch, image, or sequence. Generalization to multiple inputs is obvious and follows the pattern of [Program 2](#). It should also be apparent that any composition of these gadgets can be expressed in NETSOR.

Additionally, observe that all nonlinearities used in these programs are controlled ([Definition 5.3](#)) or parameter-controlled ([Definition C.1](#)), so that [Theorem 5.4](#) or [Theorem C.4](#) applies. Also we remark that the GP convergence results for batchnorm, GRU/LSTM (and RNNs in general), and attention are new.

**Batchnorm, Fully-Connected** Let  $\tilde{\phi} : \mathbb{R}^B \rightarrow \mathbb{R}^B$ ,

$$\tilde{\phi}(h) \stackrel{\text{def}}{=} \phi\left(\frac{h - \nu(h)}{\sigma(h)}\right), \quad \text{where} \quad \nu(h) \stackrel{\text{def}}{=} \frac{1}{B} \sum_{i=1}^B h_i, \quad \sigma(h) \stackrel{\text{def}}{=} \sqrt{\frac{1}{B} \sum_{i=1}^B (h_i - \nu(h))^2}, \quad (4)$$

be batchnorm followed by coordinatewise nonlinearity  $\phi$ , where  $h \in \mathbb{R}^B$  should be interpreted as a single neuron across a batch, and  $\nu$  and  $\sigma$  are the *batch* mean and standard deviations. Here,  $B$  should be thought of as fixed while  $n \rightarrow \infty$ . Then, given a batch of G-vars  $y^1, \dots, y^B : G(n)$  (for example, they could be the preactivations after applying a linear layer), we can express the application of batchnorm via [Nonlin](#) as

$$x^1 := \tilde{\phi}_1(y^1, \dots, y^B), \quad \dots, \quad x^B := \tilde{\phi}_B(y^1, \dots, y^B), \quad (5)$$

producing  $B$  H-vars  $x^1, \dots, x^B : H(n)$ . [Program 3](#) expresses more generally the computation of a batchnorm network on multiple batches and over multiple layers. Here, each “for-loop” is just shorthand for the corresponding unrolled program (since [Definition 4.1](#) doesn’t allow for-loops).

**Skip Connection** If  $x : H(n)$  is previous layer activation, and we have weights  $W : A(n, n)$  and bias  $b : G(n)$ , then we can express skip connection as

| $\tilde{h} := Wx$        | <a href="#">MatMul</a>  |
|--------------------------|-------------------------|
| $h := \tilde{h} + b$     | <a href="#">LinComb</a> |
| $\bar{x} := x + \phi(h)$ | <a href="#">Nonlin</a>  |

**(Graph) Convolution** Consider a convolution network with  $L$  layers, with layer  $l$  having  $n^l$  channels, with kernel positions  $\ker^l$  (for example, for a  $3 \times 5$  kernel,  $\ker^l = [3] \times [5]$ ), and with feature map pixel positions  $pos^l$  (for example, for a  $128 \times 256$  feature map,  $pos^l = [128] \times [256]$ ).

<!-- page 17 -->

<span id="page-16-0"></span>

## NETSOR program 4 2-Layer Convolutional Network with Global Average Pooling

## // Layer 2 Convolution

| Input: \$\{ W _ j ^ 1 x _ { i + j } : G ( n ^ 1 ) \} _ { j \in k e r ^ 1 , i \in p o s ^ 1 }\$ |              |                                              |
|------------------------------------------------------------------------------------------------|--------------|----------------------------------------------|
|                                                                                                | .t. i+j∈pos0 | for j ∈ ker2 , i ∈ pos1 s.t. i + j ∈ pos2 do |

| \$\mathbf { I n p u t : } \ \{ W _ { j } ^ { 2 } : \mathsf { A } ( n ^ { 2 } , n ^ { 1 } ) \} _ { j \in k e r ^ { 2 } }\$ // Readout weights                                                                                                              | // Convolution Weights Multiplication                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Input: v : G(n 2 ) // Layer 1 Convolution for i ∈ pos1 do // Directly use input embeddings // LinComb // Sum is over all j ∈ ker1 such that // there is i 0 ∈ pos0 with i 0 = j + i h i 1 := P j W1 j xi+j : G(n 1 ) x i 1 := φ(h i 1 ) : H(n 1 ) end for | // MatMul h i;j 2 := W1 j x i+j 1 : G(n 2 ) end for for i ∈ pos2 do // Sum is over all j ∈ ker2 such that // there is i 0 ∈ pos1 with i 0 = j + i \$h _ { i } ^ { 2 } : = \sum _ { j } h _ { i , j } ^ { 2 } : { \bf G } ( n ^ { 2 } )\$ end for // Nonlinearity & Global Average Pooling \$\bar { x } ^ 2 : = \frac { 1 } {   p o s ^ 2   } \sum _ { i \in p o s ^ 2 } \phi ( h _ i ^ 2 ) : \mathsf { H } ( n ^ 2 )\$ Output: \$v ^ { \top } \bar { x } ^ 2 / \sqrt { n ^ 2 }\$ |

Then we can describe the weights of a stride-1 convolution as  $\{W_{i\alpha\beta}^l\}_{l \in [L], i \in \ker l, \alpha \in [n^l], \beta \in [n^{l-1}]}$ , so that for each  $i \in \ker l$ ,  $W_i^l \in \mathbb{R}^{n^l \times n^{l-1}}$  is a dense matrix. Further, suppose  $x$  is an image input to the network with pixel coordinates  $pos^0$  and  $n^0$  channels,  $\{x_{i\alpha}\}_{i \in pos^0, \alpha \in [n^0]}$ , so that  $x_i$  is a vector of dimension  $n^0$ . Then the application of the convolution  $W^1$  on  $x$  is given by

 $h_i^1 := (W^1 * x)_i = \sum_j W_j^1 x_{i+j} \in \mathbb{R}^{n^1}, \quad h_{i\alpha}^1 = (W^1 * x)_{i\alpha} = \sum_{j\beta} W_{j\alpha\beta}^1 x_{i+j, \beta} \in \mathbb{R},$ 

where the sums are over  $j \in \ker^1, i + j \in \text{pos}^0$ , and  $\beta \in [n^0]$ . For higher layers we have similar formulas, with the only difference that we treat  $W_j^1 x_{i+j}$  as input G-vars but treat  $W_j^{l+1} x_{i+j}^l, l \geq 2$ , as a **MatMul** operation. Thus, our framework can express CNN computations by expressing the individual matrix multiplications  $W_j x_{i+j}$  and reusing the matrices  $W_j$ . **Program 4** shows a simple example program, and **Program 7** shows a full-fledged example over multiple inputs. Again, each “for-loop” is just shorthand for the corresponding unrolled program. Higher stride and general graph convolution can be expressed likewise.

**Pooling** We continue the notational scheme of the exposition on convolutions above. Given the feature maps of layer  $l$ ,  $\{x_{i\alpha}\}_{i \in \text{pos}^l, \alpha \in [n^l]}$ , global average pooling produces a single vector  $\bar{x} = \{\bar{x}_\alpha\}_{\alpha \in [n^l]}$  given by

$$\bar{x} := \frac{1}{|pos^l|} \sum_{i \in pos^l} x_i, \quad \text{using LinComb.}$$

See **Program 4** for an example in combination with convolutional layers. We can similarly express max pooling. Suppose  $pos^l = [2k] \times [2k]$ . Then max pooling with, for example,  $2 \times 2$  kernel and stride of 2 would produce  $\{\hat{x}_{j\alpha}\}_{j \in [k] \times [k], \alpha \in [n^l]}$ , with

$$\hat{x}_{j\alpha} := \max(\{x_{2j+i, \alpha}\}_{i \in \{0,1\} \times \{0,1\}, 2j+i \in \text{pos}^l}), \quad \text{using **Nonlin.**}$$

**GRU and LSTM** We present a program expressing GRU computation in [Program 5](#); the program for LSTM is similar and is omitted. The overall pattern is similar to the program for simple RNN ([Program 2](#)), but with a crucial subtlety regarding the gating mechanism. In [Program 5](#),  $\tilde{z}^s$ ,  $\tilde{r}^s$ ,  $\hat{h}^s$  are G-vars, but the gates  $\sigma(\tilde{z}^s)$ ,  $\sigma(\tilde{r}^s)$  (where  $\sigma$  is sigmoid) and the candidate update  $\phi(\hat{h}^s)$  are not G-vars. As we can only apply [Nonlin](#) to G-vars, this requires us to unroll the definition of  $h^s$  to be a function of only G-vars. However, [Appendix E](#) presents expanded, but semantically equivalent versions of NETSOR which allow a more succinct representation of the same computation; see [Program 11](#). Finally, [Program 8](#) presents a full-fledged program with multiple input sequences.

<!-- page 18 -->

<span id="page-17-0"></span>**NETSOR program 5** GRU, with Gating Function  $\sigma$  and Activation Function  $\phi$ 

// Embeddings of input sequence

**Input:**  $U_z x^1, \dots, U_z x^T : \mathbf{G}(n)$ 

**Input:**  $U_r x^1, \dots, U_r x^T : \mathbf{G}(n)$ 

**Input:**  $U_h x^1, \dots, U_h x^T : \mathbf{G}(n)$ 

// Parameters

**Input:**  $W_z, W_r, W_h : \mathbf{A}(n, n)$ 

**Input:**  $b_z, b_r, b_h : \mathbf{G}(n)$ 

// Initial GRU state

**Input:**  $h^0 : \mathbf{G}(n)$ 

// Readout layer

**Input:**  $v : \mathbf{G}(n)$ 

// Time step 1

 $h_z^1 := W_z h^0 : \mathbf{G}(n)$ 

 $\tilde{z}^1 := h_z^1 + U_z x^1 + b_z : \mathbf{G}(n)$ 

 $h_r^1 := W_r h^0 : \mathbf{G}(n)$ 

 $\tilde{r}^1 := h_r^1 + U_r x^1 + b_r : \mathbf{G}(n)$ 

//  $\sigma$  is gating function, typically sigmoid; applying *Nonlin*

 $\hat{h}^0 := h^0 \odot \sigma(\tilde{r}^1) : \mathbf{H}(n)$ 

 $h_h^1 := W_h \hat{h}^0 : \mathbf{G}(n)$ 

 $\tilde{h}^1 := h_h^1 + U_h x^1 + b_h : \mathbf{G}(n)$ 

// Apply *Nonlin*

//  $\phi$  is activation function, typically tanh

 $h^1 := (1 - \sigma(\tilde{z}^1)) \odot h^0 + \sigma(\tilde{z}^1) \odot \phi(\tilde{h}^1) : \mathbf{H}(n)$ 

// Time step 2

 $h_z^2 := W_z h^1 : \mathbf{G}(n)$ 

 $\tilde{z}^2 := h_z^2 + U_z x^2 + b_z : \mathbf{G}(n)$ 

 $h_r^2 := W_r h^1 : \mathbf{G}(n)$ 

 $\tilde{r}^2 := h_r^2 + U_r x^2 + b_r : \mathbf{G}(n)$ 

// Morally,  $\hat{h}^1 = \sigma(\tilde{r}^1) \odot h^1$ , but we need to unroll  $h^1$  to apply *Nonlin*

// This can be expressed with more brevity using NETSOR ; see *Remark E.5*

 $\hat{h}^1 := \sigma(\tilde{r}^1) \odot ((1 - \sigma(\tilde{z}^1)) \odot h^0 + \sigma(\tilde{z}^1) \odot \phi(\tilde{h}^1)) : \mathbf{H}(n)$ 

 $h_h^2 := W_h \hat{h}^1 : \mathbf{G}(n)$ 

 $\tilde{h}^2 := h_h^2 + U_h x^2 + b_h : \mathbf{G}(n)$ 

// Unrolling  $h^2$  to a coordinatewise function of  $G$ -vars

 $h^2 := (1 - \sigma(\tilde{z}^2)) \odot (1 - \sigma(\tilde{z}^1)) \odot h^0 + (1 - \sigma(\tilde{z}^2)) \odot \sigma(\tilde{z}^1) \odot \phi(\tilde{h}^1) + \sigma(\tilde{z}^2) \odot \phi(\tilde{h}^2) : \mathbf{H}(n)$ 

// Time step 3

 $\vdots$ 

// Time step  $T$ 

// Define  $\tilde{z}^T, \tilde{r}^T, \tilde{h}^T$  just like above

 $\vdots$ 

// Unrolling  $h^T$  to a coordinatewise function of  $G$ -vars

 $h^T := h^0 \odot \odot_{i=1}^T (1 - \sigma(\tilde{z}^i)) + \sum_{j=1}^T \phi(\tilde{h}^j) \odot \sigma(\tilde{z}^j) \odot \odot_{l=j+1}^T (1 - \sigma(\tilde{z}^l)) : \mathbf{H}(n)$ 

**Output:**  $(v^T h^1 / \sqrt{n}, \dots, v^T h^T / \sqrt{n})$ 

<span id="page-17-2"></span><span id="page-17-1"></span>**Layernorm** Layernorm requires the extended rule  $\text{Nonlin}^+$  to express. Recall for  $x \in \mathbb{R}^n$  (thought of as the vector of activations with one entry per neuron in a layer; contrast with batchnorm),  $\text{Layernorm}(x) = \frac{x-\nu(x)}{\sigma(x)}$  where  $\nu(x) = \frac{1}{n} \sum_{\alpha} x_{\alpha}$  and  $\sigma(x) = \sqrt{\frac{1}{n} \sum_{\alpha=1}^n (x_{\alpha} - \nu(x))^2}$ . As we will see,  $\nu(x)$  and  $\sigma(x)$  will both converge a.s. to a deterministic limit. Thus  $\text{Layernorm}(x)$  is just a linear combination of  $x$  with the constant-1s vector (considered as a input G-var), with (roughly

<!-- page 19 -->

deterministic) coefficients  $\mu(x)$  and  $\sigma(x)$ . This is expressible using the **Nonlin<sup>+</sup>** rule:

## Layernorm(x) := ψ(x; ν(x), σ(x)), where ψ(x; θ1, θ2) def = x − θ1

Similarly, if layernorm is followed up by a nonlinearity φ, then we can express

$$\phi(\text{Layernorm}(x)) := \psi(x; \nu(x), \sigma(x)), \quad \text{where} \quad \psi(x; \theta_1, \theta_2) \stackrel{\text{def}}{=} \phi\left(\frac{x- \theta_1}{\theta_2}\right).$$

If layernorm is preceded by a nonlinearity, then likewise we can write

Layernorm(φ(x)) := ψ(x; ν(φ(x)), σ(φ(x))), where ψ(x; θ1, θ2) def = φ(x) − θ1 θ .

**Scaled Attention** Scaled attention requires the extended rule **Nonlin<sup>+</sup>** to express. Consider the following version of scaled attention: Given a query vector  $q \in \mathbb{R}^n$ , keys  $k^i \in \mathbb{R}^n$  for each  $i \in [r]$ , and corresponding values  $v^i \in \mathbb{R}^m$ ,  $i \in [r]$ , we can define the following scaled attention

Attention(q, {k i }i , {v i }i) def = Xr aiv i , ai def = SoftMax(q >k 1 /n, . . . , q>k r /n)i .

If  $q, k^i$  are given as H-vars in a NETSOR program, then [Theorem 5.4](#) will show that  $q^\top k^i/n$  converges almost surely to a deterministic limit, so that each  $a_i$  converges likewise. If each  $v^i = \psi(g^i)$  for some G-var  $g^i$  and fixed nonlinearity  $\psi$ , then attention can be expressed as follows using **Nonlin<sup>+</sup>**:

$$\text{Attention}(q, \{k^i\}_i, \{v^i\}_i) = \phi(g^1, \dots, g^r; a_1, \dots, a_r)$$
where

$$\phi(x^1, \dots, x^r; \theta_1, \dots, \theta_r) \stackrel{\text{def}}{=} \theta_1 \psi(x^1) + \dots + \theta_r \psi(x^r).$$
More complicated variants, such as allowing  $\psi$  to take multiple G-vars as inputs, is likewise expressible. When used as part of a decoder, a mask needs to be placed on the pre-softmax values so that no attention is paid to tokens *in the future*. This is aptly called *masked attention* and is given by the following formula: for  $j \in [r]$ ,

MaskedAttention<sub>j</sub>( $q, \{k^i\}_{i=1}^r, \{v^i\}_{i=1}^r) = \sum_{i=1}^r a_i^j v^i$ ,  
 where  $a_i^j = \text{SoftMax}(q^\top k^1/n, \dots, q^\top k^j/n, -\infty, \dots, -\infty)_i$ .  
 be expressed in NETSOR in the same fashion as (non-masked) atten-  
 ani et al. [55] scales the pre-softmax values by  $1/\sqrt{n}$  instead of  $1/n$   
 $a_i = \text{SoftMax}(q^\top k^1/\sqrt{n}, \dots, q^\top k^r/\sqrt{n})_i$ .

It can obviously be expressed in NETSOR in the same fashion as (non-masked) attention.

Note that Vaswani et al. [55] scales the pre-softmax values by  $1/\sqrt{n}$  instead of  $1/n$ :

This is useful if  $q_\alpha k_\alpha^i$  has mean zero (averaged over  $\alpha$ ) for each  $i$ , so that  $q^\top k^i / \sqrt{n}$  becomes roughly Gaussian, whereas  $q^\top k^i / n$  converges to 0. However, when the zero-mean condition doesn't hold,  $q^\top k^i / \sqrt{n}$  would only blow up to infinity.

<span id="page-18-0"></span>

## B Example GP Kernel Computation with NETSOR

In this section, we show how to compute the GP kernel of different architecture, following the recursive construction of Theorem 5.4.

First, we review the V-transform of a nonlinearity.

<span id="page-18-1"></span>Definition B.1. Given a multivariate nonlinearity Φ : R B → R B, its V-transform VΦ is a function taking B × B positive semidefinite matrices to B × B positive semidefinite matrices, and is given by the following formula

VΦ(K) def = E z∼N(0,K) Φ(z)Φ(z) >.

When  $\phi : \mathbb{R} \rightarrow \mathbb{R}$ , we take  $V_\phi$  to be  $V$ -transform of the  $\mathbb{R}^B \rightarrow \mathbb{R}^B$  function that applies  $\phi$  to each coordinate.

<!-- page 20 -->

We collect below some of the common V-transforms. Here we describe the V-transforms using the function notation of kernels, but we shall freely switch between the function notation and the matrix notation in what follows.

<span id="page-19-1"></span>Fact B.2 ([11]). For any kernel K,

$$\begin{aligned} V_{\text{ReLU}}(K)(x, x') &= \frac{1}{2\pi} (\sqrt{1 - c^2} + (\pi - \arccos c)c) \sqrt{K(x, x)K(x', x')} \\ V_{\text{ReLU}'}(K)(x, x') &= \frac{1}{2\pi} (\pi - \arccos c) \end{aligned}$$

where  $c = K(x, x') / \sqrt{K(x, x)K(x', x')}$ .

<span id="page-19-2"></span>Fact B.3 ([41]). For any kernel K,

Verf(K)(x, x0 ) = 2 π arcsin p (K(x, x) + 0.5)(K(x K(x, x0 ) 0 , x0) + 0.5) 4 Verf 0 (K)(x, x0 ) = π p (1 + 2K(x, x))(1 + 2K(x 0 , x0)) − 4K(x, x0) 2 .

**Fact B.4.** *Let  $\phi(x) = \exp(x/\sigma)$  for some  $\sigma > 0$ . For any kernel  $K$ ,*

$$V_{\phi}(K)(x, x') = \exp\left(\frac{K(x, x) + 2K(x, x') + K(x', x')}{2\sigma^2}\right).$$

In Appendix B.3, we will also discuss the V-transform of batchnorm (which has been derived in [65]).

## B.1 MLP

The kernel computation of a multilayer perceptron is by now well-known [46, 50, 37]. In this section, we work out an example of how to recover the usual kernel computation via tensor programs.

<span id="page-19-0"></span>

## B.1.1 MLP with Single Input (Program 1)

The aim here is to illustrate step-by-step applications of Eq. (2) for **Program 1**, but note that in practice, it is often more convenient to find some bulk recursive or compositional structure of  $\Sigma$ , and to leverage that structure for computing  $\Sigma$  (see **Appendix B.2** for an example).

For simplicity, assume the nonlinearities  $\phi$  are ReLUs and the widths  $n^1 = n^2 = n$  to satisfy **Assumption 5.1**. By **Corollary 5.5**, we know that the output of the MLP,  $v^T x^2 / \sqrt{n}$ , is distributed as a Gaussian with mean 0 and variance of  $\sigma^2 \mathbb{E}_z \phi^2(z)$ , where  $z \sim \mathcal{N}(\mu(h^2), \Sigma(h^2, h^2))$ , and  $h^2$  is the layer 2 preactivation (also a G-var) in **Program 1**. Therefore, all we need is to compute  $\mu(h^2)$  and  $\Sigma(h^2, h^2)$  using (2), which requires the calculation of  $\mu$  and  $\Sigma$  for possibly all the other G-vars in **Program 1** due to the recursive nature of (2). In this example, we shall compute all entries of  $\mu$  and  $\Sigma$  explicitly as a demonstration. We do so for each G-var in the order of appearance in the NETSOR program. Explicitly, the ordering is  $\mathcal{G} = (W^1 x, b^1, b^2, v, h^1, \tilde{h}^2, h^2)$ . The input G-vars are  $W^1 x, b^1, b^2$ , and  $v$ , and the sole input A-var is  $W^2$ .

Setup In the fashion of typical Glorot initializations, we shall sample the parameters W1 , W2 , b1 , b2 of the network as

$$W_{\alpha\beta}^1 \sim \mathcal{N}(0, 1/\dim x), W_{\alpha\beta}^2 \sim \mathcal{N}(0, 1/n), v_{\alpha} \sim \mathcal{N}(0, 1), b_{\alpha}^1 \sim \mathcal{N}(0, 1), b_{\alpha}^2 \sim \mathcal{N}(0, 1).$$

This corresponds, in the context of **Assumption 5.1**, to setting  $\sigma_{W^2} = 1$ ,  $\mu^{\text{in}} = 0$  (in particular,  $\mu(W^1 x) = \mu^{\text{in}}(W^1 x) = 0$  due to the sampling of  $W^1$ ), and  $\Sigma^{\text{in}}$  as follows:

<!-- page 21 -->

$$\begin{aligned} \Sigma^{\text{in}}(W^1 x, W^1 x) &= 1 \\ \Sigma^{\text{in}}(b^1, b^1) &= 1 \\ \Sigma^{\text{in}}(b^2, b^2) &= 1 \\ \Sigma^{\text{in}}(b^2, b^1) &= 0 \\ \Sigma^{\text{in}}(v, v) &= 1 \\ \Sigma^{\text{in}}(b^i, W^1 x) &= 0 \text{ for } i \in \{1, 2\} \\ \Sigma^{\text{in}}(b^i, v) &= 0 \text{ for } i \in \{1, 2\} \\ \Sigma^{\text{in}}(v, W^1 x) &= 0 \end{aligned}$$

**Calculating  $\mu$  and  $\Sigma$**  Now we will show a detailed calculation of  $\mu$  and  $\Sigma$  for all of the G-vars  $\mathcal{G}$  appearing here. By the input G-var case of [Eq. \(2\)](#),

$$\Sigma(W^1 x, W^1 x) = \Sigma^{\text{in}}(W^1 x, W^1 x) = 1$$

$$\begin{aligned} \Sigma(b^1, b^1) &= \Sigma^{\text{in}}(b^1, b^1) = 1 \\ \Sigma(b^2, b^2) &= \Sigma^{\text{in}}(b^2, b^2) = 1 \\ \Sigma(b^1, b^2) &= \Sigma^{\text{in}}(b^2, b^1) = 0 \\ \Sigma(v, v) &= \Sigma^{\text{in}}(v, v) = 1 \\ \Sigma(W^1x, b^i) &= \Sigma(b^i, W^1x) = \Sigma^{\text{in}}(b^i, W^1x) = 0 \text{ for } i \in \{1, 2\} \\ \Sigma(v, b^i) &= \Sigma(b^i, v) = \Sigma^{\text{in}}(b^i, v) = 0 \text{ for } i \in \{1, 2\} \\ \Sigma(W^1x, v) &= \Sigma(v, W^1x) = \Sigma^{\text{in}}(v, W^1x) = 0 \end{aligned}$$

Next, we extend  $\mu$  and  $\Sigma$  to  $h^1$ , introduced via **LinComb** by  $h^1 := W^1x + b^1$ . Note that  $h^1$  is a G-var of the form  $g = \sum_i a_i y^i$  where  $a_1 = a_2 = 1$ ,  $y^1 = W^1x$ , and  $y^2 = b^1$ . Therefore, by the **LinComb** case of Eq. (2),

$$\begin{aligned}\mu(h^1) &= \mu(W^1x) + \mu(b^1) = 0 \\ \Sigma(h^1, W^1x) &= \Sigma(W^1x, W^1x) + \Sigma(b^1, W^1x) = 1 + 0 = 1 \\ \Sigma(h^1, b^1) &= \Sigma(W^1x, b^1) + \Sigma(b^1, b^1) = 0 + 1 = 1 \\ \Sigma(h^1, b^2) &= \Sigma(W^1x, b^2) + \Sigma(b^1, b^2) = 0 + 0 = 0 \\ \Sigma(h^1, v) &= \Sigma(W^1x, v) + \Sigma(b^1, v) = 0 + 0 = 0 \\ \Sigma(h^1, h^1) &= \Sigma(h^1, W^1x) + \Sigma(h^1, b^1) = 1 + 1 = 2.\end{aligned}$$

So  $h^1$  is correlated with  $W^1x$  and  $b^1$  in obvious ways, and is independent from  $b^2$  and  $v$ .

Next, we extend  $\mu$  and  $\Sigma$  to, introduced via **MatMul** by  $\tilde{h}^2 := W^2 x^1$ . Note that  $\tilde{h}^2$  is a G-var of the form  $g = Wh$  where  $W = W^2$  is an A-var, and  $h = x^1$  is an H-var introduced by  $x^1 := \text{ReLU}(h^1)$ . Therefore, by the “otherwise” case of **Eq. (2)**,

$$\begin{aligned}\mu(\tilde{h}^2) &= 0 \\\Sigma(\tilde{h}^2, W^1 x) &= 0 \\\Sigma(\tilde{h}^2, b^1) &= 0 \\\Sigma(\tilde{h}^2, b^2) &= 0 \\\Sigma(\tilde{h}^2, v) &= 0 \\\Sigma(\tilde{h}^2, h^1) &= 0\end{aligned}$$

and by the MatMul case of Eq. (2) (setting  $\phi$  and  $\bar{\phi}$  there to both be ReLU)

$$\Sigma(\tilde{h}^2, \tilde{h}^2) = \sigma_{W^2}^2 \mathbb{E}_z \phi(z) \bar{\phi}(z) = \mathbb{E}_z \text{ReLU}(z)^2 = 1$$
$$\text{where } z \sim \mathcal{N}(\mu(h^1), \Sigma(h^1, h^1)) = \mathcal{N}(0, 2).$$

<!-- page 22 -->

<span id="page-21-0"></span>

## NETSOR program 6 MLP Computation on a Set of Inputs

```
// Embeddings of inputs
Input:  $W^1x^1, \dots, W^1x^B : \mathbf{G}(n)$ 
// Biases across  $L$  layers
Input:  $b^1, \dots, b^L : \mathbf{G}(n)$ 
// Weights from layer 2 on
Input:  $W^2, \dots, W^L : \mathbf{A}(n, n)$ 
// Readout weights
Input:  $v : \mathbf{G}(n)$ 
    for  $i = 1, \dots, B$  do
       $h^{1i} := W^1x^i + b^1 : \mathbf{G}(n)$ 
       $x^{1i} := \phi(h^{1i}) : \mathbf{H}(n)$ 
    for  $l = 2, \dots, L$  do
       $\tilde{h}^{li} := W^lx^{l-1,i} : \mathbf{G}(n)$ 
       $h^{li} := \tilde{h}^{li} + b^l : \mathbf{G}(n)$ 
       $x^{li} := \phi(h^{li}) : \mathbf{H}(n)$ 
    end for end for Output:  $(v^\top x^{L1} / \sqrt{n}, \dots, v^\top x^{LB} / \sqrt{n})$
```

Thus,  $\tilde{h}^2$  can be thought of as “independent” from all other G-vars.

Finally, we extend  $\mu$  and  $\Sigma$  to  $h^2$ , introduced via **LinComb** by  $h^2 := \tilde{h}^2 + b^2$ . Note that  $h^2$  is a G-var of the form  $g = \sum_i a_i y^i$  where  $a_1 = a_2 = 1$ ,  $y^1 = \tilde{h}^2$ , and  $y^2 = b^2$ . Then by the **LinComb** case of Eq. (2),

$$\begin{aligned}\mu(h^2) &= \mu(\tilde{h}^2) + \mu(b^2) = 0 \\ \Sigma(h^2, W^1x) &= \Sigma(\tilde{h}^2, W^1x) + \Sigma(b^2, W^1x) = 0 + 0 = 0 \\ \Sigma(h^2, b^1) &= \Sigma(\tilde{h}^2, b^1) + \Sigma(b^2, b^1) = 0 + 0 = 0 \\ \Sigma(h^2, b^2) &= \Sigma(\tilde{h}^2, b^2) + \Sigma(b^2, b^2) = 0 + 1 = 1 \\ \Sigma(h^2, v) &= \Sigma(\tilde{h}^2, v) + \Sigma(b^2, v) = 0 + 0 = 0 \\ \Sigma(h^2, h^1) &= \Sigma(\tilde{h}^2, h^1) + \Sigma(b^2, h^1) = 0 \\ \Sigma(h^2, \tilde{h}^2) &= \Sigma(\tilde{h}^2, \tilde{h}^2) + \Sigma(b^2, \tilde{h}^2) = 1 + 0 = 1 \\ \Sigma(h^2, h^2) &= \Sigma(\tilde{h}^2, h^2) + \Sigma(b^2, h^2) = \Sigma(h^2, \tilde{h}^2) + \Sigma(h^2, b^2) = 1 + 1 = 2.\end{aligned}$$

Note that  $h^2$  turns out to be “independent” from  $h^1$ , i.e.  $\Sigma(h^2, h^1) = 0$ , just as one might expect from the mean field or the NNGP literature.

**Distribution of the Program Output** We are now done with calculating  $\mu(g)$  and  $\Sigma(g, g')$  for all  $g, g' \in \mathcal{G}$ . Recall the output of the program is  $v^\top x^2 / \sqrt{n}$ , where  $x^2$  was introduced via **Nonlin** by  $x^2 := \text{ReLU}(h^2)$ . According to **Corollary 5.5**, the output variance is then given by

$$\sigma_v^2 \mathbb{E}_z \phi^2(z) = \mathbb{E}_z \operatorname{ReLU}(z)^2 = 1,$$
where  $z \sim \mathcal{N}(\mu(h^2), \Sigma(h^2, h^2)) = \mathcal{N}(0, 2)$ .

<span id="page-21-1"></span>

## B.1.2 MLP with Multiple Inputs (Program 6)

Now suppose we have an  $L$ -layer MLP with  $B$  inputs  $x^1, \dots, x^B$ . **Program 6** expresses its computation (again, the “for” loops are shorthands for the unrolled series of assignments).

Here we will avoid computing out all values of Σ but only those that affect the infinite-width GP. By Corollary 5.5, the output of Program 6 is distributed as

$$K_{ij} \stackrel{\text{def}}{=} \text{Cov} \left( \frac{v^\top x^{Li}}{\sqrt{n}}, \frac{v^\top x^{Lj}}{\sqrt{n}} \right) = \sigma_v^2 \mathbb{E}_Z \phi(Z^{h^{Li}}) \phi(Z^{h^{Lj}}) \quad (6)$$

where  $\sigma_v^2$  is the coordinatewise variance of  $v$ ,  $Z \sim \mathcal{N}(\mu, \Sigma)$ , and  $Z^{h^{L^i}}$  is the component of  $Z$  corresponding to  $h^{L^i}$  (likewise for  $Z^{h^{L^j}}$ ). Therefore, we need to compute  $\mu$  and  $\Sigma$  for the G-vars  $(g^{L^1}, L^1), \dots, (g^{L^B}, L^B)$ 

<!-- page 23 -->

**Setup** Suppose the inputs  $x^i$  have dimension  $m$ . If we sample the neural network parameters in the usual Glorot fashion,

<span id="page-22-1"></span>
$$\begin{aligned} W_{\alpha\beta}^1 &\sim \mathcal{N}(0, \sigma_w^2/m), & W_{\alpha\beta}^l &\sim \mathcal{N}(0, \sigma_w^2/n), \quad \forall 2 \leq l \leq L, \\ v_\alpha &\sim \mathcal{N}(0, \sigma_v^2), & b_\alpha^l &\sim \mathcal{N}(0, \sigma_b^2), \quad \forall l \in [L], \end{aligned} \quad (7)$$

then we have  $\Sigma^{\text{in}}$  defined by

$$\Sigma^{\text{in}}(W^1 x^i, W^1 x^j) = \sigma_w^2 x^{i\top} x^j/m, \quad \Sigma^{\text{in}}(b^l, b^l) = \sigma_b^2, \quad \Sigma^{\text{in}}(v, v) = \sigma_v^2$$

for all  $i, j \in [B]$  and  $l \in [L]$ , and  $\Sigma^{\text{in}}(g, g') = 0$  for any other pairs of input G-vars  $g, g'$ . On the other hand,  $\mu^{\text{in}}(g) = 0$  for all input G-vars  $g$ .

**Computing  $\mu$**  From Eq. (2), it is clear that  $\mu^{\text{in}} = 0$  implies  $\mu = 0$ .

**Computing  $\Sigma$**  Again, our goal is to compute  $\Sigma$  restricted to the G-vars  $\{h^{L1}, \dots, h^{LB}\}$ .

<span id="page-22-0"></span>**Lemma B.5.** For any  $l = 2, \dots, L$  and any  $i, j \in [B]$ ,

$$\Sigma(h^{li}, h^{lj}) = \sigma_w^2 \mathbb{E}_{z_1, z_2} \phi(z_1) \phi(z_2) + \sigma_b^2 \quad (8)$$

where  $(z_1, z_2) \sim \mathcal{N}(0, \Sigma|_{h^{l-1,i}, h^{l-1,j}})$ , and (unrolling the restriction notation)

$$\Sigma|_{h^{l-1,i}, h^{l-1,j}} = \begin{pmatrix} \Sigma(h^{l-1,i}, h^{l-1,i}) & \Sigma(h^{l-1,i}, h^{l-1,j}) \\ \Sigma(h^{l-1,j}, h^{l-1,i}) & \Sigma(h^{l-1,j}, h^{l-1,j}) \end{pmatrix}.$$

*Proof.* From Program 6,  $h^{li}$  is introduced via **LinComb** by

$$h^{li} := \tilde{h}^{li} + b^l.$$

Thus by the **LinComb** cases of Eq. (2), we have

$$\begin{aligned} \Sigma(h^{li}, h^{lj}) &= \Sigma(\tilde{h}^{li}, h^{lj}) + \Sigma(b^l, h^{lj}) \\ &= \Sigma(\tilde{h}^{li}, \tilde{h}^{lj}) + \Sigma(b^l, \tilde{h}^{lj}) + \Sigma(\tilde{h}^{li}, b^l) + \Sigma(b^l, b^l). \end{aligned}$$

Now, we cannot pattern match  $\Sigma(b^l, \tilde{h}^{lj})$  with any of the cases of Eq. (2) other than the “otherwise” case, which means  $\Sigma(b^l, \tilde{h}^{lj}) = 0$ . Likewise,  $\Sigma(\tilde{h}^{li}, b^l) = 0$ . Therefore,

$$\begin{aligned} \Sigma(h^{li}, h^{lj}) &= \Sigma(\tilde{h}^{li}, \tilde{h}^{lj}) + \Sigma(b^l, b^l) \\ &= \Sigma(\tilde{h}^{li}, \tilde{h}^{lj}) + \sigma_b^2. \end{aligned}$$

Now let’s analyze the  $\Sigma(\tilde{h}^{li}, \tilde{h}^{lj})$  term. The G-var  $\tilde{h}^{li}$  is introduced via **MatMul** by

$$\tilde{h}^{li} := W^l x^{l-1,i}, \quad \text{where} \quad x^{l-1,i} := \phi(h^{l-1,i})$$

and likewise for  $h^{lj}$ . By the **MatMul** case of Eq. (2), we have

$$\Sigma(\tilde{h}^{li}, \tilde{h}^{lj}) = \sigma_w^2 \mathbb{E}_Z \phi(Z^{h^{l-1,i}}) \phi(Z^{h^{l-1,j}})$$

where  $Z \sim \mathcal{N}(\mu, \Sigma)$ . Since the integrand only depends two components of  $Z$ , we can simplify the expression as

$$\mathbb{E}_Z \phi(Z^{h^{l-1,i}}) \phi(Z^{h^{l-1,j}}) = \mathbb{E}_{z_1, z_2} \phi(z_1) \phi(z_2), \quad \text{where} \quad (z_1, z_2) \sim \mathcal{N}(0, \Sigma|_{h^{l-1,i}, h^{l-1,j}}).$$

Putting it all together, we recover the expression in the claim, as desired.  $\square$ 

<!-- page 24 -->

**Computing the GP Kernel  $K$**  Eq. (8) along with Eq. (6) gives all we need to compute  $K$  by recursion. If  $\phi$  has a nice V-transform  $V_\phi$ , then we can vectorize this equation and obtain the following algorithm (which, again, is by now well-known [46, 50, 37])

## Computing MLP kernel on B inputs

Consider an  $L$ -layer MLP with nonlinearity  $\phi$  at each layer. Suppose we have  $B$  network inputs  $x^1, \dots, x^B \in \mathbb{R}^m$ , as in [Program 6](#), and we sample the MLP parameters as in [Eq. \(7\)](#). Then the MLP converges in distribution to a GP on those  $B$  inputs, with kernel  $K$  computed as follows

1. 1. Initialize  $K \in \mathbb{R}^{B \times B}$  by  $K_{ij} \leftarrow \sigma_w^2 x^{i\top} x^j / m$
2. 2. For  $l = 1, \dots, L-1$ , do  $K \leftarrow \sigma_w^2 V_{\phi}(K) + \sigma_b^2$
3. 3. Return  $K \leftarrow \sigma_v^2 V_{\phi}(K)$

<span id="page-23-0"></span>

## B.2 Simple RNN (Program 2)

By Corollary 5.5, we know that the output of Program 2,

$$\left( \frac{v^\top s^{11}}{\sqrt{n}}, \dots, \frac{v^\top s^{t1}}{\sqrt{n}}, \frac{v^\top s^{12}}{\sqrt{n}}, \dots, \frac{v^\top s^{r2}}{\sqrt{n}} \right)$$

is, in the large  $n$  limit, distributed as a Gaussian with mean 0 and the covariance  $K$  where, for any  $a, b \in \{1, 2\}$  (denoting sequence number),

$$K_{ia,jb} \stackrel{\text{def}}{=} \lim_{n \rightarrow \infty} \text{Cov} \left( \frac{v^\top s^{ia}}{\sqrt{n}}, \frac{v^\top s^{jb}}{\sqrt{n}} \right) = \sigma_v^2 \mathbb{E}_Z \phi(Z^{h^{ia}}) \phi(Z^{h^{jb}})$$

where  $Z \sim \mathcal{N}(\mu, \Sigma)$ , and  $Z^{h^{ia}}$  is the component of  $Z$  corresponding to  $h^{ia}$  and likewise for  $Z^{h^{jb}}$ . Therefore, we need to compute  $\mu$  and  $\Sigma$  for the G-vars  $\{h^{11}, \dots, h^{s1}, h^{12}, \dots, h^{t2}\}$  in **Program 2**.

<span id="page-23-3"></span>**Setup** Suppose the input tokens  $x^{ia}$  to the RNN have dimension  $m$ . We will obtain the  $\mu$  and  $\Sigma$  for Program 2 with

$$U_{\alpha\beta} \sim \mathcal{N}(0, \sigma_U^2/m), W_{\alpha\beta} \sim \mathcal{N}(0, \sigma_W^2/n), b_\alpha \sim \mathcal{N}(0, \sigma_b^2), v_\alpha \sim \mathcal{N}(0, \sigma_v^2). \quad (9)$$
The randomization of  $U$  induces the following covariance structure in the input token embeddings

$$\Sigma^{\text{in}}(Ux, Uy) = \sigma_U^2 x^\top y/m \quad (10)$$
for any  $x, y \in \{x^{i1}\}_{i=1}^t \cup \{x^{j2}\}_{j=1}^r$ . For any other pair  $g, g'$  of input G-vars, the sampling implies  $\Sigma^{\text{in}}(g, g') = 0$ . Additionally,  $\mu^{\text{in}}(g) = 0$  for all input G-var  $g$ .

**Computing  $\mu$**  In fact, one can quickly see that  $\mu(g) = 0$  for all G-vars  $g$ , not just the input G-vars.

**Computing  $\Sigma$**  By Eq. (2), all  $\{h^{i1}, \tilde{h}^{i1}\}_{i=1}^t \cup \{h^{j2}, \tilde{h}^{j2}\}_{j=1}^r$  are possibly correlated with each other.

They satisfy the following recurrence

<span id="page-23-4"></span><span id="page-23-2"></span><span id="page-23-1"></span>

| Lemma B.6. For any \$a , b \in \{ 1 , 2 \}\$ , we have |  |                                                                                                                                                                                                                                                                                                                             |                                                                                                  |                                |
|--------------------------------------------------------|--|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|--------------------------------|
|                                                        |  | \$\Sigma ( h ^ { i a } , h ^ { j b } ) = \Sigma ( \tilde { h } ^ { i a } , \tilde { h } ^ { j b } ) + \Sigma ^ { \mathrm { i n } } ( U x ^ { i a } , U x ^ { j b } ) + \sigma _ b ^ 2 ,\$ \$\Sigma ( \tilde { h } ^ { i a } , \tilde { h } ^ { j b } ) = \sigma _ W ^ { 2 } \mathbb { E } \phi ( z _ 1 ) \phi ( z _ 2 ) ,\$ |                                                                                                  | ∀1 (11) i, j j ≥ ≥ ∀i, 2, (12) |
| where                                                  |  |                                                                                                                                                                                                                                                                                                                             | \$( z _ 1 , z _ 2 ) \sim \mathcal { N } ( 0 , \Sigma   _ { h ^ i - 1 , a , h ^ j - 1 , b } ) ,\$ |                                |

*and the base case  $\Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) = 0$  if  $i \leq 1$  or  $j \leq 1$ . Here,  $\Sigma|_{set}$  means the submatrix of  $\Sigma$  with rows and columns in set.*

Note that the notation b appears both as a sequence index and as the bias of the RNN. Since the former will only appear as a superscript and the latter will not, there should be no confusion.

<!-- page 25 -->

*Proof.* Note that for each  $i \geq 2$ ,  $h^{ia}$  is introduced via **LinComb** by  $h^{ia} := \tilde{h}^{ia} + Ux^{ia} + b$ , where  $\tilde{h}^{ia}$ ,  $Ux^{ia}$ , and  $b$  are G-vars. Then by the **LinComb** case of Eq. (2),

$$\begin{aligned} \Sigma(h^{ia}, h^{jb}) &= \Sigma(\tilde{h}^{ia}, h^{jb}) + \Sigma(Ux^{ia}, h^{jb}) + \Sigma(b, h^{jb}) \\ &= \Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) + \Sigma(Ux^{ia}, \tilde{h}^{jb}) + \Sigma(b, \tilde{h}^{jb}) \\ &\quad + \Sigma(\tilde{h}^{ia}, Ux^{jb}) + \Sigma(Ux^{ia}, Ux^{jb}) + \Sigma(b, Ux^{jb}) \\ &\quad + \Sigma(\tilde{h}^{ia}, b) + \Sigma(Ux^{ia}, b) + \Sigma(b, b). \end{aligned}$$

By the “otherwise” case of Eq. (2),

$$\Sigma(Ux^{ia}, \tilde{h}^{jb}) = \Sigma(b, \tilde{h}^{jb}) = \Sigma(\tilde{h}^{ia}, Ux^{jb}) = \Sigma(\tilde{h}^{ia}, b) = 0,$$

and by the “input G-var” case of Eq. (2),

$$\Sigma(b, Ux^{jb}) = \Sigma(\tilde{h}^{ia}, b) = \Sigma^{\text{in}}(b, Ux^{jb}) = \Sigma^{\text{in}}(\tilde{h}^{ia}, b) = 0.$$

We thus have

$$\begin{aligned} \Sigma(h^{ia}, h^{jb}) &= \Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) + \Sigma(Ux^{ia}, Ux^{jb}) + \Sigma(b, b) \\ &= \Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) + \Sigma(Ux^{ia}, Ux^{jb}) + \sigma_b^2 \end{aligned}$$

which is Eq. (11).

Next, note that  $\tilde{h}^{ia}$  is introduced via **MatMul** by  $\tilde{h}^{ia} := Ws^{ia}$ , and  $s^{ia}$  is an H-var introduced by  $s^{ia} := \phi(h^{ia})$ . Thus, by the **MatMul** rule of Eq. (2),

$$\Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) = \sigma_W^2 \mathbb{E}_Z \phi(Z^{h^{ia}}) \phi(Z^{h^{jb}})$$

where  $Z \sim \mathcal{N}(\mu, \Sigma)$  and  $Z^{h^{ia}}$  (resp.  $Z^{h^{jb}}$ ) is its component corresponding to  $h^{ia}$  (resp.  $h^{jb}$ ). Since the integrand only depends on the two components  $Z^{h^{ia}}$  and  $Z^{h^{jb}}$ , we can rewrite

$$\Sigma(\tilde{h}^{ia}, \tilde{h}^{jb}) = \sigma_W^2 \mathbb{E}_{z_1, z_2} \phi(z_1) \phi(z_2)$$

where  $(z_1, z_2) \sim \mathcal{N}(0, \Sigma|_{h^{i-1}, h^{j-1}, b})$ . This is Eq. (12).  $\square$ 

Let us formulate the results above in a way more suggestive of the algorithm required to compute the kernel. For any  $2 \leq p \leq t$ ,  $2 \leq q \leq r$ , define  $\tilde{H}^{pq} \stackrel{\text{def}}{=} \{\tilde{h}^{i1}\}_{i=2}^p \cup \{\tilde{h}^{j2}\}_{j=2}^q$  and  $X^{pq} \stackrel{\text{def}}{=} \{Ux^{i1}\}_{i=1}^p \cup \{Ux^{j2}\}_{j=1}^q$ . Denote by  $\Sigma|_{\tilde{H}^{pq}}$  the restriction of  $\Sigma$  to  $\tilde{H}^{pq}$ , and likewise  $\Sigma^{\text{in}}|_{X^{pq}}$  the restriction of  $\Sigma^{\text{in}}$  to  $X^{pq}$ . We can visualize

$$\Sigma|_{\tilde{H}^{pq}} = \begin{pmatrix} A^{pp} & B^{pq} \\ B^{pq\top} & C^{qq} \end{pmatrix} \in \mathbb{R}^{(p+q-2) \times (p+q-2)} \quad \Sigma^{\text{in}}|_{X^{pq}} = \begin{pmatrix} P^{pp} & Q^{pq} \\ Q^{pq\top} & R^{qq} \end{pmatrix} \in \mathbb{R}^{(p+q) \times (p+q)} \quad (13)$$

where

$$\begin{aligned} A^{pp} &\stackrel{\text{def}}{=} \{\Sigma(\tilde{h}^{i1}, \tilde{h}^{j1})\}_{i,j=2}^{p,p} \quad C^{qq} \stackrel{\text{def}}{=} \{\Sigma(\tilde{h}^{i2}, \tilde{h}^{j2})\}_{i,j=2}^{q,q} \quad B^{pq} \stackrel{\text{def}}{=} \{\Sigma(\tilde{h}^{i1}, \tilde{h}^{j2})\}_{i,j=2}^{p,q} \\ P^{pp} &\stackrel{\text{def}}{=} \{\Sigma^{\text{in}}(Ux^{i1}, Ux^{j1})\}_{i,j=1}^{p,p} \quad R^{qq} \stackrel{\text{def}}{=} \{\Sigma^{\text{in}}(Ux^{i2}, Ux^{j2})\}_{i,j=1}^{q,q} \quad Q^{pq} \stackrel{\text{def}}{=} \{\Sigma^{\text{in}}(Ux^{i1}, Ux^{j2})\}_{i,j=1}^{p,q}. \end{aligned}$$

Let  $\Sigma|_{\tilde{H}^{pq}}^0$  also denote  $\Sigma|_{\tilde{H}^{pq}}$  padded with an additional column and an additional row of 0s on the left and top of each block  $A^{pp}, B^{pq}, B^{pq\top}, C^{qq}$ :

$$\Sigma|_{\tilde{H}^{pq}}^0 = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & A^{pp} & 0 & B^{pq} \\ 0 & 0 & 0 & 0 \\ 0 & B^{pq\top} & 0 & C^{qq} \end{pmatrix} \in \mathbb{R}^{(p+q) \times (p+q)}. \quad (14)$$

Then Eqs. (11) and (12) can be combined and vectorized as

$$\Sigma|_{\tilde{H}^{p+1,q+1}} = V_{\phi}(\Sigma|_{\tilde{H}^{pq}}^0 + \Sigma^{\text{in}}|_{X^{pq}} + \sigma_b^2). \quad (15)$$

Eq. (15) quickly yields to a iterative, vectorized algorithm for computing  $\Sigma|_{\tilde{H}^{tr}}$  (recall  $t$  and  $r$  are the lengths of the two input sequences), assuming that  $V_{\phi}$  can be efficiently computed (such as those under **Definition B.1**). Then, with  $H^{pq} \stackrel{\text{def}}{=} \{h^{i1}\}_{i=1}^p \cup \{h^{j2}\}_{j=1}^q$ , we have

<span id="page-24-1"></span><span id="page-24-0"></span>
$$\Sigma|_{H^{tr}} = \Sigma|_{\tilde{H}^{tr}}^0 + \Sigma^{\text{in}}|_{X^{tr}} + \sigma_b^2.$$

<!-- page 26 -->

$$K = \sigma_v^2 V_{\phi} (\Sigma|_{H^{tr}}).$$

## Computing RNN kernel

Consider a simple RNN with nonlinearity  $\phi$ , as in [Program 2](#). Suppose we have 2 input sequences  $x^{11}, \dots, x^{t1}$  and  $x^{12}, \dots, x^{r2} \in \mathbb{R}^m$ . Assume we sample the RNN parameters as in [Eq. \(9\)](#). Then the outputs of the RNN converge jointly in distribution to a Gaussian with covariance computed as follows.

1. Initialize Σ in according to Eq. (10).  
2. Starting with p = q = 0, do notations) (b) Set p ← min(p + 1, t), q ← min(q + 1, r). (c) If p and q did not change, break.  
4. The output kernel is given by

- (a)  $\Sigma|_{\tilde{H}^{p+1,q+1}} \leftarrow \sigma_w^2 V \phi \left( \Sigma|_{\tilde{H}^{pq}}^0 + \Sigma^{\text{in}}|_{X^{pq}} + \sigma_b^2 \right)$  (see Eqs. (13) and (14) for notations)
- (b) Set  $p \leftarrow \min(p+1, t), q \leftarrow \min(q+1, r)$ .
- (c) If  $p$  and  $q$  did not change, break.

3. Compute  $\Sigma|_{H^{tr}} \leftarrow \Sigma|_{\tilde{H}^{tr}}^0 + \Sigma^{\text{in}}|_{X^{tr}} + \sigma_b^2$ .

## K ← σ vVφ (Σ|Htr ). 2

See our repository github.com/thegregyang/GP4A for a reference implementation of this kernel.

<span id="page-25-0"></span>

## B.3 Batchnorm (Program 3)

As shown in Appendix A, batchnorm (followed by a coordinatewise nonlinearity) can be just thought of a multivariate nonlinearity, and the computation of Σ can largely follow the same pattern as for any other feedforward neural net (see Program 3). However, doing so efficiently is not so obvious, especially when the batch size is large. In this section, we describe how to overcome this apparent difficulty.

## B.3.1 Batchnorm with Single Batch

Let us compute the GP kernel for Program 3, assuming there is only one batch.

**Setup** The network in [Program 3](#) has parameters  $W^1 \in \mathbb{R}^{n \times m}$ , where  $m$  is the input dimension, and  $W^l \in \mathbb{R}^{n \times n}$  for  $2 \leq l \leq L$ . Since batchnorm is scale-invariant, we will just assume that

$$W_{\alpha\beta}^1 \sim \mathcal{N}(0, 1/m), \quad W_{\alpha\beta}^l \sim \mathcal{N}(0, 1/n), \quad \forall l \geq 2,$$
and  $v_\alpha \sim \mathcal{N}(0, \sigma_v^2)$ . This means that the initial NETSOR sampling data have values

$$\begin{aligned} \Sigma^{\text{in}}(v, v) &= \sigma_v^2 \\ \Sigma^{\text{in}}(W^1 x^{ia}, W^1 x^{i'a'}) &= x^{ia\top} x^{i'a'} / m, \end{aligned}$$
and  $\mu^{\text{in}} = 0$  identically.

**Computing  $\mu$**  As before, from Eq. (2), it is easy to see that  $\mu^{\text{in}} = 0$  implies  $\mu = 0$ .

## Computing Σ Applying Eq. (2) in the fashion of Lemma B.5, we get

<span id="page-25-1"></span>**Lemma B.7.** For any  $a \in [k]$  and  $2 \leq l \leq L$ , let  $H^{la}$  denote the set  $\{h^{lia}\}_{i \in [B_a]}$ . Also write  $H^{1a} \stackrel{\text{def}}{=} \{W^1 x^{ia}\}_{i \in [B_a]}$ . Recall that  $\Sigma|_{\text{set}}$  denotes the square submatrix of  $\Sigma$  with rows and columns in set. Then for any  $a \in [k]$  and  $l = 1, \dots, L-1$ ,

$$\Sigma|_{H^{l+1,a}} = \mathbb{E}_{\zeta \sim \mathcal{N}(0, \Sigma) \mid \eta_l^a} \tilde{\phi}(\zeta) \tilde{\phi}(\zeta)^\top = V_{\tilde{\phi}}(\Sigma|_{H^{l,a}}) \in \mathbb{R}^{B_a \times B_a}, \quad (16)$$

<!-- page 27 -->

*A priori*, evaluating this expectation requires a  $B_a$ -dimensional Gaussian integral, which becomes intractible when  $B$  is large. However, if  $\phi = \text{ReLU}$ , then surprisingly one can reduce the  $B$ -dimensional integral this Gaussian expectation seems to require to a 1-dimensional integral: By [65] we can express Eq. (16) as

<span id="page-26-1"></span>
$$\Sigma|_{H^{l+1,a}} = B_a \int_0^\infty \frac{V_{\text{ReLU}}(\Sigma^G (I + 2s\Sigma^G)^{-1})}{\sqrt{\det(I + 2s\Sigma^G)}} ds \quad (17)$$

where  $V_{\text{ReLU}}$  is as in Fact B.2, and

$$\begin{aligned} \Sigma^G &\stackrel{\text{def}}{=} G \Sigma|_{H^{l,a}} G \\ G &\stackrel{\text{def}}{=} I_B - \frac{1}{B} \mathbf{1} \mathbf{1}^\top. \end{aligned}$$

### B.3.2 Batchnorm with Multiple Batches

Now let's consider the covariance of preactivations between different batches. We maintain the same setup as above, and as usual  $\mu = 0$  identically.

<span id="page-26-0"></span>**Computing  $\Sigma$**  By another straightforward application of Eq. (2), we get

**Lemma B.8.** *With the same notation as in Lemma B.7, for two different batches  $a \neq b$ ,*

$$\Sigma(H^{l+1,a}, H^{l+1,b}) = \mathbb{E} \tilde{\phi}(\zeta_1) \tilde{\phi}(\zeta_2)^\top$$

*where the expectation is taken over*

$$\begin{pmatrix} \zeta_1 \\ \zeta_2 \end{pmatrix} \sim \mathcal{N} \left( 0, \begin{pmatrix} \Sigma(H^{l,a}, H^{l,a}) & \Sigma(H^{l,a}, H^{l,b}) \\ \Sigma(H^{l,b}, H^{l,a}) & \Sigma(H^{l,b}, H^{l,b}) \end{pmatrix} \right).$$

<span id="page-26-2"></span>Again, this expectaion seems to require an integral in  $(B_a + B_b)$  dimensions. However, via some integral tricks, this expectation can be transformed to the following 2D integral:

$$\Sigma(H^{l+1,a}, H^{l+1,b}) = \sqrt{B_a B_b} \pi^{-1} \int_0^\infty ds \int_0^\infty dt (st)^{-1/2} \det(I_{B_a + B_b} + 2\Omega)^{-1/2} V_{\text{ReLU}}(\Pi)_{12} \quad (18)$$

where

$$\begin{aligned} \Omega &= D^{1/2} \begin{pmatrix} G_a \Sigma(Y, Y) G_a & G_a \Sigma(Y, Y') G_b \\ G_b \Sigma(Y', Y) G_a & G_b \Sigma(Y', Y') G_b \end{pmatrix} D^{1/2} \\ \Pi &= D^{-1/2} \Omega (I + 2\Omega)^{-1} D^{-1/2} \\ D &= s I_{B_a} \oplus t I_{B_b} = \begin{pmatrix} s I_{B_a} & 0 \\ 0 & t I_{B_b} \end{pmatrix} \\ G_a &= I_{B_a} - B_a^{-1} \mathbf{1} \mathbf{1}^\top \\ G_b &= I_{B_b} - B_b^{-1} \mathbf{1} \mathbf{1}^\top \end{aligned}$$

and  $V_{\text{ReLU}}(\Pi)_{12}$  is the block of  $V_{\text{ReLU}}(\Pi)$  on the first row, second column, of size  $B_a \times B_b$ .

**Computing the GP Kernel  $K$**  The computation is similar to Lemmas B.7 and B.8, so let us directly summarize the entire algorithm below.

<!-- page 28 -->

## Computing Batchnorm+ReLU kernel

We compute the kernel of a  $L$ -layer fully-connected network where each layer has a batchnorm followed by ReLU, as shown in [Program 3](#). Let the input dimension be  $m$  and the common width of hidden layers be  $n$ . Sample the first layer weights  $W^1$  as  $W_{\alpha\beta}^1 \sim \mathcal{N}(0, \sigma_W^2/m)$  and each higher layer's weight matrix  $W^l$  as  $W_{\alpha\beta}^l \sim \mathcal{N}(0, \sigma_W^2/n)$  with  $\sigma_W = 1$  (since batchnorm is scale-invariant), and the readout layer as  $v_\alpha \sim \mathcal{N}(0, \sigma_v^2)$ . We omit biases since batchnorm is shift invariant. Suppose we have  $k$  batches of inputs  $\{x^{ib} : i \in [B_b], b \in [k]\}$ , with batch  $b$  containing  $B_b$  inputs. Then the outputs of the network converge jointly in distribution to a Gaussian  $\mathcal{N}(0, K)$  with  $K$  computed as follows.

1. 1. Initialize  $\{K_{ab}^0 \in \mathbb{R}^{B_a \times B_b}\}_{a,b=1}^k$  by  $(K_{ab}^0)_{ij} \leftarrow x^{ia\top} x^{jb} / m$ .
2. 2. For  $l = 1, \dots, L$ , do
   1. (a) For  $a = 1, \dots, k$ , do
      1. i.  $K_{aa}^l \leftarrow V_{\tilde{\phi}}(K_{aa}^{l-1})$  by evaluating a 1D integral according to Eq. (17).
   2. (b) For  $a, b \in [k]$ ,  $a \neq b$ , do
      1. i. Compute  $K_{ab}^l$  by using  $K_{ab}^{l-1}$ ,  $K_{aa}^{l-1}$ ,  $K_{bb}^{l-1}$  and evaluating a 2D integral according to Eq. (18).
3. 3. Return

$$K \leftarrow \sigma_v^2 \begin{pmatrix} K_{11}^L & \cdots & K_{1k}^L \\ \vdots & \ddots & \vdots \\ K^L & & K^L \end{pmatrix} \in \mathbb{R}^{\sum_a B_a \times \sum_a B_a}$$
Vectorized Implementation In our repo github.com/thegregyang/GP4A, we show how to implement single- and multi-batch BN using the quadpy [48] package for vectorized quadrature integration, and by using eigendecomposition to simplify the computation of the integrand in the integrals above.

## B.4 Convolution and Pooling (Program 4)

Convolution and pooling, in the context of neural network-Gaussian process correspondence, have already been treated in [43, 18]. In this section we revisit the same derivations from the perspective of tensor programs.

## B.4.1 CNN with Single Input

Let us compute the GP kernel for Program 4, for the following setup:

**Setup** The CNN in **Program 4** has parameters  $\{W_j^1\}_{j \in ker^1}, \{W_j^2\}_{j \in ker^2}$ . It has widths  $n^1$  and  $n^2$  but for simplicity, let's assume  $n^1 = n^2 = n$ . Each input image is given as  $\{x_i \in \mathbb{R}^m\}_{i \in pos^0}$  where  $pos^0$  denotes “pixel locations” and  $m$  denotes number of channels (for example,  $pos^0 = [32] \times [32]$  and  $m = 3$  for the CIFAR10 dataset). Suppose we sample the parameters as

$$(W_j^1)_{\alpha\beta} \sim \mathcal{N}(0, \sigma_w^2/m), \ \forall j \in \ker^1, \quad (W_j^2)_{\alpha\beta} \sim \mathcal{N}(0, \sigma_w^2/n^1), \ \forall j \in \ker^2, \quad v_\alpha \sim \mathcal{N}(0, \sigma_v^2/n).$$

This induces Σ in as follows:

$$\begin{aligned} \Sigma^{\text{in}}(v, v) &= \sigma_v^2 \\ \Sigma^{\text{in}}(W_j^1 x_{i+j}, W_{j'}^1 x_{i'+j'}) &= \sigma_w^2 x_{i+j}^\top x_{i'+j'} / m \end{aligned}$$

for any  $i, i' \in pos^1, j, j' \in ker^1$  such that  $i + j, i' + j' \in pos^0$ ; and  $\Sigma^{\text{in}}(g, g') = 0$  for any other pairs of input G-vars. In addition,  $\mu^{\text{in}} = 0$  identically.

<!-- page 29 -->

## Computing Σ By straightforward applications of Eq. (2), we obtain the following

**Lemma B.9.** *For any  $i, i' \in pos^1$ ,*

$$\Sigma(h_i^1, h_{i'}^1) = \sum_{j,j' \in ker^1} \Sigma^{\text{in}}(W_j^1 x_{i+j}, W_{j'}^1 x_{i'+j'}).$$

In addition, for any  $j, j' \in \ker^2$  such that  $i + j, i' + j' \in \text{pos}^1$ ,

$$\Sigma(h_{i;j}^2, h_{i';j'}^2) = \sigma_w^2 \mathbb{E}_{z_1, z_2} \phi(z_1) \phi(z_2) \mathbb{I}(j = j'),$$
where  $(z_1, z_2) \sim \mathcal{N}(0, \Sigma|_{h_i^1, h_i^1})$ . Finally, for any  $i, i' \in \text{pos}^2$ ,

$$\Sigma(h_i^2, h_{i'}^2) = \sum_{j,j' \in ker^2} \Sigma(h_{i;j}^2, h_{i';j'}^2)$$

where the sum is over all  $j, j' \in \ker^2$  such that  $i + j, i' + j' \in \text{pos}^1$ .

Computing the GP kernel K By Corollary 5.5, the output of the CNN converges in distribution to N (0, K) where K is a scalar given by

$$K \stackrel{\text{def}}{=} \lim_{n \rightarrow \infty} \text{Var} \left( \frac{v^\top \bar{x}^2}{n} \right) = \sigma_v^2 \mathbb{E} \left( \frac{1}{|pos^2|} \sum_i \phi(Z^{h_i^2}) \right)^2 = \sigma_v^2 \mathbb{E}_{i, i' \in pos^2} \mathbb{E} \phi(Z^{h_i^2}) \phi(Z^{h_{i'}^2})$$
where  $Z \sim \mathcal{N}(\mu, \Sigma)$  and where in the last expression,  $i, i'$  are sampled independently and uniformly from  $pos^2$ . If we let  $H^2 \stackrel{\text{def}}{=} \{h_i^2\}_{i \in pos^2}$ , then  $K$  can be computed as

$$K = \sigma_v^2 \mathbb{E}_{i,i' \in \text{pos}^2} \Lambda_{ii'} \quad \text{where} \quad \Lambda \stackrel{\text{def}}{=} V_\phi(\Sigma|_{H^2}).$$

## B.4.2 CNN with Multiple Inputs

Now consider the general case when we have multiple inputs  $x^1, \dots, x^B$  and have  $L$  layers (but, for simplicity, still no bias), as in [Program 7](#). The derivation is very similar to the single input case, but we will err on the side of completeness.

**Setup** The CNN in [Program 7](#) has parameters  $\{W^l\}_{l \in [L], j \in \ker^l}$ . It has widths  $n^1, \dots, n^L$ , but as before, we shall assume they are all equal to  $n$  for simplicity. Each input image  $x^a$  is given as  $\{x_i^a \in \mathbb{R}^m\}_{i \in pos^0}$  where  $pos^0$  denotes “pixel locations” and  $m$  denotes number of channels. Suppose we sample the parameters as

$$(W_j^1)_{\alpha\beta} \sim \mathcal{N}(0, \sigma_w^2/m), \ \forall j \in \ker^1, \quad (W_j^l)_{\alpha\beta} \sim \mathcal{N}(0, \sigma_w^2/n^{l-1}), \ \forall j \in \ker^l,$$

for all  $l = 2, \dots, L$ , and  $v_\alpha \sim \mathcal{N}(0, \sigma_v^2/n)$ . This induces  $\Sigma^{\text{in}}$  as follows:

$$\Sigma^{\text{in}}(v, v) = \sigma_v^2$$

Σ in(W1 j x i+j a , W1 j 0x i a 0+j 0 0 ) = σ 2 wx i+j a >x i a 0+j 0 0/m

for any  $a, a' \in [B]$  and any  $i, i' \in pos^1, j, j' \in ker^1$  such that  $i+j, i'+j' \in pos^0$ ; and  $\Sigma^{\text{in}}(g, g') = 0$  for any other pairs of input G-vars. In addition,  $\mu^{\text{in}} = 0$  identically.

**Computing  $\mu$**  As before, from Eq. (2), it is easy to see that  $\mu^{\text{in}} = 0$  implies  $\mu = 0$ .

<span id="page-28-0"></span>**Computing  $\Sigma$**  By straightforward applications of **Eq. (2)**, we obtain the following **Lemma B.10**. For any  $a, a' \in [B]$  and any  $i, i' \in \text{pos}^1$ ,

$$\Sigma(h_i^{1a}, h_{i'}^{1a'}) = \sum_{i j' \in \text{ker}^1} \Sigma^{\text{in}}(W_j^1 x_{i+j}^a, W_{j'}^1 x_{i'+j'}^a). \quad (19)$$
In addition, for any  $2 \leq l \leq L$  and any  $j, j' \in \ker 2$  such that  $i + j, i' + j' \in \text{pos}^1$ ,

$$\Sigma(h_{i;j}^{la}, h_{i';j'}^{la'}) = \sigma_w^2 \mathbb{E}_{z_1, z_2} \phi(z_1) \phi(z_2) \mathbb{I}(j = j'), \quad (20)$$

<!-- page 30 -->

<span id="page-29-0"></span>

## NETSOR program 7 L-layer Convolutional Network with Global Average Pooling

**Input:**  $\{W_j^1 x_{i+j}^a : \mathbf{G}(n^1)\} \quad a \in [B],$   
 $j \in \ker^1, i \in \text{pos}^1$   
 $\text{s.t.} \quad i + j \in \text{pos}^0$ 

**Input:**  $\{W_j^l : A(n^l, n^{l-1})\}_{2 \leq l \leq L, j \in \ker^l}$   
*// Readout weights*

```
Input:  $v : \mathbf{G}(n^L)$ 
for  $a \in [B]$  do
  // Layer 1 convolution
for  $i \in \text{pos}^1$  do
  // Directly use input embeddings // LinComb // Sum is over all  $j \in \ker^1$  such that // there is  $i' \in \text{pos}^0$  with  $i' = j + i$ 
   $h_i^{1a} := \sum_j W_j^1 x_{i+j}^a : \mathbf{G}(n^1)$ 
end for
// Higher layer convolutions
for  $l = 2, \dots, L$  do for  $i \in \text{pos}^{l-1}$  do
     $x_i^{l-1,a} := \phi(h_i^{l-1,a}) : \mathbf{H}(n^{l-1})$ 
  end for for  $j \in \ker^l, i \in \text{pos}^l \text{ s.t. } i + j \in \text{pos}^{l-1}$  do
    // MatMul
     $h_{i;j}^{la} := W_j^l x_{i+j}^{l-1,a} : \mathbf{G}(n^l)$ 
  end for for  $i \in \text{pos}^l$  do
    // Sum is over all  $j \in \ker^l$  such that // there is  $i' \in \text{pos}^{l-1}$  with  $i' = j + i$ 
     $h_i^{la} := \sum_j h_{i;j}^{la} : \mathbf{G}(n^l)$ 
  end for end for
// Nonlinearity & Global Average Pooling
 $\bar{x}^{La} := \frac{1}{|\text{pos}^L|} \sum_{i \in \ker^L} \phi(h_i^{La}) : \mathbf{H}(n^L)$ 
end for
```

**Output:**  $v^\top \bar{x}^{L1} / \sqrt{n^L}, \dots, v^\top \bar{x}^{LB} / \sqrt{n^L}$ 

where  $(z_1, z_2) \sim \mathcal{N} \left( 0, \Sigma \mid_{h_i^{l-1,a}, h_{i'}^{l-1,a'}} \right)$ . Finally, for any  $i, i' \in \text{pos}^l$ ,

$$\Sigma(h_i^{la}, h_{i'}^{la'}) = \sum_j \Sigma(h_{i;j}^{la}, h_{i';j'}^{la'}) \quad (21)$$

where the sum is over all  $j, j' \in \ker l$  such that  $i + j, i' + j' \in \text{pos}^{l-1}$ .

These equations are all we need to compute the GP kernel K.

<span id="page-29-1"></span>**Computing the GP kernel  $K$**  By Corollary 5.5, the output of the CNN converges in distribution to  $\mathcal{N}(0, K)$  where  $K \in \mathbb{R}^{B \times B}$  is given by

$$K_{aa'} \stackrel{\text{def}}{=} \lim_{n \rightarrow \infty} \text{Cov} \left( \frac{v^\top \bar{x}^{La}}{\sqrt{n}}, \frac{v^\top \bar{x}^{La'}}{\sqrt{n}} \right) = \sigma_v^2 \mathbb{E} \left( \frac{1}{|pos^L|} \sum_i \phi(Z^{h_i^{La}}) \right) \left( \frac{1}{|pos^L|} \sum_i \phi(Z^{h_i^{La'}}) \right)$$

$$= \sigma_v^2 \mathbb{E}_{i,i' \in \text{pos}^L} \mathbb{E}_Z \phi(Z^{h_i^{L^a}}) \phi(Z^{h_{i'^{L^a}}'})$$

(22)

where  $Z \sim \mathcal{N}(\mu, \Sigma)$  and where in the last expression,  $i, i'$  are sampled independently and uniformly from  $pos^L$ . Since  $\Sigma(h_i^{La}, h_{i'}^{La'})$  can be obtained recursively via [Lemma B.10](#), one can compute  $K$  easily via recursion. But we can do better by vectorizing the whole computation.

<!-- page 31 -->

<span id="page-30-1"></span>**Vectorized Implementation** Let us define the 4-tensor

$$\Sigma^l = \{ \Sigma_{aa'ii'}^l : a, a' \in [B], i, i' \in pos^l \}$$
by

$$\Sigma_{aa'ii'}^l \stackrel{\text{def}}{=} \Sigma(h_i^{la}, h_{i'}^{la'}).$$
Then Eq. (19) corresponds to

Σ1 aa0ii0 = σ 2 w X x i+j a >x i a 0+j 0 0/m

where the sum is over all  $j, j' \in \ker^1$  such that  $i + j, i' + j' \in pos^0$ . For  $l = 2, \dots, L-1$ , **Eqs. (20) and (21) can be vectorized as**

$$\begin{aligned} \Sigma_{aa'}^l &= \kappa^l * \hat{\Sigma}_{aa'}^l, \quad \text{where} \quad \hat{\Sigma}^l = \sigma_w^2 V_\phi(\Sigma^{l-1}), \\ \text{treating } \Sigma^{l-1} &\text{ as a } (B \cdot pos^{l-1}) \times (B \cdot pos^{l-1}) \text{ matrix, and } \kappa^l * \text{ is the “convolution”} \\ (\kappa^l * \hat{\Sigma}_{aa'}^l)_{ii'} &= \sum_{\substack{j, j' \in \ker^1 \\ i+j \in pos^{l-1} \\ i'+j' \in pos^{l-1}}} (\hat{\Sigma}_{aa'}^l)_{i+j, i'+j'}. \end{aligned} \quad (23)$$
This  $\kappa^l$  convolution can indeed be implemented as a (CUDA) convolutional operation, vectorized over all  $a, a'$ .

Finally, to obtain the infinite-width GP kernel  $K$  of the CN output, we can vectorize Eq. (22) as

$$K_{aa'} = \sigma_v^2 E * \hat{\mathbf{\Sigma}}^L, \quad \text{where} \quad \hat{\mathbf{\Sigma}}^L = V_{\phi}(\mathbf{\Sigma}^{L-1}),$$
and  $E*$  denotes the spacial averaging

$$(E * \hat{\Sigma}^L)_{aa'} \stackrel{\text{def}}{=} \mathbb{E}_{i.i' \in \text{pos}^L} \hat{\Sigma}^L_{aa'ii'}. \quad (24)$$
Again, E∗ can be implemented as a convolution operator vectorized over all a, a0 .

In summary,

Computing CNN Kernel

Suppose we have an  $L$ -layer convolutional neural network with coordinatewise nonlinearity  $\phi$  but no bias, as in [Program 7](#), that takes images with  $m$  channels and of size  $pos^0 \times pos^0$ . Suppose we have a set of inputs  $x^1, \dots, x^B$  where each input  $x^a$  is given as  $x^a = \{x_i^a \in \mathbb{R}^m\}_{i \in pos^0}$ . Then the CNN outputs converge in distribution to a Gaussian  $\mathcal{N}(0, K)$  where  $K \in \mathbb{R}^{B \times B}$  can be calculated as follows.

1. 1. Initialize  $\mathbf{\Sigma}^1 \in \mathbb{R}^{B \times B \times pos^1 \times pos^1}$  by
   $$\mathbf{\Sigma}_{aa'ii'}^1 = \sigma_w^2 \sum_{j,j'} x_{i+j}^a x_{i'+j'}^{a'} / m$$
   where the sum is over all  $j, j' \in ker^1$  such that  $i + j, i' + j' \in pos^0$ .
2. 2. For  $l = 2, \dots, L - 1$ , do
   1. (a)  $\mathbf{\Sigma}^l \leftarrow \sigma_w^2 \kappa^l * V_{\phi}(\mathbf{\Sigma}^{l-1})$  (see [Eq. \(23\)](#) for  $\kappa^l$ 's definition)
3. 3. return  $K \leftarrow \sigma_v^2 E * V_{\phi}(\mathbf{\Sigma}^{L-1})$  (see [Eq. \(24\)](#) for  $E$ 's definition)

<span id="page-30-0"></span>

## B.5 GRU (Program 5)

We demonstrate how to compute the GP kernel for GRU as encoded in NETSOR by Program 5. A key distinguishing feature of this conversion is that we will need to compute high dimensional Gaussian expectations, where the dimension is as large as the number of timesteps unrolled, in contrast to the simple RNN case Program 2. These Gaussian expectations correspond to the expected values of multiplication of the gate values across time.

<!-- page 32 -->

**Setup** We will obtain the  $\mu$  and  $\Sigma$  for [Program 5](#) with

$$\begin{aligned} (U_z)_{\alpha\beta}, (U_r)_{\alpha\beta}, (U_h)_{\alpha\beta} &\sim \mathcal{N}(0, \sigma_U^2/n), & (W_z)_{\alpha\beta}, (W_r)_{\alpha\beta}, (W_h)_{\alpha\beta} &\sim \mathcal{N}(0, \sigma_W^2/n), \\ (b_z)_{\alpha}, (b_r)_{\alpha}, (b_h)_{\alpha} &\sim \mathcal{N}(0, \sigma_b^2), & v_{\alpha} &\sim \mathcal{N}(0, \sigma_v^2), \text{ and } h^0 = 0. \end{aligned} \quad (25)$$

Suppose the input tokens  $x^i$  to the GRU have dimension  $m$ . The randomization of  $U$  induces the following covariance structure in the input token embeddings

<span id="page-31-3"></span>
$$\Sigma^{\text{in}}(Ux, Uy) = \sigma_U^2 x^\top y/m$$

for any  $x, y \in \{x^i\}_{i=1}^T$ . For any other pair  $g, g'$  of input G-vars,  $\Sigma^{\text{in}}(g, g') = 0$ . Additionally,  $\mu^{\text{in}}(g) = 0$  for all input G-vars  $g$ .

**Computing  $\mu$**  In fact, one can quickly see that  $\mu(g) = 0$  for *all* G-vars  $g$ .

<span id="page-31-0"></span>**Computing  $\Sigma$**  Applying [Eq. \(2\)](#) to [Program 5](#) and some simplification in the manner of [Lemma B.6](#)'s proof yields, for any two times  $t, s$ ,

$$\Sigma(\tilde{z}^t, \tilde{z}^s) = \Sigma(h_z^t, h_z^s) + \sigma_U^2 x^{t\top} x^s/m + \sigma_b^2 \quad (26)$$

$$\Sigma(\tilde{r}^t, \tilde{r}^s) = \Sigma(h_r^t, h_r^s) + \sigma_U^2 x^{t\top} x^s/m + \sigma_b^2 \quad (27)$$

$$\Sigma(\tilde{h}^t, \tilde{h}^s) = \Sigma(h_h^t, h_h^s) + \sigma_U^2 x^{t\top} x^s/m + \sigma_b^2 \quad (28)$$

$$\begin{aligned} \Sigma(h_z^t, h_z^s) &= \Sigma(h_r^t, h_r^s) \\ &= \sigma_W^2 \sum_{i=1}^t \sum_{j=1}^s \left\{ \mathbb{E} \phi(Z^{\tilde{h}^i}) \phi(Z^{\tilde{h}^j}) \right. \\ &\quad \times \mathbb{E} \left[ \sigma(Z^{\tilde{z}^i}) \prod_{p=i+1}^t (1 - \sigma(Z^{\tilde{z}^p})) \right] \times \left. \left[ \sigma(Z^{\tilde{z}^j}) \prod_{q=j+1}^s (1 - \sigma(Z^{\tilde{z}^q})) \right] \right\} \quad (29) \\ \Sigma(h_h^t, h_h^s) &= \sigma_W^2 \Sigma(h_z^t, h_z^s) \mathbb{E} \sigma(Z^{\tilde{r}^t}) \sigma(Z^{\tilde{r}^s}) \quad (30) \end{aligned}$$

where expectations are taken over  $Z = \{Z^g\}_g$  is G-var  $\sim \mathcal{N}(\mu, \Sigma)$ , which has one component for each G-var in the program. Then, applying [Corollary 5.5](#), we see that the output of the GRU

<span id="page-31-1"></span>
$$(v^\top h^1/\sqrt{n}, \dots, v^\top h^T/\sqrt{n})$$

converges in distribution to a zero mean Gaussian distribution with covariance matrix  $K = \{K_{ts}\}_{t,s=1}^T$ ,

$$\begin{aligned} K_{ts} &= \sigma_v^2 \sum_{i=1}^t \sum_{j=1}^s \left\{ \mathbb{E} \phi(Z^{\tilde{h}^i}) \phi(Z^{\tilde{h}^j}) \right. \\ &\quad \times \mathbb{E} \left[ \sigma(Z^{\tilde{z}^i}) \prod_{p=i+1}^t (1 - \sigma(Z^{\tilde{z}^p})) \right] \times \left. \left[ \sigma(Z^{\tilde{z}^j}) \prod_{q=j+1}^s (1 - \sigma(Z^{\tilde{z}^q})) \right] \right\}. \quad (31) \end{aligned}$$

[Eqs. \(27\) to \(31\)](#) yield the complete set of equations to compute the output covariance  $K$ , but to do so efficiently rests entirely on evaluating the the possibly  $T$ -dimensional integral behind

$$\mathbb{E} \left[ \sigma(Z^{\tilde{z}^i}) \prod_{p=i+1}^t (1 - \sigma(Z^{\tilde{z}^p})) \right] \times \left[ \sigma(Z^{\tilde{z}^j}) \prod_{q=j+1}^s (1 - \sigma(Z^{\tilde{z}^q})) \right]. \quad (32)$$

<span id="page-31-2"></span>For general  $\sigma$  and  $\phi$ , this is hopeless. However, when  $\phi = \text{erf}$  and  $\sigma = (1 + \text{erf})/2$  — which approximate  $\phi = \tanh$  and  $\sigma = \text{sigmoid}$  — [Eq. \(32\)](#) can in fact be evaluated efficiently by reducing it to a Gaussian orthant probability, which can be evaluated efficiently [19]:

<!-- page 33 -->

<span id="page-32-0"></span>

## NETSOR program 8 GRU, Multiple Input Sequences

```
// Embeddings of B input sequences
// with ath sequence having length  $T_a$ 
Input:  $\{U_z x^{ta} : \mathbf{G}(n)\}_{a \in [B], t \in [T_a]}$ 
Input:  $\{U_r x^{ta} : \mathbf{G}(n)\}_{a \in [B], t \in [T_a]}$ 
Input:  $\{U_h x^{ta} : \mathbf{G}(n)\}_{a \in [B], t \in [T_a]}$ 
// Parameters
Input:  $W_z, W_r, W_h : \mathbf{A}(n, n)$ 
Input:  $b_z, b_r, b_h : \mathbf{G}(n)$ 
// Initial GRU state
Input:  $h^0 : \mathbf{G}(n)$ 
// Readout layer
Input:  $v : \mathbf{G}(n)$ 
for  $a \in [B]$  do for  $t \in [T_a]$  do
     $h_z^{ta} := W_z h^{t-1,a} : \mathbf{G}(n)$ 
     $\tilde{z}^{ta} := h_z^{ta} + U_z x^{ta} + b_z : \mathbf{G}(n)$ 
     $h_r^{ta} := W_r h^{t-1,a} : \mathbf{G}(n)$ 
     $\tilde{r}^{ta} := h_r^{ta} + U_r x^{ta} + b_r : \mathbf{G}(n)$ 
    // Morally,  $\hat{h}^{t-1,a} = \sigma(\tilde{r}^{t-1,a}) \odot h^{t-1,a}$ , but we need to unroll  $h^{t-1,a}$  to apply Nonlin
     $\hat{h}^{t-1,a} := \sigma(\tilde{r}^{t-1,a}) \odot$ 
     $\left( h^0 \odot \odot_{i=1}^{t-1} (1 - \sigma(\tilde{z}^{ia})) + \sum_{j=1}^{t-1} \phi(\tilde{h}^{ja}) \odot \sigma(\tilde{z}^{ja}) \odot \odot_{l=j+1}^{t-1} (1 - \sigma(\tilde{z}^{la})) \right) : \mathbf{H}(n)$ 
     $h_h^{ta} := W_h \hat{h}^{t-1,a} : \mathbf{G}(n)$ 
     $\tilde{h}^{ta} := h_h^{ta} + U_h x^{ta} + b_h : \mathbf{G}(n)$ 
    // Unrolling  $h^t$  to a coordinatewise function of G-vars
     $h^t := h^0 \odot \odot_{i=1}^t (1 - \sigma(\tilde{z}^{ia})) + \sum_{j=1}^t \phi(\tilde{h}^{ja}) \odot \sigma(\tilde{z}^{ja}) \odot \odot_{l=j+1}^t (1 - \sigma(\tilde{z}^{la})) : \mathbf{H}(n)$ 
  end for end for
```

**Output:**  $\{v^\top h^{ta} / \sqrt{n}\}_{a \in [B], t \in [T_a]}$ 

**Lemma B.11.** *Let  $\phi = \operatorname{erf}$  and  $\sigma = (1 + \operatorname{erf})/2$ . Then for any  $\mu \in \mathbb{R}^T$  and any PSD  $\Sigma \in \mathbb{R}^{T \times T}$ ,*

$$\begin{aligned}\mathbb{E}_{x \sim \mathcal{N}(\mu, \Sigma)} \prod_{i=1}^T \phi(x_i) &= \mathbb{E}_{x \sim \mathcal{N}(\mu, \Sigma + \frac{1}{2} I)} \prod_{i=1}^T \operatorname{sgn}(x_i) \\ \mathbb{E}_{x \sim \mathcal{N}(\mu, \Sigma)} \prod_{i=1}^T \sigma(x_i) &= \mathbb{E}_{x \sim \mathcal{N}(\mu, \Sigma + \frac{1}{2} I)} \prod_{i=1}^T \mathbb{I}(x_i \geq 0)\end{aligned}$$

$$= \Pr_{x \sim \mathcal{N}(\mu, \Sigma + \frac{1}{2} I)} [x \geq 0].$$

Remark B.12. Observe that if T = 2, then Lemma B.11 recovers the arccosine kernel of erf via Fact B.3:

<!-- page 34 -->

To apply [Lemma B.11](#), we can express [Eq. \(32\)](#) as

$$\begin{aligned}
& \mathbb{E} \left[ \sigma(Z^{\tilde{z}^i}) \prod_{p=i+1}^t \sigma(-Z^{\tilde{z}^p}) \right] \times \left[ \sigma(Z^{\tilde{z}^j}) \prod_{q=j+1}^s \sigma(-Z^{\tilde{z}^q}) \right] \\
&= \mathbb{E} \left[ \sigma(\hat{Y}^i) \prod_{p=i+1}^s \sigma(\hat{Y}^p) \right] \times \left[ \sigma(\check{Y}^j) \prod_{q=j+1}^s \sigma(\check{Y}^q) \right] \\
&= \mathbb{E} \left[ \prod_{p=i}^t \sigma(\hat{Y}^p) \right] \times \left[ \prod_{q=j}^s \sigma(\check{Y}^q) \right]
\end{aligned}$$

where  $(\hat{Y}^i, \dots, \hat{Y}^t, \check{Y}^j, \dots, \check{Y}^s) \sim \mathcal{N}(\nu, \Omega)$  with  $b$  and  $\Omega$  given as follows

$$\begin{aligned}
\nu(\hat{Y}^i) &= \mu(\tilde{z}^i) & \nu(\check{Y}^j) &= \mu(\tilde{z}^j) \\
\nu(\hat{Y}^p) &= -\mu(\tilde{z}^p), \forall p \geq i+1 & \nu(\check{Y}^q) &= -\mu(\tilde{z}^q), \forall q \geq j+1
\end{aligned}$$

$$\begin{aligned}
\Omega(\hat{Y}^p, \check{Y}^q) &= \begin{cases} \Sigma(\tilde{z}^p, \tilde{z}^q) & \text{if } p \geq i+1, q \geq j+1, \text{ or } p = i, q = j \\ -\Sigma(\tilde{z}^p, \tilde{z}^q) & \text{otherwise.} \end{cases} \\
\Omega(\hat{Y}^p, \hat{Y}^{p'}) &= \begin{cases} \Sigma(\tilde{z}^p, \tilde{z}^{p'}) & \text{if } p, p' \geq i+1, \text{ or } p = p' = i \\ -\Sigma(\tilde{z}^p, \tilde{z}^{p'}) & \text{otherwise.} \end{cases} \\
\Omega(\check{Y}^q, \check{Y}^{q'}) &= \begin{cases} \Sigma(\tilde{z}^q, \tilde{z}^{q'}) & \text{if } q, q' \geq j+1, \text{ or } q = q' = j \\ -\Sigma(\tilde{z}^q, \tilde{z}^{q'}) & \text{otherwise.} \end{cases}
\end{aligned}$$

Using [Lemma B.11](#), one then has

$$\begin{aligned}
& \mathbb{E} \left[ \sigma(Z^{\tilde{z}^i}) \prod_{p=i+1}^t \sigma(-Z^{\tilde{z}^p}) \right] \times \left[ \sigma(Z^{\tilde{z}^j}) \prod_{q=j+1}^s \sigma(-Z^{\tilde{z}^q}) \right] \\
&= \Pr \left[ X \geq 0 : X \sim \mathcal{N} \left( \nu, \frac{1}{2}I + \Omega \right) \right]. \tag{33}
\end{aligned}$$

If we two input sequences, the equations for recursively computing  $\Sigma$  and of  $K$  are similar to the above, and we summarize them below

<!-- page 35 -->

Consider a GRU processing  $B$  sequences in the fashion of [Program 8](#), with  $\phi = \text{erf}$  and  $\sigma = (1 + \text{erf})/2$ . Sample the GRU’s parameters as in [Eq. \(25\)](#). Then for sequence numbers  $a, b \in [B]$  and time steps  $2 \leq t \leq T_a, 2 \leq s \leq T_b$ , we have the following recurrence relations

$$\begin{aligned} \Sigma(\tilde{z}^{ta}, \tilde{z}^{sb}) &= \Sigma(h_z^{ta}, h_z^{sb}) + \sigma_U^2 x^{ta\top} x^{sb} / m + \sigma_b^2 \\ \Sigma(\tilde{r}^{ta}, \tilde{r}^{sb}) &= \Sigma(h_r^{ta}, h_r^{sb}) + \sigma_U^2 x^{ta\top} x^{sb} / m + \sigma_b^2 \\ \Sigma(\tilde{h}^{ta}, \tilde{h}^{sb}) &= \Sigma(h_h^{ta}, h_h^{sb}) + \sigma_U^2 x^{ta\top} x^{sb} / m + \sigma_b^2 \\ \Sigma(h_z^{ta}, h_z^{sb}) &= \Sigma(h_r^{ta}, h_r^{sb}) \\ &= \sigma_W^2 \sum_{i=1}^t \sum_{j=1}^s \zeta_{i:t,j:s}^{ab} \mathbb{E} \phi(Z^{\tilde{h}^{ia}}) \phi(Z^{\tilde{h}^{jb}}) \\ \Sigma(h_h^{ta}, h_h^{sb}) &= \sigma_W^2 \Sigma(h_z^{ta}, h_z^{sb}) \mathbb{E} \sigma(Z^{\tilde{r}^{ta}}) \sigma(Z^{\tilde{r}^{sb}}) \end{aligned}$$

with initial conditions

$$\Sigma(\tilde{z}^{ta}, \tilde{z}^{sb}) = \Sigma(\tilde{r}^{ta}, \tilde{r}^{sb}) = \Sigma(\tilde{h}^{ta}, \tilde{h}^{sb}) = 0 \quad \text{if } t = 1 \text{ or } s = 1,$$

and the output covariance  $K$  of the GRU outputs in the large  $n$  limit can be computed as

$$\begin{aligned} K_{ta,sb} &= \lim_{n \rightarrow \infty} \text{Cov} \left( \frac{v^\top x^{ta}}{\sqrt{n}}, \frac{v^\top x^{sb}}{\sqrt{n}} \right) \\ &= \sigma_v^2 \sum_{i=1}^t \sum_{j=1}^s \zeta_{i:t,j:s}^{ab} \mathbb{E} \phi(Z^{\tilde{h}^{ia}}) \phi(Z^{\tilde{h}^{jb}}) \end{aligned}$$

where  $Z \sim \mathcal{N}(0, \Sigma)$  and

$$\zeta_{i:t,j:s}^{ab} \stackrel{\text{def}}{=} \mathbb{E} \left[ \sigma(Z^{\tilde{z}^{ia}}) \prod_{p=i+1}^t (1 - \sigma(Z^{\tilde{z}^{pa}})) \right] \times \left[ \sigma(Z^{\tilde{z}^{jb}}) \prod_{q=j+1}^s (1 - \sigma(Z^{\tilde{z}^{qb}})) \right],$$

which can be reduced to a computation of orthant probability in the fashion of [Eq. \(33\)](#).

The above equations can be turned into a (relatively) efficient algorithm for computing the GP kernel of a GRU. Our repo [github.com/thegregyang/GP4A](https://github.com/thegregyang/GP4A) shows a reference implementation of it (allowing slightly more general initialization hyperparameters). It leverages the R package `mvtnorm` [19] to evaluate the Gaussian orthant probability involved in [Eq. \(33\)](#).

In the rest of the section, we prove [Lemma B.11](#).

**Review of (Tempered) Distributions** Before we begin the proof of [Lemma B.11](#), we briefly recall the notion of a tempered distribution, which is a “pseudo-function” that is formally defined as an element of the dual of Schwartz space (intuitively, the space of functions with rapidly decreasing derivatives of all orders) [52]. Given a Schwartz function  $f$  and a tempered distribution  $\tau$ , the value of  $\tau$  on  $f$  will be denoted here by

$$\langle \tau, f \rangle.$$

For example, if  $\tau$  is a locally-integrable function, then  $\tau$  is also a tempered distribution and  $\langle \tau, f \rangle$  can be defined by

$$\langle \tau, f \rangle = \int \tau(x) f(x) \, dx.$$

As all Schwartz functions have Fourier transforms [52], any tempered distribution has Fourier transform defined by

$$\langle \mathcal{F}\{\tau\}, f \rangle \stackrel{\text{def}}{=} \langle \tau, \mathcal{F}\{f\} \rangle.$$

<!-- page 36 -->

In what follows, notationally, Fourier transform will convert functions or distributions in variable  $t$  to functions to distributions in variable  $x$ , or vice versa. See [52] for more background on distributions.

*Proof of Lemma B.11.* As a tempered distribution,  $\phi = \text{erf}$  can be expressed as

$$\begin{aligned}\phi(x) &= \mathcal{F} \left\{ \frac{-i\sqrt{2}}{\sqrt{\pi}} \text{p.v.} \frac{e^{-t^2/4}}{t} \right\} (x) \\ &= \frac{1}{\sqrt{2\pi}} \text{p.v.} \int e^{ixt} \frac{-i\sqrt{2}}{\sqrt{\pi}} \frac{e^{-t^2/4}}{t} dt,\end{aligned}$$

where p.v. denotes principal value integration

$$\text{p.v.} \int e^{ixt} \frac{-i\sqrt{2}}{\sqrt{\pi}} \frac{e^{-t^2/4}}{t} dt \stackrel{\text{def}}{=} \lim_{\varepsilon \rightarrow 0} \left( \int_{-\infty}^{-\varepsilon} + \int_{\varepsilon}^{\infty} \right) e^{ixt} \frac{-i\sqrt{2}}{\sqrt{\pi}} \frac{e^{-t^2/4}}{t} dt.$$

Over multiple variables, because Fourier transform over  $\mathbb{R}^T$  is equivalent to applying 1D Fourier transform over each coordinate, we have

$$\prod_{i=1}^T \phi(x_i) = \mathcal{F} \left\{ \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i} \right\} (x) = \frac{1}{(2\pi)^{T/2}} \text{p.v.} \int e^{ix \cdot t} \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i} dt.$$

Let  $\gamma(x; \Sigma) \stackrel{\text{def}}{=} (\det 2\pi\Sigma)^{-T/2} e^{-\frac{1}{2}x^\top \Sigma^{-1}x}$  be the density of  $\mathcal{N}(0, \Sigma)$  for *nonsingular*  $\Sigma$ . Note that  $\mathcal{F}\{\gamma(x; \Sigma)\}(t) = (2\pi)^{-T/2} e^{-\frac{1}{2}t^\top \Sigma t}$ . We thus have

$$\begin{aligned}& \mathbb{E} \left[ \prod_{i=1}^T \phi(x_i) : x \sim \mathcal{N}(0, \Sigma) \right] \\ &= \left\langle \mathcal{F} \left\{ \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i} \right\}, \gamma(x; \Sigma) \right\rangle \\ &= \left\langle \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i}, \mathcal{F}\{\gamma(x; \Sigma)\} \right\rangle \\ &= \left\langle \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i}, (2\pi)^{-T/2} e^{-\frac{1}{2}t^\top \Sigma t} \right\rangle \\ &= \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \int \frac{e^{-\sum_{i=1}^T t_i^2/4}}{\prod_{i=1}^T t_i} (2\pi)^{-T/2} e^{-\frac{1}{2}t^\top \Sigma t} dt \\ &= \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \int \frac{1}{\prod_{i=1}^T t_i} (2\pi)^{-T/2} e^{-\frac{1}{2}t^\top (\Sigma + \frac{1}{2}I)t} dt \\ &= \left\langle \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{1}{\prod_{i=1}^T t_i}, (2\pi)^{-T/2} e^{-\frac{1}{2}t^\top (\Sigma + \frac{1}{2}I)t} \right\rangle \\ &= \left\langle \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{1}{\prod_{i=1}^T t_i}, \mathcal{F}\{\gamma(x; \Sigma + \frac{1}{2}I)\} \right\rangle \\ &= \left\langle \mathcal{F} \left\{ \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \text{p.v.} \frac{1}{\prod_{i=1}^T t_i} \right\}, \gamma(x; \Sigma + \frac{1}{2}I) \right\rangle \\ &= \left\langle \left( \frac{-i\sqrt{2}}{\sqrt{\pi}} \right)^T \left( i\sqrt{\pi/2} \right)^T \prod_{i=1}^T \text{sgn}(x_i), \gamma(x; \Sigma + \frac{1}{2}I) \right\rangle\end{aligned}$$

<!-- page 37 -->

$$= \mathbb{E} \left[ \prod_{i=1}^T \operatorname{sgn}(x_i) : x \sim \mathcal{N}(0, \Sigma + \frac{1}{2} I) \right]$$

where we used  $\mathcal{F}\{\text{p.v.}t^{-1}\}(x) = i\sqrt{\pi/2} \operatorname{sgn}(x)$ . Similar reasoning show that this formula also works when the mean is nonzero:

$$\mathbb{E} \left[ \prod_{i=1}^T \phi(x_i) : x \sim \mathcal{N}(\mu, \Sigma) \right] = \mathbb{E} \left[ \prod_{i=1}^T \operatorname{sgn}(x_i) : x \sim \mathcal{N}(\mu, \Sigma + \frac{1}{2} I) \right].$$

A standard continuity argument yields the same formula for singular  $\Sigma$ . Some simple arithmetic reduces the  $\sigma$  case to  $\phi$ .

$$2^{-T} \mathbb{E} \left[ \prod_{i=1}^T (1 + \phi(x_i)) : x \sim \mathcal{N}(\mu, \Sigma) \right] = \mathbb{E} \left[ \prod_{i=1}^T \mathbb{I}(x_i \geq 0) : x \sim \mathcal{N}(\mu, \Sigma + \frac{1}{2} I) \right].$$

□

<span id="page-36-2"></span>

## C NETSOR<sup>+</sup> Master Theorem

In this section, we state the Master Theorem for NETSOR<sup>+</sup>. Its proof can be found in [Appendix I](#).

We first need to extend the notion of *controlled functions* (Definition 5.3) to functions with parameters, and additionally require a smoothness assumption.

<span id="page-36-7"></span><span id="page-36-6"></span><span id="page-36-1"></span>**Definition C.1.** We say a parametrized function  $\phi(-; -) : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$  is *parameter-controlled* at  $\hat{\Theta} \in \mathbb{R}^l$  if

1. 1.  $\phi(-; \hat{\Theta})$  is controlled, and
2. 2. there are some controlled  $\bar{\phi} : \mathbb{R}^k \rightarrow \mathbb{R}$  and some function  $f : \mathbb{R}^l \rightarrow \mathbb{R}^{\geq 0} \cup \{\infty\}$  that has  $f(\hat{\Theta}) = 0$  and that is continuous at  $\hat{\Theta}$ , such that, for all  $x^1, \dots, x^k \in \mathbb{R}$  and  $\Theta \in \mathbb{R}^l$ ,

$$|\phi(x^1, \dots, x^k; \Theta) - \phi(x^1, \dots, x^k; \hat{\Theta})| \leq f(\Theta) \bar{\phi}(x^1, \dots, x^k).$$

Note that  $f$  and  $\bar{\phi}$  here can depend on  $\hat{\Theta}$ .

<span id="page-36-5"></span>*Example C.2.* Any function that is (pseudo-)Lipschitz<sup>11</sup> in  $x^1, \dots, x^k$  and  $\Theta$  is parameter-controlled. An example of a discontinuous function that is parameter-controlled is  $\phi(x; \theta) = \operatorname{step}(\theta x)$ . Then for  $\hat{\theta} \neq 0$ ,

$$|\phi(x; \theta) - \phi(x; \hat{\theta})| \leq \frac{|\hat{\theta} - \theta|}{|\hat{\theta}|},$$

so we can set  $f(\theta) = \frac{|\hat{\theta} - \theta|}{|\hat{\theta}|}$  and  $\bar{\phi} = 1$  in Definition C.1.

<span id="page-36-3"></span>**Assumption C.3 (Rank Stability).** For any  $W : A(n, m)$  and any collection  $\mathcal{S} \subseteq \{(h : H(m)) \mid \exists(g : G(n)), g := Wh\}$ , let  $H \in \mathbb{R}^{m \times |\mathcal{S}|}$  be the matrix whose columns are  $h \in \mathcal{S}$ . If  $\frac{1}{m} H^\top H \in \mathbb{R}^{|\mathcal{S}| \times |\mathcal{S}|}$  converges almost surely to some  $\hat{C}$  as  $n, m \rightarrow \infty$  with convergent ratio  $n/m \rightarrow \alpha$ , then almost surely  $\operatorname{rank} H = \operatorname{rank} \hat{C}$  for all large  $n$  and  $m$ .

Note that a common situation where rank stability holds is when all limit  $\hat{C}$  matrices are full rank. By the lower semi-continuity of rank,  $\operatorname{rank} H = \operatorname{rank} \hat{C}$  must hold asymptotically.

$$|\phi(x) - \phi(y)| \leq C\|x - y\|(\|x\|^p + \|y\|^q + 1)$$

for some constants  $C, p, q \geq 0$ . Roughly speaking, pseudo-Lipschitz functions are those that have polynomially bounded weak derivatives.

<span id="page-36-4"></span><span id="page-36-0"></span>

<sup>11</sup> A pseudo-Lipschitz function  $\phi : \mathbb{R}^r \rightarrow \mathbb{R}$  is one that satisfies

<!-- page 38 -->

**Theorem C.4.** Fix any NETSOR<sup>+</sup> program satisfying *Assumption 5.1* and *Assumption C.3*. Suppose for each parametrized nonlinearity  $\phi(-; \Theta)$  in the program (appearing as part of *Nonlin<sup>+</sup>*), the parameters  $\Theta$  are instantiated with random variables that converge almost surely to some deterministic vector  $\hat{\Theta}$  as  $n \rightarrow \infty$ , and assume  $\phi$  is parameter-controlled at  $\hat{\Theta}$ . If  $g^1, \dots, g^M$  are all of the  $G$ -vars (including all input  $G$ -vars), then for any  $l$ , for any random vector  $\Theta \in \mathbb{R}^l$  that converges almost surely to a deterministic vector  $\hat{\Theta}$ , as  $n \rightarrow \infty$ , and for any  $\psi : \mathbb{R}^M \times \mathbb{R}^l \rightarrow \mathbb{R}$  parameter-controlled at  $\hat{\Theta}$ ,

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^M; \Theta) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z; \hat{\Theta}), \quad (34)$$
where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z \in \mathbb{R}^M$ , and  $\mu \in \mathbb{R}^M$  and  $\Sigma \in \mathbb{R}^{M \times M}$  are given in Eq. (2), calculated by replacing each parametrized  $\phi(-; \Theta)$  with parameterless nonlinearity  $\phi(-; \hat{\Theta})$ .

The proof of this theorem can be found in Appendix I.

| We will be instantiating the coordinates of Θ typically with “empirical moments”                                           |      |
|----------------------------------------------------------------------------------------------------------------------------|------|
| n 1 Xn =1 ψ(g 1 α, . . . , gM α )                                                                                          | (35) |
| for some controlled ψ, since such “moments” should converge to a deterministic value by Theorem C.4; or even, recursively, |      |
| n 1 Xn 1 ψ(g 1 α, . . . , gM α ; Θ0 )                                                                                      | (36) |

for some sequence of random vectors  $\Theta'$  that converge a.s. to  $\hat{\Theta}'$  and for  $\psi$  parameter-controlled at  $\hat{\Theta}'$ . One can keep recursing by replacing  $\Theta'$  with further empirical moments.

However, there is a slight complication: we are using Theorem C.4 both for the convergence of the parameters in Nonlin+ rules in the program, as well as for the convergence Eq. (34), in what seems like could be circular logic. It turns out not hard to straighten out this reasoning, but it requires a bit more notation and setup to state the result. We do this in the next section Appendix C.1, with main theorem Theorem C.11 that will be our primary tool concerning NETSOR+ programs in practice.

To finish up this section, we make several remarks on the assumptions made in Theorem C.4.

**Remark C.5 (Necessity of parameter-control).** Suppose  $\psi(x; \theta) = \mathbb{I}(\theta x \neq 0)$ . For  $\theta \neq 0$ ,  $\psi$  is 1 everywhere except  $\psi(0; \theta) = 0$ . For  $\theta = 0$ ,  $\psi$  is identically 0. Thus it's easily seen that  $\psi$  is not parameter-controlled at  $\theta = 0$ .

Now, if  $g : \mathbf{G}(n)$  is sampled like  $g_\alpha \sim \mathcal{N}(0, 1)$ , then

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha; \theta) \xrightarrow{\text{a.s.}} 1$$
if  $\theta = 1/n$  so that  $\theta \rightarrow \hat{\theta} = 0$ , but

Z∼N(µΣ) E ψ(Z;˚θ) = E 0 = 0.

So our Master Theorem can’t hold in this case.

<span id="page-37-0"></span>*Remark C.6* (Necessity of Rank Stability Assumption **Assumption C.3**). Suppose we have two input G-vars  $g^1, g^2 : \mathbf{G}(n)$  which are sampled independently as  $g_\alpha^1, g_\alpha^2 \sim \mathcal{N}(0, 1)$ . Let  $W : \mathbf{A}(n, n)$  be sampled as  $W_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ . Then we can define  $h^2 := \theta g^2 : \mathbf{H}(n)$  where  $\theta = \exp(-n)$  as a function of  $n$ , using **Nonlin<sup>+</sup>**, so that  $h_\alpha^2 \xrightarrow{\text{a.s.}} 0$ . Additionally, let  $\bar{g}^1 := W g^1 : \mathbf{G}(n)$  and  $\bar{g}^2 := W h^2 : \mathbf{G}(n)$ . Again,  $\bar{g}_\alpha^2 \xrightarrow{\text{a.s.}} 0$  but for any finite  $n$ ,  $\bar{g}^2$  is linearly independent from  $\bar{g}^1$ . Thus rank stability does not hold here.

Now consider the (parameterless) nonlinearity  $\psi(x, y)$  that is 1 except on the line  $y = 0$ , where it is 0. Then

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(\bar{g}_\alpha^1, \bar{g}_\alpha^2) \xrightarrow{\text{a.s.}} 1$$

<!-- page 39 -->

but

Z∼N(µ,Σ) E ψ(Z g¯ 1 , Zg¯ 2 ) = E 0 = 0.

Remark C.7 (Rank Stability Already Holds for NETSOR Programs). It turns out that, as long as we only have parameterless nonlinearities, we get rank stability Assumption C.3 for free. This is formulated explicitly in Lemma H.4. It is as a result of our proof of Theorem 5.4 that interleaves an inductive proof of this rank stability (more generally, the inductive hypothesis CoreSet) with an inductive proof of the “empirical moment” convergence (the inductive hypothesis Moments).

<span id="page-38-0"></span>

## C.1 Self-Parametrized NETSOR+ Programs and Their Master Theorem

As stated below Theorem C.4, there could be potentially circular logic when allowing Nonlin+ rules to take parameters depending on previously defined variables in the program, such as in the form of Eq. (35). In this section, we untangle this potentially circular logic into a sound reasoning

• by introducing a scalar type into NETSOR+ programs to explicitly extract the Nonlin+ parameters into their own variables (Definition C.8). These scalar variables can recursively depend on previously defined scalar variables, making the “recursive parameters” discussed in Eq. (36) much more succinctly and clearly expressed.  
• and by proving a Master Theorem for such NETSOR+ programs (Theorem C.11). This theorem will be the primary way through which we analyze NETSOR+ programs in practice.

<span id="page-38-1"></span>Definition C.8. 12 A self-parametrized NETSOR+ program is a NETSOR program where we have an additional scalar type, called C, which should intuitively be thought of as random variables that tend to a deterministic limit (i.e. a Constant) almost surely. Colloquially, we will call variables of type C “C-vars.” C-vars can be used as parameters of nonlinearities in Nonlin+ rules, hence the “self-parametrized” in the name.

For completeness, we specify a self-parametrized NETSOR+ program as follows:

Input A set of input C-vars, in addition to the G- and A-vars allowed in Definition 4.1.

Body New variables can be introduced and assigned via the following rules

MatMul Same as in Definition 4.1.

LinComb Same as in Definition 4.1.

<span id="page-38-4"></span>**Nonlin<sup>+</sup>** If  $x^1, \dots, x^k : \mathbf{G}(n)$  are G-vars with the same dimension  $n$ ,  $\theta_1, \dots, \theta_l : \mathbf{C}$  are C-vars, and  $\phi(-; -) : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$  is a parametrized function, then we may create an H-var

$$\phi(x^1, \dots, x^k; \theta_1, \dots, \theta_l) : \mathbf{H}(n)$$
where  $\phi(-; \theta_1, \dots, \theta_l)$  acts coordinatewise.

**Moment** If  $x^1, \dots, x^k : \mathbf{G}(n)$  are G-vars with the same dimension  $n$ ,  $\theta_1, \dots, \theta_l : \mathbf{C}$  are C-vars, and  $\phi(-; -) : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$  is a parametrized function, then we may create a C-var

$$\frac{1}{n} \sum_{\alpha=1}^n \phi(x_{\alpha}^1, \dots, x_{\alpha}^k; \theta_1, \dots, \theta_l) : \mathbf{C}.$$

## Output Same as in Definition 4.1.

The self-parametrized NETSOR+ programs we are concerned will have all of its C-vars convergent to a deterministic constant. We thus need this to be true for the input C-vars at the very least. We encapsulate this requirement below.

<span id="page-38-3"></span>**Assumption C.9.** Fix a self-parametrized NETSOR<sup>+</sup> program satisfying *Assumption 5.1*. Assume each input  $C$ -var  $\theta$  is sampled in a way such that  $\theta \xrightarrow{\text{a.s.}} \hat{\theta}$  as  $n \rightarrow \infty$  for some deterministic scalar  $\hat{\theta} \in \mathbb{R}$ .

<span id="page-38-2"></span>

12We keep the definition here informal in terms of programming language convention to be accessible to the general machine learning audience. For those with PL background, see Appendix J.

<!-- page 40 -->

Now, we shall define  $\mu$  and  $\Sigma$  for self-parametrized NETSOR<sup>+</sup> programs just as in NETSOR<sup>+</sup> programs. The only complication here is that we also need to keep track of the limit values of the C-vars in order to do so. See [Definition C.10](#) below.

<span id="page-39-1"></span>**Definition C.10.** Fix a NETSOR<sup>+</sup> program with scalar variables satisfying [Assumption C.9](#). For the purpose of this definition, write  $g^1, \dots, g^M$  for the entirety of the G-vars in the program, including input G-vars.

*New Notations* For each H-var  $h$  introduced by [Nonlin<sup>+</sup>](#), we introduce the notations  $\varphi^h, \Theta^h, \vartheta_i^h, \ell^h$  as follows: denote the associated parametrized nonlinearity by  $\varphi^h(-; -) : \mathbb{R}^M \times \mathbb{R}^{\ell^h} \rightarrow \mathbb{R}$  (implicitly padded so that it has as many input slots as G-vars in the program) and its parameters by  $\Theta^h = (\vartheta_1^h, \dots, \vartheta_{\ell^h}^h) \in \mathbb{R}^{\ell^h}$  with length  $\ell^h$ . For each G-var  $g^i$ , we also set  $\varphi^{g^i}(x^1, \dots, x^M) = x^i$  and  $\Theta^{g^i} = () \in \mathbb{R}^0$  to be the empty vector (so that  $\ell^{g^i} = 0$ ).

Likewise, for each C-var  $\theta$  introduced by [Moment](#), we introduce the notations  $\varphi^\theta, \Theta^\theta, \vartheta_i^\theta, \ell^\theta$  as follows: denote the associated parametrized nonlinearity by  $\varphi^\theta(-; -) : \mathbb{R}^M \times \mathbb{R}^{\ell^\theta} \rightarrow \mathbb{R}$  (implicitly padded so that it has as many input slots as G-vars in the program) and its parameters by  $\Theta^\theta = (\vartheta_1^\theta, \dots, \vartheta_{\ell^\theta}^\theta) \in \mathbb{R}^{\ell^\theta}$  with length  $\ell^\theta$ .

*Extending the ( ) notation from [Assumption C.9](#) and the Recursive Definition of  $\mu$  and  $\Sigma$*  Given  $\mu^{\text{in}}$  and  $\Sigma^{\text{in}}$  as in [Assumption 5.1](#), we define  $\mu$  and  $\Sigma$  on G-vars, along with “limit scalars”  $\hat{\theta}$  for each C-var  $\theta$  (extending  $\hat{\theta}$  given by [Assumption C.9](#) for input  $\theta$ ), as follows: For any pair of G-vars  $g, g'$  (among  $g^1, \dots, g^M$ ), we define recursively

$$\mu(g) \stackrel{\text{def}}{=} \begin{cases} \mu^{\text{in}}(g) & \text{if } g \text{ is input} \\ \sum_i a_i \mu(y^i) & \text{if } g = \sum_i a_i y^i, (\text{LinComb}) \\ 0 & \text{otherwise} \end{cases}$$

$$\Sigma(g, g') \stackrel{\text{def}}{=} \begin{cases} \Sigma^{\text{in}}(g, g') & \text{if } g, g' \text{ are inputs} \\ \sum_i a_i \Sigma(y^i, g') & \text{if } g = \sum_i a_i y^i, (\text{LinComb}) \\ \sum_i a_i \Sigma(g, y^i) & \text{if } g' = \sum_i a_i y^i, (\text{LinComb}) \\ \sigma_W^2 \mathbb{E}_Z \varphi^h(Z; \hat{\Theta}^h) \varphi^{h'}(Z; \hat{\Theta}^{h'}) & \text{if } g = Wh, g' = Wh', (\text{MatMul}) \\ 0 & \text{otherwise} \end{cases} \quad (37)$$

(this is the same as [Eq. \(2\)](#) except the [MatMul](#) case) and for each C-var  $\theta$  introduced by [Moment](#),

$$\hat{\theta} \stackrel{\text{def}}{=} \mathbb{E}_Z \varphi^\theta(Z; \hat{\Theta}^\theta). \quad (38)$$

In all of the equations above,  $Z \sim \mathcal{N}(\mu, \Sigma)$  is a random Gaussian vector with an entry for each G-var in the program, and  $\hat{\Theta}^u$  denotes  $(\vartheta_1^u, \dots, \vartheta_{\ell^u}^u)$ , for H-var or C-var  $u$ .

Note that since  $\varphi^h, \varphi^{h'}$ , and  $\varphi^\theta$  only depend on entries of  $Z$  corresponding to G-vars previous to  $h, h'$ , or  $\theta$ , the expectations involving  $Z$  only depend on entries of  $\mu$  and  $\Sigma$  already defined, so there is no circular logic in this recursive definition of  $\mu$  and  $\Sigma$ .

Note that the notation  $\varphi^h$  will be overloaded in a semantically consistent way in the context of NETSOR $\circ$  programs; see [Definition E.6](#).

We are finally ready to formulate the Master Theorem for self-parametrized NETSOR<sup>+</sup> programs, which basically is just [Theorem C.4](#) but explicitly allowing parameters of the form [Eq. \(35\)](#) (“empirical moments”) in [Nonlin<sup>+</sup>](#).

<span id="page-39-0"></span>**Theorem C.11** (Self-Parametrized NETSOR<sup>+</sup> Master Theorem). *Fix any self-parametrized NETSOR<sup>+</sup> program satisfying [Assumption C.9](#) and [Assumption C.3](#). For H-var or C-var  $u$ , adopt the notation  $\varphi^u, \Theta^u, \ell^u$  from [Definition C.10](#) and also let  $\mu, \Sigma, \hat{\theta}$  be as computed in [Definition C.10](#). Let  $g^1, \dots, g^M$  be all of the G-vars in the program (including all input G-vars).*

*Suppose for every H-var or C-var  $u$ ,  $\varphi^u(-; \Theta^u)$  is parameter-controlled at  $\hat{\Theta}^u$ .*

<!-- page 41 -->

I. Then for any  $l$ , for any random vector  $\Theta \in \mathbb{R}^l$  that converges almost surely to a deterministic vector  $\hat{\Theta}$ , as  $n \rightarrow \infty$ , and for any  $\psi(-; -) : \mathbb{R}^M \times \mathbb{R}^l \rightarrow \mathbb{R}$  parameter-controlled at  $\hat{\Theta}$ ,

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_{\alpha}^1, \dots, g_{\alpha}^M; \Theta) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z; \hat{\Theta}),$$
where a.s. −−→ means almost sure convergence.

2. In addition, for each C-var θ in the program,

θ a.s. −−→ ˚θ.

This theorem almost trivially follows from [Theorem C.4](#), since the parameter vectors  $\Theta^h$  intuitively should converge to deterministic limits  $\hat{\Theta}^h$ . The only slight complication is that this convergence intuitvely follows from [Theorem C.4](#) itself in what may be a circular logic, so we need to be slightly careful to unwind this logic into a valid inductive argument. We do so below, assuming [Theorem C.4](#) (which is proved in [Appendix I](#)).

*Proof.* Notice that the 2nd claim about  $\theta \xrightarrow{\text{a.s.}} \hat{\theta}$  follows immediately from the 1st claim, so we will prove the 1st claim here.

Assume that the G-vars  $g^1, \dots, g^M$  are in order of appearance in the program, and that  $g^1, \dots, g^{m_0}$  (with  $m_0 \leq M$ ) are all of the input G-vars. We perform simultaneous induction on two claims **Moments**( $m$ ) and **CVarLimits**( $m$ ) in  $m$ , defined below

<span id="page-40-0"></span>**Moments(m)** For any  $l$ , for any random vector  $\Theta \in \mathbb{R}^l$  that converges almost surely to a deterministic vector  $\hat{\Theta}$  as  $n \rightarrow \infty$ , and for any  $\psi(-; -) : \mathbb{R}^m \times \mathbb{R}^l \rightarrow \mathbb{R}$  parameter-controlled at  $\hat{\Theta}$ ,

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_{\alpha}^1, \dots, g_{\alpha}^m; \Theta) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu|_m, \Sigma|_m)} \psi(Z; \hat{\Theta})$$
where  $\mu|_m$  and  $\Sigma|_m$  are the restriction of  $\mu$  and  $\Sigma$  to  $g^1, \dots, g^m$ .

**CVarLimits(m)** For each  $C$ -var  $\theta$  introduced before  $g^m$ ,

$$\theta \xrightarrow{\text{a.s.}} \hat{\theta}$$
<span id="page-40-1"></span>CVarLimits(m) For each C-var θ introduced before g m,

as  $n \rightarrow \infty$ , where  $\hat{\theta}$  is as computed in *Definition C.10*.

When m = M, we would have Theorem C.11 by Moments(M).

Base case: m = m0 (input G-vars only). Moments(m0) trivially follows from Theorem C.4.

CVarLimits(m0) follows from Assumption C.9.

Now suppose Moments(m) and CVarLimits(m) are true; we aim to show Moments(m + 1) and CVarLimits(m + 1).

**Inductive case: CVarLimits** $(m + 1)$  By **CVarLimits** $(m)$ , it suffices to show  $\theta \xrightarrow{\text{a.s.}} \bar{\theta}$  for all  $\theta$  introduced after  $g^m$  but before  $g^{m+1}$ . We do so by another induction (an *inner induction*) in order of C-var appearance.

**The inner base case** is the first C-var  $\theta$  introduced after  $g^m$ . Its parameters  $\Theta^\theta$  are among those introduced before  $g^m$ , so by induction hypothesis **CVarLimits**( $m$ ),

Θ θ a.s. −−→ Θ˚θ .

By the assumption of [Theorem C.11](#) that  $\varphi^\theta$  is parameter-controlled at  $\hat{\Theta}^\theta$ , we have

$$\theta = \frac{1}{n} \sum_{\alpha=1}^n \varphi^\theta(g_\alpha^1, \dots, g_\alpha^m; \Theta^\theta) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu|_m, \Sigma|_m)} \varphi^\theta(Z; \mathring{\Theta}^\theta) = \mathring{\theta}$$
by induction hypothesis **Moments**( $m$ ) (where we have explicitly truncated the input slots of  $\varphi^\theta$  to reflect its dependence only on  $g^1, \dots, g^m$ ). The **inner inductive case**, for a later  $\theta$ , follows the same logic, once we assume the inner inductive hypothesis that each  $\theta'$  introduced before  $\theta$  has  $\theta' \xrightarrow{\text{a.s.}} \mathring{\theta}$ .

<!-- page 42 -->

**Inductive case: Moments**( $m+1$ ) The claim is trivially true by **Moments**( $m$ ) if  $g^{m+1}$  is introduced via **LinComb**, so consider the case when  $g^{m+1}$  is introduced via **MatMul**

$$g^{m+1} := Wh$$

where  $h : H(n)$  is an H-var with associated nonlinearity  $\varphi^h$  and parameters  $\Theta^h$  as defined in **Definition C.10**. By the claim **CVarLimits**( $m+1$ ) we proved above,  $\Theta^h \xrightarrow{\text{a.s.}} \hat{\Theta}^h$ . By the assumption of **Theorem C.11**,  $\varphi^h$  is parameter-controlled at the parameter limit  $\hat{\Theta}^h$ . Thus, the subprogram up to and including the introduction of  $g^{m+1}$  satisfies the assumptions of **Theorem C.4**. Consequently, **Moments**( $m+1$ ) is true by **Theorem C.4**.

This completes the simultaneous induction of **Moments** and **CVarLimits** and thus the proof of **Theorem C.11**.  $\square$ 

## C.2 Gaussian Process Behavior of NETSOR<sup>+</sup> Programs

We can generalize the Gaussian process behavior (**Corollary 5.5**) to cases involving **Nonlin<sup>+</sup>**:

**Corollary C.12** (Computing the GP Kernel for NETSOR<sup>+</sup> programs). *Adopt the same assumptions and notations as in **Theorem C.4**. Suppose the program outputs  $(v^\top x^1 / \sqrt{n}, \dots, v^\top x^k / \sqrt{n})$ , where*

- •  $v : G(n), v_\alpha \sim \mathcal{N}(0, \sigma_v^2)$ , is an input  $G$ -var not used elsewhere in the program and is sampled independently from all other  $G$ -vars, and
- •  $x^i$  was introduced as  $x^i := \phi^i(g^1, \dots, g^M; \Theta^i)$  for parametrized nonlinearity  $\phi^i$  and parameter vector  $\Theta^i$  that converges a.s. to a deterministic vector  $\hat{\Theta}^i$  as  $n \rightarrow \infty$ . Assume  $\phi^i$  is parameter-controlled at  $\hat{\Theta}^i$ .

Then the output vector converges in distribution to  $\mathcal{N}(0, K)$  where

$$K_{ij} = \sigma_v^2 \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \phi^i(Z; \hat{\Theta}^i) \phi^j(Z; \hat{\Theta}^j) \quad (39)$$

with  $\mu, \Sigma$  computed by replacing each parametrized  $\phi(-; \Theta)$  with the parameterless  $\phi(-; \hat{\Theta}^i)$  in **Eq. (2)**, as in **Theorem C.4**.

The proof is a straightforward application of **Theorem E.8** and **Proposition G.4**. Likewise, for self-parametrized programs, we have a similar result:

<span id="page-41-1"></span>**Corollary C.13** (Computing the GP Kernel for self-parametrized NETSOR<sup>+</sup> programs). *Adopt the same assumptions and notations as in **Theorem C.11**. Suppose the program outputs  $(v^\top x^1 / \sqrt{n}, \dots, v^\top x^k / \sqrt{n})$ , where*

- •  $v : G(n), v_\alpha \sim \mathcal{N}(0, \sigma_v^2)$ , is an input  $G$ -var not used elsewhere in the program and is sampled independently from all other  $G$ -vars, and
- •  $x^i$  was introduced as  $x^i := \varphi^{x^i}(g^1, \dots, g^M; \Theta^{x^i})$  for self-parametrized nonlinearity  $\varphi^{x^i}$  and parameter vector  $\Theta^{x^i}$  (composed of  $C$ -vars) as defined in **Definition C.10**. Let  $\hat{\Theta}^{x^i}$  be the limit parameter as in **Definition C.10**. Note that  $\varphi^{x^i}$  is parameter-controlled at  $\hat{\Theta}^{x^i}$  by assumption of **Theorem C.11**.

Then the output vector converges in distribution to  $\mathcal{N}(0, K)$  where

$$K_{ij} = \sigma_v^2 \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \varphi^{x^i}(Z; \hat{\Theta}^{x^i}) \varphi^{x^j}(Z; \hat{\Theta}^{x^j}), \quad \text{with } \mu, \Sigma \text{ defined in **Eq. (37)**.} \quad (40)$$

<span id="page-41-0"></span>

## D Example GP Kernel Computation with NETSOR<sup>+</sup>

<span id="page-41-2"></span>

### D.1 Layernorm: Concrete Example (**Program 9**)

Consider the example layernorm network in **Program 9**. This is a self-parametrized NETSOR<sup>+</sup> program.

<!-- page 43 -->

<span id="page-42-0"></span>

## Self-parametrized NETSOR+ program 9 Layernorm Network

| Input: W1x, W1x 0 : G(n) Input: W2 : G(n) Input: v : G(n) // Mean and variance of W1x // Moment ν 1 := n 1 Pn α=1(W1x)α : C var1 := n 1 Pn α=1(W1x) 2 α − (ν 1 ) 2 : C // Nonlin+ x 1 := ReLU  (W1x)−ν √ var1 11  : H(n) h 2 := W2x 1 : G(n) | // Same thing for x 0 // Mean and variance of W1x 0 // Moment ν 10 := var10 := n 1 α=1 Pn (W1x α 0 ) 2 − (ν 10 ) 2 : C // Nonlin+ x 10 := ReLU  (W1x √ var10 0 )−ν 101  : H(n) h 20 := W2x 10 : G(n) // Mean and variance of h 20 // Moment |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| // Mean and variance of h 2 // Moment ν 2 := n 1 Pn α=1 h 2 α : C var2 := n 1 Pn α=1(h 2 α) 2 − (ν 2 ) 2 : C // Nonlin+ x 2 := ReLU  h √ 2−ν var2 2 1  : H(n)                                                                                | var20 ν := := n 1 P α=1 Pn 1(h α : 2 0 ) 2 − (ν 20 ) 2 : C // Nonlin+ x 20 := ReLU  h 20−ν √ var20 20 1  : H(n) Output: (v >x 2/ √ n, v>x 20/ √ n)                                                                                          |

**Setup** Suppose the inputs  $x, x' \neq 0$  are in  $\mathbb{R}^m$ . The network has parameters  $W^1 \in \mathbb{R}^{n \times m}, W^2 \in \mathbb{R}^{n \times n},$  and  $v \in \mathbb{R}^n$ . Let us sample them as follows

$$W_{\alpha\beta}^1 \sim \mathcal{N}(0, \sigma_w^2/m), \quad W_{\alpha\beta}^2 \sim \mathcal{N}(0, \sigma_w^2/n), \quad v_{\alpha} \sim \mathcal{N}(0, \sigma_v^2),$$

for σw, σv > 0. This corresponds to the NETSOR+ sampling data µ in = 0 and Σ in given as

 $\Sigma^{\text{in}}(W^1 x, W^1 x) = \sigma_w^2 \|x\|^2 / m$ ,  $\Sigma^{\text{in}}(W^1 x, W^1 x') = \sigma_w^2 x^\top x' / m$ ,  $\Sigma^{\text{in}}(W^1 x', W^1 x') = \sigma_w^2 \|x'\|^2 / m$ ,  $\Sigma^{\text{in}}(v, v) = \sigma_v^2$ , and  $\Sigma^{\text{in}}(g, g') = 0$  for any other pairs of input G-vars  $g, g'$ .

### **D.1.1 Computing $\mu$ , $\Sigma$ , and Limit Parameters $\mathring{\theta}$**

Let's compute the values of  $\mu$ ,  $\Sigma$ ,  $\hat{\theta}$  in order of the appearance of the variables, according to **Definition C.10**. For each C-var or H-var  $u$ , we also show that  $\varphi^u$  is parameter-controlled at  $\hat{\vartheta}^u$ .

First, one can quickly notice that  $\mu(g) = 0$  for all G-vars  $g$ , so we shall focus on computing  $\Sigma$  and  $\hat{\theta}$ .

**C-var**  $\nu^1$  Here we have introduced  $\nu^1$  via **Moment** by

$$\nu^1 := \frac{1}{n} \sum_{n=1}^n \varphi^{\nu^1}((W^1 x)_{\alpha}), \quad \text{where } \varphi^{\nu^1}(z) = z,$$

and there are no parameters. The function  $\varphi^{\nu^1}$  is then obviously controlled and trivially parameter-controlled. Finally, by Eq. (38), we set

| ˚ν 1 def = z∼ | E N(0,σ2 wkxk2/m) z = 0. |
|---------------|--------------------------|
|---------------|--------------------------|

## C-var var1 Note here

var1 := n 1 Xn 1 ϕ var1 ((W1x)α; ν 1 ), where ϕ var1 (z; θ) def = z 2 − θ 2 .

(Here superscript-2 denotes square, not an index). Since  $\varphi^{var^1}(-; -)$  is pseudo-Lipschitz in both its inputs and its parameter jointly, it is parameter-controlled at  $\theta = \hat{\nu}^1 = 0$  by [Example C.2](#).

In addition,  $v_{\bar{a}r}^1$  is computed by Eq. (38) as

var ˚ 1 def = E z∼N(0,σ2 wkxk2/m) ϕ var1 (z;˚ν 1 ) = E z∼N(0,σ2 wkxk2/m) z 2 = σ m 2 w kxk 2 .

<!-- page 44 -->

**H-var  $x^1$**  The first H-var introduced in the program is  $x^1 := \text{ReLU} \left( \frac{(W^1 x) - \nu^1 \mathbf{1}}{\sqrt{var^1}} \right)$ . It can be written as a **Nonlin<sup>+</sup>** with

$$x^1 := \varphi^{x^1}(W^1 x; \nu^1, var^1)$$

where  $\varphi^{x^1}(-; -) : \mathbb{R} \times \mathbb{R}^2 \rightarrow \mathbb{R}$ , and

$$\varphi^{x^1}(z; \theta_1, \theta_2) \stackrel{\text{def}}{=} \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right).$$

Since  $\sigma_w > 0$  and  $x \neq 0$ , we have  $v\hat{a}r^1 \neq 0$ , and we claim that  $\varphi^{x^1}$  is parameter-controlled at  $(\hat{\nu}^1, v\hat{a}r^1) = \left( 0, \frac{\sigma_w^2}{m} \|x\|^2 \right)$ .

Indeed,  $\varphi^{x^1}(-; \hat{\nu}^1, v\hat{a}r^1)$  is obviously controlled, so that condition 1 of **Definition C.1** is satisfied. In addition, for any  $z \in \mathbb{R}$ ,

$$\begin{aligned} \left| \varphi^{x^1}(z; \theta_1, \theta_2) - \varphi^{x^1}(z; \hat{\nu}^1, v\hat{a}r^1) \right| &= \left| \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right) - \text{ReLU} \left( \frac{z - \hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right) \right| \\ &\leq \left| \frac{z - \theta_1}{\sqrt{\theta_2}} - \frac{z - \hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right| \\ &= \left| z \left( \frac{1}{\sqrt{\theta_2}} - \frac{1}{\sqrt{v\hat{a}r^1}} \right) - \left( \frac{\theta_1}{\sqrt{\theta_2}} - \frac{\hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right) \right| \\ &\leq \left| z \left( \frac{1}{\sqrt{\theta_2}} - \frac{1}{\sqrt{v\hat{a}r^1}} \right) \right| + \left| \frac{\theta_1}{\sqrt{\theta_2}} - \frac{\hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right| \\ &\leq \sqrt{\left( \frac{1}{\sqrt{\theta_2}} - \frac{1}{\sqrt{v\hat{a}r^1}} \right)^2 + \left( \frac{\theta_1}{\sqrt{\theta_2}} - \frac{\hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right)^2} \sqrt{z^2 + 1} \end{aligned}$$

by Cauchy-Schwarz. Note that  $\sqrt{\left( \frac{1}{\sqrt{\theta_2}} - \frac{1}{\sqrt{v\hat{a}r^1}} \right)^2 + \left( \frac{\theta_1}{\sqrt{\theta_2}} - \frac{\hat{\nu}^1}{\sqrt{v\hat{a}r^1}} \right)^2}$  equals 0 and is continuous at  $(\theta_1, \theta_2) = (\hat{\nu}^1, v\hat{a}r^1)$  because  $v\hat{a}r^1 \neq 0$ . Then since  $\sqrt{z^2 + 1}$  is controlled in  $z$ ,  $\varphi^{x^1}$  satisfies property 2 of **Definition C.1**. Altogether, we have shown that  $\varphi^{x^1}$  is indeed parameter-controlled at  $(\hat{\nu}^1, v\hat{a}r^1)$ .

**G-var  $h^2$**  By the **MatMul** case of **Eq. (37)**,

$$\Sigma(h^2, h^2) = \sigma_w^2 \mathbb{E}_z \phi(z; \hat{\nu}^1, v\hat{a}r^1)^2, \quad \Sigma(h^2, W^1 x) = \Sigma(h^2, W^1 x') = 0,$$

where  $z \sim \mathcal{N}(\mu(W^1 x), \Sigma(W^1 x, W^1 x)) = \mathcal{N}(0, \frac{\sigma_w^2}{m} \|x\|^2)$ , and

$$\phi(z; \theta_1, \theta_2) \stackrel{\text{def}}{=} \varphi^{x^1}(z; \theta_1, \theta_2) = \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right).$$

We can then simplify

$$\Sigma(h^2, h^2) = \sigma_w^2 \mathbb{E}_z \text{ReLU} \left( \frac{z}{\sqrt{\frac{\sigma_w^2}{m} \|x\|^2}} \right)^2 = \sigma_w^2 \mathbb{E}_{\zeta \sim \mathcal{N}(0, 1)} \text{ReLU}(\zeta)^2 = \frac{1}{2} \sigma_w^2.$$

**C-var  $\nu^2$**  Similar to the case of  $\nu^1$ , we can express  $\nu^2$  via **Moment** by

$$\nu^2 := \frac{1}{n} \sum_{\alpha=1}^n \varphi^{\nu^2}(h_{\alpha}^2), \quad \text{where } \varphi^{\nu^2}(z) = z,$$

and there are no parameters. The function  $\varphi^{\nu^2}$  is then obviously controlled and trivially parameter-controlled. Finally, by **Eq. (38)**, we set

$$\hat{\nu}^2 \stackrel{\text{def}}{=} \mathbb{E}_{z \sim \mathcal{N}(\mu(h^2), \Sigma(h^2, h^2))} z = \mathbb{E}_{z \sim \mathcal{N}(0, \frac{1}{2} \sigma_w^2)} z = 0.$$

<!-- page 45 -->

**C-var**  $var^2$  Similar to the case of  $var^1$ , we can express  $var^2$  via **Moment** by

$$var^2 := \frac{1}{n} \sum_{\alpha=1}^n \varphi^{var^2}(h_\alpha^2; \nu^2), \quad \text{where } \varphi^{var^2}(z; \theta) \stackrel{\text{def}}{=} z^2 - \theta^2.$$

(Here  $z^2$  and  $\theta^2$  are the squares of  $z$  and  $\theta$ ). Since  $\varphi^{var^2}(-; -)$  is pseudo-Lipschitz in both its inputs and its parameter jointly, it is parameter-controlled at  $\theta = \hat{\nu}^2 = 0$  by **Example C.2**.

In addition,  $\hat{var}^2$  is computed by **Eq. (38)** as

$$\hat{var}^2 \stackrel{\text{def}}{=} \mathbb{E}_{z \sim \mathcal{N}(\mu(h^2), \Sigma(h^2, h^2))} \varphi^{var^2}(z; \hat{\nu}^2) = \mathbb{E}_{z \sim \mathcal{N}(0, \frac{1}{2}\sigma_w^2)} z^2 = \frac{1}{2} \sigma_w^2.$$

**H-var**  $x^2$  Similar to the case of  $x^1$ , we can express  $x^2$  via **Nonlin<sup>+</sup>** by

$$x^2 := \varphi^{x^2}(h^2; \nu^2, var^2)$$

where  $\varphi^{x^2}(-; -) : \mathbb{R} \times \mathbb{R}^2 \rightarrow \mathbb{R}$ , and

$$\varphi^{x^2}(z; \theta_1, \theta_2) \stackrel{\text{def}}{=} \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right).$$

Since  $\sigma_w > 0$ , we also have  $\hat{var}^2 > 0$ . Then by the same reasoning as in the case of  $x^1$ ,  $\varphi^{x^2}$  is parameter-controlled at  $\hat{\Theta}^{x^2} = (\hat{\nu}^2, \hat{var}^2)$ .

**C-vars**  $\nu^{1'}, var^{1'}$  and **H-var**  $x^{1'}$  These calculations proceed similarly to those for  $\nu^1, var^1$  and  $x^1$ . We end up with

$$\hat{\nu}^{1'} = 0, \quad \hat{var}^{1'} = \frac{\sigma_w^2}{m} \|x'|^2,$$

and, for each  $u \in \{\nu^{1'}, var^{1'}, x^{1'}\}$ , the associated nonlinearity  $\varphi^u$  is parameter-controlled at limit parameter  $\Theta^u$ .

<span id="page-44-0"></span>**G-var**  $h^{2'}$  By the **MatMul** case of **Eq. (37)**,

$$\Sigma(h^2, h^{2'}) = \sigma_w^2 \mathbb{E}_{z, z'} \phi(z; \hat{\nu}^1, \hat{var}^1) \phi(z; \hat{\nu}^{1'}, \hat{var}^{1'}), \quad \Sigma(h^{2'}, h^{2'}) = \sigma_w^2 \mathbb{E}_{z'} \phi(z'; \hat{\nu}^{1'}, \hat{var}^{1'})^2$$

and  $\Sigma(h^{2'}, g) = 0$  for all other G-var  $g$  (by the “otherwise” case of **Eq. (37)**), where

$$(z, z') \sim \mathcal{N}(\mu|_{W^1 x, W^1 x'}, \Sigma|_{W^1 x, W^1 x'}) = \mathcal{N} \left( 0, \frac{\sigma_w^2}{m} \begin{pmatrix} \|x\|^2 & x^\top x' \\ x^\top x' & \|x'|^2 \end{pmatrix} \right)$$

and

$$\phi(z; \theta_1, \theta_2) \stackrel{\text{def}}{=} \varphi^{x^1}(z; \theta_1, \theta_2) = \varphi^{x^{1'}}(z; \theta_1, \theta_2) = \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right).$$

We can simplify

$$\begin{aligned} \Sigma|_{h^2, h^{2'}} &= \sigma_w^2 \mathbb{E}_{\tilde{z}, \tilde{z}'} \text{ReLU}(\tilde{z}) \text{ReLU}(\tilde{z}'), \quad (\tilde{z}, \tilde{z}') \sim \mathcal{N} \left( 0, \begin{pmatrix} 1 & \frac{x^\top x'}{\|x\|x'|} \\ \frac{x^\top x'}{\|x\|x'|} & 1 \end{pmatrix} \right) \\ &= \sigma_w^2 \text{V}_{\text{ReLU}} \begin{pmatrix} 1 & \frac{x^\top x'}{\|x\|x'|} \\ \frac{x^\top x'}{\|x\|x'|} & 1 \end{pmatrix}, \end{aligned}$$

where  $\text{V}_{\text{ReLU}}$  is as given in **Fact B.2**. In particular, with  $c \stackrel{\text{def}}{=} \frac{x^\top x'}{\|x\|x'|}$ , this yields

$$\Sigma(h^{2'}, h^{2'}) = \Sigma(h^2, h^2) = \frac{1}{2} \sigma_w^2, \quad \Sigma(h^2, h^{2'}) = \frac{\sigma_w^2}{2\pi} (\sqrt{1 - c^2} + (\pi - \arccos c)c). \quad (41)$$

<!-- page 46 -->

**C-vars**  $\nu^{2'}, var^{2'}$  and **H-var**  $x^{2'}$ . These calculations proceed similarly to those for  $\nu^2, var^2$  and  $x^2$ . We end up with

$$\hat{\nu}^{2'} = 0, \quad v\hat{a}r^{2'} = \frac{1}{2}\sigma_w^2,$$

and, for each  $u \in \{\nu^{2'}, var^{2'}, x^{2'}\}$ , the associated nonlinearity  $\varphi^u$  is parameter-controlled at limit parameter  $\Theta^u$ .

### D.1.2 Computing the GP Kernel

It is easy to see that the set of H-vars are all linearly independent almost surely. Therefore we may apply [Corollary C.13](#). By [Corollary C.13](#),  $(v^\top x^2 / \sqrt{n}, v^\top x^{2'} / \sqrt{n})$  converges in distribution to  $\mathcal{N}(0, K)$  where

$$K = \sigma_v^2 \mathbb{E} \begin{pmatrix} \phi(z; \hat{\Theta}^{x^2})^2 & \phi(z; \hat{\Theta}^{x^2})\phi(z; \hat{\Theta}^{x^{2'}}) \\ \phi(z; \hat{\Theta}^{x^2})\phi(z; \hat{\Theta}^{x^{2'}}) & \phi(z'; \hat{\Theta}^{x^{2'}})^2 \end{pmatrix}$$

where  $\phi(z; \theta_1, \theta_2) \stackrel{\text{def}}{=} \text{ReLU} \left( \frac{z - \theta_1}{\sqrt{\theta_2}} \right)$  and  $(z, z') \sim \mathcal{N}(\mu|_{h^2, h^{2'}}, \Sigma|_{h^2, h^{2'}})$  with  $\mu|_{h^2, h^{2'}} = 0$  and  $\Sigma|_{h^2, h^{2'}}$  given in [Eq. \(41\)](#). Since  $\hat{\vartheta}_1^{x^2} = \hat{\nu}^2 = \hat{\vartheta}_1^{x^{2'}} = \hat{\nu}^{2'} = 0$  and  $\hat{\vartheta}_2^{x^2} = v\hat{a}r^2 = \hat{\vartheta}_2^{x^{2'}} = v\hat{a}r^{2'} = \frac{1}{2}\sigma_w^2$ , we can simplify

$$K = \sigma_v^2 \text{V}_{\text{ReLU}} ((\sigma_w^2/2)^{-1} \Sigma|_{h^2, h^{2'}}) = \frac{2\sigma_v^2}{\sigma_w^2} \text{V}_{\text{ReLU}} (\Sigma|_{h^2, h^{2'}}).$$

## D.2 Layernorm: General Case

As mentioned in [Appendix A](#), layernorm in general can be implemented with [Nonlin<sup>+</sup>](#).

Suppose  $y^1, \dots, y^k : H(n)$  are H-vars defined by  $y^i := \phi^i(g^1, \dots, g^M; \Theta^i)$  for (possibly self-)parametrized nonlinearities  $\phi^i(-; -) : \mathbb{R}^m \rightarrow \mathbb{R}, i \in [k]$  and parameters  $\Theta^i$  (possibly dependent on previous G-vars). Suppose that each  $\Theta^i$  converges almost surely to a deterministic vector  $\hat{\Theta}^i$ , and suppose each  $\phi^i$  is parameter-controlled at  $\hat{\Theta}^i$ . Each of  $y^i$  has mean

$$\nu(y^i) \stackrel{\text{def}}{=} \frac{1}{n} \sum_{\alpha=1}^n y_\alpha^i = \frac{1}{n} \sum_{\alpha=1}^n \phi^i(g_\alpha^1, \dots, g_\alpha^M; \Theta^i)$$

and variance

$$\sigma^2(y^i) \stackrel{\text{def}}{=} \frac{1}{n} \sum_{\alpha=1}^n (y_\alpha^i)^2 - \nu(y^i)^2 = \frac{1}{n} \sum_{\alpha=1}^n \phi^i(g_\alpha^1, \dots, g_\alpha^M; \Theta^i)^2 - \nu(y^i)^2.$$

Under generic conditions (i.e. [Assumption C.3](#) and parameter-control), [Theorem C.4](#) or [Theorem C.11](#) applies, so that

$$\nu(y^i) \xrightarrow{\text{a.s.}} \hat{\nu}(y^i) \stackrel{\text{def}}{=} \mathbb{E}_Z \phi^i \left( Z; \hat{\Theta}^i \right), \text{ and } \sigma^2(y^i) \xrightarrow{\text{a.s.}} \hat{\sigma}^2(y^i) \stackrel{\text{def}}{=} \mathbb{E}_Z \phi^i \left( Z; \hat{\Theta}^i \right)^2 - \left[ \mathbb{E}_Z \phi^i \left( Z; \hat{\Theta}^i \right) \right]^2$$

where  $Z \sim \mathcal{N}(\mu, \Sigma)$ . Layernorm  $(y^i)$  can then be expressed via a self-parametrized ([Definition C.8](#)) [Nonlin<sup>+</sup>](#) rule like so

$$\text{Layernorm}(y^i) = \psi(y^i; \nu(y^i), \sigma^2(y^i)), \quad \text{where } \psi(z; a, b) \stackrel{\text{def}}{=} (z - a) / \sqrt{b}.$$

It's easy to check that  $\psi(z; a, b)$  is parameter-controlled at  $\hat{a}, \hat{b}$  as long as  $\hat{b} \neq 0$ . Assuming rank stability ([Assumption C.3](#)) is not violated by the new variables, [Theorem C.4](#) holds, so that, intuitively, this application of [Nonlin<sup>+</sup>](#) can be replaced with a straightforward application of [Nonlin:](#)

$$\text{“Layernorm}(y^i) = \psi(y^i; \nu(y^i), \sigma^2(y^i))”} \rightarrow \text{“Layernorm}(y^i) = \psi(y^i; \hat{\nu}(y^i), \hat{\sigma}^2(y^i))”}.$$

Therefore, if we define the kernel matrices

$$\begin{aligned} \Omega_{ij} &= \lim_{n \rightarrow \infty} y^{i\top} y^j / n \\ \bar{\Omega}_{ij} &= \lim_{n \rightarrow \infty} \text{Layernorm}(y^i)^\top \text{Layernorm}(y^j) / n, \end{aligned}$$

<!-- page 47 -->

then

$$\begin{aligned}\bar{\Omega}_{ij} &= \lim_{n \rightarrow \infty} \frac{1}{n} \frac{(y_i - \nu(y^i))^\top (y_j - \nu(y^j))}{\sqrt{\sigma^2(y^i) \sigma^2(y^j)}} \\ &= \lim_{n \rightarrow \infty} \frac{y_i^\top y_j / n - \nu(y^i) \nu(y^j)}{\sqrt{\sigma^2(y^i) \sigma^2(y^j)}} \\ &= \lim_{n \rightarrow \infty} \frac{y_i^\top y_j / n - \hat{\nu}(y^i) \hat{\nu}(y^j)}{\sqrt{\hat{\sigma}^2(y^i) \hat{\sigma}^2(y^j)}} \\ \bar{\Omega} &= D^{-1/2} (\Omega - \hat{\nu} \hat{\nu}^\top) D^{-1/2},\end{aligned}$$

where  $\hat{\nu}$  is the column vector  $(\hat{\nu}(y^1), \dots, \hat{\nu}(y^k))^\top$  and  $D = \text{Diag}(\Omega - \hat{\nu}\hat{\nu}^\top)$ .

In summary,

## Computing Layernorm Kernel

Suppose  $y^1, \dots, y^k : \mathbf{H}(n)$  are H-vars defined by  $y^i := \phi^i(g^1, \dots, g^M; \Theta^i)$  for (possibly) self-)-parametrized nonlinearities  $\phi^i(-; -) : \mathbb{R}^m \rightarrow \mathbb{R}, i \in [k]$  and parameters  $\Theta^i$ . Assume that each  $\Theta^i$  converges almost surely to a deterministic vector  $\hat{\Theta}^i$ , and that each  $\phi^i$  is parameter-controlled at  $\hat{\Theta}^i$ . If we define the kernel matrices

$$\begin{aligned}\Omega_{ij} &= \lim_{n \rightarrow \infty} y^{i\top} y^j/n \\\bar{\Omega}_{ij} &= \lim_{n \rightarrow \infty} \text{Layernorm}(y^i)^\top \text{Layernorm}(y^j)/n,\end{aligned}$$
ric conditions (see main text above),

$$\bar{\Omega} = D^{-1/2}(\Omega - \hat{\nu}\hat{\nu}^\top)D^{-1/2},$$

$$s_{ij} = \min_{n \rightarrow \infty} \text{Layernorm}(y) \text{ Layernorm}(x_n) \text{, then, assuming generic conditions (see main text above),}$$

where  $D = \text{Diag}(\Omega - \nu \hat{\nu}^\top)$  and  $\hat{\nu}$  is the vector given by  $\hat{\nu}_i = \mathbb{E} \phi^i(Z; \hat{\Theta}^i), Z \sim \mathcal{N}(\mu, \Sigma)$ .

<span id="page-46-0"></span>

## D.3

## Transformer (Program 10)

<span id="page-46-1"></span>**The Transformer Variant, in Mathematical Terms** We'll work with the following transformer model. Let  $x_1^0, \dots, x_t^0$  be a sequence of inputs (the superscript will be layer index, and the subscript will be token index). Then each layer  $l$  of our transformer works like the following

$$\begin{aligned} k_i^l &= U^l x_i^{l-1} \in \mathbb{R}^n \\ h_i^l &= \text{Layernorm}(k_i^l + \text{MaskedAttention}_i(k_i^l, \{k_j^l\}_{j=1}^t, \{k_j^l\}_{j=1}^t)) \\ x_i^l &= \text{Layernorm}(W^{l2} \text{relu}(W^{l1} h_i^l + b^{l1}) + b^{l2} + W^{l1} h_i^l) \end{aligned} \quad (42)$$

where  $U^l, W^{l1}, W^{l2}$  are weights and  $b^{l1}, b^{l2}$  are the biases, and

$$\text{MaskedAttention}_j(q, \{k^i\}_{i=1}^r, \{v^i\}_{i=1}^r) = \sum_{i=1}^r a_i^j v^i, \quad \text{where} \quad a_i^j = \text{SoftMax}(q^\top k^1/n, \dots, q^\top k^j/n, -\infty, \dots, -\infty)_i \quad (43)$$

as described in Appendix A.

Note that we make the following simplifications for ease of presentation, but all of them can be removed at the expense of more complex NETSOR programs.

1. We are forgoing positional embeddings

1. 2. The keys, values, and queries here are the same, compared to the standard version, where they are different linear projections of  $x_i^{l-1}$
2. 3. There is only 1 head, compared to the standard multi-head attention
3. 4. The skip connection has base  $W^{l2}h_i^l$  instead of just  $h_i^l$

<!-- page 48 -->

<span id="page-47-0"></span>

## Self-parametrized NETSOR+ program 10 Transformer

**Input:**  $U^1 x_1^0, \dots, U^1 x_t^0 : \mathbf{G}(n)$   
**Input:**  $\forall l = 1, \dots, L : W^{l1}, W^{l2} : \mathbf{A}(n, n)$   
**Input:**  $\forall l = 2, \dots, L : U^l : \mathbf{A}(n, n)$   
**Input:**  $\forall l = 1, \dots, L : b^{l1}, b^{l2} : \mathbf{G}(n)$ 

| Input: v : G(n) |                                                                                                                                                                                       |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:              | for l = 1, . . . , L do                                                                                                                                                               |
| 2:              | for i = 1, . . . , t do                                                                                                                                                               |
| 3:              | // if l = 1, apply LinComb                                                                                                                                                            |
| 4:              | // if l ≥ 2, apply MatMul                                                                                                                                                             |
| 5:              | k i l := U lx l−1 i : G(n)                                                                                                                                                            |
| 6:              | end for                                                                                                                                                                               |
| 7:              | for i = 1, . . . , t do                                                                                                                                                               |
| 8:              | for j = 1, . . . , t do                                                                                                                                                               |
| 9:              | // Moment                                                                                                                                                                             |
| 10:             | cij := k i l >k l j /n : C                                                                                                                                                            |
| 11:             | end for                                                                                                                                                                               |
| 12:             | // With a i j being shorthand for                                                                                                                                                     |
| 13:             | // SoftMax(ci1, . . . , cii, −∞, . . . , −∞)j                                                                                                                                         |
| 14:             | // Mean, post attention                                                                                                                                                               |
| 15:             | \$\nu _ { i } : = \frac { 1 } { n } \sum _ { \alpha = 1 } ^ { n } ( k _ { i } ^ { l } + \sum _ { j = 1 } ^ { t } a _ { j } ^ { i } k _ { j } ^ { l } ) _ { \alpha } : \mathsf { C }\$ |
| 16:             | // Variance, post attention                                                                                                                                                           |
| 17:             | vari = n 1 Pn α=1(k i l + Pt j=1 a i j k l j ) 2 α − ν i 2 : C                                                                                                                        |
| 18:             | // applying Nonlin+ to express attention+layernorm                                                                                                                                    |
| 19:             | h l i := (k i l + Pt j=1 a i j k l j − νi1)/ √ vari : H(n)                                                                                                                            |
| 20:             | end for                                                                                                                                                                               |
| 21:             | for i = 1, . . . , t do                                                                                                                                                               |
| 22:             | y i l1 := Wl1h l i : G(n)                                                                                                                                                             |
| 23:             | yˆ i l1 := y i l1 + b l1 : G(n)                                                                                                                                                       |
| 24:             | xˆ l1 i := ReLU(ˆy i l1 ) : H(n)                                                                                                                                                      |
| 25:             | y i l2 := Wl2xˆ l1 i : G(n)                                                                                                                                                           |
| 26:             | yˆ i l2 := y i l2 + b l2 : G(n)                                                                                                                                                       |
| 27:             | // Layernorm mean and variance                                                                                                                                                        |
| 28:             | \$\nu _ { i } ^ { \prime } : = \frac { 1 } { n } \sum _ { \alpha = 1 } ^ { n } ( \hat { y } _ { i } ^ { l 2 } ) _ { \alpha } + ( y _ { i } ^ { l 1 } ) _ { \alpha } : \mathsf { C }\$ |
| 29:             | var0 i := n 1 Pn α=1((ˆy i l2 )α + (y i l1 )α) 2 − (ν i 0 ) 2 : C                                                                                                                     |
| 30:             | // Layernorm                                                                                                                                                                          |
| 31:             | x l i := (ˆy i l2 + y i l1 − ν i1)/ 0 p var0 i : H(n)                                                                                                                                 |
| 32:             | end for                                                                                                                                                                               |
| 33: end for     |                                                                                                                                                                                       |
|                 | Output: \$( v ^ \top x _ 1 ^ L / \sqrt { n } , \dots , v ^ \top x _ t ^ L / \sqrt { n } )\$                                                                                           |

**Setup** assume for all  $\alpha, \beta \in [n]$ ,

|       | • \$W _ { \alpha \beta } ^ { L 1 } , W _ { \alpha \beta } ^ { l 2 } \sim \mathcal { N } ( 0 , \sigma _ { w } ^ 2 / n )\$ for all \$l \geq 1\$ • \$U _ { \alpha \beta } ^ l \sim \mathcal { N } ( 0 , \sigma _ u ^ 2 / n )\$ for all \$l \geq 2\$ and \$U _ { \alpha \beta } ^ 1 \sim \mathcal { N } ( 0 , \sigma _ u ^ 2 / m )\$ • b l1 α , bl2 α ∼ N (0, σ2 b ) for all l. • vα ∼ N (0, σ2 v ) |
|-------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D.3.1 | Expressing the Composition of Attention, Skip Connection, and Layernorm via Nonlin+ and Moment                                                                                                                                                                                                                                                                                                  |

**Program 10** captures the computation of this transformer on an input sequence. Let us explain how **Eq. (42)** is expressed in **Program 10**. Throughout the below, we will use the easy observation that  $\mu(g) = 0$  for all G-vars  $g$ . For any layer  $l$ , we proceed as follows.

<!-- page 49 -->

<span id="page-48-2"></span>**Attention Weights** First,  $c_{ij}$  in Line 10 represents a pre-SoftMax logit for the attention weights.

## They are introduced via Moment by

$$c_{ij} := \frac{1}{n} \sum_{\alpha=1}^n \varphi^{c_{ij}}((k_i^l)_{\alpha}, (k_j^l)_{\alpha}), \quad \text{where } \varphi^{c_{ij}}(z_1, z_2) = z_1 z_2.$$
This implies

$$\dot{c}_{ij} = \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} Z^{k_i^l} Z^{k_j^l} = \Sigma(k_i^l, k_j^l), \quad (44)$$

where we used  $\mu(g) = 0$  for all G-vars  $g$ .

<span id="page-48-0"></span>**Layernorm Mean and Variance** Next,  $\nu_i$  in [Line 15](#) and  $var_i$  in [Line 17](#) represent the mean and variance of the post-attention embedding of the  $i$ th token. They are introduced via [Moment](#) by

$$\nu_i := \frac{1}{n} \sum_{s=1}^n \varphi^{\nu_i} ((k_1^l)_\alpha, \dots, (k_t^l)_\alpha; c_{i1}, \dots, c_{ii})$$

where

$$var_i := \frac{1}{n} \sum_{\alpha=1}^n \varphi^{var_i}((k_1^l)_{\alpha}, \dots, (k_t^l)_{\alpha}; c_{i1}, \dots, c_{ii}, \nu_i)$$
where

$$\varphi^{\nu_i}(z_1, \dots, z_t; \theta_1, \dots, \theta_i) \stackrel{\text{def}}{=} z_i + \sum_{j=1}^t a_j z_j,$$
where  $(a_1, \dots, a_t) = \text{SoftMax}(\theta_1, \dots, \theta_i, -\infty, \dots, -\infty),$  (45)

and similarly,

$$\varphi^{var_i}(z_1, \dots, z_t; \theta_1, \dots, \theta_i, \nu) \stackrel{\text{def}}{=} (z_i + \sum_{j=1}^t a_j z_j)^2 - \nu^2,$$
where  $(a_1, \dots, a_t)$  are as in Eq. (45).

Note that both  $\varphi^{\nu_i}$  and  $\varphi^{var_i}$  are pseudo-Lipschitz in both their inputs and parameters jointly, so that they are parameter-controlled by [Example C.2](#).

Their limit parameters can be computed as

$$\begin{aligned}\dot{\nu}_i &= \mu(k_i^l) + \sum_{j=1}^t \dot{a}_j \mu(k_j^l) = 0 \\ \text{where } (\dot{a}_1, \dots, \dot{a}_t) &= \text{SoftMax}(\hat{\theta}_1, \dots, \hat{\theta}_i, -\infty, \dots, -\infty), \\ \text{since } \mu &= 0 \text{ identically, and} \\ v\dot{a}r_i &= \Sigma(k_i^l, k_i^l) + 2 \sum_j \dot{a}_j \Sigma(k_i^l, k_j^l) + \sum_j \dot{a}_j \dot{a}_{j'} \Sigma(k_j^l, k_{j'}^l) \end{aligned} \quad (47)$$

with  $\hat{a}_j$  same as in Eq. (46).

<span id="page-48-1"></span>**Putting Them All Together** Finally,  $h_i^l$  in **Line 19** represents the post-layernorm activations and is introduced via **Nonlin<sup>+</sup>** by

$$h_i^l := \varphi^{h_i^l}(k_1^l, \dots, k_t^l; c_{i1}, \dots, c_{ii}, \nu_i, var_i)$$
where

$$\varphi^{h_i!}(z_1, \dots, z_t; \theta_1, \dots, \theta_i, \nu, var) := (z_i + \sum_{j=1}^i a_j z_j - \nu) / \sqrt{var} \quad (48)$$
where  $(a_1, \dots, a_t)$  are as in Eq. (45).

If  $v\hat{a}r_i > 0$ , then one can show that  $\varphi^{h_i^l}$  is parameter-controlled at  $(\hat{c}_{i1}, \dots, \hat{c}_{ii}, \hat{v}_i, v\hat{a}r_i)$  via the same reasoning as in **Appendix D**. When is  $v\hat{a}r_i > 0$ ? From **Eq. (47)**, because the  $a_i$  are all nonnegative,  $v\hat{a}r_i = 0$  implies that  $\Sigma(k_i^l, k_i^l) = 0$ . This is impossible if all of the input tokens  $x_i$  are nonzero and the weight variances satisfy  $\sigma_w, \sigma_u > 0$ , as one can easily see.

<!-- page 50 -->

## D.3.2 Computing the GP Kernel

By [Corollary C.13](#), the output vector converges in distribution to  $\mathcal{N}(0, K)$ , where  $K \in \mathbb{R}^{t \times t}$ , and

$$K_{ij} = \sigma_v^2 \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \varphi^{x_i^L}(Z; \hat{\Theta}^{x_i^L}) \varphi^{x_j^L}(Z; \hat{\Theta}^{x_j^L}).$$
Here Θx i = {ν L i 0 , var0 i } as given in Lines 28 and 29, and

Simultaneously,

<span id="page-49-1"></span>
$$\varphi^{x_i^L}(Z; \nu, var) = (Z^{\hat{y}_i^{L2}} + Z^{y_i^{11}} - \nu) / \sqrt{var}.$$
$$\hat{\nu}'_i = \mathbb{E}_Z Z^{\hat{y}_i^{L2}} + Z^{y_i^{L1}}, \quad var_i' = \mathbb{E}_Z (Z^{\hat{y}_i^{L2}} + Z^{y_i^{L1}})^2 - (\hat{\nu}'_i)^2.$$

Thus, to compute  $K$ , it suffices to compute the restriction  $\Sigma|_{y_1^{L^1}, \dots, y_t^{L^1}, \hat{y}_1^{L^2}, \dots, \hat{y}_t^{L^2}}$ , from which  $K$  can be computed by the equations above.

However, notice that by the “otherwise” case Eq. (37),  $\Sigma(h_i^{L2}, h_i^{L1}) = 0$  because  $\hat{h}_i^{L2}$  and  $h_i^{L1}$  are introduced by MatMul with different A-vars, and consequently  $\Sigma(\hat{h}_i^{L2}, h_i^{L1}) = \Sigma(h_i^{L2}, h_i^{L1}) + \Sigma(b^{L2}, h_i^{L1}) = 0$ . Therefore, we only need to compute  $\Sigma|_{y_1^{L1}, \dots, y_t^{L1}}$  and  $\Sigma|_{\hat{y}_1^{L2}, \dots, \hat{y}_t^{L2}}$  separately. Then  $K$  is given by

$$K = \sigma_v^2 D^{-1/2} (\Sigma|_{y_1^{L1}, \dots, y_t^{L1}} + \Sigma|_{\hat{y}_1^{L2}, \dots, \hat{y}_t^{L2}}) D^{-1/2}, \quad (49)$$
where  $D$  is the diagonal matrix with diagonal equal to the diagonal of  $\sum_{|y_1^{L1}, \dots, y_t^{L1}} + \sum_{|\hat{y}_1^{L2}, \dots, \hat{y}_t^{L2}}$ .

## D.3.3 Computing Σ

Let

$$\Sigma^{\hat{y}^{l2}} \stackrel{\text{def}}{=} \Sigma|_{{\hat{y}}_1^{l2}, \dots, {\hat{y}}_t^{l2}}, \quad \Sigma^{y^{l1}} \stackrel{\text{def}}{=} \Sigma|_{y_1^{l1}, \dots, y_t^{l1}}, \quad \Sigma^{k^l} \stackrel{\text{def}}{=} \Sigma|_{k_1^l, \dots, k_t^l}$$
resp. be the restriction of  $\Sigma$  to  $\{{\hat{y}}_i^{l2}\}_i$ ,  $\{y_i^{l1}\}_i$ , and  $\{{\hat{k}}_i^l\}_i$ . As explained above, the kernel of the Gaussian process underlying the output vector  $(v^\top x_1^L / \sqrt{n}, \dots, v^\top x_t^L / \sqrt{n})$  can be computed from  $\Sigma^{\hat{y}^{L2}}$ .

In this section, we shall describe equations tying together  $\Sigma^{\hat{y}^{l2}}$ ,  $\Sigma^{y^{l1}}$ ,  $\Sigma^{k^l}$  that will allow us to compute  $\Sigma^{\hat{y}^{L2}}$  recursively.

**Computing  $\Sigma^{y^{l1}}$  from  $\Sigma^{k^l}$ .** The G-var  $y_i^{l1}$  is introduced as  $y_i^{l1} := W^{l1} h_i^l$ . Then given Eq. (48), we have, for any  $i, i' \in [t]$ ,

$$\Sigma(y_i^{l1}, y_{i'}^{l1}) = \frac{\sigma_w^2}{\sqrt{v\hat{a}r_i v\hat{a}r'_{i'}}} \left( \Sigma(k_i^l, k_{i'}^l) + \sum_j \hat{a}_j^i \Sigma(k_j^l, k_{i'}^l) + \sum_{j'} \hat{a}_{j'}^{i'} \Sigma(k_i^l, k_{j'}^l) + \sum_{j, j'} \hat{a}_j^i \hat{a}_{j'}^{i'} \Sigma(k_j^l, k_{j'}^l) \right), \quad (50)$$

<span id="page-49-0"></span>
$$\begin{aligned} (\hat{a}_1^i, \dots, \hat{a}_t^i) &= \text{SoftMax}(\hat{c}_{i1}, \dots, \hat{c}_{ii}, -\infty, \dots, -\infty) \\ &= \text{SoftMax}(\Sigma(k_i^l, k_1^l), \dots, \Sigma(k_i^l, k_i^l), -\infty, \dots, -\infty) \end{aligned}$$

by Eq. (44), and likewise for  $i'$ . This reduces computing  $\Sigma^{y^{l1}}$  to computing  $\Sigma^{k^l}$ .

<span id="page-49-2"></span>**Computing  $\Sigma^{y^{l2}}$  from  $\Sigma^{y^{l1}}$ .** By some simple calculations in the vein of [Appendix B.1.2](#), we can also see

$$\Sigma^{y^{l2}} = \sigma_w^2 \text{V}_{\text{ReLU}} \left( \Sigma^{y^{l1}} + \sigma_b^2 \right) + \sigma_b^2. \quad (51)$$

<!-- page 51 -->

**Computing  $\Sigma^{k^{l+1}}$  from  $\Sigma^{\hat{y}^{l2}}$ .** Finally, following the same reasoning as in [Appendix D.1](#), we get

$$\dot{\nu}'_i = 0, \quad v\dot{a}r'_i = \Sigma(\hat{y}_i^{l2}, \hat{y}_i^{l2}) + \Sigma(y_i^{l1}, y_i^{l1}),$$

 $\varphi^{x_i^l}$  is parameter-controlled at  $\hat{\Theta}^{x_i^l}$  as long as  $\text{var}'_i' > 0$ , and

<span id="page-50-0"></span>
$$\Sigma^{k^{l+1}} = \sigma_u^2 D^{-1/2} (\Sigma^{\hat{y}^{l2}} + \Sigma^{y^{l1}}) D^{-1/2} \quad (52)$$

where  $D = \text{Diag}(\Sigma^{\hat{y}^{l2}} + \Sigma^{y^{l1}})$ .

Putting them all together, Eqs. (50) to (52) along with Eq. (49) yield the complete set of equations to compute the GP kernel of a transformer.

## D.3.4 Vectorized Implementation: Single Sequence

Eqs. (49), (51) and (52) are already in vectorized forms. The following equation expresses Eq. (50) in a vectorized form as well:

$$\Sigma^{y^l} = \sigma_w^2 D^{-1/2} (I + \Delta) \Sigma^{k^l} (I + \Delta)^\top D^{-1/2}$$

where

- •  $\Delta = \text{SoftMax}(\text{Mask}(\Sigma^{k^l}))$ , with  $\text{SoftMax}$  applied to each row, and  $\text{Mask}(\Sigma^{k^l})$  is the same as  $\Sigma^{k^l}$ , except that its upper triangular portion (above the diagonal) is all set to  $-\infty$ , and
- •  $D$  is the diagonal matrix with diagonal equal to the diagonal of  $(I + \Delta)\Sigma^{k^l}(I + \Delta)^\top$ .

Here,  $\Delta$  is the attention weights, masked so that a token's embedding cannot depend on those of future tokens. The identity matrix  $I$  appears due to the skip connection. And the multiplication by  $D^{-1/2}$  is as result of layernorm.

## D.3.5 Vectorized Implementation: Double Sequence

**Program 10** only expresses the computation of a transformer on a single sequence. In general, the GP kernel will also have covariances between the embeddings of tokens of one sequence and those of tokens of another sequence. One can derive the computation of these covariances just as we did above for a single sequence. Below, we will just summarize the vectorized implementation for computing the joint kernel over multiple input sequences. One should think of  $\mathbf{\Sigma}^l$  below as the tensor of  $\mathbf{\Sigma}^{k^l}$  over every pair of sequences, and one should think of  $\hat{\mathbf{\Sigma}}^l$  as the same for  $\mathbf{\Sigma}^{y^l}$ .

<!-- page 52 -->

## Computing Transformer Kernel

Suppose we have  $p$  input sequences  $\{(x_{1a}, \dots, x_{ta})\}_{a=1}^p$ , each with  $t$  tokens. Suppose each sequence is processed by a transformer as in [Program 10](#), and the transformer's parameters are sampled with nonzero variances as follows.

- •  $W_{\alpha\beta}^{l1}, W_{\alpha\beta}^{l2} \sim \mathcal{N}(0, \sigma_w^2/n)$  for all  $l \geq 1$
- •  $U_{\alpha\beta}^l \sim \mathcal{N}(0, \sigma_u^2/n)$  for all  $l \geq 2$  and  $U_{\alpha\beta}^1 \sim \mathcal{N}(0, \sigma_u^2/m)$
- •  $b_{\alpha}^1, b_{\alpha}^2 \sim \mathcal{N}(0, \sigma_b^2)$  for all  $l$ .
- •  $v_{\alpha} \sim \mathcal{N}(0, \sigma_v^2)$

Then the transformer's outputs, one scalar for each input token, converge in distribution to a Gaussian  $\mathcal{N}(0, K)$  where  $K \in \mathbb{R}^{pt \times pt}$  can be computed as follows:

1. 1. Initialize  $\Sigma^0 \in \mathbb{R}^{t \times p \times t \times p}$  by  $\Sigma_{iajb}^0 \leftarrow \sigma_u^2 x_{ia}^\top x_{jb} / m$  for all  $a, b \in [p]$  and  $i, j \in [t]$ .

1. 2. For  $l = 1, \dots, L$ , do
   1. (a) For  $a = 1, \dots, p$ , do
      1. i.  $\Sigma^{l-1,a} \leftarrow \Sigma_{\bullet a \bullet a}^{l-1}$  be the  $a$ th “diagonal block”
      2. ii.  $\Delta^{la} \leftarrow \text{SoftMax}(\text{Mask}(\Sigma^{l-1,a}))$ , where Mask replaces the upper triangular portion (above the diagonal) with  $-\infty$ , and SoftMax is applied row-wise.
   2. (b)  $\Delta^l \leftarrow$  block diagonal matrix with  $\Delta^{l1}, \dots, \Delta^{lp}$  as blocks.
   3. (c) *// below, we treat each tensor as a  $(pt \times pt)$  matrix.*
   4. (d)  $\hat{\Sigma}^l \leftarrow (I + \Delta^l) \Sigma^{l-1} (I + \Delta^l)^\top$
   5. (e)  $\hat{\Sigma}^l \leftarrow \sigma_w^2 D^{-1/2} \hat{\Sigma}^l D^{-1/2}$ , where  $D = \text{Diag}(\Sigma^l)$
   6. (f)  $\Sigma^l \leftarrow \sigma_w^2 V_{\text{ReLU}}(\hat{\Sigma}^l + \sigma_b^2) + \sigma_b^2$
   7. (g)  $\Sigma^l \leftarrow \sigma_u^2 D^{-1/2} (\Sigma^l + \hat{\Sigma}^l) D^{-1/2}$ , where  $D = \text{Diag}(\Sigma^l + \hat{\Sigma}^l)$
2. 3. Return  $\frac{\sigma_u^2}{\sigma_w^2} \Sigma^L$

See our repo github.com/thegregyang/GP4A for an implementation of this algorithm.

<span id="page-51-0"></span>

## E Different Versions of Tensor Programs

<span id="page-51-3"></span><span id="page-51-2"></span>**Definition E.1.** A NETSOR<sup>−</sup> program is a NETSOR program without the **LinComb** rule.

*Remark E.2.* Any NETSOR program is semantically identical to a NETSOR<sup>−</sup> program, by absorbing any usage of **LinComb** into a downstream nonlinearity (e.g., if  $g := g^1 + g^2$ , and  $h := \phi(g)$ , write  $h := \phi(g^1 + g^2)$  directly as an application of **Nonlin**), or if there is no downstream nonlinearity, treat it as an application of **Nonlin**. Because **LinComb** allows one to express certain gadgets such as skip connection and convolutions more easily, we chose to present NETSOR as the canonical version of Tensor Program here. See **Appendix J** for a formal specification of NETSOR<sup>−</sup>.

<span id="page-51-1"></span>By the remark above, the following NETSOR<sup>-</sup> Master Theorem is equivalent to [Theorem 5.4](#).

**Theorem E.3** (NETSOR<sup>-</sup> Master Theorem). *Fix any NETSOR<sup>-</sup> program satisfying [Assumption 5.1](#) and with all nonlinearities controlled. If  $g^1, \dots, g^M$  are all of the  $G$ -vars (including all input  $G$ -vars), then for any controlled  $\psi : \mathbb{R}^M \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,*

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_{\alpha}^1, \dots, g_{\alpha}^M) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z) = \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z^{g^1}, \dots, Z^{g^M}),$$
where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z = (Z^{g^1}, \dots, Z^{g^M}) \in \mathbb{R}^M$ , and  $\mu = \{\mu(g^i)\}_{i=1}^M \in \mathbb{R}^M$  and  $\Sigma = \{\Sigma(g^i, g^j)\}_{i,j=1}^M \in \mathbb{R}^{M \times M}$  are given in *Eq. (2)* (note that the cases involving **LinComb** in *Eq. (2)* are now vacuous in this setting with  $\text{NETSOR}^-$  program). See *Fig. 1* for an illustration.

To prove **Theorem 5.4**, we will in fact prove **Theorem E.3**; see **Appendix H**.

<!-- page 53 -->

**Definition E.4.** A NETSOR $\circ$  program (pronounced “Net-Sor-O”) is a NETSOR program but where **Nonlin** rules allow nonlinearities  $\phi$  to take H-vars. NETSOR $\circ$  programs are thus a superset of NETSOR programs. Similarly, a NETSOR $\circ^+$  (pronounced “Net-Sor-O-Plus”) program is a NETSOR $^+$  program but where **Nonlin $^+$**  rules allow nonlinearities  $\phi$  to take H-vars.

<span id="page-52-0"></span>*Remark E.5.* Any NETSOR $\circ$  program is semantically identical to a NETSOR program: If  $g := Wh$  is any application of **MatMul**, we can rewrite  $h$  as a function of G-vars only by unwinding its definition recursively (e.g., if  $h := \phi(h^1, g)$  and  $h^1 := \psi(g^1, g^2)$ , then we can write directly  $h := \phi(\psi(g^1, g^2), g)$  using a single application of **Nonlin** in G-vars). Likewise, any NETSOR $\circ^+$  program can be rewritten as a NETSOR $^+$  program without losing any information.

NETSOR $\circ$  programs can be more concise than NETSOR programs by reusing H-vars more efficiently; see **Program 11** for GRU expressed in NETSOR $\circ$ , and compare to **Program 5**. However, the Master Theorem is more complicated to state, and the task of unwinding the nonlinearity just shifts from the program to the scaling limit computation stage; see **Eq. (53)** below. This is why we did not present NETSOR $\circ$  as the canonical version of Tensor Programs.

<span id="page-52-1"></span>**Definition E.6.** Fix a NETSOR $\circ$  program. For any H-var  $h$ , let  $\varphi^h$  be the unwinded nonlinearity expressing  $h$  as a function of only G-vars, as described in **Remark E.5**, i.e.  $h = \varphi^h(g^1, \dots, g^M)$ . For example, if  $h := \phi(h^1, g^3)$  and  $h^1 := \psi(g^1, g^2)$ , then  $h = \phi(\psi(g^1, g^2), g^3)$  and  $\varphi^h = \phi(\psi(-, -), -)$ .

Similarly, in a NETSOR $\circ^+$  program, if  $h$  is an H-var, let  $\varphi^h$  be the unwinded nonlinearity (possibly with parameters) expressing  $h$  as a function only G-vars,  $h = \varphi^h(g^1, \dots, g^M; \Theta)$ .

For example, if  $h := \phi(h^1, g^3; \theta_2)$  and  $h^1 := \psi(g^1, g^2; \theta_1)$ , then  $h = \phi(\psi(g^1, g^2; \theta_1), g^3; \theta_2)$  and  $\varphi^h(-, -, -; \theta_1, \theta_2) = \phi(\psi(-, -; \theta_1), -; \theta_2)$ .

Note that this  $\varphi^h$  notation is consistent with the semantics of the same notation defined in **Definition C.10**, where there is nothing to unwind.

The extended mean and covariance  $\mu$  and  $\Sigma$  can still be computed as before in a NETSOR $\circ$  program. The only difference is that we are using the unwinded nonlinearities  $\varphi^h$  instead.

$$\begin{aligned} \mu(g) &= \begin{cases} \mu^{\text{in}}(g) & \text{if } g \text{ is input} \\ \sum_i a_i \mu(y^i) & \text{if } g = \sum_i a_i y^i, \text{ introduced by **LinComb**,} \\ 0 & \text{otherwise} \end{cases} \\ \Sigma(g, g') &= \begin{cases} \Sigma^{\text{in}}(g, g') & \text{if } g, g' \text{ are inputs} \\ \sum_i a_i \Sigma(y^i, g') & \text{if } g = \sum_i a_i y^i, \text{ introduced by **LinComb**} \\ \sum_i a_i \Sigma(g, y^i) & \text{if } g' = \sum_i a_i y^i, \text{ introduced by **LinComb**} \\ \sigma_W^2 \mathbb{E}_Z \varphi^h(Z) \varphi^{h'}(Z) & \text{if } g = Wh, g' = Wh', \text{ introduced by **MatMul** w/ same A-var } W \\ 0 & \text{otherwise} \end{cases} \end{aligned} \quad (53)$$

where  $\varphi^h$  and  $\varphi^{h'}$  is as defined in **Definition E.6** and  $Z \sim \mathcal{N}(\mu, \Sigma)$ .

**Theorem E.7** (NETSOR $\circ$  Master Theorem). *Fix any NETSOR $\circ$  program satisfying **Assumption 5.1** and with all unwinded nonlinearities  $\varphi^h$  controlled, for all H-vars  $h$ . If  $g^1, \dots, g^M$  are all of the G-vars (including all input G-vars), then for any controlled  $\psi : \mathbb{R}^M \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,*

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^M) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z) = \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z^{g^1}, \dots, Z^{g^M}),$$

where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z = (Z^{g^1}, \dots, Z^{g^M}) \in \mathbb{R}^M$ , and  $\mu = \{\mu(g^i)\}_{i=1}^M \in \mathbb{R}^M$  and  $\Sigma = \{\Sigma(g^i, g^j)\}_{i, j=1}^M \in \mathbb{R}^{M \times M}$  are given in **Eq. (53)**. See **Fig. 1** for an illustration.

<span id="page-52-2"></span>**Theorem E.8.** *Fix any NETSOR $\circ^+$  program satisfying **Assumption 5.1** and **Assumption C.3**. Suppose for each parametrized unwinded nonlinearity  $\varphi^h(-; \Theta)$ , the parameters  $\Theta$  are instantiated with random variables that converge almost surely to some deterministic vector  $\hat{\Theta}$  as  $n \rightarrow \infty$ , and assume  $\varphi^h$  is parameter-controlled at  $\hat{\Theta}$ . If  $g^1, \dots, g^M$  are all of the G-vars (including all input G-vars), then for any  $l$ , for any random vector  $\Theta \in \mathbb{R}^l$  that converges almost surely to a deterministic vector*

<!-- page 54 -->

<span id="page-53-0"></span>

---

**NETSORo program 11 GRU, with Gating Function  $\sigma$  and Activation Function  $\phi$** 

// Embeddings of input sequence

**Input:**  $U_z x^1, \dots, U_z x^t : \mathbf{G}(n)$ 

**Input:**  $U_r x^1, \dots, U_r x^t : \mathbf{G}(n)$ 

**Input:**  $U_h x^1, \dots, U_h x^t : \mathbf{G}(n)$ 

// Parameters

**Input:**  $W_z, W_r, W_h : \mathbf{A}(n, n)$ 

**Input:**  $b_z, b_r, b_h : \mathbf{G}(n)$ 

// Initial GRU state

**Input:**  $h^0 : \mathbf{G}(n)$ 

// Readout layer

**Input:**  $v : \mathbf{G}(n)$ 

// Time step 1

 $h_z^1 := W_z h^0 : \mathbf{G}(n)$ 

 $\tilde{z}^1 := h_z^1 + U_z x^1 + b_z : \mathbf{G}(n)$ 

 $h_r^1 := W_r h^0 : \mathbf{G}(n)$ 

 $\tilde{r}^1 := h_r^1 + U_r x^1 + b_r : \mathbf{G}(n)$ 

//  $\sigma$  is gating function, typically sigmoid; applying *Nonlin*

 $\hat{h}^0 := h^0 \odot \sigma(\tilde{r}^1) : \mathbf{H}(n)$ 

 $h_h^1 := W_h \hat{h}^0 : \mathbf{G}(n)$ 

 $\tilde{h}^1 := h_h^1 + U_h x^1 + b_h : \mathbf{G}(n)$ 

// Apply *Nonlin*

//  $\phi$  is activation function, typically tanh

 $h^1 := (1 - \sigma(\tilde{z}^1)) \odot h^0 + \sigma(\tilde{z}^1) \odot \phi(\tilde{h}^1) : \mathbf{H}(n)$ 

// Time step 2

 $h_z^2 := W_z h^1 : \mathbf{G}(n)$ 

 $\tilde{z}^2 := h_z^2 + U_z x^2 + b_z : \mathbf{G}(n)$ 

 $h_r^2 := W_r h^1 : \mathbf{G}(n)$ 

 $\tilde{r}^2 := h_r^2 + U_r x^2 + b_r : \mathbf{G}(n)$ 

// No longer need to unwind  $h^1$  as in *Program 5*

 $\hat{h}^1 = \sigma(\tilde{r}^1) \odot h^1 : \mathbf{H}(n)$ 

 $h_h^2 := W_h \hat{h}^1 : \mathbf{G}(n)$ 

 $\tilde{h}^2 := h_h^2 + U_h x^2 + b_h : \mathbf{G}(n)$ 

// No longer need to unwind  $h^1$  as in *Program 5*

 $h^2 := (1 - \sigma(\tilde{z}^2)) \odot h^1 + \sigma(\tilde{z}^2) \odot \phi(\tilde{h}^2) : \mathbf{H}(n)$ 

// Time step 3

$$h^t := (1 - \sigma(\tilde{z}^t)) \odot h^{t-1} + \sigma(\tilde{z}^t) \odot \phi(\tilde{h}^t) : \mathbf{H}(n)$$
**Output:**  $(v^\top h^1 / \sqrt{n}, \dots, v^\top h^t / \sqrt{n})$ 

// Time step t // Define z˜ t , r˜ t , h˜t just like above // No longer need to unwind ht − 1 as in Program 5

 $\hat{\Theta}$ , as  $n \rightarrow \infty$ , and for any  $\psi : \mathbb{R}^M \times \mathbb{R}^l \rightarrow \mathbb{R}$  parameter-controlled at  $\hat{\Theta}$ ,

n 1 α=1 Xn ψ(g 1 α, . . . , gM α ; Θ) a.s. −−→ E Z∼N(µ,Σ) ψ(Z; Θ) ˚ ,

where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z \in \mathbb{R}^M$ , and  $\mu \in \mathbb{R}^M$  and  $\Sigma \in \mathbb{R}^{M \times M}$  are given in Eq. (53), calculated by replacing each parametrized unwinded nonlinearity  $\varphi(-; \Theta)$  with parameter-less nonlinearity  $\varphi(-; \hat{\Theta})$ .

<!-- page 55 -->

<span id="page-54-0"></span>

## F Programs with Variable Dimensions

**Notation** In this section, we let  $\dim(x)$  denote the dimension of an H-var  $x$ .

Before this section, we have mostly assumed that all dimensions in a NETSOR (or NETSOR<sup>+</sup>) program are equal. This is not necessary, and was done only to more quickly present the main ideas of this work. In general, we can allow the H-vars in a program to vary in dimension, subject to the obvious dimensionality constraints imposed by the different rules:

<span id="page-54-2"></span>
$$\begin{cases} \text{If } y := \sum_{i=1}^k a_i x^i \text{ or } y := \phi(x^1, \dots, x^k), \text{ then the } \dim(y) = \dim(x^i) \text{ for each } i. \\ \text{If } y := Wx \text{ and } y' := Wx', \text{ then } \dim(x) = \dim(x') \text{ and } \dim(y) = \dim(y'). \end{cases} \quad (54)$$

**Definition F.1.** Given an equivalence relation  $\simeq$  on the input G-vars of a program, we extend this to an equivalence relation on all H-vars of the program by

$$h \equiv h' \iff h \simeq h' \text{ OR } h \text{ and } h' \text{ are constrained to have the same dimension by (54).} \quad (55)$$

We call any such equivalence class a *Common Dimension Class*, or CDC.

Intuitively, the dimensions of H-vars in each CDC are all the same, and this common dimension is allowed to vary between CDCs.

*Example F.2.* In [Program 1](#), the CDCs are  $\{W^1x, b^1, h^1, x^1\}$  and  $\{b^2, v, \tilde{h}^2, h^2, x^2\}$ . In [Program 2](#), all G-vars are in the same CDC, and given the body of the program, this is the only way to partition the H-vars into CDCs, because the reuse of  $W$  across time step ties all H-var dimensions to be equal.

<span id="page-54-3"></span>**Assumption F.3.** Fix a NETSOR program with some equivalence relation on the input G-vars, and thus with induced CDCs over its H-vars. Assume the dimensions in each CDC are the same, but the dimensions of different CDCs can vary. Suppose for each A-var  $W : A(m', m)$ , we sample  $W_{\alpha\beta} \sim \mathcal{N}(\sigma_W^2/m)$  for some  $\sigma_W^2 > 0$ . Suppose further for each CDC  $\mathcal{C}$  with dimension  $n$ , for each  $\alpha \in [n]$ , we sample, i.i.d.,  $\{x_\alpha : x \in \mathcal{C} \text{ and } x \text{ is input G-var}\} \sim \mathcal{N}(\mu^C, \Sigma^C)$  for some mean  $\mu^C$  and covariance  $\Sigma^C$  over input G-vars in  $\mathcal{C}$ .

Then the following result is an easy extension of [Theorem 5.4](#).

<span id="page-54-1"></span>**Theorem F.4** (NETSOR Master Theorem; Variable Dimensions). Fix any NETSOR program satisfying [Assumption F.3](#) and with all nonlinearities controlled. For any CDC  $\mathcal{C}$ , if  $g^1, \dots, g^M$  are all of the G-vars (including all input G-vars) in  $\mathcal{C}$ , then for any controlled  $\psi : \mathbb{R}^M \rightarrow \mathbb{R}$ , as all dimensions in the program tend to infinity (not just the dimension of  $\mathcal{C}$ ) <sup>13</sup>,

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^M) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu^C, \Sigma^C)} \psi(Z) = \mathbb{E}_{Z \sim \mathcal{N}(\mu^C, \Sigma^C)} \psi(Z^{g^1}, \dots, Z^{g^M}),$$

where  $\xrightarrow{\text{a.s.}}$  means almost sure convergence,  $Z = (Z^{g^1}, \dots, Z^{g^M}) \in \mathbb{R}^M$ , and  $\mu^C = \{\mu^C(g^i)\}_{i=1}^M \in \mathbb{R}^M$  and  $\Sigma^C = \{\Sigma^C(g^i, g^j)\}_{i,j=1}^M \in \mathbb{R}^{M \times M}$  are given in [Eq. \(56\)](#). See [Fig. 1](#) for an illustration.

<span id="page-54-5"></span>**Definition F.5.** For any CDC  $\mathcal{C}$  and G-vars  $g, g'$  in  $\mathcal{C}$ , define recursively

$$\begin{aligned} \mu^C(g) &= \begin{cases} \mu^C(g) & \text{if } g \text{ is input} \\ \sum_i a_i \mu^C(y^i) & \text{if } g = \sum_i a_i y^i, \text{ introduced by } \text{LinComb}, \\ 0 & \text{otherwise} \end{cases}, \\ \Sigma^C(g, g') &= \begin{cases} \Sigma^C(g, g') & \text{if } g, g' \text{ are inputs} \\ \sum_i a_i \Sigma^C(y^i, g') & \text{if } g = \sum_i a_i y^i, \text{ introduced by } \text{LinComb} \\ \sum_i a_i \Sigma^C(g, y^i) & \text{if } g' = \sum_i a_i y^i, \text{ introduced by } \text{LinComb} \\ \sigma_W^2 \mathbb{E}_Z \varphi^h(Z) \varphi^{h'}(Z) & \text{if } g = Wh, g' = Wh', \text{ introduced by } \text{MatMul} \text{ w/ same A-var } W \\ 0 & \text{otherwise} \end{cases} \end{aligned} \quad (56)$$

where  $Z \sim \mathcal{N}(\mu^{C'}, \Sigma^{C'})$  with  $C'$  denoting the CDC of  $h$  and  $h'$ .

Essentially the same proof of [Theorem 5.4](#) goes through for [Theorem F.4](#), by noting that this proof only requires the minimum of all dimensions to go to infinity.

<span id="page-54-4"></span>

<sup>13</sup>Note that we do not require the dimensions of different CDCs to have a convergent, finite but nonzero, ratio

<!-- page 56 -->

## G Theoretical Tools

In this section, we list a series of theoretical tools needed to prove the Master Theorems.

### G.1 Probability Facts

**Notations** Given two random variables  $X, Y$ , and a  $\sigma$ -algebra  $\mathcal{A}$ , the notation  $X \stackrel{d}{=} \mathcal{A} Y$  means that for any integrable function  $\phi$  and for any random variable  $Z$  measurable on  $\mathcal{A}$ ,  $\mathbb{E} \phi(X)Z = \mathbb{E} \phi(Y)Z$ . We say that  $X$  is distributed as (or is equal in distribution to)  $Y$  conditional on  $\mathcal{A}$ . In case  $\mathcal{A}$  is the trivial  $\sigma$ -algebra, we just write  $X \stackrel{d}{\rightarrow} Y$  (resp.  $X \xrightarrow{\text{a.s.}} Y$ ) means  $X$  converges to  $Y$  in distribution (resp. almost surely).

<span id="page-55-2"></span>**Lemma G.1.** *Let  $\{X_n\}_{n \geq 1}$  be a sequence of random variables with zero mean. If for some  $p \in \mathbb{N}$  and for all  $n$ ,  $\mathbb{E} X_n^{2p} \leq cn^{-1-\rho}$ , for some  $\rho > 0$ , then  $X_n \rightarrow 0$  almost surely.*

*Proof.* By Markov's inequality, for any  $\epsilon > 0$ ,

$$\Pr(|X_n| > \epsilon) = \Pr(X_n^{2p} > \epsilon^{2p}) \leq \mathbb{E} X_n^{2p} / \epsilon^{2p} \leq cn^{-1-\rho} / \epsilon^{2p}$$

$$\sum_n \Pr(|X_n| > \epsilon) \leq \sum_n cn^{-1-\rho} / \epsilon^{2p} < \infty.$$

By Borel-Cantelli Lemma, almost surely,  $|X_n| \leq \epsilon$  for all large  $n$ . Then, if we pick a sequence  $\{\epsilon_k > 0\}_k$  converging to 0, we have that, almost surely, for each  $k$ ,  $|X_n| \leq \epsilon_k$  for large enough  $n -$  i.e. almost surely,  $X_n \rightarrow 0$ .  $\square$ 

The following is a standard fact about multivariate Gaussian conditioning

<span id="page-55-1"></span>**Proposition G.2.** *Suppose  $\mathbb{R}^{n_1+n_2} \ni x \sim \mathcal{N}(\mu, K)$ , where we partition  $x = (x_1, x_2) \in \mathbb{R}^{n_1} \times \mathbb{R}^{n_2}$ ,  $\mu = (\mu_1, \mu_2) \in \mathbb{R}^{n_1} \times \mathbb{R}^{n_2}$ , and  $K = \begin{pmatrix} K_{11} & K_{12} \\ K_{21} & K_{22} \end{pmatrix}$ . Then  $x_1 \stackrel{d}{=} x_2 \mathcal{N}(\mu|_{x_2}, K|_{x_2})$  where*

$$\mu|_{x_2} = \mu_1 - K_{12}K_{22}^+(x_2 - \mu_2)$$

$$K|_{x_2} = K_{11} - K_{12}K_{22}^+K_{21}.$$

<span id="page-55-3"></span>**Lemma G.3** (Stein's lemma). *For jointly Gaussian random variables  $Z_1, Z_2$  with zero mean, and any function  $\phi : \mathbb{R} \rightarrow \mathbb{R}$  where  $\mathbb{E} \phi'(Z_1)$  and  $\mathbb{E} Z_1 \phi(Z_2)$  exists, we have*

$$\mathbb{E} Z_1 \phi(Z_2) = \text{Cov}(Z_1, Z_2) \mathbb{E} \phi'(Z_2).$$

<span id="page-55-0"></span>**Proposition G.4** (Convergence of output vector to Gaussian given convergent 2nd moments). *Consider a sequence (in  $t \in \mathbb{N}$ ) of collections of random vectors  $\{x^{ab} \in \mathbb{R}^{n_a}\}_{b=1}^{r_a}$ ,  $a = 1, \dots, m$ , where  $n_a$  and  $x^{ab}$  can depend on  $t$  but  $m$  and  $r_a$  are fixed. Suppose as  $t \rightarrow \infty$ ,  $\frac{1}{n_a} x^{ab\top} x^{ab'} \stackrel{d}{\rightarrow} \Sigma_{ab,ab'}^\infty$  for some deterministic PSD matrix  $\Sigma^\infty = \{\Sigma_{ab,a'b'}^\infty\}_{a,b,a',b'}^\infty$ . If  $v^a \sim \mathcal{N}(0, \sigma_a^2 I)$  is sampled independently for each  $a$ , and independently from  $\{x^{ab}\}_{a,b}$ , then*

$$\{v^{a\top} x^{ab} / \sqrt{n_a}\}_{a,b} \stackrel{d}{\rightarrow} \mathcal{N}(0, \Sigma)$$

where the covariance  $\Sigma = \{\Sigma_{ab,a'b'}^\infty\}_{a,b,a',b'}^\infty$  has

$$\Sigma_{ab,a'b'}^\infty = \begin{cases} \sigma_a^2 \Sigma_{ab,ab'}^\infty & \text{if } a = a' \\ 0 & \text{else.} \end{cases}$$

*Proof.* WLOG, we assume  $\sigma_a = 1$  for all  $a = 1, \dots, m$ . Let  $f : \mathbb{R}^{\Sigma_a r_a} \rightarrow \mathbb{R}$  be a bounded continuous function. We need to show that

$$\mathbb{E} f(\{v^{a\top} x^{ab}\}_{a,b}) \rightarrow \mathbb{E}_{Z \sim \mathcal{N}(0, \Sigma)} f(Z)$$

Note that if we define the PSD matrix  $\hat{\Sigma}$  by  $\hat{\Sigma}_{ab,ab'} = \frac{1}{n_a} x^{ab\top} x^{ab'}$  and  $\hat{\Sigma}_{ab,a'b'} = 0$  if  $a \neq a'$ , then

$$\mathbb{E} f(\{v^{a\top} x^{ab}\}_{a,b}) = \mathbb{E}_{\hat{\Sigma}} \mathbb{E}_{Z \sim \mathcal{N}(0, \hat{\Sigma})} f(Z)$$

<!-- page 57 -->

where the distribution over  $\hat{\Sigma}$  is induced by the distribution over  $\{x^{ab}\}$ . The function  $\tilde{f}(\hat{\Sigma}) := \mathbb{E}_{Z \sim \mathcal{N}(0, \hat{\Sigma})} f(Z)$  is bounded because  $f$  is bounded. Thus, as  $\hat{\Sigma} \xrightarrow{d} \Sigma^\infty$  by assumption, we have

$$\mathbb{E} f(\{v^{a\top} x^{ab}\}_{a,b}) = \mathbb{E}_{\hat{\Sigma}} \tilde{f}(\hat{\Sigma}) \rightarrow \tilde{f}(\Sigma^\infty) = \mathbb{E}_{Z \sim \mathcal{N}(0, \Sigma^\infty)} f(Z)$$

as  $t \rightarrow \infty$ .  $\square$ 

## G.2 Review of Moore-Penrose Pseudoinverse

We recall Moore-Penrose pseudoinverse and some properties of it.

**Definition G.5.** For  $A \in \mathbb{R}^{n \times m}$ , a pseudoinverse of  $A$  is defined as a matrix  $A^+ \in \mathbb{R}^{m \times n}$  that satisfies all of the following criteria

- •  $AA^+ A = A$
- •  $A^+ AA^+ = A^+$
- •  $(AA^+)^\top = AA^+$
- •  $(A^+ A)^\top = A^+ A$

The following facts are standard

- • if  $A$  has real entries, then so does  $A^+$ .
- • The pseudoinverse always exists and is unique.
- • When  $A$  is invertible,  $A^+ = A^{-1}$ .
- •  $(A^\top)^+ = (A^+)^\top$ , which we denote as  $A^{+\top}$ .
- •  $A^+ = (A^\top A)^+ A^\top = A^\top (AA^\top)^+$ .
- •  $AA^+$  is the orthogonal projector to the column space of  $A$ ;  $I - A^+ A$  is the orthogonal project to the null space of  $A$ .
- • if  $A$  has singular value decomposition  $A = U\Lambda V$  where  $U$  and  $V$  are orthogonal and  $\Lambda$  has the singular values on its diagonal, then  $A^+ = V^\top \Lambda^+ U^\top$  where  $\Lambda^+$  inverts all nonzero entries of  $\Lambda$ .
- • For any collection of vectors  $\{v_i\}_{i=1}^n$  in a Hilbert space,  $w \mapsto \sum_{i,j=1}^n v_i (\Sigma^+)_{ij} \langle v_j, w \rangle$ , where  $\Sigma_{ij} = \langle v_i, v_j \rangle$ , is the projection operator to the linear span of  $\{v_i\}_{i=1}^n$ .

## G.3 Gaussian Conditioning Trick

The Gaussian conditioning trick was introduced by Bolthausen [5] for solving the TAP equation in statistical physics. Later, this idea was used in Bayati and Montanari [3] to study the Approximate Message Passing algorithm in compressed sensing.

We present a slightly more general versions of lemmas from Bayati and Montanari [3] that deal with singular matrices.

<span id="page-56-1"></span>**Lemma G.6.** *Let  $z \in \mathbb{R}^n$  be a random vector with i.i.d.  $\mathcal{N}(0, \sigma^2)$  entries and let  $D \in \mathbb{R}^{m \times n}$  be a linear operator. Then for any constant vector  $b \in \mathbb{R}^n$  the distribution of  $z$  conditioned on  $Dz = b$  satisfies:*

$$z \stackrel{d}{=} _{Dz=b} D^+ b + \Pi \tilde{z}$$

where  $D^+$  is the (Moore-Penrose) pseudoinverse,  $\Pi$  is the orthogonal projection onto subspace  $\{z : Dz = 0\}$ , and  $\tilde{z}$  is a random vector of i.i.d.  $\mathcal{N}(0, \sigma^2)$ .

<span id="page-56-0"></span>*Proof.* When  $D = [I_{m \times m} | 0_{m \times n-m}]$ , this claim is immediate. By rotational symmetry, this shows that, for any vector space  $\mathcal{V}$  and vector  $v$  orthogonal to it, conditioning  $z$  on  $\mathcal{V} + v$  yields a Gaussian centered on  $v$  with covariance determined by  $\Pi_{\mathcal{V}} z$ . Then the lemma in the general case is implied by noting that  $\{z : Dz = b\}$  can be decomposed as  $\{z : Dz = 0\} + D^+ b$ .  $\square$ 

<!-- page 58 -->

**Lemma G.7.** Let  $A \in \mathbb{R}^{n \times m}$  be a matrix with random Gaussian entries,  $A_{ij} \sim \mathcal{N}(0, \sigma^2)$ . Consider fixed matrices  $Q \in \mathbb{R}^{m \times q}$ ,  $Y \in \mathbb{R}^{n \times q}$ ,  $P \in \mathbb{R}^{n \times p}$ ,  $X \in \mathbb{R}^{m \times p}$ . Suppose there exists a solution in  $A$  to the equations  $Y = AQ$  and  $X = A^\top P$ . Then the distribution of  $A$  conditioned on  $Y = AQ$  and  $X = A^\top P$  is

$$A \stackrel{d}{=}_{Y=AQ, X=A^\top P} E + \Pi_P^\perp \tilde{A} \Pi_Q^\perp$$

where

$$E = YQ^+ + P^{+\top} X^\top - P^{+\top} P^\top YQ^+,$$

 $\tilde{A}$  is an iid copy of  $A$ , and  $\Pi_P^\perp = I - \Pi_P$  and  $\Pi_Q^\perp = I - \Pi_Q$  in which  $\Pi_P = PP^+$  and  $\Pi_Q = QQ^+$  are the orthogonal projection to the space spanned by the column spaces of  $P$  and  $Q$  respectively.

*Proof.* We apply [Lemma G.6](#) to  $D : A \mapsto (AQ, P^\top A)$ . The pseudoinverse of  $D$  applied to  $(Y, X^\top)$  can be formulated as the unique solution of

$$\arg\min_A \{ \|A\|_F^2 : AQ = Y, P^\top A = X^\top \}$$

where  $\| - \|_F$  denotes Frobenius norm. We check that  $E$  is a 1) a solution to  $AQ = Y, P^\top A = X^\top$  and 2) the minimal norm solution.

We have  $EQ = YQ^+Q + P^{+\top} X^\top Q - P^{+\top} P^\top YQ^+Q$ . Note that  $YQ^+Q = Y$  because  $Y = AQ \implies YQ^+Q = AQQ^+Q = AQ = Y$ . So  $EQ = Y + P^{+\top}(X^\top Q - P^\top Y)$ . But  $X^\top Q = P^\top AQ = P^\top Y$ , so  $EQ = Y$  as desired. A similar, but easier reasoning, gives  $P^\top E = X^\top$ . This verifies that  $E$  is a solution.

To check that  $E$  is minimal norm, we show that it satisfies the stationarity of the Lagrangian

$$L(A, \Theta, \Gamma) = \|A\|_F^2 + \langle \Theta, Y - AQ \rangle + \langle \Gamma, X - A^\top P \rangle.$$

So  $\frac{\partial L}{\partial A} = 0 \implies 2A = \Theta Q^\top + P\Gamma^\top$  for some choices of  $\Theta \in \mathbb{R}^{n \times q}$  and  $\Gamma \in \mathbb{R}^{m \times p}$ . For  $\Theta = 2Y(Q^\top Q)^+$  and  $\Gamma^\top = 2(P^\top P)^+[X^\top - P^\top YQ^\top]$ , we can check that

$$\begin{aligned} \Theta Q^\top + P\Gamma^\top &= 2Y(Q^\top Q)^+ Q^\top + 2P(P^\top P)^+[X^\top - P^\top YQ^+] \\ &= 2YQ^+ + 2P^{+\top} X^\top - 2P^{+\top} P^\top YQ^+ \\ &= 2E \end{aligned}$$

as desired.  $\square$ 

#### G.4 $\alpha$ -Controlled Functions

We generalize [Definition 5.3](#) slightly as follows.

**Definition G.8** ( $\alpha$ -controlled). For  $\alpha > 0$ , a function  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$  is said to be  $\alpha$ -controlled if for some  $C, c > 0$ ,  $|\phi(x)| \leq e^{C \sum_{i=1}^k |x_i|^\alpha + c}$  for all  $x \in \mathbb{R}^k$ .

We present a few helper lemmas to facilitate our reasoning with  $\alpha$ -controlled functions. The next lemma is easy to show using the equivalence of norms in finite dimensional Euclidean space.

**Lemma G.9.** Let  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$ . The following are equivalent

1. 1.  $\phi$  is  $\alpha$ -controlled
2. 2. For some  $p \geq 1$  and some  $g(x) = o_{\|x\|_p \rightarrow \infty} (\|x\|_p^\alpha)$ ,  $C, c > 0$ ,  $|\phi(x)| \leq e^{C\|x\|_p^\alpha + g(x)}$
3. 3. For all  $p \geq 1$ , there is some  $C, c > 0$ ,  $|\phi(x)| \leq e^{C\|x\|_p^\alpha + c}$

<span id="page-57-0"></span>**Lemma G.10.** Let  $C_\alpha^k : \mathbb{R}^{\geq 0} \rightarrow \mathbb{R}$ ,  $c \mapsto \mathbb{E}_{z \sim \mathcal{N}(0, I_k)} e^{c\|z\|_2^\alpha}$ . Then

1. 1.  $C_\alpha^k < \infty$  iff  $\alpha < 2$
2. 2. for  $\alpha \geq 1$ ,

$$\mathbb{E}_{z \sim \mathcal{N}(\mu, \Sigma)} e^{C\|z\|_2^\alpha} \leq e^{C\|\mu\|_2^\alpha} C_\alpha^k (C\alpha \|\Sigma\|_2^{\alpha/2})$$

where  $\|\Sigma\|_2$  denotes the spectral norm of  $\Sigma$ .

<!-- page 59 -->

3. for any  $\alpha$ -controlled  $\phi : \mathbb{R}^k \rightarrow \mathbb{R}$  with  $\alpha \geq 1$ , there is  $C > 0$  such that for all  $\mu \in \mathbb{R}^k$  and  $k \times k$  PSD matrix  $\Sigma$ ,

$$\mathbb{E}_{z \sim \mathcal{N}(\mu, \Sigma)} |\phi(z)| \leq C e^{C\|\mu\|_2^\alpha} \mathbf{C}_\alpha^k (C\alpha\|\Sigma\|_2^{\alpha/2})$$
where kΣk2 denotes the spectral norm of Σ.

Note that the RHS is a montonic function in kµk2 and kΣk2, in the sense that if kµk2 and kΣk2 don’t decrease, then the RHS will not decrease either.

Proof. The first claim is obvious and the third follows from the second easily. For the second,

| N E | e Ckzk 2 ≤ α | E N                      | e Ck √ Σz+µk 2 α |                             |
|-----|--------------|--------------------------|------------------|-----------------------------|
|     |              | ≤ z∼N(0I) E              |                  | e Cα(k √ Σzk 2 α +kµk 2 α ) |
|     |              | ≤ e Ckµk 2 α             |                  | E e CαkΣk 2 α/2 kzk 2 α     |
|     |              | = e Ckµk 2 α C k α(CαkΣk | 2 α/2 ).         |                             |

<span id="page-58-0"></span>

## H Proof of NETSOR Master Theorem

In this section, we prove Theorem E.3, i.e. the Master Theorem for programs without LinComb. By Remark E.2, this would also show Theorem 5.4.

A Bit of Notation and Terminology Note that, for each n, the randomness of our program specified by Theorem 5.4 comes from the sampling of the input variables. Let U be the product space obtained from multiplying together the corresponding probability space for each n. Each sample from this product probability space thus correspond to a sequence {S(n)}n of instantiatiations of input variables. Below, when we say “almost surely” (often abbreviated “a.s.”), we mean “almost surely over the probability of U.” We will also often make statements of the form

almost surely (or, a.s.), for all large n, A(n) is true

where  $\mathcal{A}(n)$  is a claim parametrized by  $n$ . This means that for all but a  $\mathcal{U}$ -probability-zero set of sequences  $\{S(n)\}_n$  of input variable instantiations,  $\mathcal{A}(n)$  is true for large enough  $n$ . Note that the order of the qualifiers is very important here.

We induct, but on what? A natural way of going about proving Theorem 5.4 is by inducting on the number of variables in a program. It turns out this is not enough to prove our claim in its full generality (see below), and it would be more fruitful to perform a simultaneous induction on our claim (Moments) along with another statement, parametrized by m,

<span id="page-58-2"></span>**Moments**( $m$ ) For any controlled  $\psi : \mathbb{R}^m \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,

n 1 α=1 Xn ψ(g 1 α, . . . , gm α ) a.s. −−→ E Z∼N(µ,Σ) ψ(Z).

<span id="page-58-1"></span>**CoreSet( $m$ )**    There exists a “core set”  $\mathcal{M} \subseteq [m]$  such that,

<span id="page-58-4"></span><span id="page-58-3"></span>**Basis**( $m$ ) almost surely, for large enough  $n$ , for every  $i \in [m]$ , there exist *unique* constants (not depending on  $n$ )  $\{a_j\}_{j \in \mathcal{M}}$  such that  $g^i = \sum_{j \in \mathcal{M}} a_j g^j$ . Note the uniqueness implies that  $\{g^i\}_{i \in \mathcal{M}}$  is linearly independent.

**NullAvoid**( $m$ ) for every triangular array of Lesbegue measure zero sets  $\{A_{n\alpha} \in \mathbb{R}^{\mathcal{M}}\}_{n \in \mathbb{N}, \alpha \in [n]}$ , almost surely for all large enough  $n$ , for all  $\alpha \in [n]$ , we have

$$\{g_\alpha^i\}_{i \in \mathcal{M}} \not\in A_{n\alpha}.$$
In other words, the values  $\{g_\alpha^i\}_{\alpha \in \mathcal{M}}$  of the core set “avoid” Lebesgue measure zero sets asymptotically. Intuitively, this says that the distribution of these values are not singular. (Note the LHS depends on  $n$  although we are suppressing it notationally)

<!-- page 60 -->

Let us explain in brief why we need to consider CoreSet satisfying Basis and NullAvoid.

- • **Basis** reduces the consideration of **Moments** to only the core set G-vars, since every other G-var is asymptotically a linear combination of them.
- • When we apply the Gaussian conditioning technique **Proposition G.2**, we need to reason about the pseudo-inverse  $\Lambda^+$  of some submatrix  $\Lambda$  of a covariance matrix. Each entry of  $\Lambda$  is of the form  $\frac{1}{n} \sum_{\alpha=1}^n \phi_i(g_{\alpha}^1, \dots, g_{\alpha}^{m-1}) \phi_j(g_{\alpha}^1, \dots, g_{\alpha}^{m-1})$  for a collection of controlled scalar functions  $\{\phi_i\}_i$ . This  $\Lambda$  will be a random variable which converges a.s. to a deterministic limit  $\tilde{\Lambda}$  as  $n \rightarrow \infty$ . It should be generically true that  $\Lambda^+ \xrightarrow{\text{a.s.}} \tilde{\Lambda}^+$  as well, which is essential to make the Gaussian conditioning argument go through. But in general, this is guaranteed only if  $\Lambda$ 's rank doesn't drop suddenly in the  $n \rightarrow \infty$  limit. We thus need to guard against the possibility that  $g^1, \dots, g^m$ , in the limit, suddenly concentrate on a small set on which  $\{\phi_i(g^1, \dots, g^m)\}_i$  are linearly dependent. This is where **NullAvoid** comes in. It tells us that  $g^1, \dots, g^m$  will avoid any such small set asymptotically, so that indeed the rank of  $\Lambda$  will not drop in the limit.

Proof organization We will show that Moments and CoreSet are true for input variables, as the base case, and

**Moments**( $m - 1$ ) and **CoreSet**( $m - 1$ )  $\implies$  **Moments**( $m$ ) and **CoreSet**( $m$ )

as the inductive step. By induction, we obtain Moments(M), which is Theorem 5.4.

The base cases are easy and we will dispatch with them immediately after this in Appendix H.1, but the inductive step is much more complicated, and we will need to set up notation in Appendix H.2. During this setup, we prove some basic limit theorems using the induction hypothesis. However, the full generality of these claims requires some consequences of CoreSet, which we call “rank stability” and “zero stability” (related to Assumption C.3). These notions are introduced and proved in Appendix H.3.

We would then finally be able to handle the inductive steps at this point. We first prove Moments(m − 1) and CoreSet(m − 1) =⇒ CoreSet(m) in Appendix H.4 because it is easier. Then we prove

Moments(m − 1) and CoreSet(m − 1) =⇒ Moments(m)

in Appendix H.5.

<span id="page-59-0"></span>

## H.1 Base Cases: Moments and CoreSet for Input Variables

**Base case: Moments(input vars)** Suppose the input variables are  $x^1, \dots, x^k: \mathbf{G}(n)$  (so that  $\mu^{\text{in}} \in \mathbb{R}^k, \Sigma^{\text{in}} \in \mathbb{R}^{k \times k}$ ). We need to show that for any controlled function  $\psi: \mathbb{R}^k \rightarrow \mathbb{R}$ ,

n 1 α=1 Xn ψ(x 1 α, . . . , xk α) a.s. −−→ E Z∼N(µ,Σ) ψ(Z),

where  $\psi$  on the RHS ignores all coordinates corresponding to non-input G-vars. Since  $\mu$  and  $\Sigma$  restricted to input variables are just  $\mu^{\text{in}}$  and  $\Sigma^{\text{in}}$  (see [Eq. \(2\)](#)), the RHS expectation is just

Z∼N(µ,Σ) E ψ(Z) = E Zin∼N(µin,Σin) ψ(Z in)

and the almost sure convergence we desire is just a result of the law of large numbers.

**Base Case: CoreSet(input vars)** Let  $x^1, \dots, x^k$  be the input G-vars as above. Pick the core set  $\mathcal{M}$  to be any subset of  $[k]$  such that  $\text{rank } \Sigma^{\text{in}}|_{\mathcal{M}} = \text{rank } \Sigma^{\text{in}}$ . Then it's straightforward to verify **Basis** and **NullAvoid**.

<!-- page 61 -->

<span id="page-60-0"></span>**H.2 Inductive Case: Setup**

We now assume **Moments**( $m - 1$ ) and **CoreSet**( $m - 1$ ) and want to reason about  $g^m$  to show **Moments**( $m$ ) and **CoreSet**( $m$ ). Suppose

$$g^m := Ah \quad \text{where} \quad A : A(n, n) \text{ and} \quad h : H(n) \text{ was introduced by} \quad h := \phi(g^1, \dots, g^{m-1})$$
(WLOG padding coordinates if necessary; if  $h = g^i$  is a G-var, then pretend  $\phi$  just projects to the  $i$ th coordinate). For brevity, we will just write  $g = g^m$ . Consider all previous instances where  $A$  is used:

$$\hat{g}^i := A\hat{h}^i, i = 1, \dots, r.$$
Define

$$\hat{G} \stackrel{\text{def}}{=} [\hat{g}^1 | \dots | \hat{g}^r] \in \mathbb{R}^{n \times r}, \hat{H} \stackrel{\text{def}}{=} [\hat{h}^1 | \dots | \hat{h}^r]. \quad (57)$$
We will also use  $\hat{G}$  to denote the *set* of G-vars  $\{\hat{g}^1, \dots, \hat{g}^r\}$  when we later write expressions like  $\Sigma(\hat{G}, \hat{G})$ . Let  $\mathcal{B}$  be the  $\sigma$ -algebra spanned by all previous G-vars  $g^1, \dots, g^{m-1}$  (and hence also all previous H-vars). Conditioning on  $\mathcal{B}$ ,  $A$  is constrained by  $\hat{G} = A\hat{H}$ , and we have by [Lemma G.7](#),

$$g \stackrel{\text{d}}{=}_{\mathcal{B}} (\hat{G}\hat{H}^+ + \tilde{A}\Pi_{\hat{H}}^\perp)h$$
where  $\tilde{A}$  is an independent copy of  $A$  and  $\Pi_{\hat{H}} = \hat{H}\hat{H}^+ = \hat{H}(\hat{H}^\top \hat{H})^+ \hat{H}^\top$  is the projection to the column space of  $\hat{H}$ .

If we define

$$\omega \stackrel{\text{def}}{=} \hat{G} \hat{H}^+ h, \quad \sigma \stackrel{\text{def}}{=} \sigma_A \sqrt{\|\Pi_{\hat{H}}^\perp h\|^2 / n} \quad (58)$$
then

$$g \stackrel{\text{d}}{=}_{\mathcal{B}} \omega + \sigma y, \text{ with } y \sim \mathcal{N}(0, I_n) \quad (59)$$
For brevity, we will define the following matrices and vectors of fixed dimension

$$\hat{\Lambda} \stackrel{\text{def}}{=} \hat{H}^\top \hat{H} / n \in \mathbb{R}^{r \times r}, \quad \hat{\eta} \stackrel{\text{def}}{=} \hat{H}^\top h / n \in \mathbb{R}^r. \quad (60)$$

Suppose  $\hat{h}^i$  was introduced by  $\hat{h}^i := \hat{\phi}^i(g^1, \dots, g^M)$ , where  $\hat{\phi}^i$  depends at most on  $g^1, \dots, g^{m-1}$ . By induction hypothesis **Moments**  $(m - 1)$ ,  $\hat{\Lambda}$  and  $\hat{\eta}$  all converge a.s. to corresponding limit values  $\hat{\Lambda}$  and  $\hat{\eta}$ , since their entries are moments of  $Z^1, \dots, Z^{m-1}$ :

<span id="page-60-5"></span><span id="page-60-4"></span><span id="page-60-2"></span>
$$\begin{aligned}\hat{\Lambda}_{ij} &\xrightarrow{\text{a.s.}} \mathring{\hat{\Lambda}}_{ij} \stackrel{\text{def}}{=} \mathbb{E} \hat{\phi}^i(Z) \hat{\phi}^j(Z) = (\sigma_A)^{-2} \Sigma(\hat{g}^i, \hat{g}^j) \\ \hat{\eta}_i &\xrightarrow{\text{a.s.}} \mathring{\hat{\eta}}_i \stackrel{\text{def}}{=} \mathbb{E} \hat{\phi}^i(Z) \phi(Z) = (\sigma_A)^{-2} \Sigma(\hat{g}^i, g).\end{aligned}$$

<span id="page-60-1"></span>It turns out that, as a consequence of [Lemma H.4](#) below, a.s. for all large enough  $n$ ,  $\text{rank } \hat{\Lambda} = \text{rank } \hat{\Lambda}$ . Therefore, as pseudoinverse is continuous on matrices of fixed rank, we get the following proposition.

**Proposition H.1.**  $\hat{\Lambda}^+ \xrightarrow{\text{a.s.}} \hat{\Lambda}^+$ .

<span id="page-60-3"></span>Using this proposition, we compute the limits of the conditional mean  $\omega$  and variance  $\sigma^2$ .

**Lemma H.2.**  $\sigma^2 \xrightarrow{\text{a.s.}} \hat{\sigma}^2 \stackrel{\text{def}}{=} \Sigma(g, g) - \Sigma(g, \hat{G})\Sigma(\hat{G}, \hat{G}) + \Sigma(\hat{G}, g)$ 

Proof. Note that

$$\sigma^2 = \frac{\sigma_A^2}{n} (h^\top h - h^\top \Pi_{\hat{H}} h) = \frac{\sigma_A^2}{n} (h^\top h - h^\top \hat{H} (\hat{H}^\top \hat{H})^+ \hat{H}^\top h) = \frac{\sigma_A^2}{n} (h^\top h - \hat{\eta}^\top \hat{\Lambda}^+ \hat{\eta}).$$
Because  $\phi$  is polynomially-bounded, so is  $\phi(z)^2$  as well. By induction hypothesis,

$$\frac{1}{n} h^\top h = \frac{1}{n} \sum_{\alpha=1}^n \phi(g_\alpha^1, \dots, g_\alpha^{m-1})^2 \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \phi(Z)^2 = \sigma_A^{-2} \Sigma(g, g).$$
Likewise,  $\hat{\eta} \xrightarrow{\text{a.s.}} \hat{\eta}^\dagger$  and  $\hat{\Lambda} \xrightarrow{\text{a.s.}} \hat{\Lambda}^\dagger$ . By [Proposition H.1](#),  $\hat{\Lambda}^+ \xrightarrow{\text{a.s.}} \hat{\Lambda}^+$ . Combining all of these limits together yields the desired claim.  $\square$ 

<!-- page 62 -->

**Lemma H.3.** *Let  $v \stackrel{\text{def}}{=} \hat{\Lambda}^+ \hat{\eta}$ , so that  $v \xrightarrow{\text{a.s.}} \hat{v} \stackrel{\text{def}}{=} \hat{\hat{\Lambda}}^+ \hat{\hat{\eta}}^+$ . Then for some vector  $\hat{\epsilon} \in \mathbb{R}^r$  that go to 0 a.s. with  $n, \omega = Eh = \hat{G}(\hat{v} + \hat{\epsilon})$* 

*Proof.* Using **Eq. (60)**, we can re-express  $\omega$  as  $\omega = \hat{G} \hat{\Lambda}^+ \hat{\eta}$ . By **Proposition H.1**,  $\hat{\Lambda}^+ \xrightarrow{\text{a.s.}} \hat{\hat{\Lambda}}^+$ , so that setting  $\hat{\epsilon} \stackrel{\text{def}}{=} v - \hat{v}$ , we get  $\hat{\epsilon} \xrightarrow{\text{a.s.}} 0$ . Thus,  $\omega = \hat{G}(\hat{v} + \hat{\epsilon})$  as desired.  $\square$ 

<span id="page-61-1"></span>

## H.3 Rank Stability and Zero Stability

<span id="page-61-0"></span>In this section, we prove the following consequence of **CoreSet**( $m - 1$ ) and **Moments**( $m - 1$ ).

**Lemma H.4** (Rank Stability). *For any collection of controlled functions  $\{\psi_j : \mathbb{R}^{m-1} \rightarrow \mathbb{R}\}_{j=1}^l$ , let  $K \in \mathbb{R}^{l \times l}$  be the random matrix (depending on  $n$ ) defined by*

Kij = n 1 Xn ψi(g 1 α, . . . , gm−1 α )ψj (g 1 α, . . . , gm−1 α ).

## By Moments(m − 1),

for some matrix  $\mathring{K} \in \mathbb{R}^{l \times l}$ .

$$K \xrightarrow{\text{a.s.}} \mathring{K}$$
$$\ker K = \ker \hat{K}, \quad \text{im } K = \text{im } \hat{K}, \quad \text{and} \quad \text{rank } K = \text{rank } \hat{K}.$$
*Here  $\ker$  denotes null space and  $\text{im}$  denotes image space.*

1. 1. Then, almost surely, for large enough  $n$ ,  
   $$\ker K = \ker \mathring{K}, \quad \text{im } K = \text{im } \mathring{K}, \quad \text{and} \quad \text{rank } K = \text{rank } \mathring{K}.$$
   Here  $\ker$  denotes null space and  $\text{im}$  denotes image space.
2. 2. Suppose  $I \subseteq [l]$  is any subset such that  $\mathring{K}|_I$ , the restriction of  $\mathring{K}$  to rows and columns corresponding to  $I$ , satisfies  
   $$|I| = \text{rank } \mathring{K}|_I = \text{rank } \mathring{K}.$$
   There are unique coefficients  $\{F_{ij}\}_{i \in [l], j \in I}$  that expresses each row of  $\mathring{K}$  as linear combinations of rows corresponding to  $I$ :

   $$\forall i \in [l], \quad \mathring{K}_i = \sum_{j \in I} F_{ij} \mathring{K}_j.$$

Then, a.s. for all large  $n$ , for all  $\alpha \in [n]$ ,

$$\psi_i(g_\alpha^1, \dots, g_\alpha^{m-1}) = \sum_{j \in I} F_{ij} \psi_j(g_\alpha^1, \dots, g_\alpha^{m-1}).$$
This will be primarily a corollary of the following Lemma H.5.

<span id="page-61-2"></span>**Lemma H.5 (Zero Stability).** *If  $\psi : \mathbb{R}^{m-1} \rightarrow \mathbb{R}^{\geq 0}$  is a nonnegative function such that*

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_{\alpha}^1, \dots, g_{\alpha}^{m-1}) \xrightarrow{\text{a.s.}} 0$$
*then, almost surely, for large enough  $n$ ,*

$$\psi(g_{\alpha}^1, \dots, g_{\alpha}^{m-1}) = 0$$
*for all  $\alpha \in [n]$ .*

We give the proof of Lemma H.4 now, assuming Lemma H.5.

*Proof.* Let  $v \in \mathbb{R}^l$  be in the null space of  $\hat{K}$ , i.e.  $v^\top \hat{K}v = 0$ . Then we also have  $v^\top Kv \stackrel{\text{a.s..}}{=} v^\top \hat{K}v = 0$ . But

$$v^\top Kv = \frac{1}{n} \sum_{\alpha=1}^n \Psi(g_\alpha^1, \dots, g_\alpha^{m-1}), \quad \text{where} \quad \Psi(g_\alpha^1, \dots, g_\alpha^{m-1}) \stackrel{\text{def}}{=} \left( \sum_{i=1}^n v_i \psi_i(g_\alpha^1, \dots, g_\alpha^{m-1}) \right)^2$$

<!-- page 63 -->

and  $\Psi$  is a nonnegative function. By [Lemma H.5](#), we have that: almost surely, for large enough  $n$ ,

$$\Psi(g_\alpha^1, \dots, g_\alpha^{m-1}) = 0 \quad \text{for all } \alpha \in [n] \quad \implies v^\top K v = 0$$

*Claim 1.* If we apply this argument to a basis  $\{v^1, \dots, v^t\}$  of  $\ker \hat{K}$ , then we get,

$$\text{a.s. for all large } n, \quad \ker \hat{K} \subseteq \ker K,$$

so that

$$\text{a.s. for all large } n, \quad \text{rank } \hat{K} \geq \text{rank } K.$$

Because the rank function is lower semicontinuous (i.e. the rank can drop suddenly, but cannot increase suddenly), and  $K \xrightarrow{\text{a.s.}} \hat{K}$ , we also have

$$\text{a.s. for all large } n, \quad \text{rank } \hat{K} \leq \text{rank } K.$$

Combined with the above, this gives the desired result on rank. The equality of null space then follows from the equality of rank, and the equality of image space follows immediately, as the image space is the orthogonal complement of the null space.

*Claim 2.* If we apply the above argument to each  $v^i$  defined by inner product as

$$\forall x \in \mathbb{R}^l, \quad x^\top v^i \stackrel{\text{def}}{=} x_i - \sum_{j \in I} F_{ij} x_j,$$

(note that only for  $i \notin I$  is  $v^i$  nonzero), then we have, a.s. for large  $n$ ,  $v^{i\top} K v^i = 0$ , or

$$\psi_i(g_\alpha^1, \dots, g_\alpha^{m-1}) = \sum_{j \in I} F_{ij} \psi_j(g_\alpha^1, \dots, g_\alpha^{m-1}).$$

□

In the rest of this section, we prove [Lemma H.5](#). It helps to first show that the linear relations given in [Basis](#) carries over to the  $n \rightarrow \infty$  limit.

<span id="page-62-0"></span>**Proposition H.6.** *Let  $\Sigma|_{\mathcal{M}}$  be the submatrix of  $\Sigma$  with rows and columns corresponding to  $\{g^i : i \in \mathcal{M}\}$ . Then  $\text{rank } \Sigma = \text{rank } \Sigma|_{\mathcal{M}} = |\mathcal{M}|$ . Furthermore, if  $Z = (Z^1, \dots, Z^{m-1}) \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})$ , where  $\mu|_{m-1}, \Sigma|_{m-1}$  are the restrictions of  $\mu, \Sigma$  to  $g^1, \dots, g^{m-1}$ , then*

$$Z^i \stackrel{\text{d}}{=} \sum_{j \in \mathcal{M}} a_j Z^j$$

where  $\{a_j\}_{j \in \mathcal{M}}$  are the coefficients corresponding to  $g^i$  given in [Basis](#).

*Proof.* By [Basis](#) property, each  $g^i, i \in \mathcal{M}$ , has a set of unique constants  $\{a_j\}_{j \in \mathcal{M}}$  (independent of  $n$ ) such that, almost surely, for large enough  $n$ ,

$$g^i = \sum_{j \in \mathcal{M}} a_j g^j.$$

Let  $\psi(x^1, \dots, x^{m-1}) \stackrel{\text{def}}{=} (x^i - \sum_{j \in \mathcal{M}} a_j x^j)^2$ . Then by [Basis\(m-1\) and Moments\(m-1\)](#),

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^{m-1}) \xrightarrow{\text{a.s.}} \mathbb{E}_{Z \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})} \psi(Z) = 0.$$

where  $\mu|_{m-1}, \Sigma|_{m-1}$  are the restrictions of  $\mu, \Sigma$  to  $g^1, \dots, g^{m-1}$ . This implies that for  $Z = (Z^1, \dots, Z^{m-1}) \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})$ ,

$$Z^i \stackrel{\text{d}}{=} \sum_{j \in \mathcal{M}} a_j Z^j.$$

Repeating this argument for all  $i \in [m-1]$  implies that  $\{Z^j\}_{j \in \mathcal{M}}$  is a “spanning set” of  $Z^1, \dots, Z^{m-1}$ . Furthermore, by the uniqueness of the coefficients, we also have that  $\{Z^j\}_{j \in \mathcal{M}}$  is linearly independent as well. This then implies the rank consequence we want. □

<!-- page 64 -->

## Now we show Lemma H.5.

## Proof of Lemma H.5. By Moments(m − 1),

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^{m-1}) \rightarrow \mathbb{E}_{Z \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})} \psi(Z).$$

By [Proposition H.6](#), if  $Z \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})$  and  $Z|_{\mathcal{M}}$  is the part of  $Z$  corresponding to  $\mathcal{M}$ , then  $Z|_{\mathcal{M}}$  **has density**. The law of  $Z|_{\mathcal{M}}$  (namely  $\mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}})$ , where  $\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}}$  are the restriction of  $\mu$  and  $\Sigma$  to  $\mathcal{M}$ ) is absolutely continuous against the Lebesgue measure of  $\mathbb{R}^{\mathcal{M}}$  and vice versa, so that a set of Lebesgue measure zero is measure zero under  $\mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}})$ , and vice versa; and

 $Z|_{\mathcal{M}}$  **is basis of**  $Z$ . [Basis](#) yields a linear function  $\lambda$  such that  $\lambda(\{g_{\alpha}^j\}_{j \in \mathcal{M}}) = \{g_{\alpha}^i\}_{i=1}^{m-1}$  for all  $\alpha$ , almost surely asymptotically, and  $\lambda(Z|_{\mathcal{M}}) \stackrel{\text{d}}{=} Z$ , so that

$$\mathbb{E}_{Z \sim \mathcal{N}(\mu|_{m-1}, \Sigma|_{m-1})} \psi(Z) = \mathbb{E}_{Z' \sim \mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}})} \psi \circ \lambda(Z').$$
This expectation is 0 by our premise.

Because  $\psi$ , and thus  $\psi \circ \lambda$ , is a nonnegative function, the nullity of the expectation implies that, other than a set  $U$  of  $\mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}})$ -measure zero,  $\psi \circ \lambda$  is 0. This set  $U$  also has Lebesgue measure zero as  $Z|_{\mathcal{M}}$  has density, by our reasoning above.

If in **NullAvoid**, we set  $A_{n\alpha} = U$  for all  $n$  and all  $\alpha \in [n]$ , then we get that: almost surely, for all large enough  $n$ , for all  $\alpha \in [n]$ ,

$$\{g_{\alpha}^i\}_{i \in \mathcal{M}} \notin U \iff \psi \circ \lambda(\{g_{\alpha}^i\}_{i \in \mathcal{M}}) = 0 \iff \psi(g_{\alpha}^1, \dots, g_{\alpha}^{m-1}) = 0,$$
as desired.

<span id="page-63-0"></span>

## H.4 Inductive Step: CoreSet(m)

In this section, we show

**Moments**( $m - 1$ ) and **CoreSet**( $m - 1$ )  $\Longrightarrow$  **CoreSet**( $m$ ).

More explicitly, we need to think about whether to add  $m$  to the core set  $\mathcal{M}$  of  $[m - 1]$  in order to maintain the **Basis** and **NullAvoid** properties.

We proceed by casework on whether  $\hat{\sigma} = 0$ .

### **H.4.1** If $\dot{\sigma} = 0$

We will show that the core set properties are maintained if we don’t add m to the core set.

Consider the space  $\mathcal{L} \stackrel{\text{def}}{=} L^2(\mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}}))$  of square-integrable real functions against the measure  $\mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}})$  defined on  $\mathbb{R}^{\mathcal{M}}$ . Let  $\langle \phi, \psi \rangle = \mathbb{E}_Y \sim \mathcal{N}(\mu|_{\mathcal{M}}, \Sigma|_{\mathcal{M}}) \phi(Y) \psi(Y)$  be the inner product of this space. Just like in a finite-dimensional inner product space, given a finite collection of functions  $S = \{\psi^i\}_{i=1}^k$ , the orthogonal projection operator  $\Pi_S$  to the span of  $S$  (inside  $\mathcal{L}$ ) is given by

## ΠSφ = i=1 X k aiψ i ,

for any  $\phi \in \mathcal{L}$ , where

$$a = \Lambda^+ b \in \mathbb{R}^k,$$

$$b_j = \langle \psi^j, \phi \rangle, b \in \mathbb{R}^k,$$

$$\Lambda_{ij} = \langle \psi^i, \psi^j \rangle, \Lambda \in \mathbb{R}^{k \times k}.$$

<!-- page 65 -->

Recall that  $g = Ah$  where  $h$  was introduced by  $h := \phi(g^1, \dots, g^{m-1})$ , for some controlled  $\phi$ , and likewise  $\hat{g}^i = A\hat{h}^i$  where  $\hat{h}^i = \hat{\phi}^i(g^1, \dots, g^{m-1})$ , for each  $i \in [r]$ . By **Basis**, we know that, a.s. for large enough  $n$ , each of  $g^1, \dots, g^{m-1}$  is a (unique, constant-in- $n$ ) linear combination of  $\{g^j\}_{j \in \mathcal{M}}$ . Therefore, we can express

$$h = \underline{\phi}(\{g^j\}_{j \in \mathcal{M}}), \quad \text{and} \quad \forall i \in [r], \hat{h}^i = \hat{\underline{\phi}}^i(\{g^j\}_{j \in \mathcal{M}})$$

for some functions  $\underline{\phi}, \hat{\underline{\phi}}^i \in \mathcal{L}$ . For convenience, set  $S \stackrel{\text{def}}{=} \{\hat{\underline{\phi}}^i\}_i$ .

One can see then, as in the proof of Lemma H.2,

$$\dot{\sigma}^2 = \sigma_A^2 (\mathbb{E} \phi(Z)^2 - \mathring{\eta}^\top \mathring{\Lambda}^+ \mathring{\eta}) = \sigma_A^2 (\langle \underline{\phi}, \underline{\phi} \rangle - \langle \underline{\phi}, \Pi_S \underline{\phi} \rangle)$$

by expanding the definition of  $\hat{\eta}$  and  $\hat{\Lambda}$ . Therefore,  $\hat{\sigma} = 0$  implies that

$$\langle \underline{\phi}, \underline{\phi} \rangle = \langle \underline{\phi}, \Pi_S \underline{\phi} \rangle$$

so that: after changing its values on a set  $U$  of measure zero under  $\mathcal{N}(\mu|_M, \Sigma|_M)$  (and thus also under Lebesgue measure by [Lemma H.4](#)),  $\underline{\phi}$  is a linear combination of  $\{\hat{\phi}^i\}_{i=1}^r$ , i.e.

$$\forall \mathbf{x} \notin U, \underline{\phi}(\mathbf{x}) = \sum_{i \in [r]} c_i \hat{\phi}^i(\mathbf{x})$$

for some coefficients  $\{c_i\}_{i \in [r]}$ . By **NullAvoid** applied to  $A_{n\alpha} = U$  for all  $n$  and  $\alpha \in [n]$ , we also have that: a.s. for large enough  $n$ ,

$$\phi(g^1, \dots, g^\alpha) = \underline{\phi}(\{g^j\}_{j \in \mathcal{M}}) = \sum_{i \in [r]} c_i \hat{\phi}^i(\{g^j\}_{j \in \mathcal{M}}) = \sum_{i \in [r]} c_i \hat{\phi}^i(g^1, \dots, g^\alpha),$$
and therefore, under the same condition, (recall  $A$  is the matrix giving rise to  $g$  in  $g := Ah$ )

$$g = A\phi(g^1, \dots, g^\alpha) = \sum_{i \in [r]} c_i A\hat{\phi}^i(g^1, \dots, g^\alpha) = \sum_{i \in [r]} c_i \hat{g}^i.$$
This shows that, if we keep the core set as  $\mathcal{M}$ , then **Basis** is still satisfied. Since the core set is not changing, **NullAvoid** just follows from the induction hypothesis.

<span id="page-64-1"></span>For usage later in the proof of **Moments**( $m$ ), we record our observation here as follows. **Lemma H.7.** *If  $\hat{\sigma} = 0$ , then there are coefficients  $\{c_i\}_{i=1}^r$  such that a.s. for large enough  $n$ ,*

$$g = \sum_{i \in [r]} c_i \hat{g}^i.$$

## H.4.2 If ˚σ > 0

It's clear that  $g$  cannot be in the linear span of  $\{\hat{g}^i\}_{i \in [r]}$  asymptotically, so we will add  $g$  to the core set, and the **Basis** property follows immediately. In the below, we shall write  $\mathcal{M}$  for the old core set, and  $\mathcal{M}' \stackrel{\text{def}}{=} \mathcal{M} \cup \{g\}$  for the new one.

It remains to show **NullAvoid** for  $\mathcal{M}'$ . Because the conditional variance of  $g_\alpha^m$  given  $g^1, \dots, g^{m-1}$  is  $\sigma^2$ , and because  $\hat{\sigma} > 0$ , this assumption implies that, a.s. for all large enough  $n$ ,

$$g_\alpha^m |g^1, \dots, g^{m-1} \text{ has density for all } \alpha \in [n]. \quad (61)$$
By “has density” here, we in particular mean that any Lesbegue measure zero set in  $\mathbb{R}$  has zero probability under the conditional distribution of  $g_\alpha^m$  given  $g^1, \dots, g^{m-1}$ .

Now, to prove **NullAvoid** holds for  $\mathcal{M}'$ : Let  $\{A_{n\alpha} \subseteq \mathbb{R}^{\mathcal{M}'}\}_{n \in \mathbb{N}, \alpha \in [n]}$  be a triangular array of Lesbegue measure zero sets. For each  $A_{n\alpha}$ , define  $B_{n\alpha} \stackrel{\text{def}}{=} \{\mathbf{x} \in \mathbb{R}^{\mathcal{M}} : \lambda(A_{n\alpha}|\mathbf{x}) \neq 0\}$ , where  $A_{n\alpha}|\mathbf{x} = \{y \in \mathbb{R} : (\mathbf{x}, y) \in A_{n\alpha} \subseteq \mathbb{R}^{\mathcal{M}} \times \mathbb{R}\}$  is the “slice” of  $A_{n\alpha}$  at  $\mathbf{x}$ , and  $\lambda$  is the 1-dimensional Lebesgue measure. Because each  $A_{n\alpha}$  has measure zero in  $\mathbb{R}^{\mathcal{M}'}$ , necessarily each  $B_{n\alpha}$  also has measure zero in  $\mathbb{R}^{\mathcal{M}}$ . Applying **NullAvoid** to the triangular array  $\{B_{n\alpha} \subseteq \mathbb{R}^{\mathcal{M}}\}_{n \in \mathbb{N}, \alpha \in [n]}$ , we get that: a.s. for large enough  $n$ ,

Therefore, by Eq. (61), a.s. for large enough n,

<span id="page-64-0"></span>
$$\forall \alpha \in [n], \{g_\alpha^i\}_{i \in \mathcal{M}} \notin B_{n\alpha}$$
.  
 be enough  $n$ ,  
 $\forall \alpha \in [n], \{g_\alpha^i\}_{i \in \mathcal{M}'} \notin A_{n\alpha}$ .

<!-- page 66 -->

**Lemma H.8.** *Assume **Moments**  $(m - 1)$ . Suppose  $\psi : \mathbb{R}^{m-1} \rightarrow \mathbb{R}$  is controlled. Then as  $n \rightarrow \infty$ ,*

$$\frac{1}{n^p} \max_{\alpha \in [n]} |\psi(g_\alpha^1, \dots, g_\alpha^{m-1})| \xrightarrow{\text{a.s.}} 0$$
for any p > 0.

Proof. For any q > 0, we have the elementary bound

$$\max_{\alpha \in [n]} |\psi(g_\alpha^1, \dots, g_\alpha^{m-1})| \leq \sqrt{\sum_{\alpha \in [n]} |\psi(g_\alpha^1, \dots, g_\alpha^{m-1})|^q}.$$

Thus, for any q > 0,

$$\frac{1}{n^p} \max_{\alpha \in [n]} |\psi(g_{\alpha}^1, \dots, g_{\alpha}^{m-1})| \leq \frac{1}{n^{p-1/q}} \sqrt[q]{\frac{1}{n} \sum_{\alpha \in [n]} |\psi(g_{\alpha}^1, \dots, g_{\alpha}^{m-1})|^q}.$$

Because, by **Moments**  $(m - 1)$ ,  $\frac{1}{n} \sum_{\alpha \in [n]} |\psi(g_\alpha^1, \dots, g_\alpha^{m-1})|^q \xrightarrow{\text{a.s.}} C$  for some constant  $C$  as  $n \rightarrow \infty$ , the RHS above converges a.s. to 0 as soon as we take  $q > 1/p$ , and therefore so does the LHS.

<span id="page-65-0"></span>

## H.5 Inductive Step: Moments(m)

In this section, we show

Moments(m − 1) and CoreSet(m − 1) =⇒ Moments(m).

More specifically, we will show that for any controlled  $\psi : \mathbb{R}^m \rightarrow \mathbb{R}$ ,

n 1 α=1 Xn ψ(g 1 α, . . . , gm α ) a.s. −−→ E Z∼N(µ,Σ) ψ(Z)

where again on the RHS  $\psi$  ignores all coordinates  $Z^{m+1}, \dots, Z^M$  (corresponding to  $g^{m+1}, \dots, g^M$ ). By [Lemma H.7](#), if  $\hat{\sigma} = 0$ , then almost surely, for large enough  $n$ ,  $g = g^m$  is just a (fixed) linear combination of  $g^1, \dots, g^{m-1}$ , so [Moments](#) is trivially true. Therefore, in the below, we assume

$$\hat{\sigma} > 0. \quad (\star)$$
This assumption will be crucial for our arguments involving smoothness induced by Gaussian averaging.

To clarify notation in the following, we will write EX [expression] to denote the expectation over only the randomization in X, and E [ expression| B] to denote the expectation taken over all randomness except those in B.

<span id="page-65-1"></span>Proof Plan Note that

$$\left| \frac{1}{n} \sum_{\alpha=1}^n \psi(g_\alpha^1, \dots, g_\alpha^m) - \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z) \right| \leq A + B + C \quad (62)$$

where

A def = n 1 α=1 Xn ψ(g 1 α, . . . , gm α ) − E z ψ  g 1 α, . . . , gm−1 α , ωα + σz

B def = n 1 Xn E z ψ  g 1 α, . . . , gm−1 α , ωα + σz − E z ψ g 1 α, . . . , gm−1 α , Xr ˚vigˆ i α + ˚σz!

C def = n 1 α=1 Xn E z ψ g 1 α, . . . , gm−1 α , i=1 Xr ˚vigˆ i α + ˚σz! − E Z∼N(µ,Σ) ψ(Z)

<!-- page 67 -->

with  $z \sim \mathcal{N}(0, 1)$ . Note that B and C are random variables in  $\mathcal{B}$ . We will show that each of A, B, C goes to 0 almost surely, which would finish the proof of [Theorem 5.4](#).

Roughly speaking,  $A \xrightarrow{\text{a.s.}} 0$  because of a law of large number,  $B \xrightarrow{\text{a.s.}} 0$  because of the smoothness in  $\mathbb{E}_z \psi$  induced by Gaussian averaging, and  $C \xrightarrow{\text{a.s.}} 0$  by induction hypothesis. We start with the last item, since it's the easiest.

## H.5.1 C Converges Almost Surely to 0

In this section we show that  $C \xrightarrow{\text{a.s.}} 0$  by a straightforward reduction to the inductive hypothesis. Let  $\hat{Z}^1, \dots, \hat{Z}^r$  be the components of  $Z \sim \mathcal{N}(\mu, \Sigma)$  corresponding to  $\hat{g}^1, \dots, \hat{g}^r$ , and let  $\hat{Z}$  be the column vector with these entries. Note that, by [Proposition G.2](#),  $Z^m$  (corresponding to  $g^m$ ), conditioned on  $Z^1, \dots, Z^{m-1}$ , is distributed as a Gaussian with mean  $\Sigma(g, \hat{G})\Sigma(\hat{G}, \hat{G})^+ \hat{Z} = \hat{\eta}^\top \hat{\Lambda} + \hat{Z} = \hat{v}^\top \hat{Z}$  and variance  $\Sigma(g, g) - \Sigma(g, \hat{G})\Sigma(\hat{G}, \hat{G})^+ \Sigma(\hat{G}, g) = \hat{\sigma}^2$ . Thus

E Z ψ(Z) = E Z1,...,Zm−1 E[ψ(Z)|Z 1 , . . . , Zm−1 ] = E Z1,...,Zm−1 z∼N(0,1) E ψ(Z 1 , . . . , Zm−1 ,˚v >Zˆ + ˚σz) = E Z1Zm−1 Ψ(Z 1 , . . . , Zm−1 )

where we have set Ψ(Z 1 , . . . , Zm−1 ) def = Ez∼N(0,1) ψ(Z 1 , . . . , Zm−1 ,˚v >Zˆ +˚σz). Ψ is a controlled function since ψ is. Applying the induction hypothesis to Ψ, we obtain

$$\begin{aligned}
& \frac{1}{n} \sum_{\alpha=1}^n \mathbb{E}_z \psi \left( g_{\alpha}^1, \dots, g_{\alpha}^{m-1}, \sum_{i=1}^r \hat{v}_i \hat{g}_{\alpha}^i + \hat{\sigma} z \right) \\
&= \frac{1}{n} \sum_{\alpha=1}^n \Psi (g_{\alpha}^1, \dots, g_{\alpha}^{m-1}) \\
&\xrightarrow{\text{a.s.}} \mathbb{E}_{Z^1, \dots, Z^{m-1}} \Psi(Z^1, \dots, Z^{m-1}) \\
&\quad \text{by induction hypothesis} \\
&= \mathbb{E}_{Z^1, \dots, Z^{m-1}} \mathbb{E}_{z \sim \mathcal{N}(0,1)} \psi(Z^1, \dots, Z^{m-1}, \hat{v}^{\top} \hat{Z} + \hat{\sigma} z) \\
&= \mathbb{E}_Z \psi(Z)
\end{aligned}$$

as desired.

## H.5.2 A Converges Almost Surely to 0

In this section we show  $A \xrightarrow{\text{a.s.}} 0$  by a bounding moments of  $A$  and then finishing with Lemma G.1. For each  $\alpha \in [n]$ , let  $\psi_\alpha(x) \stackrel{\text{def}}{=} \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \omega_\alpha + \sigma x)$ , with  $\omega$  and  $\sigma$  defined in Eq. (58). This is a random function depending on the randomness of  $g_\alpha^1, \dots, g_\alpha^{m-1}$ , and it changes with  $n$  as well. Note by Eq. (59),

$$A \stackrel{d}{=} \mathcal{B} \frac{1}{n} \sum_{\alpha=1}^n \psi_{\alpha}(\xi_{\alpha}) - \mathbb{E}_{\xi'} \psi_{\alpha}(\xi'_{\alpha})$$
where  $\xi, \xi' \sim \mathcal{N}(0, I)$ .

Now the  $2k$ -moment of  $A$  for any integer  $k \geq 1$  satisfies

$$\mathbb{E}[A^{2k} \mid \mathcal{B}] = \frac{1}{n^{2k}} \mathbb{E} \left[ \sum_{\alpha=1}^n \left( \psi_\alpha(\xi_\alpha) - \mathbb{E}_{\xi'} \psi_\alpha(\xi'_\alpha) \right)^{2k} + \cdots \mid \mathcal{B} \right]$$
where the  $\cdots$  include only terms that involve only powers of  $\psi_\alpha(\xi_\alpha) - \mathbb{E}_{\xi'} \psi_\alpha(\xi'_\alpha)$  greater than 1 for each  $\alpha$ . Indeed, other terms are killed by the conditional mean, since each  $\psi_\alpha(\xi_\alpha) - \mathbb{E}_{\xi'} \psi_\alpha(\xi'_\alpha)$  has

<!-- page 68 -->

zero (conditional) mean and is independent from others when conditioned on  $\mathcal{B}$ . We can push the conditional mean operator inside each product by conditional independence. Then, applying power mean inequality and AM-GM to bound each mixed moment with linear combinations of the  $2k$ th powers, we get

$$\mathbb{E}[\mathbf{A}^{2k} \mid \mathcal{B}] \leq \frac{Dn^{2k-1}}{n^{2k}} \cdot \frac{1}{n} \sum_{\alpha=1}^n \mathbb{E} \left[ \left( \psi_\alpha(\xi_\alpha) - \mathbb{E}_{\xi'} \psi_\alpha(\xi'_\alpha) \right)^{2k} \mid \mathcal{B} \right] \stackrel{\text{def}}{=} \frac{D}{n} U \quad (63)$$

where  $D$  is some absolute constant. Thus, to show  $\mathbf{A} \xrightarrow{\text{a.s.}} 0$ , it suffices to bound  $U$  and then apply [Lemma G.1](#). This is equivalent to bounding the uncentered moments  $\mathbb{E}_{z \sim \mathcal{N}(0,1)} |\psi_\alpha(x)|^q$  for  $q = 2k$ . Suppose  $\psi$  is  $\lambda$ -controlled and satisfies

<span id="page-67-0"></span>
$$|\psi(x)| \leq e^{C \sum_i |x_i|^\lambda + c} \quad \text{for some } C, c > 0 \text{ and } \lambda < 2. \quad (64)$$

We have

$$\begin{aligned} \mathbb{E}_{z \sim \mathcal{N}(0,1)} |\psi_\alpha(z)|^q &\leq \mathbb{E}_z \left[ e^{Cq(|\omega_\alpha| + \sigma z^\lambda + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + cq} \right] \\ &\leq \mathbb{E}_z \left[ e^{Cq2^\lambda(|\omega_\alpha| + |\sigma z^\lambda| + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + cq} \right] \\ &= e^{Cq2^\lambda(|\omega_\alpha| + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + cq} \mathbb{E}_z \left[ e^{Cq2^\lambda \sigma^\lambda |z|^\lambda} \right] \\ &= e^{Cq2^\lambda(|\omega_\alpha| + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + cq} R \end{aligned}$$

where  $R = C_\lambda^1(Cq2^\lambda \sigma^\lambda) > 0$  is deterministic and  $C_\lambda^k$  is as defined in [Lemma G.10](#). Now,

$$|\omega_\alpha|^\lambda = \left| \sum_{i=1}^r v_i \hat{g}_\alpha^i \right|^\lambda \leq r^\lambda \sum_{i=1}^r |v_i|^\lambda |\hat{g}_\alpha^i|^\lambda.$$

Additionally, almost surely,  $|v_i| < |\hat{v}_i| + 1$ , for all  $i \in [r]$  simultaneously, for large enough  $n$  because  $v_i \xrightarrow{\text{a.s.}} \hat{v}_i$ . Let  $L = Cq2^\lambda r^\lambda \max_{i=1}^r (|\hat{v}_i| + 1)$  and  $L' = cq$ , where  $C, c$  are as in [Eq. \(64\)](#). Then, almost surely, for large enough  $n$ , for all  $z^1, \dots, z^{m-1} \in \mathbb{R}$ ,

$$e^{Cq2^\lambda((|\sum_{i=1}^r v_i z^i|^\lambda + \sum_{i=1}^{m-1} |z^i|^\lambda) + cq)} \leq e^{L' + L \sum_{i=1}^{m-1} |z^i|^\lambda} \stackrel{\text{def}}{=} \hat{\psi}(z^1, \dots, z^{m-1}).$$

Obviously  $\hat{\psi}$  is  $\lambda$ -controlled. Then, again a.s. for large enough  $n$ , simultaneously for all  $\alpha$ ,

$$\begin{aligned} \mathbb{E}_{z \sim \mathcal{N}(0,1)} |\psi_\alpha(z)|^q &\leq R \hat{\psi}(g_\alpha^1, \dots, g_\alpha^{m-1}), \quad \text{so that} \\ \frac{1}{n} \sum_{\alpha=1}^n \mathbb{E}_{z \sim \mathcal{N}(0,1)} |\psi_\alpha(z)|^q &\leq R \frac{1}{n} \sum_{\alpha=1}^n \hat{\psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) \xrightarrow{\text{a.s.}} R \mathbb{E}_Z \hat{\psi}(Z) \end{aligned}$$

as  $n \rightarrow \infty$ , by induction hypothesis, where  $Z \sim \mathcal{N}(\mu, \Sigma)$ . Consequently, almost surely, the  $U$  in [Eq. \(63\)](#) (as a function of  $g^1, \dots, g^{m-1}$ ) is uniformly bounded in  $n$ . Applying [Lemma G.1](#) for large enough  $q$  yields the result.

<span id="page-67-1"></span>

### H.5.3 B Converges Almost Surely to 0

In this section we show  $\mathbf{B} \xrightarrow{\text{a.s.}} 0$ . The main insight here is integrating a function against Gaussian induces smoothness in the function. We will assume that  $\hat{\sigma} > 0$ , so that  $\sigma > 0$  almost surely for large enough  $n$ . This is because  $\hat{\sigma} = 0$  implies that  $g^m$  is in the linear span of  $\{g^1, \dots, g^{m-1}\}$  almost surely by [Lemma H.4](#), and [Moments\(m\)](#) then holds trivially.

For each  $\alpha \in [n]$ ,  $w \in \mathbb{R}$ ,  $\tau \geq 0$ , let

$$\Psi_\alpha(w; \tau^2) \stackrel{\text{def}}{=} \mathbb{E}_{z \sim \mathcal{N}(0,1)} \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, w + \tau z).$$

(Here and in all that follows,  $\tau^2$  is the square of  $\tau$ , and the 2 is not an index). This is a random function, with randomness induced by  $g^1, \dots, g^{m-1}$ .

By [Lemma G.3](#),  $\Psi_\alpha$  is differentiable in  $w$ , and

$$\partial_w \Psi_\alpha(w; \tau^2) = \tau^{-1} \mathbb{E}_{z \sim \mathcal{N}(0,1)} z \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, w + \tau z).$$

We can obtain the following smoothness condition on  $\Psi_\alpha$ .

<!-- page 69 -->

**Lemma H.9.** For any  $w, \tau, \epsilon \in \mathbb{R}$  with  $\epsilon, \tau > 0$ ,

$$|\Psi_\alpha(w; \tau^2) - \Psi_\alpha(w + \epsilon; \tau^2)| \leq |\epsilon| \tau^{-1} R(\tau) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) e^{C4^\lambda(|w|^\lambda + |\epsilon|^\lambda)},$$

where  $\hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) \stackrel{\text{def}}{=} e^{C2^\lambda \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda + c}$  and  $R(\tau) \stackrel{\text{def}}{=} \mathbb{E}_z |z| e^{C2^\lambda \tau^\lambda |z|^\lambda}$ .

*Proof.* Clearly, with  $z \sim \mathcal{N}(0, 1)$ ,

$$\begin{aligned} |\partial_w \Psi_\alpha(w; \tau^2)| &\leq \tau^{-1} \mathbb{E}_z |z\psi(g_\alpha^1, \dots, g_\alpha^{m-1}, w + \tau z)| \\ &\leq \tau^{-1} \mathbb{E}_z |z| e^{C(|w+\tau z|^\lambda + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + c} \\ &\leq \tau^{-1} \mathbb{E}_z |z| e^{C2^\lambda(|w|^\lambda + \tau^\lambda |z|^\lambda + \sum_{i=1}^{m-1} |g_\alpha^i|^\lambda) + c} \\ &= \tau^{-1} \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) R(\tau) e^{C2^\lambda |w|^\lambda}. \end{aligned}$$

Then

$$\begin{aligned} &|\Psi_\alpha(w; \tau^2) - \Psi_\alpha(w + \epsilon; \tau^2)| \\ &\leq \left| \int_w^{w+\epsilon} d\xi \partial_\xi \Psi_\alpha(\xi; \tau^2) \right| \\ &\leq \tau^{-1} R(\tau) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) \int_w^{w+\epsilon} d\xi e^{C2^\lambda |\xi|^\lambda} \\ &= \tau^{-1} R(\tau) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) \int_0^\epsilon d\xi e^{C2^\lambda |w+\xi|^\lambda} \\ &\leq \tau^{-1} R(\tau) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) \int_0^\epsilon d\xi e^{C4^\lambda |w|^\lambda} e^{C4^\lambda |\xi|^\lambda} \\ &= \tau^{-1} R(\tau) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) e^{C4^\lambda |w|^\lambda} |\epsilon| e^{C4^\lambda |\epsilon|^\lambda}. \end{aligned}$$

□

Therefore, with  $z \sim \mathcal{N}(0, 1)$ ,

$$\begin{aligned} &\left| \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r v_i \hat{g}_\alpha^i + \sigma z) \right] - \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i + \sigma z) \right] \right| \\ &= \left| \Psi_\alpha \left( \sum_{i=1}^r v_i \hat{g}_\alpha^i; \sigma^2 \right) - \Psi_\alpha \left( \sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i; \sigma^2 \right) \right| \\ &\leq \sigma^{-1} R(\sigma) \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1}) e^{C4^\lambda(|\sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i|^\lambda + |\epsilon|^\lambda)} |\epsilon|_\alpha, \end{aligned}$$

where  $\epsilon_\alpha \stackrel{\text{def}}{=} \sum_{i=1}^r (v_i - \hat{v}_i) \hat{g}_\alpha^i$ . Because  $\hat{\Psi}$  is  $\lambda$ -controlled,

$$\frac{1}{n} \sum_{\alpha=1}^n \hat{\Psi}(g_\alpha^1, \dots, g_\alpha^{m-1})$$

converges almost surely to a deterministic limit. At the same time, since  $v_i \xrightarrow{\text{a.s.}} \hat{v}_i$ , we also have  $\epsilon_\alpha \xrightarrow{\text{a.s.}} 0$  as  $n \rightarrow \infty$ , so that

$$\frac{1}{n} \sum_{\alpha=1}^n \left| \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r v_i \hat{g}_\alpha^i + \sigma z) \right] - \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i + \sigma z) \right] \right| \xrightarrow{\text{a.s.}} 0.$$

A similar argument shows that we can replace  $\sigma$  with  $\hat{\sigma}$ :

$$\frac{1}{n} \sum_{\alpha=1}^n \left| \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i + \sigma z) \right] - \mathbb{E}_z \left[ \psi(g_\alpha^1, \dots, g_\alpha^{m-1}, \sum_{i=1}^r \hat{v}_i \hat{g}_\alpha^i + \hat{\sigma} z) \right] \right| \xrightarrow{\text{a.s.}} 0.$$

By triangular inequality, these limits show that  $B \xrightarrow{\text{a.s.}} 0$  as desired.

<!-- page 70 -->

<span id="page-69-0"></span>

## I Proof of NETSOR+ Master Theorem

In this section we describe how to augment the proof of Theorem E.3 given in Appendix H to yield the proof of Theorem C.4. The key points to note here are 1) the presence of LinComb rules in NETSOR+ but not in NETSOR− , 2) the rank stability assumption Assumption C.3 used in Theorem C.4, and 3) an additional term in Eq. (62) due to fluctuations in the parameter Θ.

## I.1 LinComb

As remarked in Remark E.2, any usage of LinComb in a NETSOR+ program can be absorbed into downstream nonlinearities or be expressed as Nonlin+ rule. So WLOG, we can assume that the NETSOR+ program has no applications of LinComb.

## I.2 Rank Stability

By **Remark C.6**, we see that rank stability assumption is necessary for the NETSOR<sup>+</sup> Master Theorem. Whereas in **Appendix H**, we had to intricately weave together an induction on rank stability (more generally, **CoreSet**) and an induction on moment convergence (**Moments**), here to show **Theorem C.4**, we just need 1) to induct on **Moments** and 2) to invoke **Assumption C.3** whenever we need to use **Lemma H.4**, which is when we need to show that pseudo-inverse commutes with almost surely limit, such as in **Proposition H.1**, and when we need to ensure either  $\sigma$  is almost surely 0 or is almost surely positive, as in **Appendix H.5.3**.

<span id="page-69-1"></span>

## I.3 Fluctuation of the Parameters

When we have parameters in nonlinearities, Eq. (62) needs to be modified to contain an additional term D:

$$\left| \frac{1}{n} \sum_{\alpha=1}^n \psi(g_{\alpha}^1, \dots, g_{\alpha}^m; \Theta) - \mathbb{E}_{Z \sim \mathcal{N}(\mu, \Sigma)} \psi(Z; \hat{\Theta}) \right| \leq D + A + B + C$$

where

D def = n 1 Xn 1 ψ(g 1 α, . . . , gm α ; Θ) − ψ(g 1 α, . . . , gm α ; Θ) ˚

and A, B, C are as in Eq. (62) but replacing  $\psi(-)$  there with  $\psi(-; \hat{\Theta})$ . Because  $\psi(-; -)$  is parameter-controlled at  $\hat{\Theta}$  by assumption,  $\psi(-; \hat{\Theta})$  is controlled, and A, B, C  $\xrightarrow{\text{a.s.}} 0$  with the same arguments as before (except using rank stability assumption Assumption C.3 where appropriate, instead of CoreSet).

## Now, by the other property of parameter-control, we have

$$\begin{aligned} D &\leq \frac{1}{n} \sum_{\alpha=1}^n \left| \psi(g_{\alpha}^1, \dots, g_{\alpha}^m; \Theta) - \psi(g_{\alpha}^1, \dots, g_{\alpha}^m; \hat{\Theta}) \right| \\ &\leq \frac{1}{n} \sum_{\alpha=1}^n f(\Theta) \bar{\psi}(g_{\alpha}^1, \dots, g_{\alpha}^m) \end{aligned}$$

$$= f(\Theta) \frac{1}{n} \sum_{\alpha=1}^n \bar{\psi}(g_{\alpha}^1, \dots, g_{\alpha}^m)$$

for some controlled  $\bar{\psi} : \mathbb{R}^m \rightarrow \mathbb{R}$  and some  $f : \mathbb{R}^l \rightarrow \mathbb{R}^{\geq 0} \cup \{\infty\}$  that is continuous at  $\dot{\Theta}$  and has  $f(\dot{\Theta}) = 0$  (where  $\bar{\psi}$  and  $f$  can both depend on  $\dot{\Theta}$ ). Since  $\Theta \xrightarrow{\text{a.s.}} \dot{\Theta}$ , we have  $f(\Theta) \xrightarrow{\text{a.s.}} 0$ . In addition, by **Moments**,  $\frac{1}{n} \sum_{\alpha=1}^n \bar{\psi}(g_{\alpha}^1, \dots, g_{\alpha}^m)$  converges a.s. as well to a finite constant. Therefore,

D a.s. −−→ 0

<!-- page 71 -->

```
program := stmt* stmt := Input var :: type
  | var := expr :: type
expr := MatMul (var, var )
  | fun( var* )
var := ⟨ id ⟩ fun := ⟨ function  $\mathbb{R}^k \rightarrow \mathbb{R}$  for some  $k \geq 0$  ⟩ type := G(nat) | H(nat) | A(nat, nat) nat := ⟨ any integer  $\geq 1$  ⟩
```

<span id="page-70-1"></span>

Figure 4: NETSOR− Grammar; see Definition E.1.

| expr : type                                                                                                                                                                                                                         | var := expr :: type |                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-------------------------------------------------------------------------------|
| var : type                                                                                                                                                                                                                          |                     |                                                                               |
| a: \$\mathbf { A } ( n _ 1 , n _ 2 ) \quad \mathbf { h } : \mathbf { H } ( n _ 2 ) \quad \underline { \mathbf { g } _ 1 , \dots , \mathfrak { g } _ k : \mathbf { G } ( n ) \quad f : \mathbb { R } ^ k \rightarrow \mathbb { R }\$ |                     |                                                                               |
| MatMul(a, h) : G(n1)                                                                                                                                                                                                                |                     | \$f ( \mathbf { g } _ 1 , \dots , \mathbf { g } _ k ) : \mathbf { H } ( n )\$ |

Figure 5: NETSOR− Inference Rules

## I.4 Summary

The proof of [Theorem C.4](#), WLOG for programs without [LinComb](#), would proceed as follows: We induct on [Moments](#) with the same setup as [Appendix H.2](#), except using [Assumption C.3](#) for [Proposition H.1](#). Then we prove the inductive step for [Moments](#) as in [Appendix H.5](#). We modify [Eq. \(62\)](#) to add a term  $D$  as in [Appendix I.3](#), which goes to 0 a.s. as argued there. The same arguments for  $A, B, C$   $\xrightarrow{\text{a.s.}} 0$ , exhibited in [Appendix H.5](#) still hold, except that in the proof of  $B$   $\xrightarrow{\text{a.s.}} 0$ , we apply [Assumption C.3](#) (instead of [Lemma H.4](#)) to allow us to assume  $\hat{\sigma} > 0$  and  $\sigma > 0$  almost surely.

<span id="page-70-0"></span>

## J

## Formal Specification of Tensor Programs

In the main text, we have adopted an informal approach to specifying the NETSOR language and its siblings, in order to make the material accessible to a wide audience. Here we give the formal specifications for NETSOR− (Figs. 4 to 6), NETSOR (Figs. 7 to 9), and self-parametrized NETSOR+ (Figs. 10 to 12). For ease of presentation, we have represented matrix multiplication explicitly via an operation MatMul (likewise for Moment in self-parametrized NETSOR+ ), and have we used double colon :: instead of single colon : for type annotation.

<span id="page-70-2"></span>
$$\frac{[\mathbf{a}] = W \in \mathbb{R}^{n_1 \times n_2} \quad [\mathbf{h}] = v \in \mathbb{R}^{n_2}}{\forall i \in [k], [\mathbf{g}_i] = v_i \in \mathbb{R}^n} \quad \frac{[\mathbf{f}] = f : \mathbb{R}^k \rightarrow \mathbb{R}}{\forall i \in [k], [\mathbf{g}_i] = v_i \in \mathbb{R}^n}$$

$$\frac{[\text{MatMul}(a, h)]] = Wv}{[\text{f}(g_1, \dots, g_k)]] = u \in \mathbb{R}^n \text{ with } u_\alpha = f(v_{1\alpha}, \dots, v_{k\alpha})}$$
Figure 6: NETSOR<sup>-</sup> Semantics

<!-- page 72 -->

```
program := stmt* stmt := Input var :: type
  | var := expr :: type
expr := MatMul (var, var )
  | fun( var* )
  | var (+ var)+
var := < id > fun := < function  $\mathbb{R}^k \rightarrow \mathbb{R}$  for some  $k \geq 0$  > type := G(nat) | H(nat) | A(nat, nat) nat := < any integer  $\geq 1$  >
```

<span id="page-71-0"></span>Figure 7: NETSOR Grammar; see Definition 4.1. Compared to NETSOR− grammar, the only new item is LinComb in expr.

$$\frac{\text{expr : type} \quad \text{var := expr :: type}}{\text{var : type}}$$
$$\frac{a : \mathbf{A}(n_1, n_2) \quad \mathbf{h} : \mathbf{H}(n_2)}{\mathbf{MatMul}(a, \mathbf{h}) : \mathbf{G}(n_1)} \quad \frac{\mathbf{g}_1, \dots, \mathbf{g}_k : \mathbf{G}(n) \quad \mathbf{f} : \mathbb{R}^k \rightarrow \mathbb{R}}{\mathbf{f}(\mathbf{g}_1, \dots, \mathbf{g}_k) : \mathbf{H}(n)} \quad \frac{\mathbf{g}_1, \dots, \mathbf{g}_k : \mathbf{G}(n)}{\mathbf{g}_1 + \dots + \mathbf{g}_k : \mathbf{G}(n)}$$
Figure 8: NETSOR Inference Rules

<span id="page-71-1"></span>
$$\frac{\begin{bmatrix} a \end{bmatrix} = W \in \mathbb{R}^{n_1 \times n_2} \quad \begin{bmatrix} h \end{bmatrix} = v \in \mathbb{R}^{n_2}}{\text{[MatMul}(a, h)] = Wv} \quad \forall i \in [k], \begin{bmatrix} g_i \end{bmatrix} = v_i \in \mathbb{R}^n \quad \begin{bmatrix} f \end{bmatrix} = f : \mathbb{R}^k \rightarrow \mathbb{R} \quad \frac{}{\text{[}f(g_1, \dots, g_k)] = u \in \mathbb{R}^n \text{ with } u_\alpha = f(v_{1\alpha}, \dots, v_{k\alpha})}$$

$$\frac{\forall i \in [k], [g_i] = v_i \in \mathbb{R}^n}{[g_1 + \cdots + g_k] = v_1 + \cdots + v_k \in \mathbb{R}^n}$$
**Figure 9: NETSOR Semantics**

<!-- page 73 -->

<span id="page-72-0"></span>

```
program ::= stmt*

stmt ::= Input var :: type
  | var ::= expr :: type

expr ::= MatMul (var, var )
  | fun( var* ; var* )
  | var (+ var)+
  | Moment(fun; var*; var*)

var ::= ⟨ id ⟩

fun ::= ⟨ parametrized function  $\mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$  for some  $k, l \geq 0$  ⟩

type ::= C | G(nat) | H(nat) | A(nat, nat)

nat ::= ⟨ any integer  $\geq 1$  ⟩
```

Figure 10: Self-Parametrized NETSOR<sup>+</sup> Grammar; see [Definition C.8](#). Compared to NETSOR grammar, we have added a new type **C** and a new expression **Moment**.

$$\begin{array}{c}
 \frac{\text{expr : type} \quad \text{var ::= expr :: type}}{\text{var : type}} \\
 \frac{a : \mathbf{A}(n_1, n_2) \quad h : \mathbf{H}(n_2) \quad g_1, \dots, g_k : \mathbf{G}(n)}{\mathbf{MatMul}(a, h) : \mathbf{G}(n_1) \quad g_1 + \dots + g_k : \mathbf{G}(n)} \\
 \frac{g_1, \dots, g_k : \mathbf{G}(n) \quad c_1, \dots, c_l : \mathbf{C} \quad f : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}}{f(g_1, \dots, g_k; c_1, \dots, c_l) : \mathbf{H}(n)} \\
 \frac{g_1, \dots, g_k : \mathbf{G}(n) \quad c_1, \dots, c_l : \mathbf{C} \quad f : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}}{\mathbf{Moment}(f; g_1, \dots, g_k; c_1, \dots, c_l) : \mathbf{C}}
 \end{array}$$

Figure 11: Self-Parametrized NETSOR<sup>+</sup> Inference Rules

<span id="page-72-1"></span>
$$\begin{array}{c}
 \frac{\llbracket a \rrbracket = W \in \mathbb{R}^{n_1 \times n_2} \quad \llbracket h \rrbracket = v \in \mathbb{R}^{n_2}}{\llbracket \mathbf{MatMul}(a, h) \rrbracket = Wv} \quad \frac{\forall i \in [k], \llbracket g_i \rrbracket = v_i \in \mathbb{R}^n}{\llbracket g_1 + \dots + g_k \rrbracket = v_1 + \dots + v_k \in \mathbb{R}^n} \\
 \frac{\forall i \in [k], \llbracket g_i \rrbracket = v_i \in \mathbb{R}^n \quad \forall j \in [l], \llbracket c_j \rrbracket = c_j \in \mathbb{R} \quad \llbracket f \rrbracket = f : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}}{\llbracket f(g_1, \dots, g_k; c_1, \dots, c_l) \rrbracket = u \in \mathbb{R}^n \text{ with } u_\alpha = f(v_{1\alpha}, \dots, v_{k\alpha}; c_1, \dots, c_l)} \\
 \frac{\forall i \in [k], \llbracket g_i \rrbracket = v_i \in \mathbb{R}^n \quad \forall j \in [l], \llbracket c_j \rrbracket = c_j \in \mathbb{R} \quad \llbracket f \rrbracket = f : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}}{\llbracket \mathbf{Moment}(f; g_1, \dots, g_k; c_1, \dots, c_l) \rrbracket = \frac{1}{n} \sum_{\alpha=1}^n f(v_{1\alpha}, \dots, v_{k\alpha}; c_1, \dots, c_l)}
 \end{array}$$

Figure 12: Self-Parametrized NETSOR<sup>+</sup> Semantics

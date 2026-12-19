<!-- Converted from TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Tensor Programs IIb: Architectural Universality of Neural Tangent Kernel Training Dynamics

Greg Yang 1 \* Etai Littwin 2 \*

arXiv:2105.03703v1 [cs.LG] 8 May 2021

## Abstract

Yang (2020a) recently showed that the Neural Tangent Kernel (NTK) at initialization has an infinitewidth limit for a large class of architectures including modern staples such as ResNet and Transformers. However, their analysis does not apply to training. Here, we show the same neural networks (in the so-called NTK parametrization) during training follow a kernel gradient descent dynamics in function space, where the kernel is the infinite-width NTK. This completes the proof of the architectural universality of NTK behavior. To achieve this result, we apply the Tensor Programs technique: Write the entire SGD dynamics inside a Tensor Program and analyze it via the Master Theorem. To facilitate this proof, we develop a graphical notation for Tensor Programs.

## 1. Introduction

(Jacot et al., 2018)’s pioneering work showed that a multilayer perceptron (MLP) trained by gradient descent (GD) evolves like a linear model. This spurred a flurry of research papers using this insight to tackle the core questions in deep learning theory, from optimization to generalization in both finite and infinite width regimes. (Jacot et al., 2018)’s argument consists of two observations:

<span id="page-0-0"></span>**NTKINIT** For the output of a network  $f(\xi; w)$  with parameters  $w$  given example  $\xi$ , (Jacot et al., 2018) identified the kernel  $\mathcal{K}(\xi, \bar{\xi}) = \langle \nabla f(\xi; w), \nabla f(\bar{\xi}, w) \rangle$ , known as the *Neural Tangent Kernel (NTK)*. They showed that if  $f$  is parametrized and initialized appropriately, then  $\mathcal{K}$  converges to a deterministic kernel  $\mathring{\mathcal{K}}$  as the width of the network tends to infinity.

NTKTRAIN As the infinitely wide network is trained by gradient descent, the NTK remains frozen in its initial state, and the network evolves as by kernel gradient descent with kernel K

<span id="page-0-1"></span>\*Equal contribution 1Microsoft Research 2Apple Research. Correspondence to: Greg Yang <gregyang@microsoft.com>, Etai Littwin <elittwin@apple.com>.

In (Yang, 2020a), the NTKINIT property was proven to hold for standard architectures, meaning any composition of MLPs, recurrent neural networks (RNN), LSTMs (Hochreiter & Schmidhuber, 1997), gated recurrent unit (GRU) (Cho et al., 2014), convolutions (Fukushima, 1980; 1975; Lecun et al., 1998; 2000; Rumelhart et al., 1986), residual connections (He et al., 2016; Huang et al., 2017), batch normalization (Ioffe & Szegedy, 2015), graph neural networks (Bruna et al., 2014; Defferrard et al., 2016; Duvenaud et al., 2015; Henaff et al., 2015; Kipf & Welling, 2017) and attention (Bahdanau et al., 2015; Vaswani et al., 2017), along with arbitrary weight sharing between components. More generally, it holds for any architecture expressible in a so-called Tensor Program (Yang, 2019b;a; 2020a;b), of which the standard architectures are a subset. However, their reasoning is limited to initialization only.

A statement is architecturally universal if it holds for any reasonable neural architecture. This is an informal property, but here we will formalize it by taking reasonable to be “expressable in Tensor Programs.” By the expressiveness of such programs (Yang, 2019a; 2020a), architectural universality is a fairly robust notion that covers present (and, we expect, future) architectures comprehensively. In this terminology, (Yang, 2020a) showed that NTKINIT is architecturally universal.

Our Contribution We show the architectural universality of the entire NTK theory by proving NTKTRAIN for the same architectures discussed above, including all standard architectures. In the process, we introduce a new graphical form of Tensor Programs that is both required in our proofs and useful for the pedagogy of Tensor Programs.

The Tensor Program Series This paper follows (Yang, 2019b;a; 2020a;b; Yang & Hu, 2020) in the series. While we number this paper “IIb” right after (Yang, 2020a), we actually need the complete theoretical foundation developed in III (Yang, 2020b). See Footnote 22 for more details.

## 2. Background

Let  $f(\xi; w) \in \mathbb{R}$  denote the (scalar) output of a neural network parameterized by  $w$ , given example  $\xi$ . To understand how the output changes with a slight change in the network.

Proceedings of the 38 th International Conference on Machine Learning, PMLR 139, 2021. Copyright 2021 by the author(s).

<!-- page 2 -->

parameters  $w_0 - \delta w$ , we may naively expand the network function using the first order Taylor expansion around a base point  $w_0$ :

$$f(\xi, w_0 - \delta w) - f(\xi; w_0) \approx \langle \nabla_w f(\xi, w_0), \delta w \rangle. \quad (1)$$

Under the SGD algorithm, the weight update  $\delta w$  is given by the gradient  $\delta w = -\eta \chi(\hat{\xi}) \nabla_w f(\hat{\xi}; w_0)$  where  $\chi(\hat{\xi})$  is the loss derivative,  $\hat{\xi}$  is a sample from the training set, and  $\eta$  is the learning rate. Plugging into Eq. (1), we get:

 $f(\xi, w_0 - \delta w) - f(\xi; w_0) \approx -\eta\chi(\hat{\xi})\mathcal{K}(\xi, \hat{\xi}).$  (2)

where  $\mathcal{K}(\xi, \hat{\xi}) = \langle \nabla_w f(\xi; w_0), \nabla_w f(\hat{\xi}; w_0) \rangle$  is the NTK. The NTK theory of infinitely wide neural networks as first proposed by (Jacot et al., 2018) boils down to the the following observations: *When the width of  $f$  tend to infinity, the NTK  $\mathcal{K}$  converges to a fixed kernel  $\mathring{\mathcal{K}}$  at random initialization, independent of the specific instantiation of the weights, and remains frozen during the optimization process. Eq. (2) then gives an accurate description of the output evolution with if we substitute  $\mathcal{K}$  with  $\mathring{\mathcal{K}}$ . The seemingly complex optimization trajectory of SGD therefore reduce to the convex trajectory of kernel gradient descent with a time-independent kernel  $\mathring{\mathcal{K}}$ .*

Consider the output of the network  $f \in \mathbb{R}^D$  on the full training dataset. As shown in (Jacot et al., 2018), when the  $L2$  loss is used the evolution of the output  $f_t$  at time  $t$  under continuous time GD (i.e. gradient flow) takes a simple form.

$$f_t - f^* = e^{-\eta \mathring{\mathcal{K}}t} (f_0 - f^*).$$

where  $\mathring{\mathcal{K}} \in \mathbb{R}^{D \times D}$  is the full NTK matrix evaluated on the training data,  $f^*$  is the label function, and  $f_0$  is the output at initialization. Hence, provided  $\mathring{\mathcal{K}}$  is full rank, as  $t \rightarrow \infty$  we have that  $f_t \rightarrow f^*$ , and the network can fit the training data perfectly.

Previous Approaches vs Ours A common theme in showing NTKTRAIN for MLP is to derive high-probability bounds on the deviation of the NTK K from its initial value after training (e.g. Allen-Zhu et al. (2018); Du et al. (2018); Zou et al. (2018)).1 Obtaining these bounds usually requires developing ad hoc methods on a per-architecture basis, hindering the scalability of the method to other settings. In the present work we take a more holistic approach, leveraging the recently developed Tensor Programs framework (Yang, 2019b;a; 2020a;b). It consists of two layers of arguments: 1) The bottom layer analyzes how the distribution of (pre- )activations change throughout the course of training; this crucially leverages the mathematical machinery of the Tensor Programs Master Theorem.2 2) The top layer packages

these insights systematically via the notion of paths so as to apply to any architecture expressible by a Tensor Program. We will illustrate 1) through examples in Section 3 and 2) through figures in Section 5.1.

<span id="page-1-1"></span><span id="page-1-0"></span>**Setup and Notations** In this paper, we will consider the architecture (including depth), data, and training time to be fixed as width  $n \rightarrow \infty$ .<sup>3</sup> We describe common notations used in the remainder of the paper. For simplicity, we will consider SGD with batch size 1 and learning rate  $\eta$  (often set to 1 WLOG).<sup>4</sup> We use  $\xi_t$  to denote the input and  $\mathcal{L}_t$  to denote the loss function (absorbing the label) at step  $t$ . More generally, subscript  $t$  on any symbol means *time*  $t$ . However, for brevity, we abuse notation and shorthand  $f_t$  for  $f_t(\xi_t)$ , and, for any (pre-)activation  $x$ ,  $x_t$  for  $x_t(\xi_t)$ .

We will also write  $\chi_t$  for the loss derivative  $\mathcal{L}'_t(f_t)$ . For any vector  $x(\xi)$  we define  $\delta x_{t+1}(\xi) \stackrel{\text{def}}{=} \sqrt{n}(x_{t+1}(\xi) - x_t(\xi))$  and  $dx(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial x(\xi)}$ . We will track the evolution of  $f$  on an arbitrary input  $\tilde{\xi}^6$ . Similar to above, we shorthand  $\tilde{x}_t, \tilde{f}_t$  for  $x_t(\tilde{\xi}), f_t(\tilde{x})$ .

<span id="page-1-4"></span>

## 3. Motivating Examples

The purpose of this section is to illustrate our key ideas via simple, intuitive examples without diving into the specifics of Tensor Programs. In the process, we will gain insight into how randomness from initialization propagates over the course of training. As these examples intend to provide the reader with the proper intuition, we use informal arguments alone and relegate all formal statements to the appendix. For brevity, we will gloss over minor details or routine calculations, but interested readers can see Appendix A for these omissions.

<span id="page-1-10"></span><span id="page-1-9"></span><span id="page-1-8"></span><span id="page-1-7"></span><span id="page-1-6"></span><span id="page-1-5"></span>**Key Idea** It turns out that the random initialization and the overparametrization of weights cause each (pre-)activation vector  $x_t(\xi) \in \mathbb{R}^n$ , its gradient  $dx_t(\xi) \in \mathbb{R}^n$ , and its (scaled) change  $\delta x_t(\xi) \in \mathbb{R}^n$  every time step  $t$  to have roughly iid coordinates, not just initially but *throughout training*.<sup>7</sup> Then, as we shall demonstrate through the examples below, to track the evolution of the neural network function, it suffices to track the evolution of the coordinate distributions of  $x(\xi), dx(\xi), \delta x(\xi)$ . We write  $Z^x(\xi), Z^{dx(\xi)}, Z^{\delta x(\xi)} \in \mathbb{R}$  for the random variables corresponding to such coordinate distributions.<sup>8</sup>

<sup>3</sup>They will affect the rate of convergence to the infinite-width limit, but since we are only concerned with whether convergence occurs, they do not appear in our theorem statements here.

<sup>4</sup>This generalizes readily to any batch size and learning rate.

<sup>5</sup>We will not refer to the *function*  $x_t : \xi \rightarrow x_t(\xi)$  (likewise for  $f_t, \chi_t$ ), so this abuse of notation should cause no confusion.

<sup>6</sup>It might help to think of  $\xi$  as some *test sample*, but it can also fall in the training set.

<sup>7</sup>This is a consequence of the Tensor Program Master Theorem.

<sup>8</sup>As we will explain below, different  $Z$ s may correlate, reflecting correlations between corresponding vectors.

<span id="page-1-2"></span>

1 In the original NTK paper (Jacot et al., 2018), the limit is taken as each layer width goes to infinity sequentially, which already doesn’t make sense for weight-tied architectures like RNNs.

<span id="page-1-3"></span>

2 In particular, we need to use the Master Theorem in (Yang, 2020b), so (Yang, 2020a) could not have obtained NTKTRAIN at the same time as NTKINIT.

<!-- page 3 -->

Our goal is to derive, from these insights,

<span id="page-2-4"></span>**Claim 3.1.** *In the large width limit,  $\tilde{f}_t = f_t(\tilde{\xi})$  changes by*

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = -\mathring{\chi}_t \mathring{\mathcal{K}}(\tilde{\xi}, \xi_t) \quad (3)$$

*at step  $t$ , where  $\mathring{\mathcal{K}}$  is the limiting NTK of the architecture and  $\mathring{\chi}_t = \mathcal{L}'_t(\lim_n f_t)$  is the loss derivative.*

We start with an example derivation for 1-hidden-layer MLP, before moving on to 2-hidden-layers, where the mathematics quickly become much more involved.

<span id="page-2-10"></span>

## 3.1. 1 Hidden Layer

Consider a 1-hidden-layer network with nonlinearity $\phi$:

$$f = V^\top x, \quad x = \phi(h), \quad h = U\xi$$

where  $\xi \in \mathbb{R}^d$ ,  $U = \frac{u}{\sqrt{d}} \in \mathbb{R}^{n \times d}$ ,  $V = \frac{v}{\sqrt{n}} \in \mathbb{R}^{n \times 1}$ , for trainable parameter tensor $u$, initialized iid from $\mathcal{N}(0, 1)$. In the interest of clarity we assume the output layer is not trained, and $d = 1$.

For a vector  $v \in \mathbb{R}^n$ , let  $v = \Theta(n^a)$  mean that “ $v$  has coordinates of order  $n^a$  when  $n$  is large”<sup>9</sup>; likewise for  $o(n^a)$ , etc. Recall the notations  $x_t = x_t(\xi_t)$ ,  $\tilde{x}_t = x_t(\tilde{\xi})$ ,  $\delta x_t = \sqrt{n}(x_t - x_{t-1})$  and likewise for  $h_t, \tilde{h}_t, \delta h_t$ . The key insights are as follows:

**Preliminary Calculations** It turns out  $\tilde{x}_{t+1} - \tilde{x}_t = \Theta(1/\sqrt{n}) = o(1)$  so  $\delta \tilde{x}_{t+1} = \sqrt{n}(\tilde{x}_{t+1} - \tilde{x}_t)$  has  $\Theta(1)$  coordinates. Likewise for  $\delta \tilde{h}_{t+1}$ . Consequently, for any  $t$  and input  $\xi$ , by telescoping,

$$h_t(\xi) = h_0(\xi) + o(1). \quad (4)$$

Using  $\nabla_u f = \frac{1}{\sqrt{n}} dh_t \xi_t^\top$  and  $dh_t = \phi'(h_t) \odot v$ , we have:

$$\delta \tilde{h}_{t+1} = -\chi_t \xi_t^\top \tilde{\xi} \phi'(h_t) \odot v. \quad (5)$$

Also,  $\delta \tilde{x}_{t+1} = \sqrt{n}(\phi(\tilde{h}_t + \frac{\delta \tilde{h}_{t+1}}{\sqrt{n}}) - \phi(\tilde{h}_t))$ . Since  $\delta \tilde{h}_{t+1} = \Theta(1)$ , by intuitive Taylor expansion, we have

$$\delta \tilde{x}_{t+1} \approx \phi'(\tilde{h}_t) \odot \delta \tilde{h}_{t+1}. \quad (6)$$

The change in the output on example  $\tilde{\xi}$  from step  $t$  to step  $t + 1$  is given by:

$$\tilde{f}_{t+1} - \tilde{f}_t = V^\top (\tilde{x}_{t+1} - \tilde{x}_t) = v^\top \delta \tilde{x}_{t+1} / n \quad (7)$$

<span id="page-2-0"></span>**IID Coordinates** By definition  $v$  has iid coordinates. It turns out  $h_t(\xi), \delta h_t(\xi)$  (likewise for  $x$ ) all have approx. iid

<sup>9</sup> More rigorously, we mean that  $\|v\|^2/n = \Theta(n^{2a})$ . Note this is *different* from the common interpretation that  $\|v\| = \Theta(n^a)$ .

<span id="page-2-6"></span>coordinates of size  $\Theta(1)$  as well.<sup>10</sup> Let  $Z^{\delta \tilde{x}_t}, Z^v$  denote the random variables encoding the corresponding coordinate distributions; likewise for the other vectors. Note that  $Z^{\delta \tilde{x}_t}, Z^v$  will in general be correlated, reflecting the coordinatewise correlation between  $v$  and  $\delta \tilde{x}_t$ .

Law of Large Numbers and Eqs. (5) and (7) imply,

<span id="page-2-8"></span><span id="page-2-7"></span>
$$\begin{aligned} \lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t &= \mathbb{E} Z^v Z^{\delta \tilde{x}_{t+1}} && (8) \\ &= -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \, \mathbb{E} \phi'(Z^{\tilde{h}_t}) \phi'(Z^{h_t}) (Z^v)^2. && (9) \end{aligned}$$

where  $\mathring{\chi}_t = \mathcal{L}'_t(\lim_n f_t)$  as in [Claim 3.1](#).

**Kernel Expression as Gaussian Expectation** By Eq. (4), in the  $n \rightarrow \infty$  limit,  $Z^{\tilde{h}_t} = Z^{h_0(\tilde{\xi})}$  and  $Z^{h_t} = Z^{h_0(\xi_t)}$ . They are independent from  $Z^v$  and jointly Gaussian with variances  $\|\tilde{\xi}\|^2$ ,  $\|\xi_t\|^2$  and covariance  $\tilde{\xi}^\top \xi_t$ . So (using the initialization of  $v$  to simplify  $\mathbb{E}(Z^v)^2 = 1$ ),

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \mathbb{E} \phi'(Z^{h_t}) \phi'(Z^{\tilde{h}}) \quad (10)$$

This can easily be seen to be Eq. (3) (recall we assumed for simplicity the output layer V is not trained).

Summary Our strategy so far has been computing the form of $Z^{\delta\tilde{x}_t}$ and plugging it into Eq. (8) to compute the dynamics of the output in the limit. Note that our approach differs from previous work which mainly focus on proving a bound on the change of the NTK post training. As the architecture gets more complex, bounding the NTK movement becomes quite complex, but our approach easily scales due to the automation provided by the Tensor Programs framework (see Section 4).

<span id="page-2-5"></span><span id="page-2-2"></span>In the previous example, the coordinate distribution $Z^{\tilde{x}_t}$ took a fairly simple form, which allowed us to intuitively compute the expectation $\mathbb{E} Z^{\tilde{x}_t} Z^v$. Before introducing a method for computing coordinate distributions in a general architecture, we move on to a slightly more involved ar- chitecture, with the intention of highlighting the intuition behind the general case.

<span id="page-2-11"></span>

## 3.2. 2 Hidden Layers

<span id="page-2-9"></span>In this example we consider a model of the form:

$$\begin{aligned} f &= V^\top x, \quad x = \phi(h), \quad h = Wz \\ z &= \phi(g), \quad g = U\xi \end{aligned}$$

<span id="page-2-3"></span>where  $U = \frac{u}{\sqrt{d}} \in \mathbb{R}^{n \times d}$ ,  $W = \frac{w}{\sqrt{n}} \in \mathbb{R}^{n \times n}$ ,  $V = \frac{v}{\sqrt{n}} \in \mathbb{R}^{n \times 1}$, for trainable parameters $u, w$, initialized iid from a

<span id="page-2-1"></span><sup>10</sup>Technically, they have iid coordinates only after conditioning on the initial function (GP) $f_0$. Likewise, when we take expectation in this example (e.g. Eqs. (9) and (17)), it’s a conditional expectation of this kind. See Appendix D.1.1 for a rigorous treatment. However, to convey the main intuition, we gloss over this technicality here.

<!-- page 4 -->

normal distribution. As before we assume the last layer is not trained, and $d = 1$.

Again, we want to establish [Claim 3.1](#) for this model. As in the 1-hidden-layer example, the dynamics of the output in the limit is still given by [Eq. \(8\)](#). This time around, the second hidden layer adds nontrivial complexity when evaluating the expectation  $\mathbb{E} Z^v Z^{\delta \tilde{x}_{t+1}}$ . As we shall see, this complexity arises from the dependency of  $\tilde{x}$  on the  $n \times n$  matrices  $w$  and  $w^\top$ , which will make it *wrong* to naively apply LLN arguments. Resolving this complexity will pave the way to a general strategy which we will then be able to apply in any arbitrary architecture. We now apply the same insights as in the 1-hidden-layer MLP. Namely:

- • Eq. (4) continues to hold with  $h$  replaced by any of  $\{x, h, z, g\}$ .
- • After some brief calculations, with  $dh_t$  denoting the scaled gradient  $\sqrt{n} \nabla_{h_t} f$ ,
   
  $$\delta \tilde{g}_{t+1} \approx -\chi_t \xi_t^\top \tilde{\xi} \phi'(g_t) \odot (W^\top dh_t) \quad (11)$$

  $$\delta \tilde{h}_{t+1} \approx W \delta \tilde{z}_{t+1} - \chi_t \frac{z_t^\top \tilde{z}_t}{n} \phi'(h_t) \odot v. \quad (12)$$
- • As in the 1-hidden-layer case, for all  $x \in \{g, z, h, x\}$ ,  $x_t(\xi), \delta x_t(\xi)$  have iid coordinates of size  $\Theta(1)$ , as does  $v$  by definition.<sup>11</sup> Let  $Z^{\delta \tilde{x}_t}, Z^v$  denote the (generally correlated) random variables encoding the corresponding coordinate distributions.
- • As in Eq. (7), by naive Taylor expansion we have:
   
  $$\delta \tilde{z}_{t+1} \approx \phi'(\tilde{g}_t) \odot \delta \tilde{g}_{t+1}. \quad (13)$$

- • Eqs. (6) and (7) in the 1-hidden-layer case continue to hold here. Then by Eq. (12) and Law of Large Numbers,

$$\begin{aligned} \lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t &= \mathbb{E} Z^v Z^{\delta \tilde{x}_{t+1}} && (14) \\ &= -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \, \mathbb{E}[Z^{z_t} Z^{\tilde{z}}] \, \mathbb{E}[\phi'(Z^{h_t}) \phi'(Z^{\tilde{h}})] && (15) \\ &\quad - \mathring{\chi}_t \xi_t^\top \tilde{\xi} \, \mathbb{E}[\phi'(Z^{\tilde{h}_t}) Z^{W \delta \tilde{z}_{t+1}} Z^v]. && (16) \end{aligned}$$

where  $\mathring{\chi}_t = \mathcal{L}'_t(\lim_n f_t)$  as in **Claim 3.1**.

In this expression, the first term (Eq. (15)) can easily be seen to correspond to the contribution from $w$ to the NTK. It remains to show that the second (Eq. (16)) corresponds to the contribution from $u$.

<span id="page-3-1"></span>Challenge of Analyzing Eq. (16) To do this, we must reason about the coordinate distribution of $W\delta\tilde{z}_{t+1}$ (encoded by random variable $Z^{W\delta\tilde{z}_{t+1}}$) and compute the expectation in Eq. (16). To understand why this represents a 11Again, this is technically true only after conditioning on $f_0$; see Footnote 10.

greater challenge than it might first appear, note that from  $\delta \tilde{z}_{t+1} \approx \phi'(\tilde{g}_t) \odot \delta \tilde{g}_{t+1}$  (Eq. (13)), the term  $W \delta \tilde{z}_{t+1}$  hides within itself a dependency on  $W^\top dh_t$  through  $\delta \tilde{g}$  (Eq. (11)). While at  $t = 0$ , we may assume  $W^\top$  be independent of  $W$  and obtain the correct results (Gradient Independent Assumption (Yang & Schoenholz, 2017; Yang, 2020a)), this is no longer the case for  $t > 0$ :  $Z^{W \delta \tilde{z}_{t+1}}$  will be nontrivially correlated with  $\phi'(Z^{\tilde{h}_t})$  and  $Z^v$  (which would be false if  $W^\top$  can be assumed independent of  $W$ ). We will give some intuition why later in Eq. (20). Now, what is this dependence exactly?

<span id="page-3-9"></span>Claim 3.2. *Based on the above discussion and some easy calculations,  $\delta \tilde{z}_{t+1}$  can be written as  $\Phi(W^\top dh_t)$  for some  $\Phi : \mathbb{R} \rightarrow \mathbb{R}$  applied coordinatewise (which will depend on other vectors not of the form  $W^\top \bullet$ ). Then it turns out*<sup>11</sup>

<span id="page-3-0"></span>
$$Z^{W \delta \tilde{z}_{t+1}} = G + Z^{dh_t} \, \mathbb{E} \frac{\partial Z^{\delta \tilde{z}_{t+1}}}{\partial Z^{W^\top dh_t}}, \quad (17)$$

<span id="page-3-6"></span><span id="page-3-2"></span>
*where  $G$  is some Gaussian variable independent from  $Z^v$ , and*  $\frac{\partial Z^{\delta \tilde{z}_{t+1}}}{\partial Z^{W^\top dh_t}} \stackrel{\text{def}}{=} \Phi'(Z^{W^\top dh_t})$ .

**Getting Claim 3.1**  Thus, from Eqs. (11) and (13), it follows that:

$$Z^{\delta \tilde{z}_{t+1}} = -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \, \phi'(Z^{\tilde{g}_t}) \phi'(Z^{g_t}) Z^{W^\top dh_t} \quad (18)$$

$$\mathbb{E} \frac{\partial Z^{\delta \tilde{z}_{t+1}}}{\partial Z^{W^\top dh_t}} = -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \, \mathbb{E}[\phi'(Z^{\tilde{g}_t}) \phi'(Z^{g_t})]. \quad (19)$$

<span id="page-3-5"></span>Plugging into Eqs. (14) and (17), followed by some straight- forward calculation, then yields Claim 3.1.

<span id="page-3-8"></span>**Intuition behind Claim 3.2** Eq. (17) may appear cryptic at first, so let's give some intuition using an example. Suppose  $\Phi$  in Claim 3.2 is actually identity. For brevity, we set  $\mathbf{x} = dh_t, \mathbf{y} = \delta \tilde{z}_{t+1} \in \mathbb{R}^n$ . Then, following straightforward calculation,  $W\mathbf{y} = WW^\top \mathbf{x}$  has coordinates

<span id="page-3-4"></span><span id="page-3-3"></span>
$$(W\mathbf{y})_\alpha = \sum_{\gamma \neq \alpha} \mathbf{x}_\gamma \sum_{\beta=1}^n W_{\alpha\beta} W_{\gamma\beta} + \sum_{\beta=1}^n (W_{\alpha\beta})^2 \mathbf{x}_\alpha \quad (20)$$

<span id="page-3-7"></span>Now, the second sum converges via LLN to  $\mathbf{x}_\alpha$  as  $n \rightarrow \infty$ . On the other hand, the first sum will converge via CLT to  $\mathcal{N}(0, \lim \|\mathbf{x}\|^2/n)$ . Thus, in terms of  $Z_s$ , we have

$$Z^{W\mathbf{y}} = G + Z^{\mathbf{x}} = G + Z^{\mathbf{x}} \mathbb{E} \Phi' \quad (21)$$

for some Gaussian $G$; this corresponds directly to Eq. (17).<sup>12</sup> For general $\Phi$, a similar intuition applies after Taylor expansion of $\Phi$.

<span id="page-3-10"></span>12This example was worked out in (Yang, 2020a;b) as well, though in different contexts. Readers needing more explanation may see those works.

<!-- page 5 -->

<span id="page-4-4"></span>![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_4_Diagram_841.jpeg)

**Figure 1: Graphical form of NETSOR $\top$  programs for MLP and RNN.** An empty node corresponds to a G-var (an initial vector or a vector created by MATMUL), while a filled node corresponds to an X-var (a vector created by NONLIN). Each dashed edge corresponds to matrix multiplication by the labeled matrix. Each gate (connected by solid edges) represents a NONLIN application. The computation follows the direction of the gates (left-to-right here). Note we have  $W^1\xi$  instead of  $\xi$  as an initial vector because we only allow  $\mathbb{R}^n$  vectors; likewise for  $U\xi^i$ . For the same reason, we don’t express the network output in this graph.

**Summary** This 2-hidden-layer example proceeded much the same as the 1-hidden-layer case, with the main exception of analyzing the interaction of the  $n \times n$  Gaussian matrix  $W$  and  $W^\top$  (Eq. (16)) that occurs after taking at least 1 step of SGD. This was absent in the 1-hidden-layer case because each weight matrix has at most one side tending to infinity. Such analysis is crucial to obtaining the right results, as assuming  $W^\top$  be independent from  $W$  would imply  $f$  does not move from initialization.<sup>13</sup>

It turns out these two examples have essentially covered all of the core ideas needed to extend the analysis into arbitrary architectures. To formalize and scale up our calculations, we now turn to the *Tensor Programs* framework.

<span id="page-4-0"></span>

## 4. Tensor Programs

So far, our results have been obtained by unrolling the SGD updates on toy models with specific architectures, and using informal arguments. Obviously, these computations quickly become unmanageable when the architecture becomes more complex. The sheer amount of architectural innovations that have sprung up in recent years requires us to adopt a much more general formulation of our results. To that end, we adopt the Tensor Programs (TP) framework developed in

(Yang, 2019a; 2020a;b). In a nutshell, it provides a language for describing typical computations done in the context of neural networks, such as forward and backward propagation. It is simultaneously simple and expressive, covering all standard architectures (Yang, 2019a; 2020a). Here we review two basic forms of Tensor Programs, NETSOR $\top$  and NETSOR $\top^+$ .

<span id="page-4-7"></span>**Definition 4.1.** A NETSOR $\top$  program is just a sequence of  $\mathbb{R}^n$  vectors inductively generated via one of the following instructions from an initial set  $\mathcal{V}$  of random  $\mathbb{R}^n$  vectors and a set  $\mathcal{W}$  of random  $n \times n$  matrices

<span id="page-4-2"></span>**NONLIN** For  $x^1, \dots, x^k \in \mathbb{R}^n$  in the program and any  $\psi : \mathbb{R}^k \rightarrow \mathbb{R}$ , we can generate  $\psi(x^1, \dots, x^k) \in \mathbb{R}^n$ 

<span id="page-4-1"></span>**MATMUL** Given  $W \in \mathbb{R}^{n \times n}$  and  $x \in \mathbb{R}^n$ , we can generate  $Wx \in \mathbb{R}^n$  or  $W^\top x \in \mathbb{R}^n$ 

**Graphical Form** We propose to represent a NETSOR $\top$  program as a computational graph, where each node in the graph represents vectors (initial or generated), each (dashed) edge represents a MATMUL, and each gate represents a NONLIN. For example, Fig. 1 shows the computation graphs expressing (the forward passes of) an MLP and an RNN. We can also express the backpropagation as well (see Fig. 6). Graphically, the initial vectors are the empty nodes with only one edge coming out, toward the direction of computation. The matrices correspond to (the labels of) the dashed edges. We can also define the *output vectors* to correspond to the nodes that have only one edge coming out, *against* the direction of computation.

**Neural Network Representation** Each NETSOR $\top$  program can be thought of as computing a function  $(\mathbb{R}^n)^\mathcal{V} \times (\mathbb{R}^{n \times n})^\mathcal{W} \rightarrow \mathbb{R}^\mathcal{V}$  taking an instantiation of the initial vectors  $\mathcal{V}$  and matrices  $\mathcal{W}$  and computing the values of all output vectors  $\mathcal{V}$ . We can say a program *represents a network* if it computes the *body* of it (without the input and output layers), as exemplified by Fig. 1. This is formalized below.

<span id="page-4-6"></span>**Definition 4.2.** Consider a neural network  $f : (\mathbb{R}^d)^k \rightarrow \mathbb{R}$  with input embedding matrices  $U^1, \dots, U^k \in \mathbb{R}^{n \times d}$  (not necessarily distinct) and readout matrix  $V \in \mathbb{R}^n$ , so that  $f(\xi^1, \dots, \xi^k) = V^\top \Phi(U^1\xi^1, \dots, U^k\xi^k; \Theta)$  for some function  $\Phi(x^1, \dots, x^k; \Theta)$  with parameters  $\Theta$ . We say a NETSOR $\top$  program *represents  $f$*  if it computes  $\Phi$  (under some correspondence of  $\mathcal{V} \cup \mathcal{W}$  to  $\{x^1, \dots, x^k\} \cup \Theta$ ).<sup>14</sup>

For example, the programs in Fig. 1 resp. represent a 3-hidden-layer MLP and an RNN running for 3 steps. Note that the initial vectors correspond to a combination of input embeddings (e.g.  $W^1\xi$ ) and vector parameters (e.g. biases) and the matrices correspond to matrix parameters (e.g. weights).

<span id="page-4-3"></span>

<sup>13</sup>One can see this easily by modifying our calculations above.

<span id="page-4-5"></span>

<sup>14</sup>We only consider  $f$  with scalar output for simplicity but generalization to multi-dimensional output is straightforward.

<!-- page 6 -->

**Intuition for a Program in the Large  $n$  Limit** Typically, the vectors (resp. matrices) in a program will be sampled iid like  $\mathcal{N}(0, 1)$  (resp.  $\mathcal{N}(0, 1/n)$ ), corresponding to the “standard” initialization of neural networks.<sup>15</sup> In such cases, when  $n \rightarrow \infty$ , a program behaves as follows, in a gist:

**IID Coordinates** Any vector  $x \in \mathbb{R}^n$  in the program has roughly iid coordinates. We write  $Z^x$  for the random variable encoding this coordinate distribution. This  $Z^x$  may be correlated with  $Z^y$  for other vector  $y$  in the program, such that, for example,  $\lim_{n \rightarrow \infty} x^\top y/n = \mathbb{E} Z^x Z^y$ .

*Nonlin*  $Z^{\psi(x^1, \ldots, x^k)} = \psi(Z^{x^1}, \ldots, Z^{x^k})$.

**MatMul, without  $(W, W^\top)$ -Interaction** Consider a matrix  $W \in \mathbb{R}^{n \times n}$  in the program and any set of  $\mathbb{R}^n$  vectors  $\mathbf{X}$  not dependent on vectors of the form  $W^\top \bullet$ . Then the set of random variables  $\{Z^{Wx} : x \in \mathbf{X}\}$  are jointly Gaussian with mean zero and covariance  $\text{Cov}(Z^{Wx}, Z^{W\tilde{x}}) = \mathbb{E} Z^x Z^{\tilde{x}}$  for any  $x, \tilde{x} \in \mathbf{X}$ . If  $\bar{W} \neq W$  is another matrix in the program and  $\mathbf{Y}$  is a set of such vectors w.r.t.  $\bar{W}$ , then the set  $\{Z^{Wx} : x \in \mathbf{X}\}$  is independent from  $\{Z^{\tilde{W} y} : y \in \mathbf{Y}\}$ .

*MatMul, with $(W, W^\top)$-Interaction*  For general $x$, $Z^{Wx}$ decomposes into a sum of a Gaussian part, identical to $Z^{Wx}$ in the above case, and a correction term. This decomposition is a generalization of Eq. (17).

See Theorem B.4 for formal details.

**NETSOR$^{\top+}$  Programs** (Yang, 2019a; 2020a) showed that NETSOR$^\top$  suffices to express the forward and backward passes of most architectures such as ResNet (with Batchnorm), but Transformer and other standard architectures require adding to NETSOR$^\top$  a new “averaging” instruction<sup>16</sup> that returns the “empirical average”  $\frac{1}{n} \sum_{\alpha=1}^n x_{\alpha}$  of a vector  $x \in \mathbb{R}^n$ . In the  $n \rightarrow \infty$  limit, this scalar converges to  $\mathbb{E} Z^x$  as would be expected from the intuitions above. This extension of NETSOR$^\top$  (called NETSOR$^{\top+}$ ) also allows us to express the network output and loss derivative (e.g. in contrast to Fig. 1), which will be a technical requirement for unrolling the entirety of SGD training inside a single program, a key step in the proof of our main result. See discussion of proof formalization in Section 5. We can say a NETSOR$^{\top+}$  program *represents a network*  $f$  if it computes the body of  $f$ .

<span id="page-5-2"></span>

## 5. Universality of Kernel Dynamics

standard architecture is represented by a NETSOR$^{\top+}$ pro-

gram. Moreover,

Theorem 5.1 (Yang (2020a)). For a neural network as in Setup 5.2 below, its Neural Tangent Kernel at initialization has a well-defined infinite-width limit K.

<span id="page-5-3"></span>**Setup 5.2** (Representable NN in NTK Parametrization). Suppose a neural network  $f$  is represented by a NETSOR$^{\top+}$  program (in the sense of [Definition 4.2](#)) whose [NONLIN](#) all have polynomially bounded derivatives.<sup>17</sup> Adopt the NTK parametrization: for every matrix parameter  $W \in \mathbb{R}^{n \times n}$  of  $f$ , we factor  $W = \frac{1}{\sqrt{n}}w$  where  $w$  is the trainable parameter; likewise, for each input layer matrix  $U^i \in \mathbb{R}^{n \times d}$ , we factor  $U^i = \frac{1}{\sqrt{d}}u^i$ , and likewise the output matrix  $V = \frac{1}{\sqrt{n}}v$ , such that  $u^i, v$  are trainable. Finally, we randomly initialize all trainable parameters  $i$ id as  $\mathcal{N}(0, 1)$ .

<span id="page-5-5"></span>Our main result is to show that the SGD training of such a neural network described in [Setup 5.2](#) reduces to kernel gradient descent with kernel  $\mathring{\mathcal{K}}$  in the infinite-width limit.

**Theorem 5.3** (NTkTRAIN is Architecturally Universal). *Consider training a network  $f$  described in [Setup 5.2](#) via SGD with batch-size 1 and (WLOG) learning rate 1. Let  $\xi_t$  be the input and  $\mathcal{L}_t : \mathbb{R} \rightarrow \mathbb{R}$  be the loss function (absorbing the label) at time  $t$ . Suppose  $\mathcal{L}_t$  is continuous for all  $t$ . Then, for any  $\xi$  and  $t$ ,  $f_t(\xi)$  converges almost surely to a random variable  $\mathring{f}_t(\xi)$  as width  $\rightarrow \infty$ , such that*

<span id="page-5-6"></span>$$\mathring{f}_{t+1}(\xi) - \mathring{f}_t(\xi) = -\mathring{\mathcal{K}}(\xi, \xi_t) \mathcal{L}'_t(\mathring{f}_t(\xi_t)) \quad (22)$$

where $\mathring{\mathcal{K}}$ is the infinite-width NTK (at initialization) of the neural network.

The full proof of Theorem 5.3 is given Appendix D.

<span id="page-5-4"></span>**Extension** We briefly mention several ways our result can be easily extended. *0) Different batch sizes, learning rate schedules, and nonscalar outputs. 1) Variants of NTK parametrization.* We can deal with any parametrization that scales the same way as NTK parametrization, e.g. weights are sampled like  $N(0, \sigma^2)$  for any  $\sigma$ , with the multipliers  $\gamma/fanin$  for any  $\gamma$ . *2) Variable width.* In real networks, the width of different layers can often be different (e.g. in ResNet). Our result can be extended to the case where the widths tend to infinity at a fixed ratio, using the variable-width version of Tensor Programs (Yang, 2020b). *3) Unsupervised and other learning settings can be covered because their training and testing computation can be written into Tensor Programs. 4) Weight decay, momentum, and other optimizer tricks can be covered as well as they can be straightforwardly written into Tensor Programs, but in general the kernel will change from step to step in contrast to Theorem 5.3.*

<span id="page-5-1"></span><span id="page-5-0"></span>

(Yang, 2019a; 2020a) showed that any neural network of 15In the original definition of (Yang, 2019a; 2020a;b), the vectors can have correlations between them, but we can always rewrite these vectors as linear image of another set of uncorrelated vectors. 16For readers familiar with Tensor Programs, this is equivalent in expressivity to MOMENT, which is a composition of a NONLIN and this averaging instruction.

<!-- page 7 -->

<span id="page-6-0"></span>

## 5.1. Proof Sketch of Special Case

To convey the main idea, we give a proof sketch of a simplified problem: we assume 1) the input, output layers and biases are not trained (the network has only  $\mathbb{R}^{n \times n}$  matrices as trainable parameters); 2) the forward pass does not contain both a weight matrix  $W$  and its transpose  $W^\top$  (buta a single matrix  $W$  can still be used multiple times without being transposed); 3) input space is  $\mathbb{R}^d$  (with  $k = 1$ ), and  $f = V^\top x \in \mathbb{R}$ ; 4) the output vector  $x$  is a G-var; 5) the network is represented by a NETSOR $^\top$  (instead of NETSOR $^+$ ) program;<sup>18</sup> In the appendix, we prove the general case with these simplifications lifted.

It turns out, every NETSOR> can be simplified into a standard form of sorts, which greatly facilitates our proof.

Definition 5.4. In a NETSOR> program, a G-var19 is an initial vector or a vector created by MATMUL, while an Xvar is a vector created by NONLIN. 20 We define a reduced NETSOR> program as a program in which only G-vars are allowed as inputs to a NONLIN, while only an X-var is allowed as input to a MATMUL.

Observe that any  $\text{NETSOR} \top$  program may be trivially expressed as a reduced  $\text{NETSOR} \top$  program by: 1) collapsing chains of non-linearities which appear consecutively, and 2) insert a **NONLIN** operation with  $\psi(x) = x$  in between consecutive G-vars. Hence, we may safely assume that  $f$  is representable by a reduced  $\text{NETSOR} \top$  program.

<span id="page-6-6"></span>**Key Idea: Paths** The examples of [Sections 3.1](#) and [3.2](#) exposed several insights, such as the iid-coordinates intuition, important for proving [Theorem 5.3](#). Now we discuss the one remaining key idea for scaling up to general architectures:

**Definition 5.5** (Paths). In a NETSOR $\top$  program, a path  $p$  starts with an X-var and ends with a G-var, alternating between X- and G-vars along the path. We write  $p^0$  for the starting X-var,  $p^1$  for the following G-var, and so on, as well as  $p^{-1}$  for the ending G-var (see [Fig. 2](#) for a graphical illustration). For odd  $i$ , let  $W^{p^i}$  denote the defining matrix of G-var  $p^i$ . For two equal length paths  $p, q$ , we write  $p \cong q$  (path  $p$  is isomorphic to path  $q$ ) if for all odd  $i$ ,  $W^{p^i}$  is the same matrix as  $W^{q^i}$ .<sup>21</sup> In other words, we say path  $p$  is isomorphic to path  $q$  if their sequences of MATMUL matrices are identical, (but the NONLIN don't have to be, see [Fig. 3](#) for a graphical illustration). Let  $|p|$  denote the number of vectors in  $p$  (this is always an even number).

The collection of paths  $p$  starting with an X-var  $p^0 = x$  and

<span id="page-6-1"></span>18This is not common in deep learning, but appears in some weight-tied autoencoders (Li & Nguyen, 2019).

<span id="page-6-4"></span>

*[Diagram: two rows of layered networks, MLP on top and RNN below, each with three trapezoid layers between input circles on the left and a filled output circle on the right. In each row a blue path with four nodes p^0, p^1, p^2, p^3 runs through the network, with the matrices W^2 = W^{p^1} and W^3 = W^{p^3} (written W = W^{p^1} and W = W^{p^3} for the RNN, whose layers share W, with a bias b feeding in from below). Arrows labelled "Paths p start with X-var" point to p^0 and arrows labelled "and end with G-var" point to p^3.]*

Figure 2: Paths. A graphical illustration of paths in an MLP and RNN. A path p always starts with an X-var and ends with a G-var. In these examples, path length |p| = 4.

ending with a G-var h describes all possible pathways of backpropagating an error signal dh at h to an error signal dx at x. Simultaneously, it also describes all possible pathways of forward propagating a change in x to a change in h.

**Decomposing the Change in  $f$  to a Sum over Paths** Because the gradient  $\nabla_W f$  of a weight  $W \in \mathbb{R}^{n \times n}$  is the sum of outer products  $\sum_{h,x:h=Wx} dh \otimes x$ , summing over all G-vars  $h$  and X-vars  $x$  in the program with  $h = Wx$  (where  $dh$  denotes  $\nabla_h f$ ), we also have

$$\nabla_W f = \sum_{h,x:h=Wx} \sum_p J^p \otimes x. \quad (23)$$

where

$$(J^p)^\top = \frac{\partial f}{\partial p^{-1}} \times \frac{\partial p^{-1}}{\partial p^{-2}} \times \frac{\partial p^{-2}}{\partial p^{-3}} \times \dots \times \frac{\partial p^2}{\partial h} \quad (24)$$
i.e,  $J^p$  denotes the error signal at  $h$  from backpropagation through path  $p$ , and  $p$  ranges over all paths starting with  $p^0 = x, p^1 = h$  and ending with the output node of the underlying program. Recall  $W$  factors as  $\frac{1}{\sqrt{n}}w$  where  $w$  is the trainable parameter, not  $W$ . By the discussion above, updating  $w$  with  $\nabla_w f = \frac{1}{\sqrt{n}} \nabla_W f$  causes  $f$  to change by

$$\left\langle \frac{1}{\sqrt{n}} \nabla_W f, \frac{1}{\sqrt{n}} \nabla_W f \right\rangle \quad (25)$$

<span id="page-6-7"></span>(25)

$$\frac{1}{n} \sum_{h,x:h=W x} \sum_{\bar{h},\bar{x}:\bar{h}=W \bar{x}} \sum_p \sum_{\bar{p}} \langle J^p, J^{\bar{p}} \rangle \langle x, \bar{x} \rangle.$$

When every parameter  $w$  is randomly initialized iid as  $\mathcal{N}(0, 1)$ , it turns out that  $\langle J^p, J_{\bar{p}} \rangle$  will go to 0 as  $n \rightarrow \infty$  unless  $p \cong \bar{p}$  (Definition 5.5). If one think of  $J^p$  as a product of random Gaussian matrices (interleaved with other matrices), then this is akin to the fact that, for a mixed moment  $M \stackrel{\text{def}}{=} \mathbb{E} \prod_{i=1}^r Z_{\gamma(i)}, \gamma : [r] \rightarrow [k]$  of standard iid

<span id="page-6-5"></span><span id="page-6-3"></span><span id="page-6-2"></span>

19“G” because G-vars often are roughly Gaussian vectors 20Var is short for variable, as the vectors are considered variables in the program. In previous works, H-var refers to any vector in the program; we will not use this terminology. 21Here we are talking about equality of symbols rather than equality of values of those symbols.

<!-- page 8 -->

<span id="page-7-1"></span>![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_7_Diagram_890.jpeg)

**Figure 3: Paths Isomorphism.** A graphical illustration of path isomorphism for paths  $p, q$  with  $|p| = |q| = 2$  in an MLP and RNN. In the MLP example,  $p$  is not isomorphic to  $q$  because the weights  $W^1, W^2$  defining the vectors  $p^1, q^1$  are not identical. For the RNN,  $p$  is isomorphic to path  $q$  because  $p^1$  and  $q^1$  are defined with the same weight  $W$ .

Gaussians  $Z_1, \dots, Z_k, M$  is nonzero iff every  $Z_i$  appears an even number of times in the product. This means we can replace the 4 nested sums in Eq. (25) with the single sum  $\sum_{p \cong \bar{p}}$  and rewrite  $x = p^0, \bar{x} = \bar{p}^0$ .

We have suppressed dependence on input in Eq. (25). Being more explicit about it and performing updates on all weights, we have

<span id="page-7-2"></span>
$$f_{t+1}(\xi) - f_t(\xi) \approx -\mathcal{L}'_t(f_t(\xi_t)) \sum_{p \cong \bar{p}} \langle J^p(\xi), J^{\bar{p}}(\xi_t) \rangle \langle p^0(\xi), \bar{p}^0(\xi_t) \rangle. \quad (26)$$

after taking a gradient step on input  $\xi_t$  at initialization  $t = 0$ . (Here  $p^0(\xi)$  denotes the vector  $p^0$  as a function of  $\xi$  at initialization). However, Eq. (25) holds for general  $t$  as well: The key insight is similar to Eq. (4) in the 1-hidden-layer example, that vectors  $p^0(\xi), J^p(\xi),$  etc change vanishingly from their initial values as  $n \rightarrow \infty$ , after any number of SGD steps. Because our arguments above only depend on inner products between vectors, this means that the error in Eq. (26) for  $t > 0$  vanishes as  $n \rightarrow \infty$ . Finally, at least heuristically, it is straightforward to show the RHS of Eq. (26) is the NTK via a series of calculations exemplified by those in Sections 3.1 and 3.2, to get Eq. (22).

**Putting It All Together and Proof Formalization** While the core ideas discussed above are intuitive, making them rigorous at face value would be quite challenging. Instead we use the machinery offered by the Tensor Programs framework. The mechanics of the proof then goes as follows: 1) First we unroll SGD of  $f$  into a NETSOR $\top^+$ 

program.<<sup>22</sup> This is similar to the equations in Sections 3.1 and 3.2; the key here is to express  $\delta x_{t+1} = \sqrt{n}(x_{t+1} - x_t)$  as a vector in the program, for any (pre-)activation  $x$ . 2) We apply the NETSOR $\top^+$  Master Theorem (Yang, 2020b) to this program. This yields the coordinate distribution of each vector. The core insights here are demonstrated by the calculation with the  $Z$  random variables in Sections 3.1 and 3.2. 3) Finally, we need to show that (the rigorous version of) Eq. (26) indeed recovers the NTK and agrees with Eq. (22). This is done via an inductive (symbolic) computation, and the path concept in this section plays a key role here.

## 6. Related Works

The connection between kernel methods and neural networks has had a long history before its recent resurgence. The Gaussian Process (NNGP) view of wide neural networks, which characterizes the behaviour of training only the last layer of a wide neural network, has been studied in (Daniely et al., 2016; Hazan & Jaakkola, 2015; Roux & Bengio, 2007; Lee et al., 2018; Matthews et al., 2018; Hinton & Neal, 1995; Novak et al., 2019). Since the original NTK paper (Jacot et al., 2018), many works have informally derived the infinite-width NTK for various architectures such as CNNs (Arora et al., 2019), RNN (Alemohammad et al., 2020), attention (Hron et al., 2020), ensembles (Littwin et al., 2020b) and graph neural networks (Du et al., 2019), but none of them formally proved NTKINIT or NTKTRAIN for those architectures. Finite width corrections to the NTK were derived for fully connected networks in (Hanin & Nica, 2019; Littwin et al., 2020a). The validity of the NTK theory was empirically studied in (Lee et al., 2019) for a variety of architectures.

The Tensor Program framework (Yang, 2019a; 2020a;b) was introduced in an attempt to unify and generalize the NNGP/NTK theory to a broad range of architectures, eliminating the need to re-develop the theory for each new architecture. For example, (Yang, 2019a) proved the architectural universality of NNGP correspondence, while (Yang, 2020a) proved that of NTKINIT. On the other hand, (Yang, 2020b) developed the most general machinery for Tensor Programs and as a corollary constructed a comprehensive theory of nonlinear random matrix theory, that, for example, can calculate the singular value distribution of a wide neural network of any architecture. Our proofs depend on the machinery of (Yang, 2020b) crucially, as discussed in Section 5.

<span id="page-7-0"></span>

<sup>22</sup> We note that this formalization crucially relies on NETSOR $\top^+$  and its Master Theorem from (Yang, 2020b) because the SGD unrolling cannot be done in NETSOR $\top$ . The reason is that we need to express the output and loss derivatives of the network, which are scalars (or at least finite dimensional), and that cannot be done in a NETSOR $\top$  program. Furthermore, the Master Theorem from (Yang, 2020a) only pertains to a specific type of programs that look like the *first* backpropagation after initialization. Thus, it cannot deal with the complete unrolling of SGD as we do here, which requires the more advanced Master Theorem from (Yang, 2020b).

<!-- page 9 -->

## 7. Conclusion

New theories of deep learning almost always start with MLPs, rightly so as they are the simplest case and can often reveal the key insights more clearly. Of course, as deep learning itself is an applied field, one should always ask whether insights on MLPs extend to more general architectures, i.e. whether there is an architecturally universal extension of a proposed theory of MLPs. This is not always easy to answer.

In this paper, we showed that the NTK theory is architecturally universal, but more importantly, we showed that the Tensor Programs technique is a very powerful tool for answering the above question as a matter of routine. Looking forward, we hope to apply it to generate more novel and general insights.

<!-- page 10 -->

References Alemohammad, S., Wang, Z., Balestriero, R., and Baraniuk, R. The recurrent neural tangent kernel. ArXiv, abs/2006.10246, 2020. Allen-Zhu, Z., Li, Y., and Song, Z. A Convergence Theory for Deep Learning via Over-Parameterization. arXiv:1811.03962 [cs, math, stat], November 2018. URL http://arxiv.org/abs/1811.03962. Arora, S., Du, S., Hu, W., Li, Z., Salakhutdinov, R., and Wang, R. On exact computation with an infinitely wide neural net. In NeurIPS, 2019. Bahdanau, D., Cho, K., and Bengio, Y. Neural machine translation by jointly learning to align and translate. CoRR, abs/1409.0473, 2015. Bruna, J., Zaremba, W., Szlam, A., and LeCun, Y. Spectral networks and locally connected networks on graphs. CoRR, abs/1312.6203, 2014. Cho, K., Merrienboer, B. V., Çaglar Gülçehre, Bahdanau, D., Bougares, F., Schwenk, H., and Bengio, Y. Learning phrase representations using rnn encoder-decoder for statistical machine translation. ArXiv, abs/1406.1078, 2014. Daniely, A., Frostig, R., and Singer, Y. Toward deeper understanding of neural networks: The power of initialization and a dual view on expressivity. In NIPS, 2016. Defferrard, M., Bresson, X., and Vandergheynst, P. Convolutional neural networks on graphs with fast localized spectral filtering. In NIPS, 2016. Du, S., Hou, K., Póczos, B., Salakhutdinov, R., Wang, R., and Xu, K. Graph neural tangent kernel: Fusing graph neural networks with graph kernels. In NeurIPS, 2019. Du, S. S., Zhai, X., Poczos, B., and Singh, A. Gradient Descent Provably Optimizes Over-parameterized Neural Networks. arXiv:1810.02054 [cs, math, stat], October 2018. URL http://arxiv.org/abs/1810. 02054. Duvenaud, D., Maclaurin, D., Aguilera-Iparraguirre, J., Gómez-Bombarelli, R., Hirzel, T., Aspuru-Guzik, A., and Adams, R. Convolutional networks on graphs for learning molecular fingerprints. In NIPS, 2015. Fukushima, K. Cognitron: A self-organizing multilayered neural network. Biological Cybernetics, 20(3):121–136,  
1975. doi: 10.1007/BF00342633. URL https://doi. org/10.1007/BF00342633. Fukushima, K. Neocognitron: A self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. Biological Cybernetics, 36(4):193–202, 1980. doi: 10.1007/BF00344251. URL https://doi.org/10.1007/BF00344251. Hanin, B. and Nica, M. Finite depth and width corrections to the neural tangent kernel. ArXiv, abs/1909.05989, 2019. Hazan, T. and Jaakkola, T. Steps toward deep kernel methods from infinite neural networks. ArXiv, abs/1508.05133, 2015. He, K., Zhang, X., Ren, S., and Sun, J. Deep residual learning for image recognition. 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), pp. 770–778, 2016. Henaff, M., Bruna, J., and LeCun, Y. Deep convolutional networks on graph-structured data. ArXiv, abs/1506.05163, 2015. Hinton, G. E. and Neal, R. Bayesian learning for neural networks. 1995. Hochreiter, S. and Schmidhuber, J. Long short-term memory. Neural Computation, 9:1735–1780, 1997. Hron, J., Bahri, Y., Sohl-Dickstein, J., and Novak, R. Infinite attention: Nngp and ntk for deep attention networks. In ICML, 2020. Huang, G., Liu, Z., and Weinberger, K. Q. Densely connected convolutional networks. 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), pp. 2261–2269, 2017. Ioffe, S. and Szegedy, C. Batch normalization: Accelerating deep network training by reducing internal covariate shift. ArXiv, abs/1502.03167, 2015. Jacot, A., Gabriel, F., and Hongler, C. Neural tangent kernel: Convergence and generalization in neural networks. In NeurIPS, 2018. Kipf, T. and Welling, M. Semi-supervised classification with graph convolutional networks. ArXiv, abs/1609.02907, 2017. Lecun, Y., Bottou, L., Bengio, Y., and Haffner, P. Gradientbased learning applied to document recognition. Proceedings of the IEEE, 86:2278–2324, 12 1998. doi: 10.1109/5.726791. Lecun, Y., Haffner, P., and Bengio, Y. Object recognition with gradient-based learning. 08 2000. Lee, J., Bahri, Y., Novak, R., Schoenholz, S., Pennington, J., and Sohl-Dickstein, J. Deep neural networks as gaussian processes. ArXiv, abs/1711.00165, 2018. Lee, J., Xiao, L., Schoenholz, S. S., Bahri, Y., Sohl- Dickstein, J., and Pennington, J. Wide neural networks of any depth evolve as linear models under gradient descent. ArXiv, abs/1902.06720, 2019.

<!-- page 11 -->

Li, P. and Nguyen, P.-M. On random deep weight-tied autoencoders: Exact asymptotic analysis, phase transitions, and implications to training. In ICLR, 2019. Littwin, E., Galanti, T., and Wolf, L. On random kernels of residual architectures. arXiv: Learning, 2020a. Zou, D., Cao, Y., Zhou, D., and Gu, Q. Stochastic Gradient Descent Optimizes Over-parameterized Deep ReLU Networks. arXiv:1811.08888 [cs, math, stat], November 2018. URL http://arxiv.org/abs/1811. 08888. Littwin, E., Myara, B., Sabah, S., Susskind, J., Zhai, S., and Golan, O. Collegial ensembles. ArXiv, abs/2006.07678, 2020b. Matthews, A., Rowland, M., Hron, J., Turner, R., and Ghahramani, Z. Gaussian process behaviour in wide deep neural networks. ArXiv, abs/1804.11271, 2018. Novak, R., Xiao, L., Bahri, Y., Lee, J., Yang, G., Hron, J., Abolafia, D., Pennington, J., and Sohl-Dickstein, J. Bayesian deep convolutional networks with many channels are gaussian processes. In ICLR, 2019. Roux, N. L. and Bengio, Y. Continuous neural networks. In Meila, M. and Shen, X. (eds.), Proceedings of the Eleventh International Conference on Artificial Intelligence and Statistics, volume 2 of Proceedings of Machine Learning Research, pp. 404–411, San Juan, Puerto Rico, 21–24 Mar  
2007. PMLR. URL http://proceedings.mlr. press/v2/leroux07a.html. Rumelhart, D., Hinton, G. E., and Williams, R. J. Learning internal representations by error propagation. 1986. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L., and Polosukhin, I. Attention is all you need. ArXiv, abs/1706.03762, 2017. Yang, G. Tensor programs i: Wide feedforward or recurrent neural networks of any architecture are gaussian processes. ArXiv, abs/1910.12478, 2019a. Yang, G. Scaling Limits of Wide Neural Networks with Weight Sharing: Gaussian Process Behavior, Gradient Independence, and Neural Tangent Kernel Derivation. arXiv:1902.04760 [cond-mat, physics:math-ph, stat], February 2019b. Yang, G. Tensor programs ii: Neural tangent kernel for any architecture. ArXiv, abs/2006.14548, 2020a. Yang, G. Tensor programs iii: Neural matrix laws. ArXiv, abs/2009.10685, 2020b. Yang, G. and Hu, E. J. Feature learning in infinite-width neural networks. ArXiv, abs/2011.14522, 2020. Yang, G. and Schoenholz, S. S. Mean Field Residual Network: On the Edge of Chaos. In Advances in neural information processing systems, 2017.

<!-- page 12 -->

Appendix organization The appendix is organized as follows:

In Appendix A we expands upon the examples given in Section 3, while adding some additional details.

In Appendix B we introduce the formal version of the NETSOR$^\top$,NETSOR$^{\top+}$ programs.

In Appendix C we introduce the graphical notation of NETSOR$^{\top+}$ and demonstrate other examples of architectures or computations expressible in Tensor Programs.

In Appendix D we prove our main result.

**Notations** For the readers convenience we restate the notations described in [Section 2](#), along with some additional ones which will be used throughout the appendix. We will consider SGD with batch size 1 and learning rate of 1 (WLOG). We use  $\xi_t$  to denote the input and  $\mathcal{L}_t$  to denote the loss function (absorbing the label) at step  $t$ . More generally, subscript  $t$  on any symbol means *time*  $t$ . However, for brevity, we abuse notation and shorthand  $f_t$  for  $f_t(\xi_t)$ , and, for any (pre-)activation  $x$ ,  $x_t$  for  $x_t(\xi_t)$ . We will also write  $\chi_t$  for the loss derivative  $\mathcal{L}'_t(f_t)$ . For any vector  $x(\xi)$  we define  $\delta x_{t+1}(\xi) \stackrel{\text{def}}{=} \sqrt{n}(x_{t+1}(\xi) - x_t(\xi))$  and  $dx(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial x(\xi)}$ . We will track the evolution of  $f$  on an arbitrary input  $\tilde{\xi}$ .<sup>23</sup> Similar to above, we shorthand  $\tilde{x}_t, \tilde{f}_t$  for  $x_t(\tilde{\xi}), f_t(\tilde{x})$ . In general, omitting the time index  $t$  for any time dependent quantity implies its value at initialization. (i.e.  $x(\xi) = x_0(\xi), f(\xi) = f_0(\xi)$ ). Finally, we use  $\triangleq$  to imply equality of symbols (i.e.  $W^1 \triangleq W^2$  iff  $W^1, W^2$  represent the same variable, as opposed to equality in value).

<span id="page-11-0"></span>

## A. Additional Examples

In this section we flesh out the examples given in Section 3 of the main text with the purpose of adding additional clarity, while maintaining the intuitive arguments as presented in each example to perform these calculations. The rigorous justification for these calculations will be given in the following section with the formal introduction of the Tensor Program framework.

Recall that our objective is to derive Claim 3.1 by tracking the coordinate distribution of each (pre-)activations vector

$$x(\xi), dx(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial x(\xi)}, \delta x(\xi) \stackrel{\text{def}}{=} \sqrt{n} (x_{t+1}(\xi) - x_t(\xi)).$$

**Claim 3.1.** *In the large width limit,  $\tilde{f}_t = f_t(\tilde{\xi})$  changes by*

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = -\mathring{\chi}_t \mathring{\mathcal{K}}(\tilde{\xi}, \xi_t) \quad (3)$$

*at step  $t$ , where  $\mathring{\mathcal{K}}$  is the limiting NTK of the architecture and  $\mathring{\chi}_t = \mathcal{L}'_t (\lim_n f_t)$  is the loss derivative.*

In our calculations we will rely on the following rules relating to the coordinates of any  $\mathbb{R}^n$  (pre-)activation vector  $x(\xi)$  in the large width regime, which we will later formalize:

- •  $x_{t+1}(\xi) - x_t(\xi)$  has  $\Theta(\frac{1}{\sqrt{n}})$  coordinates.
- •  $\delta x_{t+1}(\xi)$  has  $\Theta(1)$  coordinates.
- •  $x_t(\xi) = x(\xi) + o(1)$ . Consequently  $Z^{x_t(\xi)} = Z^{x(\xi)}$ .
- • If  $x(\xi) = \phi(y(\xi))$  for some vector  $y(\xi) \in \mathbb{R}^n$ , then by Taylor approximation  $\delta x_{t+1}(\xi) = \sqrt{n}(\phi(y_t(\xi)) + \frac{\delta y_{t+1}(\xi)}{\sqrt{n}}) - \phi(y_t(\xi))) \approx \phi'(y_t(\xi)) \odot \delta y_{t+1}(\xi)$ . Consequently  $Z^{\delta x_{t+1}(\xi)} = \phi'(Z^{y_t(\xi)})Z^{\delta y_{t+1}(\xi)}$ .

<span id="page-11-2"></span>*Remark A.1.* We write  $Z^x$  to denote the limit coordinate distribution of  $x \in \mathbb{R}^n$  conditioned on the output function  $f$  at initialization. Consequently we write  $\mathbb{E} X^x Z^y$  to express a conditional expectation given the output function  $f$ . See [Appendix B](#) for the formal statement.

<span id="page-11-3"></span>

## A.1. 1 hidden layer

Recall our model is of the form:

$$f = V^\top x, \quad x = \phi(h), \quad h = U\xi$$

<span id="page-11-1"></span>where  $\xi \in \mathbb{R}^d$ ,  $U = \frac{u}{\sqrt{d}} \in \mathbb{R}^{n \times d}$ ,  $V = \frac{v}{\sqrt{n}} \in \mathbb{R}^{n \times 1}$ , for trainable parameter tensor  $u$ , initialized iid from  $\mathcal{N}(0, 1)$ , and  $d = 1$ .

23It might help to think of ξ as some test sample, but it can also fall in the training set.

<!-- page 13 -->

**Deriving The NTK** The infinite width NTK of this architecture is given by:

$$\mathcal{K}(\xi, \tilde{\xi}) = \langle \nabla_u f(\xi), \nabla_u f(\tilde{\xi}) \rangle = \xi^\top \tilde{\xi} \frac{dh(\xi)^\top dh(\tilde{\xi})}{n} \quad (27)$$

$$dh(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial h(\xi)} = \phi'(h(\xi)) \odot v. \quad (28)$$

Therefore, by LLN it follows:<sup>24</sup>

$$\dot{\mathcal{K}}(\xi, \tilde{\xi}) = \xi^\top \tilde{\xi} \lim_{n \rightarrow \infty} \frac{dh(\xi)^\top dh(\tilde{\xi})}{n} = \xi^\top \tilde{\xi} \mathbb{E} \phi'(Z^{h(\tilde{\xi})}) \phi'(Z^{h(\xi)}). \quad (29)$$

**Getting Claim 3.1** To show that [Claim 3.1](#) holds with the kernel in [Eq. \(29\)](#), we track the coordinate distribution  $Z^{\delta \tilde{x}_{t+1}}$  at each step of SGD. At step  $t$ , the update to the weights  $u_{t+1} - u_t$  is given by the gradient of the loss with respect to  $u_t$ :

<span id="page-12-1"></span>
$$u_{t+1} - u_t = -\chi_t \frac{dh_t \xi_t^\top}{\sqrt{n}}, \quad dh_t = \phi'(h_t) \odot v \quad (30)$$

Recall that  $\delta \tilde{h}_{t+1} = \sqrt{n}(\tilde{h}_{t+1} - \tilde{h}_t) = \sqrt{n}(u_{t+1} \tilde{\xi} - u_t \tilde{\xi})$  and  $\delta \tilde{x}_{t+1} = \sqrt{n}(\tilde{x}_{t+1} - \tilde{x}_t)$ . It therefore follows:

$$\delta \tilde{h}_{t+1} = -\chi_t \xi_t^\top \tilde{\xi} \phi'(h_t) \odot v, \quad \delta \tilde{x}_{t+1} = \sqrt{n} \left( \phi(\tilde{h}_t + \frac{\delta \tilde{h}_{t+1}}{\sqrt{n}}) - \phi(\tilde{h}_t) \right). \quad (31)$$

Since  $h_t = \Theta(1)$  and  $\delta \tilde{h}_{t+1} = \Theta(1)$ , for large  $n$  we may Taylor expand  $\phi$  to first order around  $\tilde{h}_t$ :

$$\delta \tilde{x}_{t+1} \approx \sqrt{n} \left( \phi(\tilde{h}_t) + \frac{1}{\sqrt{n}} \phi'(\tilde{h}_t) \odot \delta \tilde{h}_{t+1} - \phi(\tilde{h}_t) \right) \quad (32)$$

$$= \phi'(\tilde{h}_t) \odot \delta \tilde{h}_{t+1} \quad (33)$$

<span id="page-12-2"></span>
$$= -\chi_t \xi_t^\top \tilde{\xi} \phi'(\tilde{h}_t) \odot \phi'(h_t) \odot v. \quad (34)$$

Again since  $\delta h_t(\xi) = \Theta(1)$ , it follows that  $h_t(\xi) = h(\xi) + \sum_{s=1}^t \frac{\delta h_s(\xi)}{\sqrt{n}} = h(\xi) + o(1)$ . Hence, in the infinite width limit the coordinate distribution of  $h_t(\xi)$  is identical to the coordinate distribution of  $h(\xi)$  (i.e.  $Z^{h_t(\xi)} = Z^{h(\xi)}$ ). Using [Eq. \(34\)](#), the coordinate distribution of  $\delta \tilde{x}_{t+1}$  is given by:

$$Z^{\delta \tilde{x}_{t+1}} = -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \phi'(Z^{\tilde{h}_t}) \phi'(Z^{h_t}) Z^v. \quad (35)$$

In the large width limit, the change in the output is simply given by  $\tilde{f}_{t+1} - \tilde{f}_t = \frac{v^\top \delta \tilde{x}_{t+1}}{n} = \mathbb{E} Z^{\delta \tilde{x}_{t+1}} Z^v$ . Using [Eq. \(35\)](#) and the independence of  $Z^v$  from the other random variables,<sup>25</sup>

$$\mathbb{E} Z^{\delta \tilde{x}_{t+1}} Z^v = - \mathbb{E} \mathring{\chi}_t \xi_t^\top \tilde{\xi} \phi'(Z^{\tilde{h}_t}) \phi'(Z^{h_t}) (Z^v)^2 \quad (36)$$

<span id="page-12-3"></span>
$$= -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \mathbb{E} \phi'(Z^{\tilde{h}_t}) \phi'(Z^{h_t}) \quad (37)$$

$$= -\mathring{\chi}_t \dot{\mathcal{K}}(\xi_t, \tilde{\xi}). \quad (38)$$

<span id="page-12-5"></span>

## A.2. 2 hidden layers

Recall our model is of the form:

$$\begin{aligned} f &= V^\top x, \quad x = \phi(h), \quad h = W z \\ z &= \phi(g), \quad g = U \xi \end{aligned}$$

where  $U = \frac{u}{\sqrt{d}} \in \mathbb{R}^{n \times d}$ ,  $W = \frac{w}{\sqrt{n}} \in \mathbb{R}^{n \times n}$ ,  $V = \frac{v}{\sqrt{n}} \in \mathbb{R}^{n \times 1}$ , for trainable parameters  $u, w$ , initialized iid from a normal distribution. As before we assume the last layer is not trained, and  $d = 1$ .

<span id="page-12-4"></span><span id="page-12-0"></span>

<sup>24</sup>While in [Remark A.1](#), we said  $\mathbb{E}$  denotes expectation conditioned on  $\lim f_0$ , the NTK here does not actually depend on  $\lim f_0$ .

<sup>25</sup>Again, as in [Footnote 10](#), the expectations in [Appendices A.1](#) and [A.2](#) should more rigorously be interpreted as expectation conditional on the function values of  $\lim f_0$ .

<!-- page 14 -->

**Deriving The NTK** The infinite width NTK is given by:

$$\mathcal{K}(\xi, \tilde{\xi}) = \langle \nabla_u f(\xi), \nabla_u f(\tilde{\xi}) \rangle + \langle \nabla_w f(\xi), \nabla_w f(\tilde{\xi}) \rangle \quad (39)$$

<span id="page-13-4"></span><span id="page-13-3"></span><span id="page-13-0"></span>
$$= \xi^\top \tilde{\xi} \frac{dg(\xi)^\top dg(\tilde{\xi})}{n} + \frac{z(\xi)^\top z(\tilde{\xi})}{n} \frac{dh(\xi)^\top dh(\tilde{\xi})}{n} \quad (40)$$

$$dh(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial h(\xi)} = \phi'(h(\xi)) \odot v \quad (41)$$

$$dg(\xi) \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f(\xi)}{\partial g(\xi)} = \phi'(g(\xi)) \odot (W^\top dh(\xi)). \quad (42)$$

Naively using LLN on Eq. (39) (and  $Z^v$  being independent from everything else) should result in:

$$\mathcal{K}(\xi, \tilde{\xi}) = \xi^\top \tilde{\xi} \mathbb{E} [Z^{dg(\xi)} Z^{dg(\tilde{\xi})}] + \mathbb{E} [Z^{z(\xi)} Z^{z(\tilde{\xi})}] \mathbb{E} [\phi'(Z^{h(\xi)}) \phi'(Z^{h(\tilde{\xi})})]. \quad (43)$$

Evaluating the term  $\mathbb{E} [Z^{dg(\xi)} Z^{dg(\tilde{\xi})}]$  however presents a challenge since  $dh(\xi)$  depends on both  $W$  and  $W^\top$ . As it turns out, at initialization we may naively assume that  $W^\top, W$  are independent (formally known in the literature as gradient independence assumption, or GIA)<sup>26</sup>, we arrive using simple LLN arguments to:

$$\mathbb{E} [Z^{dg(\xi)} Z^{dg(\tilde{\xi})}] = \mathbb{E} [\phi'(Z^{g(\xi)}) \phi'(Z^{g(\tilde{\xi})})] \mathbb{E} [\phi'(Z^{h(\xi)}) \phi'(Z^{h(\tilde{\xi})})]. \quad (44)$$

Plugging Eq. (44) into Eq. (43) we arrive at the correct expression for the infinite width NTK.

**Getting Claim 3.1** To show that Claim 3.1 holds at any step  $t$  (where we may not assume that GIA holds), we track the distributions of the vectors  $g(\xi), z(\xi), h(\xi), x(\xi)$  throughout training.

At any step  $t$  the weights are updated according to:

<span id="page-13-2"></span>
$$u_{t+1} - u_t = -\chi_t \frac{dg_t \xi_t^\top}{\sqrt{n}}, \quad w_{t+1} - w_t = -\chi_t \frac{dh_t z_t^\top}{n}. \quad (45)$$

The update  $\delta \tilde{g}_{t+1} \stackrel{\text{def}}{=} \sqrt{n} (\tilde{g}_{t+1} - \tilde{g}_t), \delta \tilde{z}_{t+1} \stackrel{\text{def}}{=} \sqrt{n} (\tilde{z}_{t+1} - \tilde{z}_t)$  are given by:

$$\delta \tilde{g}_{t+1} = -\chi_t dg_t \xi_t^\top \tilde{\xi}, \quad \delta \tilde{z}_{t+1} = \sqrt{n} \left( \phi(\tilde{g}_t + \frac{\delta \tilde{g}_{t+1}}{\sqrt{n}}) - \phi(\tilde{g}_t) \right). \quad (46)$$

As before, with large  $n$  we have that  $\bullet_{t+1}(\xi) - \bullet_t(\xi) \sim \Theta(\frac{1}{\sqrt{n}})$  and  $\delta \bullet_{t+1}(\xi) \sim \Theta(1)$  coordinates for  $\bullet$  replaced by  $\{g, z, h, x\}$ . And so after Taylor expanding  $\phi(\tilde{g}_t + \frac{\delta \tilde{g}_{t+1}}{\sqrt{n}})$  around  $\tilde{g}_t$ :

<span id="page-13-9"></span><span id="page-13-8"></span><span id="page-13-7"></span><span id="page-13-6"></span><span id="page-13-5"></span>
$$\delta \tilde{z}_{t+1} \approx \phi'(\tilde{g}_t) \odot \delta \tilde{g}_{t+1}. \quad (47)$$

In a similar fashion, using Eqs. (41) and (46) the updates  $\delta \tilde{z}_{t+1}, \delta \tilde{x}_{t+1}, \delta \tilde{x}_{t+1}$  take the form:

$$\delta \tilde{z}_{t+1} \approx \phi'(g_t) \odot \delta \tilde{g}_{t+1} = -\chi_t \xi_t^\top \tilde{\xi} \phi'(g_t) \odot \phi'(\tilde{g}_t) \odot (W^\top dh_t) \quad (48)$$

$$\delta \tilde{h}_{t+1} \approx W \delta \tilde{z}_{t+1} - \chi_t \frac{z_t^\top \tilde{z}_t}{n} \phi'(h_t) \odot v - \frac{1}{\sqrt{n}} \sum_{s=0}^t \chi_s \frac{z_s^\top \delta \tilde{z}_{t+1}}{n} \phi'(h_s) \odot v \quad (49)$$

$$\delta \tilde{x}_{t+1} \approx \phi'(\tilde{h}_t) \odot \delta \tilde{h}_{t+1}. \quad (50)$$

where we used Eq. (45) and

$$\delta \tilde{h}_{t+1} = W_{t+1} \delta \tilde{z}_{t+1} + \sqrt{n} (W_{t+1} - W_t) \tilde{z}_t \quad (51)$$

$$= W \delta \tilde{z}_{t+1} + \sum_{s=0}^t (W_{s+1} - W_s) \delta \tilde{z}_{t+1} + \sqrt{n} (W_{t+1} - W_t) \tilde{z}_t \quad (52)$$

<span id="page-13-1"></span>

<sup>26</sup>For a rigorous justification of the GIA assumption see (Yang, 2020a)

<!-- page 15 -->

to get Eq. (49). Based on Eqs. (41) and (48) to (50), the corresponding coordinate distributions take the form:

<span id="page-14-2"></span><span id="page-14-1"></span>
$$Z^{dh_t} = \phi'(Z^{h_t})Z^v \quad (53)$$

$$Z^{\delta_{\tilde{z}_{t+1}}} = -\mathring{\chi}_t \xi_t^\top \tilde{\xi} \phi'(Z^{g_t}) \phi'(Z^{\tilde{g}_t}) Z^{W^\top dh_t} \quad (54)$$

$$Z^{\delta_{\tilde{h}_{t+1}}} = Z^{W \delta_{\tilde{z}_{t+1}}} - \mathring{\chi}_t \mathbb{E}[Z^{z_t} Z^{\tilde{z}}] \phi'(Z^{h_t}) Z^v \quad (55)$$

$$Z^{\delta_{\tilde{x}_{t+1}}} = \phi'(Z^{\tilde{h}_t}) Z^{\delta_{\tilde{h}_{t+1}}}. \quad (56)$$

As before, the functional update is given by  $\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = \lim_{n \rightarrow \infty} \frac{v^\top \delta_{\tilde{x}_{t+1}}}{n} = \mathbb{E} Z^v Z^{\delta_{\tilde{x}_{t+1}}}$ . Plugging Eqs. (55) and (56):

$$\mathbb{E} Z^v Z^{\delta_{\tilde{x}_{t+1}}} = -\mathring{\chi}_t \mathbb{E} [Z^{z_t} Z^{\tilde{z}}] \mathbb{E} [\phi'(Z^{h_t}) \phi'(Z^{\tilde{h}_t})] - \mathbb{E} [\phi'(Z^{h_t}) Z^{W \delta_{\tilde{z}_{t+1}}} Z^v]. \quad (57)$$

To compute the second term of the RHS of Eq. (57), we use Claim 3.2, reproduced below.

**Claim 3.2.** *Based on the above discussion and some easy calculations,  $\delta_{\tilde{z}_{t+1}}$  can be written as  $\Phi(W^\top dh_t)$  for some  $\Phi : \mathbb{R} \rightarrow \mathbb{R}$  applied coordinatewise (which will depend on other vectors not of the form  $W^\top \bullet$ ). Then it turns out<sup>26</sup>*

<span id="page-14-3"></span>
$$Z^{W \delta_{\tilde{z}_{t+1}}} = G + Z^{dh_t} \mathbb{E} \frac{\partial Z^{\delta_{\tilde{z}_{t+1}}}}{\partial Z^{W^\top dh_t}}, \quad (17)$$

where  $G$  is some Gaussian variable independent from  $Z^v$ , and  $\frac{\partial Z^{\delta_{\tilde{z}_{t+1}}}}{\partial Z^{W^\top dh_t} } \stackrel{\text{def}}{=} \Phi'(Z^{W^\top dh_t})$ .

Applying Claim 3.2 to get the expression for  $Z^{W \delta_{\tilde{z}_{t+1}}}$ :

$$Z^{W \delta_{\tilde{z}_{t+1}}} = G + Z^{dh_t} \mathbb{E} \frac{\partial Z^{\delta_{\tilde{z}_{t+1}}}}{\partial Z^{W^\top dh_t}} \quad (58)$$

<span id="page-14-4"></span>
$$= G - \phi'(Z^{h_t}) Z^v \mathring{\chi}_t \xi_t^\top \tilde{\xi} \mathbb{E} [\phi'(Z^{g_t}) \phi'(Z^{\tilde{g}_t})] \quad (59)$$

As before, for  $h \in \{g, z, h, x\}$  it holds that  $h_t(\xi) = h(\xi) + \sum_{s=1}^t \frac{\delta_{h_s}(\xi)}{\sqrt{n}} = h(\xi) + o(1)$ , and  $Z^{h_t(\xi)} = Z^{h(\xi)}$ . Plugging Eq. (58) into Eq. (57) yields Claim 3.1.

<span id="page-14-0"></span>

## B. Tensor Programs: the Formal Version

We briefly review the formal definition of Tensor Programs below, but readers needing more explanation and intuition should see (Yang, 2020b). We will directly describe NETSOR $\top^+$  programs, which generalizes NETSOR $\top$ .

**Definition B.1.** A NETSOR $\top^+$  program is a sequence of  $\mathbb{R}^n$ -vectors and  $\mathbb{R}$ -scalars inductively generated via one of the following ways from an initial set  $\mathcal{C}$  of random scalars,  $\mathcal{V}$  of random  $\mathbb{R}^n$  vectors, and a set  $\mathcal{W}$  of random  $\mathbb{R}^{n \times n}$  matrices (which will be sampled with iid Gaussian entries in Setup B.2)

MATMUL same as MATMUL in Definition 4.1.

<span id="page-14-7"></span>**NONLIN<sup>+</sup>** Given  $\phi : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$ , previous scalars  $\theta_1, \dots, \theta_l \in \mathbb{R}$  and vectors  $x^1, \dots, x^k \in \mathbb{R}^n$ , we can generate a new vector

$$\psi(x^1, \dots, x^k; \theta_1, \dots, \theta_l) \in \mathbb{R}^n \quad (60)$$

where  $\psi(-; \theta_1, \dots, \theta_l)$  applies coordinatewise to each “ $\alpha$ -slice”  $(x_\alpha^1, \dots, x_\alpha^k)$ .

<span id="page-14-6"></span>**MOMENT** Given same setup as above, we can also generate a new scalar

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(x_\alpha^1, \dots, x_\alpha^k; \theta_1, \dots, \theta_l) \in \mathbb{R}. \quad (61)$$

A NETSOR $\top$  program is just a NETSOR $\top^+$  program without scalars, without the usage of MOMENT, and without parameters  $\theta_1, \dots, \theta_l$  in NONLIN<sup>+</sup>.

<span id="page-14-5"></span>We will typically randomly sample the initial matrices, vectors, and scalars of the program as follows.

<!-- page 16 -->

**Setup B.2.** 1) For each initial  $W \in \mathcal{W}$ , we sample iid  $W_{\alpha\beta} \sim \mathcal{N}(0, \sigma_W^2/n)$  for some variance  $\sigma_W^2$  associated to  $W$ , independent of other  $W' \in \mathcal{W}$ ; 2) for some multivariate Gaussian  $Z^\mathcal{V} = \{Z^h : h \in \mathcal{V}\} \in \mathbb{R}^\mathcal{V}$ , we sample the initial set of vectors  $\mathcal{V}$  like  $\{h_\alpha : h \in \mathcal{V}\} \sim Z^\mathcal{V}$  iid for each  $\alpha \in [n]$ . 3) For each initial scalar  $\theta \in \mathcal{C}$ , we require  $\theta \xrightarrow{\text{a.s.}} \mathring{\theta}$  for some deterministic  $\mathring{\theta} \in \mathbb{R}$ .

The following constructs a random variable  $Z^h$  for every vector  $h$  and a deterministic scalar  $\mathring{\theta}$  for every scalar  $\theta$  in the program. The interpretation is that  $h$  will have iid coordinates distributed like  $Z^h$ , and  $\theta$  will converge to  $\mathring{\theta}$  as  $n \rightarrow \infty$ .

<span id="page-15-3"></span>**Definition B.3** ( $Z^h$  and  $\mathring{\theta}$ ). Given a NETSOR $\top^+$  program, we recursively define  $Z^h$  for each vector  $h$  and  $\mathring{\theta}$  for each scalar  $\theta$  as follows.

ZINIT If  $h \in \mathcal{V}$ , then  $Z^h$  is defined as in [Setup B.2](#). We also set  $\hat{Z}^h \stackrel{\text{def}}{=} Z^h$  and  $\dot{Z}^h \stackrel{\text{def}}{=} 0$ .

<span id="page-15-5"></span>ZNONLIN<sup>+</sup> Given  $\psi : \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$ , previous scalars  $\theta_1, \dots, \theta_l \in \mathbb{R}$  and vectors  $x^1, \dots, x^k \in \mathbb{R}^n$ , we have

$$Z^{\psi(x^1, \dots, x^k; \theta_1, \dots, \theta_l)} \stackrel{\text{def}}{=} \psi(Z^{x^1}, \dots, Z^{x^k}; \mathring{\theta}_1, \dots, \mathring{\theta}_l). \quad (62)$$

ZMOMENT Given same setup as above and scalar  $\theta = \frac{1}{n} \sum_{\alpha=1}^n \psi(x_\alpha^1, \dots, x_\alpha^k; \theta_1, \dots, \theta_l)$ , then

$$\mathring{\theta} \stackrel{\text{def}}{=} \mathbb{E} \psi(Z^{x^1}, \dots, Z^{x^k}; \mathring{\theta}_1, \dots, \mathring{\theta}_l). \quad (63)$$

Here  $\mathring{\theta}_1, \dots, \mathring{\theta}_l$  are deterministic, so the expectation is taken over  $Z^{x^1}, \dots, Z^{x^k}$ .

<span id="page-15-6"></span>ZMATMUL  $Z^{Wx} \stackrel{\text{def}}{=} \hat{Z}^{Wx} + \dot{Z}^{Wx}$  for every matrix  $W$  (with  $\mathcal{N}(0, \sigma_W^2/n)$  entries) and vector  $x$ , where

<span id="page-15-1"></span>ZHAT  $\hat{Z}^{Wx}$  is a Gaussian variable with zero mean. Let  $\mathcal{V}_W$  denote the set of all vectors in the program of the form  $Wy$  for some  $y$ . Then  $\{\hat{Z}^{Wy} : Wy \in \mathcal{V}_W\}$  is defined to be jointly Gaussian with zero mean and covariance

$$\text{Cov} \left( \hat{Z}^{Wx}, \hat{Z}^{Wy} \right) \stackrel{\text{def}}{=} \sigma_W^2 \mathbb{E} Z^x Z^y, \quad \text{for any } Wx, Wy \in \mathcal{V}_W. \quad (64)$$

Furthermore,  $\{\hat{Z}^{Wy} : Wy \in \mathcal{V}_W\}$  is mutually independent from  $\{\hat{Z}^v : v \in \mathcal{V} \cup \bigcup_{\bar{W} \neq W} \mathcal{V}_{\bar{W}}\}$ , where  $\bar{W}$  ranges over  $\mathcal{W} \cup \{A^\top : A \in \mathcal{W}\}$ .

<span id="page-15-4"></span>ZDOT We can always unwind  $Z^x = \Phi(\cdots)$ , for some arguments  $(\cdots) = (\{\hat{Z}^{W^\top y^i}\}_{i=1}^k, \{\hat{Z}^{z^i}\}_{i=1}^j; \{\mathring{\theta}_i\}_{i=1}^l)$ ,  $z^i \notin \mathcal{V}_{W^\top}$  (where  $\mathcal{V}_{W^\top}$  is defined in [ZHAT](#)), and deterministic function  $\Phi : \mathbb{R}^{k+j+l} \rightarrow \mathbb{R}$ . Define  $\partial Z^x / \partial \hat{Z}^{W^\top y^i} \stackrel{\text{def}}{=} \partial_i \Phi(\cdots)$ . Then we set

$$\dot{Z}^{Wx} \stackrel{\text{def}}{=} \sigma_W^2 \sum_{i=1}^k Z^{y^i} \mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y^i}}, \quad (65)$$

There is some nuance in this definition, so see [Remark B.5](#) and [B.6](#).

The following theorem ties the symbolic nature of the  $Z$ s to the analytic nature of a Tensor Program.

<span id="page-15-0"></span>**Theorem B.4** (NETSOR $\top^+$  Master Theorem, c.f. Theorem E.15 of (Yang, 2020b)). Fix a Tensor Program initialized accordingly to [Setup B.2](#). Adopt [Assumption B.8](#). Then

1. For any fixed  $k$  and any pseudo-Lipschitz  $\psi : \mathbb{R}^k \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(h_\alpha^1, \dots, h_\alpha^k) \xrightarrow{\text{a.s.}} \mathbb{E} \psi(Z^{h^1}, \dots, Z^{h^k}), \quad (66)$$

for any vectors  $h^1, \dots, h^k$  in the program, where  $Z^{h^i}$  are as defined in [Definition B.3](#).

<span id="page-15-2"></span>2. Any scalar  $\theta$  in the program tends to  $\mathring{\theta}$  almost surely, where  $\mathring{\theta}$  is as defined in [Definition B.3](#).

<!-- page 17 -->

**Remark B.5** (Partial derivative). The partial derivative in **ZDOT** should be interpreted as follows. By a simple inductive argument,  $Z^x$  for every vector  $x$  in the program is defined *uniquely* as a deterministic function  $\varphi(\hat{Z}^{x^1}, \dots, \hat{Z}^{x^k})$  of some  $x^1, \dots, x^k$  in  $\mathcal{V}$  or introduced by **MATMUL** (notationally, we are suppressing the possible dependence on limit scalars  $\mathring{\theta}_1, \dots, \mathring{\theta}_l$ ). For instance, if in a program we have  $A \in \mathcal{W}, v \in \mathcal{V}, y = Av, x = A^\top y$ , then  $Z^x = \hat{Z}^x + \hat{Z}^v$ , so  $\varphi$  is given by  $\varphi(a, b) = a + b$ . Then

$$\partial Z^x / \partial \hat{Z}^{x^i} \stackrel{\text{def}}{=} \partial_i \varphi(\hat{Z}^{x^1}, \dots, \hat{Z}^{x^k}), \quad \text{and} \quad \partial Z^x / \partial \hat{Z}^z \stackrel{\text{def}}{=} 0 \text{ for any } z \notin \{x^1, \dots, x^k\}.$$

Note this definition depends on the precise way the program is written, not just on the underlying mathematics. For example, if  $y, z \in \mathcal{V}$  and  $x = \phi(W(y + z))$ , then  $Z^x = \phi(\hat{Z}^{W(y+z)})$  so that  $\partial Z^x / \partial \hat{Z}^{Wy} = \partial Z^x / \partial \hat{Z}^{Wz} = 0$ . If instead, we have  $x = \phi(Wy + Wz)$ , then  $Z^x = \phi(\hat{Z}^{Wy} + \hat{Z}^{Wz})$  so that  $\partial Z^x / \partial \hat{Z}^{W(x+y)} = 0$ . However, in both cases,  $\dot{Z}^{W^\top x} = (Z^y + Z^z) \mathbb{E} \phi'(\hat{Z}^{W(y+z)})$ .

<span id="page-16-0"></span>**Remark B.6** (Partial derivative expectation). The quantity  $\mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y}}$  is well defined if  $Z^x$  is differentiable in  $\hat{Z}^{W^\top y}$ . However, even if this is not the case, e.g. if  $x = \theta(W^\top y)$  where  $\theta$  is the Heavyside step function, we can still define this expectation by leveraging Stein's lemma:

In **ZDot**, suppose  $\{W^\top y^i\}_{i=1}^k$  are all elements of  $\mathcal{V}_{W^\top}$  introduced before  $x$ . Define the matrix  $C \in \mathbb{R}^{k \times k}$  by  $C_{ij} \stackrel{\text{def}}{=} \mathbb{E} Z^{y^i} Z^{y^j}$  and define the vector  $b \in \mathbb{R}^k$  by  $b_i \stackrel{\text{def}}{=} \mathbb{E} \hat{Z}^{W^\top y^i} Z^x$ . If  $a = C^+ b$  (where  $C^+$  denotes the pseudoinverse of  $C$ ), then in **ZDot** we may set

$$\sigma_W^2 \mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y^i}} = a_i. \quad (67)$$
This definition agrees with the partial derivative expectation by Stein's lemma when the latter is well defined. [Theorem B.4](#) holds with this broader definition of partial derivative expectation.

Pseudo-Lipschitz functions are, roughly speaking, functions whose weak derivatives are polynomially bounded.

<span id="page-16-2"></span>**Definition B.7.** A function  $f : \mathbb{R}^k \rightarrow \mathbb{R}$  is called *pseudo-Lipschitz* of degree  $d$  if  $|f(x) - f(y)| \leq C\|x - y\|(1 + \sum_{i=1}^k |x_i|^d + |y_i|^d)$  for some  $C$ . We say  $f$  is pseudo-Lipschitz if it is so for any degree.

Here are some basic properties of pseudo-Lipschitz functions:

- • The norm  $\|\cdot\|$  in [Definition B.7](#) can be any norm equivalent to the  $\ell_2$  norm, e.g.  $\ell_p, p \geq 1$ , norms. Similarly,  $\sum_{i=1}^k |x_i|^d + |y_i|^d$  can be replaced by  $\|x\|_p^d + \|y\|_p^d$ , for any  $p \geq 1$ .
- • A pseudo-Lipschitz function is polynomially bounded.
- • A composition of pseudo-Lipschitz functions of degrees  $d_1$  and  $d_2$  is pseudo-Lipschitz of degree  $d_1 + d_2$ .
- • A pseudo-Lipschitz function is Lipschitz on any compact set.

We adopt the following assumption for the Master Theorem Theorem B.4.

<span id="page-16-1"></span>

## Assumption B.8. Suppose

1. If a function  $\phi(; -) : \mathbb{R}^{0+l} \rightarrow \mathbb{R}$  with only parameter arguments is used in **MOMENT**, then  $\phi$  is continuous in those arguments.
2. Any other function  $\phi(-; -) : \mathbb{R}^{k+l} \rightarrow \mathbb{R}$  with parameters (where  $k > 0$ ) used in **NONLIN** or **MOMENT** is pseudo-Lipschitz in all of its arguments (both inputs and parameters).

Statement 1 in [Assumption B.8](#) essentially says that if we have scalars  $\theta_1, \dots, \theta_l$  in the program, then we can produce a new scalar by applying a continuous function (a weaker restriction than a pseudo-Lipschitz function) to them. Indeed, if  $\theta_1, \dots, \theta_l$  converge almost surely, then this new scalar does too. In our setting, statement 1 is used to allow any loss function whose derivative is continuous.

Other versions of the Master Theorem can be found in (Yang, 2020b), for example, versions where the we do not assume any smoothness condition at all on the nonlinearities beyond that they be polynomially bounded, in exchange for assuming what’s called a rank stability condition. This rank stability should be generically true, but checking it rigorously is subtle, so we are content with the pseudo-Lipschitz condition in this paper.

<!-- page 18 -->

<span id="page-17-2"></span>![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_17_Diagram_17.jpeg)

<span id="page-17-3"></span>

Figure 4: Layernorm and attention can be implemented with NETSOR  $\top^+$ .

![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_17_Diagram_19.jpeg)

Figure 5: Convolution can be implemented with NETSOR  $\top$ .

<span id="page-17-1"></span>

### C. More Diagrams

We can augment the graphical form of NETSOR  $\top$  to accommodate the MOMENT instruction in NETSOR  $\top^+$ . See Fig. 4 for an example for layernorm and attention. In short, we denote scalar variables with a square, in contrast to the circle for vector variables, and we use a “bar-gate” to denote the MOMENT, where the function in the gate corresponds to  $\psi$  in MOMENT.

In addition, for more examples of the expressivity of NETSOR  $\top$ , Figs. 5 and 6 demonstrate convolution and MLP backpropagation in NETSOR  $\top$ .

<span id="page-17-0"></span>

### D. Proof of Main Result

We dedicate the following section to prove Theorem 5.3. We will begin by proving a simplified version under the same assumptions as Section 5.1, as reproduced below:

<span id="page-17-5"></span>**Setup D.1** (Representable NN in NTK Parametrization). *Suppose a neural network  $f \in \mathbb{R}$  is represented by a NETSOR  $\top$  program (in the sense of Definition 4.2) whose NONLIN all have polynomially bounded derivatives.<sup>27</sup> Adopt the NTK parametrization: for every matrix parameter  $W \in \mathbb{R}^{n \times n}$  of  $f$ , we factor  $W = \frac{1}{\sqrt{n}}w$  where  $w$  is the trainable parameter; likewise, for each input layer matrix  $U^i \in \mathbb{R}^{n \times d}$ , we factor  $U^i = \frac{1}{\sqrt{d}}u^i$ , and likewise the output matrix  $V = \frac{1}{\sqrt{n}}v$ . We randomly initialize all trainable parameters iid as  $\mathcal{N}(0, 1)$ . Furthermore, we assume the following:*

- A1. *Input and output layers  $\{u^i\}$ ,  $v$ , as well as biases are not trained (only  $\mathbb{R}^{n \times n}$  weight matrices are trained)*.
- A2. *The forward pass does not use both a matrix and its transpose (in different MATMULs)*.

<span id="page-17-6"></span><span id="page-17-4"></span>

<sup>27</sup>More generally, we can allow any pseudo-Lipschitz function here, but for simplicity we go with the statement in the main text.

<!-- page 19 -->

![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_18_Diagram_680.jpeg)

<span id="page-18-1"></span>

Figure 6: Backpropagation (of an MLP  $f$ ) can be implemented in NETSOR  $\top$ . However, NETSOR  $\top$  cannot express the loss derivative, so we cannot unroll multiple steps of SGD in NETSOR  $\top$ , unlike NETSOR  $\top^+$ .

*A3. The output is a scalar  $f \in \mathbb{R}$ .*

<span id="page-18-4"></span>*A4. We assume the last layer embedding is a  $G$ -var.*

Our main result is to show that the SGD training of such a neural network described in [Setup 5.2](#) reduces to kernel gradient descent with kernel  $\mathring{\mathcal{K}}$  in the infinite-width limit.

**Theorem D.2** (NTKTRAIN is Architecturally Universal). *Consider training a network  $f$  described in [Setup D.1](#) via SGD with batch-size 1 and (WLOG) learning rate 1. Let  $\xi_t$  be the input and  $\mathcal{L}_t : \mathbb{R} \rightarrow \mathbb{R}$  be the loss function (absorbing the label) at time  $t$ . Suppose  $\mathcal{L}_t$  is continuous for all  $t$ . Then, for any  $\xi$  and  $t$ ,  $f_t(\xi)$  converges almost surely to a random variable  $\mathring{f}_t(\xi)$  as width  $\rightarrow \infty$ , such that*

$$\mathring{f}_{t+1}(\xi) - \mathring{f}_t(\xi) = -\mathring{\mathcal{K}}(\xi, \xi_t) \mathcal{L}'_t(\mathring{f}_t(\xi_t)) \quad (68)$$

where  $\mathring{\mathcal{K}}$  is the infinite-width NTK (at initialization) of the neural network.

### D.1. SGD as a NETSOR $\top^+$ Program

SGD is comprised of a sequence of forward and backward passes computed on some architecture. WLOG, let  $\pi_0$  denote the *reduced program* implementing the body of network  $f$ , and let  $x(\xi)$  denote the final embedding such that  $f(\xi) = V^\top x(\xi)$ , we will now show how the SGD procedure on  $\pi_0$  can be implemented by a NETSOR  $\top^+$  program.

<span id="page-18-0"></span>

#### D.1.1. FIRST FORWARD PASS

While  $\pi_0$  implements the embeddings  $x(\xi)$  by definition, the outputs  $f(\xi)$  cannot be implemented trivially in a program since that at initialization  $f(\xi) = \frac{v^\top x(\xi)}{\sqrt{n}}$  is not deterministic, and converges non-trivially to a GP, violating the requirements of a scalar type in a NETSOR  $\top^+$  program which require all scalar types to converge to a deterministic limit as  $n \rightarrow \infty$ . Nevertheless, we can still easily express evolution of  $f$  *conditioned on (i.e. fixing) the values of  $f$  at initialization*. More formally, let  $\mathbf{f} = [f(\xi_0), f(\xi_1), \dots, f(\xi_{D-1})]^\top \in \mathbb{R}^D$  denote a fixed vector of outputs, and let  $X = [x(\xi_0), x(\xi_1), \dots, x(\xi_{D-1})]^\top \in \mathbb{R}^{n \times D}$  denote a fixed embedding matrix such that  $\mathbf{f} = \frac{X^\top v}{\sqrt{n}}$ . The distribution of  $v$  when conditioned on  $\mathbf{f}$  and  $X$  is given by (see e.g. (Yang, 2020b, Sec K.2))

<span id="page-18-2"></span>
$$v \stackrel{\text{d}}{=} _{\mathbf{f}, X} \sqrt{n} X^+ \mathbf{f} + \Pi \mathbf{v} \quad (69)$$

where  $X^+$  is the pseudo-inverse of  $X$ ,  $\mathbf{v}$  is an independent copy of  $v$  and  $\Pi$  is the projection operator projecting unto the orthogonal complement of the space spanned by  $X$ . Namely:

$$X^+ = \frac{1}{n} X \left( \frac{X^\top X}{n} \right)^+, \quad \Pi = I - X^+ X^\top \quad (70)$$

Denote  $\Sigma = \frac{X^\top X}{n} \in \mathbb{R}^{D \times D}$ ,  $\mu = \frac{X^\top v}{n} \in \mathbb{R}^D$ . Define

<span id="page-18-3"></span>
$$\hat{v} \stackrel{\text{def}}{=} X \left( \frac{\Sigma^+ \mathbf{f}}{\sqrt{n}} \right) + \mathbf{v} - X \Sigma^+ \mu. \quad (71)$$

<!-- page 20 -->

Then we see via Eq. (69) that

$$v \stackrel{d}{=} \mathbf{f}_{,X} \hat{v}. \quad (72)$$

Given  $\mathbf{v}$  and (the columns of)  $\mathbf{X}$  as vectors and  $\mathbf{f}$  as scalars in a program,  $\hat{v}$  may be defined in the same program via **NONLIN**, where  $\frac{\Sigma^+ \mathbf{f}}{\sqrt{n}}$  and  $\Sigma^+ \mu$  (both finite-dimensional) provide coefficients for the linear combination over (columns of)  $\mathbf{X}$ . Formally, to express the evolution of  $f$  conditioned on  $f_0 = \mathbf{f}$  at initialization, the program will calculate the first forward pass up to  $\mathbf{X}$ , calculate the loss derivatives  $\chi$  assuming  $f_0 = \mathbf{f}$ , and then proceed with the backward pass and later forward/backward passes with  $\mathbf{v}$  replaced by  $\hat{v}$ .

However, since  $\frac{\Sigma^+ \mathbf{f}}{\sqrt{n}}$ ,  $\mu \xrightarrow{\text{a.s.}} 0$  and  $\Sigma^+ \xrightarrow{\text{a.s.}} \mathring{\Sigma}^+$  (by rank stability, c.f. (Yang, 2020b, Lemma L.11)), these coefficients of the linear combination converge to 0, so that  $Z^{\hat{v}} = Z^{\mathbf{v}}$ . Intuitively, this means that the distribution of  $\mathbf{v}$  conditioned on the equality  $\mathbf{f} = \mathbf{X}^\top \mathbf{v} / \sqrt{n}$  is asymptotically the same as no conditioning as  $n \rightarrow \infty$ . Thus, for the limit calculation of  $\delta f_t$  and other quantities, it ends up not mattering whether we use  $\hat{v}$  or  $\mathbf{v}$ .

**Computing The Loss Derivatives** The loss derivative  $\chi(\xi) = \frac{\partial \mathcal{L}(f(\xi))}{\partial(f(\xi))}$  after the first forward pass given  $f(\xi)$  can be implemented with **MOMENT** instructions using  $\psi(; f(\xi)) = \mathcal{L}'(f(\xi))$ .

<span id="page-19-4"></span>

#### D.1.2. IMPLEMENTING SGD

Under SGD, the update at step  $t + 1$  to any weight  $w \in \mathbb{R}^{n \times n}$  is given by:

<span id="page-19-0"></span>
$$w_{t+1} - w_t = -\chi_t \sum_{\mathbf{g}, \mathbf{h}: \mathbf{g} = W \mathbf{h}} \frac{d\mathbf{g}_t \mathbf{h}_t^\top}{n}. \quad (73)$$

where the summation in Eq. (73) is over all pairs of vectors  $\mathbf{g}, \mathbf{h}$  in program  $\pi_0$  satisfying  $\mathbf{g} = W \mathbf{h}$  (there can be multiple such pairs since  $\pi_0$  may reuse the same matrix  $W$ ).

To write the full unrolled SGD as a  $\text{NETSOR} \top^+$  program, we will need to implement the error signal  $d\mathbf{g}_t \stackrel{\text{def}}{=} \sqrt{n} \frac{\partial f_t}{\partial \mathbf{g}_t}$  for each G-var  $\mathbf{g}$  at time  $t$ . To accomplish this, we recall the notion of paths in program  $\pi_0$ :

**Definition 5.5** (Paths). In a  $\text{NETSOR} \top$  program, a path  $p$  starts with an X-var and ends with a G-var, alternating between X- and G-vars along the path. We write  $p^0$  for the starting X-var,  $p^1$  for the following G-var, and so on, as well as  $p^{-1}$  for the ending G-var (see Fig. 2 for a graphical illustration). For odd  $i$ , let  $W^{p^i}$  denote the defining matrix of G-var  $p^i$ . For two equal length paths  $p, q$ , we write  $p \cong q$  (path  $p$  is isomorphic to path  $q$ ) if for all odd  $i$ ,  $W^{p^i}$  is the same matrix as  $W^{q^i}$ .<sup>28</sup> In other words, we say path  $p$  is isomorphic to path  $q$  if their sequences of **MATMUL** matrices are identical, (but the **NONLIN** don't have to be, see Fig. 3 for a graphical illustration). Let  $|p|$  denote the number of vectors in  $p$  (this is always an even number).

Note that a path  $p$  represents a series of nodes independent of an input, and can be instantiated as  $p(\xi)$  by an input  $\xi$ , resulting in a series of instantiated G-vars and X-vars  $p^i(\xi)$ .

For any G-var  $\mathbf{g} = W \mathbf{h}$ , we can write the error term  $d\mathbf{g}$  as the summation of errors signals over paths  $p$ :

<span id="page-19-3"></span>
$$d\mathbf{g}(\xi) = \sum_{p: p^{-1} = x, p^1 = g} J^p(\xi) \quad (74)$$

$$\text{where } J^p = \left( \frac{\partial p^2}{\partial p^1} \right)^\top \left( \frac{\partial p^{-2}}{\partial p^{-3}} \right)^\top \dots \left( \frac{\partial p^{-1}}{\partial p^{-2}} \right)^\top \mathbf{v} \quad (75)$$

(Here again,  $J^p$  represents a symbolic computation that can be instantiated with an input  $J^p(\xi)$ ). Note that  $J^p$  can be defined recursively:

<span id="page-19-2"></span>
$$J^p = \left( \frac{\partial p^2}{\partial p^1} \right)^\top \left( \frac{\partial p^3}{\partial p^2} \right)^\top J^{p:3} \quad (76)$$

<span id="page-19-1"></span>

<sup>28</sup>Here we are talking about equality of symbols rather than equality of values of those symbols.

<!-- page 21 -->

where  $J_{p:k}, k \leq |p|$  is defined as:

$$J^{p:k} \stackrel{\text{def}}{=} \begin{cases} \left(\frac{\partial p^{k+1}}{\partial p^k}\right)^\top \left(\frac{\partial p^{-2}}{\partial p^{-3}}\right)^\top \cdots \left(\frac{\partial p^{-1}}{\partial p^{-2}}\right)^\top v & k < |p| \\ v & k = |p| \end{cases} \quad (77)$$

Recall that each path  $p$  starts with an X-var  $p^0$ , and alternates between G and X vars. Let  $W^{p^3}$  denote the defining weight matrix of G-var  $p^3$  (i.e  $p^3 = W^{p^3} p^2$ ), and let  $p^2 = \psi(\dots, p^1, \dots)$ . Then we can re-write Eq. (76) as:

<span id="page-20-0"></span>
$$J^p = \psi'(..., p^1, ...) \odot J^{p:2}, \quad J^{p:2} = (W^{p^3})^\top J^{p:3} \quad (78)$$

Note that [Eq. \(78\)](#) can be written in NETSOR$^\top$ language using [MATMUL](#) instructions using the transposed weights, and [NONLIN](#) instructions using  $\psi'$ , which is pseudo-Lipschitz by [Setup D.1](#).

Recall that  $\pi_0$  is the program defining the network architecture. We now write the unrolled SGD of this network in a new program  $\pi$ . Below, recall that lack of time subscript means  $t = 0$  (e.g.  $W$  means  $W_0$ , the initialized value). In addition, feel free to revisit the notations explained before [Appendix A](#).

- • If  $g = Wh \in \pi_0$ , then:

$$\delta \tilde{g}_{t+1} = \sqrt{n}(W_{t+1} \tilde{h}_{t+1} - W_t \tilde{h}_t) = W \delta \tilde{h}_{t+1} + \sqrt{n}(W_{t+1} - W_t) \tilde{h}_t + \sum_{s=0}^t (W_{s+1} - W_s) \delta \tilde{h}_{t+1}. \quad (79)$$

where, using Eq. (73), we have

<span id="page-20-3"></span><span id="page-20-2"></span><span id="page-20-1"></span>
$$\begin{aligned} \sqrt{n}(W_{t+1} - W_t)\tilde{h}_t &= -\chi_t \sum_{\mathtt{g}, \mathtt{h}: \mathtt{g} = W\mathtt{h}} d\mathtt{g}_t \frac{\mathtt{h}_t^\top \tilde{h}_t}{n} && (80) \\ \sum_{s=0}^t (W_{s+1} - W_s)\delta\tilde{h}_{t+1} &= -\sum_{s=0}^t \frac{\chi_s}{\sqrt{n}} \sum_{\mathtt{g}, \mathtt{h}: \mathtt{g} = W\mathtt{h}} d\mathtt{g}_s \frac{\mathtt{h}_s^\top \delta\tilde{h}_t}{n} && (81) \end{aligned}$$

**Tensor Program implementation**  Eqs. (79) to (81) may be easily implemented using NETSOR$^{\top+}$ instructions.

For instance, Eq. (80) (assuming the sum sums over a single pair $\{\mathtt{h}, \mathtt{g}\}$) may be implemented using **MOMENT** and **NONLIN<sup>+</sup>** instructions as follows: the term $\frac{\mathtt{h}_t^\top \tilde{h}_t}{n}$ may be implemented by a **MOMENT** instruction with $\psi(\tilde{h}_t, \mathtt{h}_t) = \frac{1}{n} \sum_\alpha (\tilde{h}_t)_\alpha (\mathtt{h}_t)_\alpha$. The full term is then a **NONLIN<sup>+</sup>** instructions $\psi(d\mathtt{g}_t; \chi_t, \{\frac{\mathtt{h}_t^\top \tilde{h}_t}{n}\}_\mathtt{h})$ with scalars $\chi_t, \{\frac{\mathtt{h}_t^\top \tilde{h}_t}{n}\}_\mathtt{h}$ and vector $d\mathtt{g}_t$.

- • If  $g = \psi(h^1, \dots, h^k) \in \pi_0$ , then

$$\delta \tilde{g}_{t+1} = \sqrt{n} \left( \psi(\tilde{h}_t^1 + \frac{\delta \tilde{h}_{t+1}^1}{\sqrt{n}}, \dots, \tilde{h}_t^k + \frac{\delta \tilde{h}_{t+1}^k}{\sqrt{n}}) - \psi(\tilde{h}_t^1, \dots, \tilde{h}_t^k) \right). \quad (82)$$

**Tensor Program implementation**  Eq. (82) may be implemented as a **NONLIN<sup>+</sup>** instruction:

<span id="page-20-5"></span><span id="page-20-4"></span>
$$\delta \tilde{g}_{t+1} := \psi^* \left( \{\tilde{h}_t^i\}_{i=1}^k \cup \{\delta \tilde{h}_{t+1}^i\}_{i=1}^k; \frac{1}{\sqrt{n}} \right) \quad (83)$$

for a set of vectors  $\{\tilde{h}_t^i\}_{i=1}^k, \{\delta \tilde{h}_{t+1}^i\}_{i=1}^k$  and a scalar  $\frac{1}{\sqrt{n}}$ , where:

$$\psi^\star(\{\mu^i\}_{i=1}^k \cup \{\nu^i\}_{i=1}^k; \theta)_\alpha \stackrel{\text{def}}{=} \begin{cases} \dfrac{\psi(\mu^1 + \theta\nu^1, \ldots, \mu^k + \theta\nu^k)_\alpha - \psi(\mu^1, \ldots, \mu^k)_\alpha}{\theta} & \theta > 0 \\ \sum_{i=1}^k \dfrac{\partial \psi(\mu^1, \ldots, \mu^k)_\alpha}{\partial \mu^i_\alpha} \nu^i_\alpha & \theta = 0. \end{cases} \quad (84)$$

Since  $\psi'$  is pseudo-Lipschitz by [Setup D.1](#),  $\psi^*$  is pseudo-Lipschitz in all of its inputs as well.

- • WLOG assume  $f(\xi) = \frac{v^\top x(\xi)}{\sqrt{n}}$ , then:

$$\tilde{f}_{t+1} = \frac{v^\top \delta \tilde{x}_{t+1}}{n}, \quad \chi_t = \nabla_{f_t} \mathcal{L}_t. \quad (85)$$

<!-- page 22 -->

**Tensor Program implementation** the scalar type outputs  $f_t(\xi)$  at  $t > 0$  for any input  $\xi$  can be implemented using the **MOMENT** instruction. The loss derivative  $\chi_t, t > 0$  given  $f_t$  can be implemented with **MOMENT** instructions using  $\psi(-; f(\xi)) = \mathcal{L}'(f(\xi))$  where  $f(\xi)$  is treated as a scalar type as in the first forward pass.

- • If  $g \in \mathbb{R}^n \in \pi_0$ :

<span id="page-21-4"></span><span id="page-21-3"></span><span id="page-21-2"></span><span id="page-21-1"></span>
$$g_{t+1}(\xi) = g(\xi) + \frac{1}{\sqrt{n}} \sum_{s=1}^{t+1} \delta g_s(\xi) \quad (86)$$

**Tensor Program implementation**  $\tilde{g}_{t+1}$  is implemented using a **NONLIN<sup>+</sup>** instruction  $g_{t+1}(\xi) = \psi(g(\xi) \cup \{\delta g_s(\xi)\}_{s=1}^{t+1}; \frac{1}{\sqrt{n}})$  with  $\psi(\mu \cup \{\nu_s\}_{s=1}^{t+1}; \theta) = \mu + \theta \sum_s \nu_s$ .

- • If  $g = Wh \in \pi_0$ , then using Eq. (74):

$$\begin{aligned} dg(\xi)_{t+1} &= \sum_{p: p^{-1} = x, p^1 = g} J^p_{t+1}(\xi) && (87) \\ J^p_{t+1} &= \psi'(\ldots, p^1_{t+1}, \ldots) \odot \big((W^{p^3}_{t+1})^\top J^{p:3}_{t+1}\big) && (88) \end{aligned}$$

Using Eq. (76),  $J_{t+1}^p$  is implemented recursively starting from  $J_{t+1}^{p:-2} = (W_{t+1}^{p^{-1}})^\top v$ . Plugging in the weights update at time  $t + 1$  (Appendix D.1.2):

$$\begin{aligned} J^{p:-2}_{t+1} = (W^{p^{-1}}_t + W^{p^{-1}}_{t+1} - W^{p^{-1}}_t)^\top v &= J^{p:-2}_t - \chi_t \sum_{\mathtt{g}, \mathtt{h}: \mathtt{g} = W^{p^{-1}}_{t+1} \mathtt{h}} \frac{\mathtt{h}_t}{\sqrt{n}} \frac{d\mathtt{g}_t^\top v}{n} && (89) \\ J^p_{t+1} &= \psi'\Big(\ldots, p^1_t + \frac{\delta p^1_{t+1}}{\sqrt{n}}, \ldots\Big) \odot J^{p:2}_{t+1} && (90) \end{aligned}$$

**Tensor Program implementation**  $dg(\xi)_{t+1}$  is implemented using **MOMENT** and **NONLIN<sup>+</sup>** instructions.

For further illustration, we present in Algorithm 1 a program implementation of the first iteration of SGD on the two hidden layer MLP specified in Appendix A.2, but where only the middle layer w is trained; in Fig. 7 we have its graphical form. Naturally, the following SGD steps can be implemented in a similar fashion.

<span id="page-21-0"></span>**Algorithm 1** NETSOR$^{\top+}$  program  $\pi_1$  implementing the first update  $\tilde{f}_1 - \tilde{f}$ . Note that in this example,  $\psi$  represents multiple functions, while  $\phi$  is a fixed function representing the non-linearity of the MLP in [Appendix A.2](#). Technically, we should have  $\hat{v}$  as defined in [Appendix D.1.1](#) instead of  $v$ , but as explained there, this does not affect the limit.

**Input:**  $\mathcal{W} = \{w\}, \mathcal{V} = \{v, g = g_0(\xi_0), \tilde{g} = g_0(\tilde{\xi})\}, \mathcal{C} = \{f = f_0(\xi_0), \tilde{f} = f_0(\tilde{\xi})\}$ 

**MOMENT:**  $\chi := \mathcal{L}'(f)$   
**NONLIN<sup>+</sup>:**  $z := \phi(g)$   
**NONLIN<sup>+</sup>:**  $\tilde{z} := \phi(\tilde{g})$   
**MATMUL:**  $h := Wg$   
**MATMUL:**  $\tilde{h} := W\tilde{g}$   
**NONLIN<sup>+</sup>:**  $\tilde{z} := \phi(\tilde{g})$   
**MOMENT:**  $\theta := \psi(z, \tilde{z}) = \frac{z^\top \tilde{z}}{n}$   
**NONLIN:**  $dh := \psi(v, h) = \phi'(h) \odot v$   
**NONLIN<sup>+</sup>:**  $\delta \tilde{h}_1 := \psi(dh; \theta, \chi) = -\chi \theta dh$   
**NONLIN<sup>+</sup>:**  $\delta \tilde{x} := \psi(\tilde{h}, \delta \tilde{h}_1; \frac{1}{\sqrt{n}}) = \sqrt{n}(\phi(\tilde{h} + \frac{\delta \tilde{h}_1}{\sqrt{n}}) - \phi(\tilde{h}))$   
**MOMENT:**  $\tilde{f}_1 - \tilde{f} = \frac{v^\top \delta \tilde{x}}{n}$   
**Output:**  $\tilde{f}_1 - \tilde{f}$ 

<!-- page 23 -->

<span id="page-22-0"></span>![](../../figures/TENSOR_PROGRAMS_IIB_ARCHITECTURAL_UNIVERSALITY_OF_NEURAL_TANGENT_KERNEL_TRAINING_DYNAMICS/_page_22_Diagram_14.jpeg)

Figure 7: Graphical form of NETSOR  $\top^+$  program (Algorithm 1) encoding the first training step and the effect on the test set on the two hidden layer MLP specified in Appendix A.2, but where only the middle layer  $w$  is trained. Technically, we should have  $\hat{v}$  as defined in Appendix D.1.1 instead of  $v$ , but as explained there, this does not affect the limit.

**SGD in the Infinite Width Limit** According to the NETSOR  $\top^+$  rules as specified in Definition B.3, we have the following identities:

- • If  $g = Wh$ , then using Eqs. (79) to (81): (Here  $Z^{dg_t} = Z^{dg_t(\xi_t)}$ ,  $Z^{h_t} = Z^{h_t(\xi_t)}$ , and  $Z^{\bar{h}} = Z^{h_t(\bar{\xi})}$ )

<span id="page-22-3"></span>
$$Z^{\delta \bar{g}_{t+1}} = Z^{W \delta \bar{h}_{t+1}} - \chi_t \sum_{\mathbf{g}, \mathbf{h}: \mathbf{g} = W\mathbf{h}} Z^{dg_t} \mathbb{E} [Z^{h_t} Z^{\bar{h}}] \quad (91)$$

$$\text{where} \quad Z^{W \delta \bar{h}_{t+1}} = \hat{Z}^{W \delta \bar{h}_{t+1}} + \sum_y Z^{\bar{y}} \mathbb{E} \frac{\partial Z^{\delta \bar{h}_{t+1}}}{\partial \hat{Z}^{W^\top \bar{y}}}. \quad (92)$$

- • If  $g = \psi(h^1, \dots, h^k)$ , then using Eqs. (82) and (84), taking the limit  $1/\sqrt{n} \rightarrow 0$ ,

<span id="page-22-4"></span>
$$Z^{\delta \bar{g}_{t+1}} = \sum_{i=1}^k \frac{\partial \psi(Z^{\bar{h}^1}, \dots, Z^{\bar{h}^k})}{\partial Z^{\bar{h}^i}} Z^{\delta \bar{h}_{t+1}^i}. \quad (93)$$

- • Using Eqs. (86), (87), (89) and (90) and taking  $\frac{1}{\sqrt{n}} \rightarrow 0$ , we have by ZNONLIN<sup>+</sup>:

$$Z^{g_t(\xi)} = Z^{g_0(\xi)}, \quad Z^{dg_t(\xi)} = Z^{dg_0(\xi)} \quad \text{for any vector } g \in \pi_0 \text{ at time } t. \quad (94)$$

## D.2. Deriving The NTK

Instantiate paths  $p$  and  $q$  on two inputs  $\xi, \xi'$  by  $p = p(\xi), q = q(\xi')$  (abusing notation slightly). We define an inner product between them as follows:

<span id="page-22-1"></span>
$$\langle p, q \rangle \stackrel{\text{def}}{=} \mathbb{E} [Z^{p^0} Z^{q^0}] \prod_{i=2, \text{even}}^{|p|-2} \mathbb{E} \left[ \frac{\partial Z^{p^i}}{\partial Z^{p^{i-1}}} \frac{\partial Z^{q^i}}{\partial Z^{q^{i-1}}} \right]. \quad (95)$$

where  $p^i, q^i$  are X-vars for all even  $i$ . Note that for even  $i$ ,  $p^i$  is always of the form  $p^i = \psi(\dots, p^{i-1}, \dots)$  for some  $\psi$ . So the partial derivatives in Eq. (95) are just  $\frac{\partial Z^{p^i}}{\partial Z^{p^{i-1}}(\xi)} = \psi'(\dots, Z^{p^{i-1}}, \dots)$ .

<span id="page-22-2"></span>Our goal in this section is to prove

<!-- page 24 -->

## **Proposition D.3.**

$$\mathring{\mathcal{K}}(\xi, \tilde{\xi}) = \sum_{p, q: p^{-1} = q^{-1} = x, p \cong q} \langle p(\xi), q(\tilde{\xi}) \rangle. \quad (96)$$

For each weight  $W \in \mathcal{W}$ , the gradient of the output with respect to  $w$  is given by:

<span id="page-23-2"></span><span id="page-23-0"></span>
$$\nabla_w f(\xi) = \sum_{g, h: g = W h} \frac{dg(\xi) h(\xi)^\top}{n} \quad (97)$$

Here,  $g, h$  represent nodes in program  $\pi_0$  that can be instantiated by an input  $\xi$ . The NTK of  $f$  can be expressed as:

$$\mathring{\mathcal{K}}(\xi, \tilde{\xi}) = \lim_{n \rightarrow \infty} \sum_{W \in \mathcal{W}} \langle \nabla_w f(\xi), \nabla_w f(\tilde{\xi}) \rangle \quad (98)$$

$$= \lim_{n \rightarrow \infty} \sum_{W \in \mathcal{W}} \sum_{g, h: g = W h} \sum_{\mathbf{g}, \mathbf{h}: \mathbf{g} = W \mathbf{h}} \frac{dg(\xi)^\top d\mathbf{g}(\tilde{\xi})}{n} \frac{h(\xi)^\top \mathbf{h}(\tilde{\xi})}{n} \quad (99)$$

$$= \sum_{W \in \mathcal{W}} \sum_{g, h: g = W h} \sum_{\mathbf{g}, \mathbf{h}: \mathbf{g} = W \mathbf{h}} \mathbb{E} [Z^{dg(\xi)} Z^{d\mathbf{g}(\tilde{\xi})}] \mathbb{E} [Z^{h(\xi)} Z^{\mathbf{h}(\tilde{\xi})}]. \quad (100)$$

Using Eqs. (74) and (78), for any G-var  $g = W h$ , we can write the error term  $dg$  as the summation of errors signals over paths  $p$ :

$$dg(\xi) = \sum_{p: p^{-1} = x, p^1 = g} J^p(\xi), \quad J^p = \psi'(\dots, p^1, \dots) \odot ((W^{p^3})^\top J^{p:3}) \quad (101)$$

Hence we can write:

$$\mathbb{E} [Z^{dg(\xi)} Z^{dg(\tilde{\xi})}] = \sum_{p^1 = g, p^{-1} = x, q^1 = g, q^{-1} = x} \mathbb{E} [Z^{J^p(\xi)} Z^{J^q(\tilde{\xi})}] \quad (102)$$

<span id="page-23-1"></span>
$$Z^{J^p} = Z^{(W^{p^3})^\top J^{p:3}} \frac{\partial Z^{p^2}}{\partial Z^{p^1}} \quad (103)$$

where  $\psi'$  denotes the derivative w.r.t.  $p^1$ . By Simple GIA Check (Yang, 2020a), we have that  $Z^{(W^{p^3})^\top J^{p:3}} = \hat{Z}^{(W^{p^3})^\top J^{p:3}}$  (see ZMAtMUL). Hence, with abuse of notation  $J^p = J^p(\xi)$ ,  $J^q = J^q(\tilde{\xi})$ ,  $p = p(\xi)$ ,  $q = q(\tilde{\xi})$ , we have

$$\mathbb{E} [Z^{J^p} Z^{J^q}] = \mathbb{E} [\hat{Z}^{(W^{p^3})^\top J^{p:3}} \hat{Z}^{(W^{q^3})^\top J^{q:3}}] \mathbb{E} \left[ \frac{\partial Z^{p^2}}{\partial Z^{p^1}} \frac{\partial Z^{q^2}}{\partial Z^{q^1}} \right]. \quad (104)$$

From the definition of ZHAT, the expectation  $\mathbb{E} [\hat{Z}^{(W^{p^3})^\top J^{p:3}} \hat{Z}^{(W^{q^3})^\top J^{q:3}}]$  vanishes if the weights  $W^{p^3}$  and  $W^{q^3}$  are not symbolically the same (i.e  $W^{p^3} \triangleq W^{q^3}$ ). Then by ZHAT,

$$\mathbb{E} [\hat{Z}^{(W^{p^3})^\top J^{p:3}} \hat{Z}^{(W^{q^3})^\top J^{q:3}}] = \begin{cases} \mathbb{E} [Z^{J^{p:3}} Z^{J^{q:3}}] & \text{if } W^{p^3} \triangleq W^{q^3} \\ 0 & \text{otherwise.} \end{cases} \quad (105)$$

Applying this logic recursively, we have

$$\mathbb{E} [Z^{J^p} Z^{J^q}] = \begin{cases} \prod_{i=2, \text{even}}^{|p|-2} \mathbb{E} \left[ \frac{\partial Z^{p^i}}{\partial Z^{p^{i-1}}} \frac{\partial Z^{q^i}}{\partial Z^{q^{i-1}}} \right] & \text{if } p \cong q \\ 0 & \text{otherwise.} \end{cases} \quad (106)$$

Combining with Eqs. (74), (100) and (102) proves Proposition D.3.

<!-- page 25 -->

## D.3. Getting Claim 3.1

**Notation** For the remainder of the proof we abbreviate  $p = p(\tilde{\xi}), q = q(\xi_t), p^i = p^i(\tilde{\xi}), q^i = q^i(\xi_t)$  (i.e path  $p$  is always evaluated on  $\tilde{\xi}$ , while path  $q$  is always evaluated on  $\xi_t$ ).

We prove Claim 3.1 by inducting on all G-vars in the network. We begin by proving the following induction hypothesis.

**Definition D.4.** We write  $Z^x \equiv Z^y \;\mathrm{mod}\; \hat{Z}^{W\bullet}$  to denote that  $Z^x - Z^y$  is a linear combination of  $\hat{Z}^{Wu}$  for various vectors  $u$ .

Induction Hypothesis. At any time $t$ and G-var $g = Wh$, the following holds:

<span id="page-24-0"></span>
$$Z^{\delta \tilde{g}_{t+1}} \equiv -\chi_t \sum_{p: p^{-1} = g} \sum_{q: q \cong p} Z^{dq^{-1}} \langle p, q \rangle \;\mathrm{mod}\; \hat{Z}^{W\bullet} \quad (107)$$

Here, the sum is over all paths  $p$  with endpoint  $g$  and all paths  $q$  isomorphic to  $p$ . Recall that  $dq^{-1}$  is the (scaled) gradient  $dy$  where  $y = q^{-1}$  is the endpoint of  $q$ .

## D.3.1. BASE CASE

For initial G-vars  $g$ ,  $\delta \tilde{g}_t = 0$  since we are not training the input layers (Assumption A1.). This proves the base case since the sum in Eq. (107) has no terms and thus is 0.

## D.3.2. INDUCTIVE CASE

Suppose  $g = Wh$ , where  $h = \psi(h^1, \dots, h^k)$ , we then have using [Eq. \(91\)](#):

$$Z^{\delta \tilde{g}_{t+1}} \equiv \dot{Z}^{W \delta \tilde{h}_{t+1}} + \chi_t \sum_{\mathtt{g} = W\mathtt{h}} Z^{d\mathtt{g}_t} \, \mathbb{E}\big[Z^{\mathtt{h}_t} Z^{\tilde{h}}\big] \;\mathrm{mod}\; \hat{Z}^{W\bullet} \quad (108)$$

$$\text{where} \quad \dot{Z}^{W \delta \tilde{h}_{t+1}} = \sum_y Z^y \, \mathbb{E} \frac{\partial Z^{\delta \tilde{h}_{t+1}}}{\partial \hat{Z}^{W^\top y}}. \quad (109)$$

<span id="page-24-2"></span>

Note $\sum_{\mathtt{g} = W\mathtt{h}} Z^{d\mathtt{g}_t} \, \mathbb{E}\big[Z^{\mathtt{h}_t} Z^{\tilde{h}}\big]$ in Eq. (108) can be written as $\sum_{\mathtt{p}: \mathtt{p}^{-1} = g, |\mathtt{p}| = 2} \sum_{\mathtt{q} \cong \mathtt{p}} Z^{d\mathtt{q}^{-1}} \langle \mathtt{p}, \mathtt{q} \rangle$. Therefore, it suffices to show that

$$\dot{Z}^{W \delta \tilde{h}_{t+1}} = -\chi_t \sum_{\mathtt{p}: \mathtt{p}^{-1} = g, |\mathtt{p}| \geq 4} \sum_{\mathtt{q} \cong \mathtt{p}} Z^{d\mathtt{q}^{-1}} \langle \mathtt{p}, \mathtt{q} \rangle. \quad (110)$$

**Showing Eq. (110)** By Eq. (82):

<span id="page-24-6"></span><span id="page-24-4"></span><span id="page-24-3"></span><span id="page-24-1"></span>
$$Z^{\delta \tilde{h}_{t+1}} = \sum_{i=1}^k \frac{\partial Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i}} Z^{\delta \tilde{h}^i_{t+1}}. \quad (111)$$

Since  $Z^{\tilde{h}^1}, \dots, Z^{\tilde{h}^k}$  do not depend on  $Z^{W^\top y}$  for any  $y$  (by the assumption that we don't use both a matrix and its transpose in the forward pass), from Eq. (111) we have for any  $y$ :

<span id="page-24-5"></span>
$$\mathbb{E}\left[\frac{\partial Z^{\delta \tilde{h}_{t+1}}}{\partial \hat{Z}^{W^\top y}}\right] = \sum_{i=1}^k \mathbb{E}\left[\frac{\partial Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i}} \frac{\partial Z^{\delta \tilde{h}^i_{t+1}}}{\partial \hat{Z}^{W^\top y}}\right]. \quad (112)$$

Applying the induction hypothesis Eq. (107) to each G-var  $h^i$ , we get

$$\frac{\partial Z^{\delta \tilde{h}^i_{t+1}}}{\partial \hat{Z}^{W^\top y}} = -\chi_t \sum_{p: p^{-1} = h^i} \sum_{q: q \cong p} \frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}} \langle p, q \rangle \;\mathrm{mod}\; \hat{Z}^{W\bullet} \quad (113)$$

Plugging this back into  $\dot{Z}^{W\delta\tilde{h}_{t+1}}$  (Eq. (109)), we get

$$\dot{Z}^{W \delta \tilde{h}_{t+1}} = -\chi_t \sum_y Z^y \sum_{i=1}^k \sum_{p: p^{-1} = h^i} \sum_{q: q \cong p} \langle p, q \rangle \, \mathbb{E}\left[\frac{\partial Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i}} \frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}}\right]. \quad (114)$$

<!-- page 26 -->

Note that for any path  $p$  with  $p^{-1} = h^i$ , we may extend  $p$  by vectors  $g, h$  (recall  $g = Wh$  and  $h = \psi(h^1, \dots, h^k)$ ). Let  $p$  denote this extension. If  $q$  is a path such that

<span id="page-25-2"></span>
$$q \cong p \quad \text{and} \quad \frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}} = \frac{\partial Z^{q^{-2}}}{\partial Z^{q^{-3}}}, \quad (115)$$

then

$$\langle p, q \rangle \mathbb{E} \left[ \frac{\partial Z^{\bar{h}}}{\partial Z^{\bar{h}^i}} \frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}} \right] = \langle p, q \rangle. \quad (116)$$

Our goal now is to show  $q$  in Eq. (114) can be extended appropriately such that we may rewrite Eq. (114) as Eq. (110). This will be done through explicitly computing the term  $\frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}}$  in Eq. (114).

**Computing**  $\frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}}$  Suppose  $\{g^1, \dots, g^r\}$  are all G-vars in the program  $\pi_0$  that depend on  $q^{-1}$  i.e for all  $1 \leq j \leq r$ , we have  $g^j = W^j z^j$  where  $z^j = \psi_j(\dots, q^{-1}, \dots)$  and where  $W^j$  can be same or different matrices for different  $j$ . Note that it follows that:

<span id="page-25-1"></span>
$$dq^{-1} = \sum_{j=1}^r \psi'_j(\dots, q^{-1}, \dots) \odot ((W^j)^\top dg^j) \quad (117)$$

<span id="page-25-3"></span><span id="page-25-0"></span>
$$Z^{dq^{-1}} = \sum_{j=1}^r \frac{\partial Z^{z^j}}{\partial Z^{q^{-1}}} Z^{(W^j)^\top dg^j} \quad (118)$$

$$\text{where} \quad Z^{(W^j)^\top dg^j} = \hat{Z}^{(W^j)^\top dg^j} + \dot{Z}^{(W^j)^\top dg^j} = \hat{Z}^{(W^j)^\top dg^j}. \quad (119)$$

Note that  $\dot{Z}^{(W^j)^\top dg^j} = 0$  in Eq. (119) from the gradient independence assumption (GIA) because we pass the Simple GIA Check. This may also be easily verified by explicitly computing  $\dot{Z}^{(W^j)^\top dg^j} = \sum_y Z^y \mathbb{E} \frac{\partial Z^{dg^j}}{\partial \hat{Z}^{W^y}}$ , and noticing that the expectation vanishes from the dependency of  $Z^{dg^j}$  on  $Z^v$  (i.e  $Z^{dg^j} = Z^v Z^\mu$  for some vector  $\mu$  which does not depend on  $v$ ). Since  $y$  does not depend on  $v$  and the last layer  $v$  is not trained, we have  $\mathbb{E} \frac{\partial Z^{dg^j}}{\partial \hat{Z}^{W^y}} = \mathbb{E}[Z^v] \mathbb{E}[..] = 0$ . Since we assumed that the forward propagation does not contain both  $W, W^\top$ , it follows from differentiating Eq. (118) that

$$\frac{\partial Z^{dq^{-1}}}{\partial \hat{Z}^{W^\top y}} = \sum_{j=1}^r \frac{\partial Z^{z^j}}{\partial Z^{q^{-1}}} \frac{\partial \hat{Z}^{(W^j)^\top dg^j}}{\partial \hat{Z}^{W^\top y}} = \sum_{j: W^j \triangleq W, dg^j = y} \frac{\partial Z^{z^j}}{\partial Z^{q^{-1}}}. \quad (120)$$

If this sum over  $j$  is nonempty, then there is a unique  $j$  such that  $W^j \triangleq W$  and  $dg^j = y$ . In such a case, we may extend the path  $q$  with  $g^j, z^j$  to form  $q$  satisfying Eq. (115). Plugging back into Eq. (114) we obtain Eq. (110) as desired.

Hence, we have proven the induction hypothesis.

### D.3.3. PROVING CLAIM 3.1 USING THE INDUCTION HYPOTHESIS

WLOG assume  $f(\xi) = V^\top x(\xi)$  for some G-var  $x(\xi)$ . Using the induction hypothesis and the Master Theorem (Theorem B.4), we have that:

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = \mathbb{E} Z^v Z^{\delta \bar{x}_{t+1}} = -\chi_t \sum_{p: p^{-1} = x} \sum_{q \cong q} \mathbb{E} [Z^v Z^{dq^{-1}}] \langle p, q \rangle. \quad (121)$$

Note that  $Z^{dq^{-1}} = Z^v$  for any path  $q : q^{-1} = x$ . Hence, with Eq. (96), we have

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = -\chi_t \sum_{p: p^{-1} = x} \sum_{q \cong p} \langle p, q \rangle = -\chi_t \mathring{\mathcal{K}}(\xi_t, \tilde{\xi}) \quad (122)$$

as desired.

<!-- page 27 -->

#### D.4. Relaxing Assumptions (A1.) to (A4.)

We now briefly discuss the case where Assumptions (A1.) to (A4.) are relaxed, as well as the case where  $f$  is represented by a NETSOR $\top^+$  program. As the proof of the general case follows roughly the same logic as in Setup D.1, we only discuss the meaningful differences in each case.

##### D.4.1. TRAINING THE FIRST AND LAST LAYERS

Recall the input and output layers are parameterized by  $\{u^i\}, v$  which now depend on  $t$ . The output evolution is now given by:

$$\tilde{f}_{t+1} - \tilde{f}_t = V_{t+1}^\top \tilde{x}_{t+1} - V_t^\top \tilde{x}_t = \frac{v^\top \delta \tilde{x}_{t+1}}{n} + \frac{\sqrt{n}(v_{t+1} - v_t)^\top \tilde{x}_t}{n} + \sum_{s=0}^t \frac{(v_{s+1} - v_s)^\top \delta \tilde{x}_{t+1}}{n}. \quad (123)$$

Plugging  $v_{t+1} - v_t = -\chi_t \frac{1}{\sqrt{n}} x_t$  into Eq. (123) and taking the limit (using NETSOR $\top^+$  rules):

$$\lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t = \mathbb{E} [Z^v Z^{\delta \tilde{x}_{t+1}}] - \chi_t \mathbb{E} [Z^{x(\xi_t)} Z^{\tilde{x}}]. \quad (124)$$

Evaluating  $\mathbb{E} [Z^v Z^{\delta \tilde{x}_{t+1}}]$  by induction requires altering the path definition so that each path  $p$  may start with an input  $\xi$ , and ends with a G-var (that is, a path either starts with an X-var or an input). We reuse the definition of inner product between  $p \cong q$  in Eq. (95), only when both start with inputs  $\xi, \tilde{\xi}$  respectively then  $\mathbb{E} [Z^{p^0} Z^{q^0}]$  implies  $\xi^\top \tilde{\xi}$ . The remainder of the proof follows the same logic as with Setup D.1. Note that the NTK in this case would yield:

<span id="page-26-0"></span>
$$\mathring{\mathcal{K}}(\xi_t, \tilde{\xi}) = \sum_{q \cong q} \langle p, q \rangle + \mathbb{E} [Z^{x(\xi_t)} Z^{\tilde{x}}]. \quad (125)$$

##### D.4.2. $W, W^\top$ IN THE FORWARD PASS

When both  $W, W^\top$  are allowed in the forward pass, the update equations for each  $w_t$  take the form:

$$w_{t+1} - w_t = -\chi_t \sum_{g, h: g=Wh} \frac{dg_t h_t^\top}{n} - \chi_t \sum_{g, h: g=W^\top h} \frac{h_t dg_t^\top}{n} \quad (126)$$

Some quick calculations using NETSOR $\top^+$  rules show that for G-vars:

- • If  $g = Wh$ :

$$Z^{\delta \tilde{g}_{t+1}} = Z^{W \delta \tilde{h}_{t+1}} - \chi_t \sum_{g, h: g=Wh} Z^{dg(\xi_t)} \mathbb{E} [Z^{h(\xi_t)} Z^{\tilde{h}}] - \chi_t \sum_{g, h: g=W^\top h} Z^{h(\xi_t)} \mathbb{E} [Z^{dg(\xi_t)} Z^{\tilde{h}}]. \quad (127)$$

- • If  $g = W^\top h$ :

$$Z^{\delta \tilde{g}_{t+1}} = Z^{W^\top \delta \tilde{h}_{t+1}} - \chi_t \sum_{g, h: g=W^\top h} Z^{dg(\xi_t)} \mathbb{E} [Z^{h(\xi_t)} Z^{\tilde{h}}] - \chi_t \sum_{g, h: g=Wh} Z^{h(\xi_t)} \mathbb{E} [Z^{dg(\xi_t)} Z^{\tilde{h}}]. \quad (128)$$

It is straightforward to show using GIA (Yang, 2020a) that  $\mathbb{E} [Z^{dg(\xi_t)} Z^{\tilde{h}}] = 0$  in both cases, leaving us with a similar expression as with Setup D.1. The induction hypothesis for G-vars in this case takes one of two forms:

- • If  $g = Wh$  then Eq. (107) holds.
- • If  $g = W^\top h$  then Eq. (107) holds with  $\text{mod } \hat{Z}^{W^\top} \bullet$  replacing  $\text{mod } \hat{Z}^W \bullet$ .

Some additional complications need to be resolved. Specifically, with setup Setup D.1 we have used in two places the fact that no transpose is used in the forward pass to prove the induction hypothesis (see Eqs. (112) and (120)). To prove the induction, and assuming  $g = Wh$ , we now have instead of Eq. (112) (using Eq. (111)):

<span id="page-26-1"></span>
$$\mathbb{E} \frac{\partial Z^{\delta \tilde{h}_{t+1}}}{\partial \hat{Z}^{W^\top y}} = \sum_{i=1}^k \mathbb{E} \left[ \frac{\partial Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i}} \frac{\partial Z^{\delta \tilde{h}_{t+1}^i}}{\partial \hat{Z}^{W^\top y}} \right] + \sum_{i=1}^k \mathbb{E} \left[ \frac{\partial^2 Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i} \partial \hat{Z}^{W^\top y}} Z^{\delta \tilde{h}_{t+1}^i} \right]. \quad (129)$$

<!-- page 28 -->

where  $\{h^i\}$  are G-vars. To evaluate the additional term on the RHS of Eq. (129), we use the induction hypothesis to express  $Z^{\delta \tilde{h}^i_{t+1}}$ :

<span id="page-27-0"></span>
$$\mathbb{E} \left[ \frac{\partial^2 Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i} \partial \hat{Z}^{W^\top y}} Z^{\delta \tilde{h}^i_{t+1}} \right] = -\chi_t \sum_{p: p^{-1} = h^i} \sum_{q \cong p} \langle p, q \rangle \mathbb{E} \left[ \frac{\partial^2 Z^{\tilde{h}}}{\partial Z^{\tilde{h}^i} \partial \hat{Z}^{W^\top y}} Z^{dq^{-1}} \right]. \quad (130)$$

Using GIA (Yang, 2020a), it is straight forward to show that the expectation on the RHS of Eq. (130) vanishes, leaving us with the first term on the RHS of Eq. (129), as with Setup D.1. Note that the same logic may be applied in Eq. (120), concluding the proof.

## D.4.3. MULTIPLE OUTPUTS AND ARBITRARY BATCHSIZE

We have used a scalar output and a batchsize of 1 throughout this paper. However, extending to multiple (finite) outputs and an arbitrary batchsize requires no additional arguments besides some additional notations. For example, the definition of path should now be altered to express dependency on multiple samples (if batchnorm is used for example). The proof however follows roughly the same logic in Setup D.1.

## D.4.4. X-VAR EMBEDDING

We assumed in our proof that  $x$ , which represents the final embedding of  $f$  is a G-var. However, extending the proof to the case where  $x$  is an X-var is straightforward. Let  $f(\xi) = V^\top x(\xi)$  where  $x = \psi(h^1, \dots, h^k)$  and  $h^1, \dots, h^k$  are G-vars. Using the induction hypothesis, along with **Eq. (93)** yields:

<span id="page-27-1"></span>

$$\begin{aligned} \lim_{n \rightarrow \infty} \tilde{f}_{t+1} - \tilde{f}_t &= -\chi_t \mathbb{E}\left[Z^v Z^{\delta \tilde{x}_{t+1}}\right] = -\chi_t \sum_{i=1}^k \mathbb{E}\left[Z^v \frac{\partial Z^{\tilde{x}}}{\partial Z^{\tilde{h}^i}} Z^{\delta \tilde{h}_{t+1}}\right] && (131) \\ &= -\chi_t \sum_{i=1}^k \mathbb{E}\left[Z^v \frac{\partial Z^{\tilde{x}}}{\partial Z^{\tilde{h}^i}} \sum_{p: p^{-1} = h^i} \sum_{q \cong p} Z^{dh^i(\xi_t)} \langle p, q \rangle\right] && (132) \\ &= -\chi_t \sum_{i=1}^k \sum_{p: p^{-1} = h^i} \sum_{q \cong p} \langle p, q \rangle \mathbb{E}\left[\frac{\partial Z^{\tilde{x}}}{\partial Z^{\tilde{h}^i}} \frac{\partial Z^{x(\xi_t)}}{\partial Z^{h^i(\xi_t)}}\right] && (133) \\ &= -\chi_t \mathring{\mathcal{K}}(\xi_t, \tilde{\xi}) && (134) \end{aligned}$$

It is straightforward to show that the expression for  $\mathring{\mathcal{K}}(\xi_t, \tilde{\xi})$  in Eq. (133) represents the NTK if this case.

## D.4.5. NETWORK SPECIFIED BY NETSOR$^{\top+}$

If the network is more generally represented by a  $\text{NETSOR}^{\top^+}$  program instead of just a  $\text{NETSOR}^{\top}$  program, then our proof can be very simply modified to accommodate as follows: The new operation allowed in such a network is the production of a scalar through **MOMENT**, say  $a = \frac{1}{n} \sum_{\alpha=1}^n \psi(x_{\alpha}^1, \dots, x_{\alpha}^k; \theta^1, \dots, \theta^l)$ . By a similar inductive argument as before, we will see that 1)  $x_t^i = x_0^i + o(1)$  for all  $i \in [k]$  and  $\theta_t^j = \theta_0^j + o(1)$  for all  $j \in [l]$ , so that  $a_t = a_0 + o(1)$ ; 2) in the backward pass, any backpropagation through  $a$  will zero out: For example, if  $a$  is only used later in a **NONLIN**  $z = \psi(y; a)$ , then  $\frac{1}{\sqrt{n}} \nabla_a f = \langle dz, \partial_a \psi(y; a) \rangle / n$  will converge to 0 because of GIA (as  $dz$  is linear in the final layer), and the error signal at  $x^i$  times  $\sqrt{n}$  is the constant vector with entries  $\frac{1}{\sqrt{n}} \nabla_a f$ , which is  $o(1)$ .

Therefore, we can treat any scalar produced through MOMENT as a constant fixed at initialization, and the notion of path from before carries over here without change (by assuming all nonlinearities with scalar parameters to be parameterless nonlinearities where the parameters are fixed). Then the same reasoning follows.

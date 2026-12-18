<!-- Converted from TENSOR_PROGRAMS_IV_FEATURE_LEARNING_IN_INFINITE-WIDTH_NEURAL_NETWORKS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Feature Learning in Infinite-Width Neural Networks

Greg Yang Microsoft Research AI gregyang@microsoft.com

Edward J. Hu∗ Microsoft Azure AI edwardhu@microsoft.com

arXiv:2011.14522v3 [cs.LG] 15 Jul 2022

## Abstract

As its width tends to infinity, a deep neural network’s behavior under gradient descent can become simplified and predictable (e.g. given by the Neural Tangent Kernel (NTK)), if it is parametrized appropriately (e.g. the NTK parametrization). However, we show that the standard and NTK parametrizations of a neural network do not admit infinite-width limits that can learn features, which is crucial for pretraining and transfer learning such as with BERT. We propose simple modifications to the standard parametrization to allow for feature learning in the limit. Using the Tensor Programs technique, we derive explicit formulas for such limits. On Word2Vec and few-shot learning on Omniglot via MAML, two canonical tasks that rely crucially on feature learning, we compute these limits exactly. We find that they outperform both NTK baselines and finite-width networks, with the latter approaching the infinite-width feature learning performance as width increases. More generally, we classify a natural space of neural network parametrizations that generalizes standard, NTK, and Mean Field parametrizations. We show 1) any parametrization in this space either admits feature learning or has an infinite-width training dynamics given by kernel gradient descent, but not both; 2) any such infinite-width limit can be computed using the Tensor Programs technique. Code for our experiments can be found at github.com/edwardjhu/TP4.

Wi dt ature Learning)

<span id="page-0-0"></span>Figure 1: PCA of Word2Vec embeddings of top US cities and states, for NTK, width-64, and width- $\infty$  feature learning networks (Definition 5.1). NTK embeddings are essentially random, while cities and states get naturally separated in embedding space as width increases in the feature learning regime.

## 1 Introduction

The study of infinite-width limits of neural networks, in particular the Neural Tangent Kernel (NTK), has recently solved many longstanding open problems on the optimization and generalization of overparametrized neural networks [26]. However, in the NTK limit, (last layer) features learned during pretraining are essentially the same as those from random initialization (Corollary 3.9 and Theorem H.13); this is verified empirically in Word2Vec in Fig. 1. As feature learning (e.g. Imagenet and BERT) lies at the core of deep learning’s far-ranging impact so far [7, 13, 23], this insight amounts to a fatal weakness of the NTK theory as a model of neural networks in practice. We seek to capture feature learning in overparametrized networks by considering other parametrizations and their infinite-width limits. By slightly modifying the standard parametrization (SP), in fact, we can enable feature learning that is maximal in a sense to be explained shortly. We describe how to compute this limit exactly (and rigorously) via the Tensor Programs technique developed in [49–52].

∗Work done partly during the Microsoft AI Residency Program

<!-- page 2 -->

| Feature Learning Infinite-Width Networks on Real Tasks                                                                                                                                                                                                                                                                                                                                                        |             |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| We explicitly calculate this limit for the tasks of Word2Vec [32, 33] and few-shot learning on Omniglot via MAML [16],2 two standard tasks relying crucially on feature learning. In word analogy acc 20 6.0                                                                                                                                                                                                  | log2(width) |
| Word2Vec, an important early instance of large-scale language pretraining, we must learn, in an unsupervised manner, word 8.0                                                                                                                                                                                                                                                                                 |             |
| embeddings so that similar words have close embeddings. Then 1                                                                                                                                                                                                                                                                                                                                                | 10.0        |
| we test the learned embeddings on the word analogy task, which asks questions of the kind “what to a queen is as a man to a 10 15 woman?” In few-shot learning, the model is asked to make epoch predictions given only a handful (e.g. 5) of labeled examples.                                                                                                                                               | TK/G        |
|                                                                                                                                                                                                                                                                                                                                                                                                               |             |
| Metalearning/MAML makes this possible by having the model learn good representations of typical examples that can adapt quickly, via a small number of SGD steps, to new few-shot learning tasks. On both tasks, we find our feature learning infinite-width networks outperform both NTK baselines and finite-width networks, with the latter approaching the infinite-width performance as width increases. |             |
| Figure right shows this for one of our Word2Vec results. See Section 9 for our other experiments.                                                                                                                                                                                                                                                                                                             |             |
| abc-Parametrizations This paper studies a natural class of parametrizations, which we call the abc-Parametrization and describe here. Consider an L-hidden-layer perceptron: For weight matrices                                                                                                                                                                                                              |             |
| \$W ^ { 1 } \in \mathbb { R } ^ { n \times d }\$ and \$W ^ { 2 } , \ldots , W ^ { L } \in \mathbb { R } ^ { n \times n } ,\$ and nonlinearity \$\phi : \mathbb { R } \to \mathbb { R } ,\$ such a neural network on                                                                                                                                                                                           |             |
| input \$\xi \in \mathbb { R } ^ d\$ is given by \$h ^ 1 ( \xi ) = W ^ 1 \xi \in \mathbb { R } ^ n\$ , and                                                                                                                                                                                                                                                                                                     |             |

 $x^l(\xi) = \phi(h^l(\xi)) \in \mathbb{R}^n, \quad h^{l+1}(\xi) = W^{l+1}x^l(\xi) \in \mathbb{R}^n, \quad \text{for } l = 1, \dots, L-1, \quad (1)$  and the network output (also called the *logit(s)*) is  $f(\xi) = W^{L+1}x^L(\xi)$  for  $W^{L+1} \in \mathbb{R}^{1 \times n}$ . An *abc-parametrization* is specified by a set of numbers  $\{a_l, b_l\}_l \cup \{c\}$  such that

<span id="page-1-4"></span>

- (a) We parametrize each weight as  $W^l = n^{-a_l} w^l$  for actual trainable parameter  $w^l$
- (b) We initialize each  $w_{\alpha\beta}^l \sim \mathcal{N}(0, n^{-2b_l})$ , and

(c) The SGD learning rate is  $\eta n^{-c}$  for some width-independent  $\eta$ .<sup>3 4</sup>

**Examples:** The NTK parametrization (NTP) [26] has  $a_1 = 0$  and  $a_l = 1/2$  for  $l \geq 2$ ;  $b_l = 0$  for all  $l$ ;  $c = 0$ . When depth  $L = 1$ , the Mean Field parametrization (MFP) [11, 30, 43, 45] has  $a_1 = 0$ ,  $a_2 = 1$ ;  $b_l = 0$  for all  $l$ ;  $c = -1$ . The standard parametrization (SP) available as the default setting in PyTorch [39]<sup>5</sup> has  $a_l = 0$  for all  $l$ ;  $b_1 = 0$  and  $b_l = 1/2$  for  $l \geq 2$ ;  $c = 0$ . However, we shall see that  $c$  is too small (learning rate too large) in SP. We can define abc-parametrization and generalize our results to arbitrary neural architectures (Appendix C), but we shall focus on MLPs in the main text.

**Dynamical Dichotomy** For any abc-parametrization, if  $c$  is too small (i.e. learning rate too large), SGD can lead to blowup of preactivation and/or logits; we say this parametrization is *unstable*. In practice this translates to numerical issues. If  $c$  is too large (i.e. learning rate too small), then the function computed by the network does not change in finite time; we say this parametrization is *trivial*. We prove what we call the *Dynamical Dichotomy theorem* (Corollary 3.9):

Any nontrivial stable abc-parametrization yields a (discrete-time) infinite-width limit. This limit either 1) allows the embedding x L(ξ) to evolve nontrivially (Definition 3.5) or 2) is described by kernel gradient descent in function space (Definition 3.7), but not both.

We call the former kind a feature learning limit and the latter a kernel limit. For 1-hidden-layer MLPs, the former is exemplified by MFP, and the latter, NTP. This dichotomy implies that certain functional dynamics, such as higher order generalizations of the NTK dynamics, are not valid infinite-width limits (see Remark 3.12). In addition, the neural network function f (defined in Eq. (1)) in any feature learning limit must be identically 0 at initialization (see Corollary 3.10).6

<span id="page-1-0"></span>

2 Short for Model Agnostic Meta-Learning

<span id="page-1-1"></span>

<sup>3</sup>Observe that by changing  $a_l, b_l$  while holding  $a_l + b_l$  fixed, we effectively give layer  $l$  its own learning rate.

<span id="page-1-2"></span>

<sup>4</sup>One can further include a set of constants in front of  $n^{-a_l}$  and  $n^{-b_l}$ , for example powers of input dimension

d, but we shall keep it simple here as we are only concerned with scaling behavior with n.

<span id="page-1-3"></span>

<sup>5</sup>This is also known as the “fanin” or “Lecun” initialization; “Kaiming” initialization is the same up to multiplicative constants. The default in Tensorflow [1] uses Glorot initialization, where the variance of an entry scales like  $1/(fanin + fanout)$ . This causes the first layer preactivation to converge to 0 as  $n \rightarrow \infty$ , and thus yields pathological behavior in the limit.

<span id="page-1-5"></span>

<sup>6</sup>We stress this is in the  $n \rightarrow \infty$  limit, so does not contradict the feature learning seen in finite-width SP NN.

<!-- page 3 -->

| Standard Param. Does Not Learn Features                                                                                                                                                                                                                                                                                                                                                                                                                      | We |                                            | Verifying Max Learning Rate for P and SP |              |              |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----|--------------------------------------------|------------------------------------------|--------------|--------------|
| show that the SP (resp. NTP) can only allow                                                                                                                                                                                                                                                                                                                                                                                                                  |    | 0.5                                        |                                          |              | 0.5          |
| O(1/width) (resp. O(1)) learning rate (i.e. c = 1, resp. c = 0), so as to avoid blowup, and yield kernel limits (Section 4). Instead, we propose a parametriza-                                                                                                                                                                                                                                                                                              |    | 0.4 Maximal Update Param valid acc 0.3 0.2 | width 512 1024 2048 4096 8192            |              | .4 0.3 hifts |
| tion that has Θ(1) max learning rate and admits fea- ture learning maximally: it allows every parameter to be updated maximally (in terms of scaling with width) without leading to blowup (Section 5). We thus call it the Maximal Update Parametrization (ab-                                                                                                                                                                                              |    |                                            |                                          |              | 0.2          |
| breviated MUP or µP). It is given by a1 = −1/2, aL+1 = 1/2, and al = 0 for all 2 ≤ l ≤ L; bl = 1/2 for all l; c = 0. In a 1-hidden-layer MLP, this spe- cializes to MFP, up to symmetry (see Eq. (5)). The “feature learning limits” mentioned above in our main experiments are µP limits. Figure to the right: We                                                                                                                                          |    | Standard Param valid acc 0.3 0.2 0.1 10    | ma r shifts                              |              |              |
| empirically verify our max learning rate predictions                                                                                                                                                                                                                                                                                                                                                                                                         |    |                                            |                                          | log2(lr) (lr |              |
| on relu MLP with 2 hidden layers, trained with square loss on CIFAR10. We plot learning rate vs accuracy in each subplot. Each curve represents MLP with a specific width. The right edge of each curve indicates the max learning rate. The diagonal subplots scale the x-axes (log learning rate) in the correct width-scaling for the corresponding parametrizations. We see, indeed, max learning rate for SP scales like 1/width but is constant in µP. |    |                                            |                                          |              |              |

| SGD Training Progress Key Theoretical Idea: Tensor Programs In                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |                  |             |     |                        |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|-------------|-----|------------------------|
| Section 7 and Appendix H.4, we describe the Tensor Programs technique for deriving (rigor- ously) the infinite-width training dynamics of this approach is:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |                  | NN          |     |                        |
| any abc-parametrization. The main insight of 1st backward pass 2nd forward pass 2nd backward pass                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 1st forward pass |             |     |                        |
| When width is large, every activation vec- tor has roughly iid coordinates, at any time during training. Using Tensor Programs, we can recursively calculate such coordi- nate distributions, and consequently un-                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                  |             |     |                        |
| derstand how the neural network function evolves.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | NNGP             |             | NTK | Feature Learning Limit |
|                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |                  | Prior works |     | This work              |
| The Tensor Programs technique was developed in a series of papers [49–52] that proved the architectural universality of the Neural Network-Gaussian Process (NNGP) Correspondence and the Neural Tangent Kernel (NTK) limits and showed how to compute the corresponding infinite-width kernels. In the Figure above, the NNGP kernel can be thought of as the “limit” of the first forward pass of a randomly initialized model; the NTK can be similarly thought of as the “limit” of its first backward pass. The mechanics of calculating such limits is 1) to write down the relevant neural network computation (e.g. the first forward pass in the NNGP case) as a principled composition of matrix multiplication and coordinatewise nonlinearities, called a Tensor Program, and 2) to recursively calculate the distribution of coordinates of each vector via what’s called the Master Theorem. In this paper, we follow the exact same recipe, where in 1) we just write down the entire SGD training instead of only the first step. More generally, |                  |             |     |                        |

To derive the infinite-width limit of any neural computation (e.g. SGD training), 1) express it as a Tensor Program, and 2) mechanically apply the Master Theorem.

For example, we easily recover the (discrete-time) 1-hidden-layer mean field limit (Theorem 6.1). It readily applies to practically any neural architecture (e.g. ResNet and Transformers)7 as well as many common variants of SGD; however, in this paper, for pedagogical clarity, we only focus on multilayer perceptrons. The generality of our approach allows us to easily adapt to settings outside the traditional (CIFAR10-style) supervised classification, such as the Word2Vec and few-shot learning tasks in this paper, or reinforcement learning and image generation outside of our scope.

<span id="page-2-0"></span>

7 e.g. by extending the example programs of [49, 51], which express only the first forward and backward passes, into the entire training computation.

<!-- page 4 -->

## Our Contributions

1. Formulate a natural space of NN parametrizations (abc-parametrizations).  
2. Prove Dynamical Dichotomy: Any nontrivial stable abc-parametrization yields either feature learning or kernel limits, but not both.  
3. Show both NTK and standard parametrizations yield kernel limits and propose the Maximal Update Parametrization (µP) , which admits maximal feature learning in a suitable sense.  
4. Use Tensor Programs to derive the infinite-width limit of µP and, more generally, the limit of any abc-parametrization. We verify our theory using extensive experiments.  
5. Show the µP limit outperforms both NNGP/NTK baselines and finite networks on 1) Word2Vec and 2) Omniglot few-shot learning, trained via first-order MAML.

Tensor Programs Series While this work is self-contained, it is positioned as the 4th paper in the series, following Yang [49, 51, 52]. We do not extend the Tensor Programs machinery further here, but instead extract the first major payoff of the foundation laid in the earlier works. In fact, this paper is the original motivation for this series; for a short history, see Appendix A.

## 2

## Related Works

**Comparison with Mean Field Limits** For 1-hidden-layer MLP, the mean field limit [11, 30, 43, 45] is equivalent to the  $\mu$ P limit modulo the symmetry of Eq. (5) (see Section 3.1). Several works also proposed different versions of mean field frameworks for deeper MLPs [5, 15, 34, 35, 46]. However they did not consider the typical Gaussian  $\mathcal{N}(0, 1/n)$  random initialization (or the appropriately rescaled version in their respective parametrizations)<sup>8</sup>, which has a Central-Limit effect as opposed to a Law-of-Large-Numbers effect. For example, [5, 35] can cover the case of  $\mathcal{N}(0, 1/n^2)$ , instead of  $\mathcal{N}(0, 1/n)$ , initialization, which in fact causes the function to be stuck at initialization. See Appendix E for more explanations. Of these works, the mean field limit of [15] has the form most similar to what we derive here. There, as we do here, the coordinate distribution of each (pre)activation vector is tracked recursively. The main difference is, while [15] has an atypical initialization involving  $\ell_2$  regression, we consider the usual Gaussian  $\mathcal{N}(0, 1/n)$  scheme. Such a (size  $n \times n$ ) Gaussian matrix in the middle of the network has a distinctly different effect, more similar to that of a Gaussian matrix in the usual NNGP/NTK calculation,<sup>9</sup> than the “mean field” matrices considered in [15] and previous works [5, 34, 35, 46], which has an “integral kernel” effect that is the straightforward generalization of matrices to function spaces. Nevertheless, discrete time versions of the 1-hidden-layer mean field limit and of many of the multilayer limits (such as [15, 35]) can be derived directly by writing the corresponding initialization and training inside a Tensor Program and applying the Master Theorem (Theorem 7.4).

Discrete- vs Continuous-Time Gradient Descent At a high level, there are two natural limits of neural networks training dynamics: large-width and continuous-time. Most prior works on infinite-width limits of neural networks also took the continuous-time limit simultaneously, e.g. [11, 26, 30, 43, 45]. In contrast, here we only take the large width limit, so that gradient descent stays discrete-time. Then the results of these prior works can be recovered by taking another continuoustime limit. From a practical perspective, the continuous-time limit is often unnatural, e.g. 1) because the step size is usually as large as possible to speed up training, 2) because of the task (such as reinforcement learning), or 3) because of the importance of hyperparameters like batch size that are hidden away in such limits. On the theory side, taking the continuous-time limit can create issues with 1) well-posedness and 2) existence and uniqueness of the resulting ODE/PDE. While they can sometimes be proved to hold, they are artifacts of the continuous-time limit, as the corresponding questions for the discrete time evolution are trivial, and thus not relevant to the behavior of real networks.

<span id="page-3-0"></span>

8 In fact, empirically we observe such Gaussian random initialization to be crucial to performance compared to the mean-field-style initialization in this literature.

<span id="page-3-1"></span>

<sup>9</sup>Actually, it is more similar to the Gaussian matrix in asymmetric message passing [6] in that care must be taken to keep track of correlation between  $W$  and  $W^T$ .

<!-- page 5 -->

**Technical Assumptions** Earlier works on neural tangent or mean field limits (e.g. [11, 15, 26, 30, 35, 43, 45]) assume various forms of regularity conditions, such as 1) 0th, 1st, and/or 2nd order smoothness on the nonlinearity or other related functions, and 2) the support boundedness, subgaussianity, and/or PDF smoothness of initialization distributions. These are often either unnatural or difficult to check. In our work, the only assumption needed to rigorously obtain the infinite-width limit is that the nonlinearity  $\phi$  has a polynomially bounded weak 2nd derivative and that the loss function has a continuous derivative w.r.t. the prediction (Assumption H.22). In particular, when we specialize to the 1-hidden-layer case and derive the discrete time version of the mean field limit, we cover the standard Gaussian initialization; in fact, we can allow any heavy-tailed initialization that can be written as the image of a Gaussian under a pseudo-Lipschitz function, which include nonsmooth PDFs and singular distributions.<sup>10</sup> This generosity of technical assumptions is due to that of the Tensor Programs Master Theorems proven in [49, 51, 52].

Training Time Many prior works (e.g. [4, 25, 30]) derived explicit time dependence of the convergence to infinite-width limit, so that a larger width can allow the network to stay close to the limit for longer. In this paper, our results only concern training time independent of width, since our primary objective is to investigate the limit itself and its feature learning capabilities. Moreover, recent evidence suggests that, given a fixed computational budget, it’s always better to train a larger model for a shorter amount of time [29], which validates the practical relevance of our limit mode. Nevertheless, it is possible to prove a quantitative version of the Tensor Programs Master Theorem, by which one can straightforwardly allow training time to increase with width.

**Classification of Parametrizations** [10] pointed out that the weights move very little in the NTK limit, so that linearization approximately holds around the initial parameters, in contrast to the mean field limit (for 1-hidden-layer networks) where the weights move substantially. For this reason, they called the former “lazy training” and the latter “active training,” which are classified nonrigorously by a multiplicative scaling factor of the logit (similar to  $n^{-aL+1}$  in this paper). While these terms are not formally defined, they intuitively correspond to the kernel and feature learning regimes in our paper. From a different perspective, [31] observed that the NTK and mean field limit can be thought of as short and long time-scale regimes of the mean field evolution equations. Neither of the above works attempted to formally classify natural parametrizations of neural networks. In contrast, [48] studied a toy class of neural networks in the context of implicit regularization due to the scale  $\alpha$  of initialization (which is closely related to logit multiplier of [10] noted above). They identified the  $\alpha \rightarrow \infty$  limit (of the scale  $\alpha$ , not of width) with the “kernel regime” and the  $\alpha \rightarrow 0$  limit with what they call the “rich regime”. They showed that the former is implicitly minimizing an  $\ell_2$  risk while the latter, an  $\ell_1$  risk. They claim width allows the toy model to enter the kernel regime more naturally, but as we see in this work, both kernel and feature learning regimes are admissible in the large width limit of a standard MLP. Closer to our approach, [19] studied what amounts to a 2-dimensional subspace of the space of stable abc-parametrizations for  $L = 1$ . They proposed a notion of stability which is similar to the combination of stability and nontriviality in this paper. They characterized when the Neural Tangent Kernel, suitably generalized to any parametrization and playing a role similar to the feature kernel in this paper, evolves over time. However, to simplify the proofs, they assumed that the gradients for the different weight matrices are estimated using different inputs, a very unnatural condition. In contrast, here our results are for the usual SGD algorithm applied to MLPs of arbitrary depth. In all of the above works and most of existing literature, not much attention is paid to the feature learning capabilities of neural networks in the right parametrization, as opposed to our focus here. A notable exception is [12], which showed that the mean field limit, but not the NTK limit, can learn low dimension linear structure of the input distribution resulting in ambient-dimension-independent generalization bounds.

<span id="page-4-0"></span>**Other Related Works** [27] proposed a toy model to study how large learning rate can induce a neural network to move out of the kernel regime in  $\Omega(\log(width))$  time. Since our dichotomy result only concerns training for  $O(1)$  time (which, as we argue above, is more practically relevant), there is no contradiction. [47] also noted that standard parametrization leads to unstable training dynamics. They then injected constants in the NTK parametrization, such as  $\alpha/\sqrt{n}$  instead of  $1/\sqrt{n}$  and tuned  $\alpha$  in the resulting kernel. [2, 3] also observed the lack of feature learning in NNGP and NTK limits but, in contrast to taking the exact limit of SGD training as we do here, they proposed a deep kernel process as a way of loosely mimicking feature learning in finite-width networks. [17]

<sup>10</sup>We won't expand further here, but it can be derived straightforwardly from the Master Theorem (Theorem 7.4).

<!-- page 6 -->

empirically observed that wider networks achieve better downstream performance with linear transfer learning, even though on the original pretraining task there can be little difference. We fix the input dimension d in this work, but one can also consider varying d with width n, e.g. [36, 38]. [28] proved a complexity separation between NTK and finite-width networks by showing the latter approximates a sort of infinite-width feature learning network. In the literature surrounding NTK, often there are subtle differences in parametrization leading to subtle differences in conclusion (e.g. [4, 14, 57]). Our abc framework encapsulates all such parametrizations, and can easily tell when two ostensibly different parametrizations (e.g. [14, 57]) are actually equivalent or when they are really different (e.g. [4, 14]) via Eq. (5).

<span id="page-5-4"></span>

## 3 Feature Learning vs Kernel Behavior

In this section, we give a characterization of training procedures that induce feature learning vs kernel behavior; we will elaborate on what we mean by these two kinds of behavior below. We first motivate this discussion by reviewing the well-known tangent kernel and mean field limits of a shallow neural network.

<span id="page-5-0"></span>

## 3.1 Motivating Examples: Neural Tangent Kernel and Mean Field Limits

For simplicity, define a shallow network  $f(\xi)$  with input/output dimension 1 by

<span id="page-5-2"></span>
$$f(\xi) = Vx(\xi) \in \mathbb{R}, \quad x(\xi) = \phi(h(\xi)) \in \mathbb{R}^n, \quad h(\xi) = U\xi \in \mathbb{R}^n. \quad (2)$$

As a specialization of Eq. (1), we parametrize weights  $V = n^{-a_v} v \in \mathbb{R}^{1 \times n}$  and  $U = n^{-a_u} u \in \mathbb{R}^{n \times 1}$  where the width  $n$  should be thought of as tending to  $\infty$ , and  $v, u$  should be thought of as the actual trainable parameters. We will sample  $v_\alpha \sim \mathcal{N}(0, n^{-2b_v}), u_\alpha \sim \mathcal{N}(0, n^{-2b_u})$  for  $\alpha \in [n]$ . The learning rate is  $\eta n^{-c}$  for some  $\eta$  independent of  $n$ .

For example, in the *Neural Tangent Parametrization* (abbreviated *NTP*) [26],  $a_u = b_v = b_u = 0$ ,  $a_v = 1/2$ ,  $c = 0$ . The *Mean Field Parametrization* (abbreviated *MFP*) corresponds to  $a_v = 1$ ,  $a_u = b_u = b_v = 0$ ,  $c = -1$ ; however, as will be explained shortly, we will use the equivalent formulation  $a_u = -1/2$ ,  $a_v = b_u = b_v = 1/2$ ,  $c = 0$  in this section so  $c = 0$  for both NTP and MFP. We remark that the case limit, i.e. training only the last layer of a infinite-wide, randomly initialized network, is a special case of the NTK limit where the first layer is not trained. Everything we discuss below about the NTK limit specializes to the GP limit appropriately.

Given an input  $\xi$ , the gradient of  $f$  can be calculated as

$$dx(\xi) = V, \quad dh(\xi) = dx(\xi) \circ \phi'(\hbar(\xi)), \quad dv(\xi) = n^{-a_v} x(\xi), \quad du(\xi) = n^{-a_u} d\hbar(\xi) \xi$$
where  $d \bullet (\xi)$  is shorthand for  $\nabla \bullet f(\xi)$  (however, note that later in [Section 6](#),  $d \bullet (\xi)$  will stand for  $n \nabla \bullet f(\xi)$ ). For loss function  $\mathcal{L}: \mathbb{R} \times \mathbb{R} \rightarrow \mathbb{R}$ , the loss gradient on a pair  $(\xi, y)$  is then given by  $\mathcal{L}'(f(\xi), y)[dv(\xi), du(\xi)]$  (where  $\mathcal{L}'$  denotes derivative in first argument).

Note that one can keep the function  $f$  invariant while changing the magnitude of the gradient  $dv$  by changing  $a_v, b_v$ , holding  $a_v + b_v$  constant; likewise for  $du$ . Thus, the trajectory of  $f$  stays fixed if, for any  $\theta \in \mathbb{R}$ , we set  $a_u \leftarrow a_u + \theta, a_v \leftarrow a_v + \theta, b_u \leftarrow b_u - \theta, b_v \leftarrow b_v - \theta, c \leftarrow c - 2\theta$  (also see Eq. (5)). With  $\theta = -1/2$ , this explains why the two formulations of MFP above are equivalent. Then, for both NTP and MFP, we will consider the dynamics of  $f$  trained under stochastic gradient descent with learning rate  $\eta = 1$  and batch size 1, where the network is fed the pair  $(\xi_t, y_t)$  at time  $t$ , starting with  $t = 0$ . This simplicity is intended to intuitively illustrate our points below, but we shall state formal results regarding more common settings in [Section 3.2](#).

<span id="page-5-3"></span>**Notation and Setup** Below, when we say a (random) vector  $v \in \mathbb{R}^n$  has *coordinate size*  $O(n^a)$  (written  $v = O(n^a)$ ),<<sup>11</sup> we mean  $\sqrt{\|v\|^2/n} = O(n^a)$  with high probability for large  $n$ . Intuitively, this means that each coordinate has a typical fluctuation of  $O(n^a)$ . Likewise if  $O(n^a)$  is replaced with  $\Theta(n^a)$  or  $\Omega(n^a)$ . See [Definition H.2](#) for a formal definition.

<span id="page-5-1"></span>Let  $f_t, h_t, x_t, U_t, V_t, dx_t, dh_t, dv_t, du_t$  denote the corresponding objects at time  $t$ , with  $t = 0$  corresponding to random initialization. We also abuse notation and write  $x_t = x_t(\xi_t)$ , i.e. applying the function  $x_t$  specifically to  $t$ th input  $\xi_t$ ; similarly for  $f_t, h_t, dx_t, dh_t, dv_t, du_t$ . These symbols will

---

<sup>11</sup>Contrast this with a common semantics of  $v = O(n^a)$  as  $\|v\| = O(n^a)$ .

<!-- page 7 -->

never appear by themselves to denote the corresponding function, so this should cause no confusion. Then SGD effectively updates U and V by

| \$U _ { t + 1 } = U _ t - \chi _ t n ^ { - a _ u } d u _ t , \quad V _ { t + 1 } = V _ t - \chi _ t n ^ { - a _ v } d v _ t .\$                                |                                                                                 |                                                                                                                                                                                                       |     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| example, after 1 SGD update, we have, for any \$\xi \in \mathbb { R }\$,                                                                                       |                                                                                 | where \$\chi _ t \triangleq \mathcal { L } ' ( f _ t , y _ t )\$. Finally, let \$\Delta \bullet _ t \rightarrow \bullet _ 0\$, for all \$\bullet \in \{ f , h , x , U , V , d x , d h , d u \}\$. For |     |
| \$\Delta h _ 1 ( \xi ) = h _ 1 ( \xi ) - h _ 0 ( \xi ) = - n ^ { - a _ u } \chi _ 0 \xi d u _ 0 = - n ^ { - 2 a _ u } \chi _ 0 \xi _ 0 \xi _ 0 \xi _ 0 R _ 0\$ |                                                                                 |                                                                                                                                                                                                       |     |
|                                                                                                                                                                | \$= - n ^ { - 2 a _ u } \chi _ 0 \xi _ 0 \xi d x _ 0 \odot \phi ' ( h _ 0 )\$   |                                                                                                                                                                                                       | (3) |
| \$\Delta f _ 1 ( \xi ) = V _ 0 \Delta x _ 1 ( \xi ) + \Delta V _ 1 x _ 1 ( \xi ) = V _ 0 \Delta x _ 1 ( \xi ) - n ^ { - a _ v } d v _ 0 ^ \top x _ 1 ( \xi )\$ |                                                                                 |                                                                                                                                                                                                       |     |
|                                                                                                                                                                | \$= V _ 0 \Delta x _ 1 ( \xi ) - n ^ { - 2 a _ v } x _ 0 ^ \top x _ 1 ( \xi )\$ |                                                                                                                                                                                                       | (4) |

## 3.1.1 Key Observations

Let’s list a few characteristics of the NTK and MF limits in the context of the shallow network in Eq. (2), and then discuss them in the general setting of deep MLP. We will keep our discussion intuitive to carry across the key ideas.

**Feature Evolution** For a generic  $\xi \in \mathbb{R}$ , its embedding vector  $x_0(\xi)$  has coordinates of  $\Theta(1)$  size in both NTP and MFP. However, for any  $t \geq 1$  independent of  $n$ ,  $\Delta x_t(\xi)$  generically has coordinate size  $\Theta(1/\sqrt{n})$  in NTP but  $\Theta(1)$  in MFP.

*Example for  $t = 1$ :* By Eq. (3), we have

$$\Delta h_1(\xi) = n^{-2a_u} \chi_0 \xi_0 \xi dx_0 \odot \phi'(h_0).$$
Plug in  $a_u = 0$  for NTP. Observe that  $\xi_0, \xi, \chi_0 = \Theta(1)$ ,<sup>12</sup> so

$$\Delta h_1(\xi) = \Theta(1) \cdot dx_0 \odot \phi'(h_0). \quad \text{(in NTP)}$$
In addition,  $\phi'(h_0) = \Theta(1)$  because  $h_0 = \Theta(1)$ , so

$$\Delta h_1(\xi) = \Theta(1) \cdot dx_0 \odot \Theta(1). \quad \text{(in NTP)}$$
Finally,  $dx_0 = V_0 = \Theta(1/\sqrt{n})$  in NTP. Altogether, this implies

$$\Delta h_1(\xi) = \Theta(1/\sqrt{n})$$

$$\implies \Delta x_1(\xi) \approx \phi'(h_0(\xi)) \odot \Delta h_1(\xi) = \Theta(1/\sqrt{n}) \rightarrow 0, \quad \text{as } n \rightarrow \infty. \quad \text{(in NTP)}$$
On the other hand, in MFP, the only thing different is  $a_u = -1/2$  and  $dx_0 = \Theta(1/n)$ , which implies

$$\Delta h_1(\xi) = \Theta(n) \cdot \Theta(1/n) \odot \Theta(1) = \Theta(1) \implies \Delta x_1(\xi) = \Theta(1). \quad \text{(in MFP)}$$
**Feature Kernel Evolution** Therefore the *feature kernel*  $F_t(\xi, \zeta) \stackrel{\text{def}}{=} x_t(\xi)^\top x_t(\zeta)/n$  does not change in the NTK limit but it does in the MF limit, i.e. for any fixed  $t \geq 1$ ,<sup>13</sup>

<span id="page-6-0"></span> $\lim_{n \rightarrow \infty} F_t(\xi, \zeta) = \lim_{n \rightarrow \infty} F_0(\xi, \zeta),$  in NTP, but  
 $\lim_{n \rightarrow \infty} F_t(\xi, \zeta) \neq \lim_{n \rightarrow \infty} F_0(\xi, \zeta),$  in MFP, in general.

Indeed, regardless of parametrization, we have

$$F_t(\xi, \zeta) = \frac{1}{n} [x_0(\xi)^\top x_0(\zeta) + \Delta x_t(\xi)^\top x_0(\zeta) + x_0(\xi)^\top \Delta x_t(\zeta) + \Delta x_t(\xi)^\top \Delta x_t(\zeta)].$$
In NTP, because  $\Delta x_t(\xi) = \Theta(1/\sqrt{n})$  as noted above,

$$\frac{1}{n} \Delta x_t(\xi)^\top x_0(\zeta) = \frac{1}{n} \sum_{\alpha=1}^n \Delta x_t(\xi)_\alpha x_0(\zeta)_\alpha = \frac{1}{n} \sum_{\alpha=1}^n O(n^{-1/2}) = O(n^{-1/2}),$$
and likewise the other terms involving  $\Delta x_t$  will vanish as  $n \rightarrow \infty$ . But in MFP,  $\Delta x_t(\xi) = \Theta(1)$  will in general be correlated with  $x_0(\zeta)$  such that  $\frac{1}{n} \Delta x_t(\xi)^\top x_0(\zeta) = \frac{1}{n} \sum_{\alpha=1}^n \Theta(1) = \Theta(1)$ .

It may seem somewhat puzzling how the NTK limit induces change in f without feature or feature kernel evolution. We give some intuition in Appendix B.

<span id="page-6-1"></span>

 $^{12}\chi_0 = \mathcal{L}'(f_0, y_0) = \Theta(1)$  because  $f_0$  has variance  $\Theta(1)$ .

<span id="page-6-2"></span>

13here the limit should be construed as almost sure limits; see Theorem 7.4.

<!-- page 8 -->

Pretraining and Transfer Learning The simple fact above about the feature kernel K implies that the NTK limit is unable to perform linear transfer learning. By linear transfer learning, we mean the popular style of transfer learning where one discards the pretrained linear classifier layer and train a new one on top of the features (e.g. x in our example), which are fixed. Indeed, this is a linear problem and thus only depends on the kernel of the features. If this kernel is the same as the kernel at initialization, then the pretraining phase has had no effect on the outcome of this “transfer” learning. In fact, a more sophisticated reasoning shows pretraining in the NTK limit is no better than random initialization for transfer learning even if finetuning is performed to the whole network, not just the classifier layer. This remains true if we replace the linear classifier layer by a new deep neural network. See Remark H.16 and Theorem H.17. The Word2Vec experiment we do in this paper is a linear transfer task.

In some other settings, such as some settings of metalearning, like the few-shot learning task in this paper, the last layer of the pretrained network is not discarded. This is called adaptation. Then the NTK limit does not automatically trivialize transfer learning. However, as will be seen in our experiments, the NTK limit still vastly underperforms the feature learning limit, which is exemplified by the MF limit here.

**Kernel Gradient Descent in Function Space** In NTP, as  $n \rightarrow \infty$ ,  $\langle \nabla_{U,V} f_0(\xi), \nabla_{U,V} f_0(\zeta) \rangle$  converges to some deterministic value  $K(\xi, \zeta)$  such that  $K$  forms a kernel (the NTK). Then, in this limit, if the learning rate is  $\eta$ , the function  $f$  evolves according to kernel gradient descent  $f_{t+1}(\xi) = f_t(\xi) - \eta K(\xi, \xi_t) \chi_t$ . However, this shouldn't be the case for the MF limit. For example, if  $\phi$  is identity, then intuitively  $f_{t+1}(\xi) = f_t(\xi)$  should be quadratic in  $\eta$ , not linear, because two layers are updated at the same time.

<span id="page-7-0"></span>

## 3.2 abc-Parametrizations and Dynamical Dichotomy

In this section, we broaden our scope to the abc-parametrizations of deeper MLPs, defined by Eq. (1) and their infinite-width limits. In Table 1, we summarize the  $\{a_l, b_l\}_l \cup \{c\}$  values of various abc-parametrizations in the literature.

<span id="page-7-1"></span>Assumption 3.1. Our main results in this section (and this section only) will assume φ is either tanh or a smooth version of relu called σ-gelu (see Definition H.1), for sufficiently small σ > 0 (which means σ-gelu approximates relu arbitrarily well).

Note this assumption is only needed for the classification of abc-parametrizations. For deriving the infinite-width limits, the much weaker Assumption H.22 suffices. We believe our results here will hold for generic nonlinearities, but making this precise is outside our scope. (See Remark H.15 for an overview on how Assumption 3.1 is used).

**Symmetries of abc-Parametrizations** As above, we can scale the parameter gradients  $\nabla_{w^l} f$  arbitrarily while keeping  $f$  fixed, if we vary  $a_l, b_l$  while fixing  $a_l + b_l$ :  $\nabla_{w^l} f$  is scaled by  $n^{-\theta}$  if  $a_l \leftarrow a_l + \theta, b_l \leftarrow b_l - \theta$ . In other words, changing  $a_l, b_l$  this way effectively gives  $w^l$  a per-layer learning rate. If we apply this gradient with learning rate  $\eta n^{-c}$ , then the change in  $W^l$  is scaled by  $\eta n^{-c-2\theta}$ . Consequently, if  $c \leftarrow c - 2\theta$ , then  $W^l$  is not affected by the change in  $a_l, b_l$ . In summary,

$$\forall \theta \in \mathbb{R}: f_t(\xi) \text{ stays fixed for all } t \text{ and } \xi \text{ if we set } a_l \leftarrow a_l + \theta, b_l \leftarrow b_l - \theta, c \leftarrow c - 2\theta. \quad (5)$$
**Stable abc-Parametrizations** We will only consider abc-parametrizations such that, as  $n \rightarrow \infty$ , 1) the preactivations  $\{h^l\}_l$  and activations  $\{x^l\}_l$  have  $\Theta(1)$  coordinates at initialization, and 2) their coordinates and the logit  $f(\xi)$  all stay  $O(1)$  throughout the course of SGD.<sup>14</sup> Otherwise, they tend to  $\infty$  with  $n$ , eventually going out of floating point range. Indeed, this is an acute and real problem common in modern deep learning, where float16 is necessary to train large models. We call any such parametrization *stable* (see Definition H.4 for a formal definition). Thus unstable parametrizations are of no practical interest.

<span id="page-7-3"></span><span id="page-7-2"></span>It turns out stable abc-parametrizations can be characterized by a set of inequalities on  $\{a_l, b_l\}_l \cup \{c\}$  (so that the stable ones form a polyhedron). To present these inequalities succinctly, it's useful to define

14but they may depend on training time and η; in particular, it’s possible that they diverge with time.

<!-- page 9 -->

<span id="page-8-0"></span>**Table 1:** We summarize the abc values of SP (standard), NTP (Neural Tangent), MFP (Mean Field, for 1-hidden-layer nets),  $\mu$ P (Maximal Update, ours). We show the minimal value of  $c$  such that the parametrization is stable (**Definition H.4**). We also list the quantities  $r, 2a_{L+1} + c, a_{L+1} + b_{L+1} + r$  involved in stability, feature learning, and kernel regime properties of the parametrizations. Here we only focus on scaling with  $n$  and ignore dependence on input dimension. Recall the MLP definition.

$$h^1 = W^1 \xi \in \mathbb{R}^n, x^l = \phi(h^l) \in \mathbb{R}^n, h^{l+1} = W^{l+1} x^l \in \mathbb{R}^n, f(\xi) = W^{L+1} x^L$$

| Definition                       | SP (w/ LR n 1 )     | NTP                 | MFP (L = 1)               | µP (ours)           |
|----------------------------------|---------------------|---------------------|---------------------------|---------------------|
| al Wl = n −alw l                 | 0                   |  1/2 0 l l = ≥ 2 1 |  0 1 l l = = 2 1  0 1/2 | 2 ≤ l ≤ L l = L + 1 |
| bl w l αβ ∼ N (0, n−2bl )        | 0 l = 1  1/2 l ≥ 2 | 0                   | 0                         | 1/2                 |
| c LR = ηn−c r Definition 3.2     | 1/2                 | 0 1/2               | −1 0                      | 0 0                 |
| 2aL+1 + c                        | 1                   | 1                   | 1                         | 1                   |
| aL+1 + bL+1 + r                  | 1                   | 1                   | 1                         | 1                   |
| Nontrivial?                      | X                   | X                   | X                         | X                   |
| Stable?                          | X                   | X                   | X                         | X                   |
| Feature Learning? Kernel Regime? | X                   | X                   | X                         | X                   |

Definition 3.2. For any abc-parametrization, we write r for the quantity

r def = min(aL+1 + bL+1, 2aL+1 + c) + c − 1 + l=1 min L [2al + I(l = 1)] .

For example, in NTP,  $r = 1/2$ , while in MFP (when  $L = 1$ ),  $r = 0$ . Intuitively,  $r$  is the exponent such that  $\Delta x_t^L(\xi) = \Theta(n^{-r})$ . Thus, to avoid activation blowup, we want  $r \geq 0$ ; to perform feature learning, we want  $r = 0$ .

<span id="page-8-3"></span>Theorem 3.3 (Stability Characterization, c.f. Theorem H.6). An abc-parametrization is stable iff all of the following are true (with intuitions in parentheses):

1. 1. ((pre)activations  $x_0^l, h_0^l$  at initialization are  $\Theta(1)$  and logits  $f_0$  are  $O(1)$ )
   $$a_1 + b_1 = 0; \quad a_l + b_l = 1/2, \quad \forall l \in [2, L]; \quad a_{L+1} + b_{L+1} \geq 1/2. \quad (6)$$
2. 2. (features don't blowup, i.e.  $\Delta x_t^l = O(1)$  for all  $l$ )

<span id="page-8-2"></span>
$$r \geq 0.$$

(7)

3. (logits don't blow up during training, i.e.  $\Delta W_t^{L+1} x_t^L, W_0^{L+1} \Delta x_t^L = O(1)$ )

$$2a_{L+1} + c \geq 1; \quad a_{L+1} + b_{L+1} + r \geq 1. \quad (8)$$
**Nontrivial abc-Parametrizations** Among stable abc-parametrizations, there are also those where  $f$  does not change throughout training in the infinite-width limit. We say such parametrizations are *trivial*. Our dichotomy result will only apply to nontrivial stable abc-parametrizations.<sup>15</sup>

Nontrivial abc-parametrizations can also be described by a disjunction of equations on  $\{a_l, b_l\}_l \cup \{c\}$  (geometrically, they correspond to the union of two faces on the polyhedron of stable abc-parametrizations).

<span id="page-8-4"></span><span id="page-8-1"></span>**Theorem 3.4.** *A stable abc-parametrization is nontrivial iff  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$* 

---

<sup>15</sup>In particular, it's possible for the function  $f$  to stay fixed with time, but for the features to change.

<!-- page 10 -->

**Feature Learning** Below, for brevity, we say *training routine* to mean the package of learning rate  $\eta n^{-c}$ , training sequence  $\{(\xi_t, y_t)\}_{t \geq 0}$ ,<sup>16</sup> and a loss function  $\mathcal{L}(f(\xi), y)$  that is continuously differentiable in the prediction of the model  $f(\xi)$ . As above, we use  $\bullet_t$  to denote the object  $\bullet$  after  $t$  steps of SGD.

<span id="page-9-1"></span>**Definition 3.5** (c.f. [Definitions H.9](#) and [H.11](#)). We say an abc-parametrization *admits feature learning* (resp. *evolves the feature kernel*) if, as  $n \rightarrow \infty$ ,  $\Delta x_t^L(\xi)$  has  $\Omega(1)$  coordinates (resp.  $\frac{1}{n}(x_t^L(\xi)^\top x_t^L(\zeta) - x_0^L(\xi)^\top x_0^L(\zeta)) = \Omega(1)$ ) for some training routine, time  $t \geq 1$ , and input  $\xi$  (resp.  $\xi, \zeta$ ).<sup>17</sup>

MFP, in the 1-hidden-layer case, is an example of feature learning parametrization.

<span id="page-9-6"></span>Intuitively, feature kernel evolution implies feature learning, but a priori it seems possible that the latter can occur without the former (akin to some kind of rotation of features). If so, then, e.g. in terms of linear transfer learning, the pretraining ultimately had no benefit. But, in fact, Theorem 3.6. A nontrivial stable abc-parametrization admits feature learning iff it evolves the feature kernel iff r = 0.

Kernel Regime While feature learning here is defined by looking at the embedding of an input ξ, we can also look at the dynamics of the function represented by the neural network.

<span id="page-9-9"></span><span id="page-9-2"></span>**Definition 3.7** (c.f. [Definition H.12](#)). We say an abc-parametrization *is in kernel regime* if there exists a positive semidefinite kernel  $K$  such that, for any training routine, time  $t \geq 0$ , and input  $\xi$ , in the  $n \rightarrow \infty$  limit,

$$f_{t+1}(\xi) = f_t(\xi) - \eta K(\xi, \xi_t) \mathcal{L}'(f_t(\xi_t), y_t), \quad \forall t \geq 0. \quad (9)$$
In other words, SGD reduces to kernel gradient descent in the large n limit.

<span id="page-9-7"></span>Theorem 3.8. A nontrivial stable abc-parametrization is in kernel regime iff r > 0.

NTP is a typical example of this, where r = 1/2 and K is given by the NTK.

<span id="page-9-8"></span><span id="page-9-0"></span>![Scientific illustration: Triangular space of abc-parametrizations and corresponding feature learning regimes.]()Space of abc-Parametrizations  
Maximal Update (ours)  
Mean Field when depths  
Unstable or Trivial  
Feature Learning  
Kernel Regime  
Standard LR =  $\Theta(1/width)$   
Standard LR =  $\Theta(1)$   
Neural Tangent  
Dynamical Dichotomy  
Since a stable abc-parametrization has either  $r = 0$  or  $r > 0$  by Eq. (7):  
Corollary 3.9. A nontrivial stable abc-parametrization either admits feature learning or is in kernel regime, but not both.  
Note that kernel regime (Definition 3.7) is not defined as lack of feature learning, so Corollary 3.9 is not a trivial statement. In addition, Assumption 3.1 is necessary. For example, if  $\phi$  is linear, then this dichotomy doesn't hold, as a 1-hidden-layer linear network where only the first layer is trained would both admit feature learning and is in kernel regime.  
An interesting consequence of Dynamical Dichotomy is  
Corollary 3.10. Any nontrivial stable feature learning abc-parametrization must have  $\lim_{n \rightarrow \infty} f_0(\xi) = 0$  for all  $\xi$ , where the limit is almost sure.  
Figure 2: A Caricature of Parametrizations. The nontr stable parametrizations form a

A triangular diagram showing the space of abc-parametrizations with points for Unstable or Trivial, Kernel Regime, and Neural Tangent, accompanied by explanatory text.

<span id="page-9-3"></span>**Corollary 3.10.** *Any nontrivial stable feature learning ab-parametrization must have  $\lim_{n \rightarrow \infty} f_0(\xi) = 0$  for all  $\xi$ , where the limit is almost sure.*

**Theorems 3.6 and 3.8 and Corollary 3.10** are consequences of the more general classification theorem **Theorem H.13**, which in addition shows: 1) feature learning in layer  $l$  would imply the same for layers  $l, \dots, L$ ; 2) in any feature learning parametrization,  $f_t$  in the large  $n$  limit becomes deterministic, and thus is incompatible with any Bayesian perspective (in contrast to the NNGP limit).

**Figure 2: A Caricature of abc-Parametrizations.** The nontrivial stable parametrizations form a high dimensional polyhedron. Those on a part of its boundary admit feature learning, while all others are in kernel regime.  $\mu_P$  is a vertex in the former, while NTP, latter. See **Fig. 5** for a more geometrically accurate depiction.

<span id="page-9-5"></span><span id="page-9-4"></span>Dynamical Dichotomy in the shallow perceptron case is illustrated by the NTK and MF limits, as presented in Section 3.1, which shows the NTK limit exemplifies Theorem 3.8 while the MF limit 16For simplicity, we only consider batch size 1; it’s straightforward to generalize to larger batch sizes. 17For the sake of streamlining the main text presentation, we defined feature learning and feature kernel evolution slightly differently than in Definition H.9, but ultimately they are equivalent as a result of our theorems.

<!-- page 11 -->

exemplifies [Theorem 3.6](#). We present a simplified picture of abc-parametrizations in [Fig. 2](#), but see [Fig. 5](#) for a more geometrically accurate depiction.

The paragraph above [Appendix H.2](#) gives a quick outline of the proof of Dynamical Dichotomy, and the beginning of each succeeding section outlines the logic of that section.

**Remark 3.11** (Function Space Picture). A kernel regime limit resides solely in the *function space picture*, i.e. the evolution of  $f$  at any time being solely determined by the function values  $\{\lim f_t(\zeta)\}_\zeta$  themselves (as opposed to the internal activations of  $f$  as well) along with  $\eta$ ,  $\mathcal{L}$ , and  $(\xi_t, y_t)$ . Intuitively, this cannot be true for the feature learning limit, and therefore, at least informally, Dynamical Dichotomy is also a dichotomy over the sufficiency of the function space picture for determining the training evolution: We can construct two settings where  $\{\lim f_t(\zeta)\}_\zeta$ ,  $\eta$ ,  $\mathcal{L}$ , and  $(\xi_t, y_t)$  are the same but  $f_{t+1}$  are different. 1) The first setting is at  $t = 0$ , where  $\lim f_t(\zeta) = 0$  for all input  $\zeta$  by [Corollary 3.10](#). Here a typical SGD will change  $f$ . 2) In the second setting, suppose  $\phi$  is relu. Design a sequence of inputs such that training the MLP on them with very large learning rate will make all relu neurons saturated in the 0 region. Then  $f$  is everywhere 0, and an SGD step will not change that.

<span id="page-10-0"></span>**Remark 3.12** (Not All Dynamics are Infinite-Width Limits). Accordingly, a nonlinear function space dynamics cannot be a valid infinite-width limit of some abc-parametrization. By *nonlinear*, we mean  $f_{t+1}(\xi) - f_t(\xi)$  is nonlinear in  $\mathcal{L}'(f_t(\xi_t), y_t)$ . For example, any natural higher-order generalization of [Eq. \(9\)](#) (perhaps derived from a Taylor expansion at initialization) is not a valid limit.<sup>18</sup>

**Pretraining and Transfer Learning** As in the shallow examples, [Corollary 3.9](#) says that any kernel regime parametrization (including NTP) trivializes pretraining and transfer learning<sup>19</sup> in the infinite-width limit.

By calculating  $r$  for the standard parametrization (SP), we can easily see that it cannot admit feature learning in the sense here without becoming unstable. However, in the next section, we will manually analyze the training dynamics in an SP MLP to give an intuition why this is the case. In turn, we then propose a simple modification of SP, the Maximal Update Parametrization (MUP or  $\mu$ P), which *does* admit feature learning and, in fact, does so *maximally* in a suitable sense. In the pedagogical spirit, we will focus on the key insights and stress the right heuristics without dwelling on formal aspects.

<span id="page-10-1"></span>

## 4 Standard Parametrization

In this section, we give intuition for why gradient descent of neural network in standard parametrization (SP) will lead to logits blowup after 1 step, if the learning rate is  $\omega(1/n)$ , where  $n$  is the width. In addition, we will see why, with learning rate  $O(1/n)$ , SP is in kernel regime. We first consider the simplest example and then state the general result at the end of the section.

To demonstrate the general principle in deep networks, it is necessary to consider the behavior of an  $n \times n$  matrix in the middle of the network. Thus, the simplest case is a 2-hidden-layer linear MLP, i.e. [Eq. \(1\)](#) with  $L = 2$  and  $\phi = id$ . The standard parametrization is given by

$$a_l = 0 \forall l, \quad b_1 = 0, \quad b_l = 1/2 \forall l \geq 2. \quad (\text{SP})$$

We consider 1 step of SGD with learning rate  $n^{-c}$  on a single data pair  $(\xi, y)$ . Then we can without ambiguity suppress explicit dependence on  $\xi$  and write

<span id="page-10-4"></span>
$$f = V\bar{h}, \quad \bar{h} = Wh, \quad h = U\xi, \quad (10)$$

where  $U_{\alpha\beta} \sim \mathcal{N}(0, 1)$  and  $W_{\alpha\beta}, V_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$  are the trainable parameters (simplifying the notation in [Section 3](#)). As in [Section 3](#), we use  $\bullet_t$  to denote the quantity  $\bullet$  after  $t$  step of SGD. Because we only focus on the 1st step of SGD, we lighten notation and write  $\bullet = \bullet_0$ .

**Initialization** Since  $U, W, V$  are independently sampled, a standard Central Limit argument would show that  $h, \bar{h}, f$  all have roughly iid Gaussian coordinates of variance  $\Theta(1)$ .

<span id="page-10-2"></span>

<sup>18</sup>It may seem that Neural Tangent Hierarchy [25], which allow some kind of higher order dynamics in the function space, violates our observation. But their infinite-width limit is identical to NTK in the constant time  $t = O(1)$  regime, which is what [Remark 3.12](#) (and this paper) concerns. Moreover, here we are talking about functional dynamics that doesn't depend on  $n$  (because we are already at the  $n \rightarrow \infty$  limit) whereas their functional dynamics does.

<span id="page-10-3"></span>

<sup>19</sup>linear and nonlinear; see [Theorem H.17](#).

<!-- page 12 -->

**First Gradient** Now let's consider the gradients of  $f$  on the data pair  $(\xi, y)$ , which are given by

| dh¯ = V >, | dh = W>dh, ¯            |                  |
|------------|-------------------------|------------------|
| dV = ¯ h,  | dW = dh ¯ h > = V >h >, | dU = dh ξ>. (11) |

For simplicity, suppose we only update  $W$  by learning rate  $n^{-c}$  (and leave  $U, V$  unchanged); our conclusion will not change in the general case where we train all layers. Then with  $\chi$  denoting the loss derivative  $\mathcal{L}'(f, y)$ , we can write

<span id="page-11-4"></span><span id="page-11-1"></span>
$$W_1 = W - n^{-c} \chi dW.$$

We shall show now that  $c \geq 1$  or else  $f_1$  blows up with the width  $n$  after this SGD step.

**After First SGD Step** At  $t = 1$ ,  $h_1 = h$  since we did not update  $U$ , but

$$\begin{aligned}\bar{h}_1 &= W_1 h = \bar{h} - n^{-c} \chi \, dWh = \bar{h} - n^{-c} \chi \cdot V^\top h^\top h \\f_1 &= V\bar{h}_1 = f - n^{-c} \chi \, VV^\top h^\top h.\end{aligned}\quad (12) \quad (13)$$

Now, as noted above,  $h$  has iid  $\Theta(1)$  coordinates, so  $h^\top h = \Theta(n) \in \mathbb{R}$ . Similarly,  $V \in \mathbb{R}^{1 \times n}$  has Gaussian coordinates of variance  $\Theta(1/n)$ , so  $VV^\top = \Theta(1) \in \mathbb{R}$ . Finally, for typical loss function  $\mathcal{L}$  like MSE or cross entropy,  $\chi = \mathcal{L}'(f, y)$  is of order  $\Theta(1)$  because  $f$  fluctuates on the order  $\Theta(1)$ . Altogether,

<span id="page-11-2"></span>
$$f_1 = f - \Theta(n^{1-c}).$$

Therefore, for  $f_1$  to remain  $O(1)$ , we must have  $c \geq 1$ , i.e. the learning rate is  $O(1/n)$ .

Kernel Regime and Lack of Feature Learning Consequently, the network cannot learn features in the large width limit if we would like the logits to not blow up. Indeed, this version of SGD where only W is updated can be seen to correspond to the limit where

$$a_1 = \theta, \quad b_1 = -\theta, \quad a_2 = 0, \quad b_2 = 1/2, \quad a_3 = \theta, \quad b_3 = -\theta + 1/2, \quad \theta \rightarrow \infty.$$

With c = 1 as derived above, the parametrization is stable and nontrivial, as can be checked from Theorems 3.3 and 3.4. Then we get r = 1/2 > 0, so by Corollary 3.9, this parametrization is in kernel regime and does not admit feature learning. We can also see this directly from Eq. (12): from our calculations above,

$$\bar{h}_1 - \bar{h} = O(n^{1-c}) V^\top = O(1) V^\top$$

whose coordinates have size  $O(n^{-1/2})$  since  $V$ 's coordinates do, so there's no feature learning (at least in the first step). Finally, from Eq. (13), because  $VV^\top \rightarrow 1$  and  $n^{-c}h^\top h = n^{-1}h^\top h \rightarrow \|\xi\|^2$ , we get<sup>20</sup>

f1 − f → −χK(ξ, ξ) def = −χkξk 2 ,

i.e. f evolves by kernel gradient descent with the linear kernel. Our derivations here only illustrate the first SGD step, but we can get the same conclusion from all steps of SGD similarly.

We summarize the general case below, which follows trivially from [Theorem 3.3](#) and [Corollary 3.9](#). **Theorem 4.1.** *An  $L$ -hidden-layer MLP in standard parametrization (see [Eq. \(SP\)](#) and [Table 1](#)) can only allow SGD learning rate of order  $O(1/n)$  if we require  $\lim_{n\rightarrow\infty} \mathbb{E} f_t(\xi)^2 < \infty$  for all training routine, time  $t$ , and input  $\xi$ . In this case, it is in kernel regime and does not admit feature learning.*

<span id="page-11-0"></span>

## 5 Maximal Update Parametrization

<span id="page-11-3"></span>As shown in the last section, the standard parametrization does not admit a feature learning infinite-width limit without blowing up logits. Here we propose simple modifications of the standard parametrization to make this possible while maintaining stability: 1) To enable feature learning, it suffices to divide the logits by  $\sqrt{n}$  and use  $\Theta(1)$  learning rate, i.e. set  $a_{L+1} = 1/2, c = 0$  on top of Eq. (SP); 2) to allow *every layer* to perform feature learning, we should furthermore set  $a_1 = -1/2, b_1 = 1/2$ . We will see that this essentially means we update each weight matrix as much as possible without blowing up the logits or activations, so we call this the Maximal Update Parametrization (abbreviated MUP or  $\mu$ P).

<!-- page 13 -->

<span id="page-12-2"></span>

## 5.1 Dividing Logits by $\sqrt{n}$

For example, in the 2-hidden-layer linear MLP example above, the network would compute

<span id="page-12-1"></span>
$$f(\xi) = \frac{1}{\sqrt{n}} v \bar{h}(\xi), \quad \bar{h}(\xi) = W h(\xi), \quad h(\xi) = U \xi, \quad (14)$$

where  $U_{\alpha\beta} \sim \mathcal{N}(0, 1)$  and  $W_{\alpha\beta}, v_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$  are the trainable parameters. Compared to SP (Eq. (10)),  $h(\xi), \bar{h}(\xi)$  stays the same; only the logit  $f(\xi)$  is scaled down. Again, to simplify notation, we abbreviate  $\bullet = \bullet_0$  and suppress explicit dependence on  $\xi$ . This has two consequences

**Logits at Initialization Converge to 0** since  $f$  has variance  $\Theta(1/n)$  (compare to the GP limit of MLP in SP at initialization).

 **$\Theta(1)$  Learning Rate and Feature Learning** Even though  $f \rightarrow 0$ , the loss derivative  $\chi = \mathcal{L}'(f, y)$  stays  $\Theta(1)$  if  $y \neq 0$ . When we redo the calculation in Eq. (12), we see

<span id="page-12-0"></span>
$$\begin{aligned} \bar{h}_1 &= \bar{h} - n^{-c-1/2} \chi v^\top h^\top h = \bar{h} - \Theta(n^{-c+1/2}) v^\top \\ f_1 &= f - n^{-c-1} \chi v v^\top h^\top h = f - \Theta(n^{-c}). \end{aligned} \quad (15)$$

Because  $v$  has coordinates of size  $\Theta(n^{-1/2})$ , we see that  $\bar{h}$  and  $f$  both change by  $\Theta(1)$  coordinatewise if  $c = 0$  (i.e. learning rate is  $\Theta(1)$ ). This directly illustrates feature learning after just 1 step of SGD. For general MLPs, we can also check  $a_{L+1} = 1/2, c = 0$  on top of Eq. (SP) implies  $r = 0$  and thus admits feature learning by Theorem 3.6.

**Kernel Behavior or Lack Thereof** The example we have here, where we only train the middle layer in a linear MLP, actually *is* in kernel regime. This does not violate Corollary 3.9, however, which assumes Assumption 3.1. If, for example, we have tanh nonlinearity, then it is easy to see the  $\mu$ P SGD dynamics does not have a kernel limit: If so, then  $f_1 - f$  is linear in the learning rate  $\eta$ . But note  $\bar{h}_1 - \bar{h}$  is  $\Theta(1)$  as  $n \rightarrow \infty$  and linear in  $\eta$ , as can be derived similarly to Eq. (15). Because tanh is bounded, this cannot happen. Contrast this with SP or NTP, where  $\bar{h}_1 - \bar{h}$  is  $\Theta(1/\sqrt{n})$  and thus “resides in the linear regime of tanh”, allowing perfect scaling with  $\eta$ .

In addition, even in a linear MLP, if we train the middle layer *and* the last layer, then the dynamics intuitively will become quadratic in the weights, so will not have a kernel limit. Contrast this with SP or NTP, which suppress these higher order interactions because the learning rate is small, and a first order Taylor expansion heuristic holds.

**How is this different from standard parametrization with learning rate  $1/\sqrt{n}$ ?** As shown above, the logit  $f$  blows up like  $\Theta(\sqrt{n})$  after 1 step of SGD with learning rate  $\Theta(1/\sqrt{n})$  in the standard parametrization, but remains  $\Theta(1)$  in our parametrization here. The reason these two parametrizations seem similar is because in the 1st step, the weights receive the same updates modulo the loss derivative  $\chi = \mathcal{L}'(f, y)$ . Consequently,  $x_1^L - x^L$  and  $h_1^L - h^L$  are  $\Theta(1)$  coordinatewise in both cases. However, this update makes  $x_1^L$  correlated with  $W_1^{L+1}$ , so that  $W_1^{L+1} x_1^L$  (and  $f_1$ ) scales like  $\Theta(n^{1-a_{L+1}-b_{L+1}})$  due to Law of Large Numbers. Thus only in our parametrization here  $(a_{L+1} = b_{L+1} = 1/2)$  is it  $\Theta(1)$ , while in standard parametrization  $(a_{L+1} = 0, b_{L+1} = 1/2)$  it blows up like  $\Theta(\sqrt{n})$ . Contrast this with the behavior at initialization, where  $W^{L+1}$  and  $x^L$  are independent and zero-mean, so  $W^{L+1} x^L$  scales like  $\Theta(n^{1/2-a_{L+1}-b_{L+1}})$  by Central Limit Theorem.

## 5.2 First Layer Parametrization

While this now enables feature learning, the first layer preactivation  $h$  effectively stays fixed throughout training even if we were to train  $U$ . For example, if we update  $U$  in the linear MLP example Eq. (14), then by Eq. (11),

$$\begin{aligned} U_1 &= U - n^{-c} \chi dU = U - n^{-c} \chi dh\xi^\top \\ h_1 &= U_1 \xi = h - n^{-c} \chi dh\xi^\top \xi = h - \Theta(n^{-c}) dh \end{aligned}$$

since  $\xi^\top \xi, \chi = \Theta(1)$ . Now  $dh = W^\top d\bar{h} = W^\top \frac{1}{\sqrt{n}} v^\top$  has roughly iid Gaussian coordinates, each of size  $\Theta(1/n)$ , since  $\frac{1}{\sqrt{n}} v^\top$  has coordinates of the same size. Therefore, even with  $c = 0$ ,  $h$  changes

<!-- page 14 -->

by at most  $O(1/n)$  coordinatewise, which is dominated by its value at initialization. This  $O(1/n)$  change also induces a  $O(1/n)$  change in  $f$ , which would be dominated by the  $\Theta(1)$  change due to  $W$ 's evolution, as seen in Eq. (15).

We therefore propose to set  $a_1 = -1/2, b_1 = 1/2$  on top of [Section 5.1](#)’s parametrization. This implies the forward pass of  $f$  remains the same but  $U$ ’s gradient is scaled up by  $n$ , so that  $h$  now changes by  $\Theta(1)$  coordinatewise. In summary, we define

<span id="page-13-0"></span>**Definition 5.1.** The *Maximal Update Parametrization* (abbreviated *MUP*, or  $\mu P$ ), in the context of an  $L$ -hidden-layer MLP (Eq. (1)), is given by

$$c = 0, \quad b_l = 1/2 \ \forall l, \quad a_l = \begin{cases} -1/2 & l = 1 \\ 0 & 2 \leq l \leq L \\ 1/2 & l = L + 1 \end{cases}$$
Notice that µP for a 1-hidden-layer perceptron is equivalent to the mean field parametrization by Eq. (5). We also describe µP for any architecture in Appendix C.1.

## 5.3 What is µP Maximal In?

For technical reasons, we adopt [Assumption 3.1](#) again for the formal results of this section. In an abc-parametrization, the change in weight  $W = W_t^l$  for any  $l \geq 2$  due to learning rate  $n^{-c}$  is  $\delta W \stackrel{\text{def}}{=} -n^{-c} \cdot n^{-2a} dh x^\top$  where we abbreviated  $x = x_t^{l-1}, h = h_t^l, a = a_l$ . (We will use  $\delta$  to denote 1-step change, but  $\Delta$  to denote lifetime change). In the next forward pass,  $\delta W$  contributes  $\delta W \bar{x} = -n^{1-c-2a} (x^\top \bar{x} / n) dh$ , where  $\bar{x}$  is the new activation due to change in previous layers' weights. In general,  $x$  and  $\bar{x}$  are strongly correlated. Then  $x^\top \bar{x} / n \rightarrow R$  for some  $R \neq 0$  by Law of Large Numbers (as they both have  $\Theta(1)$  coordinates in a stable parametrization). One can heuristically see that  $dh$  has the same size as the last layer weights, which is  $\Theta(n^{-(a_{L+1}+b_{L+1})} + n^{-(2a_{L+1}+c)})$  (where the first summand is from  $W_0^{L+1}$  and the other from  $\Delta W_t^{L+1}$ ). Thus,  $\delta W \bar{x}$  is a vector with  $\Theta(n^{-r_l}) \stackrel{\text{def}}{=} \Theta((n^{-(a_{L+1}+b_{L+1})} + n^{-(2a_{L+1}+c)}) n^{1-c-2a})$  coordinates. If  $r_l > 0$ , then  $\delta W \bar{x}$  contributes vanishingly; if  $r_l < 0$ , then  $\delta W \bar{x}$  blows up. For  $l = 1$ , we get similar insights after accounting for the finite dimensionality of  $\xi$ .

<span id="page-13-5"></span>**Definition 5.2.** For  $l \in [L]$ , we say  $W^l$  is *updated maximally* if  $\Delta W_t^l x_t^{l-1}(\xi)$  has  $\Theta(1)$  coordinates for some training routine<sup>21</sup>, time  $t \geq 1$ , and input  $\xi$ .

<span id="page-13-6"></span>**Proposition 5.3.** *In a stable abc-parametrization, for any  $l \in [L]$ ,  $W^l$  is updated maximally iff*

$$r_l \stackrel{\text{def}}{=} \min(a_{L+1} + b_{L+1}, 2a_{L+1} + c) + c - 1 + 2a_l + \mathbb{I}(l = 1) = 0.$$

Note that  $r$  (**Definition 3.2**) is the minimum of  $r_l$  over all  $l$ . In  $\mu$ P, we can calculate that  $r_l = 0$  for all  $l \in [L]$ , so *all*  $W^l$ ,  $l \in [L]$ , *are updated maximally*. Put another way, the final embedding  $x^L(\xi)$  will have nonvanishing (nonlinear) contributions from  $\Delta W^l$  of all  $l$ . These contributions cause the logit  $f(\xi)$  to change via interactions with  $W_0^{L+1}$  and  $\Delta W_t^{L+1}$ . If both  $W_0^{L+1}$  and  $\Delta W_t^{L+1}$  are too small, then the logit is fixed to its initial value, so all of the feature learning would have been useless.<sup>22</sup> It's also possible for one to contribute vanishingly but not the other.<sup>23</sup> But both contribute in  $\mu$ P.

**Definition 5.4.** We say  $W^{L+1}$  *is updated maximally* (resp. *initialized maximally*) if  $\Delta W_t^{L+1} x_t^L(\xi) = \Theta(1)$  (resp.  $W_0^{L+1} \Delta x_t^L(\xi) = \Theta(1)$ ) for some training routine, time  $t \geq 1$ , and input  $\xi$ .

<span id="page-13-7"></span><span id="page-13-4"></span>Note [Definition 5.4](#) is similar to [Definition 5.2](#) except  $\Delta W_t^{L+1} x_t^L(\xi) \in \mathbb{R}$  but  $\Delta W_t^l x_t^{l-1}(\xi) \in \mathbb{R}^n$ . **Proposition 5.5.** *In a stable abc-parametrization,  $W^{L+1}$  is 1) updated maximally iff  $2a_{L+1} + c = 1$ , and 2) initialized maximally iff  $a_{L+1} + b_{L+1} + r = 1$ .*

We remark that, by [Theorem 3.4](#), a parametrization is nontrivial iff  $W^{L+1}$  is maximally updated or initialized. Using [Propositions 5.3](#) and [5.5](#) and [Theorem 3.3](#), we can now easily conclude

<span id="page-13-1"></span>

<sup>21</sup>Recall that *training routine* means a package of learning rate  $\eta n^{-c}$ , training sequence  $\{(\xi_t, y_t) \}_{t \geq 0}$ , and a

loss function  $\mathcal{L}(f(\xi), \hat{y})$  that is continuously differentiable in the prediction of the model  $f(\xi)$ .

<span id="page-13-2"></span>

<sup>22</sup> It is indeed possible to perform feature learning in a trivial parametrization, e.g.  $b_l = 1/2 \ \forall l, a_1 = -1/2, a_2 = 100 + 1/2, c = -100$  in a 2-hidden-layer MLP.  $\square$ 

<span id="page-13-3"></span>

<sup>23</sup> e.g. take  $a_{L+1} = 100 + 1/2, b_{L+1} = -100 + 1/2$ , then  $\Delta W^{L+1}$  is negligible.

<!-- page 15 -->

**Theorem 5.6.** *In  $\mu P$ ,  $W^l$  is updated maximally for every  $l \in [L + 1]$ , and  $W^{L+1}$  is also initialized maximally.  $\mu P$  is the unique stable abc-parametrization with this property.*

<span id="page-14-0"></span>

## 6 Deriving Feature Learning Infinite-Width Limit: Intuition and Examples

We propose the Tensor Programs technique for deriving the infinite-width limit of any abcparametrization. This ultimately just requires the researcher to mechanically apply a set of rules to the computation graph underlying SGD. However, while operationally simple, this procedure would seem “too magical” at first. In this section, through a series of examples, we seek to build intuition for what is being automated by this procedure. Then, in the next section, we formally describe the Tensor Programs framework.

**Setup and Notation** For pedagogical simplicity, we only consider input dimension  $d = 1$  and learning rate  $\eta = 1$  here, but generalization to  $d > 1, \eta \neq 1$  is straightforward. We consider SGD with a singleton minibatch  $\{(\xi_t, y_t) \}$  at time  $t = 0, 1, 2, \dots$ , where  $\xi_t$  is the network input and  $y_t$  is the label. We write  $W_t^l$  for the matrix  $W^l$  after  $t$  steps of such training. For any network input  $\xi \in \mathbb{R}$ , we write  $x_t^l(\xi)$  (resp.  $h_t^l(\xi)$ ,  $f_t(\xi)$ ) for the activation  $x^l$  (resp. preactivation  $h^l$ , logits  $f$ ) of the network after  $t$  steps of SGD. We denote the scaled gradient  $n \nabla_{x_t^l} f_t(\xi)$  (resp.  $n \nabla_{h_t^l} f_t(\xi)$ ) by  $dx_t^l(\xi)$  (resp.  $dh_t^l(\xi)$ ). For brevity, we abuse notation and use  $x_t^l$  (without being applied to  $\xi$ ) to also denote the vector  $x_t^l(\xi_t)$  (applied specifically to  $\xi_t$ ); likewise for  $h_t^l$ ,  $dh_t^l$ ,  $dx_t^l$ ,  $f_t$ . We will not use  $x_t^l$  on its own to denote the function  $\xi \mapsto x_t^l(\xi)$  so this should not cause confusion. The loss function is denoted  $\mathcal{L}$  and the loss derivative  $\mathcal{L}' (logit, target)$  is in the first argument. We write  $\chi_t \stackrel{\text{def}}{=} \mathcal{L}'(f_t, y_t)$ .

<span id="page-14-4"></span><span id="page-14-3"></span>

## 6.1 1-Hidden-Layer MLP

As mentioned above, for 1 hidden layer, the infinite-width  $\mu\text{P}$  limit is the same as the mean field limit of [11, 30, 43, 45]. Nevertheless, we present a slightly different derivation of this that is more consistent with the philosophy of Tensor Programs. Such a network on input  $\xi \in \mathbb{R}$  is given by

$$f(\xi) = Vx(\xi), \quad x(\xi) = \phi(h(\xi)), \quad h(\xi) = U\xi, \quad (16)$$
$$f(\xi) = Vx(\xi), \quad x(\xi) = \phi(h(\xi)), \quad h(\xi) = U\xi, \quad (16)$$
for  $U \in \mathbb{R}^{n \times 1}, V \in \mathbb{R}^{1 \times n}$  parametrized like  $U = \sqrt{n}u, V = \frac{1}{\sqrt{n}}v$  and with initialization  $u_{\alpha\beta}, v_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ .<sup>24</sup> Then  $U_0$  (the initial value of  $U$ ) has iid  $\mathcal{N}(0, 1)$  coordinates. It will turn out to be convenient to represent each such coordinate distribution as a random variable  $Z^{U_0} \stackrel{\text{def}}{=} \mathcal{N}(0, 1)$ . Likewise, let  $Z^{nV_0} \stackrel{\text{def}}{=} \mathcal{N}(0, 1)$ , independent from  $Z^{U_0}$ , represent the coordinate distribution of  $nV_0$  (we do  $nV_0$  instead of  $\bar{V}_0$  so that the  $Z$  random variable is always independent of  $n$ ). We derive the  $\mu$ P limits of the first forward and backward passes manually before stating the general case. To lighten notation, we suppress the  $t = 0$  subscript (e.g.  $U = \bar{U}_0, h = h_0, f = f_0$ , etc), as we will spend some time on the first SGD step.

**First Forward Pass** After randomly initialization, the preactivation  $h = h(\xi)$  (where  $\xi = \xi_0 \in \mathbb{R}$  is the first input) has iid coordinates, each a sample from  $Z^h \stackrel{\text{def}}{=} \xi Z^U \in \mathbb{R}$ . Naturally,  $x = x(\xi)$  has iid coordinates as well, each a sample from  $Z^x \stackrel{\text{def}}{=} \phi(Z^h)$ . Finally,  $f = Vx = \frac{1}{n} \sum_{\alpha=1}^n (nV)_\alpha x_\alpha \rightarrow \hat{f} \stackrel{\text{def}}{=} \mathbb{E} Z^{nV} Z^x$  by Law of Large Numbers as  $n \rightarrow \infty$ .<sup>25</sup> In particular,  $f$  becomes deterministically 0 in this limit because  $V$  and  $U$  are independent. For a typical loss function  $\mathcal{L}$ , the loss derivative  $\chi \stackrel{\text{def}}{=} \mathcal{L}'(f, y)$  then also become deterministic,  $\chi \rightarrow \hat{\chi} \stackrel{\text{def}}{=} \mathcal{L}'(\hat{f}, y)$ .

**First Backward Pass** Similarly,  $dx = nV^\top$  (recall  $dx_t \stackrel{\text{def}}{=} n \nabla_{x_t} f_t$ ) has coordinates distributed like  $Z^{dx} \stackrel{\text{def}}{=} Z^{nV}$  and  $dh = dx \odot \phi'(h)$  has coordinates distributed like  $Z^{dh} \stackrel{\text{def}}{=} Z^{dx} \phi'(Z^h) = Z^{nV} \phi'(Z^h)$ . Then SGD with learning rate 1 makes the following updates:

<span id="page-14-2"></span><span id="page-14-1"></span>

| v1 = v − χx/√ n                                                                                                                                              |  | V1 = V − χx/n   |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--|-----------------|
| u1 = u − χξ dh/√ n                                                                                                                                           |  | U1 = U − χξ dh. |
| 24Again, more generally, we can insert constants in this parametrization, like \$U = \frac { \sqrt { n } } { a } u\$, but we omit them                       |  |                 |
| here for simplicity.                                                                                                                                         |  |                 |
| 25All convergence in this section will be almost sure, but to focus on the intuition here and less on the formalities, we do not explicitly write this down. |  |                 |

<!-- page 16 -->

Since χ converges to a deterministic limit ˚χ, the coordinates of these updates are roughly iid, corresponding to an update of Z random variables:

<span id="page-15-6"></span>
$$Z^{nV_1} = Z^{nV} - \mathring{\chi} Z^x, \quad Z^{U_1} = Z^U - \mathring{\chi} \xi Z^{dh}.$$

**Second Forward Pass** Thus  $V_1$  and  $U_1$  still have roughly iid coordinates after 1 SGD step. Then, in the second forward pass,  $h_1$  has coordinates

$$Z^{h_1} \stackrel{\text{def}}{=} \xi_1 Z^{U_1} = \xi_1 Z^U - \xi_1 \mathring{\chi} \xi Z^{dh} = \xi_1 Z^U - \xi_1 \mathring{\chi} \xi Z^{nV} \phi'(Z^h),$$
 $x_1$  has coordinates  $Z^{x_1} \stackrel{\text{def}}{=} \phi(Z^{h_1})$ , and the output is

$$f_1 = \frac{1}{n} \sum_{i=1}^n (nV_1)_\alpha x_\alpha \rightarrow \mathring{f}_1 \stackrel{\text{def}}{=} \mathbb{E} Z^{nV_1} Z^{x_1} = \mathbb{E}(Z^{nV} - \mathring{\chi} Z^x) Z^{x_1} \quad (17)$$

as  $n \rightarrow \infty$ . Then  $\chi_1 \stackrel{\text{def}}{=} \mathcal{L}'(f_1, y_1) \rightarrow \hat{\chi}_1 \stackrel{\text{def}}{=} \mathcal{L}'(\hat{f}_1, y_1)$  becomes deterministic. The gradient vectors have roughly iid coordinates by a similar logic.

<span id="page-15-0"></span>***th Iteration*** Repeating the above reasoning shows that at any time  $t$  (independent of  $n$ ), we obtain ***Theorem 6.1.*** *Consider a 1-hidden-layer MLP in  $\mu$ P (Eq. (16)) and any training routine with learning rate 1. Suppose  $\phi'$  is pseudo-Lipschitz.<sup>26</sup> As  $n \rightarrow \infty$ , for every input  $\xi$ ,  $f_t(\xi)$  converges almost surely to  $\hat{f}_t(\xi)$  defined as follows:*

$$\begin{aligned} f_t(\xi) &\xrightarrow{\text{a.s.}} \hat{f}_t(\xi) \stackrel{\text{def}}{=} \mathbb{E} Z^{nV_t} Z^{x_t}(\xi), \quad Z^{x_t}(\xi) \stackrel{\text{def}}{=} \phi(Z^{h_t}(\xi)), \quad Z^{h_t}(\xi) \stackrel{\text{def}}{=} \xi Z^{U_t}, \\ \hat{\chi}_t &\stackrel{\text{def}}{=} \mathcal{L}'(\hat{f}_t, y_t), \quad Z^{nV_{t+1}} \stackrel{\text{def}}{=} Z^{nV_t} - \hat{\chi}_t Z^{x_t}, \quad Z^{U_{t+1}} \stackrel{\text{def}}{=} Z^{U_t} - \hat{\chi}_t \xi_t Z^{Nv_t} \phi'(Z^{h_t}), \end{aligned} \quad (18) \quad (19)$$
with, as initial conditions,  $Z^{U_0}$  and  $Z^{nV_0}$  being independent standard Gaussians, where in Eq. (19) we abbreviated  $\hat{f}_t = \hat{f}_t(\xi_t)$ ,  $x_t = x_t(\xi_t)$ ,  $h_t = h_t(\xi_t)$ .

As aforementioned, this is a discrete time, minibatched version of the mean field limit of [11, 30, 43, 45]<sup>27</sup>. When  $\phi$  is identity, it's easy to see that  $Z^{nV_t}$  and  $Z^{U_t}$  are always (deterministic) linear combinations of  $Z^{nV_0}$  and  $Z^{U_0}$ , say  $Z^{nV_t} = A_t Z^{nV_0} + B_t Z^{U_0}$  and  $Z^{U_t} = C_t Z^{nV_0} + D_t Z^{U_0}$ . Then the limit  $\hat{f}_t$  depends solely on  $A_t, B_t, C_t, D_t$ . By tracking their evolution, we get the following greatly simplified formula for an infinite-width  $\mu$ P linear network.

<span id="page-15-5"></span>**Corollary 6.2.** *Consider a  $1$ -hidden-layer linear MLP in  $\mu P$  (Eq. (16)) and any training routine with learning rate 1. As  $n \rightarrow \infty$ , for every input  $\xi$ ,  $f_t(\xi)$  converges almost surely to  $\hat{f}_t(\xi)$  defined as follows:*

<span id="page-15-4"></span><span id="page-15-2"></span>
$$\begin{aligned} \dot{f}_t(\xi) &= (A_t C_t + B_t D_t) \xi, \quad \dot{\chi}_t = \mathcal{L}'(\dot{f}_t, y_t), \\ (A_{t+1}, B_{t+1}) &= (A_t, B_t) - \dot{\chi}_t \xi_t(C_t, D_t), \\ (C_{t+1}, D_{t+1}) &= (C_t, D_t) - \dot{\chi}_t \xi_t(A_t, B_t), \end{aligned}$$

*with initial condition  $A_0 = D_0 = 1, B_0 = C_0 = 0$ .*

This can be easily generalized to larger input and output dimensions (see [Appendix D.1](#)). In a gist, such an infinite-width  $\mu$ P linear network with input dimension  $d$  and output dimension  $d_o$  is equivalent to a width- $(d + d_o)$  linear network with the same input/output dimensions but an “diagonal”, instead of random, initialization. Our Word2Vec and MAML experiments will crucially rely on this simplifying observation. We remark that, in contrast to our approach, such an observation would be obscured by the PDE perspective of prior works [11, 30, 43, 45].

<span id="page-15-3"></span><span id="page-15-1"></span><sup>26</sup>This roughly means that  $\phi'$  has a polynomially bounded weak derivative; see [Definition F.3](#).

27[11, 30, 43, 45] present the equations in terms of the PDF of Z random variables. Formally, the PDF limit can be obtained by taking the continous-time limit of Eqs. (18) and (19) and then applying Focker-Planck. Note our derivation, when formalized using the Tensor Programs framework below, does not require smoothness and support assumptions on the initialization of U, V in those works: The initialization distribution here can be replaced with any image of Gaussians under pseudo-Lipschitz functions, which includes nonsmooth and singular distributions.

<!-- page 17 -->

<span id="page-16-6"></span>

## 6.2 2-Hidden-Layer MLP: SGD with Partially Decoupled Backpropagation

## A 2-hidden-layer MLP is given by

 $f(\xi) = V\bar{x}(\xi), \quad \bar{x}(\xi) = \phi(\bar{h}(\xi)), \quad \bar{h}(\xi) = Wx(\xi), \quad x(\xi) = \phi(h(\xi)), \quad h(\xi) = U\xi,$  for  $U \in \mathbb{R}^{n \times 1}, W \in \mathbb{R}^{n \times n}, V \in \mathbb{R}^{1 \times n}$  parametrized like  $U = \sqrt{nu}, V = \frac{1}{\sqrt{n}}v$  and with initialization  $u_{\alpha\beta}, W_{\alpha\beta}, v_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ . The presence of the  $n \times n$  Gaussian matrix  $W$  (“ $\infty \times \infty$ ” as opposed to “ $\infty \times$  finite” like  $U$  or “finite  $\times \infty$ ” like  $V$ ) is new and has two major effects on the infinite-width training dynamics: 1) A Central Limit effect from the random Gaussian nature of  $W$  and 2) a correlation effect between  $W$  and its transpose  $W^\top$ . We isolate the first effect here by analyzing a slightly different version of backpropagation (which has a different limit than normal backpropagation), and then discuss the second effect in the next section. We abuse notation and abbreviate  $W = W_0$ .

**Partially Decoupled Backpropagation** In this section, we analyze a version of SGD where the backpropagation weights are partially decoupled from the forward propagation weights. Here, we think of  $\Delta W_t$  as the trainable weights, initialized at 0, and think of the Gaussian  $W$  as untrainable “constants”. The forward pass proceeds normally<sup>28</sup> with  $W_t = W + \Delta W_t$ . But we sample and fix an iid copy  $\tilde{W}$  of  $W^\top$  before training, and in the backward pass compute

<span id="page-16-5"></span>
$$dx_t = (\widetilde{W} + \Delta W_t^\top) d\bar{h}_t \quad \text{instead of} \quad dx_t = (W^\top + \Delta W_t^\top) d\bar{h}_t = W_t^\top d\bar{h}_t. \quad (20)$$
In particular, at initialization, we would have  $dx_0 = \widetilde{W} d\bar{h}_0$  instead of  $dx_0 = W^\top d\bar{h}_0$ . Everything else stays the same in the backward pass<sup>29</sup>. Finally, each weight is still updated by SGD via the usual outer products: with  $\chi_t \stackrel{\text{def}}{=} \mathcal{L}'(f_t, y_t)$ ,

$$v_{t+1} = v_t - \chi_t \bar{x}_t^\top / \sqrt{n}, \quad \Delta w_{t+1} = \Delta w_t - \chi_t d\bar{h}_t x_t^\top / n, \quad u_{t+1} = u_t - \chi_t \xi_t dh_t^\top / \sqrt{n}. \quad (21)$$
Since  $V = v / \sqrt{n}$ ,  $W = w$ ,  $U = \sqrt{n} u$  per  $\mu$ P, this causes the following changes in  $W$ s:

$$V_{t+1} = V_t - \chi_t \bar{x}_t^\top / n, \quad \Delta W_{t+1} = \Delta W_t - \chi_t d\bar{h}_t x_t^\top / n, \quad U_{t+1} = U_t - \chi_t \xi_t dh_t^\top \quad (22)$$
Note here we update  $\Delta w$  and  $\Delta W$  instead of  $w$  and  $W$ .

<span id="page-16-4"></span>**Why This Decoupled SGD?** The reasons we talk about this version of SGD is that it isolates the effect of having a Gaussian  $n \times n$  matrix  $\widehat{W}$  in the backward pass, and we can derive its infinite-width limit relatively easily using Central Limit heuristics. In the normal version of SGD,  $\widehat{W}$  would equal  $W^\top$ , and its correlation with  $W$  creates additional terms in the infinite-width dynamics, that are better explained on their own.

Again, we walk through the first few forward and backward passes to gain some intuition for the infinite-width limit, before stating the general case.

First Forward Pass is similar to that in Section 6.1 and follows the usual calculations involved in deriving the NNGP30

**First Backward Pass** is similar to that in [Section 6.1](#) and to calculations involved in deriving Neural Tangent Kernel, except swapping  $W^\top$  with  $\widehat{W}$  (which at this point has no visible effect, because of the Gradient Independence Phenomenon [51]; but the effect will become clear in the second forward pass)<sup>31</sup>. We end up with  $\Delta W_1 = -\chi_0 d\hbar_0 x_0^\top$ , as usual.

<span id="page-16-0"></span>

<sup>28</sup>i.e.  $f_t = V_t \bar{x}_t, \bar{x}_t = \phi(\bar{h}_t), \bar{h}_t = (W + \Delta W_t) x_t, x_t = \phi(h_t), h_t = U \xi_t.$ 

<span id="page-16-1"></span>

<sup>29</sup>i.e.  $d\bar{x}_t = nV_t^\top$ ,  $d\bar{h}_t = \phi'(\bar{h}_t) \odot d\bar{x}_t$ ,  $dh_t = \phi'(h_t) \odot dx_t$ 

<span id="page-16-2"></span>

<sup>30)</sup> 1)  $h_0$  is iid Gaussian with coordinates drawn from  $Z^{h_0} = \xi_0 Z^{U_0}$ ; 2)  $x_0$  has coordinates  $Z^{x_0} = \phi(Z^{h_0})$ ;

3)  $\bar{h}_0 = Wx_0$  has roughly iid coordinates drawn from a zero-mean Gaussian  $Z^{\bar{h}_0}$  by a Central Limit heuristic, where  $Z^{\bar{h}_0}$  is correlated with  $Z^{\bar{h}_0(\xi)}$  for any  $\xi$  (including  $\xi = \xi_0$ ) with covariance  $\text{Cov}(Z^{\bar{h}_0}, Z^{\bar{h}_0(\xi)}) = \lim_{n \rightarrow \infty} \frac{1}{n} x_0^\top x_0(\xi) = \mathbb{E} Z^{x_0} Z^{x_0(\xi)}$ ; 4)  $\bar{x}_0$  has coordinates  $Z^{\bar{x}_0} = \phi(Z^{\bar{h}_0})$ ; 5)  $f_0 = \frac{1}{n} \sum_{\alpha=1}^n (nV_0)_\alpha \bar{x}_0 \alpha \rightarrow$ 

f˚0 def = EZ nV0Z x¯0 by a Law of Large Number heuristic.

<span id="page-16-3"></span>

<sup>31</sup>1)  $d\bar{x}_0 = nV_0^\top$  so  $Z^{d\bar{x}_0} = Z^{nV_0}$ ; 2)  $Z^{d\bar{h}_0} = \phi'(Z^{\bar{h}_0}) \odot Z^{d\bar{x}_0}$ ; 3)  $Z^{dx_0} = Z^{\bar{W}d\bar{h}_0}$  is Gaussian with covariance  $\text{Cov}(Z^{dx_0}, Z^{dx_0(\xi)}) = \lim_{n \rightarrow \infty} \frac{1}{n} d\bar{h}_0^\top d\bar{h}_0(\xi) = \mathbb{E} Z^{d\bar{h}_0} Z^{d\bar{h}_0(\xi)}$  for any input  $\xi$ ; 4)  $Z^{dh_0} = \phi'(Z^{h_0}) \odot Z^{dx_0}$ . Since  $f$  converges to a deterministic number  $\hat{f}_0$ , we also generically have  $\mathcal{L}'(f, y_0) \rightarrow \hat{\chi}_0 \stackrel{\text{def}}{=} \mathcal{L}'(\hat{f}_0, y_0)$ . Finally, the weights are updated like Eq. (22).

<!-- page 18 -->

## Second Forward Pass As usual, we have Z h1 = ξ1Z U1 = ξ1Z U0 − ˚χ0ξ1ξ0Z dh0 and Z x1 = φ(Z h1 ), reflecting the coordinate distributions of h1 and x1 32. Next,

<span id="page-17-2"></span>
$$\bar{h}_1 = Wx_1 + \Delta W_1 x_1 = Wx_1 - \chi_0 d\bar{h}_0 \frac{x_1^\top}{n}. \quad (23)$$

On one hand,  $\frac{x_0}{n} x_1 \rightarrow \mathbb{E} Z^{x_1} Z^{x_0}$  by a Law of Large Numbers heuristic. On the other hand, 2) by a Central Limit heuristic,  $Wx_1$  should roughly have Gaussian coordinates  $Z^{Wx_1}$  correlated with  $Z^{\bar{h}_0} = Z^{Wx_0}$  with  $\text{Cov}(Z^{Wx_1}, Z^{Wx_0}) = \lim \frac{x_0^\top x_1}{n} = \mathbb{E} Z^{x_1} Z^{x_0}$ . However, *very importantly*, this Central Limit heuristic is correct only because we used  $\widetilde{W}$  in backprop instead of  $W^\top$ ; otherwise,  $h_1$  has a strong correlation with  $W$  through  $dh_0 = \phi'(h_0) \odot (W^\top dh_0)$ , and thus so does  $x_1$ , so that  $Wx_1$  no longer has Gaussian coordinates. This is the “second major effect” referred to in the beginning of this section. See [Section 6.3](#) for how to handle this correlation.

In any case, in our scenario here,

 $Z^{\bar{h}_1} \stackrel{\text{def}}{=} Z^{Wx_1} - cZ^{d\bar{h}_0}$ , where  $c = \mathring{\chi}_0 \mathbb{E} Z^{x_1} Z^{x_0}$ , is a linear combination of a Gaussian variable and the gradient  $d\bar{h}_0$ 's coordinate random variable. Finally,  $Z^{\bar{x}_1} = \phi(Z^{\bar{h}_1})$  and the logit is  $f_1 = \frac{1}{n} \sum_{\alpha=1}^n (nV_1)_{\alpha} \bar{x}_{1\alpha} \rightarrow \hat{f}_1 \stackrel{\text{def}}{=} \mathbb{E} Z^{nV_1} Z^{\bar{x}_1} = \mathbb{E} Z^{nV_0} Z^{\bar{x}_1} - \mathring{\chi}_0 \mathbb{E} Z^{\bar{x}_0} Z^{\bar{x}_1}$ .

Second Backward Pass Everything proceeds just like in the 1-hidden-layer case33 except for the computation of

$$dx_1 = \widetilde{W} d\bar{h}_1 - \Delta W_1^\top d\bar{h}_1 = \widetilde{W} d\bar{h}_1 - \chi_0 x_0 \frac{d\bar{h}_0^\top d\bar{h}_1}{n}.$$

Like in the computation of  $\bar{h}_1$  in Eq. (23),  $\frac{d\bar{h}_0^\top d\bar{h}_1}{n} \rightarrow \mathbb{E} Z^{d\bar{h}_0} Z^{d\bar{h}_1}$  and  $\widetilde{W} d\bar{h}_1$  is roughly Gaussian (and correlated with  $\widetilde{W} d\bar{h}_0$  in the natural way). But again, for this Gaussian intuition to be correct, it is crucial that we use  $\widetilde{W}$  here instead of  $W^\top$ , or else  $d\bar{x}_1$  (and thus  $d\bar{h}_1$ ) is strongly correlated with  $W^\top$  (through  $\bar{x}_0 = \phi(Wx_0)$  inside  $n\Delta V_1 = -\chi_0 \bar{x}_0^\top$ ).

In any case, we have

<span id="page-17-3"></span>
$$Z^{dx_1} = Z^{\widetilde{W}d\bar{h}_1} - cZ^{x_0}, \quad \text{where} \quad c = \hat{\chi}_0 \mathbb{E} Z^{d\bar{h}_0} Z^{d\bar{h}_1},$$
is a sum of Gaussian  $Z^{\widetilde{W}d\bar{h}_1}$  and a multiple of  $Z^{x_0}$ . Then weights are updated according to Eq. (22).

***th Iteration*** For general  $t$ , we always have (true in normal SGD as well)

$$\Delta W_t = -\frac{1}{n} \sum_{s=0}^{t-1} \chi_s d\bar{h}_s x_s^\top$$

so that in the forward pass

$$\bar{h}_t = Wx_t + \Delta W_t x_t = Wx_t - \sum_{s=0}^{t-1} \chi_s d\bar{h}_s \frac{x_s^\top x_t}{n} \quad (24)$$
Z h¯t def = Z W xt − Xt−1 ˚χsZ dh¯s EZ xsZ xt .

Here  $Z^{Wx_t}$  is Gaussian with covariance  $\text{Cov}(Z^{Wx_t}, Z^{Wx_s}) = \mathbb{E} Z^{x_t} Z^{x_s}$  for any  $s$ . This means that  $Z^{\bar{h}_t}$  and  $Z^{\bar{h}_s}$  are correlated through  $Z^{Wx_t}, Z^{Wx_s}$  (but also through  $Z^{d\bar{h}_r}, r \leq \min(t, s)$ ). Likewise, in the backward pass,

$$dx_t = \widetilde{W} d\bar{h}_t - \Delta W^\top d\bar{h}_t = \widetilde{W} d\bar{h}_t - \sum_s ^{t-1} \chi_s x_s \frac{d\bar{h}_s^\top d\bar{h}_t}{n}$$

Z dxt def = Z W d f h¯t − Xt−1 ˚χsZ xs EZ dh¯sZ dh¯t

<span id="page-17-0"></span>

<sup>32</sup>Recall they abbreviate  $h_1(\xi_1)$  and  $x_1(\xi_1)$ 

<span id="page-17-1"></span>

33dx¯1 = nV > 1 , dh¯1 = dx¯1 φ 0 (h¯1), dh1 = dx1 φ 0 (h1)

<!-- page 19 -->

Here,  $Z^{\widetilde{W}d\bar{h}_t}$  is Gaussian with covariance  $\text{Cov}(Z^{\widetilde{W}d\bar{h}_t}, Z^{\widetilde{W}d\bar{h}_s}) = \mathbb{E} Z^{d\bar{h}_t} Z^{d\bar{h}_s}$  for any  $s$ . Thus,  $Z^{dx_t}$  and  $Z^{dx_s}$  are correlated through  $Z^{\widetilde{W}d\bar{h}_t}, Z^{\widetilde{W}d\bar{h}_s}$  (but also through  $Z^{x_r}, r \leq \min(t, s)$ ). Again, the Gaussianity of  $Z^{Wx_t}$  and  $Z^{\widetilde{W}d\bar{h}_t}$  depend crucially on the fact that we use  $\widetilde{W}$  instead of  $W^\top$  in backpropagation.

Other parts of the forward and backward propagations are similar to before. Our reasoning can be formalized via Tensor Programs to prove the following

<span id="page-18-2"></span>**Theorem 6.3.** *Consider a 2-hidden-layer MLP in  $\mu$ P with partially decoupled backpropagation as in Eq. (20) and any training routine with learning rate 1. Suppose  $\phi'$  is pseudo-Lipschitz.<sup>34</sup> As  $n \rightarrow \infty$ , for every input  $\xi$ ,*

$$f_t(\xi) \xrightarrow{\text{a.s.}} \mathring{f}_t(\xi), \quad \text{where } \mathring{f}_t(\xi) \text{ is defined as follows:}$$

(forward pass)

$$\begin{aligned} \mathring{f}_t(\xi) &\stackrel{def}{=} \mathbb{E} Z^{nV_t} Z^{\bar{x}_t}(\xi), \quad Z^{\bar{x}_t}(\xi) \stackrel{def}{=} \phi(Z^{\bar{h}_t}(\xi)), \quad Z^{x_t}(\xi) \stackrel{def}{=} \phi(Z^{h_t}(\xi)), \quad Z^{h_t}(\xi) \stackrel{def}{=} \xi Z^{U_t} \\ Z^{\bar{h}_t}(\xi) &\stackrel{def}{=} Z^{Wx_t}(\xi) - \sum_{s=0}^{t-1} \mathring{\chi}_s Z^{d\bar{h}_s} \mathbb{E} Z^{x_s} Z^{x_t}(\xi) \end{aligned} \quad (25)$$

$$\{Z^{Wx_t(\xi)}\}_{\xi,t} \text{ centered, jointly Gaussian with } \text{Cov}(Z^{Wx_t(\xi)}, Z^{Wx_s(\xi)}) = \mathbb{E} Z^{x_t}(\xi) Z^{x_s(\xi)}$$

(backward pass)

$$\begin{aligned} \chi_t &\stackrel{def}{=} \mathcal{L}'(\mathring{f}_t, y_t), \quad Z^{d\bar{x}_t} \stackrel{def}{=} Z^{nV_t}, \quad Z^{d\bar{h}_t} \stackrel{def}{=} \phi'(Z^{\bar{h}_t}) Z^{d\bar{x}_t} \quad Z^{dh_t} \stackrel{def}{=} \phi'(Z^{h_t}) Z^{dx_t} \\ Z^{dx_t} &\stackrel{def}{=} Z^{\widetilde{W}d\bar{h}_t} - \sum_{s=0}^{t-1} \mathring{\chi}_s Z^{x_s} \mathbb{E} Z^{d\bar{h}_s} Z^{d\bar{h}_t} \end{aligned} \quad (26)$$

$$\{Z^{\widetilde{W}d\bar{h}_t}\}_t \text{ centered, jointly Gaussian with } \text{Cov}(Z^{\widetilde{W}d\bar{h}_t}, Z^{\widetilde{W}d\bar{h}_s}) = \mathbb{E} Z^{d\bar{h}_t} Z^{d\bar{h}_s}$$

( $U, V$  updates)

$$Z^{nV_{t+1}} \stackrel{def}{=} Z^{nV_t} - \mathring{\chi}_t Z^{\bar{x}_t} \quad Z^{U_{t+1}} \stackrel{def}{=} Z^{U_t} - \mathring{\chi}_t \xi_t Z^{dh_t}$$

with  $Z^{U_0}$  and  $Z^{nV_0}$  being independent standard Gaussians as initial conditions, and by definition,  $\{Z^{Wx_t(\xi)}\}_{\xi,t}, \{Z^{\widetilde{W}d\bar{h}_t}\}_t, Z^{U_0}$ , and  $Z^{nV_0}$  are mutually independent sets of random variables. Here, if  $h_t$  appears without argument, it means  $h_t(\xi_t)$ ; likewise for  $\bar{h}_t, x_t, \bar{x}_t, d\hbar_t, d\bar{h}_t, dx_t, d\bar{x}_t, \mathring{f}_t$ .

<span id="page-18-0"></span>

### 6.3 2-Hidden-Layer MLP: Normal SGD

Finally, we dicuss normal SGD for 2-hidden-layer MLP, i.e. in backprop we compute

$$dx_t = W_t^\top d\bar{h}_t = (W^\top + \Delta W^\top) d\bar{h}_t.$$

The first forward and backward passes are essentially the same as in the last section. However, as mentioned there, in the second forward pass,  $Wx_1$  (a part of  $\bar{h}_1 = Wx_1 + \Delta W_1 x_1$ ) will no longer be approximately Gaussian because of the correlation between  $x_1$  and  $W$ . Let's first get some intuition for why this is before stating the infinite-width limit formally.

**Warmup:**  $\phi = \text{id}$  First, as warmup, suppose  $\phi = \text{id}$ . In this case,  $Wx_1$  will actually still be Gaussian, but its variance will be different than what's predicted in the previous section. To lighten notation, we write  $x = x_1$  in this section. Then unwinding the definition of  $x$ , we have

$$x = h + aW^\top z$$

where we abbreviated  $h = \xi_1 U_0, z = d\bar{h}_0, a = -\chi_0 \xi_0 \xi_1$ . Then  $Wx$  has coordinates

$$(Wx)_\alpha = (Wh)_\alpha + a(WW^\top z)_\alpha.$$

As derived in the first forward pass in [Section 6.2](#),  $(Wh)_\alpha$  is approximately Gaussian (particularly because  $W, U_0$  are independent). This is true for  $(WW^\top z)_\alpha$  as well here because we assumed  $\phi = \text{id}$ , but not true generally. Indeed,

$$(WW^\top z)_\alpha = \sum_{\beta, \gamma} W_{\alpha\beta} W_{\gamma\beta} z_\gamma = z_\alpha \sum_{\beta} (W_{\alpha\beta})^2 + \sum_{\beta} \sum_{\gamma \neq \alpha} W_{\alpha\beta} W_{\gamma\beta} z_\gamma.$$

<span id="page-18-1"></span>

<sup>34</sup>This roughly means that  $\phi'$  has a polynomially bounded weak derivative; see [Definition F.3](#).

<!-- page 20 -->

We will soon see the derivations of [Section 6.2](#) correspond to ignoring the first term: In the second term, there are  $n$  summands of the form  $\sum_{\gamma \neq \alpha} W_{\alpha\beta} W_{\gamma\beta} z_{\gamma}$  that are approximately iid with variance  $\approx \|z\|^2/n^2$ . Thus, the second term itself, by a Central Limit heuristic, should converge to  $\mathcal{N}(0, \lim_{n \rightarrow \infty} \|z\|^2/n)$ . On the other hand, the first term  $z_{\alpha} \sum_{\beta} (W_{\alpha\beta})^2 \rightarrow z_{\alpha}$  by Law of Large Numbers. Tying it all together,  $(W_x)_{\alpha}$  is a linear combination of two Gaussian terms  $(Wh)_{\alpha}$  and  $\sum_{\beta} \sum_{\gamma \neq \alpha} W_{\alpha\beta} W_{\gamma\beta} z_{\gamma}$ , as well as as  $z_{\alpha}$  (which is Gaussian in the case of  $\phi = \text{id}$ , but not generally). Note that, if we did  $(W\widetilde{W}z)_{\alpha}$  instead of  $(WW^{\top}z)_{\alpha}$ , as in the last section, then the same analysis would show the first term is  $z_{\alpha} \sum_{\beta} W_{\alpha\beta} \widetilde{W}_{\beta\alpha} \rightarrow 0$ , while the second term converge in distribution to the same Gaussian. Thus, the effect of decoupling in [Section 6.2](#) is killing the copy of  $z$  in  $(W_x)_{\alpha}$ . We can summarize our derivation here in terms of  $Z$ :

<span id="page-19-4"></span><span id="page-19-1"></span><span id="page-19-0"></span>For  $\phi = \text{id}: \quad Z^{Wx} \stackrel{\text{def}}{=} Z^{Wh} + aZ^{WW^\top z} = Z^{Wh} + a(\hat{Z}^{WW^\top z} + Z^z), \quad (27)$   
where  $\hat{Z}^{WW^\top z} \stackrel{\text{def}}{=} \mathcal{N}(0, \mathbb{E}(Z^z)^2).$ 

<span id="page-19-3"></span>Note the Central Limit heuristic in the derivation of  $\hat{Z}^{WW^\top z}$  also shows  $\hat{Z}^{WW^\top z}$  is jointly Gaussian with  $Z^{Wh}$  with  $\text{Cov}(\hat{Z}^{WW^\top z}, Z^{Wh}) = \mathbb{E} Z^{W^\top z} Z^h$ . So, to put [Eq. \(27\)](#) in a form more suggestive of the general case, we will write

$$Z^{Wx} = \hat{Z}^{Wx} + aZ^z, \quad \text{where} \quad \hat{Z}^{Wx} = Z^{Wh} + a\hat{Z}^{WW^\top z} \stackrel{d}{=} \mathcal{N}(0, \mathbb{E}(Z^x)^2). \quad (28)$$
**General  $\phi$**  Unwinding the definition of  $x$ , we have

$$x = \phi(h + aW^\top z \odot \phi'(h_0)). \quad (29)$$
By Taylor-expanding  $\phi$ , we can apply a similar (though more tedious) argument as above to derive

$$Z^{Wx} = \hat{Z}^{Wx} + cZ^z \quad (30)$$
where  $c = a \mathbb{E} \phi'(Z^{h_1}) \phi'(Z^{h_0})$  and  $\hat{Z}^{Wx} \stackrel{\text{def}}{=} \mathcal{N}(0, \mathbb{E}(Z^x)^2)$ . In the case of  $\phi = \text{id}$ ,  $c$  reduces to  $c$  as above, recovering **Eq. (28)**. For general  $\phi$ , we can immediately see that  $Z^{Wx}$  is not Gaussian because  $Z^z = Z^{d\bar{x}_0} \phi'(Z^{\bar{h}_0})$  is not. In the Tensor Programs framework formalized in [Section 7](#),  $cZ^z$  is denoted  $\hat{Z}^{Wx}$ .

Similarly, coordinates distribution of  $dx_1 = W_1^\top d\bar{h}_1$  will also change in the backward pass.

<span id="page-19-5"></span>**General  $t$**  For general  $t$ , we obtain dynamical equations in  $Z$  identical to those in [Theorem 6.3](#) except that [Eq. \(25\)](#) and [Eq. \(26\)](#) need to be modified. We state the general result below.

**Theorem 6.4.** *Consider a 2-hidden-layer MLP in  $\mu P$  and any training routine with learning rate 1. Suppose  $\phi'$  is pseudo-Lipschitz.<sup>35</sup> As  $n \rightarrow \infty$ , for every input  $\xi$ ,  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  where  $\hat{f}_t(\xi)$  is defined the same way as in [Theorem 6.3](#) except that [Eq. \(25\)](#) should be replaced with with*

$$Z^{\bar{h}_t(\xi)} \stackrel{\text{def}}{=} \hat{Z}^{W x_t(\xi)} + \dot{Z}^{W x_t(\xi)} - \sum_{s=0}^{t-1} \hat{\chi}_s Z^{d\bar{h}_s} \mathbb{E} Z^{x_s} Z^{x_t(\xi)} \{ \hat{Z}^{W x_t(\xi)} \}_{\xi,t} \text{ centered, jointly Gaussian with } \text{Cov}(\hat{Z}^{W x_t(\xi)}, \hat{Z}^{W x_s(\xi)}) = \mathbb{E} Z^{x_t(\xi)} Z^{x_s(\xi)}$$

and Eq. (26) should be replaced with

Z dxt def = ZˆW >dh¯t + Z˙ W >dh¯t − Xt−1 ˚χsZ xs EZ dh¯sZ dh¯t

 $\{\hat{Z}^{W^\top d\bar{h}_t}\}_t$  centered, jointly Gaussian with  $\text{Cov}(\hat{Z}^{W^\top d\bar{h}_t}, \hat{Z}^{W^\top d\bar{h}_s}) = \mathbb{E} Z^d \bar{h}_t Z^d \bar{h}_s$ .  
 Like in [Theorem 6.3](#), by definition,  $\{\hat{Z}^{W_x t}(\xi)\}_{\xi, t}, \{\hat{Z}^{W^\top d\bar{h}_t}\}_t, Z^{U_0}$ , and  $Z^{nV_0}$  are mutually independent sets of random variables.

<span id="page-19-2"></span>

<sup>35</sup>This roughly means that  $\phi'$  has a polynomially bounded weak derivative; see [Definition F.3](#).

<!-- page 21 -->

Here,  $\dot{Z}^{W x_t(\xi)} \stackrel{\text{def}}{=} \sum_{r=0}^{t-1} \theta_r Z^{d \bar{h}_r}$  where  $\theta_r$  is calculated like so:  $Z^{x_t(\xi)}$  by definition is constructed as

$$Z^{x_t(\xi)} = \Phi(\hat{Z}^{W^\top d \bar{h}_0}, \dots, \hat{Z}^{W^\top d \bar{h}_{t-1}}, Z^{U_0})$$
for some function<sup>36</sup>  $\Phi: \mathbb{R}^{t+1} \rightarrow \mathbb{R}$ . Then

$$\theta_r \stackrel{\text{def}}{=} \mathbb{E} \partial \Phi(\hat{Z}^{W^\top d\bar{h}_0}, \dots, \hat{Z}^{W^\top d\bar{h}_{t-1}}, Z^{U_0}) / \partial \hat{Z}^{W^\top d\bar{h}_r}.$$
*Likewise,  $\dot{Z}^{W^\top d\bar{h}_t} \stackrel{\text{def}}{=} \sum_{r=0}^{t-1} \theta_r Z^{x_r}$  where  $\theta_r$  is calculated as follows:  $Z^{d\bar{h}_t}$  by definition is constructed as*

$$Z^{d\bar{h}_t} = \Psi(\hat{Z}^{W{x_0}}, \dots, \hat{Z}^{W{x_{t-1}}}, Z^{V_0})$$
*for some function<sup>36</sup>  $\Psi: \mathbb{R}^{t+1} \rightarrow \mathbb{R}$ . Then*

$$\theta_r \stackrel{\text{def}}{=} \mathbb{E} \partial \Psi(\hat{Z}^{Wx_0}, \dots, \hat{Z}^{Wx_{t-1}}, Z^{V_0}) / \partial \hat{Z}^{Wx_r}.$$

For example, generalizing Eq. (29), for any input ξ, we have

$$Z^{x_1(\xi)} = \Phi(Z^{W^\top d\bar{h}_0}, Z^{U_0}), \quad \text{where} \quad \Phi(z, u) \stackrel{\text{def}}{=} \phi(\xi u - \mathring{\chi}_0 \xi_0 \xi \phi'(\xi_0 u) z).$$

Then  $\theta_0 = \mathbb{E} \partial_z \Phi(Z^{W^{dn}a_0}, Z^{U_0}) = -\check{\chi}_0 \xi_0 \xi \mathbb{E} \phi'(Z^{n_1(\xi)}) \phi'(Z^{n_0})$ , which specializes to  $c$  in Eq. (30). Altogether,  $\dot{Z}^{Wx_t}(\xi) = -\check{\chi}_0 \xi_0 \xi Z^{dh_0} \mathbb{E} \phi'(Z^{h_1(\xi)}) \phi'(Z^{h_0})$ .

Note that  $\dot{Z}^{Wx_t}$  here does not equal  $Z^{Wx_t}$  in Eq. (25) in general, because the covariance  $\text{Cov}(\dot{Z}^{Wx_t}, \dot{Z}^{XW_s}) = \mathbb{E} Z^{x_t} Z^{x_s}$  is affected by the presence of  $\dot{Z}^{Wx_r}$  for all  $r \leq \max(s, t)$ .

## 6.4 MLP of Arbitrary Depth

The µP limit of deeper MLPs can be derived along similar logic; see Appendices H.3 to H.5 for a rigorous treatment within the Tensor Programs framework, which also covers all stable abcparametrizations.

What happens in other feature learning parametrizations If we are in the feature learning regime, then any Wl that is not maximally updated (Definition 5.2) will be effectively fixed (to its initialized value) in the infinite-width limit (i.e. no learning occurs).

<span id="page-20-0"></span>

## 6.5 Summary of Main Intuitions for Deriving the µP Limit

**Law of Large Numbers** Any vector  $z$  has roughly iid coordinates given by  $Z^z$ . For any two vectors  $z, z' \in \mathbb{R}^n$ ,  $\frac{1}{n} \sum_{\alpha=1}^n z_\alpha z'_\alpha \rightarrow \mathbb{E} Z^z Z^{z'}$ .

1. 1. This is all we needed to derive the 1-hidden-layer dynamics of [Section 6.1](#), since all the matrices there are size- $n$  vectors.
2. 2. In [Sections 6.2](#) and [6.3](#), this is also used in calculating the limit of  $\Delta W_t x_t$ .

**Central Limit** If the underlying computation graph never involves the transpose  $W^\top$  of a  $n \times n$  Gaussian matrix  $W$  in a matrix multiplication, then  $Wz$  is roughly iid Gaussian with coordinate  $Z^{Wz} \stackrel{d}{=} \mathcal{N}(0, \mathbb{E}(Z^z)^2)$  (if  $W_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ )

1. 1. This along with the last intuition are all we used to derive the 2-hidden-layer decoupled dynamics of [Section 6.2](#), where  $W$  is the middle layer weight matrix.

 **$(W, W^\top)$  Correlation** If  $W^\top$  is involved, then  $Wz$  has coordinates distributed like random variable  $\hat{Z}^{Wz} + \dot{Z}^{Wz}$  where  $\hat{Z}^{Wz}$  is the Gaussian obtained by pretending  $W$  is independent from  $W^\top$ , and  $\dot{Z}^{Wz}$  results from the correlation between  $W$  and  $W^\top$ .  $\dot{Z}^{Wz}$  is purely a linear combination of  $Z^{z'}$  for previously defined vectors  $z'$  such that  $z$  depends on  $W^\top z'$ .

1. 1. All three intuitions above are needed to derive the 2-hidden-layer dynamics of normal SGD ([Section 6.3](#)), where  $W^\top$  is used in backpropagation.
2. 2. The calculation of  $\dot{Z}^{Wx}$  is quite intricate, which is why we first discussed decoupled SGD in [Section 6.2](#), which doesn't need  $\dot{Z}^{Wx}$  calculation, before discussing normal SGD in [Section 6.3](#).

36that may depend on various scalars such as ˚χs, EZ xsZ xs0 (ξ) , and EZ dh¯sZ dh¯ s0

<!-- page 22 -->

<span id="page-21-1"></span>![](TENSOR_PROGRAMS_IV_FEATURE_LEARNING_IN_INFINITE-WIDTH_NEURAL_NETWORKS_images/_page_21_Diagram_0.jpeg)

**Figure 3: Graphical overview of the Tensor Programs framework.** For the Master Theorem, we illustrate [Theorem 7.4\(2\)](#) since [Theorem 7.4\(1\)](#) is a corollary of [Theorem 7.4\(2\)](#) for a larger program.

<span id="page-21-0"></span>

## 7 Tensor Programs Framework

While the previous section demonstrates the intuition of how to derive the  $\mu$ P limit, it also lays bare 1) the increasing complexity of a manual derivation as the training goes on, as well as 2) the mounting uncertainty for whether the intuition still holds after many steps of SGD. This is a perfect call for the Tensor Programs framework, which automates (and makes rigorous) the limit derivation for any “computation graph” — including the computation graph underlying SGD. Here we review this framework (developed in Yang [49, 50, 51, 52]) in the context of  $\mu$ P limit. [Fig. 3](#) graphically overviews the content of this section.

<span id="page-21-2"></span>As seen abundantly in [Section 6](#), the computation underlying SGD can be expressed purely via three instructions: matrix multiplication (by a Gaussian matrix, e.g.  $W_0 x_0$ ), coordinatewise nonlinearities (e.g.  $\phi$ ), and taking coordinatewise average (e.g.  $\frac{1}{n} \sum_{\alpha=1}^n (nV_1)_\alpha x_{1\alpha}$ ). In deriving the  $\mu$ P SGD limit, we focused mostly on keeping track of  $\mathbb{R}^n$  vectors (e.g.  $\bar{x}_t$  or  $dh_t$ ), but importantly we also computed scalars  $f_t$  and  $\chi_t$  by (what amounts to) taking coordinatewise average (e.g.  $f_1 = \frac{1}{n} \sum_{\alpha=1}^n (nV_1)_\alpha x_{1\alpha}$ ). We implicitly compute scalars as well inside  $\Delta W_t x_t$ . This motivates the following notion of a *program*, which can be thought of as a low-level symbolic representation of a computation graph common in deep learning (e.g. underlying Tensorflow and Pytorch).

<!-- page 23 -->

Definition 7.1. A Tensor Program37 is a sequence of R n-vectors and R-scalars inductively generated via one of the following ways from an initial set C of random scalars, V of random R n vectors, and a set W of random R n×n matrices (which will be sampled with iid Gaussian entries in Setup 7.2)

<span id="page-22-8"></span>**MatMul** Given  $W \in \mathbb{R}^{n \times n}$  and  $x \in \mathbb{R}^n$ , we can generate  $Wx \in \mathbb{R}^n$  or  $W^\top x \in \mathbb{R}^n$ 

<span id="page-22-2"></span>**Nonlin** Given  $\phi: \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$ , previous scalars  $\theta_1, \dots, \theta_l \in \mathbb{R}$  and vectors  $x^1, \dots, x^k \in \mathbb{R}^n$ , we can generate a new vector

$$\phi(x^1, \dots, x^k; \theta_1, \dots, \theta_l) \in \mathbb{R}^n$$
where  $\phi(-; \theta_1, \dots, \theta_l)$  applies coordinatewise to each “ $\alpha$ -slice”  $(x_\alpha^1, \dots, x_\alpha^k)$ .

<span id="page-22-3"></span>Moment Given same setup as above, we can also generate a new scalar

$$\frac{1}{n} \sum_{\alpha=1}^n \phi(x_\alpha^1, \dots, x_\alpha^k; \theta_1, \dots, \theta_l) \in \mathbb{R}.$$

**Explanation of Definition 7.1** The vectors mentioned in Definition 7.1 are exemplified by  $h_t, x_t, dh_t, dx_t$  in Section 6. The scalars mentioned are exemplified by  $f_t, \chi_t$  as well as e.g.  $x_s^\top x_t/n$  inside the calculating of  $h_t$  (Eq. (24)). The  $\theta_i$ s in [Nonlin](#) and [Moment](#) rules may appear cryptic at first. These scalars are not needed in the first forward and backward passes. But in the second forward pass, for example for the 1-hidden-layer MLP (Section 6.1),  $x_1 = \phi(h_1) = \phi(\xi_1 U_0 - \chi_0 \xi_1 \xi_0 n V_0 \phi'(h_0))$  depends on the scalar  $\chi_0, \xi_0, \xi_1$ , and can be written in the form of [Nonlin](#) as  $\phi(U_0, nV_0, h_0; \chi_0)$  for some  $\phi$  appropriately defined.

The *initial set of scalars*  $\mathcal{C}$  is the training sequence  $\{\xi_t, y_t\}_t$  for all three examples of [Section 6](#). In our 2-hidden-layer MLP examples, the *initial set of matrices*  $\mathcal{W}$  is  $\{W\}$  ([Section 6.3](#)) or  $\{W, \widetilde{W}\}$  ([Section 6.2](#)), i.e. the random  $\mathbb{R}^{n \times n}$  Gaussian matrices. On the other hand, in the 1-hidden-layer MLP example ([Section 6.1](#)),  $\mathcal{W}$  is empty. The *initial set of vectors*  $\mathcal{V}$  in all three examples are  $\mathcal{V} = \{U_0, nV_0\}$ .<sup>3839</sup> Notice how the vectors of these  $\mathcal{V}$  are sampled with iid standard Gaussian coordinates. We formalize a more general setup for arbitrary Tensor Programs:

<span id="page-22-1"></span>**Setup 7.2.** 1) For each initial  $W \in \mathcal{W}$ , we sample iid  $W_{\alpha\beta} \sim \mathcal{N}(0, \sigma_W^2/n)$  for some variance  $\sigma_W^2$  associated to  $W$ , independent of other  $W' \in \mathcal{W}$ ; 2) for some multivariate Gaussian  $Z^\mathcal{V} = \{Z^h : h \in \mathcal{V}\} \in \mathbb{R}^\mathcal{V}$ , we sample the initial set of vectors  $\mathcal{V}$  like  $\{h_\alpha : h \in \mathcal{V}\} \sim Z^\mathcal{V}$  iid for each  $\alpha \in [n]$ . 3) For each initial scalar  $\theta \in \mathcal{C}$ , we require  $\theta \xrightarrow{\text{a.s.}} \hat{\theta}$  for some deterministic  $\hat{\theta} \in \mathbb{R}$ .

In all of our examples, we took  $\sigma_W^2 = 1$  for simplicity, but [Setup 7.2](#) allows for other initializations (e.g. a typical initialization for relu networks is  $\sigma_W^2 = 2$ ); additionally,  $Z^h, h \in \mathcal{V}$ , are all standard Gaussians, independent from one another, since  $U_0, nV_0$  are sampled this way; and our initial scalars  $\{\xi_t, y_t\}_t$  are fixed with  $n$ , so they are their own limits.<sup>40</sup>

**What Does a Tensor Program Vector Look Like?** Recall that we represented the coordinate distribution of each vector  $h$  with a random variable  $Z^h$  in [Section 6](#) and kept track of how different  $Z_s$  are correlated with each other. We also calculated scalar limits like  $f_t \rightarrow \hat{f}_t, \chi_t \rightarrow \hat{\chi}_t$ . These calculations led to a set of formulas for the  $\mu$ P limit (e.g. [Theorems 6.1, 6.3 and 6.4](#)). We can also construct such  $Z^h$  and  $\hat{\theta}$  for vectors  $h$  and scalars  $\theta$  in any Tensor Program. They intuitively capture the coordinate distribution of vector  $h$  and the deterministic limit of  $\theta$ . The following definition formally defines  $Z^h$  and  $\hat{\theta}$ , but the connection between  $Z^h$  (resp.  $\hat{\theta}$ ) and the coordinates of  $h$  (resp.  $\hat{\theta}$ ) is not made rigorously until [Theorem 7.4](#) later. The [ZMatMul](#) rule below perhaps asks for some discussion, and we shall do so after the definition.

<span id="page-22-7"></span><span id="page-22-0"></span>37What we refer to as Tensor Program is the same as NETSOR> + in Yang [52]; we will not talk about other languages (like NETSOR>) so this should not cause any confusion

<span id="page-22-5"></span><span id="page-22-4"></span>

<sup>38</sup> Here we write  $nV_0$  instead of  $V_0$  because we want all vectors to have  $\Theta(1)$  coordinates; see [Setup 7.2](#).

<span id="page-22-6"></span>

<sup>39</sup>In **Section 6** we assumed input dimension is 1. In general, each column of  $U_0$  would be a separate initial vector. Likewise, if the output dimension is greater than 1, then each row of  $V_0$  would be a separate initial vector.

<sup>40</sup>Since  $\{\xi_t, y_t\}_t$  are fixed with  $n$ , we can WLOG absorb them into any nonlinearities in **Nonlin** that they are involved in, and set  $\mathcal{C} = \emptyset$ . But, in kernel regime or nonmaximal feature learning parametrization, we usually have initial scalars, such as  $n^{-2a_L + 1 - c}$ , that tend to 0 with  $n$ ; see **Appendix H.4**.

<!-- page 24 -->

**Definition 7.3** ( $Z^h$  and  $\hat{\theta}$ ). Given a Tensor Program, we recursively define  $Z^h$  for each vector  $h$  and  $\hat{\theta}$  for each scalar  $\theta$  as follows.

**ZInit** If  $h \in \mathcal{V}$ , then  $Z^h$  is defined as in [Setup 7.2](#). We also set  $\hat{Z}^h \stackrel{\text{def}}{=} Z^h$  and  $\dot{Z}^h \stackrel{\text{def}}{=} 0$ .

**ZNonlin<sup>+</sup>** Given  $\phi: \mathbb{R}^k \times \mathbb{R}^l \rightarrow \mathbb{R}$ , previous scalars  $\theta_1, \dots, \theta_l \in \mathbb{R}$  and vectors  $x^1, \dots, x^k \in \mathbb{R}^n$ , we have

$$Z^{\phi(x^1, \dots, x^k; \theta_1, \dots, \theta_l)} \stackrel{\text{def}}{=} \phi(Z^{x^1}, \dots, Z^{x^k}; \hat{\theta}_1, \dots, \hat{\theta}_l).$$
**ZMoment** Given same setup as above and scalar  $\theta = \frac{1}{n} \sum_{\alpha=1}^n \phi(x_\alpha^1, \dots, x_\alpha^k; \theta_1, \dots, \theta_l)$ , then

$$\hat{\theta} \stackrel{\text{def}}{=} \mathbb{E} \phi(Z^{x^1}, \dots, Z^{x^k}; \hat{\theta}_1, \dots, \hat{\theta}_l).$$
Here  $\hat{\theta}_1, \dots, \hat{\theta}_l$  are deterministic, so the expectation is taken over  $Z^{x^1}, \dots, Z^{x^k}$ .

<span id="page-23-1"></span><span id="page-23-0"></span>**ZMatMul**  $Z^{Wx} \stackrel{\text{def}}{=} \hat{Z}^{Wx} + \hat{Z}^{Wx}$  for every matrix  $W$  (with  $\mathcal{N}(0, \sigma_W^2/n)$  entries) and vector  $x$ , where  
**ZHat**  $\hat{Z}^{Wx}$  is a Gaussian variable with zero mean. Let  $\mathcal{V}_W$  denote the set of all vectors in the program of the form  $Wy$  for some  $y$ . Then  $\{\hat{Z}^{Wy} : Wy \in \mathcal{V}_W\}$  is defined to be jointly Gaussian with zero mean and covariance

$$\text{Cov} \left( \hat{Z}^{Wx}, \hat{Z}^{Wy} \right) \stackrel{\text{def}}{=} \sigma_W^2 \mathbb{E} Z^x Z^y, \quad \text{for any } Wx, Wy \in \mathcal{V}_W.$$
Furthermore,  $\{\hat{Z}^{Wy} : Wy \in \mathcal{V}_W\}$  is mutually independent from  $\{\hat{Z}^v : v \in \mathcal{V} \cup \bigcup_{\bar{W} \neq W} \mathcal{V}_{\bar{W}}\}$ , where  $\bar{W}$  ranges over  $\mathcal{W} \cup \{A^\top : A \in \mathcal{W}\}$ .

<span id="page-23-2"></span>ZDot We can always unwind  $Z^x = \Phi(\cdots)$ , for some arguments  $(\cdots) = (\{\hat{Z}^{W^\top y^i}\}_{i=1}^k, \{\hat{Z}^{z^i}\}_{i=1}^j; \{\hat{\theta}_i\}_{i=1}^l$ ,  $z^i \notin \mathcal{V}_{W^\top}$  (where  $\mathcal{V}_{W^\top}$  is defined in ZHat), and deterministic function  $\Phi: \mathbb{R}^{k+j+l} \rightarrow \mathbb{R}$ . Define  $\partial Z^x / \partial \hat{Z}^{W^\top y^i} \stackrel{\text{def}}{=} \partial_i \Phi(\cdots)$ . Then we set

$$\dot{Z}^{Wx} \stackrel{\text{def}}{=} \sigma_W^2 \sum_{i=1}^k Z^{y^i} \mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y^i}}, \quad (31)$$
There is some nuance in this definition, so see Remark F.1 and F.2.

**Explanation of Definition 7.3** Nonlin and Moment should appear only natural. However, we pause to digest the meaning of ZMatMul by relating back to our examples in Section 6. First notice that  $\hat{Z}^{Wx} = 0$  if  $W^\top$  is not used in the program, so that  $Z^{Wx} = \hat{Z}^{Wx}$ . This is the case in Section 6.2, where  $\tilde{W}$  is used in backprop instead of  $W^\top$ . There (in Eq. (25)),  $Z^{Wx_t}$  is Gaussian with covariance  $\text{Cov}(Z^{Wx_t}, Z^{Wx_s}) = \mathbb{E} Z^{x_t} Z^{x_s}$  for any  $s$ , consistent with ZHat. In Section 6.3, however,  $\hat{Z}^{Wx} \neq 0$  in general. The ZDot rule is a direct generalization of the calculation of  $\hat{Z}$  in Theorem 6.4.

 $\dot{Z}^{Wx_t}$  and  $\dot{Z}^{W^\top d\hat{h}_t}$  of **Section 6.3** for general  $t$  will all be nonzero but have no easy expression. Here we seek to convey the complexity of computing them; this is optional reading for the first time reader. To calculate  $\dot{Z}^{Wx_t}$  ( $\dot{Z}^{W^\top d\hat{h}_t}$  is similar), we need to express  $Z^{x_t}$  as a function of purely  $\dot{Z}^{W^\top d\hat{h}_s}$ ,  $s < t$ , and  $Z^{U_0} = \dot{Z}^{U_0}$ . Then we symbolically differentiate  $Z^{x_t}$  by  $\dot{Z}^{W^\top d\hat{h}_s}$  and take expectation to obtain the coefficient of  $Z^{d\hat{h}_s}$  in  $\dot{Z}^{Wx_t}$ . For  $t = 1$  as in the examples in **Section 6.3**, this task is easy because  $\dot{Z}^{W^\top d\hat{h}_0} = \dot{Z}^{dx_0} = Z^{dx_0}$ . But in general, the calculation can balloon quickly. Indeed, note  $Z^{x_t} = \phi(Z^{h^t})$  and

Z ht = ξtZ Ut = ξtZ U0 − ξt Xt−1 ˚χsξsZ dhs = ξtZ U0 − ξt Xt−1 ˚χsξsφ 0 (Z hs )Z dxs .

However, each  $Z^{dx_s}$  is a linear combination of  $Z^{W^\top d\bar{h}_s} = \hat{Z}^{W^\top d\bar{h}_s} + \dot{Z}^{W^\top d\bar{h}_s}$  and  $Z^{x_r}$ ,  $r < s$  (coming from  $\Delta W_t^\top d\bar{h}_s$ ). Each of  $\hat{Z}^{W^\top d\bar{h}_s}$  and  $Z^{x_r}$  then needs to be recursively expanded in terms of  $\hat{Z}$  before we can calculate the symbolic partial derivative  $\partial Z^{x_t} / \partial \hat{Z}^{W^\top d\bar{h}_s}$ .

<!-- page 25 -->

---

**Algorithm 1** Compute the infinite-width limit of an NN in any abc-parametrization and any task
 

1. 1: Write the computation graph underlying training and inference in a Tensor Program (akin to writing low level PyTorch or Tensorflow code).
2. 2: Calculate  $Z^h$  for each vector  $h$  and  $\hat{\theta}$  for each scalar  $\theta$  in the program, according to [Definition 7.3](#).
3. 3: The logits  $f_t(\xi)$  of the neural network at any time  $t$  should be written as a collection of scalars, so  $\hat{f}_t(\xi)$  is calculated in the previous step. For  $t$  being inference time,  $\hat{f}_t(\xi)$  is the output of the infinite-width network after training.

<span id="page-24-2"></span>Master Theorem Finally, we relate the symbolic nature of a Tensor Program given in Definition 7.3 to the analytic limit of its computation, in the following Master Theorem. Pseudo-Lipschitz functions are, roughly speaking, functions whose (weak) derivatives are polynomially bounded. We state the theorem assuming mild regularity conditions (Assumption F.4) that roughly says most nonlinearities in the program should be pseudo-Lipschitz.

<span id="page-24-0"></span>Theorem 7.4 (Tensor Program Master Theorem, c.f. Theorem E.15 of [52]). Fix a Tensor Program initialized accordingly to Setup 7.2. Adopt Assumption F.4. Then

1. For any fixed  $k$  and any pseudo-Lipschitz  $\psi : \mathbb{R}^k \rightarrow \mathbb{R}$ , as  $n \rightarrow \infty$ ,

<span id="page-24-3"></span>
$$\frac{1}{n} \sum_{\alpha=1}^n \psi(h_\alpha^1, \dots, h_\alpha^k) \xrightarrow{\text{a.s.}} \mathbb{E} \psi(Z^{h^1}, \dots, Z^{h^k}), \quad (32)$$

for any vectors h 1 , . . . , hk in the program, where Z h i are as defined in Definition 7.3.

2. Any scalar θ in the program tends to ˚θ almost surely, where ˚θ is as defined in Definition 7.3.

Intuitively, [Theorem 7.4\(1\)](#) says that each “coordinate slice”  $(h_\alpha^1, \dots, h_\alpha^k)$  can be thought of as an iid copy of  $(Z^{h^1}, \dots, Z^{h^k})$ .<sup>41</sup> This intuition is consistent with our heuristic derivation in [Section 6](#), and [Theorem 7.4](#) underlies the proof of [Theorems 6.1, 6.3](#) and [6.4](#). [Theorem 7.4\(2\)](#) allows us to directly obtain the function learned at the end of training: For example, for a 1-hidden-layer MLP, it shows that the network’s output on any input  $\xi$  at time  $t$  converges to  $\hat{f}_t(\xi)$  given in [Theorem 6.1](#).

Algorithm 1 summarizes how to compute the infinite-width limit of any network in any abcparametrization and for any task, using the Tensor Programs framework laid out in this section. It generalizes the manual derivations of Section 6. We carry out Algorithm 1 for MLPs in all of our experiments.

Architectural and algorithmic universality Given that Tensor Programs can express the first forward and backward computation of practically any architecture [49, 51], it should perhaps come as no surprise that they can also express practically any training and inference procedure — or just any computation — involving any such architecture. This includes both feature learning and kernel limits. We leverage this flexibility to derive and compute the µP and kernel limits for metalearning and Word2Vec; see Section 9.

Extensions We focused on programs whose vectors all have the same dimension n here. But it’s easy to generalize to the case where vectors have different dimensions, which corresponds to e.g. when a network’s widths are non-uniform. See [52].

<span id="page-24-4"></span>

## 8

## Computational Considerations

While the TP framework is very general, computing the feature learning limits analytically is inherently computationally intensive aside from special cases like the linear 1-hidden-layer MLP (Corollary 6.2). Here we explain why, so as to motivate our experimental choices below.

<span id="page-24-1"></span>

41This implies an explicit convergence in distribution (see [52]), but this convergence in distribution is strictly weaker than the formulation in Theorem 7.4, which is in general much more useful.

<!-- page 26 -->

**No closed-form formula for evaluating the expectations (e.g. in Eq. (32)) involving general nonlinearities except in special cases** For example, for a 1-hidden-layer MLP (Section 6.1), after 1 step of SGD, the logit is of the form  $\mathbb{E}(Z_1 + b\phi(Z_2))\phi(Z_3 + cZ_1\phi'(Z_2))$  where  $Z_i$ s denote different (correlated) Gaussians (Eq. (17)). While one can still evaluate this via Monte-Carlo, the error will compound quickly with training time. On the other hand, because of the nesting of  $\phi'$  inside  $\phi$ , there is no closed-form formula for this expectation in general.

*Notable Exception:* If the nonlinearity  $\phi$  is polynomial, then the expectation is a polynomial moment of a multivariate Gaussian and can be evaluated analytically, e.g. using Isserlis' theorem from the covariance matrix.

Even with nonlinear polynomial φ, there is exponential computational bottleneck As training time t increases, due to the nesting of φ and φ 0 in the preactivations, the integrand of the expectation, e.g. EZ x¯tZ nVt , will turn out to be a polynomial in Ω(1) Gaussian variables with degree Ω(2t ). The covariance matrix of the Gaussian variables will in general be nontrivial, so evaluating the expectation, e.g. using Isserlis’ theorem, requires super-exponential time. This is because we would need to expand the polynomial integrand into monomials, and there would be Ω(2t ) monomials, each of which require Ω(2t ) time to evaluate using Isserlis’ theorem.

 **$n \times n$  Gaussian matrices** Both points above apply to 1-hidden-layer MLPs. Additional difficulties with deeper networks is caused by the  $n \times n$  initial Gaussian matrix  $W_0^l$ ,  $2 \leq l \leq L$ , in the middle of the network. 1) In general, due to the nonlinearities,  $x_t^{l-1}$  would be linearly independent from  $x_s^{l-1}$  for all  $s < t$ . Therefore, in calculating  $W_t^l x_t^{l-1} = W_0^l x_t^{l-1} + \Delta W_t^l x_t^{l-1}$ , we create a new Gaussian variable  $\hat{Z} W_0^l x_t^{l-1}$  linearly independent from all previous  $\hat{Z} W_0^l x_s^{l-1}$ ,  $s < t$ . This then requires us to compute and store the covariance between them. Thus,  $t$  steps of SGD costs  $\Omega(t^2)$  space and time (not mentioned above). 2) In addition, due to the interaction between  $W_t^l$  in the forward pass and  $W_t^{l\top}$  in the backward pass, there is nonzero  $\hat{Z}$ , as demonstrated in Eq. (30). This  $\hat{Z}$  is generally a linear combination of  $\Omega(t)$  terms, and the coefficients of this combination require evaluation of some expectations that typically run into the exponential bottleneck discussed above.

**Summary** From easiest to hardest in terms of  $\mu$ P limit's computational cost, we have 1) 1-hidden-layer linear networks; 2)  $L$ -hidden-layer linear MLP,  $L \geq 2$ ; 3) nonlinear MLP with polynomial activations; 4) nonlinear MLP with nonpolynomial activations. Nevertheless, 1-hidden-layer linear networks are more than sufficient to demonstrate feature learning in Word2Vec and few-shot learning with MAML, as we show below.

<span id="page-25-0"></span>

## 9 Experiments

In light of the computational difficulties discussed above, we divide our experiments into two groups: 1) Verifying our theory; 2) Scaling up to realistic datasets to demonstrate feature learning. The experiments in group 1 focus on stress-testing our theory in many scenarios to show that it describes empirical phenomena accurately. They will run into the discussed computational difficulties (Section 8), so we cannot train the infinite-width µP networks for very long, but nevertheless long enough to verify the theory. Those in group 2 focus on real datasets (metalearning and Word2Vec) where feature learning is critical, and demonstrate that the GP and NTK limits are inadequate for those tasks. Necessarily, we adopt simpler neural architectures for this purpose so we can scale up.

## 9.1 Verifying the Theory

In Fig. 4, we analytically computed the µP limits derived in Section 6 for quadratic and linear activations, and verified them against finite width networks.

## 9.2 Few-Shot Learning on Omniglot via First Order MAML

In few-shot learning, the model is given only a small number of labeled examples before asking to make predictions on unseen data. Therefore, this tests whether a model contains a good prior that can adapt quickly to the small amount of data at hand.

<!-- page 27 -->

<span id="page-26-0"></span>2 x (x) = loss x (x) = loss

15 18

**Figure 4: Empirical Simulation Agrees with Theory.** We analytically compute the infinite-width  $\mu$ P limit for the three kinds of networks (depth 1, depth 2 decoupled, depth 2) described in [Section 6](#) with either quadratic  $\phi(x) = x^2$  or linear  $\phi(x) = x$  activation. The training set is random  $\xi_t \in \{\pm 1\}, y_t \in \{\pm 1\}$ , so that the deviation of finite width from infinite width losses are accentuated. We compare against finite width  $\mu$ P networks with width 1024 or 4096. For each width, we randomly initialize with 100 different seeds and aggregate the loss curves. The mean across these seeds is plotted as solid curves, and the standard deviation represented by the shade. As discussed in [Section 8](#), nonlinear activation functions and higher depth face computational difficulties exponential with training time. Thus here we only train for a few steps. We observe that the quadratic network converges slower to the limit with width. This is expected since the tail of  $Z^{x_t}$  is fatter for a quadratic activation than a linear activation.

**MAML** In Model Agnostic Meta-Learning (MAML), the model performs few-shot learning by one or more SGD steps on the given training data; this is called *adaptation*. In a pretraining (also called *meta-training*) phase, MAML learns a *good initialization* of the model parameters for this adaptation. The training objective is to minimize the loss on a random task’s test set after the model has adapted to its training set. More precisely, the basic *First Order* MAML at training time goes as follows: With  $f_\theta$  denoting the model with parameters  $\theta$ , and with step sizes  $\epsilon, \eta$ , we do

1. At each time point, sample a few-shot task T  
2. From T , sample a training set D  
4. Sample a test set D0 from T

<span id="page-26-2"></span><span id="page-26-1"></span>

1. 3. Adapt  $\theta' \leftarrow \theta - \epsilon \nabla_{\theta} \mathcal{L}_{\mathcal{D}}(f_{\theta})$ , where  $\mathcal{L}_{\mathcal{D}}(f_{\theta})$  is the loss of  $f_{\theta}$  over  $\mathcal{D}$
2. 4. Sample a test set  $\mathcal{D}'$  from  $\mathcal{T}$
3. 5. Update  $\theta \leftarrow \theta - \eta \nabla_{\theta'} \mathcal{L}_{\mathcal{D}'}(f_{\theta'})$ , where  $\mathcal{L}_{\mathcal{D}'}(f_{\theta'})$  is the loss of  $f_{\theta'}$  over  $\mathcal{D}'$

6. Repeat

In practice, we batch the tasks, just like batches in SGD, so that we accumulate all the gradients from Step 5 and update  $\theta$  only at the end of the batch.

During *meta-test* time, we are tested on random unseen few-shot tasks, where each task  $\mathcal{T}$  provides a training set  $\mathcal{D}$  and a test set  $\mathcal{D}'$  as during meta-training. We adapt to  $\mathcal{D}$  as in Step 3 above (or more generally we can take multiple gradient steps to adapt better) to obtain adapted parameters  $\theta'$ . Finally, we calculate the accuracy of  $\theta'$  on the test set  $\mathcal{D}$ . We average this accuracy over many tasks  $\mathcal{T}$ , which we report as the *meta-test accuracy*.

**First Order vs Second Order MAML** Notice in Step 5, we take the gradient of  $\mathcal{L}_{\mathcal{D}'}(f_{\theta'})$  with respect to the adapted parameters  $\theta'$ . In *Second Order* MAML, we would instead take the gradient against the unadapted parameters  $\theta$ , which would involve the Hessian  $\nabla_{\theta} \nabla_{\theta} \mathcal{L}_{\mathcal{D}}(f_{\theta})$ . Second Order MAML generally achieves performance slightly better than First Order MAML, but at the cost of significantly slower updates [37]. In order to scale up, we will focus on First Order MAML, hereafter referred to as just MAML.

<!-- page 28 -->

<span id="page-27-3"></span>

**Table 2: Omniglot Meta-Test Accuracies after Pretraining with First Order MAML.**

| $\phi = \text{relu}$ |          |           |           | $\phi = \text{identity} ; \text{number} = \log_2 \text{width}$ |          |          |          |          |               |          |  |
|----------------------|----------|-----------|-----------|----------------------------------------------------------------|----------|----------|----------|----------|---------------|----------|--|
| GP                   | NTK      | 1         | 3         | 5                                                              | 7        | 9        | 11       | 13       | $\mu\text{P}$ | GP/NTK   |  |
| 47.60                | 47.82    | 55.34     | 64.54     | 66.21                                                          | 66.31    | 66.43    | 66.36    | 66.41    | 66.42         | 41.68    |  |
| $\pm.02$             | $\pm.04$ | $\pm1.24$ | $\pm0.70$ | $\pm.15$                                                       | $\pm.16$ | $\pm.23$ | $\pm.22$ | $\pm.18$ | $\pm.19$      | $\pm.09$ |  |

**Few-Shot Learning Terminologies** An  $N$ -way classification task asks the model to predict a class from  $N$  possibilities. A  $K$ -shot classification task provides  $K$  input/output pairs per class, for a total of  $NK$  training points for  $N$ -way classification.

**Omniglot** Omniglot is a standard few-shot learning benchmark. It consists of 20 instances of 1623 characters from 50 different alphabets, each handwritten by a different person. We test our models on 1-shot 5-way classification: We draw 5 random characters, along with 1 training instance and 1 test instance for each character. After the model adapts to the training instances, it’s asked to predict the character of the test instances (choosing among the 5 characters).

**Models** Our main model is the  $\mu\text{P}$  limit of a 1-hidden-layer linear MLP. We compare against: 1) finite width versions of the same;<sup>42</sup> 2) the NNGP and NTK limits of the same; 3) the NNGP and NTK limits of a 1-hidden-layer relu MLP. Note 2) is equivalent to a 0-hidden-layer perceptron, because the NNGP and NTK there are both linear kernels. In addition, the infinite-width SP limit of a 1-hidden-layer network is the same as the NNGP limit. Both 2) and 3) are equivalent to linear models with fixed (not learned) features, so MAML’s adaptation only applies to the linear weights. On the other hand, the  $\mu\text{P}$  limit and the finite  $\mu\text{P}$  networks will learn new representations of the data over time that can quickly adapt to new tasks.<sup>43</sup>

**Hyperparameters** We use (task) batch size 32 and adaptation step size 0.4 ( $\epsilon$  in Step 3). We also clip the gradient in Step 5 if the gradient has norm  $\geq 0.5$ .<sup>44</sup> For each model, we tune its weight initialization variances and the meta learning rate ( $\eta$  in Step 5). During meta-test time, we take 20 gradient steps during adaptation (i.e. we loop Step 3 above 20 times to obtain  $\theta'$ ). See [Appendix D.1](#) for more details.

**Findings** Our results are summarized in the **Figure to the right** and **Table 2**, where curves indicate means and shades indicate standard deviations. There are three key takeaways: 1) The feature learning  $\mu\text{P}$  limit significantly outperforms the kernel limits. 2) The benefit of feature learning dominates the benefit of having nonlinearities. 3) As width increases, the finite  $\mu\text{P}$  networks approach the performance of the  $\mu\text{P}$  limit from below.

![](TENSOR_PROGRAMS_IV_FEATURE_LEARNING_IN_INFINITE-WIDTH_NEURAL_NETWORKS_images/_page_27_Figure_432.jpeg)

### 9.3 Word2Vec

Word2Vec [32, 33] is an early example of large-scale pretraining and transfer learning in natural language processing, where one learns a feature vector  $h(\xi)$  for every word  $\xi$  based on the principle of distributional semantics. For simplicity, we focus on a specific scheme of Word2Vec using context as a bag-of-word (CBOW), negative example sampling, and Sigmoid loss function.

**Word2Vec Pretraining** Consider training on a corpus with vocabulary  $\mathcal{V}$ . At each time step, we sample a sentence for the corpus and choose a word  $i \in \mathcal{V}$ . This word’s context  $J \subseteq \mathcal{V}$  is a window of words around it in the sentence, thought of as a bag of words. Let  $\xi^i \in \mathbb{R}^{|\mathcal{V}|}$  be the one-hot vector

<span id="page-27-1"></span><span id="page-27-0"></span>

<sup>42</sup>Because we will tune initialization variances, our results also represent finite-width SP networks.

<sup>43</sup>Note that the transfer learning comment in [Section 3.1](#) does not apply directly to the few-shot setting here, because the readout weights of the network carry over from the pretraining phase. Nevertheless, we will see a large performance gap between the kernel limits (2,3) and the  $\mu\text{P}$  limit.

<span id="page-27-2"></span>

<sup>44</sup>One can write down gradient clipping easily in a Tensor Program, so the its infinite-width limit can be computed straightforwardly via [Theorem 7.4](#); see [Appendix D](#).

<!-- page 29 -->

corresponding to word  $i$ . We pass the averaged context  $\xi^J \stackrel{\text{def}}{=} \frac{1}{|J|} \sum_{j=J}^n \xi^j$  through a 1-hidden-layer MLP with hidden size  $n$  and identity activation:

$$f(\xi^J) = Vh(\xi^J) \in \mathbb{R}^{|\mathcal{V}|}, \quad h(\xi^J) = U\xi^J \in \mathbb{R}^n, \quad (33)$$
where  $V \in \mathbb{R}^{|\mathcal{V}| \times n}, U \in \mathbb{R}^{n \times |\mathcal{V}|}$  factor as  $V = n^{-a_v}v, U = n^{-a_u}u$  with initialization  $v_\alpha \sim \mathcal{N}(0, n^{-2b_v}), u_\alpha \sim \mathcal{N}(0, n^{-2b_u}),$  where  $\{a_v, b_v, a_u, b_u\}$  specify the parametrization of the network. After each forward pass, we sample a target word  $\tau$  from  $\mathcal{V}$ : with probability  $p$ , we take  $\tau = i$ ; with probability  $1 - p$ , we sample  $\tau$  uniformly from  $\mathcal{V} \setminus \{i\}$ . Following [32, 33], we take  $p = 1/21 \approx 4.76\%.$  The loss is then calculated with the Sigmoid function  $\sigma(\cdot)$  :

<span id="page-28-1"></span>

| L(f(ξ J ), ξτ ) =  log(1 log σ(f(ξ − σ(f(ξ J ) >ξ J τ ) ) >ξ τ | τ 6= i )) τ = i | (34) |
|-----------------------------------------------------------------|-----------------|------|
|-----------------------------------------------------------------|-----------------|------|

Then  $v$  and  $u$  are updated via SGD as usual (causing  $V$  and  $U$  to update). Conventionally,  $h(\xi) \in \mathbb{R}^n$  is taken as the Word2Vec embedding for a word  $\xi$  after many iterations of forward-backward updates.

**Word Analogy Evaluation** We evaluate the word embeddings  $h(\xi)$  with the word analogy task. This task asks the question of the kind: *What to a ‘queen’ is as a ‘man’ to a ‘woman’?* (answer is ‘king’). The Word2Vec model answers this question by computing

<span id="page-28-2"></span>

| argmax h(ξ i ) >(h(ξ ‘man’) − h(ξ ‘woman’) + h(ξ ‘queen’)) | (35) |
|------------------------------------------------------------|------|
|------------------------------------------------------------|------|

where  $i$  ranges over  $\mathcal{V} \setminus \{\text{'man', 'woman', 'queen'}\}$ . If the argmax here is  $i = \text{'king'}$ , then the model answers correctly; otherwise, it's incorrect. The accuracy score is the percentage of such questions answered correctly.

Dataset We train the models on text8, 45 a clean dataset consisting of the first 100 million characters of a 2006 Wikipedia dump. The dataset has been featured in the original Word2Vec codebase and the Hutter Prize. text8 contains the first 100 million characters of fil9, a larger dataset obtained by filtering the first 1 billion characters in the aforementioned Wikipedia dump. We space-separate the datasets into tokens and keep ones that appear no less than 5 times in the entire dataset for text8 and 10 times for fil9. The resulting datasets have 71,291 and 142,276 unique vocabulary items.

**Models** Our main model is the  $\mu P$  limit of Eq. (33). We compare against the baselines of 1) finite-width versions of the same, and 2) the NTK and GP limits of Eq. (33). As shown in [Corollary 3.9](#), the features of the NTK limit are fixed at initialization as  $n \rightarrow \infty$  (and so are those of the GP limit, by definition), so its answer to Eq. (35) is uniformly selected from the whole vocabulary.<sup>46</sup> Its accuracy is thus  $\frac{1}{|\mathcal{V}|-3}$ . Since  $|\mathcal{V}|$  is 71,291 for text8 and 142,276 for fil9, this number is practically 0. We compute the  $\mu P$  limit according to [Algorithm 1](#), but we relate more implementation details in [Appendix D.2](#).

| Findings We show our re-       | ord 45              |     |         |                |      |
|--------------------------------|---------------------|-----|---------|----------------|------|
| sults in Table 3 and Figure    | 40                  |     |         |                |      |
| to the right. As expected,     |                     |     |         |                |      |
| the infinite-width and finite- | 35                  |     |         |                |      |
| width µP networks signifi-     | 30                  |     |         |                |      |
| cantly outperform the NTK      | word analogy acc 25 |     |         |                |      |
| limit. In addition, we ob-     | 20                  |     |         | log2( idth     |      |
| serve the finite width µP      |                     |     |         | 6.0            | 6.   |
|                                | 15                  |     |         | 8.0            |      |
| networks converge to the       |                     |     |         | 10.0           | 0.   |
| performance of the µP limit    | 10                  |     |         |                |      |
| from below, as width in-       |                     | 2.5 | 5.0 7.5 | 10.0 12.5 15.0 |      |
| creases.                       |                     |     | epoch   |                | poch |

<span id="page-28-3"></span><span id="page-28-0"></span>

45http://mattmahoney.net/dc/textdata.html

<sup>46</sup>There is some nuance here because  $h(\xi)^\top h(\bar{\xi})$  is actually  $\Theta(\sqrt{n})$  instead of  $\Theta(n)$  because  $\xi, \bar{\xi}$  are one-hot, but the conclusion is the same; see [Appendix D.2](#).

<!-- page 30 -->

<span id="page-29-6"></span>

Table 3: Test Accuracies on Word Analogy after Pretraining with CBOW Word2Vec.

number = log2 width

| Dataset | 6     | 8     | 10    | µP    | GP/NTK |
|---------|-------|-------|-------|-------|--------|
| text8   | 33.35 | 41.58 | 42.56 | 43.31 | 0.0    |
| fil9    | 44.39 | 54.24 | 55.69 | 56.45 | 0.0    |

## 10 Conclusion

In this paper, we presented a framework, based on the notion of abc-parametrizations and Tensor Programs technique, that unifies the Neural Tangent Kernel (NTK) and Mean Field limits of large width neural networks (NNs). In the Dynamical Dichotomy theorem, we classified the abc-parametrizations into feature learning and kernel regimes. We identified the lack of feature learning as a fatal weakness of NTK as a model for real NN. In fact, we showed the standard parametrization suffers from the same problem. As a solution, we proposed the Maximal Update Parametrization (µP) and derived its infinite-width limit, which admits feature learning. Through experiments on Word2Vec and few-shot learning, we demonstrated that µP is a good model for feature learning behavior in neural networks. More generally, this paper showcased the power of the Tensor Programs technique: Any computation expressable in a Tensor Program has a “infinite-width” limit we can derive. Because of the universality of Tensor Programs for expressing deep learning computation [49, 51], this technique systematically solves the mathematical problem of taking infinite-width limits which has been dealt with haphazardly in prior literature. Its immense flexibility means that the theory of reinforcement learning, selfsupervised learning, deep generative models, etc with overparametrized neural networks in the feature learning regime are now ripe for the picking.

## Acknowledgements

In alphabetical order, we thank Sina Alemohammad, Zeyuan Allen-Zhu, Francis Bach, Yasaman Bahri, Lenaic Chizat, Jeremy Cohen, Yarin Gal, Quanquan Gu, Bobby He, Di He, Jiaoyang Huang, Arthur Jacot, Jaehoon Lee, Jason Lee, Zhiyuan Li, Etai Littwin, Yiping Lu, Song Mei, Roman Novak, Vinay Rao, Michael Santacroce, Sam Schoenholz, Lisa Schut, Jascha Sohl-Dickstein, Alessandro Sordoni, Denny Wu, Huishuai Zhang, and Pengchuan Zhang for discusson and feedback.

<span id="page-29-5"></span><span id="page-29-4"></span><span id="page-29-3"></span><span id="page-29-2"></span><span id="page-29-1"></span><span id="page-29-0"></span>

## References

[1] Martín Abadi, Paul Barham, Jianmin Chen, Zhifeng Chen, Andy Davis, Jeffrey Dean, Matthieu Devin, Sanjay Ghemawat, Geoffrey Irving, Michael Isard, et al. Tensorflow: A system for large-scale machine learning. In 12th {USENIX} Symposium on Operating Systems Design and Implementation ({OSDI} 16), pages 265–283, 2016. [2] Laurence Aitchison. Why bigger is not always better: on finite and infinite neural networks. arXiv:1910.08013 [cs, stat], June 2020. URL http://arxiv.org/abs/1910.08013. [3] Laurence Aitchison, Adam X. Yang, and Sebastian W. Ober. Deep kernel processes. arXiv:2010.01590 [cs, stat], October 2020. URL http://arxiv.org/abs/2010.01590. [4] Zeyuan Allen-Zhu, Yuanzhi Li, and Zhao Song. A Convergence Theory for Deep Learning via Over-Parameterization. arXiv:1811.03962 [cs, math, stat], November 2018. URL http: //arxiv.org/abs/1811.03962. [5] Dyego Araújo, Roberto I. Oliveira, and Daniel Yukimura. A mean-field limit for certain deep neural networks. arXiv:1906.00193 [cond-mat, stat], June 2019. URL http://arxiv.org/ abs/1906.00193. [6] Mohsen Bayati and Andrea Montanari. The dynamics of message passing on dense graphs, with applications to compressed sensing. IEEE Transactions on Information Theory, 57(2): 764–785, February 2011. ISSN 0018-9448, 1557-9654. doi: 10.1109/TIT.2010.2094817. URL http://arxiv.org/abs/1001.3448.

<!-- page 31 -->

[7] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens Winter, Christopher Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever, and Dario Amodei. Language Models are Few-Shot Learners. arXiv:2005.14165 [cs], July 2020. URL http://arxiv.org/abs/2005.14165. [8] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens Winter, Christopher Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever, and Dario Amodei. Language Models are Few-Shot Learners. arXiv:2005.14165 [cs], July 2020. URL http://arxiv.org/abs/2005.14165. [9] Minmin Chen, Jeffrey Pennington, and Samuel Schoenholz. Dynamical Isometry and a Mean Field Theory of RNNs: Gating Enables Signal Propagation in Recurrent Neural Networks. In Proceedings of the 35th International Conference on Machine Learning, volume 80 of Proceedings of Machine Learning Research, pages 873–882, Stockholmsmässan, Stockholm Sweden, July 2018. PMLR. URL http://proceedings.mlr.press/v80/chen18i.html. [10] Lenaic Chizat and Francis Bach. A Note on Lazy Training in Supervised Differentiable Programming. page 19. [11] Lenaic Chizat and Francis Bach. On the Global Convergence of Gradient Descent for Overparameterized Models using Optimal Transport. arXiv:1805.09545 [cs, math, stat], May 2018. URL http://arxiv.org/abs/1805.09545. [12] Lenaic Chizat and Francis Bach. Implicit Bias of Gradient Descent for Wide Two-layer Neural Networks Trained with the Logistic Loss. arXiv:2002.04486 [cs, math, stat], June 2020. URL http://arxiv.org/abs/2002.04486. [13] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. arXiv:1810.04805 [cs], May  
2019. URL http://arxiv.org/abs/1810.04805. arXiv: 1810.04805 version: 2. [14] Simon S. Du, Xiyu Zhai, Barnabas Poczos, and Aarti Singh. Gradient Descent Provably Optimizes Over-parameterized Neural Networks. arXiv:1810.02054 [cs, math, stat], October  
2018. URL http://arxiv.org/abs/1810.02054. [15] Cong Fang, Jason D. Lee, Pengkun Yang, and Tong Zhang. Modeling from Features: a Meanfield Framework for Over-parameterized Deep Neural Networks. arXiv:2007.01452 [cs, math, stat], July 2020. URL http://arxiv.org/abs/2007.01452. arXiv: 2007.01452. [16] Chelsea Finn, Pieter Abbeel, and Sergey Levine. Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks. arXiv:1703.03400 [cs], July 2017. URL http://arxiv.org/ abs/1703.03400. [17] Dar Gilboa and Guy Gur-Ari. Wider Networks Learn Better Features. September 2019. URL https://arxiv.org/abs/1909.11572v1. [18] Dar Gilboa, Bo Chang, Minmin Chen, Greg Yang, Samuel S. Schoenholz, Ed H. Chi, and Jeffrey Pennington. Dynamical Isometry and a Mean Field Theory of LSTMs and GRUs. arXiv:1901.08987 [cs, stat], January 2019. URL http://arxiv.org/abs/1901.08987. [19] Eugene A. Golikov. Dynamically Stable Infinite-Width Limits of Neural Classifiers. arXiv:2006.06574 [cs, stat], October 2020. URL http://arxiv.org/abs/2006.06574. [20] Boris Hanin. Which Neural Net Architectures Give Rise To Exploding and Vanishing Gradients? January 2018. URL https://arxiv.org/abs/1801.03744. [21] Boris Hanin and David Rolnick. How to Start Training: The Effect of Initialization and Architecture. arXiv:1803.01719 [cs, stat], March 2018. URL http://arxiv.org/abs/1803. 01719.

<!-- page 32 -->

[22] Soufiane Hayou, Arnaud Doucet, and Judith Rousseau. On the Selection of Initialization and Activation Function for Deep Neural Networks. arXiv:1805.08266 [cs, stat], May 2018. URL http://arxiv.org/abs/1805.08266. [23] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep Residual Learning for Image Recognition. pages 770–778, 2016. URL https://www.cvfoundation.org/openaccess/content\_cvpr\_2016/html/He\_Deep\_Residual\_ Learning\_CVPR\_2016\_paper.html. [24] Dan Hendrycks and Kevin Gimpel. Gaussian Error Linear Units (GELUs). arXiv:1606.08415 [cs], July 2020. URL http://arxiv.org/abs/1606.08415. [25] Jiaoyang Huang and Horng-Tzer Yau. Dynamics of deep neural networks and neural tangent hierarchy, 2019. [26] Arthur Jacot, Franck Gabriel, and Clément Hongler. Neural Tangent Kernel: Convergence and Generalization in Neural Networks. arXiv:1806.07572 [cs, math, stat], June 2018. URL http://arxiv.org/abs/1806.07572. [27] Aitor Lewkowycz, Yasaman Bahri, Ethan Dyer, Jascha Sohl-Dickstein, and Guy Gur-Ari. The large learning rate phase of deep learning: the catapult mechanism. arXiv:2003.02218 [cs, stat], March 2020. URL http://arxiv.org/abs/2003.02218. [28] Yuanzhi Li, Tengyu Ma, and Hongyang R. Zhang. Learning over-parametrized two-layer neural networks beyond ntk. In Jacob Abernethy and Shivani Agarwal, editors, Proceedings of Thirty Third Conference on Learning Theory, volume 125 of Proceedings of Machine Learning Research, pages 2613–2682. PMLR, 09–12 Jul 2020. URL http://proceedings. mlr.press/v125/li20a.html. [29] Zhuohan Li, Eric Wallace, Sheng Shen, Kevin Lin, Kurt Keutzer, Dan Klein, and Joseph E. Gonzalez. Train Large, Then Compress: Rethinking Model Size for Efficient Training and Inference of Transformers. arXiv:2002.11794 [cs], June 2020. URL http://arxiv.org/ abs/2002.11794. [30] Song Mei, Andrea Montanari, and Phan-Minh Nguyen. A mean field view of the landscape of two-layer neural networks. Proceedings of the National Academy of Sciences, 115(33): E7665–E7671, August 2018. ISSN 0027-8424, 1091-6490. doi: 10.1073/pnas.1806579115. URL https://www.pnas.org/content/115/33/E7665. [31] Song Mei, Theodor Misiakiewicz, and Andrea Montanari. Mean-field theory of two-layers neural networks: dimension-free bounds and kernel limit. arXiv:1902.06015 [cond-mat, stat], February 2019. URL http://arxiv.org/abs/1902.06015. [32] Tomas Mikolov, Kai Chen, Greg Corrado, and Jeffrey Dean. Efficient Estimation of Word Representations in Vector Space. arXiv:1301.3781 [cs], September 2013. URL http://arxiv. org/abs/1301.3781. [33] Tomas Mikolov, Ilya Sutskever, Kai Chen, Greg Corrado, and Jeffrey Dean. Distributed Representations of Words and Phrases and their Compositionality. arXiv:1310.4546 [cs, stat], October 2013. URL http://arxiv.org/abs/1310.4546. [34] Phan-Minh Nguyen. Mean Field Limit of the Learning Dynamics of Multilayer Neural Networks. arXiv:1902.02880 [cond-mat, stat], February 2019. URL http://arxiv.org/abs/1902. 02880. [35] Phan-Minh Nguyen and Huy Tuan Pham. A Rigorous Framework for the Mean Field Limit of Multilayer Neural Networks. arXiv:2001.11443 [cond-mat, stat], January 2020. URL http://arxiv.org/abs/2001.11443. [36] Quynh Nguyen and Marco Mondelli. Global convergence of deep networks with one wide layer followed by pyramidal topology, 2020. [37] Alex Nichol, Joshua Achiam, and John Schulman. On First-Order Meta-Learning Algorithms. March 2018. URL https://arxiv.org/abs/1803.02999v3.

<!-- page 33 -->

[38] Samet Oymak and Mahdi Soltanolkotabi. Toward moderate overparameterization: Global convergence guarantees for training shallow neural networks. IEEE Journal on Selected Areas in Information Theory, 1(1):84–105, May 2020. ISSN 2641-8770. doi: 10.1109/jsait.2020.  
2991332. URL http://dx.doi.org/10.1109/JSAIT.2020.2991332. [39] Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James Bradbury, Gregory Chanan, Trevor Killeen, Zeming Lin, Natalia Gimelshein, Luca Antiga, Alban Desmaison, Andreas Kopf, Edward Yang, Zachary DeVito, Martin Raison, Alykhan Tejani, Sasank Chilamkurthy, Benoit Steiner, Lu Fang, Junjie Bai, and Soumith Chintala. Pytorch: An imperative style, high-performance deep learning library. In H. Wallach,  
H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett, editors, Advances in Neural Information Processing Systems 32, pages 8024–8035. Curran Associates, Inc., 2019. URL http://papers.neurips.cc/paper/9015-pytorch-an-imperativestyle-high-performance-deep-learning-library.pdf. [40] Jeffrey Pennington, Samuel Schoenholz, and Surya Ganguli. Resurrecting the sigmoid in deep learning through dynamical isometry: theory and practice. In I. Guyon, U. V. Luxburg,  
S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett, editors, Advances in Neural Information Processing Systems 30, pages 4788–4798. Curran Associates, Inc.,  
2017. URL http://papers.nips.cc/paper/7064-resurrecting-the-sigmoid-indeep-learning-through-dynamical-isometry-theory-and-practice.pdf. [41] George Philipp and Jaime G. Carbonell. The Nonlinearity Coefficient - Predicting Overfitting in Deep Neural Networks. arXiv:1806.00179 [cs, stat], May 2018. URL http://arxiv.org/ abs/1806.00179. [42] Ben Poole, Subhaneil Lahiri, Maithreyi Raghu, Jascha Sohl-Dickstein, and Surya Ganguli. Exponential expressivity in deep neural networks through transient chaos. In Advances In Neural Information Processing Systems, pages 3360–3368, 2016. [43] Grant M. Rotskoff and Eric Vanden-Eijnden. Neural Networks as Interacting Particle Systems: Asymptotic Convexity of the Loss Landscape and Universal Scaling of the Approximation Error. arXiv:1805.00915 [cond-mat, stat], May 2018. URL http://arxiv.org/abs/1805.00915. [44] Samuel S. Schoenholz, Justin Gilmer, Surya Ganguli, and Jascha Sohl-Dickstein. Deep Information Propagation. 2017. URL https://openreview.net/pdf?id=H1W1UN9gg. [45] Justin Sirignano and Konstantinos Spiliopoulos. Mean Field Analysis of Neural Networks. arXiv:1805.01053 [math], May 2018. URL http://arxiv.org/abs/1805.01053. [46] Justin Sirignano and Konstantinos Spiliopoulos. Mean Field Analysis of Deep Neural Networks. arXiv:1903.04440 [math, stat], February 2020. URL http://arxiv.org/abs/1903.04440. [47] Jascha Sohl-Dickstein, Roman Novak, Samuel S. Schoenholz, and Jaehoon Lee. On the infinite width limit of neural networks with a standard parameterization. arXiv:2001.07301 [cs, stat], January 2020. URL http://arxiv.org/abs/2001.07301. [48] Blake Woodworth, Suriya Gunasekar, Jason D. Lee, Edward Moroshko, Pedro Savarese, Itay Golan, Daniel Soudry, and Nathan Srebro. Kernel and Rich Regimes in Overparametrized Models. arXiv:2002.09277 [cs, stat], July 2020. URL http://arxiv.org/abs/2002.09277. [49] Greg Yang. Tensor Programs I: Wide Feedforward or Recurrent Neural Networks of Any Architecture are Gaussian Processes. arXiv:1910.12478 [cond-mat, physics:math-ph], December  
2019. URL http://arxiv.org/abs/1910.12478. [50] Greg Yang. Scaling Limits of Wide Neural Networks with Weight Sharing: Gaussian Process Behavior, Gradient Independence, and Neural Tangent Kernel Derivation. arXiv:1902.04760 [cond-mat, physics:math-ph, stat], February 2019. URL http://arxiv.org/abs/1902. 04760. [51] Greg Yang. Tensor Programs II: Neural Tangent Kernel for Any Architecture. arXiv:2006.14548 [cond-mat, stat], August 2020. URL http://arxiv.org/abs/2006.14548. [52] Greg Yang. Tensor Programs III: Neural Matrix Laws. arXiv:2009.10685 [cs, math], September  
2020. URL http://arxiv.org/abs/2009.10685.

<!-- page 34 -->

[53] Greg Yang and Hadi Salman. A fine-grained spectral perspective on neural networks, 2019. [54] Greg Yang and Sam S. Schoenholz. Deep mean field theory: Layerwise variance and width variation as methods to control gradient explosion, 2018. URL https://openreview.net/ forum?id=rJGY8GbR-. [55] Greg Yang and Samuel S. Schoenholz. Mean Field Residual Network: On the Edge of Chaos. In Advances in neural information processing systems, 2017. [56] Greg Yang, Jeffrey Pennington, Vinay Rao, Jascha Sohl-Dickstein, and Samuel S. Schoenholz. A Mean Field Theory of Batch Normalization. arXiv:1902.08129 [cond-mat], February 2019. URL http://arxiv.org/abs/1902.08129. [57] Difan Zou, Yuan Cao, Dongruo Zhou, and Quanquan Gu. Stochastic Gradient Descent Optimizes Over-parameterized Deep ReLU Networks. arXiv:1811.08888 [cs, math, stat], November 2018. URL http://arxiv.org/abs/1811.08888.

<!-- page 35 -->

<span id="page-34-1"></span>

## A A Short Origin Story of the Tensor Programs Paper Series

The Tensor Programs framework was initially proposed in [50] in February 2019, and was mainly applied to extend the NNGP and NTK limits to arbitrary architectures (and to make rigorous the signal propagation literature [9, 18, 20–22, 40–42, 44, 53–56]). While NNGP and NTK amount to taking limits of neural networks at initialization, it was soon, in April 2019, realized that Tensor Programs could 1) also trivially take limits of the entire training procedure of neural networks (which is the main theoretical idea of this paper), and 2) calculate the feature learning limit. However, at that point, it also became clear that [50] was not written accessibly, and its formulation of Tensor Programs was cumbersome to use. A question had to be asked: Should the feature learning paper be written immediately on such an unwieldy foundation, or should significant effort be devoted to fixing this foundation first? Eventually, a decision was made in favor of the latter. The Tensor Programs series was created as way to re-organize and re-present the Tensor Programs machinery in a user-friendly way to the machine learning audience (the first 3 papers [49, 51, 52] of the series), before extracting payoffs from this foundation (starting from this paper).

<span id="page-34-2"></span>

## B Further Discussions on the Shallow NTK and MF Examples

## How does the Function Change? If the NTK limit does not allow features to evolve, then how does learning occur? To answer this question, note

$$\Delta f_t(\xi) = V_0 \Delta x_t(\xi) + \Delta V_t x_0(\xi) + \Delta V_t \Delta x_t(\xi).$$

In short, then, the evolution of  $f_t(\xi)$  in the NTK limit is predominantly due to  $V_0\Delta x_t(\xi)$  and  $\Delta V_t x_0(\xi)$  only, while in the MF limit,  $\Delta V_t \Delta x_t(\xi)$  also contributes nontrivially.

*Example:* For  $t = 1$ ,  $\Delta f_1(\xi) = V_0 \Delta x_1(\xi) + n^{-2a_v} x_0^\top x_0(\xi) + n^{-2a_v} x_0^\top \Delta x_1(\xi)$ . In NTP,  $a_v = 1/2$ , so the term  $n^{-2a_v} x_0^\top x_0(\xi) = \Theta(1)$  for generic  $\xi, \xi_0$ . On the other hand,  $n^{-2a_v} x_0^\top \Delta x_1(\xi) = O(1/\sqrt{n})$  because  $\Delta x_1(\xi) = O(1/\sqrt{n})$  as noted above. Likewise,

$$\begin{aligned} V_0 \Delta x_1(\xi) &\approx V_0[\phi'(h_0(\xi)) \odot \Delta h_1(\xi)] = V_0[\phi'(h_0(\xi)) \odot \Delta h_1(\xi)] \\ &= C \sum_{\alpha=1}^n V_{0\alpha} \phi'(h_0(\xi)_{\alpha}) V_{0\alpha} \phi'(h_{0\alpha}) = C \sum_{\alpha=1}^n (V_{0\alpha})^2 \phi'(h_0(\xi)_{\alpha}) \phi'(h_{0\alpha}), \end{aligned}$$

where  $C = \chi_0 \xi_0 \xi = \Theta(1)$ . Now  $(V_0 \alpha)^2 = \Theta(1/n)$  and is almost surely positive. On the other hand  $\phi'(h_0(\xi)_\alpha) \phi'(h_0 \alpha) = \Theta(1)$  and should have a nonzero expectation over random initialization (for example, if  $\phi$  is relu then this is obvious). Therefore, the sum above should amount to  $V_0 \Delta x_1(\xi) \approx \Theta(1)$ . In summary, in the NTK limit,  $\Delta f_1(\xi) = \Theta(1)$  due to the interactions between  $V_0$  and  $\Delta x_1(\xi)$  and between  $\Delta V_1$  and  $x_0(\xi)$ , but there is only vanishing interaction between  $\Delta V_1$  and  $\Delta x_1(\xi)$ . The case for general  $t$ , again, can be derived easily using Tensor Programs.

<span id="page-34-0"></span>

## C abc-Parametrization for General Neural Architectures

We can straightforwardly generalize abc-parametrizations to an arbitrary neural architecture. Each parameter tensor  $W$  would get its own  $a_W$  and  $b_W$ , such that  $W = n^{-a_W} w$  and  $w$  is the actual trainable parameter with initialization  $w_{\alpha\beta} \sim \mathcal{N}(0, n^{-2b_W})$ . The learning rate is still  $\eta n^{-c}$  for some fixed  $\eta$ .

<span id="page-34-3"></span>

## C.1 Maximal Update Parametrization

**MLP with Biases** Suppose in [Eq. \(1\)](#), for each  $l \in [L]$ , we have  $h^l(\xi) = W^l x^{l-1}(\xi) + b^l$  instead, for bias  $b^l \in \mathbb{R}^n$ . Then in  $\mu\text{P}$ , the bias  $b^l$  should have  $a_{b^l} = -1/2$  and  $b_{l^c} = 1/2$ . We can also have bias  $b^{L+1}$  in the logits  $f(\xi) = W^{L+1} x^L(\xi) + b^{L+1}$ . Then we set  $a_{b^{L+1}} = b_{L+1} = 0$ .

**General Neural Architectures** More generally,  $\mu P$  can be defined easily for any neural architecture whose forward pass can be written down as a Tensor Program (e.g. ResNet or Transformer; see [49] for explicit programs). The learning rate is always independent of width, i.e.  $c = 0$ . For any parameter tensor  $W$ ,  $b_W$  is always 1/2, and  $a_W$  can be defined as follows: If  $W$  is not an output weight matrix, then  $a_W$  should be set to  $-1 + \frac{1}{2}p_W$ , where  $p_W = \lim_{n \rightarrow \infty} \log_2 \#(W)$  is a 0 if both

<!-- page 36 -->

sides of  $W$  are fixed w.r.t.  $n$ ; b) 1 if  $W$  is a vector (e.g. bias) or with one side being fixed dimensional (e.g.  $W^1$ ); and c) 2 if  $W$  is a matrix with both sides scaling like  $n$  (e.g. weights in the middle of an MLP). If  $W$  is an output weight matrix (and thus the output dimension is fixed w.r.t.  $n$ ), then  $a_W$  should be  $\frac{1}{2}$ . If  $W$  is an output bias, then  $a_W$  should be 0.

Optimality Properties One can formalize, in this general context, the notion of stability and the notions of a parameter tensor being updated maximally and (a set of readout weights) being initialized maximally. Then one can show that µP is the unique stable abc-parametrization such that all of its parameter tensors are updated maximally and all of its readout weights are initialized maximally.

<span id="page-35-1"></span>

## D Experimental Details

The main models in our experiments are all 1-hidden-layer linear MLPs with input dimension d and output dimension do. In our experiments, we will consider more advanced forms, but, as warmup, a basic version of such a network is given by

<span id="page-35-2"></span>f(ξ) = V h(ξ), h(ξ) = Uξ, (36)

for  $U \in \mathbb{R}^{n \times d}, V \in \mathbb{R}^{d_0 \times n}$  parametrized like  $U = \sqrt{n}u, V = \frac{1}{\sqrt{n}}v$  and with initialization  $u_{\alpha\beta}, v_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ . In this case, [Corollary 6.2](#) generalizes to

**Theorem D.1.** *Consider a 1-hidden-layer linear MLP in  $\mu P$  (Eq. (36)) and any training routine with learning rate  $\eta$ . As  $n \rightarrow \infty$ , for every input  $\xi \in \mathbb{R}^d$ ,  $f_t(\xi) \in \mathbb{R}^{d_0}$  converges almost surely to  $\hat{f}_t(\xi)$  defined as follows:*

$$\begin{aligned}\hat{f}_t(\xi) &= (A_t C_t + B_t D_t) \xi \in \mathbb{R}^{d_0}, \\ \hat{\chi}_t &= \mathcal{L}'(\hat{f}_t, y_t) \in \mathbb{R}^{d_0}, \\ (A_{t+1}, B_{t+1}) &= (A_t, B_t) - \eta \hat{\chi}_t \otimes (C_t \xi_t, D_t \xi_t), \\ (C_{t+1}, D_{t+1}) &= (C_t, D_t) - \eta (A_t^\top \hat{\chi}_t, B_t^\top \hat{\chi}_t) \otimes \xi_t,\end{aligned}$$

where  $\otimes$  denotes outer product ( $u \otimes v = uv^\top$ ), with initial condition

$$A_0 = I_{d_0} \in \mathbb{R}^{d_0 \times d_0}, D_0 = I_d \in \mathbb{R}^{d \times d}, B_0 = 0 \in \mathbb{R}^{d_0 \times d}, C_0 = 0 \in \mathbb{R}^{d \times d_0}.$$

While we will not use this theorem, we intend it to give an idea of the mathematical process underneath our implementations, which we discuss now.

<span id="page-35-0"></span>

## D.1 Few-Shot Learning on Omniglot via MAML

## D.1.1 Linear 1-Hidden-Layer µP Network

We consider a linear 1-hidden-layer MLP with bias, input dimension  $d$ , output dimension  $d_o$ , given by

$$f(\xi) = Vh(\xi) \in \mathbb{R}^{d_o}, \quad h(\xi) = U\xi + B \in \mathbb{R}^n,$$
where  $\xi \in \mathbb{R}^d$ . Following  $\mu$ P, we factor  $U = \sqrt{n}u \in \mathbb{R}^{n \times d}$ ,  $V = \frac{1}{\sqrt{n}}v \in \mathbb{R}^{d_o \times n}$ ,  $B = \alpha\sqrt{n}\beta \in \mathbb{R}^n$ , where  $u, v, \beta$  are the trainable parameters. We initialize  $u_{\alpha\beta} \sim \mathcal{N}(0, \sigma_u^2/n), v_{\alpha\beta} \sim \mathcal{N}(0, \sigma_v^2/n)$ ,  $\beta = 0 \in \mathbb{R}^n$ . We can cancel the factors of  $\sqrt{n}$  and rewrite

$$f(\xi) = vh(\xi) \in \mathbb{R}^{d_0}, \quad h(\xi) = u\xi + b \in \mathbb{R}^n,$$

where  $b = \alpha\beta$ . We will also consider gradient clipping with threshold  $g$  and weight decay with coefficient  $\gamma$ . So in summary, the hyperparameters are

$$\sigma_u, \sigma_v \text{ (init. std.),} \quad \alpha \text{ (bias multiplier),} \quad \eta \text{ (LR),} \quad g \text{ (grad. clip),} \quad \gamma \text{ (weight decay).}$$

As in **Corollary 6.2**, it's easy to see that each column of  $u_t$  at any time  $t$  is always a linear combination of the columns of  $u_0$  and the rows of  $v_0$  such that the coefficients of these linear combinations converge deterministically in the  $n \rightarrow \infty$  limit; likewise for  $b_t$  and the rows of  $v_t$ . To track the evolution of  $f$ , it suffices to track these coefficients. Therefore, for implementation, we reparametrize as follows:

<!-- page 37 -->

**Coefficient matrix and vector** Let  $\mu_1, \dots, \mu_d, \nu_1, \dots, \nu_{d_o} \in \mathbb{R}^n$  be standard Gaussian vectors such that the columns of  $u_0$  will be initialized as  $\sigma_u \mu_1 / \sqrt{n}, \dots, \sigma_u \mu_d / \sqrt{n}$  and the rows of  $V_0$  will be initialized as  $\sigma_v \nu_1 / \sqrt{n}, \dots, \sigma_v \nu_{d_o} / \sqrt{n}$ . Write  $\mu = (\mu_1, \dots, \mu_d) \in \mathbb{R}^{n \times d}, \nu = (\nu_1, \dots, \nu_{d_o}) \in \mathbb{R}^{n \times d_o}$ . Define coefficient matrices

$$\mathbf{u}^\top \in \mathbb{R}^{d \times (d+d_o)}, \mathbf{v} \in \mathbb{R}^{d_o \times (d+d_o)},$$

such that at any time,  $(u, v^\top) \in \mathbb{R}^{n \times (d+d_o)}$  is  $\frac{1}{\sqrt{n}}(\mu, \nu)(\mathbf{u}, \mathbf{v}^\top)$  in the infinite-width limit. We initialize

$$\begin{pmatrix} \mathbf{u}^\top \\ \mathbf{v} \end{pmatrix} \leftarrow \begin{pmatrix} \sigma_u I & 0 \\ 0 & \sigma_v I \end{pmatrix},$$

i.e. a “diagonal” initialization. Likewise, define coefficient vector  $\mathbf{b} \in \mathbb{R}^{d+d_o}$ , initialized at 0, such that, at any time,  $\mathbf{b}$  is approximately distributed as  $\frac{1}{\sqrt{n}}(\mu, \nu)\mathbf{b}$ . To track the evolution of the infinite-width network, we will track the evolution of  $\mathbf{u}, \mathbf{v}, \mathbf{b}$ .

In general, we use **bold** to denote the coefficients (in  $\mu, \nu$ ) of a tensor (e.g.  $\mathbf{b}$  for coefficients of  $\mathbf{b}$ ). We also use capital letters to denote the batched version (e.g.  $H$  for batched version of  $h$ ). [Algorithms 2](#) and [3](#) below summarize the SGD training of the finite- and the infinite-width networks. Note that aside from initialization and the hidden size ( $n$  vs  $d + d_o$ ), the algorithms are essentially identical.

<span id="page-36-0"></span>

## --- **Algorithm 2** SGD Training of Finite-Width Linear $\mu$ P 1-Hidden-Layer Network ---

**Input:** Hyperparameters  $n, \sigma_u, \sigma_v, \alpha, \eta, g, \gamma$ .  
1: Initialize  $u_{\alpha\beta} \sim \mathcal{N}(0, \sigma_u^2/n)$   
2: Initialize  $v_{\alpha\beta} \sim \mathcal{N}(0, \sigma_v^2/n)$   
3: Initialize  $\mathbf{b} \leftarrow 0$   
4: **for** each batch of inputs  $\Xi \in \mathbb{R}^{B \times d}$  and labels  $Y \in \mathbb{R}^{B \times d_o}$  **do**  
5:   *// Forward Pass*  
6:    $H \leftarrow \Xi \mathbf{u}^\top + \mathbf{b} \in \mathbb{R}^{B \times n}$   
7:    $f(\Xi) \leftarrow H \mathbf{v}^\top \in \mathbb{R}^{B \times d_o}$   
8:   *// Backward Pass*  
9:    $\chi \leftarrow \mathcal{L}'(f(\Xi), Y) \in \mathbb{R}^{B \times d_o}$   
10:    $du \leftarrow -\mathbf{v}^\top \chi^\top \Xi \in \mathbb{R}^{n \times d}$   
11:    $dv \leftarrow -\chi^\top H \in \mathbb{R}^{d_o \times n}$   
12:    $db \leftarrow -\alpha^2 \mathbf{1}^\top \chi \mathbf{v} \in \mathbb{R}^n$   
13:   *// Gradient Clipping*  
14:    $G \leftarrow \sqrt{\|du\|_F^2 + \|dv\|_F^2 + \|\frac{db}{\alpha}\|^2}$   
15:    $\rho \leftarrow \min(1, g/G)$   
16:    $du \leftarrow \rho du$   
17:    $dv \leftarrow \rho dv$   
18:    $db \leftarrow \rho db$   
19:   *// Gradient Step w/ Weight Decay*  
20:    $u += \eta du - \eta \gamma u \in \mathbb{R}^{d \times n}$   
21:    $v += \eta dv - \eta \gamma v \in \mathbb{R}^{d_o \times n}$   
22:    $b += \eta db - \eta \gamma b \in \mathbb{R}^n$   
23: **end for**

<span id="page-36-1"></span>

## --- **Algorithm 3** SGD Training of Infinite-Width Linear $\mu$ P 1-Hidden-Layer Network ---

**Input:** Hyperparameters  $\sigma_u, \sigma_v, \alpha, \eta, g, \gamma$ .  
1: Initialize  $\mathbf{u}^\top \leftarrow (\sigma_u I, 0)$   
2: Initialize  $\mathbf{v} \leftarrow (0, \sigma_v I)$   
3: Initialize  $\mathbf{b} \leftarrow 0$   
4: **for** each batch of inputs  $\Xi \in \mathbb{R}^{B \times d}$  and labels  $Y \in \mathbb{R}^{B \times d_o}$  **do**  
5:   *// Forward Pass*  
6:    $\mathbf{H} \leftarrow \Xi \mathbf{u}^\top + \mathbf{b} \in \mathbb{R}^{B \times (d+d_o)}$   
7:    $f(\Xi) \leftarrow \mathbf{H} \mathbf{v}^\top \in \mathbb{R}^{B \times d_o}$   
8:   *// Backward Pass*  
9:    $\chi \leftarrow \mathcal{L}'(f(\Xi), Y) \in \mathbb{R}^{B \times d_o}$   
10:    $du \leftarrow -\mathbf{v}^\top \chi^\top \Xi \in \mathbb{R}^{(d+d_o) \times d}$   
11:    $dv \leftarrow -\chi^\top \mathbf{H} \in \mathbb{R}^{d_o \times (d+d_o)}$   
12:    $db \leftarrow -\alpha^2 \mathbf{1}^\top \chi \mathbf{v} \in \mathbb{R}^{d+d_o}$   
13:   *// Gradient Clipping*  
14:    $G \leftarrow \sqrt{\|du\|_F^2 + \|dv\|_F^2 + \|\frac{db}{\alpha}\|^2}$   
15:    $\rho \leftarrow \min(1, g/G)$   
16:    $du \leftarrow \rho du$   
17:    $dv \leftarrow \rho dv$   
18:    $db \leftarrow \rho db$   
19:   *// Gradient Step w/ Weight Decay*  
20:    $u += \eta du - \eta \gamma u \in \mathbb{R}^{(d+d_o) \times d}$   
21:    $v += \eta dv - \eta \gamma v \in \mathbb{R}^{d_o \times (d+d_o)}$   
22:    $b += \eta db - \eta \gamma b \in \mathbb{R}^{d+d_o}$   
23: **end for**

During inference, we just run the *Forward Pass* section with  $\Xi$  substituted with test data.

The algorithms for MAML can then be obtained by a straightforward modification of these algorithms. (Note that in MAML, we do not clip gradients during adaptation, but rather clip the gradient against the validation loss of task; we also disable weight decay by setting the coefficient  $\gamma$  to 0).

**Hyperparameter Sweep** We sweep  $\sigma_u, \sigma_v, \eta$  and  $\alpha$  with the following grid for finite width and  $\mu$ P networks.

- •  $\sigma_u : [0.5, 1, 2, 4, 8]$ ,

<!-- page 38 -->

<span id="page-37-1"></span>

## --- **Algorithm 4** MAML Training of Kernel Model with Kernel $K$ ---

**Input:** Kernel  $K$ , adaptation step size  $\epsilon$ , meta learning rate  $\eta$ , batch size  $B$ , gradient clip  $g$ 

```
1: Initialize  $Q = \{\}$ 
2: while True do
3:   Draw a batch of tasks
4:   for each task in batch do
5:     // Adaptation
6:     Sample training set  $\mathcal{D}$ 
7:     for each input/label pair  $(\xi_i, y_i) \in \mathcal{D}$  do
8:        $\chi_i \leftarrow \mathcal{L}'(f_Q(\xi_i), y_i)$ 
9:     end for
10:    for each input/label pair  $(\xi_i, y_i) \in \mathcal{D}$  do
11:       $Q . \text{push}((\xi_i, -\epsilon\chi_i))$ 
12:    end for
13:    // Calculate Test Set Gradient
14:     Sample test set  $\hat{\mathcal{D}}$ 
15:    for each input/label pair  $(\hat{\xi}_i, \hat{y}_i) \in \hat{\mathcal{D}}$  do
16:       $\hat{\chi}_i \leftarrow \mathcal{L}'(f_Q(\hat{\xi}_i), \hat{y}_i)$ 
17:    end for
18:    for each input/label pair  $(\xi_i, y_i) \in \mathcal{D}$  do
19:       $Q . \text{pop}((\xi_i, -\epsilon\chi_i))$ 
20:    end for
21:    // Gradient Clip
22:     $G \leftarrow \sqrt{\sum_{(\hat{\xi}_i, \hat{y}_i) \in \hat{\mathcal{D}}} \sum_{(\hat{\xi}_j, \hat{y}_j) \in \hat{\mathcal{D}}} \hat{\chi}_i \hat{\chi}_j K(\hat{\xi}_i, \hat{\xi}_j)}$ 
23:     $\rho \leftarrow \min(1, g/G)$ 
24:    // Gradient Update
25:    for each input/label pair  $(\hat{\xi}_i, \hat{y}_i) \in \hat{\mathcal{D}}$  do
26:       $Q . \text{push}((\hat{\xi}_i, -\rho\eta\hat{\chi}_i))$ 
27:    end for
28:  end for
29: end while
```

---

- •  $\sigma_v : [2^{-5}, 2^{-4}, 2^{-3}, 2^{-2}, 2^{-1}]$ ,
- •  $\eta : [0.025, 0.05, 0.1, 0.2, 0.4]$ ,
- •  $\alpha : [0.25, 0.5, 1, 2, 4]$

We are interested in 1-shot, 5-way learning with Omniglot. This means that each task provides 5 training samples, each corresponding to one of the 5 labels of the task. Each hyperparameter combination above is used to train for 100 epochs over 3 random seeds, where each epoch consists of 100 batches of 32 tasks. We average the validation accuracy across the last 10 epochs and document the best hyperparameters in [Table 4](#), along with the test accuracy from a 15-seed rerun<sup>47</sup> for better benchmarking. For NTK and GP, we additionally tune the initialization  $\sigma_b$  for biases, which is set to 0 for both finite and  $\mu$ P networks for simplicity.

### D.1.2 NNGP and NTK for Relu Networks

Consider a kernel  $K$ , which in our case will be the NNGP or NTK of a 1-hidden-layer relu network. WLOG, it is induced by an embedding  $\Phi$  such that  $K(\xi, \zeta) = \langle \Phi(\xi), \Phi(\zeta) \rangle$  where  $\langle \cdot, \cdot \rangle$  is the inner product in the embedding space; we do not care about the details of  $\Phi$  or  $\langle \cdot, \cdot \rangle$  as eventually our algorithm only depends on  $K$ .

In our setting, we will train a linear layer  $W$  on top of  $\Phi$  via MAML,  $f(\xi) \stackrel{\text{def}}{=} \langle W, \Phi(\xi) \rangle$ . One can see easily that  $W$  is always a linear combination of  $\Phi(\zeta)$  for various  $\zeta$  from the training set we've seen so far. Thus, to track  $W$ , it suffices to keep an array  $Q$  of pairs  $(\zeta, q)$  such that  $W = \sum_{(\zeta, q) \in Q} q\Phi(\zeta)$ 

<span id="page-37-0"></span>

---

<sup>47</sup> After excluding outliers at least one standard deviation away from the mean.

<!-- page 39 -->

Table 4: Best hyperparameters for the MAML experiment.

<span id="page-38-1"></span>

| log2Width/Limit | σu   | σv      | σb | η    | α   | Val. Acc. (%) | Test Acc. (%) |
|-----------------|------|---------|----|------|-----|---------------|---------------|
| 1               | 0.5  | 0.5     |    | 0.05 | 2   | 46.72 ± 4.30  | 55.34 ± 1.24  |
| 3               | 0.5  | 0.25    |    | 0.1  | 1   | 65.30 ± .27   | 64.54 ± .70   |
| 5               | 1    | 0.125   |    | 0.4  | 0.5 | 68.74 ± .18   | 66.21 ± .15   |
| 7               | 1    | 0.125   |    | 0.1  | 1   | 69.03 ± .04   | 66.31 ± .16   |
| 9               | 1    | 0.03125 |    | 0.1  | 1   | 69.32 ± .07   | 66.43 ± .23   |
| 11              | 1    | 0.03125 |    | 0.1  | 1   | 69.27 ± .11   | 66.36 ± .22   |
| 13              | 1    | 0.03125 |    | 0.1  | 1   | 69.27 ± .14   | 66.41 ± .18   |
| µP              | 1    | 0.03125 |    | 0.1  | 1   | 69.26 ± .13   | 66.42 ± .19   |
| NTK             | 0.25 | 1       | 1  | 0.05 | 1   | 47.47 ± .13   | 47.82 ± .04   |
| GP              | 1    | 0.25    | 1  | 0.05 | 1   | 38.92 ± .15   | 47.60 ± .02   |

at all times. Let  $f_Q$  be the function with  $W$  given by  $Q$ . Then

$$f_Q(\xi) = \sum_{(\zeta, q_\zeta) \in Q} q_\zeta K(\zeta, \xi).$$

In our case, the number of possible inputs is too large to instantiate a value  $q$  for every  $\zeta$ , so we gradually grow a dynamic array  $Q$ , which we model as a stack. Then MAML can be implemented as in [Algorithm 4](#).

**Hyperparameter Sweep** We sweep  $\sigma_u$ ,  $\sigma_v$ ,  $\sigma_b$  and  $\eta$  with the following grid for GP and NTK.

- •  $\sigma_u$  : [0.25, 0.5, 1, 2, 4],
- •  $\sigma_v$  : [0.25, 0.5, 1, 2, 4],
- •  $\sigma_b$  : [0.25, 0.5, 1, 2, 4],
- •  $\eta$  : [0.05, 0.1, 0.2, 0.4, 0.8]

Each hyperparameter combination above is used to train for 5 epochs (the first epoch is almost always the best) over 3 random seeds, where each epoch consists of 100 batches of 32 tasks. We take the validation accuracy among all epochs and document the best hyperparameters in Table 4, along with the test accuracy from a 15-seed rerun.

<span id="page-38-0"></span>

## D.2

## Word2Vec Experimental Details

## D.2.1 µP Limit

We shall derive the training algorithm for  $\mu$ P Word2Vec. First, we introduce the notation for word embeddings. We denote  $\Phi^i \stackrel{\text{def}}{=} h(\xi^i)$ . If  $\xi^i$  is a one-hot vector with the  $i^{th}$  element set to 1,  $\Phi^i$  is essentially the  $i^{th}$  column of the weight matrix  $U$ . We also define the following short-hands for the context embedding:  $\Phi^J \stackrel{\text{def}}{=} \mathbb{E}_{j \in J} \Phi^j = h(\xi^J)$ . Similarly,  $V^\top \xi^\tau$  describes a row in  $V$ ; we can define  $\Phi^{\hat{\tau}} \stackrel{\text{def}}{=} \hat{h}(\xi^\tau) \stackrel{\text{def}}{=} V^\top \xi^\tau$  and rewrite the loss function.

L(f(ξ J ), ξτ ) =  log(1 − σ(ΦJ >Φ log σ(ΦJ >Φ τˆ ) (37) τˆ )) τ = i τ 6= i.

Consequently, the backward pass becomes:

$$\Delta\Phi^j = \frac{1}{|J|} \Delta\Phi^J = \frac{\eta}{|J|} \frac{\partial \mathcal{L}}{\partial \Phi^J} = \begin{cases} \frac{\eta}{|J|} \Phi^{\hat{T}} (1 - \sigma(\Phi^{J\top} \Phi^{\hat{T}})) & \tau = i \\ -\frac{\eta}{|J|} \Phi^{\hat{T}} \sigma(\Phi^{J\top} \Phi^{\hat{T}}) & \tau \neq i. \end{cases} \quad (38)$$

Following  $\mu$ P, we initialize  $U_{\alpha\beta} \sim \mathcal{N}(0, \sigma_u n^{-1})$  and  $V_{\alpha\beta} \sim \mathcal{N}(0, \sigma_v n^{-1})$ , where  $n$  is the width of the finite network. (Here the explicit multipliers of  $\sqrt{n}$  in  $U$  and  $1/\sqrt{n}$  in  $V$  cancel out because the network is linear). The tunable hyperparameters are the initialization std  $\sigma_u$  and  $\sigma_v$ , learning rate  $\eta$ 

<!-- page 40 -->

and weight decay ratio  $\gamma$ . Rather than tuning the hyperparameters extensively for each width, we pick some reasonable values and use them for all of our experiments. Specifically, we have  $\sigma_u = \sigma_v = 1$ ,  $\eta = 0.05$  and  $\gamma = 0.001$ .

Again, using [Corollary 6.2](#), we can train the  $\mu$ P limit in the coefficient space of  $\mathbf{u}^\top \in \mathbb{R}^{|\mathcal{V}| \times 2|\mathcal{V}|}, \mathbf{v} \in \mathbb{R}^{|\mathcal{V}| \times 2|\mathcal{V}|},$  with the same “diagonal” initialization:

##  u v >  ←  σuI 0 0 σvI  ,

We can adopt the embedding notation and represent a row of  $\mathbf{u}$  with the embedding coefficient vector  $\Phi^\bullet$  and a column of  $\mathbf{v}$  with  $\Phi^\bullet$ . This is computationally equivalent to training with a hidden size of  $2|\mathcal{V}|$  and with embeddings initialized as rows (or columns) of one-hot vectors. The full algorithm is described in [Algorithm 2](#) and [Algorithm 3](#); in this case, we remove biases and use weight decay with coefficient  $\gamma = 0.001$ . After training, rows of the weight matrix  $\mathbf{u}$  (resp. coefficient matrix  $\mathbf{u}$ ), i.e.  $\Phi^\bullet$  (resp.  $\Phi^\bullet$ ), are taken as the word vectors.

## D.2.2 NTK Limit

In the NTK parametrization,  $V$  and  $U$  in Eq. (33) factor as  $V = \frac{1}{\sqrt{n}}v$  and  $U = u$ , and the learning rate is  $\Theta(1)$ . Each column  $U_{\bullet i}$  of  $U$  is equal to  $h(\xi^i)$ . At any fixed time  $t$ , it is easy to see via Tensor Programs that

$$h_t(\xi^i) = h_0(\xi^i) + \sum_{j \in \mathcal{V}} O(1/\sqrt{n})v_j + O_{coord}(1/n)$$

where  $v_j$  denotes the  $j$ th row of  $v$  at initialization, and where  $O_{coord}(1/n)$  means a vector that is  $O(1/n)$  coordinatewise. Recall that  $U = u$  and  $v$  are initialized with iid standard Gaussian entries. Because  $\xi^i$  is one-hot, this in particular implies  $h_0(\xi^i)$  has standard Gaussian entries, and  $h_0(\xi^i)$  is independent from  $h_0(\xi^j)$  for  $i \neq j$ . Then for any  $i \neq j$ ,

$$\frac{1}{\sqrt{n}} h_t(\xi^i)^\top h_t(\xi^j) - \frac{1}{\sqrt{n}} h_0(\xi^i)^\top h_0(\xi^j) \xrightarrow{\text{a.s.}} 0, \quad \frac{1}{\sqrt{n}} h_0(\xi^i)^\top h_0(\xi^j) \xrightarrow{\text{d}} \mathcal{N}(0, 1)$$

by Law of Large Numbers (or more formally, [Theorem 7.4](#)) and Central Limit Theorem. In other words,  $\frac{1}{\sqrt{n}} h_0(\xi^i)^\top h_0(\xi^j)$  is distributed completely randomly, with no regard to the semantic similarities of  $i$  and  $j$ . Likewise, the inner product in [Eq. \(35\)](#) is random, and the argmax is a uniform sample.<sup>48</sup> Therefore, in the NTK limit, Word2Vec gives random answers and achieves an accuracy of  $\frac{1}{|\mathcal{V}|-3}$ .

<span id="page-39-0"></span>

## E More Detailed Comparison with Deep Mean Field Limits

The key idea of previous works [5, 15, 34, 35, 46] proposing multilayer mean field limits of MLPs is to initialize each  $n \times n$  matrix  $W$  like  $W_{\alpha\beta} \leftarrow F(u_\alpha, v_\beta)/n$  for some function  $F$  and  $u_\alpha \sim Z^u, v_\beta \sim Z^v$  sampled iid for each  $\alpha, \beta \in [n]$ , where  $Z^u$  and  $Z^v$  are some fixed (wrt  $n$ ) random variables. If  $x$  is an activation with approximately iid coordinates distributed like random variable  $Z^x$ , then  $Wx$  looks like  $(Wx)_\alpha \approx \mathbb{E}_{Z^v, Z^x} F(u_\alpha, Z^v) Z^x$  by Law of Large Numbers (LLN), roughly iid across  $\alpha$ . This logic will in fact hold throughout training. For well-chosen  $(F, Z^u, Z^v)$ , this does not get stuck at initialization but this form of initialization is very unnatural. In Nguyen & Pham (2020), this is adapted to iid initialization straightforwardly. For example, this includes  $W_{\alpha\beta} \leftarrow \mathcal{N}(0, 1)/n$ . If  $x$  is as above, then  $(Wx)_\alpha \rightarrow 0$  by LLN because  $W$  is sampled independently from  $x$  at init and has 0 mean. This means that preactivations every layer will vanish coordinatewise to 0, from which it's easy to see that the gradients vanish where there are more than 2 hidden layers. Hence we say that the function gets stuck at initialization. Contrast this  $1/n$  scaling with the more typical  $1/\sqrt{n}$  scaling, i.e.  $W_{\alpha\beta} \leftarrow \mathcal{N}(0, 1)/\sqrt{n}$ , which is what we deal with here. On a technical level, their limit calculation purely goes through LLN, whereas we need to wrestle with Central Limit effects (from the  $1/\sqrt{n}$  scaling) as well.

<span id="page-39-1"></span>48Here the randomness comes from initialization: the argmax is different for different random initializations, but it is fixed throughout training in the large width limit.

<!-- page 41 -->

## F Nuances of the Master Theorem

<span id="page-40-1"></span>**Remark F.1** (Partial derivative). The partial derivative in `ZDot` should be interpreted as follows. By a simple inductive argument,  $Z^x$  for every vector  $x$  in the program is defined *uniquely* as a deterministic function  $\varphi(\hat{Z}^{x^1}, \dots, \hat{Z}^{x^k})$  of some  $x^1, \dots, x^k \in \mathcal{V}$  or introduced by `MatMul` (notationally, we are suppressing the possible dependence on limit scalars  $\hat{\theta}_1, \dots, \hat{\theta}_l$ ). For instance, if in a program we have  $A \in \mathcal{W}, v \in \mathcal{V}, y = Av, x = A^\top y$ , then  $Z^x = \hat{Z}^x + \hat{Z}^v$ , so  $\varphi$  is given by  $\varphi(a, b) = a + b$ . Then

$$\partial Z^x / \partial \hat{Z}^x \stackrel{\text{def}}{=} \partial_i \varphi(\hat{Z}^1, \dots, \hat{Z}^k), \quad \text{and} \quad \partial Z^x / \partial \hat{Z}^z \stackrel{\text{def}}{=} 0 \text{ for any } z \notin \{x^1, \dots, x^k\}.$$

Note this definition depends on the precise way the program is written, not just on the underlying mathematics. For example, if  $y, z \in \mathcal{V}$  and  $x = \phi(W(y + z))$ , then  $Z^x = \phi(\hat{Z}^{W(y+z)})$  so that  $\partial Z^x / \partial \hat{Z}^{Wy} = \partial Z^x / \partial \hat{Z}^{Wz} = 0$ . If instead, we have  $x = \phi(Wy + Wz)$ , then  $Z^x = \phi(\hat{Z}^{Wy} + \hat{Z}^{Wz})$  so that  $\partial Z^x / \partial \hat{Z}^{W(x+y)} = 0$ . However, in both cases,  $\dot{Z}^{W^\top x} = (Z^y + Z^z) \mathbb{E} \phi'(\hat{Z}^{W(y+z)})$ .

**Remark F.2** (Partial derivative expectation). The quantity  $\mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y}}$  is well defined if  $Z^x$  is differentiable in  $\hat{Z}^{W^\top y}$ . However, even if this is not the case, e.g. if  $x = \theta(W^\top y)$  where  $\theta$  is the Heavyside step function, we can still define this expectation by leveraging Stein's lemma:

<span id="page-40-2"></span>In **ZDot**, suppose  $\{W^\top y^i\}_{i=1}^k$  are all elements of  $\mathcal{V}_{W^\top}$  introduced before  $x$ . Define the matrix  $C \in \mathbb{R}^{k \times k}$  by  $C_{ij} \stackrel{\text{def}}{=} \mathbb{E} Z^y Z^y$  and define the vector  $b \in \mathbb{R}^k$  by  $b_i \stackrel{\text{def}}{=} \mathbb{E} \hat{Z}^{W^\top y^i} Z^x$ . If  $a = C^+ b$  (where  $C^+$  denotes the pseudoinverse of  $C$ ), then in **ZDot** we may set

$$\sigma_W^2 \mathbb{E} \frac{\partial Z^x}{\partial \hat{Z}^{W^\top y^i}} = a_i. \quad (39)$$
This definition agrees with the partial derivative expectation by Stein’s lemma when the latter is well defined. Theorem 7.4 holds with this broader definition of partial derivative expectation.

Pseudo-Lipschitz functions are, roughly speaking, functions whose weak derivatives are polynomially bounded.

<span id="page-40-0"></span>**Definition F.3.** A function  $f : \mathbb{R}^k \rightarrow \mathbb{R}$  is called *pseudo-Lipschitz* of degree  $d$  if  $|f(x) - f(y)| \leq C\|x - y\|(1 + \sum_{i=1}^k |x_i|^d + |y_i|^d)$  for some  $C$ . We say  $f$  is pseudo-Lipschitz if it is so for any degree.

Here are some basic properties of pseudo-Lipschitz functions:

- • The norm  $\|\cdot\|$  in **Definition F.3** can be any norm equivalent to the  $\ell_2$  norm, e.g.  $\ell_p, p \geq 1$ , norms. Similarly,  $\sum_{i=1}^k |x_i|^d + |y_i|^d$  can be replaced by  $\|x\|_p^d + \|y\|_p^d$ , for any  $p \geq 1$ .
- • A pseudo-Lipschitz function is polynomially bounded.
- • A composition of pseudo-Lipschitz functions of degrees  $d_1$  and  $d_2$  is pseudo-Lipschitz of degree  $d_1 + d_2$ .
- • A pseudo-Lipschitz function is Lipschitz on any compact set.

We adopt the following assumption for the Master Theorem Theorem 7.4.

<span id="page-40-3"></span>

## Assumption F.4. Suppose

1. 1. If a function  $\phi(; -) : \mathbb{R}^{0+l} \rightarrow \mathbb{R}$  with only parameter arguments is used in *Moment*, then  $\phi$  is continuous in those arguments.
2. 2. Any other function  $\phi(-; -) : \mathbb{R}^{k+l} \rightarrow \mathbb{R}$  with parameters (where  $k > 0$ ) used in *Nonlin* or *Moment* is pseudo-Lipschitz in all of its arguments (both inputs and parameters).

Statement 1 in [Assumption F.4](#) essentially says that if we have scalars  $\theta_1, \dots, \theta_t$  in the program then we can produce a new scalar by applying a continuous function (a weaker restriction than a pseudo-Lipschitz function) to them. Indeed, if  $\theta_1, \dots, \theta_t$  converge almost surely, then this new scalar does too. In our setting, statement 1 is used to allow any loss function whose derivative is continuous. Other versions of the Master Theorem can be found in [52], for example, versions where the we do not assume any smoothness condition at all on the nonlinearities beyond that they be polynomially

<!-- page 42 -->

bounded, in exchange for assuming what’s called a rank stability condition. This rank stability should be generically true, but checking it rigorously is subtle, so we are content with the pseudo-Lipschitz condition in this paper.

## G A Rough Sketch of the Geometry of abc-Parametrizations

By the results of Section 3.2, the stable abc-parametrizations form a polyhedron defined by the inequalities of Theorem 3.3. We call the polyhedron obtained by quotienting Eq. (5) the stable polyhedron. In this section, we remark on some geometric properties of this polyhedron.

First, observe that the stable polyhedron is unbounded (thus, we say *polyhedron* instead of *polytope*). Indeed, given any stable parametrization, for any  $l$ , we can set  $a_l \leftarrow a_l + \theta, b_l \leftarrow b_l - \theta$  for any  $\theta \geq 0$  to obtain another stable parametrization. This corresponds decreasing the layer  $l$  learning rate, so that as  $\theta \rightarrow \infty, W^l$  is not trained.

Second, by Theorem 3.4, the nontrivial parametrizations reside in two facets of the stable polyhedron.

These facets are unbounded for the same reason as above.

Next, we show that NTP (as well as µP) is a vertex on the intersection of these two facets, and NTP and µP are connected by an edge.

Definition G.1. Consider a stable abc-parametrization of the MLP in Eq. (1). We say the body of the

**MLP is *uniformly updated*** if, for some training routine, time  $t \geq 1$ , and input  $\xi$ ,  $\Delta W_t^l x_t^l(\xi) = \Theta(n^{-r})$  for all  $l$  simultaneously, where  $r$  is as defined in [Definition 3.2](#).

In the results of this section below, we assume Assumption H.22.

<span id="page-41-2"></span>**Proposition G.2.** *In a stable abc-parametrization, the MLP body is uniformly updated iff  $r_l = r$  for all  $l \in [L]$ , where  $r_l$  is as defined in [Proposition 5.3](#).*

<span id="page-41-3"></span>Theorem G.3. In NTP, the MLP body is updated uniformly and WL+1 is both initialized and updated maximally. Furthermore, at initialization, f0 converges in distribution49 to a Gaussian Process with nonzero kernel. NTP is the unique (modulo Eq. (5)) stable abc-parametrization with both of these properties.

<span id="page-41-4"></span>**Theorem G.4.** *For any  $r \in [0, 1/2]$ , there is a unique (modulo Eq. (5)) stable abc-parametrization with 1) that value of  $r$  and the property that 2) the MLP body is updated uniformly and  $W^{L+1}$  is both initialized and updated maximally. We call this parametrization the Uniform Parametrization with r-value  $r$ , denoted  $UP_r$ . Its abc values are*

$$a_l = -\frac{1}{2}\mathbb{I}(l=1) + r \ \forall l \in [L], \ a_{L+1} = 1/2; \quad b_l = 1/2 - r; \quad c = 0.$$

In particular,  $\text{UP}_0$  is  $\mu\text{P}$  and  $\text{UP}_{1/2}$  is NTP. For  $r > 1/2$ , such a uniform parametrization is not stable because  $W_0$  would need to be  $\Theta(n^{r-1})$ , which would cause the initial GP to blow up. Thus, geometrically,  $\text{UP}_r, r \in [0, 1/2]$ , form an edge of the stable polyhedron.

We can define the *uniform stable polyhedron* to be the subset of the stable polyhedron corresponding to parametrizations which update the MLP body uniformly. This is isomorphic to the stable polyhedron when  $L = 1$ . Since stable abc-parametrizations with  $L = 1$  has only 3 degrees of freedom, say  $a_1, a_2, b_2$  while we fix  $c = 0$  (via **Eq. (5)**) and  $b_1 = -a_1$ , we can visualize the corresponding stable polyhedron in 3D. However, the nontrivial parametrizations only reside in the boundary of this polyhedron. Because of its unbounded nature, we can project its boundary in 2D and visualize it. This is done in **Fig. 5**.

## H Proofs of Main Results

## H.1 Rigorous Statements of Main Results

Applicable Nonlinearities For technical reasons, in our main results we restrict our attention to the canonical examples of nonlinearities: tanh and relu — or rather, a smooth version of relu called gelu [24] common in transformer models [8]. More precisely,

<span id="page-41-1"></span><span id="page-41-0"></span>

49as is conventional in the machine learning literature, the convergence in distribution we mean here is really

over finite dimensional marginals, i.e.  $(f_0(\xi_1), \dots, f_0(\xi_k)) \xrightarrow{d} (\hat{f}_0(\xi_1), \dots, \hat{f}_0(\xi_k))$  where  $\hat{f}_0$  is the limit GP.

<!-- page 43 -->

<span id="page-42-1"></span>

| 𝑟 > 0                  | Kernel Regime |
|------------------------|---------------|
| 𝑟 = 0 Feature Learning |               |

**Figure 5: 2D Projection of the Boundary of the Uniform Stable Polyhedron (Equivalently, the Boundary of the Stable Polyhedron for  $L = 1$ ).** Here, we label each facet and edge of the graph with **orange text** to indicate the corresponding defining algebraic condition in the  $L = 1$  case (as part of the stable polyhedron, assuming  $c = 0$  and  $b_1 = -a_1$ ), and with **black text** to indicate the verbal interpretation valid for all  $L$  (as part of the uniform stable polyhedron). We obtain the caricature in **Fig. 2** by taking the *nontrivial* subspace of the graph here and quotienting the two facets by their respective points at infinity. *Explanation of some captions: GP limit* means the training dynamics amounts to training only the last layer in the infinite-width limit, starting from a nonzero initial GP. *Body NTK limit* means NTK dynamics except the last layer does not contribute to the NT kernel.

**Definition H.1.** Define  $\sigma$ -gelu to be the function  $x \mapsto \frac{1}{2}xerf(\sigma^{-1}x) + \sigma \frac{e^{-\sigma^{-2}x^2}}{2\sqrt{\pi}} + \frac{x}{2}$ .

 $\sigma$ -gelu is a smooth approximation of relu and is the integral of  $\frac{1}{2}(\operatorname{erf}(\sigma^{-1}x) + 1)$  that is 0 at  $-\infty$ . The large  $\sigma$  is, the smoother  $\sigma$ -gelu is. As  $\sigma \rightarrow 0$ ,  $\sigma$ -gelu converges to relu. We believe our results will hold for generic nonlinearities, but making this precise is outside our scope here. (See [Remark H.15](#) for some discussion).

## Notations and Terminologies

<span id="page-42-0"></span>**Definition H.2 (Big-O Notation).** Given a sequence of scalar random variables  $c = \{c^n \in \mathbb{R}\}_{n=1}^{\infty}$ , we write  $c = \Theta(n^{-a})$  if there exist constants  $A, B$  such that  $An^{-a} \leq |c| \leq Bn^{-a}$  for sufficiently large  $n$ , almost surely<sup>50</sup>. Given a sequence of random vectors  $x = \{x^n \in \mathbb{R}^n\}_{n=1}^{\infty}$ , we say  $x$  has coordinates of size  $\Theta(n^{-a})$  and write  $x = \Theta(n^{-a})$  to mean the scalar random variable sequence  $\{\sqrt{\|x^n\|^2/n}\}_n = \Theta(n^{-a})$ . Similarly for the notations  $O(n^{-a}), \Omega(n^{-a})$ . We use the notations  $\Theta_{\xi}(n^{-a}), O_{\xi}(n^{-a}), \Omega_{\xi}(n^{-a})$  if the hidden constants  $A, B$  are allowed to depend on some object  $\xi$ . For brevity, we will often abuse notation and say  $c$  itself is a random variable or  $x$  itself is a random vector.

Most often, the vector  $x$  will have “approximately iid” coordinates, so the notation  $x = \Theta(n^{-a})$  can be interpreted intuitively to say  $x$  has coordinates of “standard deviation”  $\Theta(n^{-a})$ , which justifies the name.

**Definition H.3.** An *abc-parametrization* is a joint parametrization of an MLP and the learning rate specified by the numbers  $\{a_t, b_t\}_U \cup \{c\}$  as in Eq. (1). Below we will often say *abc-parametrization of an MLP* for short, even though the parametrization affects the learning rate as well. A *training routine* is a combination of learning rate  $\eta n^{-c}$ , training sequence  $\{(\xi_t, y_t)\}_{t \geq 0}$ , and a loss function  $\mathcal{L}(f(\xi), y)$  that is continuously differentiable in the prediction of the model  $\bar{f}(\xi)$ .

**Main Results** We will mainly focus on *stable* parametrizations, defined below, which intuitively means 1) the preactivations  $\{h^l\}_l$  and activations  $\{x^l\}_l$  have  $\Theta(1)$  coordinates at initialization, and 2) their coordinates and the logit  $f(\xi)$  all stay  $O(1)$  (i.e. bounded independent of  $n$ ) throughout the course of SGD.<sup>51</sup> Otherwise, they tend to  $\infty$  with  $n$ , eventually going out of floating point range.

<span id="page-42-3"></span><span id="page-42-2"></span>

<sup>50</sup>Here *almost surely* means *for almost every instantiation of*  $c^1, c^2, \dots$ , i.e. it is with regard to the product probability space generated by all of  $\{c^n\}_{n=1}^\infty$ . In this paper, this probability space will be generated by random initializations of a neural network at every width  $n$ .Very importantly, note the order of the qualifiers: we are saying *for almost every instantiation of*  $c^1, c^2, \dots$ , *for large enough*  $n$ ,  $An^{-a} \leq |c| \leq Bn^{-a}$ .

<sup>51</sup>but they may depend on training time and  $\eta$ ; in particular, it's possible that they diverge with time

<!-- page 44 -->

Indeed, this is an acute and real problem common in modern deep learning, where float16 is necessary to train large models.

<span id="page-43-6"></span><span id="page-43-0"></span>Definition H.4 (Stability). We say an abc-parametrization of an L-hidden layer MLP is stable if

1. 1. For every nonzero input  $\xi \in \mathcal{X}$ ,  
   $$h_0^l(\xi), x_0^l(\xi) = \Theta_\xi(1), \forall l \in [L], \quad \text{and} \quad \mathbb{E} f_0(\xi)^2 = O_\xi(1), \quad (40)$$
   where the expectation is taken over the random initialization.
2. 2. For any training routine, any time  $t \geq 0, l \in [L], \xi \in \mathcal{X}$ , we have  
   $$\Delta h_t^l(\xi), \Delta x_t^l(\xi) = O_*(1), \forall l \in [L], \quad \text{and} \quad f_t(\xi) = O_*(1),$$
   where the hidden constant inside  $O$  can depend on the training routine,  $t, \xi$ , and the initial function values  $f_0(\mathcal{X})$ .<sup>52</sup>

Recall from the main text,

<span id="page-43-4"></span>Definition H.5. For any abc-parametrization, we write r for the quantity r def = min(aL+1 + bL+1, 2aL+1 + c) + c − 1 + l=1 min L [2al + I(l = 1)] .

For example, in NTP,  $r = 1/2$ , while in  $\mu\text{P}$ ,  $r = 0$ . Intuitively,  $r$  is the exponent such that  $\Delta x_t^L(\xi) = \Theta_\xi(n^{-r})$ . Thus, to avoid activation blowup, we want  $r \geq 0$ ; to perform feature learning, we want  $r = 0$ .

<span id="page-43-7"></span><span id="page-43-1"></span>Theorem H.6 (Stability Characterization). Suppose φ is tanh or σ-gelu for sufficiently small σ. An abc-parametrization is stable iff all of the following are true (with intuitions in parentheses):

1. 1. ((pre)activations at initialization are  $\Theta(1)$  and logits are  $O(1)$ )
   $$a_1 + b_1 = 0; \quad a_l + b_l = 1/2, \quad \forall l \in [2, L]; \quad a_{L+1} + b_{L+1} \geq 1/2. \quad (41)$$
2. 2. (features don't blowup, i.e.  $\Delta x_t^l = O(1)$  for all  $l$ )
   $$r \geq 0. \quad (42)$$
3. 3. (logits don't blow up during training, i.e.  $\Delta W_t^{L+1} x_t^L, W_0^{L+1} \Delta x_t^L = O(1)$ )
   $$2a_{L+1} + c \geq 1; \quad a_{L+1} + b_{L+1} + r \geq 1. \quad (43)$$

<span id="page-43-5"></span>Here, r is as defined in Definition H.5.

In Eq. (43),  $\Delta W_t^{L+1}$  turns out to be  $\Theta(n^{-(2a_{L+1}+c)})$  and is correlated with  $x_t^L = \Theta(1)$  such that their product behaves according to Law of Large Numbers; the first inequality says this should not blow up. Similarly,  $W_0^{L+1} = \Theta(n^{-(a_{L+1}+b_{L+1})})$  and it turns out  $\Delta x_t^L = \Theta(n^{-r})$  and they will interact via Law of Large Numbers, so the second inequality says their product shouldn't blow up.

Our main results concern *nontrivial* parametrizations:

**Definition H.7** (Nontrivality). We say an abc-parametrization of an  $L$ -hidden layer MLP is *trivial* if for every training routine,  $f_t(\xi) - f_0(\xi) \xrightarrow{\text{a.s.}} 0$  for any time  $t \geq 1$  and input  $\xi \in \mathcal{X}$  (i.e. the function does not evolve in the infinite-width limit). We say the parametrization is *nontrivial* otherwise.

<span id="page-43-2"></span>**Theorem H.8** (Nontriviality Characterization). *Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . A stable abc-parametrization is nontrivial iff  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ .*

**Definition H.9** (Feature Learning). We say an abc-parametrization of an  $L$ -hidden layer MLP *admits feature learning in the  $l$ th layer* if there exists some training routine such that

$$\Delta x_t^l(\xi) = \Omega_*(1) \quad (44)$$
<span id="page-43-3"></span>

<sup>52</sup>For e.g. the NTK limit,  $f_0$  is a GP, so that we should expect the bounds on  $\Delta h_t^l(\xi), \Delta x_t^l(\xi)$  to depend on  $f_0$ .

<!-- page 45 -->

for some  $t \geq 0, \xi \in \mathcal{X}$ , where the hidden constant inside  $\Omega$  can depend on the training routine,  $t, \xi$  and the initial function values  $f_0(\mathcal{X})$ . We say the parametrization *admits feature learning* if it does so in any layer.

We say the parametrization fixes the lth layer features if for all training routine,

for all  $t \geq 0, \xi \in \mathcal{X}$ . We say the parametrization *fixes all features* if it does so in every layer.

$$\|\Delta x_t^l(\xi)\|^2/n \xrightarrow{\text{a.s.}} 0$$
We make similar definitions as above replacing *feature* with *prefeature* and  $x^l$  with  $h^l$ .

Note that the probabilistic nature of  $\Omega_*(1)$  means that *no feature learning* does not imply *fixing all features* (because  $\Delta x_t^l(\xi)$  can just fluctuate wildly between 0 and infinity), but we will see that in the context of nontrivial stable abc-parametrizations, this is true.

Remark H.10. We note that this is a rather weak notion of “feature learning”, as we only require that the embedding x t L (ξ) changes from its initialization for some scenario, rather than, say for generic scenarios; nor do we speak at all about the “quality” of feature learning, e.g. how it helps downstream tasks. But our proofs (see Appendix H.7) will show that “some scenario” in fact implies much more general scenarios. In addition, we argue that such formal weakness is more than compensated by our experiments, which show that infinite-width limits of feature learning (in the sense defined here) abc-parametrized MLPs outperform finite MLPs and their NTK limits on tasks (namely, Word2Vec and few-shot learning) where feature learning, in the colloquial notion of the phrase, is crucial.

<span id="page-44-1"></span>A somewhat stronger notion of feature learning is that the feature kernel evolves. This is, for example, essential for linear transfer learning such as in self-supervised learning of image data. Definition H.11 (Feature Kernel Evolution). We say an abc-parametrization of an L-hidden layer MLP evolves the lth layer feature kernel if there exists some training routine such that

$$x_t^l(\xi)^\top x_t^l(\zeta)/n - x_0^l(\xi)^\top x_0^l(\zeta)/n = \Omega_*(1)$$

for some  $t \geq 0, \xi, \zeta \in \mathcal{X}$ , where the hidden constant inside  $\Omega$  can depend on the training routine,  $t$ ,  $\xi, \zeta$ , and the initial function values  $f_0(\mathcal{X})$ . We say the parametrization *evolves feature kernels* if it does so in any layer.

We say the parametrization fixes the lth layer feature kernel if for all training routine,

 $x_t^l(\xi)^\top x_t^l(\zeta)/n - x_0^l(\xi)^\top x_0^l(\zeta)/n \xrightarrow{\text{a.s.}} 0$ , as  $n \rightarrow \infty$ ,  
for all  $t \geq 0, \xi, \zeta \in \mathcal{X}$ . We say the parametrization *fixes all feature kernels* if it does so in every layer.  
We make similar definitions as above replacing *feature* with *prefeature* and  $x^l$  with  $h^l$ .

Intuitively, for a stable parametrization, feature kernel evolution should imply feature learning (one can see the contrapositive easily). In fact, we shall see below they are equivalent notions.

<span id="page-44-2"></span>On the other hand, from the NTK example, we know certain limits can be described entirely through kernel gradient descent with some kernel. Appropriately, we make the following definition.

**Definition H.12** (Kernel Regime). We say an abc-parametrization of an  $L$ -hidden layer MLP *is in kernel regime* if there exists a positive semidefinite kernel  $K : \mathcal{X}^2 \rightarrow \mathbb{R}$  such that for every training routine, the MLP function evolves under kernel gradient descent, i.e. there exist random variables  $\hat{f}_t(\xi)$  for each time  $t \geq 0$  and input  $\xi \in \mathcal{X}$  such that, as  $n \rightarrow \infty$ ,<sup>53</sup>

$$\{f_t(\xi)\}_{t \leq T, \xi \in \mathcal{X}} \xrightarrow{d} \{\hat{f}_t(\xi)\}_{t \leq T, \xi \in \mathcal{X}}, \quad \forall T \geq 1,$$
<span id="page-44-4"></span>where  $\overset{d}{\rightarrow}$  denotes convergence in distribution, and

$$\mathring{f}_{t+1}(\xi) = \mathring{f}_t(\xi) - \eta K(\xi, \xi_t) \mathcal{L}'(\mathring{f}_t(\xi_t), y_t), \quad \forall t \geq 0. \quad (45)$$
Observe that, in kernel regime,  $\hat{f}_t(\xi)$  is deterministic conditioned on  $\hat{f}_0(\xi)$ , as evident inductively from Eq. (45). For example, in the NTK limit,  $\{\hat{f}_0(\xi) : \xi \in \mathcal{X}\}$  is a nontrivial Gaussian Process (GP), but the function evolution conditioned on this GP is deterministic.

<span id="page-44-0"></span>All of the concepts defined above are related to each other by the following theorem.

<span id="page-44-3"></span><sup>53</sup>Here because we want to avoid topological issues arising for convergence in distribution of infinite sequences, we only require convergence in distribution jointly in all  $\xi \in \mathcal{X}$  and time  $t$  below some cutoff  $T$  for every finite  $T$ .

<!-- page 46 -->

Theorem H.13 (Classification of abc-Parametrizations). Suppose φ is tanh or σ-gelu for sufficiently small σ. Consider a nontrivial stable abc-parametrization of an L-hidden layer MLP. Then

1. 1. The following are equivalent to  $r = 0$ 
   1. (a) feature learning
   2. (b) feature learning in the Lth layer
   3. (c) feature kernels evolution
   4. (d) feature kernel evolution in the Lth layer
   5. (e) prefeature learning
   6. (f) prefeature learning in the Lth layer
   7. (g) prefeature kernels evolution
   8. (h) prefeature kernel evolution in the Lth layer
2. 2. The following are equivalent to  $r > 0$ 
   1. (a) kernel regime
   2. (b) fixes all features
   3. (c) fixes features in the Lth layer
   4. (d) fixes all feature kernels
   5. (e) fixes feature kernel in the Lth layer
   6. (f) fixes all prefeatures
   7. (g) fixes prefeatures in the Lth layer
   8. (h) fixes all prefeature kernels
   9. (i) fixes prefeature kernel in the Lth layer
3. 3. If there is feature learning or feature kernel evolution or prefeature learning or prefeature kernel evolution in layer  $l$ , then there is feature learning and feature kernel evolution and prefeature learning and prefeature kernel evolution in layers  $l, \dots, L$ .
4. 4. If  $r = 0$ , then for all  $\xi \in \mathcal{X}$ ,  $f_0(\xi) \xrightarrow{\text{a.s.}} 0$  and  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  for some deterministic  $\hat{f}_t(\xi)$ . However, the converse is not true.
5. 5. If  $r > 0$ ,  $a_{L+1} + b_{L+1} + r > 1$  and  $2a_{L+1} + c = 1$ , then we have the Neural Network-Gaussian Process limit.

<span id="page-45-2"></span>In particular, Statement 4 implies that feature learning, at least in our context, is incompatible with Bayesian, distributional perspectives of neural network limits, such as the NNGP limit.

The characterization above then trivially implies the following dichotomy.

Corollary H.14 (Dynamical Dichotomy). For φ being tanh or σ-gelu for sufficiently small σ, a nontrivial stable parametrization of an L-hidden layer MLP either admits feature learning or is in kernel regime, but not both.

<span id="page-45-1"></span>**Remark H.15** (The Role of the  $\phi$  Assumption). The dependence on  $\phi$  being tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$  is only needed to explicitly construct a training routine that leads to feature learning for  $r = 0$ . We expect this should be true for generic  $\phi$ , but we leave this for future work. We expand more on how the  $\phi$  assumption is used below.

<span id="page-45-0"></span>To calculate the infinite width limit of any abc-parametrization rigorously, we only need the nonlinearity to have a polynomially bounded 2nd derivative (or more generally pseudo-Lipschitz, so as to apply the Master Theorem). The specific choice of tanh or gelu is needed to prove the part of the Dynamical Dichotomy that says a limit cannot be simultaneously in kernel regime and in feature learning regime (which, e.g. is not true for linear activation). To do so, we use Properties H.44 and H.47 of tanh and gelu, expanded below. This is really for a more convenient proof, but we believe a more general approach should work for general nonlinearities. Our argument is as follows (this is also overviewed in the start of Appendix H.7): If r = 0, we show that a sufficiently small nonzero learning rate (scaled with width in the corresponding parametrization) in 1 SGD step 1) induces a change in the features but 2) the resulting change in the NN output is not linear in the loss derivative χ. 1) means it’s feature learning, and 2) means it’s not in kernel regime. This argument involves showing certain derivatives of certain expectations with respect to learning rate is positive. In the case of tanh and gelu, this is checked explicitly using Properties H.44 and H.47.

<!-- page 47 -->

**Remark H.16.** The equivalence between kernel regime and fixed feature kernel implies that linear transfer learning is trivialized in any kernel regime limit. This is where the classifier layer of the pretrained network is discarded and a new one (potentially outputting to a new output space) is trained on top of the body of the pretrained network. But we can in fact say more: any *nonlinear* transfer learning, where we replace the classifier layer with a neural network instead of a linear layer, is trivialized as well. In addition, linear or nonlinear transfer learning has no effect even if we finetune the entire network, instead of just the new classification network. The intuitive reason for this is that, as discussed in [Appendix B](#), the effect of  $\Delta x^L(\xi)$  on the output of the MLP is solely through the interaction with  $W_0^{L+1}$ . If  $W^{L+1}, W^{L+2}, \dots$ , are sampled anew, then this effect vanishes. We formalize this below.

<span id="page-46-0"></span>**Theorem H.17** (Kernel Regime Limit Trivializes Transfer Learning). *Suppose  $f$  is an  $L$ -hidden-layer MLP<sup>54</sup> in a stable kernel regime parametrization. Let  $A$  and  $B$  be two training routines.<sup>55</sup>*

*For any  $T, t \geq 0$ ,<sup>56</sup> we define a network<sup>57</sup>  $g_{T;t}$  as follows. Train  $f$  on  $A$  for  $T$  steps to obtain  $f_T$ . Then discard  $W^{L+1}$  in  $f_T$  and extend the body of  $f_T$  into an  $M$ -hidden-layer MLP  $g$ , where  $M \geq L$ .<sup>58</sup> Parametrize and initialize the new weights of  $g$  according to any stable abc-parametrization that extends the parametrization of  $f$ . Train  $g$  on  $B$  for  $t$  steps to obtain  $g_{T;t}$ .*

## Then

1. (Finetuning the whole network) As  $n \rightarrow \infty$ , for any  $\xi \in \mathcal{X}$  and  $T, t \geq 0$ ,

$$g_{T;t}(\xi) - g_{0;t}(\xi) \xrightarrow{\text{a.s.}} 0.$$

2. (Training only the classifier) The above is true even if we define  $g_{T,t}$  by only training the new weights  $W^{L+1}, \dots, W^M$  in  $g$ .

## The Organization for the Proof of Our Main Results Above

Definition H.18. Below, we will abbreviate abc-parametrization of an L-layer MLP to just parametrization. We will call parametrizations satisfying the conditions of Theorem H.6 pseudostable while we try to prove Theorem H.6 (which, in this terminology, says stability and pseudostability are equivalent).

We first characterize stability at initialization and prove Eq. (40) holds iff Eq. (41) (Appendix H.2). Then, we describe the Tensor Program encoding the SGD of an MLP, assuming its parametrization is pseudostable. The Master Theorem then naturally lets us calculate its infinite-width limit. We then divide into the case of r > 0 and r = 0. In the former case, we show the infinite-width limit is described by kernel gradient descent as in Eq. (45). In the latter case, we construct a training routine where feature learning occurs and where the limit is not given by kernel gradient descent for any kernel. Finally, in Appendix H.8, we combine all of our analyses to prove the main results in this section.

<span id="page-46-1"></span>

## H.2

## Stability at Initialization

In this section, we characterize stability at initialization, which will form a foundation for our later results.

<span id="page-46-7"></span>Theorem H.19. Assume φ is not zero almost everywhere. For any parametrization, Eq. (40) holds iff Eq. (41) holds, i.e. the following are equivalent

1. For every nonzero input  $\xi \in \mathcal{X}$ ,

$$h_0^l(\xi), x_0^l(\xi) = \Theta_\xi(1), \forall l \in [L], \quad \text{and} \quad \mathbb{E} f_0(\xi)^2 = O_\xi(1),$$
where the expectation is taken over the random initialization.

<span id="page-46-4"></span><span id="page-46-3"></span><span id="page-46-2"></span>

54the “pretrained network” 55the “pretraining dataset” and the “finetuning dataset” 56the “pretraining time” and “finetuning time” 57the “finetuned network”

<span id="page-46-6"></span><span id="page-46-5"></span>

58If M = L, then this is linear transfer learning where we replace just the last layer of f; otherwise, it’s nonlinear transfer learning.

<!-- page 48 -->

2.  $a_1 + b_1 = 0; \quad a_l + b_l = 1/2, \ \forall l \in [2, L]; \quad a_{L+1} + b_{L+1} \geq 1/2.$ 

*Proof.* Fix an input  $\xi \neq 0$ . Here, because we focus on initialization, we will suppress the time 0 subscript and  $\xi$  dependence of  $h^l, x^l$  to mean  $t = 0$ , applied to  $\xi$ .

Obviously,  $h^1 = W^1\xi$  is a Gaussian vector with  $\mathcal{N}(0, n^{-(a_1+b_1)}\|\xi\|^2)$  coordinates, so  $h^1 = \Theta_\xi(1)$  iff  $a_1 + b_1 = 0$ . Assume  $a_1 + b_1 = 0$ . By Law of Large Numbers,  $\frac{1}{n}\|x\|^2 \xrightarrow{\text{a.s.}} \mathbb{E}\phi(Z^{h^1})^2$  where  $Z^{h^1} = \mathcal{N}(0, \|\xi\|^2)$ . Since  $\phi$  is not almost everywhere zero and  $\xi \neq 0$ , this expectation is nonzero so that  $x^1 = \Theta_\xi(1)$ .

We construct the following Tensor Program: the lone initial vector is  $h^1$ , the initial matrices are  $\widehat{W}^l$ ,  $2 \leq l \leq L$ , and initial scalars  $\theta_l \stackrel{\text{def}}{=} n^{1/2-(a_l+b_l)}$ . We sample  $h_\alpha^1 \sim \mathcal{N}(0, \|\xi\|^2)$  and  $\widehat{W}_{\alpha\beta}^l \sim \mathcal{N}(0, 1/n)$ . Mathematically, we will represent  $W^l = \theta_l \widehat{W}^l$ . The program is then given by

$$x^l = \phi(h^l), \forall l \in [L], \quad \hat{h}^l = \widehat{W}^l x^{l-1}, h^l = \theta_l \hat{h}^l, \forall l \in [2, L],$$

where we used Nonlin, MatMul, and Nonlin (with parameter  $\theta_l$ ).

Suppose  $a_l + b_l = 1/2$  (i.e.  $\theta_l = 1$ ) for all  $2 \leq l \leq L$ . Then,  $Z^{h^l} = Z^{\hat{h}^l} = \mathcal{N}(0, \mathbb{E} \phi(Z^{h^{l-1}})^2)$  for each  $l \leq L$ . Because  $\phi$  is not everywhere zero, this inductively implies  $\mathbb{E}(Z^{h^l})^2 > 0$  (and so also  $\mathbb{E}(Z^{x^l})^2 > 0$ ) for all  $l \leq L$ . By the Master Theorem,  $\frac{1}{n} \|h^l\|^2 \xrightarrow{\text{a.s.}} \mathbb{E}(Z^{h^l})^2$  and  $\frac{1}{n} \|x^l\|^2 \xrightarrow{\text{a.s.}} \mathbb{E}(Z^{x^l})^2$  so this implies  $h^l, x^l = \Theta_\varepsilon(1)$  for all  $l \leq L$  as desired.

Conversely, suppose  $m$  is the smallest  $l \geq 2$  such that  $a_l + b_l \neq 1/2$ . Then by the above reasoning,  $\hat{h}^m = \Theta_\xi(1)$  so  $h^m = \Theta_\xi(n^{1/2-(a_l+b_l)})$  is either blowing up to  $\infty$  or shrinking to 0 with  $n$ . This shows that  $h^l, x^l = \Theta_\xi(1)$  for all  $l \leq L$  iff  $a_1 + b_1 = 0$  and  $a_l + b_l = 1/2$  for all  $2 \leq l \leq L$ .

Finally, if  $a_1 + b_1 = 0$  and  $a_l + b_l = 1/2$  for all  $2 \leq l \leq L$ , then we see  $\mathbb{E} f_0(\xi)^2 = (n^{1/2 - (a_{L+1} + b_{L+1})})^2 \mathbb{E} \|Z^{x^L}\|^2 / n$ . For large  $n$ , this is  $\Theta_\xi((n^{1/2 - (a_{L+1} + b_{L+1})})^2)$  and is  $O_\xi(1)$  iff  $a_{L+1} + b_{L+1} \geq 1/2$ .  $\square$ 

Definition H.20. We say a parametrization is initialization-stable if it satisfies Eq. (40) (or equivalently, Eq. (41)).

<span id="page-47-1"></span>

## H.3 Program Setup

In the next section, we construct the Tensor Program that encodes the training of an L-hidden layer MLP under an abc-parametrization. Here we first describe the initial matrices, vectors, and scalars of the program, along with necessary notations.

We first remark on a simplification we will make to streamline the proof.

**The Size of  $W_0^{L+1}$  vs  $\Delta W_t^{L+1}$**  By construction,  $W_0^{L+1} = \Theta(n^{-(a_{L+1} + b_{L+1})})$ . If  $x_t^L(\xi) = \Theta(1)$  as in a stable parametrization, then  $\Delta W_t^{L+1} = \Theta(n^{-(2a_{L+1} + c)})$ . Therefore, if  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ , then  $W_0^{L+1}$  is at least as large as  $\Delta W_t^{L+1}$ , so that  $W_t^{L+1}$  will stay the same order (in terms of  $n$ ) for all  $t$ . If the reverse inequality is true, then  $W_0^{L+1}$  is smaller than  $W_t^{L+1}$  for  $t \geq 1$ . This in particular implies that the gradients at time 0 is smaller than gradients at subsequent times. For example, we can take  $a_{L+1} + b_{L+1} \rightarrow \infty$  while fixing  $2a_{L+1} + c$ , in which case  $W_0^{L+1} = 0$  and the weight gradients at initialization are all 0 except for that of  $W^{L+1}$ . One can thus think of this as a “lag” in the training dynamics for 1 step.

**Assumption H.21.** *For clarity of the proof, we will assume  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ , i.e.  $W_t^{L+1}$  stays the same order for all  $t$ . The case of  $a_{L+1} + b_{L+1} > 2a_{L+1} + c$ , corresponding to a 1-step “lag” as explained above, can be dealt with similarly. We will remark whenever this requires some subtlety.*

<span id="page-47-0"></span>For the construction of the program and the application of the Master Theorem, we will also assume the following for the rest of this paper.

<!-- page 49 -->

## Initial Matrices, Vectors, Scalars We will assume the parametrization is initialization-stable. For ease of presentation, we also assume the input dimension d = 1.

1. 1. Initial matrices:  $W_0^2, \dots, W_0^l$ , sampled like  $(W_0^l)_{\alpha\beta} \sim \mathcal{N}(0, 1/n)$ .
2. 2. Initial vectors: input layer matrix  $W_0^1 \in \mathbb{R}^{n \times 1}$  and *normalized* output layer matrix  $\widehat{W}_0^{L+1} \stackrel{\text{def}}{=} W_0^{L+1} n^{a_{L+1} + b_{L+1}} \in \mathbb{R}^{1 \times n}$ , sampled like  $(W_0^1)_{\alpha}, (\widehat{W}_0^{L+1})_{\alpha} \sim \mathcal{N}(0, 1)$ .
3. 3. Initial scalars: We define the following scalars (where we explain the intuition in parenthesis). The reader can skip this part on a first read but come back when referred to.
   1. (a) ( $n$  times the scale of coordinates of  $\Delta W_t^l$ ) For  $l \geq 2$ , define
       
      $$\theta_{W^l} \stackrel{\text{def}}{=} n^{-(a_{L+1} + b_{L+1} + c - 1 + 2a_l)}$$
   2. (b) (scale of coordinates of  $\Delta W_t^1$  and  $\Delta h_t^1$ ) Define
       
      $$\theta_1 = \theta_{W^1} \stackrel{\text{def}}{=} n^{-(a_{L+1} + b_{L+1} + c + 2a_1)}$$
   3. (c) (scale of coordinates of  $\Delta W_t^{L+1}$ )
       
      $$\theta_{L+1} = \theta_{W^{L+1}} \stackrel{\text{def}}{=} n^{-2a_{L+1} - c}$$
   4. (d) (scale of  $\Delta h_t^l$  and  $\Delta x_t^l$ ) For  $l \in [L]$ , define
       
      $$\theta_{h^l} = \theta_{x^l} = \theta_l \stackrel{\text{def}}{=} \max_{m \leq l} \theta_{W^m} = \max(\theta_{W^l}, \theta_{l-1}) \quad (46)$$

      $$= n^{-(a_{L+1} + b_{L+1} + c - 1 + \min_{m=1}^l (2a_m + \mathbb{I}(m=1)))}$$

Note that  $\theta_L = n^{-r}$  with  $r$  defined in [Definition H.5](#).

<span id="page-48-2"></span>(e) (scale of  $W_t^{L+1}$ )

$$\theta_f \stackrel{\text{def}}{=} n^{-(a_{L+1} + b_{L+1})}$$
(f) (convenience scalars)

$$\begin{aligned} \theta_{x^{l-1}/h^l} &= \theta_{x^l-1}/\theta_{h^l} \\ \theta_{W^l/h^l} &= \theta_{W^l}/\theta_{h^l} \\ \theta_{W^l x^{l-1}/h^l} &= \theta_{W^l} \theta_{x^{l-1}}/\theta_{h^l} \\ \theta_{L+1/f} &= \theta_{L+1}/\theta_f \\ \theta'_{L+1} &= n\theta_{L+1} = n^{1-2a_{L+1}-c} \\ \theta'_{Lf} &= n\theta_L \theta_f = n^{1-(r+a_{L+1}+b_{L+1})} \end{aligned}$$
(g) Depending on the the value of  $a_{L+1} + b_{L+1}$ , we will also construct the values of  $f$  at initialization as initial scalars. See [Appendix H.4.1](#) for an explanation.

By our assumption that  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ , the pseudostability inequalities of [Theorem H.6](#) imply all of these  $\theta s$  either converge to 0 or stay constant at 1. This means that, assuming appropriate regularity conditions on the nonlinearities and rank stability, we can apply the Master Theorem (if  $\theta$  blows up to  $\infty$  then we can't do that).

**Notations** We use := to more clearly denote assignment happening in the program, as opposed to mathematical equality. To clearly demonstrate the application of Nonlin, we will also freely introduce function symbols  $\Psi$  to put things into Nonlin form.

**Preview of Names for Vectors** In the program, for each  $z \in \{x^l, h^l\}^l$ , we will construct vectors  $\delta z_t(\xi)$  to mathematically represent  $\theta_w^{-1}(z_t(\xi) - z_{t-1}(\xi))$  (intuition: change in  $z$  scaled to have  $\Theta(1)$  coordinates). Similarly, for  $w \in \{W^{L+1}, W^1\}$ , we will construct  $\delta w_t$  to mathematically represent  $\theta_w^{-1}(w_t - w_{t-1})$  (intuition: change in  $w$  scaled to have  $\Theta(1)$  coordinates). Then, mathematically,  $z_t(\xi) = z_{t-1}(\xi) + \theta_z \delta z_t(\xi)$ ,  $w_t = w_{t-1} + \theta_w \delta w_t$ .

We will also construct  $dz$  to mathematically represent  $\theta_f^{-1} \nabla_z f$  (intuition: gradient  $\nabla_z f$  scaled to have  $\Theta(1)$  coordinates). For weight changes, we have the following identity

<span id="page-48-1"></span><span id="page-48-0"></span>
$$W_t^l - W_{t-1}^l = -\eta n^{-c} \chi_{t-1} n^{-2a_l} \theta_f d h_{t-1}^l x_{t-1}^{l-1\top} = -\eta \chi_{t-1} \theta_{W^l} \frac{1}{n} h_{t-1}^l x_{t-1}^{l-1\top}, \quad \forall l \in [2, L], \quad (47)$$
and for  $l = 1$ ,

$$W_t^l - W_{t-1}^l = -\eta n^{-c} \chi_{t-1} n^{-2a_l} \theta_f d h_{t-1}^l \xi_{t-1}^\top = -\eta \chi_{t-1} \theta_{W^l} h_{t-1}^l \xi_{t-1}^\top. \quad (48)$$

and for l = 1,

<!-- page 50 -->

<span id="page-49-0"></span>

## H.4 Program Construction

Here we construct the Tensor Program encoding the SGD of an MLP. We separately describe the first forward and backward passes followed by the later forward and backward passes.

<span id="page-49-1"></span>

## H.4.1 First Forward Pass

For every  $\xi \in \mathcal{X}$ , we compute  $h_0^1(\xi) := W_0^1 \xi \in \mathbb{R}^n$  via Nonlin (as  $\Psi(W_0^1; \xi)$ , where  $\Psi$  is multiplication by  $\xi$ ), and we construct the following vectors via Nonlin and MatMul

**Function Output** The first output is  $f_0(\xi) = W_0^{L+1} x_0^L(\xi)$ , but we will define  $f_0(\xi)$  in the program slightly differently.

**Case when**  $a_{L+1} + b_{L+1} > 1/2$  Then  $f_0(\xi) \xrightarrow{\text{a.s.}} 0$  for all  $\xi \in \mathcal{X}$ . In the program, we will construct  $f_0(\xi)$  as an *initial scalar* mathematically defined by  $W_0^{L+1} x_0^L(\xi)$ .<sup>5960</sup>

**Case when**  $a_{L+1} + b_{L+1} = 1/2$  If  $a_{L+1} + b_{L+1} = 1/2$ , then  $f_0(\xi)$  converges to a nontrivial Gaussian via CLT [49], so we will condition on  $f_0(\xi)$  for all  $\xi \in \mathcal{X}$ . Given values  $g(\xi) \in \mathbb{R}$  for all  $\xi \in \mathcal{X}$ , let  $\mathcal{E}$  be the event that  $f_0(\xi) = \frac{1}{\sqrt{n}} \widehat{W}_0^{L+1} x_0^L(\xi)$  equals  $g(\xi)$  for all  $\xi \in \mathcal{X}$ . The distribution of  $\widehat{W}_0^{L+1}$  conditioned on  $\mathcal{E}$  is given by

$$\widehat{W}_0^{L+1} \stackrel{\text{d}}{=} \varepsilon \sqrt{n} X^+ g + \Pi \widetilde{W}_0^{L+1}$$

where  $\widetilde{W}_0^{L+1}$  is an iid copy of  $\widehat{W}_0^{L+1}$ ,  $g \in \mathbb{R}^{\mathcal{X}}$  is the vector of  $\{g(\xi) : \xi \in \mathcal{X}\}$ ,  $X \in \mathbb{R}^{\mathcal{X} \times n}$  has  $x_0^L(\xi)$  as rows, and  $\Pi$  is the orthogonal projection into the orthogonal complement of the space spanned by  $\{x_0^L(\xi) : \xi \in \mathcal{X}\}$ . Here  $X^+$  denotes the pseudo-inverse of  $X$ .

By standard formulas for pseudo-inverse and orthogonal projection, we can write  $X^+ = \frac{1}{n} X^\top (X X^\top / n)^+, \Pi = I - \frac{1}{n} X^\top (X X^\top / n)^+ X$ .

Let  $\Sigma \stackrel{\text{def}}{=} XX^\top/n$  and  $\gamma \stackrel{\text{def}}{=} (X\widetilde{W}_0^{L+1}/n)$ . Then  $\Pi\widetilde{W}_0^{L+1} = \widetilde{W}_0^{L+1} - X^\top\Sigma^+\gamma$ , and  $\sqrt{n}X^+g = \frac{1}{\sqrt{n}}X^\top\Sigma^+g$ .

By the Master Theorem,  $\gamma \xrightarrow{\text{a.s.}} 0$  because  $\widehat{W}_0^{L+1}$  is independent from  $X$ , and  $\Sigma \xrightarrow{\text{a.s.}} \mathring{\Sigma}$  for some PSD matrix  $\mathring{\Sigma}$ . At this point in the program, all scalars we used (like  $\xi$ ) are constant with  $n$  and can be absorbed into nonlinearities. By the rank stability property of any program without scalars [52], the rank of  $\Sigma$  is fixed for large enough  $n$ , almost surely, so  $\Sigma^+ \xrightarrow{\text{a.s.}} \mathring{\Sigma}^+$  by the continuity of pseudo-inverse on fixed rank matrices.

We will now replace  $\widehat{W}_0^{L+1}$  in the program with

$$\widehat{W}_{\mathcal{E}}^{L+1} \stackrel{\text{def}}{=} X^{\top} \left( \Sigma^{+} \frac{g}{\sqrt{n}} \right) + \widehat{W}_0^{L+1} - X^{\top} (\Sigma^{+} \gamma)$$

constructed using Nonlin, where  $(\Sigma^+ \frac{g}{\sqrt{n}})$  and  $(\Sigma^+ \gamma)$  are finite dimensional and formally considered (collections of) scalars involved as coefficients for linear combination of rows of  $X$ . Since  $\Sigma^+ \frac{g}{\sqrt{n}}, \Sigma^+ \gamma \xrightarrow{\text{a.s.}} 0$ , we have  $Z^{\widetilde{W}_\mathcal{E}^{L+1}} = Z^{\widetilde{W}_0^{L+1}}$ . Intuitively, this means that, even after conditioning on  $f_0 = g$ , the conditional distribution of  $\widetilde{W}_0^{L+1}$  is practically the same as the original distribution. We can then proceed exactly as in the case when  $a_{L+1} + b_{L+1} > 1/2$ , with  $\widehat{W}_\mathcal{E}^{L+1}$  taking the role of  $\widetilde{W}_0^{L+1}$ . The program then encodes the evolution of  $f$  *conditioned on*  $f_0(\xi) = g(\xi), \forall \xi \in \mathcal{X}$ <sup>61</sup>

---

<sup>59</sup>It is completely OK to define an initial scalar using randomness from other parts of the program, as long as this scalar converges almost surely to a deterministic limit

<span id="page-49-4"></span><span id="page-49-3"></span><span id="page-49-2"></span>

<sup>60</sup>We cannot define it using a **Moment** instruction because, intuitively, the mechanism of this convergence is through CLT, not Law of Large Numbers.

<sup>61</sup>Formally, we can also have  $\{g(\xi) : \xi \in \mathcal{X}\}$  as initial scalars, but since they are fixed with  $n$ , they can be absorbed into the Nonlin that defines  $\bar{W}_\varepsilon^{L+1}$ .

<!-- page 51 -->

**Assumption H.23.** For the above reason, we will assume  $a_{L+1} + b_{L+1} > 1/2$ , and remark whenever the case  $a_{L+1} + b_{L+1} = 1/2$  involves subtleties.

## H.4.2 First Backward Pass

Next, we write the backward pass

$$\begin{aligned} dx_0^l(\xi) &:= \widehat{W}_0^{L+1} \\ dh_0^l(\xi) &:= dx_0^l(\xi) \odot \phi'(h_0^l(\xi)) \\ dx_0^{l-1}(\xi) &:= W_0^{L\top} dh_0^l(\xi) \end{aligned}$$

where, recall,  $dz$  mathematically equals  $\theta_f^{-1} \nabla_z f$ .

For  $\xi = \xi_0$  and its label  $y_0$ , we define the first loss derivative as

$$\chi_0 := \mathcal{L}'(f_0(\xi_0), y_0) \xrightarrow{\text{a.s.}} \mathring{\chi}_0(\xi) = \mathcal{L}'(0, y_0)$$

where the convergence is because  $\mathcal{L}'$  is continuous by assumption.

We also define

<span id="page-50-0"></span>
$$\delta W_1^{L+1} := -\eta \chi_0 x_0^L(\xi_0)$$

to represent the (normalized) change in  $W^{L+1}$  due to the first gradient step.

### **H.4.3 $t$ th Forward Pass, $t \geq 1$**

**Overview** We iteratively define  $\delta z_t(\xi)$  to mathematically represent  $\theta_z^{-1}(z_t(\xi) - z_{t-1}(\xi))$ , for  $z \in \{x^l, h^l\}_l$ . Then we eventually set

$$z_t(\xi) := z_0(\xi) + \theta_z \delta z_1(\xi) + \cdots + \theta_z \delta z_t(\xi).$$
Likewise, we will define  $\delta W_t^{L+1}$  so that  $W_t^{L+1} = \theta_f \widehat{W}_0^{L+1} + \theta_{L+1}(\delta W_1^{L+1} + \cdots + \delta W_t^{L+1})$ . In the program, we will not directly use  $W_t^{L+1}$  but instead use

$$\widehat{W}_t^{L+1} := \widehat{W}_0^{L+1} + \theta_{L+1/f}(\delta W_1^{L+1} + \cdots + \delta W_t^{L+1}) \quad (50)$$
where  $\theta_{L+1/f} = \theta_{L+1}/\theta_f$ . Mathematically,  $\widehat{W}_t^{L+1} = \theta_f^{-1} W_t^{L+1}$ .

Recall we shorthand  $z_t = z_t(\xi_t)$  for all  $z \in \{x^l, h^l, dx^l, dh^l\}_l \cup \{f, \chi\}$ .

**The Construction of (Pre)Activations** We start with  $h = h^1$ : By [Eq. \(48\)](#), we have

$$\delta h_t(\xi) := -\eta \chi_{t-1} \xi_{t-1}^\top \xi dh_{t-1} = \Psi(dh_{t-1}; \xi_{t-1}^\top \xi, \eta \chi_{t-1}).$$

(Notationally, recall we freely introduce function symbols Ψ to clarify the way we apply Nonlin).

For higher layers, if  $h = h^l$ ,  $x = x^{l-1}$ , and  $W = W^l$ , then  $h = Wx$ . By [Eq. \(47\)](#), we have, mathematically,

$$\begin{aligned}\theta_h \delta h_t(\xi) &= \theta_x W_{t-1} \delta x_t(\xi) + (W_t - W_{t-1}) x_t(\xi) \\&= \theta_x \left( W_0 \delta x_t(\xi) + \sum_{s=1}^{t-1} (W_s - W_{s-1}) \delta x_t(\xi) \right) + (W_t - W_{t-1}) x_t(\xi) \\&= \theta_x \left( W_0 \delta x_t(\xi) - \eta \theta_W \sum_{s=1}^{t-1} \chi_{s-1} \frac{x_{s-1}^\top \delta x_t(\xi)}{n} dh_{s-1} \right) - \eta \chi_{t-1} \theta_W \frac{x_{t-1}^\top x_t(\xi)}{n} dh_{t-1}\end{aligned}$$

Recall  $\theta_{x/h} = \theta_h^{-1} \theta_x, \theta_{W/h} = \theta_h^{-1} \theta_W, \theta_{XW/h} = \theta_h^{-1} \theta_W \theta_x.$  With  $c_s$  denoting  $\frac{x_s^\top \delta x_t(\xi)}{n}$ , we construct

$$\begin{aligned}\delta h_t(\xi) &:= \theta_{x/h} W_0 \delta x_t(\xi) - \eta \theta_{W/x} \sum_{s=1}^{t-1} \chi_{s-1} c_{s-1} dh_{s-1} - \eta \chi_{t-1} \theta_{W/h} c_{t-1} dh_{t-1} \\&= \Psi(W_0 \delta x_t(\xi), dh_0, \dots, dh_{t-1}; \eta, \theta_{x/h}, \theta_{W/x}, \theta_{W/h}, \{c_s, \chi_s\}_{s=0}^{t-1})\end{aligned}$$

<!-- page 52 -->

If  $x = x^l$ ,  $h = h^l$ , then  $x = \phi(h)$ , and (using  $\theta_x = \theta_h$  (Eq. (46))),

δxt(ξ) := θ h −1 (φ(ht−1(ξ) + θhδht(ξ)) − φ(ht−1(ξ))) = Ψ(ht−1(ξ), δht(ξ); θh)

<span id="page-51-3"></span>(51)

## where Ψ is precisely the difference quotient for the function φ. 62

**The Function Outputs** We do not construct  $f_t(\xi)$  directly, but rather through scalars  $\delta f_t(\xi) = f_t(\xi) - f_{t-1}(\xi)$ , so that

$$f_t(\xi) := f_0(\xi) + \delta f_1(\xi) + \cdots + \delta f_t(\xi).$$
Mathematically,  $\delta f_t(\xi) = \theta_{L+1} \delta W_t^{L+1} x_t^L(\xi) + W_{t-1}^{L+1} \theta_L \delta x_t^L(\xi)$ , but we shall write it slightly differently in the program:

δft(ξ) := θ 0 L+1 δWL+1 t x n t L (ξ) + θ 0 Lf WcL+1 t−1 n δxL t (ξ)

where  $\theta'_{L+1} = n\theta_{L+1}, \theta'_{Lf} = n\theta_L \theta_f$  and  $\widehat{W}_{t-1}^{L+1}$  is constructed in [Eq. \(50\)](#).

### **H.4.4 $t$ th Backward Pass, $t \geq 1$**

In the last layer, we construct

$$dx_t^L(\xi) := \widehat{W}_t^{L+1}.$$

For each  $l = L, \dots, 1$  for  $dh^l$  and  $l = L, \dots, 2$  for  $dx^{l-1}$ , we also calculate

$$\begin{aligned} dh_t^l(\xi) &:= dx_t^l(\xi) \odot \phi'(h_t^l(\xi)) \\ dx_t^{l-1}(\xi) &:= W_0^{l\top} dh_t^l(\xi) - \eta \theta_{W^l} \sum_{s=0}^{t-1} \chi_s c_s x_s^{l-1} \\ &= \Psi(W_0^{l\top} dh_t^l(\xi), x_0^{l-1}, \dots, x_{t-1}^{l-1}; \eta \theta_{W^l}, \{\chi_s, c_s\}_{s=0}^{t-1}) \end{aligned}$$

## where cs = dhl> s dhl n t (ξ) . For ξ = ξt and its label yt, we define63

$$\chi_t := \mathcal{L}'(f_t(\xi_t), y_t).$$

Finally, we compute the (normalized) change in  $W^{L+1}$  after this SGD update.

$$\delta W_{t+1}^{L+1} := -\eta \chi_t x_t^L(\xi_t).$$

<span id="page-51-0"></span>

## H.5 The Infinite-Width Limit

In this section, we describe the  $Z$  random variables (Definition 7.3) corresponding to the vectors of the program constructed above. According to the Master Theorem, each such vector  $z$  will have roughly iid coordinates distributed like  $Z^z$  in the large  $n$  limit.

Let  $\hat{\theta}_\bullet$  denote the limit of any  $\theta_\bullet$  in [Appendix H.3](#). If pseudostability holds, then  $\hat{\theta}_\bullet$  is either 0 or 1 as one can easily verify. We can construct the  $Z$  random variables for each vector in the program, as follows.

## 1. For the first forward and backward passes, we have,

$$\frac{Z^{h_0^l}(\xi) = \xi Z^{W_0^1}, \quad Z^{x_0^l}(\xi) = \phi(Z^{h_0^l}(\xi)), \quad Z^{h_0^{l+1}}(\xi) = Z^{W_0^{l+1}x_0^l}(\xi), \\ Z^{dx_0^L}(\xi) = Z^{\widehat{W}_0^{L+1}}, \quad Z^{dh_0^l}(\xi) = Z^{dx_0^L}(\xi) \phi'(Z^{h_0^l}(\xi)), \quad Z^{dx_0^{l-1}}(\xi) = Z^{W_0^{L+1}dh_0^l}(\xi) } \\ \hline 62 \text{The pseudo-Lipschitzness of } \phi' \text{ assumed in [Assumption H.22](#) implies that } \Psi \text{ here is pseudo-Lipschitz, so that we can ultimately apply our Master Theorem.}$$

<span id="page-51-2"></span><span id="page-51-1"></span>

<sup>63</sup>Here we use **Moment** with the function  $\phi(; f_t(\xi_t)) = \mathcal{L}'(f_t(\xi_t), y_t)$  with no input and one parameter (we absorb  $y_t$  into  $\phi$  since it does not change with  $n$ ). The continuity of  $\mathcal{L}'$  in its first argument satisfies **Assumption F.4**(1), so the Master Theorem can apply.

<!-- page 53 -->

2. For  $z \in \{x^l, h^l\}_l$ , we have

$$Z^{z_t(\xi)} = Z^{z_0(\xi)} + \mathring{\theta}_z Z^{\delta z_1(\xi)} + \cdots + \mathring{\theta}_z Z^{\delta z_t(\xi)} \quad (52)$$
3. For  $l \in [L]$ ,  $x = x^l$ ,  $h = h^l$ , we have  $Z^{\delta x_t(\xi)} = \Psi(Z^{h_{t-1}(\xi)}, Z^{\delta h_t(\xi)}; \mathring{\theta}_h)$  where  $\Psi$  is as in Eq. (51). If  $\mathring{\theta}_h = 0$  (e.g. if  $r > 0$ ), then

<span id="page-52-3"></span><span id="page-52-1"></span>
$$Z^{\delta x_t(\xi)} = \phi'(Z^{h_{t-1}(\xi)}) Z^{\delta h_t(\xi)}. \quad (53)$$

Otherwise,  $\hat{\theta}_h = 1$ , and

$$Z^{\delta x_t(\xi)} = \phi(Z^{h_t(\xi)}) - \phi(Z^{h_{t-1}(\xi)}). \quad (54)$$

4. For  $h = h^1$ , we have

<span id="page-52-2"></span>4. For  $h = h^l$ , we have

$$Z^{\delta h_t(\xi)} = -\eta \mathring{\chi}_{t-1} \xi_{t-1}^\top \xi Z^{dh_{t-1}}.$$
5. For  $l \geq 2, h = h^l, x = x^{l-1}, W = W^l$ , we have

$$Z^{\delta h_t(\xi)} = \dot{\theta}_{x/h} Z^{W_0 \delta x_t(\xi)} - \eta \dot{\theta}_{Wx/h} \sum_{t=0}^{t-2} \dot{\chi}_s Z^{dh_s} \mathbb{E} Z^{x_s} Z^{x_t(\xi)}$$

− η˚χt−1 ˚θW/hZ dht−1 EZ xt−1Z xt(ξ) (55)

where at least one of  $\hat{\theta}_{x/h}$  and  $\hat{\theta}_{W/h}$  equals 1. As usual, here we have the [ZHat-ZDot](#) decomposition of  $Z^{W_0 \delta x_t}(\xi)$ .

<span id="page-52-6"></span>
$$\begin{aligned} Z^{W_0 \delta x_t(\xi)} &= \hat{Z}^{W_0 \delta x_t(\xi)} + \dot{Z}^{W_0 \delta x_t(\xi)} \\ &= \hat{Z}^{W_0 \delta x_t(\xi)} + \sum_{s=0}^{t-1} Z^{dh_s} \mathbb{E} \frac{\partial Z^{\delta x_t(\xi)}}{\partial \hat{Z}^{W_0^\top dh_s}}. \end{aligned}$$

## 6. For last layer weight

<span id="page-52-5"></span>and Z δWL+1 t = −η˚χt−1Z x t−1 (56) L Z WcL+1 t = Z WcL+1 0 + ˚θL+1/f (Z δWL+1 1 + · · · + Z δWL+1 t ) (57) 7. The output deltas have limits

$$\delta \hat{f}_t(\xi) = \hat{\theta}'_{L+1} \mathbb{E} Z^{\delta W_t^{L+1}} Z^{x_t^L(\xi)} + \hat{\theta}'_{Lf} \mathbb{E} Z^{\widehat{W}_{t-1}^{L+1}} Z^{\delta x_t^L(\xi)} \quad (58)$$
and

$$\hat{f}_t(\xi) = \delta \hat{f}_1(\xi) + \cdots + \delta \hat{f}_t(\xi).$$

8. For gradients:

<span id="page-52-0"></span>Z dxL t (ξ) = Z WcL+1 t

$$Z^{dh_t^l(\xi)} = Z^{dx_t^l(\xi)} \phi'(Z^{h_t^l(\xi)})$$

Z dxl−1 t (ξ) = Z Wl> 0 dhl t (ξ) − η˚θWl Xt−1 ˚χsZ x l−1 s EZ dhl sZ dhl t (ξ)

9. Loss derivative

$$\dot{\chi}_t = \mathcal{L}'(\mathring{f}_t, y_0).$$

<span id="page-52-4"></span>The following fact follows from the results of [51] (or can be verified by straightforward calculation) and will be useful for us.

<!-- page 54 -->

If the parametrization is pseudostable, then all the  $\theta_\bullet$  converge to 0 or 1 so [Setup 7.2](#) is satisfied. Therefore, the Master Theorem applies and says that, for any collection of vectors  $v^1, \dots, v^k$  such that  $Z^{v^i}$  is defined above, we have

$$\frac{1}{n} \sum_{\alpha=1}^n \psi(v_\alpha^1, \dots, v_\alpha^k) \xrightarrow{\text{a.s.}} \mathbb{E} \psi(Z^{v^1}, \dots, Z^{v^k})$$

for any pseudo-Lipschitz  $\psi$ . In addition,<sup>64</sup>

$$\delta f_t(\xi) \xrightarrow{\text{a.s.}} \delta \mathring{f}_t(\xi), \quad f_t(\xi) \xrightarrow{\text{a.s.}} \mathring{f}_t(\xi), \quad \chi_t \xrightarrow{\text{a.s.}} \mathring{\chi}_t, \quad \forall \xi \in \mathcal{X}, t \geq 1.$$

We now describe some immediate consequences of this.

<span id="page-53-1"></span>

### H.5.1 Some Immediate Results

**Proposition H.25.** *A pseudostable parametrization is trivial if*

$$2a_{L+1} + c > 1 \quad \text{and} \quad a_{L+1} + b_{L+1} + r > 1.$$

*Proof.* In this case,  $\theta'_{L+1}, \theta'_{Lf}, \theta'_{L,L+1} \rightarrow 0$ , and  $\delta \mathring{f}_t(\xi) = 0$  for all  $t$  and  $\xi \in \mathcal{X}$  by [Eq. \(58\)](#).  $\square$ 

<span id="page-53-2"></span>**Proposition H.26.** *A pseudostable parametrization is stable.*

*Proof.* For a pseudostable parametrization, all of  $\theta$ s converge to 1 or 0, and all of the  $Z^{\delta h_t^l(\xi)}, Z^{\delta x_t^l(\xi)}$  have well defined (finite) limits, which implies  $\Delta h_t^l(\xi), \Delta x_t^l(\xi) = O_*(1), \forall l \in [L]$ , and  $f_t(\xi) = O_*(1)$ .  $\square$ 

<span id="page-53-4"></span>**Proposition H.27.** *Consider a pseudostable parametrization. If  $r > 0$ , then it fixes all (pre)features and all (pre)feature kernels. In addition,  $\Delta W_t^{L+1} \Delta x_t^L(\xi) \xrightarrow{\text{a.s.}} 0$ .*

*Proof.* If  $r > 0$ , then  $\theta_l \rightarrow 0$  for all  $l \in [L]$ , so that for all  $z \in \{x^l, h^l\}_l$ ,  $\Delta z_t(\xi) = z_t(\xi) - z_0(\xi) = \theta_z \delta z_1(\xi) + \dots + \theta_z \delta z_t(\xi)$  has  $\|\Delta z_t(\xi)\|^2/n \xrightarrow{\text{a.s.}} 0$  by [Eq. \(52\)](#) and the Master Theorem, i.e. all features are fixed. Similarly, for any pair  $\xi, \bar{\xi} \in \mathcal{X}$ ,  $z_t(\xi)^\top z_t(\bar{\xi})/n - z_0(\xi)^\top z_0(\bar{\xi})/n \xrightarrow{\text{a.s.}} 0$ , so all feature kernels are fixed. Finally,  $r > 0$  implies  $\theta'_{L,L+1} \rightarrow 0$ , which means  $\Delta W_t^{L+1} \Delta x_t^L(\xi) \xrightarrow{\text{a.s.}} 0$  by the Master Theorem.  $\square$ 

<span id="page-53-3"></span>**Proposition H.28.** *An initialization-stable parametrization with  $r < 0$  is not stable.*

*Proof.* If  $r < 0$ , then there is some  $\ell \in [L]$  such that  $\theta_L \geq \dots \geq \theta_\ell > 1 \geq \theta_{\ell-1} \geq \dots \geq \theta_1$ . For  $h = h^\ell$ ,  $x = x^{\ell-1}$ ,  $W = W^\ell$ , we would have  $\theta_{x/h} = \theta_{\ell-1}/\theta_\ell \rightarrow 0$ ,  $\theta_{W/h} = 1$ , and  $\theta_{Wx/h} = \theta_{W/h} \theta_{\ell-1} \rightarrow 0$ . The Tensor Program up to the definition of  $\delta h_1(\xi_0)$  satisfies the conditions of the Master Theorem. Therefore,  $\|\delta h_1(\xi_0)\|^2/2 \xrightarrow{\text{a.s.}} \mathbb{E}(Z^{\delta h_1(\xi_0)})^2 = \mathbb{E}(\eta \mathring{\chi}_{t-1} Z^{dh_0} \mathbb{E} Z^{x_0} Z^{x_1(\xi_0)})^2$ . If  $\xi_0 \neq 0$ , then  $\mathbb{E}(Z^{dh_0})^2 > 0$ . If  $\eta$  is in addition sufficiently small but nonzero, then  $\mathbb{E} Z^{x_0} Z^{x_1(\xi_0)} \approx \mathbb{E}(Z^{x_0})^2 > 0$ . Therefore, under these conditions, and with a training sequence that has  $\mathring{\chi}_0 \neq 0$ , we have  $\mathbb{E}(\eta \mathring{\chi}_{t-1} Z^{dh_0} \mathbb{E} Z^{x_0} Z^{x_1(\xi_0)})^2 > 0$ , so that  $\delta h_1(\xi_0) = \Theta_{\xi_0}(1)$ . However,  $\Delta h_1(\xi_0) = \theta_h \delta h_1(\xi_0)$  and  $\theta_h = \theta_\ell \rightarrow \infty$ . Hence  $\Delta h_1(\xi_0) \neq O_{\xi_0}(1)$ , as desired.  $\square$ 

<span id="page-53-5"></span>

### H.6 $r > 0$ Implies Kernel Regime

In this section, we analyze the case when  $r > 0$ . Our main result is deriving the corresponding infinite-width kernel gradient descent dynamics ([Theorem H.32](#)). Nothing here depends on  $\phi$  being tanh or  $\sigma$ -gelu.

<span id="page-53-0"></span>

<sup>64</sup>Again, if  $a_{L+1} + b_{L+1} = 1/2$ , remember we are conditioning on  $f_0(\xi), \xi \in \mathcal{X}$ .

<!-- page 55 -->

<span id="page-54-3"></span><span id="page-54-0"></span>**Preliminary Derivations** If  $r > 0$ , then  $\hat{\theta}_l = \hat{\theta}_{W^l} = 0$  for all  $l \in [L]$ , so that we have

$$Z^{h_t^l}(\xi) = Z^{h_0^l}(\xi), Z^{x_t^l}(\xi) = Z^{x_0^l}(\xi), Z^{dh_t^l}(\xi) = Z^{dh_0^l}(\xi), Z^{dx_t^l}(\xi) = Z^{dx_0^l}(\xi), Z^{\widehat{W}_t^{L+1}} = Z^{\widehat{W}_0^{L+1}}$$
for all  $t$  and  $\xi \in \mathcal{X}$ . Let  $\ell \in [L]$  be the unique  $\ell$  such that  $1 = \theta_L/\theta_L = \cdots = \theta_\ell/\theta_L > \theta_{\ell-1}/\theta_L \geq \cdots \geq \theta_1/\theta_L$ . Then for  $l \geq \ell + 1$  and shorthand  $h = h^l$ ,  $x = x^{l-1}$ ,  $W = W^l$ , we have  $\hat{\theta}_{x/h} = 1$ ,  $\hat{\theta}_{Wx/h} = 0$  and, by Eq. (55),

$$\begin{aligned} Z^{\delta h_t(\xi)} &= Z^{W_0 \delta x_t(\xi)} - \eta \mathring{\chi}_{t-1} \hat{\theta}_{W/h} Z^{dh_{t-1}} \mathbb{E} Z^{x_{t-1}} Z^{x_t(\xi)}, \\ &= Z^{W_0 \delta x_t(\xi)} - \eta \mathring{\chi}_{t-1} \hat{\theta}_{W/h} Z^{dh_0(\xi_{t-1})} \mathbb{E} Z^{x_0(\xi_{t-1})} Z^{x_0(\xi)}. \end{aligned} \quad (59)$$
where  $\hat{\theta}_{W/h}$  can be either 0 or 1. For  $l = \ell$ , because  $\theta_h = \theta_l = \max_{m \leq l} \theta_{W^m} = \max(\theta_{W^l}, \theta_{l-1}) = \max(\theta_{W^l}, \theta_x)$  so  $\hat{\theta}_{x/h} = \hat{\theta}_{Wx/h} = 0$  and  $\hat{\theta}_{W/h} = 1$ , we also have

$$\begin{aligned} Z^{\delta h_t(\xi)} &= - \eta \mathring{\chi}_{t-1} Z^{dh_{t-1}} \mathbb{E} Z^{x_{t-1}} Z^{x_t(\xi)} \\ &= - \eta \mathring{\chi}_{t-1} Z^{dh_0(\xi_{t-1})} \mathbb{E} Z^{x_0(\xi_{t-1})} Z^{x_0(\xi)}. \end{aligned} \quad (60)$$
Finally, for all  $l \in [L]$ , we have, by Eq. (53),

$$Z^{\delta x_t(\xi)} = \phi'(Z^{h_{t-1}(\xi)}) Z^{\delta h_t(\xi)} = \phi'(Z^{h_0(\xi)}) Z^{\delta h_t(\xi)}.$$
**Definition H.29.** For  $1 \leq m \leq l$  and  $\xi, \zeta \in \mathcal{X}$ , define

$$\Sigma^{ml}(\xi, \zeta) \stackrel{\text{def}}{=} \mathbb{E} Z^{x_0^m(\xi)} Z^{x_0^m(\zeta)} \times \mathbb{E} \phi'(Z^{h_0^{m+1}(\xi)}) \phi'(Z^{h_0^{m+1}(\zeta)}) \times \cdots \times \mathbb{E} \phi'(Z^{h_0^l(\xi)}) \phi'(Z^{h_0^l(\zeta)}).$$
We also define

$$\Sigma^{0l}(\xi, \zeta) \stackrel{\text{def}}{=} \xi^\top \zeta \times \mathbb{E} \phi'(Z^{h_0^{m+1}(\xi)}) \phi'(Z^{h_0^{m+1}(\zeta)}) \times \cdots \times \mathbb{E} \phi'(Z^{h_0^l(\xi)}) \phi'(Z^{h_0^l(\zeta)})$$
For example,

$$\begin{aligned} \Sigma^{l\ell}(\xi, \zeta) &= \mathbb{E} Z^{x_0^l(\xi)} Z^{x_0^l(\zeta)} \\ \Sigma^{l, l+1}(\xi, \zeta) &= \mathbb{E} Z^{x_0^l(\xi)} Z^{x_0^l(\zeta)} \mathbb{E} \phi'(Z^{h_0^{l+1}(\xi)}) \phi'(Z^{h_0^{l+1}(\zeta)}), \end{aligned}$$
and so on.

**Notation** For brevity, below we will shorthand  $\vartheta_m = \theta_{W^m/h^m}$ . We write  $Z^x \equiv Z^y \pmod{\hat{Z}^{W\bullet}}$  is  $Z^x - Z^y$  is a linear combination of  $\hat{Z}^{Wu}$  for various vectors  $u$ .

**Lemma H.30.** *For any input  $\xi$ , any  $l \geq \ell$ , at any time  $t$ ,*

<span id="page-54-1"></span>
$$Z^{\delta h_t^l(\xi)} \equiv -\eta \mathring{\chi}_{t-1} Z^{dh_0^l(\xi_{t-1})} \sum_{m=\ell-1}^{\ell-1} \mathring{\vartheta}_{m+1} \Sigma^{m,l-1}(\xi_{t-1}, \xi) \pmod{\hat{Z}^{W_0^l} \bullet}. \quad (61)$$

Proof. We proceed by induction.

**Base Case  $l = \ell$ :** this is given by [Eq. \(60\)](#).

Induction: Assume Eq. (61) holds for l − 1, and we shall prove it for l.

To alleviate notation, we write  $x = x_t^{l-1}, \bar{x} = x_{t-1}^{l-1}, x_0 = x_0^{l-1}, h = h_t^{l-1}, \bar{h} = h_{t-1}^{l-1}, h_0 = h_0^{l-1}, \bar{\xi} = \xi_{t-1}, W = W_0^l$ , i.e. we use  $\bullet$  to denote time  $t - 1$  in contrast to  $\bullet$  for time  $t$ , and we suppress layer index. In contrast, we will write  $h_0^l, h_t^l$ , and  $\xi$  for their usual meanings.

First, note that  $Z^{\delta x(\xi)} = \phi'(Z^{\bar{h}(\xi)}) Z^{\delta h(\xi)}$  by [Eq. \(53\)](#). Because  $Z^{\bar{h}(\xi)} = Z^{h_0(\xi)}$ , and, by induction hypothesis,  $Z^{\delta h(\xi)}$  is a scalar multiple of  $Z^{dh_0(\bar{\xi})} = Z^{dx_0(\bar{\xi})} \phi'(Z^{h_0(\bar{\xi})}), Z^{\delta x(\xi)}$  is symbolically solely a function of  $Z^{h_0(\xi)}, Z^{h_0(\bar{\xi})}, Z^{dx_0(\bar{\xi})}$ , all of which are equal to their  $\hat{Z}$  versions (with the last due to [Proposition H.24](#)). Among these, only  $Z^{dx_0(\bar{\xi})} = Z^{W^\top dh_0^l(\bar{\xi})}$  is constructed from matrix multiplication with  $W_0^\top$ . Thus,

<span id="page-54-2"></span>
$$\dot{Z}^{W_0\delta x(\xi)} = Z^{dh_0^l(\bar{\xi})} \mathbb{E} \frac{\partial Z^{\delta x(\xi)}}{\partial Z^{dx_0(\bar{\xi})}} = Z^{dh_0^l(\bar{\xi})} \mathbb{E} \phi'(Z^{h_0(\xi)}) \frac{\partial Z^{\delta h(\xi)}}{\partial Z^{dx_0(\bar{\xi})}}. \quad (62)$$

<!-- page 56 -->

By induction hypothesis,

$$\frac{\partial Z^{\delta h(\xi)}}{\partial Z^{dx_0(\xi)}} = -\eta \mathring{\chi}_{t-1} \phi'(Z^{h_0(\bar{\xi})}) \sum_{m=\ell-1}^{l-2} \mathring{\vartheta}_{m+1} \Sigma^{m,l-2}(\bar{\xi}, \xi).$$

Therefore,

$$\mathbb{E} \phi'(Z^{h_0(\xi)}) \frac{\partial Z^{\delta h(\xi)}}{\partial Z^{dx_0(\xi)}} = -\eta \mathring{\chi}_{t-1} \mathbb{E} \left[ \phi'(Z^{h_0(\xi)}) \phi'(Z^{h_0(\bar{\xi})}) \right] \sum_{m=\ell-1}^{l-2} \mathring{\vartheta}_{m+1} \Sigma^{m,l-2}(\bar{\xi}, \xi).$$

By definition of  $\Sigma^{ml}$ , this equals

$$\mathbb{E} \phi'(Z^{h_0(\xi)}) \frac{\partial Z^{\delta h(\xi)}}{\partial Z^{dx_0(\xi)}} = -\eta \mathring{\chi}_{t-1} \sum_{m=\ell-1}^{l-2} \mathring{\vartheta}_{m+1} \Sigma^{m,l-1}(\bar{\xi}, \xi).$$

Plugging this back into Eq. (62), we get

<span id="page-55-1"></span>
$$\dot{Z}^{W_0 \delta x(\xi)} = -\eta \mathring{\chi}_{t-1} Z^{dh_0^l(\bar{\xi})} \sum_{m=\ell-1}^{l-2} \mathring{\vartheta}_{m+1} \Sigma^{m,l-1}(\bar{\xi}, \xi). \quad (63)$$

Finally, by Eq. (59),

$$\begin{aligned} Z^{\delta h_t^l(\xi)} &= \dot{Z}^{W_0 \delta x(\xi)} - \eta \mathring{\chi}_{t-1} \mathring{\vartheta}_l Z^{dh_0^l(\bar{\xi})} \mathbb{E} Z^{x_0(\bar{\xi})} Z^{x_0(\xi)} \\ &= \dot{Z}^{W_0 \delta x(\xi)} - \eta \mathring{\chi}_{t-1} \mathring{\vartheta}_l Z^{dh_0^l(\bar{\xi})} \Sigma^{l-1,l-1}(\bar{\xi}, \xi). \end{aligned}$$

Together with Eq. (63), this completes the induction.  $\square$ 

<span id="page-55-2"></span>**Lemma H.31.** *Assume pseudostability,  $r > 0$ , and  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ . If  $\hat{\theta}_{L+1/f} = 1$  then  $\hat{\theta}'_{Lf} = 0$ .*

*Proof.*  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$  iff  $\theta_{L+1} \leq \theta_f$ . So  $\hat{\theta}_{L+1/f} = 1$  implies  $\theta_{L+1} = \theta_f$ . By pseudostability,  $n\theta_{L+1} \leq 1$ . Since  $\theta_L = n^{-r}$ , we have  $\theta'_{Lf} = n \cdot n^{-r} \cdot \theta_f = n^{-r} \cdot n\theta_{L+1} < 0$  since  $r > 0$ . Therefore  $\hat{\theta}'_{Lf} = 0$ .  $\square$ 

<span id="page-55-0"></span>**Theorem H.32.** *Consider a pseudostable parametrization. At any time  $t$ , for any input  $\xi \in \mathcal{X}$ , we have*

$$\delta \hat{f}_t(\xi) = -\eta \mathring{\chi}_{t-1} \Sigma(\xi_{t-1}, \xi),$$

where the kernel  $\Sigma$  is defined for any  $\xi, \zeta \in \mathcal{X}$  by

$$\Sigma(\zeta, \xi) \stackrel{\text{def}}{=} \hat{\theta}'_{L+1} \Sigma^{LL}(\zeta, \xi) + \hat{\theta}'_{Lf} \sum_{m=\ell-1}^{L-1} \mathring{\vartheta}_{m+1} \Sigma^{mL}(\zeta, \xi).$$

Observe that in the NTK parametrization,  $\ell = 1$ , and  $\hat{\theta}'_{L+1} = \hat{\theta}'_{Lf} = \mathring{\vartheta}_{m+1} = 1$  for all  $m$ , so  $\Sigma = \sum_{m=0}^L \Sigma^{mL}$  is precisely the NTK (for MLP without biases).

*Proof.* By Eqs. (57) and (58),

$$\begin{aligned} \delta \hat{f}_t(\xi) &= \hat{\theta}'_{L+1} \mathbb{E} Z^{\delta W_t^{L+1}} Z^{x_t^L(\xi)} + \hat{\theta}'_{Lf} \mathbb{E} Z^{\widehat{W}_{t-1}^{L+1}} Z^{\delta x_t^L(\xi)} \\ Z^{\widehat{W}_t^{L+1}} &= Z^{\widehat{W}_0^{L+1}} + \hat{\theta}'_{L+1/f} (Z^{\delta W_1^{L+1}} + \cdots + Z^{\delta W_t^{L+1}}). \end{aligned}$$

Now by Lemma H.31, either  $\hat{\theta}_{L+1/f} = 0$  or  $\hat{\theta}'_{Lf} = 0$ . In both cases,  $(Z^{\delta W_1^{L+1}} + \cdots + Z^{\delta W_t^{L+1}})$  contributes 0 to  $\delta \hat{f}_t(\xi)$ . So we can replace  $Z^{\widehat{W}_{t-1}^{L+1}}$  with  $Z^{\widehat{W}_0^{L+1}}$  above, and write

$$\delta \hat{f}_t(\xi) = \hat{\theta}'_{L+1} \mathbb{E} Z^{\delta W_t^{L+1}} Z^{x_t^L(\xi)} + \hat{\theta}'_{Lf} \mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{\delta x_t^L(\xi)}.$$

<!-- page 57 -->

If Eq. (61) is true for  $l = L$ , then

$$\mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{\delta x_t^L(\xi)} = -\eta \mathring{\chi}_{t-1} \mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{dh_0^L(\xi_{t-1})} \phi'(Z^{h_0^L(\xi)}) \sum_{m=\ell-1}^{L-1} \mathring{\vartheta}_{m+1} \Sigma^{m,L-1}(\xi_{t-1}, \xi)$$

where the contributions from  $\hat{Z}^{W_0^L \bullet}$  in  $Z^{\delta x_t^L(\xi)}$  vanish as they are independent from  $Z^{\widehat{W}_0^{L+1}}$ . Since  $Z^{dh_0^L(\xi)} = Z^{\widehat{W}_0^{L+1}} \phi'(Z^{h_0^L(\xi)})$ , we continue

$$\begin{aligned} \mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{\delta x_t^L(\xi)} &= -\eta \mathring{\chi}_{t-1} \mathbb{E} \left( Z^{\widehat{W}_0^{L+1}} \right)^2 \phi'(Z^{h_0^L(\xi_{t-1})}) \phi'(Z^{h_0^L(\xi)}) \sum_{m=\ell-1}^{L-1} \mathring{\vartheta}_{m+1} \Sigma^{m,L-1}(\xi_{t-1}, \xi) \\ &= -\eta \mathring{\chi}_{t-1} \sum_{m=\ell-1}^{L-1} \mathring{\vartheta}_{m+1} \Sigma^{mL}(\xi_{t-1}, \xi). \end{aligned}$$

Similarly, by Eq. (56),

$$\begin{aligned} \mathbb{E} Z^{\delta W_t^{L+1}} Z^{x_t^L(\xi)} &= -\eta \mathring{\chi}_{t-1} \mathbb{E} Z^{x_{t-1}^L(\xi_{t-1})} Z^{x_t^L(\xi)} \\ &= -\eta \mathring{\chi}_{t-1} \mathbb{E} Z^{x_0^L(\xi_{t-1})} Z^{x_0^L(\xi)} = -\eta \mathring{\chi}_{t-1} \Sigma^{LL}(\xi_{t-1}, \xi). \end{aligned}$$

Altogether, these prove the desired claim.  $\square$ 

<span id="page-56-3"></span>**Corollary H.33.** *A pseudostable parametrization with  $r > 0$  is nontrivial iff  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ .*

*Proof.* The kernel  $\Sigma$  in Theorem H.32 is nonzero iff  $\theta'_{L+1}$  or  $\theta'_{Lf}$  is 1, which is equivalent to saying  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ .  $\square$ 

<span id="page-56-2"></span>**Corollary H.34.** *An initialization-stable parametrization with  $r > 0$  but  $a_{L+1} + b_{L+1} + r < 1$  or  $2a_{L+1} + c < 1$  is not stable.*

*Proof.* If  $a_{L+1} + b_{L+1} + r < 1$  or  $2a_{L+1} + c < 1$ , then  $\theta'_{L+1} \rightarrow \infty$  or  $\theta'_{Lf} \rightarrow \infty$ . Clearly, from the definition,  $\Sigma^{mL}(\xi, \xi) > 0$  for any  $\xi \neq 0$  and  $m \in [0, L]$ . All of our reasoning leading up to Theorem H.32 applied at  $t = 1$  holds, so Theorem H.32 (along with the Master Theorem) implies  $|\delta f_t(\xi)| \xrightarrow{\text{a.s.}} \infty$ .  $\square$ 

<span id="page-56-1"></span>**Corollary H.35.** *If  $a_{L+1} + b_{L+1} + r > 1$  and  $2a_{L+1} + c = 1$ , then for all  $\xi \in \mathcal{X}$ ,  $\mathring{f}_t(\xi) \xrightarrow{\text{a.s.}} 0$  and  $\delta \mathring{f}_t(\xi) = -\eta \mathring{\chi}_{t-1} \Sigma^{LL}(\xi_{t-1}, \xi)$ , i.e. we have the Neural Network-Gaussian Process (NNGP) limit.*

Conventionally, the NNGP limit is associated with only training the last layer and nothing else. This result says that the same limit can be achieved if we train the body of the network slightly, so that  $\Delta x_t^L$  does not interact with  $W_0^{L+1}$  enough (embodied in the inequality  $a_{L+1} + b_{L+1} + r > 1$ ) to cause changes in  $f_t$ .

*Proof.* The premise implies  $\theta'_{L+1} = 1$  and  $\theta'_{Lf} = 0$ , and the rest follows from Theorem H.32.  $\square$ 

**Remark H.36.** We have assumed for simplicity of the proof that  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ . If this is not the case, then we can easily see Corollary H.35 applies anyway.

<span id="page-56-0"></span>

## H.7 $r = 0$ Implies Feature Learning

In this section, we assume  $r = 0$  and show any such pseudostable parametrization 1) admits (pre)feature learning and (pre)feature kernel evolution, and 2) is *not* in kernel regime (Theorem H.51). The overarching logic goes like this.

1. 1. The Master Theorem shows that the specific entry  $\frac{1}{n} \|x_1^L(\xi_0)\|^2$  of the feature kernel converges to  $\mathbb{E}(Z^{x_1^L(\xi_0)})^2$ . If the learning rate  $\eta = 0$ , then  $x_1^L(\xi_0) = x_0^L$  and  $\mathbb{E}(Z^{x_1^L(\xi_0)})^2 = \mathbb{E}(Z^{x_0^L})^2$ . We hope to say that as  $\eta$  increases,  $\mathbb{E}(Z^{x_1^L(\xi_0)})^2$  moves away

<!-- page 58 -->

from  $\mathbb{E}(Z^{x_0^L})^2$ , which would imply feature kernel evolution in layer  $L$ . To do so, we compute  $\partial_\eta^2 \mathbb{E}(Z^{x_1^L}(\xi_0))^2$  evaluated at  $\eta = 0$  and show it is nonzero (it turns out  $\partial_\eta$  vanishes, so the next best thing is  $\partial_\eta^2$ ). This then also implies feature learning in layer  $L$ . Analogous results for prefeatures and for other layers can be derived similarly.

1. 2. If the parametrization is in the kernel regime with kernel  $K$ , the first step of SGD in the large width limit would look like  $\hat{f}_1(\xi) - \hat{f}_0(\xi) = -\eta \hat{\chi}_0 K(\xi, \xi_0)$ ; in particular,  $\hat{f}_1(\xi) - \hat{f}_0(\xi)$  is linear in  $\eta$ . To show that a pseudostable parametrization with  $r = 0$  is not in the kernel regime, we will show  $\partial_\eta^3(\hat{f}_1(\xi) - \hat{f}_0(\xi)) = \partial_\eta^3 \hat{f}_1(\xi)$  is nonzero. (It turns out  $\partial_\eta^2$  vanishes, so the next best thing is  $\partial_\eta^3$ ).

To calculate these η derivatives, we will derive recurrence relations involving quantities defined below (see Lemma H.38 and Theorem H.41).

## Setup and Notation First, write

<span id="page-57-1"></span>Z t l def = Z h l t (ξ0) ,Zˆl t def = ZˆWlx l−1 t (ξ0) ,Z˜l 0 def = Z dxl 0 .

Note that  $\hat{Z}_0^l$  is a centered Gaussian independent from  $\hat{Z}_0^l = Z_0^l$ . Then we define

$$\gamma^l(\eta) \stackrel{\text{def}}{=} \mathbb{E} \phi(Z_0^l) \phi(Z_1^l), \quad \gamma_{11}^l(\eta) \stackrel{\text{def}}{=} \mathbb{E} \phi'(Z_0^l) \phi'(Z_1^l), \quad \gamma_{02}^l(\eta) \stackrel{\text{def}}{=} \mathbb{E} \phi(Z_0^l) \phi''(Z_1^l)$$

$$\gamma_{20}^l(\eta) \stackrel{\text{def}}{=} \mathbb{E} \phi''(Z_0^l) \phi(Z_1^l), \quad \lambda^l(\eta) \stackrel{\text{def}}{=} \mathbb{E} \phi(Z_1^l)^2$$
where the dependence on  $\eta$  is from  $Z_1^l$ . Naturally, since  $\phi$  and  $\phi'$  are not almost everywhere zero, we have  $\gamma^l(0), \lambda^l(0), \gamma_{11}^l(0) > 0$ . Note at  $\eta = 0$ , we have  $Z_1^l = Z_0^l$ , so  $\gamma^l(0) = \lambda^l(0) = \mathbb{E} \phi(Z_0^l)^2$ . Observe that  $(\hat{Z}_1^l, \hat{Z}_0^l)$  is jointly Gaussian with mean zero and covariance

$$\Gamma^l(\eta) \stackrel{\text{def}}{=} \begin{pmatrix} \lambda^l(\eta) & \gamma^l(\eta) \\ \gamma^l(\eta) & \lambda^l(0) \end{pmatrix}. \quad (64)$$
WLOG, for simplicity of notation, we assume we choose a training routine such that  $\hat{\chi}_0 = 1$ . We assume  $\xi_0 \neq 0$ .

**Lemma H.37.** *With the setup above, we have*

$$Z_0^{\ell-1} = Z_1^{\ell-1}, \dots, Z_0^1 = Z_1^1,$$
and

$$Z_1^l = \hat{Z}_1^l + \eta \beta^l \tilde{Z}_0^l \phi'(Z_0^l), \quad \forall l \in [\ell, L],$$
where  $\beta^l$  is defined recursively by

$$\begin{aligned} \beta^l &= \beta^l(\eta) \stackrel{def}{=} -\gamma^{l-1}(\eta) + \beta^{l-1}(\eta) \gamma_{11}^{l-1}(\eta) \\ \beta^{\ell-1}(\eta) &\stackrel{def}{=} 0. \end{aligned}$$

*Additionally,  $\beta^l(0) < 0$  for all  $l \geq \ell$ .*

*Proof.* Straightforward calculation using Moment and Zdot. Here,  $-\gamma^{l-1}(\eta)$  comes from  $\Delta W_1^l x_1^1(\xi_0)$  and  $\beta^{l-1}(\eta) \gamma_{11}^{l-1}(\eta)$  comes from  $\dot{Z}^{h_1^l}(\xi_0)$ . Since  $\gamma^l(0), \gamma_{11}^{l-1}(0) > 0$  for all  $l$ , the recurrence on  $\beta^l$  implies that  $\beta^l(0) < 0$  for all  $l \geq \ell$ .  $\square$ 

### **H.7.1 Deriving Recurrence Relations on $\partial_\eta \lambda^l, \partial_\eta \gamma^l, \partial_\eta^2 \lambda^l, \partial_\eta^2 \gamma^l$**

<span id="page-57-0"></span>Below, we derive the recurrence relations required for our main result. They depend on the following constants.

<!-- page 59 -->

**Lemma H.38.** *With the setup above, we have, for all  $l \in [L]$ ,*

<span id="page-58-2"></span>
$$\begin{aligned}\partial_\eta \lambda^l(0) &= \frac{1}{2} \kappa_1^l \partial_\eta \lambda^{l-1}(0) \\ \partial_\eta \gamma^l(0) &= \frac{1}{2} \gamma_{02}^l \partial_\eta \lambda^{l-1}(0) + \gamma_{11}^l \partial_\eta \gamma^{l-1}(0).\end{aligned}\tag{65}$$

*Proof.* We first derive the recurrence on  $\partial_\eta \lambda^l$ . By [Lemma H.39](#) below, we have

$$\partial_\eta \lambda^l = 2 \mathbb{E} \phi(Z_1^l) \partial_\eta \phi(Z_1^l) + \frac{1}{2} \mathbb{E}(\phi^2)''(Z_1^l) \partial_\eta \lambda^{l-1}.$$

Note the second item in the sum evaluated at  $\eta = 0$  is exactly the RHS of [Eq. \(65\)](#). For the first item, since

$$\partial_\eta \phi(Z_1^l) = \phi'(Z_1^l) (\beta^l \tilde{Z}_0^l \phi'(Z_0^l) + \eta \tilde{Z}_0^l \phi'(Z_0^l) \partial_\eta \beta^l),\tag{66}$$

we compute

$$\mathbb{E} \phi(Z_1^l) \partial_\eta \phi(Z_1^l) = \mathbb{E} \phi(Z_1^l) \phi'(Z_1^l) (\beta^l \tilde{Z}_0^l \phi'(Z_0^l) + \eta \tilde{Z}_0^l \phi'(Z_0^l) \partial_\eta \beta^l).$$

At  $\eta = 0$ ,  $Z_1^l = Z_0^l$ , so that  $\tilde{Z}_0^l$  is independent from everything else in the expectation. This implies the expectation is 0 and yields the recurrence for  $\partial_\eta \lambda^l(0)$ .

For  $\partial_\eta \gamma^l$ , let  $\Sigma = \Sigma(\eta) \stackrel{\text{def}}{=} \begin{pmatrix} \gamma_{02}^l & \gamma_{11}^l \\ \gamma_{11}^l & \gamma_{20}^l \end{pmatrix}$ . With  $\Gamma^{l-1}$  as in [Eq. \(64\)](#), we have

$$\partial_\eta \gamma^l = \mathbb{E} \phi(Z_0^l) \partial_\eta \phi(Z_1^l) + \frac{1}{2} \langle \Sigma, \partial_\eta \Gamma^{l-1} \rangle$$

By same reasoning as in [Eq. \(65\)](#), the first term of this sum is zero when evaluated at  $\eta = 0$ . Since  $\partial_\eta \Gamma^{l-1}(\eta) \stackrel{\text{def}}{=} \begin{pmatrix} \partial_\eta \lambda^{l-1}(\eta) & \partial_\eta \gamma^{l-1}(\eta) \\ \partial_\eta \gamma^l(\eta) & 0 \end{pmatrix}$ , we have

$$\partial_\eta \gamma^l = \frac{1}{2} \langle \Sigma, \partial_\eta \Gamma^{l-1} \rangle = \frac{1}{2} \gamma_{02}^l \partial_\eta \lambda^{l-1} + \gamma_{11}^l \partial_\eta \gamma^{l-1}.$$

□

<span id="page-58-1"></span>**Lemma H.39.** *Consider a twice continuously differentiable  $f$  and Gaussian vector  $Z \sim \mathcal{N}(0, \Sigma)$  such that  $f$  and  $\Sigma$  both depend on a parameter  $\eta$ . Then*

$$\partial_\eta \mathbb{E} f(Z) = \mathbb{E} \partial_\eta f(Z) + \frac{1}{2} \langle \mathbb{E} \nabla^2 f(z), \partial_\eta \Sigma \rangle,$$

where  $\nabla^2$  denotes Hessian wrt  $z$ , and  $\langle, \rangle$  denotes trace inner product of matrices.

*Proof.* Let  $p(z)$  denote the PDF of  $Z$ . We have

$$\partial_\eta \mathbb{E} f(Z) = \partial_\eta \int f(z) p(z) dz = \int \partial_\eta f(z) p(z) dz + \int f(z) \partial_\eta p(z) dz$$

The first integral is  $\mathbb{E} \partial_\eta f(Z)$ . The second integral can be rewritten using integration-by-parts as  $\langle \mathbb{E} \nabla^2 f(z), \partial_\eta \Sigma \rangle$ . (e.g. see [Lemma F.18](#) of [56]) □

We then easily have

<span id="page-58-3"></span>**Theorem H.40.** *For all  $l \in [L]$ ,*

$$\partial_\eta \gamma^l(0) = \partial_\eta \lambda^l(0) = 0.$$

*Proof.* For  $l < \ell$ , we obviously have  $\partial_\eta \gamma^l(\eta) = \partial_\eta \lambda^l(0) = 0$  for all  $\eta$ . Then this follows from [Lemma H.38](#) and a simple induction. □

<span id="page-58-0"></span>Unfortunately, this means that the first  $\eta$  derivative doesn't give us what we need. So we try the second derivative, which will turn out to work.

<!-- page 60 -->

**Theorem H.41.** For all  $l < \ell$ ,  $\partial_\eta^2 \lambda^l(0) = \partial_\eta^2 \gamma^l(0) = 0$ , and for all  $l \geq \ell$ ,

$$\begin{aligned}\partial_\eta^2 \lambda^l(0) &= C \kappa_2^l + \frac{1}{2} \kappa_1^l \partial_\eta^2 \lambda^{l-1}(0) \\ \partial_\eta^2 \gamma^l(0) &= C \kappa_3^l + \frac{1}{2} \gamma_{02}^l(0) \partial_\eta^2 \lambda^{l-1}(0) + \gamma_{11}^l(0) \partial_\eta^2 \gamma^{l-1}(0),\end{aligned}$$

where  $C = 2(\beta^l(0))^2 \mathbb{E}(\tilde{Z}_0^l)^2 > 0$ .

*Proof.* We start with the  $\partial_\eta^2 \lambda^l(0)$  recurrence. For  $l \geq \ell$ ,  $\partial_\eta^2 \lambda^l$  is a sum of 3 terms, representing 1) 2 derivatives in the integrand, 2) 2 derivatives in the Gaussian variance, and 3) 1 derivative each. When evaluated at  $\eta = 0$ , only the first two terms survive because  $\partial_\eta \lambda^{l-1}(0) = 0$  by **Theorem H.40**:

$$\partial_\eta^2 \lambda^l(0) = \mathbb{E} \partial_\eta^2 \phi^2(Z_1^l)|_{\eta=0} + \frac{1}{2} \mathbb{E}(\phi^2)''(Z_0^l) \partial_\eta^2 \lambda^{l-1}(0).$$

Now

$$\begin{aligned}\mathbb{E} \partial_\eta^2 \phi^2(Z_1^l) &= 2\partial_\eta(\mathbb{E} \phi(Z_1^l) \phi'(Z_1^l)(\beta^l \tilde{Z}_0^l \phi'(Z_0^l) + \eta \tilde{Z}_0^l \phi'(Z_0^l) \partial_\eta \beta^l)) \\ &= 2\mathbb{E}(\phi^2)''(Z_1^l)(\beta^l \tilde{Z}_0^l \phi'(Z_0^l) + \eta \tilde{Z}_0^l \phi'(Z_0^l) \partial_\eta \beta^l)^2 + \cdots\end{aligned}$$

where other terms appear in this sum but they vanish at  $\eta = 0$  because  $\tilde{Z}_0^l$  appears unpaired in the expectation. Thus,

$$\mathbb{E} \partial_\eta^2 \phi^2(Z_1^l)|_{\eta=0} = 2(\beta^l(0))^2 \mathbb{E}(\tilde{Z}_0^l)^2 \mathbb{E}(\phi^2)''(Z_0^l) \phi'(Z_0^l)^2.$$

Plugging this back in, we get the recurrence on  $\partial_\eta^2 \lambda^l(0)$ .

The  $\partial_\eta^2 \gamma^l(0)$  recurrence is derived similarly.  $\square$ 

The following result will be useful for showing  $\partial_\eta^3 f_1(\xi_0) \neq 0$ .

<span id="page-59-1"></span>**Theorem H.42.** *Define*

$$\kappa_3^l \stackrel{\text{def}}{=} \mathbb{E} [\phi'''(Z_0^l) \phi'(Z_0^l)^3], \quad \gamma_{13}^l \stackrel{\text{def}}{=} \mathbb{E} \phi'(Z_0^l) \phi'''(Z_0^l), \quad \gamma_{22}^l \stackrel{\text{def}}{=} \mathbb{E} \phi''(Z_0^l)^2.$$

Then for all  $l \geq \ell$ ,

$$\partial_\eta^2 \gamma_{11}^l(0) = C \kappa_3^l + \frac{1}{2} \gamma_{13}^l \partial_\eta^2 \lambda^{l-1}(0) + \gamma_{22}^l \partial_\eta^2 \gamma^{l-1}(0),$$

where  $C = 2(\beta^l(0))^2 \mathbb{E}(\tilde{Z}_0^l)^2 > 0$ .

*Proof.* Similar to the proof of **Theorem H.41**.  $\square$ 

The following result will be useful for showing prefeature kernel evolution.

<span id="page-59-2"></span>**Theorem H.43.** For all  $l \geq \ell$ ,

$$\partial_\eta^2 \mathbb{E}(Z_1^l)^2|_{\eta=0} = 2C + \gamma_{11}^l(0) \partial_\eta^2 \lambda^{l-1}(0),$$

where  $C = 2(\beta^l(0))^2 \mathbb{E}(\tilde{Z}_0^l)^2 > 0$ .

*Proof.* Similar to the proof of **Theorem H.41**.  $\square$ 

## H.7.2 Applications to $\sigma$ -Gelu

The following proposition regarding  $\sigma$ -gelu is easy to verify.

<span id="page-59-0"></span>**Proposition H.44.** Let  $\phi$  be  $\sigma$ -gelu. For any centered Gaussian  $Z \in \mathbb{R}$  with nonzero variance,

$$\mathbb{E}(\phi^2)''(Z), \mathbb{E}(\phi^2)''(Z) \phi'(Z)^2, \mathbb{E} \phi(Z) \phi''(Z) \phi'(Z)^2, \mathbb{E} \phi(Z) \phi''(Z), \mathbb{E} \phi''(Z)^2 > 0,$$

and they converge to 0 as  $\sigma \rightarrow 0$ . Also,

$$\mathbb{E} \phi'''(Z) \phi'(Z)^3, \mathbb{E} \phi'(Z) \phi'''(Z) < 0,$$

and they converge to  $-\infty$  as  $\sigma \rightarrow 0$ .

<!-- page 61 -->

<span id="page-60-1"></span>This particularly implies that  $\kappa_1^l, \kappa_2^l, \kappa_3^l, \gamma_{02}^l(0), \gamma_{22}^l > 0$  and converges to 0 with small  $\sigma$ , but  $\kappa_3^l, \gamma_{13}^l < 0$  and diverges to  $-\infty$  with small  $\sigma$ .

**Theorem H.45.** *Consider a pseudostable parametrization with  $r = 0$ . If  $\phi$  is  $\sigma$ -gelu, then for all  $l \geq \ell$ ,*

$$\partial_\eta^2 \gamma^l(0), \partial_\eta^2 \lambda^l(0) > 0$$
*and they converge to 0 as  $\sigma \rightarrow 0$ .*

<span id="page-60-2"></span>**Proof.** We always have  $(\beta^l(0))^2, \mathbb{E}(\tilde{Z}_0^l)^2 > 0$ . By [Proposition H.44](#),  $\kappa_1^l, \kappa_2^l > 0$  as well. Thus, by [Theorem H.41](#),  $\partial_2^2 \lambda^l(0) > 0$  for all  $l \geq \ell$ . By [Proposition H.44](#),  $\kappa_3^l, \gamma_{02}^l(0) > 0$ , so by [Theorem H.41](#),  $\partial_2^2 \gamma^l(0) > 0$  for all  $l \geq \ell$  as well. As  $\sigma \rightarrow 0$ ,  $\kappa_1^l, \kappa_2^l, \kappa_3^l, \gamma_{02}^l(0) \rightarrow 0$ , so  $\partial_2^2 \lambda^l(0), \partial_2^2 \gamma^L(0) \rightarrow 0$ .  $\square$ 

**Theorem H.46.** *Consider a pseudostable parametrization with  $r = 0$ . Suppose  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ . If  $\phi$  is  $\sigma$ -gelu for sufficiently small  $\sigma$ , then*

$$\partial_\eta^3 \mathring{f}_1(\xi_0) \neq 0.$$

*Proof.* We have  $\mathring{f}_1(\xi_0) = \mathring{\theta}'_{L+1} \mathbb{E} Z^{\delta W_1^{L+1}} Z^{x_1^L(\xi_0)} + \mathring{\theta}'_{Lf} \mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{\delta x_1^L(\xi_0)}$ , where at least one of  $\mathring{\theta}'_{Lf}$  and  $\mathring{\theta}'_{L+1}$  is 1 because  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ . We have

$$\begin{aligned} \mathbb{E} Z^{\delta W_1^{L+1}} Z^{x_1^L(\xi_0)} &= -\eta \mathbb{E} Z^{x_0^L} Z^{x_1^L(\xi_0)} \\ \mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{x_1^L(\xi_0)} &= \mathbb{E} Z^{\widehat{W}_0^{L+1}} \phi(Z^{h_0^L} - \eta Z^{\widehat{W}_0^{L+1}} \phi'(Z^{h_0^L}) \mathbb{E} Z^{x_0^{L-1}} Z^{x_1^{L-1}(\xi_0)}) \\ &= -\eta \mathbb{E} \phi'(Z^{h_1^L(\xi_0)}) \phi'(Z^{h_0^L}) \mathbb{E} Z^{x_0^{L-1}} Z^{x_1^{L-1}(\xi_0)} \end{aligned}$$
where we used Stein's Lemma for the last equality. Thus

$$\partial_\eta^3 \mathring{f}_1(\xi_0) = - \left( \mathring{\theta}'_{L+1} \partial_\eta^2 \gamma^L(0) + \mathring{\theta}'_{Lf} \partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0) \right).$$
Below we will show that for small  $\sigma$ ,  $\partial_\eta^2 \gamma^L(0)$  is small and positive and  $\partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0)$  is large and negative, so  $\partial_\eta^3 f_1(\xi_0)$  cannot be 0 no matter the values of  $\hat{\theta}'_{L+1}$  and  $\hat{\theta}'_{Lf}$ .

**Claim:** For sufficiently small  $\sigma$ ,  $\partial_\eta^2 \gamma_{11}^L(0) < 0$ . It converges to  $-\infty$  as  $\sigma \rightarrow 0$ .

**Proof:** By [Theorem H.42](#),  $\partial_\eta^2 \gamma_{11}^l(0) = C \dot{\kappa}_3^l + \frac{1}{2} \gamma_{13}^l \partial_\eta^2 \lambda^{l-1}(0) + \gamma_{22}^l \partial_\eta^2 \gamma^{l-1}(0)$ . Note  $\partial_\eta^2 \lambda^{l-1}(0) \geq 0$  by [Theorem H.45](#). Also, by [Proposition H.44](#),  $\dot{\kappa}_3^l, \gamma_{13}^l < 0, \gamma_{22}^l > 0$ , and as  $\sigma \rightarrow 0$ ,  $\dot{\kappa}_3^l, \gamma_{13}^l \rightarrow -\infty, \gamma_{22}^l \rightarrow 0$  (as well as  $\partial_\eta^2 \gamma^{L-1}(0), \partial_\eta^2 \lambda^l(0) \rightarrow 0$  by [Theorem H.45](#)). One can see that  $C$  converges to a positive constant as  $\sigma \rightarrow 0$  as well. Therefore, for small enough  $\sigma$ ,  $\partial_\eta^2 \gamma_{11}^l(0) < 0$ , and as  $\sigma \rightarrow 0$ ,  $\partial_\eta^2 \gamma_{11}^L(0) \rightarrow -\infty$ .

**Claim:** For sufficiently small  $\sigma$ ,  $\partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0) < 0$ . It converges to  $-\infty$  as  $\sigma \rightarrow 0$ .

**Proof:** Observe  $\partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0) = \partial_\eta^2 \gamma_{11}^L(0) \gamma^{L-1}(0) + \gamma_{11}^L(0) \partial_\eta^2 \gamma^{L-1}(0)$  because  $\partial_\eta \gamma^{L-1}(0) = 0$  by [Theorem H.40](#). So the above claim and [Theorem H.45](#) yield the desired results.

Finishing the main proof: Therefore, if  $\dot{\theta}'_{L+1} = 1$  but  $\dot{\theta}'_{L,f} = 0$ , then  $-\partial_\eta^3 \dot{f}_1(\xi_0) > 0$  because  $\partial_\eta^2 \gamma^L(0) > 0$ ; if  $\dot{\theta}'_{L+1} = 0$  but  $\dot{\theta}'_{L,f} = 1$ , then  $-\partial_\eta^3 \dot{f}_1(\xi_0) < 0$  for small  $\sigma$  because  $\partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0) < 0$ ; if  $\dot{\theta}'_{L+1} = \dot{\theta}'_{L,f} = 1$ , then  $-\partial_\eta^3 \dot{f}_1(\xi_0) < 0$  for small  $\sigma$  because  $\partial_\eta^2(\gamma_{11}^L \gamma^{L-1})(0) \rightarrow -\infty$  while  $\partial_\eta^2 \gamma^L(0) \rightarrow 0$  as  $\sigma \rightarrow 0$ .  $\square$ 

H.7.3 Applications to Tanh

The following property of tanh is easy to verify.

<span id="page-60-0"></span>**Proposition H.47.** *Let  $\phi = \tanh$ . For any centered Gaussian  $Z \in \mathbb{R}$  with nonzero variance,*

$$\mathbb{E}(\phi^2)''(Z), \mathbb{E}(\phi^2)''(Z) \phi'(Z)^2, \mathbb{E} \phi''(Z)^2 > 0,$$

<!-- page 62 -->

In particular, this means

$$\kappa_1^l, \kappa_2^l, \gamma_{22}^l > 0, \quad \kappa_3^l, \gamma_{02}^l(0), \dot{\kappa}_3^l, \gamma_{13}^l < 0.$$

<span id="page-61-1"></span>**Theorem H.48.** Consider a pseudostable parametrization with  $r = 0$ . If  $\phi$  is tanh, then for all  $l \geq \ell$ ,

$$\partial_\eta^2 \gamma^l(0) < 0, \quad \partial_\eta^2 \lambda^l(0) > 0.$$

*Proof.* Similar to the proof of [Theorem H.45](#), except that here  $\kappa_3^l, \gamma_{02}^l(0) < 0$ , making  $\partial_\eta^2 \gamma^l(0) < 0$ .  $\square$ 

<span id="page-61-2"></span>**Theorem H.49.** Consider a pseudostable parametrization with  $r = 0$ . Suppose  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ . If  $\phi$  is tanh, then

$$\partial_\eta^3 \dot{f}_1(\xi_0) \neq 0.$$

*Proof.* Similar to the proof of [Theorem H.46](#), except in the expression

$$\partial_\eta^3 \dot{f}_1(\xi_0) = - \left( \dot{\theta}'_{L+1} \partial_\eta^2 \gamma^L(0) + \dot{\theta}'_{Lf} \partial_\eta^2 (\gamma_{11}^L \gamma^{L-1})(0) \right),$$

 $\partial_\eta^2 \gamma^L(0)$  and  $\partial_\eta^2 (\gamma_{11}^L \gamma^{L-1})(0)$  are both negative. The former is because of [Theorem H.48](#). The latter is because  $\partial_\eta^2 \gamma^{L-1}(0) \leq 0$  for the same reason, and  $\partial_\eta^2 \gamma_{11}^L(0) < 0$  since  $\dot{\kappa}_3^l, \gamma_{13}^l < 0, \gamma_{22}^l > 0$  by [Proposition H.47](#).  $\square$ 

#### H.7.4 Main Results

<span id="page-61-4"></span>**Proposition H.50.** Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . A pseudostable parametrization with  $r = 0$  is nontrivial iff  $a_{L+1} + b_{L+1} = 1$  or  $2a_{L+1} + c = 1$ .

*Proof.* If  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ , then [Theorem H.46](#) and [Theorem H.49](#) show that the parametrization is nontrivial. Otherwise, it is trivial by [Proposition H.25](#).  $\square$ 

<span id="page-61-0"></span>**Theorem H.51.** Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . For any nontrivial pseudostable parametrization with  $r = 0$ , the following are true of the parametrization:

1. 1. not in kernel regime
2. 2. feature learning
3. 3. feature learning in the  $L$ th layer
4. 4. feature kernels evolution
5. 5. feature kernel evolution in the  $L$ th layer
6. 6. prefeature learning
7. 7. prefeature learning in the  $L$ th layer
8. 8. prefeature kernels evolution
9. 9. prefeature kernel evolution in the  $L$ th layer
10. 10. if there is feature learning or feature kernel evolution or prefeature learning or prefeature kernel evolution in layer  $l$ , then there is feature learning and feature kernel evolution and prefeature learning and prefeature kernel evolution in layers  $l, \dots, L$ .

<span id="page-61-3"></span>*Proof.* The parametrization cannot be in kernel regime since  $\partial_\eta^3 \dot{f}_1(\xi_0) \neq 0$  by [Theorem H.49](#) or [Theorem H.46](#). By [Theorem H.45](#) or [Theorem H.48](#),  $\partial_\eta^2 \lambda^l(0) > 0$  for all  $l \geq \ell$ , so the feature kernel evolves in layer  $\ell, \dots, L$ , for some normalized learning rate  $\eta > 0$ . This implies feature learning in layer  $\ell, \dots, L$ , since  $Z^{x_1^L(\xi_0)} - Z^{x_0^L} \neq 0$  in this case. This then implies  $Z^{h_1^L(\xi_0)} - Z^{h_0^L} \neq 0$ , so we have prefeature learning in layer  $\ell, \dots, L$ . Prefeature kernel evolution in layer  $\ell, \dots, L$  is implied by [Theorem H.43](#). Finally, the last statement follows clearly from our logic above.  $\square$ 

<!-- page 63 -->

**Corollary H.52.** *Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . Consider any initialization-stable parametrization with  $r = 0$ . If  $a_{L+1} + b_{L+1} < 1$  or  $2a_{L+1} + c < 1$ , then the parametrization is not stable.*

*Proof.* First suppose  $a_{L+1} + b_{L+1} < 1$  and  $2a_{L+1} + c \geq 1$ . Then  $\theta'_{Lf} = n^{1-(a_{L+1}+b_{L+1})} \rightarrow \infty$  but  $\dot{\theta}'_{L+1} \leq 1$ . As in the proof of [Theorem H.46](#), there is some  $\eta \neq 0$  such that  $\mathbb{E} Z^{\widehat{W}_0^{L+1}} Z^{\delta x_1^L(\xi_0)} = R$  for some  $R \neq 0$ . Therefore, by the Master Theorem,  $\frac{1}{n} \widehat{W}_0^{L+1} \delta x_1^L(\xi_0) \xrightarrow{\text{a.s.}} R \implies |W_0^{L+1} \Delta x_1^L(\xi_0)| = \Theta(n^{1-(a_{L+1}+b_{L+1})}) \rightarrow \infty$ . This dominates  $\Delta W_1^{L+1} x_1^L(\xi_0)$ , which by similar reasoning is  $O(1)$ . So  $f_1(\xi_0)$  diverges and the parametrization is not stable.

Now suppose  $a_{L+1} + b_{L+1} \geq 1$  and  $2a_{L+1} + c < 1$ . This violates our simplifying assumption that  $a_{L+1} + b_{L+1} \leq 2a_{L+1} + c$ , but it's easy to see that  $\frac{1}{n} \delta W_1^{L+1} x_1^L(\xi_0) \xrightarrow{\text{a.s.}} -\eta \mathring{\chi}_0 \mathbb{E} Z^{x_0^L} Z^{x_1^L(\xi_0)}$ . For  $\eta$  small enough, this is close to  $-\eta \mathring{\chi}_0 \mathbb{E} (Z^{x_0^L})^2$  and thus is nonzero. Then  $|\Delta W_1^{L+1} x_1^L(\xi_0)| = \Theta(n^{1-(2a_{L+1}+c)}) \rightarrow \infty$ . This dominates  $W_0^{L+1} \Delta x_1^L(\xi_0) = O(1)$ , so  $f_1(\xi_0)$  diverges. Therefore, the parametrization is not stable.

Finally, suppose both  $a_{L+1} + b_{L+1}, 2a_{L+1} + c < 1$ . If  $a_{L+1} + b_{L+1} \neq 2a_{L+1} + c$ , then we have one of  $\Delta W_1^{L+1} x_1^L(\xi_0)$  and  $W_0^{L+1} \Delta x_1^L(\xi_0)$  dominate the other like the above, leading to divergence. If  $a_{L+1} + b_{L+1} = 2a_{L+1} + c$ , then in the case of  $\sigma$ -gelu with small  $\sigma$ ,  $W_0^{L+1} \Delta x_1^L(\xi_0)$  will dominate  $\Delta W_1^{L+1} x_1^L(\xi_0)$ , as in [Theorem H.46](#); and in the case of tanh, both have the same sign, as in [Theorem H.49](#). In either case,  $f_1(\xi_0)$  diverges, so the parametrization is not stable.  $\square$ 

<span id="page-62-0"></span>

## H.8 Putting Everything Together

Finally, in this section we tie all of our insights above to prove our main theorems.

**Theorem H.53.** *Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . A parametrization is stable iff it is pseudostable.*

*Proof.* The “if” direction is given by [Proposition H.26](#). We now show that when any (in)equality of pseudostability is violated, the parametrization is not stable.

First, if [Eq. \(41\)](#) is not satisfied, then [Theorem H.19](#) shows lack of stability.

Second, if [Eq. \(41\)](#) is satisfied but  $r < 0$ , then [Proposition H.28](#) shows lack of stability.

Finally, if [Eq. \(41\)](#) is satisfied and  $r \geq 0$  but  $a_{L+1} + b_{L+1} < 1$  or  $2a_{L+1} + c < 1$ , then [Corollary H.52](#) or [Corollary H.34](#) shows lack of stability.  $\square$ 

Given this result, we will now just say “stable” instead of “pseudostable” from here on.

**Theorem H.8** (Nontriviality Characterization). *Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . A stable abc-parametrization is nontrivial iff  $a_{L+1} + b_{L+1} + r = 1$  or  $2a_{L+1} + c = 1$ .*

*Proof.* The case of  $r = 0$  and the case of  $r > 0$  are resp. given by [Proposition H.50](#) and [Corollary H.33](#).  $\square$ 

**Theorem H.13** (Classification of abc-Parametrizations). *Suppose  $\phi$  is tanh or  $\sigma$ -gelu for sufficiently small  $\sigma$ . Consider a nontrivial stable abc-parametrization of an L-hidden layer MLP. Then*

1. 1. *The following are equivalent to  $r = 0$* 
   1. (a) *feature learning*
   2. (b) *feature learning in the Lth layer*
   3. (c) *feature kernels evolution*
   4. (d) *feature kernel evolution in the Lth layer*
   5. (e) *prefeature learning*
   6. (f) *prefeature learning in the Lth layer*
   7. (g) *prefeature kernels evolution*
   8. (h) *prefeature kernel evolution in the Lth layer*

<!-- page 64 -->

1. 2. The following are equivalent to  $r > 0$ 
   1. (a) kernel regime
   2. (b) fixes all features
   3. (c) fixes features in the Lth layer
   4. (d) fixes all feature kernels
   5. (e) fixes feature kernel in the Lth layer
   6. (f) fixes all prefeatures
   7. (g) fixes prefeatures in the Lth layer
   8. (h) fixes all prefeature kernels
   9. (i) fixes prefeature kernel in the Lth layer
2. 3. If there is feature learning or feature kernel evolution or prefeature learning or prefeature kernel evolution in layer  $l$ , then there is feature learning and feature kernel evolution and prefeature learning and prefeature kernel evolution in layers  $l, \dots, L$ .
3. 4. If  $r = 0$ , then for all  $\xi \in \mathcal{X}$ ,  $f_0(\xi) \xrightarrow{\text{a.s.}} 0$  and  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  for some deterministic  $\hat{f}_t(\xi)$ . However, the converse is not true.
4. 5. If  $r > 0$ ,  $a_{L+1} + b_{L+1} + r > 1$  and  $2a_{L+1} + c = 1$ , then we have the Neural Network-Gaussian Process limit.

*Proof.* A nontrivial stable parametrization has either  $r = 0$  or  $r > 0$ . By [Theorem H.51](#), [Proposition H.27](#), and [Theorem H.32](#),  $r = 0$  implies all of the statements in (1) and  $r > 0$  implies all of the statements in (2). Consequently, if feature learning happens, then clearly  $r$  cannot be positive, so  $r$  must be 0. Likewise, all of the statements in (1) imply  $r = 0$ . Symmetrically, all of the statements in (2) about *fixing features* imply  $r > 0$ . Finally, if the parametrization is in kernel regime, then by [Theorem H.51](#)(1),  $r$  cannot be 0, so  $r > 0$ . This proves (1) and (2).

If the premise of (3) holds, then by the above,  $r = 0$ , so the conclusion follows from [Theorem H.51](#). This proves (3).

If  $r = 0$ , then nontriviality means  $a_{L+1} + b_{L+1} \geq 1$ . This implies  $f_0(\xi) \xrightarrow{\text{a.s.}} 0$  for all  $\xi \in \mathcal{X}$  (more precisely,  $f_0(\xi)$  has standard deviation  $\Theta(n^{1/2-(a_{L+1}+b_{L+1})}) \rightarrow 0$  by Central Limit Theorem). The program describes the unconditional SGD trajectory of  $f$  (as opposed to the case when  $a_{L+1}+b_{L+1} = 1/2$ ), so  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  does not depend on  $f_0$ . The converse is not true, for example because of [Corollary H.35](#). This prove (4).

(5) follows from [Corollary H.35](#) (which actually allows much more general  $\phi$ ).  $\square$ 

**Proofs of Theorems 6.1, 6.3 and 6.4** For any finite subset  $\mathcal{X}$  of the input space  $\mathbb{R}^d$  (where  $d = 1$  here), we can write out the SGD computation as a Tensor Program like in [Appendix H.4](#). Then the Master Theorem implies the convergence of  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  for every  $\xi \in \mathcal{X}$ . Let  $\mathcal{X}_1 \subseteq \dots \subseteq \mathcal{X}_k \subseteq \dots$  be an infinite chain of finite subsets of  $\mathbb{R}^d$  such that  $\bigcup_k \mathcal{X}_k$  is a dense subset of  $\mathbb{R}^d$ . Then the convergence of  $f_t(\xi) \xrightarrow{\text{a.s.}} \hat{f}_t(\xi)$  holds for every  $\xi \in \bigcup_k \mathcal{X}_k$  (because we have almost sure convergence). Finally, we apply a continuity argument to get this convergence for all of  $\mathbb{R}^d$ :

Because  $\phi'$  and thus  $\phi$  are pseudo-Lipschitz, they are locally Lipschitz (i.e. Lipschitz on any compact set). In addition, the operator norms of  $W^L$  are almost surely bounded from standard matrix operator bounds. Thus one can see that the Tensor Program is locally Lipschitz in  $\xi$ . Consequently,  $\hat{f}_t(\xi)$  is continuous in  $\xi$ . This allows to pass from  $\bigcup_k \mathcal{X}_k$  to  $\mathbb{R}^d$ .

**Proofs of Propositions 5.3, 5.5 and G.2 and Theorems G.3 and G.4** follow by dividing into cases of  $r > 0$  and  $r = 0$  and easy modification of the reasoning in [Appendices H.6 and H.7](#).

**Proof of Theorem H.17** follows from straightforward calculations. The basic outline of the calculations is: 1) During pretraining,  $f$ 's change is purely due to a) the interaction between  $\Delta W^l$ ,  $l \leq L$ , and  $W_0^{L+1}$ , and b) the interaction between  $x^L$  and  $\Delta W^{L+1}$ . 2) When  $W^{L+1}$  is re-initialized in  $g$ , these interactions are killed. The pretrained  $\Delta W^l$ ,  $l \leq L$ , will cause  $x^M$  to differ by  $\Theta(1/\sqrt{n})$  coordinatewise compared to if  $\Delta W^l$ ,  $l \leq L$ , are all reset to 0, but this difference is uncorrelated with

<!-- page 65 -->

the last layer weights  $W^{M+1}$  of  $g$ , so their interaction is subleading in  $n$ , i.e. in the infinite-width limit,

$$g_{T;t}(\xi) - g_0;t(\xi) \xrightarrow{\text{a.s.}} 0,$$

whether all of g or just the new weights are trained during fintetuning.

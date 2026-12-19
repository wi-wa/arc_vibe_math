<!-- Converted from TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Tensor Programs VI: Feature Learning in Infinite-Depth Neural Networks

| Greg Yang∗ | Dingli Yu∗                          | Chen Zhu Nvidia | Soufiane Hayou†              |
|------------|-------------------------------------|-----------------|------------------------------|
| xAI        | Princeton Language and Intelligence |                 | Simons Institute UC Berkeley |

arXiv:2310.02244v5 [cs.NE] 12 Oct 2023

## Abstract

By classifying infinite-width neural networks and identifying the optimal limit, [23, 25] demonstrated a universal way, called µP, for widthwise hyperparameter transfer, i.e., predicting optimal hyperparameters of wide neural networks from narrow ones. Here we investigate the analogous classification for depthwise parametrizations of deep residual networks (resnets). We classify depthwise parametrizations of block multiplier and learning rate by their infinite-width-thendepth limits. In resnets where each block has only one layer, we identify a unique optimal parametrization, called Depth-µP that extends µP and show empirically it admits depthwise hyperparameter transfer. We identify feature diversity as a crucial factor in deep networks, and Depth-µP can be characterized as maximizing both feature learning and feature diversity. Exploiting this, we find that absolute value, among all homogeneous nonlinearities, maximizes feature diversity and indeed empirically leads to significantly better performance. However, if each block is deeper (such as modern transformers), then we find fundamental limitations in all possible infinite-depth limits of such parametrizations, which we illustrate both theoretically and empirically on simple networks as well as Megatron transformer trained on Common Crawl.

## 1 Introduction

Deep neural networks have showcased remarkable performance across a broad range of tasks, including image classification, game playing exemplified by AlphaGo [17], and natural language processing demonstrated by GPT-4 [15]. A prevailing trend in developing these networks is to increase their size and complexity, with empirical evidence indicating that using the same computation resources, models with more parameters tend to exhibit better performance. There are two ways to increase any network size: width and depth. The properties of the width (given a fixed depth) have been extensively studied in the literature: recent work by Yang et al. [25] identified the Maximal Update Parametrization (µP) that guarantees maximal feature learning in the infinite width limit.3 Another benefit of µP is hyperparameter transfer which enables hyperparameter tuning on smaller models; the optimal hyperparameter choice for the smaller model remains optimal for larger models (i.e., models with larger width). However, despite the achievements of large-scale deep models and the theoretical understanding of scaling width, increasing the depth of neural networks still has both practical limitations and theoretical difficulties. In practice, increasing depth beyond some level often results in performance degradation and/or significant shifts in the optimal hyperparameters. In theory, unlike increasing width, increasing depth introduces new parameters that significantly change the

∗Equal contribution.

<span id="page-0-0"></span>

†Work partially done at the National University of Singapore.

<sup>3</sup>Here maximal feature learning refers to  $\Theta(1)$  change in features in the infinite width limit. This should be contrasted with the lazy training regime where the change in features is of order  $\Theta(n^{-1/2})$ .

<!-- page 2 -->

Table 1: Difference between standard depth scaling and Depth- $\mu$ P. The constants  $a$  and  $\eta$  in Depth- $\mu$ P are transferable across depth, i.e., one can tune a smaller network and use the same constants for deeper networks. On the other hand, the learning rate of standard depth scaling requires separate tuning for models of different depth.

|                 | Branch Multiplier | Learning Rate |
|-----------------|-------------------|---------------|
| Standard        | 1                 | ? (tuned)     |
| Depth-µP (SGD)  | $a/\sqrt{\text{depth}}$ | $\eta$ |
| Depth-µP (Adam) | $a/\sqrt{\text{depth}}$ | $\eta/\sqrt{\text{depth}}$ |

training dynamics. In this paper, we aim to solve this problem by extending µP to include depth scaling. We call the depth scaling Depth-µP.

The issue of depth scaling has persisted over time. A decade ago, deep neural networks experienced significant degradation problems — having more than a few dozen layers would increase the training error instead of improving the model’s performance. This was partly due to the vanishing or exploding gradient problem that affects the efficient propagation of information through the network. The introduction of residual networks (ResNet) [8, 9, 18] has partially resolved this issue, allowing for the training of deeper networks with improved performance. ResNet is constructed by layering residual blocks, which are composed of a series of convolutional layers and then an element-wise addition with the input. This element-wise addition (commonly referred to as skip connection) is a significant innovation of ResNet and remains an important ingredient in modern architectures including Transformers [19].

Specifically, in a residual architecture, the $l$-th residual block is formulated as

<span id="page-1-1"></span>
$$x^l = x^{l-1} + g^l(x^{l-1}; W^l),$$

where  $x^{l-1}$  is the input,  $x^l$  is the output,  $W^l$  are the parameters of the block, and  $g^l$  (often called the *residual branch*) is a mapping that defines the layer (e.g. a stack of convolutions in ResNet, or SelfAttention and MLP in a Transformer). In this work, we focus on the case where  $g^l$  is a biasless perceptron with (or without) activation.

The stacking of many residual blocks causes an obvious issue even at the initialization — the norm of $x^l$ grows with $l$, so the last layer features do not have a stable norm when increasing the depth. Intuitively, one can stabilize these features by scaling the residual branches with a depth-dependent constant. However, scaling the residual branches with arbitrarily small constants might result in no feature learning in the large depth limit since the gradients will also be multiplied with the scaling factor.

When each block  $g^l$  has only one layer (one matrix multiply), we identify the parametrization we call Depth- $\mu$ P as the optimal parametrization for deep networks. It maximizes both *feature learning* and *feature diversity*<sup>4</sup> among all possible parametrizations of block multiplier and learning rate with depth. Our framework extends the previous results on  $\mu$ P which deals with optimal width scaling [25]. It completes the width scaling and hence provides a full width and depth scaling recipe that guarantees maximal feature learning and hyperparameter transfer across width and depth. Depth- $\mu$ P contains the following modifications to the standard practice:

1. There is a multiplier for each residual branch before adding to its input, which is inversely proportional to the square root of  $L$  (where  $L$  is the depth). Formally, with a constant  $a$  independent from  $L$ ,
   $$x^l = x^{l-1} + \frac{a}{\sqrt{L}} \cdot g^l(x^{l-1}; W^l). \quad (1)$$
2. We set the learning rate of  $W^l$  so that the update of  $W^l$  during training is proportional to  $1/\sqrt{L}$ . We derive different learning rate schemes for different optimization algorithms based on this principle. For Adam, because it is scale-invariant to the gradient, the learning rate of  $W^l$  is set to be  $\eta/\sqrt{L}$ . On the other hand, the learning rate of  $W^l$  for SGD is set as a constant  $\eta$  because the gradient of  $W^l$  is already of size  $1/\sqrt{L}$  due to the multiplier.

<span id="page-1-0"></span>

4We give a formal definition of feature learning and feature diversity later in the paper.

<!-- page 3 -->

In block depth 1 (i.e.,  $g^l$  is a biasless perceptron,  $W^l$  is a single matrix), this scaling leads to the following properties:

- • At the initialization, each one of the  $L$  residual blocks contributes  $\Theta(1/\sqrt{L})$  to the main branch. These  $L$  contributions are independent of each other, so the sum of them is of size  $\Theta(1)$ .
- • During training, the contribution of the update of each residual block is  $\Theta(1/L)$  due to the combining effect of the learning rate and multiplier. The contributions of the updates are highly correlated, so they sum up to  $\Theta(1)$ .

More detailed intuition of this scaling approach can be found in Section 3 where we provide a simple analysis with linear networks after one gradient step. We give a complete classification of depthwise parametrizations in section 7.

### 1.1 Optimality of Depth- $\mu$ P.

We thoroughly compare Depth- $\mu$ P with other scaling strategies with a branch multiplier  $\propto L^{-\alpha}$  and parameter update  $\propto L^{-\gamma}$ .<sup>5</sup> As shown in Figure 1, the space of  $(\alpha, \gamma)$  is divided into several areas, each resulting in a different behavior when  $L \rightarrow \infty$ :

- • Having  $\alpha \geq 1/2$  is required to stabilize the network at initialization. This ensures that he hidden activations and the network output do not explode at initialization;
- • For any  $\alpha + \gamma < 1$ , the network is unstable during training. The change in hidden activations or the network output explodes with depth during training;
- • For any  $\alpha + \gamma > 1$ , training outcome is trivial. The change of the network vanishes as depth increases;
- • For any  $\alpha + \gamma = 1$  with  $\alpha > 1$ , the network is *unfaithful* (a formal definition will be provided later in the paper). The hidden activations explode during training as depth increases;
- • For any  $\alpha + \gamma = 1$  and  $\alpha \in (1/2, 1]$ , we show that the network converges to a *redundant* limit that lacks *feature diversity*, in that close layers have similar outputs (in a neural ODE fashion).
- • The only choice of  $\alpha$  and  $\gamma$  left is  $\alpha = \gamma = 1/2$ , which corresponds to Depth- $\mu$ P.

<span id="page-2-1"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_2_Diagram_412.jpeg)

Figure 1: Behaviors of scaling strategies with a branch multiplier  $L^{-\alpha}$  and parameter update proportional to  $L^{-\gamma}$ .

The rigorous definitions and proofs are presented in Section 7.

### 1.2 Hyperparameter Transfer for Depth.

The optimality of Depth- $\mu$ P implies (under some assumptions) that the optimal hyperparameters of the networks also converge as the depth ( $L$ ) increases. This convergence suggests that the optimal hyperparameters of shallower networks are approximately equal to those of deeper networks. As a direct implication, we can leverage this property to infer the hyperparameters for deeper networks from the shallower ones, effectively reducing the cost associated with hyperparameter tuning. With Depth- $\mu$ P, we successfully train networks comprising thousands of residual blocks, while also showcasing the transferability of hyperparameters across depth.

<span id="page-2-0"></span>

<sup>5</sup>It implies that the effective learning rate is proportional to  $L^{-\gamma}$  for Adam and  $L^{\alpha-\gamma}$  for SGD if the network is stable at initialization.

<!-- page 4 -->

While the block depth 1 case admits a positive result, we show that the block depth  $\geq 2$  case does not and cannot (section 9). The basic issue is the weights in different layers within a block is forced to interact additively instead of multiplicatively when depth is large, if one wants to retain diversity. This causes block depth  $\geq 2$  to have worse performance than block depth 1 and for the optimal hyperparameters to shift with depth. We demonstrate this pedagogically on resnet with MLP blocks but also on Megatron transformer [16] trained on Common Crawl. These observations entail the need to rethink the current approach to hyperparameter transfer.

## 2 Related Works

## 2.1 Width Scaling and µP

The infinite-width limit of neural networks has been a topic of extensive research in the literature. Numerous studies have predominantly focused on examining the behavior of various statistical quantities at initialization. Some works have gone beyond the initialization stage to explore the dynamics of feature learning in neural networks.

**Lazy training.** With standard parametrization, a learning rate of order  $\mathcal{O}(n^{-1})^6 n$  being the width yields the so-called lazy training regime in the infinite-width limit, where the features remain roughly constant throughout training [3, 25]. This regime is also known as the Neural Tangent Kernel (NTK) regime and its convergence properties have been extensively studied in the literature [10, 1, 2, 28].

Feature learning and µP. Recent empirical studies (e.g. [25]) have provided compelling evidence that feature learning plays a crucial role in the success of deep learning. It is widely acknowledged that the remarkable performance achieved by deep neural networks can be attributed to their ability to acquire meaningful representations through the process of training. Consequently, scaling the network architecture emerges as a natural choice to enhance the performance of such models.

In this context, µP (Maximal Update Parameterization), introduced in [25], has emerged as a promising approach for maximizing feature learning while simultaneously preventing feature explosion as the network width increases, given a fixed depth. Notably, µP facilitates hyperparameter transfer across varying network widths. This means that instead of tuning hyperparameters directly on large models, one can optimize them on smaller models and utilize the same set of hyperparameters for larger models.

The derivation of µP leverages the Tensor Programs framework [22, 20, 21, 23, 25], which provides valuable tools for capturing the behavior of neural networks in the infinite-width regime during the training process.

## 2.2 Depth Scaling

While increasing the width of neural networks can lead to improved performance, increasing the depth of the network also yields significant performance gains, and most state-of-the-art models use deep architectures. The introduction of skip connections [8, 9] played a pivotal role in enabling the training of deep networks. However, it became apparent that even with skip connections and normalization layers, training deep networks remains a challenging task [12]. Moreover, tuning hyperparameters for large depth networks is a time-and-resource-consuming task.

To address the challenges associated with training deep networks, several studies have proposed scaling the network blocks using a depth-dependent scaler to ensure stability of features and gradients at initialization or in the kernel regime [7, 4, 26, 13, 5, 6, 14, 27]. However, these works lack insights into the dynamics with feature learning. For instance, one might argue that features can still experience explosive growth if the learning rate is not properly chosen. Therefore, an effective depth scaling approach should not only ensure stability at initialization but also provide guidelines for scaling the learning rate.

<span id="page-3-0"></span>

<sup>6</sup>We also obtain the lazy infinite-width limit with the NTK parametrization and a  $\mathcal{O}(n^{-1/2})$  learning rate.

<!-- page 5 -->

This motivation underlies the development of Depth- $\mu$ P, which offers a comprehensive framework for depth scaling. Depth- $\mu$ P encompasses block multipliers and learning rate scaling, providing a complete recipe for training deep networks. In the case of Multi-Layer Perceptrons (MLPs) (no skip connections), Jelassi et al. [11] showed that a learning rate scaling of  $\text{depth}^{-3/2}$  guarantees stability after the initial gradient step. However, it remains unclear how the learning rate should be adjusted beyond the first step, and this scaling is not suitable for architectures with residual connections.

<span id="page-4-0"></span>

### 3 Warm-Up: An Intuitive Explanation with Linear Networks

Let us begin with a simple example that provides the necessary intuition underpinning our depth scaling strategy. Given a depth  $L$ , width  $n$ , consider a linear residual network of the form

$$\begin{aligned} x^0 &= U\xi, \\ \forall l \in [L], \quad x^l &= x^{l-1} + \frac{1}{\sqrt{L}}W^l x^{l-1}, \\ f &= V^\top x^L, \end{aligned}$$

where the weight matrices  $W^l \in \mathbb{R}^{n \times n}$  and  $U, V$  are input and output weight matrices that we assume to be fixed during training.

#### 3.1 Optimal Scaling of the Learning Rate

To simplify the analysis, we consider gradient updates based on a single datapoint. The first gradient step is given by

$$W_1^l = W_0^l - \eta G_0^l,$$

where  $\eta$  is the learning rate, and  $G_0^l$  is a matrix with update directions. For instance, we have the following expressions for  $G_0^l$  with SGD and Adam:

- • SGD:  $G_0^l = \frac{1}{\sqrt{L}} \delta x^l \otimes x^{l-1}$ , where  $\delta x^l \stackrel{\text{def}}{=} \frac{\partial \ell}{\partial x^l}$  for some loss function  $\ell$ .<sup>7</sup>
- • Adam<sup>8</sup>:  $G_0^l = \text{sign} \left( \frac{1}{\sqrt{L}} \delta x^l \otimes x^{l-1} \right)$ .

In both cases,  $\delta x^l$  and  $x^{l-1}$  are computed for a single training datapoint  $\xi_0$ . The last layer features  $x^L$  (for some input  $\xi$ ) are given by  $x^L = \prod_{l=1}^L \left( I + \frac{1}{\sqrt{L}} W^l \right) x^0$ .<sup>9</sup> We use the subscript  $t$  to refer to training step. After the first gradient step, we have the following

<span id="page-4-4"></span>
$$x_1^L = \prod_{l=1}^L \left( I + \frac{1}{\sqrt{L}} W_1^l \right) x^0 = x_0^L - \frac{\eta}{\sqrt{L}} A_L + \mathcal{O}(\eta^2), \quad (2)$$

where  $A_L = \sum_{l=1}^L \left[ \prod_{k>l} \left( I + \frac{1}{\sqrt{L}} W_0^k \right) \right] G_0^l \left[ \prod_{k<l} \left( I + \frac{1}{\sqrt{L}} W_0^k \right) \right] x^0$ . We argue that  $A_L$  behaves as  $\Theta(L)$  (in  $L_2$  norm). This is the due to the  $1/\sqrt{L}$  scaling factor. To see this, we further simplify the analysis by considering the case  $d_{in} = n = d_{out} = 1$  (single neuron per layer) and the squared loss. In this case, the term  $A_L$  simplifies to

$$A_L = \sum_{l=1}^L \prod_{k \neq l} \left( 1 + \frac{1}{\sqrt{L}} W_0^k \right) G_0^l x_0.$$

<span id="page-4-1"></span>

<sup>7</sup>We use  $\delta$  for gradient because we want to distinguish from  $d$  in depth differential equations that appear later in the paper.

<span id="page-4-2"></span>

<sup>8</sup>For the sake of simplification, we consider SignSGD in this section, which can be seen as a memory-less version of Adam. The analysis is valid for any training algorithm that gives  $\Theta(1)$  gradients.

<span id="page-4-3"></span>

<sup>9</sup>To avoid any confusion, here we define the matrix product by  $\prod_{l=1}^L A_l = A_L \times A_{L-1} \cdots \times A_1$ .

<!-- page 6 -->

**Scaling for SGD.** With SGD, we have that  $G_0^l = \frac{1}{\sqrt{L}} \prod_{k \neq l} \left(1 + \frac{1}{\sqrt{L}} W_0^k\right) x_0 \delta x^L$ , where  $\delta x^L = (Vx^L - y(\xi_0))$  and  $y(\xi_0)$  is the target output. Therefore, it is easy to see that

$$\mathbb{E}A_l^2 = \frac{1}{L} \mathbb{E} \left( \sum_{l=1}^L \prod_{k \neq l} \left(1 + \frac{1}{\sqrt{L}} W_0^k\right)^2 \delta x^L x_0^2 \right)^2 = \Theta \left( \frac{1}{L} L^2 \right) = \Theta(L),$$

where we have used the fact that  $\mathbb{E} \left(1 + \frac{1}{\sqrt{L}} W_0^k\right)^{2p} = 1 + \Theta(L^{-1})$ , for any positive integer  $p$ .

Hence, the magnitude of the first order term in eq. (2) is given by

$$\mathbb{E} \left[ \left( \frac{\eta}{\sqrt{L}} A_l \right)^2 \right] = \Theta(\eta^2),$$

which shows that the update is stable in depth as long as  $\eta = \Theta(1)$  in depth. More precisely, this is the maximal choice of learning rate that does not lead to exploding features as depth increases.

**Scaling for Adam.** With Adam, we have  $G_0^l = \pm 1$ , and therefore we obtain

$$\mathbb{E}A_l^2 = \mathbb{E} \left( \sum_{l=1}^L \prod_{k \neq l} \left(1 + \frac{1}{\sqrt{L}} W_0^k\right) x_0 \right)^2 = \Theta(L^2),$$

where we have used the same arguments as before. In this case, the first order term in eq. (2) is given by

$$\mathbb{E} \left[ \left( \frac{\eta}{\sqrt{L}} A_l \right)^2 \right] = \Theta(\eta^2 L^{-1}).$$

Therefore, the maximal learning rate that one can choose without exploding the features is given by  $\eta = \Theta(L^{-1/2})$ .

*Summary:* By ensuring that parameter update is  $\Theta(1/\sqrt{L})$ , the features remain stable while feature update is  $\Theta(1)$ . This  $\Theta(1)$  update is due to the accumulation of  $\Theta(1/L)$  correlated terms across depth.

### 3.2 Convergence when Depth goes to $\infty$

Let us look at  $x_1^L$  again in the simple case  $d_{in} = d_{out} = n = 1$  and analyze its behaviour when  $L \rightarrow \infty$ . This paragraph is only intended to give an intuition for the convergence. A rigorous proof of such convergence will be later presented in the paper. Let us consider the case with SGD training with learning rate  $\eta = 1$  and let  $M_{L,l} = \prod_{k \neq l} \left(1 + \frac{1}{\sqrt{L}} W_0^k\right)$  and  $\tau = (Vx_0^L - y(\xi_0))x^0$ . With this, we have the following

$$x_1^L = \prod_{l=1}^L \left(1 + \frac{1}{\sqrt{L}} W_0^l - \frac{1}{L} \tau M_{L,l} \right) x^0. \quad (3)$$

WLOG, let us assume that  $x_0^0 > 0$ . Then, with high probability (the event that  $W_0^l \ll \sqrt{L}$ , for some notion of “ $\ll$ ”, occurs with a probability of at least  $1 - e^{-L^\alpha}$  for some  $\alpha > 0$ )<sup>10</sup>, we have that  $x_1^L > 0$ . We can therefore look at  $\log(x_1^L)$  which simplifies the task. Taking the log and using Taylor expansion under a high probability event, we obtain

$$\begin{aligned} \log(x_1^L / x^0) &= \frac{1}{\sqrt{L}} \sum_{l=1}^L W_0^l - \frac{1}{L} \sum_{l=1}^L \tau M_{L,l} + \frac{\sum_{l=1}^L (W_0^l)^2}{L} + \mathcal{O}(L^{-1+\epsilon}) \\ &= \frac{1}{\sqrt{L}} \sum_{l=1}^L W_0^l - \tau x_0^L \frac{1}{L} \sum_{l=1}^L \frac{1}{1 + \frac{1}{\sqrt{L}} W_0^l} + \frac{\sum_{l=1}^L (W_0^l)^2}{L} + \mathcal{O}(L^{-1+\epsilon}), \end{aligned}$$

<span id="page-5-0"></span>

<sup>10</sup>This follows from simple concentration inequalities for sub-exponential random variables.

<!-- page 7 -->

for some  $\epsilon > 0$ . The first and third terms  $\frac{1}{\sqrt{L}} \sum_{l=1}^L W_0^l$  and  $\frac{\sum_{l=1}^L (W_0^l)^2}{L}$  converge (almost surely) to a standard Gaussian and 1, respectively. The second term also converges naturally, since  $x_0^L$  converges in  $L_2$  to a Log-Normal random variable ([5]) and with a delicate treatment (involving high probability bounds), one can show that the term  $\frac{1}{L} \sum_{l=1}^L \frac{1}{1 + \frac{1}{\sqrt{L}} W_0^l}$  converges (in  $L_2$  norm) at large depth. This implies that one should expect  $x_1^L$  to have some notion of weak convergence as depth grows. Note that the same analysis becomes much more complicated for general width  $n > 0$ . To avoid dealing with high probability bounds, a convenient method consists of taking the width to infinity first  $n \rightarrow \infty$ , then analyzing what happens as depth increases. We discuss this in the next section.

## 3.3 A Discussion on the General Case

**Difficulty of generalizing to the nonlinear case.** The extension to the general width scenario ( $n > 1$ ) necessitates a more intricate treatment of the term  $A_l$  to find optimal scaling rules, yet the proposed scaling remains optimal for general width. This preliminary analysis lays the groundwork for proposing a specific learning rate scaling scheme that maximizes feature learning. Moreover, demonstrating the optimality of this scaling strategy in the presence of non-linearities is a non-trivial task. The primary challenge stems from the correlation among the post-activations induced during the training process. Overcoming these challenges requires a rigorous framework capable of addressing the large depth limit of crucial quantities in the network.

For this purpose, we employ the Tensor Program framework to investigate the behavior of essential network quantities in the infinite-width-then-depth limit. By leveraging this framework, our theoretical findings establish that the aforementioned scaling strategy remains optimal for general networks with skip connections. Our framework considers the setup where the width is taken to infinity first, followed by depth. This represents the case where 1 ≪ depth ≪ width, which encompasses most practical settings (e.g. Large Language Models).

**The critical role of Initialization.** A naive approach to depth scaling can be as follows: since the weights  $W_t^k$  might become highly correlated during training, one has to scale the blocks with  $1/L$ . To understand this, let us assume a block multiplier of  $L^{-\alpha}$  and consider the scenario of perfect correlation where all weights are equal, i.e.,  $W_t^k = W$  for every  $k \in 1, \dots, L$ . In this case, the last layer features can be expressed as  $x^L = (I + L^{-\alpha}W)^L x_0$ . When  $\alpha = 1/2$ , the features are likely to exhibit an explosive growth with increasing depth, while opting for  $\alpha = 1$  is guaranteed to stabilize the features.

However, in this paper, we demonstrate that this intuition does not align with practical observations. Contrary to expectations, the features do not undergo an explosive growth as the depth increases when  $\alpha = 1/2$ . This phenomenon is attributed to two key factors: random initialization and learning rate scaling with depth. These factors ensure that the weight matrices never become highly correlated in this particular fashion during the training process.

In summary, while a naive depth scaling strategy based on scaling blocks might suggest the need for  $\alpha = 1$  to stabilize the features, our findings reveal that in practice, this is not the case. The interplay of random initialization and learning rate scaling effectively prevents the features from experiencing explosive growth, even with the choice of  $\alpha = 1/2$ .

<span id="page-6-0"></span>

## 4 SGD Training Dynamics of Infinitely Deep Linear Networks

In this section, we continue to study the linear neural network with residual connections under Depth-µP. Using the Tensor Program framework [24], we rigorously derive the training dynamics of SGD for the linear residual network when the width and the depth sequentially go to infinity. The road map of our analysis consists the following three steps.

1. We first take the width of the network to infinity by the Tensor Program framework [24]. As a result, instead of tracking vectors and matrices along the training trajectory, we track random variables that correspond to the vectors, that is, for a vector  $x \in \mathbb{R}^n$  that appears in

<!-- page 8 -->

the computation of the training, the coordinates of  $x$  can be viewed as iid copies of random variable  $\llbracket x\rangle$  (called a *ket*) when  $n \rightarrow \infty$ .<sup>11</sup>

2. Since the network is linear, every random variable can be written as a linear combination of a set of zero-mean “base” random variables by the Master Theorem of Tensor Programs [24]. Therefore, we can track the random variables by analyzing the coefficients of their corresponding linear combinations, along with the covariance between the “base” random variables.
3. Since the number of random variables and the number of “base” random variables scale linearly with  $L$ , the coefficients of all random variables can be represented by a six-dimensional tensor, where two of the dimensions have shape  $L$ . We then map the tensor to a set of functions whose input domain is  $[0, 1] \times [0, 1]$ . Finally, we claim that the functions converge when  $L \rightarrow \infty$ , and identify their limits as the solution of a set of functional integrals.

In Section 10.1, we conduct a thorough empirical verification of our theory in the linear case. The experiments clearly show the convergence of deep linear residual networks under Depth-µP.

Assumptions and Notations Recall the linear network is given by

$$\begin{aligned} x^0 &= U\xi, \\ \forall l \in [L], \quad x^l &= \frac{a}{\sqrt{L}} W^l x^{l-1} + x^{l-1}, \\ f &= V^\top x^L. \end{aligned}$$

For convenience, we assume  $a = 1$ , the SGD learning rate of  $W^l$  is 1. We add  $t$  as a subscript to any notation to denote the same object but at  $t$ -th training step, e.g., the input at step  $t$  is a single datapoint  $\xi_t$ , the hidden output of  $l$ -th layer at step  $t$  is  $x_t^l$ , and the model output at step  $t$  is  $f_t$ . Let  $T$  be the number of training steps. Let  $\ell_t$  be the loss function absorbing the label at time  $t$ , and  $\chi_t$  be the derivative of the loss at time  $t$ , i.e.,  $\chi_t = \ell_t'(f_t)$ . Let  $\delta x_t^l = \partial \ell_t / \partial x_t^l$ , and  $\tilde{\delta} x_t^l = n \delta x_t^l$  is the normalized version of  $\delta x_t^l$ .

The Tensor Program analysis heavily depends on the scaling of initialization and learning rate of  $U, V, W$  w.r.t  $n$ . In this paper, we use  $\mu$ P as the scaling w.r.t.  $n$  since it maximizes feature learning in the large width limit [23]. Without loss of generality, we follow [23] and assume the input and output dimension is 1, i.e.,  $\xi \in \mathbb{R}, f \in \mathbb{R}$ . For a clean presentation, we additionally assume  $U, V$  are frozen during training in this section and each coordinate of  $W$  is initialized with i.i.d. Gaussian of variance  $1/n$ .

## 4.1 Width Limit under µP

As the first step, we take the width of the network  $n$  to infinity using Tensor Programs (TP). As briefly mentioned in the road map of the section, the TP framework characterizes each vector involved in the training procedure by a random variable when  $n \rightarrow \infty$ . For a vector  $x \in \mathbb{R}^n$  that has roughly iid coordinates, we write  $\llbracket x\rangle \in \mathbb{R}$  (called a *ket*) to denote a random variable such that  $x$ ’s entries look like iid copies of  $\llbracket x\rangle$ . Then for any two vector  $x, y \in \mathbb{R}^n$  that have roughly iid coordinates, their limiting inner product by  $n$  can be written as  $\lim_{n \rightarrow \infty} \frac{x^\top y}{n} = \mathbb{E}\llbracket x\rangle \cdot \llbracket y\rangle$ , which we write succinctly as  $\langle x\rrbracket y\rangle$ . Deep linear network with SGD is a simple example for this conversion from vectors to random variables. As shown in Program 1, we define a series of scalars  $(\mathring{f}_t$  and  $\mathring{\chi}_t)$  and random variables  $(\llbracket U\rangle, \llbracket nV\rangle, \llbracket x_t^l\rangle, \llbracket \delta x_t^l\rangle, \llbracket W_t^l x_t^{l-1}\rangle, \llbracket W_t^{l\top} \delta x_t^l\rangle)$  using the ket notations. For better understanding, we provide a brief introduction to TP below.

Tensor Programs (TP) in a nutshell. When training a neural network, one can think of this procedure as a process of successively creating new vectors and scalars from an initial set of random vectors and matrices (initialization weights), and some deterministic quantities (dataset in this case).

<span id="page-7-0"></span>

<sup>11</sup>The definition of  $\llbracket x\rangle$  requires the coordinates of  $x$  is  $\mathcal{O}(1)$  w.r.t.  $n$ , and  $\llbracket x\rangle$  is trivial if the coordinates of  $x$  is  $o(1)$  w.r.t.  $n$ . Therefore, for  $x$  whose coordinates are not  $\Theta(1)$ , we normalize  $x$  by multiplying polynomial of  $n$  so the resulting vector has coordinates  $\Theta(1)$ .

<!-- page 9 -->

**Program 1:** Random Variables induced from Tensor Program for the Linear Network with LR  $\eta = 1$  and frozen  $U, V$ .

<span id="page-8-0"></span>Initial random variables:  $\llbracket U\rangle$ ,  $\llbracket nV\rangle$  are independent standard Gaussian.

```
for  $t = 0, \dots, T-1$  do
     $\llbracket x_t^0\rangle \stackrel{\text{def}}{=} \xi_t\llbracket U\rangle$ ;
for  $l = 1, \dots, L$  do
     $\llbracket W_t^l x_t^{l-1}\rangle \stackrel{\text{def}}{=} \llbracket W_0^l x_t^{l-1}\rangle - \frac{1}{\sqrt{L}} \sum_{s=0}^{t-1} \llbracket \tilde{\delta} x_s^l\rangle \langle x_s^{l-1} \rrbracket  x_t^{l-1} \rangle$ ;
     $\llbracket x_t^l\rangle \stackrel{\text{def}}{=} \llbracket x_t^{l-1}\rangle + \frac{1}{\sqrt{L}} \llbracket W_t^l x_t^{l-1}\rangle$ ;
end
 $\mathring{f}_t \stackrel{\text{def}}{=} \langle x_t^L \rrbracket  nV \rangle$ ;
 $\mathring{\chi}_t \stackrel{\text{def}}{=} \ell'_t(\mathring{f}_t)$ ;
 $\llbracket \delta x_t^L\rangle \stackrel{\text{def}}{=} \mathring{\chi}_t \llbracket  nV \rangle$ ;
for  $l = L, \dots, 1$  do
     $\llbracket W_t^{l\top} \tilde{\delta} x_t^l\rangle \stackrel{\text{def}}{=} \llbracket W_0^{l\top} \tilde{\delta} x_t^l\rangle - \frac{1}{\sqrt{L}} \sum_{s=0}^{t-1} \llbracket x_s^{l-1}\rangle \langle \tilde{\delta} x_s^l \rrbracket  \tilde{\delta} x_t^l\rangle$ ;
     $\llbracket \tilde{\delta} x_t^{l-1}\rangle \stackrel{\text{def}}{=} \llbracket \tilde{\delta} x_t^l\rangle + \frac{1}{\sqrt{L}} \llbracket W_t^{l\top} \tilde{\delta} x_t^l\rangle$ ;
end
end
```

where  $\llbracket W_0^l x_t^{l-1} \rangle$  and  $\llbracket W_0^{l\top} \widetilde{\delta} x_t^l \rangle$  are defined in Definition 4.1.

In the first step, the forward propagation creates the features  $x_0^l$  where the subscript 0 refers to initialization, and the scalar  $f_0$ , which is the network output. In the first backward pass, the output derivative  $\chi_0$  is computed, then the gradients  $\delta x_0^l$  are backpropagated. (Since the coordinates of  $\delta x_0^l$  vanish to 0 when  $n \rightarrow \infty$ , TP instead tracks its normalized version  $\widetilde{\delta}x_0^l \stackrel{\text{def}}{=} n \cdot \delta x_0^l$ .) New vectors are created and appended to the TP as training progresses. When the width  $n$  goes to infinity, vectors of size  $n$  in the TP (e.g., the features  $x_t^l$ , and normalized gradients  $\widetilde{\delta}x_t^l$ ) see their coordinates converge to roughly iid random variables (e.g.,  $\llbracket x_t^l\rangle$  and  $\llbracket \widetilde{\delta}x_t^l\rangle$ ) in Program 1), and other scalar quantities (e.g.,  $f_t$  and  $\chi_t$ ) converge to deterministic values (e.g.,  $\mathring{f}_t$  and  $\mathring{\chi}_t$  in Program 1) under proper parametrization ( $\mu$ P). The Master Theorem [25] captures the behaviour of these quantities by characterizing the *infinite-width* limit of the training process. For more in-depth definitions and details about TP, we refer the reader to [25].

Now when we look back to Program 1, the definitions of scalars and random variables should be clear (except for  $\llbracket W_0^l x_t^{l-1}\rangle$  and  $\llbracket W_0^{l\top} \widetilde{\delta} x_t^l\rangle$ ). One can find straightforward correspondence between those and their finite counterpart, for example:

- •  $\mathring{f}_t$  corresponds to  $f_t$ , and  $\mathring{\chi}_t$  corresponds to  $\chi_t$ ;
- •  $\llbracket x_t^l\rangle$  corresponds to  $x_t^l$  and  $\llbracket \tilde{\delta}x_t^l\rangle$  corresponds to  $\tilde{\delta}x_t^l$ . (Recall  $\tilde{\delta}x_t^l = n \cdot \delta x_t^l$  is the normalized version of  $\delta x_t^l$ .)
- • By SGD,  $W_t^l = W_0^l - \frac{1}{\sqrt{L}} \sum_{s=0}^{t-1} \delta x_s^l \otimes x_s^{l-1}$ , which corresponds to  $\llbracket W_t^l x_t^{l-1}\rangle = \llbracket W_0^l x_t^{l-1}\rangle - \frac{1}{\sqrt{L}} \sum_{s=0}^{t-1} \llbracket \tilde{\delta}x_s^l\rangle \langle x_s^{l-1} \rrbracket  x_t^{l-1} \rangle$ .

Now we can dive into the definition of  $\llbracket W_0^l x_t^{l-1}\rangle$  and  $\llbracket W_0^{l\top} \tilde{\delta} x_t^l\rangle$ . Let  $\mathcal{W}$  be the set of initial random matrices of size  $n \times n$ , i.e.,  $\{W_0^1, \dots, W_0^L\}$ , and  $\mathcal{W}^\top \stackrel{\text{def}}{=} \{W^\top : W \in \mathcal{W}\}$ . Let  $\mathcal{V}_W$  denote the set of all vectors in training of the form  $W y$  for some  $y$ . Then for every  $W \in \mathcal{W} \cup \mathcal{W}^\top$ , and  $W y \in \mathcal{V}_W$ , we can decompose  $\llbracket W y\rangle$  into the sum of  $\llbracket W y \widehat{\rangle}$  and  $\llbracket W y \dot{\rangle}$ , where  $\llbracket W y \widehat{\rangle}$  is a random variable that act as if  $W$  were independent of  $y$ , and  $\llbracket W y \dot{\rangle}$  is the random variable capturing the correlation part between  $W$  and  $y$ . Specifically, let us briefly track what happens to  $W_0^l x_t^{l-1}$  during training. In the first step, we have  $W_0^l x_0^{l-1}$  which has roughly Gaussian coordinates (in the large width limit). In this case, we have  $\llbracket W_0^l x_0^{l-1} \dot{\rangle} = 0$ . After the first backprop, we have  $\delta x_0^{l-1} = \delta x_0^l + \frac{1}{\sqrt{L}} W_0^{l\top} \delta x_0^l$ , which

<!-- page 10 -->

means that the update in  $W^{l-1}$  will contain a term of the form  $W_0^{l\top} z$  for some vector  $z$ . This implies that  $W_0^l x_1^{l-1}$  will contain a term of the form  $W_0^l W_0^{l\top} z'$  for some vector  $z'$ . This term induces an additional correlation term that appears when we take the width to infinity. The  $\llbracket W_0^l x_1^{l-1} \dot{\rangle}$  is defined by isolating this additional correlation term from  $W_0^l W_0^{l\top} z'$ . The remaining term is Gaussian in the infinite-width limit, which defines the term  $\llbracket W_0^l x_1^{l-1} \widehat{\rangle}$ . Formally, we present the following definition.

<span id="page-9-0"></span>**Definition 4.1.** We define  $\llbracket Wy \rangle \stackrel{\text{def}}{=} \llbracket Wy \widehat{\rangle} + \llbracket Wy \dot{\rangle}$  for every  $W \in \mathcal{W} \cup \mathcal{W}^\top$  and  $W y \in \mathcal{V}_W$ , where

- •  $\llbracket Wy \widehat{\rangle}$  is a Gaussian variable with zero mean.  $\forall W \in \mathcal{W} \cup \mathcal{W}^\top, Wy, Wz \in \mathcal{V}_W$ ,

$$\mathrm{Cov}\left(\llbracket Wy \widehat{\rangle}, \llbracket Wz \widehat{\rangle}\right) \stackrel{\text{def}}{=} \langle y \rrbracket  z \rangle.$$

  $\forall W, W' \in \mathcal{W} \cup \mathcal{W}^\top, Wy \in \mathcal{V}_W, W'z \in \mathcal{V}_{W'}$ ,  $\llbracket Wy \widehat{\rangle}$  and  $\llbracket W'z \widehat{\rangle}$  are independent if  $W \neq W'$ .  $\llbracket Wy \widehat{\rangle}$  is also independent from  $\llbracket U \rangle$  and  $\llbracket nV \rangle$ .

- •  $\llbracket Wy \dot{\rangle}$  is defined to be a linear combination of  $\{\llbracket z \rangle : W^\top z \in \mathcal{V}_{W^\top}\}$ . Then we can unwind any  $\llbracket y \rangle$  inductively as a linear combination of  $\llbracket \bullet \widehat{\rangle}$ ,  $\llbracket U \rangle$  and  $\llbracket nV \rangle$ , which allows us to fully define

$$\llbracket Wy \dot{\rangle} \stackrel{\text{def}}{=} \sum_{W^\top z \in \mathcal{V}_{W^\top}} \llbracket z \rangle \cdot \frac{\partial \llbracket y \rangle}{\partial \llbracket W^\top z \widehat{\rangle}}.$$

## 4.2 Depthwise Scaling of Random Variables

As mentioned in Definition 4.1, both  $\llbracket x_t^l \rangle$  and  $\llbracket \widetilde{\delta} x_t^{l-1} \rangle$  can be written as linear combination of “base” random variables:  $\{\llbracket W_0^m x_s^{m-1} \widehat{\rangle}\}_{s \in \{0, \dots, t\}, m \in [L]}$ ,  $\{\llbracket W_0^{m\top} \widetilde{\delta} x_s^m \widehat{\rangle}\}_{s \in \{0, \dots, t\}, m \in [L]}$ ,  $\llbracket U \rangle$  and  $\llbracket nV \rangle$ . Moreover, the coefficients of the linear combinations can be calculated in a recursive way: by expanding  $\llbracket W_0^l x_t^{l-1} \rangle$  using Definition 4.1, we have

$$\llbracket x_t^l \rangle = \llbracket x_t^{l-1} \rangle + \frac{1}{\sqrt{L}} \llbracket W_0^l x_t^{l-1} \widehat{\rangle} + \frac{1}{\sqrt{L}} \sum_{s=1}^{t-1} \llbracket \widetilde{\delta} x_s^l \rangle \left( \frac{\partial \llbracket x_t^{l-1} \rangle}{\partial \llbracket W_0^{l\top} \widetilde{\delta} x_s^l \widehat{\rangle}} - \frac{1}{\sqrt{L}} \langle x_s^{l-1} \rrbracket  x_t^{l-1} \rangle \right).$$

The recursive formula for  $\llbracket \widetilde{\delta} x_t^l \rangle$  is similar.

Using this induction, we claim in the linear combinations, the coefficient of every  $\llbracket \bullet \widehat{\rangle}$  is  $\mathcal{O}(1/\sqrt{L})$ , and the coefficient of  $\llbracket U \rangle$  and  $\llbracket nV \rangle$  is  $\mathcal{O}(1)$ . We also claim the covariance between any pairs of random variables in the form of  $\llbracket x_t^l \rangle$  and  $\llbracket \widetilde{\delta} x_t^{l-1} \rangle$  is  $\mathcal{O}(1)$ .

<span id="page-9-1"></span>**Proposition 4.2.**  $\forall t, \forall s \leq t, \forall l, m, \forall \llbracket y \rangle \in \{\llbracket x_t^l \rangle, \llbracket \widetilde{\delta} x_t^l \rangle\}$ ,

$$\frac{\partial \llbracket y \rangle}{\partial \llbracket W_0^m x_s^{m-1} \widehat{\rangle}} = \mathcal{O}\left(\frac{1}{\sqrt{L}}\right), \; \frac{\partial \llbracket y \rangle}{\partial \llbracket W_0^{m\top} \widetilde{\delta} x_s^m \widehat{\rangle}} = \mathcal{O}\left(\frac{1}{\sqrt{L}}\right), \; \frac{\partial \llbracket y \rangle}{\partial \llbracket U \rangle} = \mathcal{O}(1), \; \frac{\partial \llbracket y \rangle}{\partial \llbracket nV \rangle} = \mathcal{O}(1).$$

$\forall t, s, l, m, \forall \llbracket y \rangle \in \{\llbracket x_t^l \rangle, \llbracket \widetilde{\delta} x_t^l \rangle\}, \forall \llbracket z \rangle \in \{\llbracket x_s^m \rangle, \llbracket \widetilde{\delta} x_s^m \rangle\}$ ,

$$\langle y \rrbracket  z \rangle = \mathcal{O}(1).$$

The reasoning of Proposition 4.2 is provided in Appendix C. Note the computation of covariance can also be written as a recursive formula. The reasoning relies essentially on an inductive argument.

## 4.3 Infinite Depth Limit

Now we formalize our argument above and obtain the formula describing the dynamics of the network when  $L \rightarrow \infty$ . We first write the coefficients of the linear combinations as a six dimensional tensor  $\mathbf{\Gamma}_{t,s,a,b,l,m}$ , where  $t, s \in \{0, \dots, T-1\}, a, b \in \{0, 1\}, l, m \in [L]$ . Specifically,  $\boldsymbol{\Gamma}_{t,s,a,b,l,m}$  represents the derivative of  $\llbracket x_t^l \rangle$  and  $\llbracket \widetilde{\delta} x_t^l \rangle$  w.r.t.  $\llbracket W_0^m x_s^{m-1} \widehat{\rangle}$  and  $\llbracket W_0^{m\top} \widetilde{\delta} x_s^m \widehat{\rangle}$ . Here, we use 0 to denote kets appears in the forward pass ( $\llbracket x_t^l \rangle$  and  $\llbracket W_0^m x_s^{m-1} \widehat{\rangle}$ ), and 1 to denote kets in the backward

<!-- page 11 -->

pass  $(\llbracket \tilde{\delta}x_t^l\rangle$  and  $\llbracket W_0^{m\top} \tilde{\delta}x_s^m\hat{\rangle})$ . Formally,  $\Gamma_{t,s,0,0,l,m} = \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket W_0^{m\top} x_s^{m-1}\hat{\rangle}}$ ,  $\Gamma_{t,s,0,1,l,m} = \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket W_0^{m\top} \tilde{\delta}x_s^m\hat{\rangle}}$ ,  $\Gamma_{t,s,1,0,l,m} = \frac{\partial\llbracket \tilde{\delta}x_t^l\rangle}{\partial\llbracket W_0^{m\top} x_s^{m-1}\hat{\rangle}}$ ,  $\Gamma_{t,s,1,1,l,m} = \frac{\partial\llbracket \tilde{\delta}x_t^l\rangle}{\partial\llbracket W_0^{m\top} \tilde{\delta}x_s^m\hat{\rangle}}$ .

However, it is hard to describe the limit of  $\Gamma$  because its size increases along with  $L$ . Therefore, we define the following set of functions  $\{\Gamma_{t,s,a,b} : [0, 1] \times (0, 1] \rightarrow \mathbb{R}\}_{t \in \{0, \dots, T-1\}, s \in \{-1, \dots, t\}, a, b \in \{0, 1\}}$ : For  $s \geq 0$ ,

$$\Gamma_{t,s,a,b} (p, q) = \sqrt{L} \cdot \Gamma_{t,s,a,b, \lceil Lp\rceil, \lceil Lq\rceil}$$

For  $s = -1$ ,  $\Gamma_{t,-1,0,0} (p, q) = \frac{\partial\llbracket x_t^{\lceil Lp\rceil}\rangle}{\partial\llbracket U\rangle}$ ,  $\Gamma_{t,-1,0,1} (p, q) = \frac{\partial\llbracket x_t^{\lceil Lp\rceil}\rangle}{\partial\llbracket nV\rangle}$ ,  $\Gamma_{t,-1,1,0} (p, q) = \frac{\partial\llbracket \tilde{\delta}x_t^{\lceil Lp\rceil}\rangle}{\partial\llbracket U\rangle}$ ,  $\Gamma_{t,-1,1,1} (p, q) = \frac{\partial\llbracket \tilde{\delta}x_t^{\lceil Lp\rceil}\rangle}{\partial\llbracket nV\rangle}$ .

Here  $l, m$  are normalized to  $[0, 1]$  so the input domain of  $\Gamma$ s are identical for different  $L$ ;  $\Gamma_{t,s,a,b,l,m}$  is multiplied by  $\sqrt{L}$  because  $\Gamma_{t,s,a,b,l,m} = \mathcal{O}(1/\sqrt{L})$  by Proposition 4.2; and the extra  $s = -1$  case helps us also capture the derivative w.r.t.  $\llbracket U\rangle$  and  $\llbracket nV\rangle$ .

Similarly, we can also define another set of function  $\{C_{t,s,a} : (0, 1] \rightarrow \mathbb{R}\}_{t,s \in \{-1, \dots, T-1\}, a \in \{0, 1\}}$  to describe the covariance between the “base” random variables:  $\forall p \in (0, 1]$ , let  $l = \lceil Lp\rceil$ ,

- •  $C_{t,s,0} (p) \stackrel{\text{def}}{=} \text{Cov}(\llbracket W_0^l x_t^{l-1}\hat{\rangle}, \llbracket W_0^l x_s^{l-1}\hat{\rangle}) = \langle x_t^{l-1} \rrbracket x_s^{l-1} \rangle$ ,
- •  $C_{t,s,1} (p) \stackrel{\text{def}}{=} \text{Cov}(\llbracket W_0^{l\top} \tilde{\delta}x_t^l\hat{\rangle}, \llbracket W_0^{l\top} \tilde{\delta}x_s^l\hat{\rangle}) = \langle \tilde{\delta}x_t^l \rrbracket  \tilde{\delta}x_s^l \rangle$ ,

For  $t = -1$ ,  $C_{-1,-1,0} (p) \stackrel{\text{def}}{=} \text{Cov}(\llbracket U\rangle, \llbracket U\rangle) = 1$ , and  $C_{-1,-1,1} (p) \stackrel{\text{def}}{=} \text{Cov}(\llbracket nV\rangle, \llbracket nV\rangle) = 1$ . By Definition 4.1, the “base” random variables of different “groups” are independent, so we only tracks the covariance listed above.

Using this definition of  $\Gamma$  and  $C$ , it is convenient to write their recursive formula in the following lemma.

<span id="page-10-0"></span>**Lemma 4.3** (Finite depth recursive formula for  $\Gamma$  and  $C$  (Informal version of Lemma C.1)).  *$\Gamma$  and  $C$  can be computed recursively as follows:*

$$\begin{aligned} \Gamma_{t,r,0,b} \left( \frac{l}{L}, q \right) &= \Gamma_{t,r,0,b} \left( \frac{l-1}{L}, q \right) + \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (l=\lceil Lq\rceil)]} \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b} \left( \frac{l}{L}, q \right) \left( \Gamma_{t,s,0,1} \left( \frac{l-1}{L}, \frac{l}{L} \right) - C_{t,s,0} \left( \frac{l}{L} \right) \right). \end{aligned}$$

$$\begin{aligned} \Gamma_{t,r,1,b} \left( \frac{l-1}{L}, q \right) &= \Gamma_{t,r,1,b} \left( \frac{l}{L}, q \right) + \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (l=\lceil Lq\rceil)]} \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,0,b} \left( \frac{l-1}{L}, q \right) \left( \Gamma_{t,s,1,0} \left( \frac{l}{L}, \frac{l}{L} \right) - C_{t,s,1} \left( \frac{l}{L} \right) \right). \end{aligned}$$

$$C_{t,s,a} (p) = \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',a,b} (l/L, q) C_{t',s',b} (q) \Gamma_{s,s',a,b} (l/L, q) dq,$$

where  $l = \lceil Lp\rceil - 1$  if  $a = 0$ , and  $l = \lceil Lp\rceil$  if  $a = 1$ .

<span id="page-10-1"></span>The proof of Lemma 4.3 is straightforward from Program 1. In Appendix C, we also give a formal proof that  $\Gamma$  and  $C$  converge when  $L$  grows to infinity, in the case where  $L$  is powers of 2. The restriction on  $L$  being powers of 2 is imposed for the convenience of the proof, and the convergence of  $\Gamma$  and  $C$  is true in the general case. Moreover, we derive the infinite depth behavior based on the recursion of  $\Gamma$  and  $C$  in Lemma 4.3.

<!-- page 12 -->

**Proposition 4.4** (Infinite depth limit of  $\Gamma$  and  $C$  (Informal version of Proposition C.2)). *In the limit  $L \rightarrow \infty$ , we have*

$$\Gamma_{t,r,0,b}(p, q) = \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (p \geq q)]} + \int_0^p \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}(p', q) \cdot (\Gamma_{t,s,0,1}(p', p') - C_{t,s,0}(p')) dp';$$

$$\Gamma_{t,r,1,b}(p, q) = \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (p \leq q)]} + \int_p^1 \sum_{s=0}^{t-1} \Gamma_{s,r,0,b}(p', q) \cdot (\Gamma_{t,s,1,0}(p', p') - C_{t,s,1}(p')) dp';$$

$$C_{t,s,a}(p) = \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',a,b}(p,q) C_{t',s',b}(q) \Gamma_{s,s',a,b}(p,q) \mathrm{d}q.$$

The proof of Proposition 4.4 follows from Lemma 4.3. A rigorous proof requires first showing the existence of a solution of the integral functional satisfied by the couple  $(\Gamma, C)$ . The solution is typically a fixed point of the integral functional in Proposition 4.4. After showing the existence, one needs to show that  $(\Gamma, C)$  converges to this limit. This typically requires controlling the difference between finite-depth and infinite-depth solutions and involves obtaining upper-bounds on error propagation. The existence is guaranteed under mild conditions on the integral functional. We omit here the full proof for existence and assume that the functional is sufficiently well-behaved for this convergence result to hold. The formal proof of the convergence of  $\Gamma$  and  $C$  for  $L = 2^k$  ( $k \in \mathbb{N}$ ) in Appendix C is a showcase of the correctness of the proposition.

This gives a convergence in distribution:

**Theorem 4.1.** *In the  $L \rightarrow \infty$  limit, the kets  $\llbracket x_s^L \rangle, s = 0, 1, \dots$ , converge in distribution as a zero-mean Gaussian process with kernel*

$$\langle x_s^L | x_t^L \rangle = C_{t,s,1}(1).$$

Thus, for each fixed neuron index  $\alpha$ , the collection  $\{x_{\alpha s}^L\}_{s \geq 0}$  converges in distribution to a zero-mean Gaussian process with kernel  $C_{t,s,1}(1)$  in the  $n \rightarrow \infty$  then  $L \rightarrow \infty$  limit.

For audience familiar with stochastic processes, we in fact have a weak convergence of the entire continuous-depth-indexed process  $\{ \llbracket x_s^p\rangle, \llbracket \delta x_s^p\rangle \}_{p \in [0,1], s \geq 0}$  in the Skorohod topology.

<span id="page-11-1"></span>

## 5 What Causes Hyperparameter Transfer?

In a popular misconception, hyperparameter transfer is implied by the existence of a limit. For example, the fact that  $\mu$ P transfers hyperparameters, in this misconception, is because of the existence of the feature learning limit (aka the  $\mu$  limit), the limit of  $\mu$ P as width goes to infinity. However, this is not the case. Indeed, there are a plethora of infinite-width limits, such as the NTK limit, but there can only be one way how the optimal hyperparameters scale, so existence cannot imply transfer. In a stronger version of this misconception, transfer is implied by the existence of a “feature learning” limit. But again, this is False, because there are infinite number of feature learning limits (where the  $\mu$  limit is the unique maximal one).

Instead, what is true is that the optimal limit implies the transfer of optimal hyperparameters. For example, in the width limit case, µP is the unique parametrization that yields a maximal feature learning limit. Compared to all other limits, this is obviously the optimal one. Hence µP can transfer hyperparameters across width.

So far, there is no a priori definition for the “optimality” of a limit: One can only tell by classifying all possible limits; it turns out only a small number of different behavior can occur in the limit, and thus one can manually inspect for which limit is the optimal one.

Similarly, in this work, to derive a depthwise scaling that allows transfer, we need to classify all possible infinite depth limits — and Depth-µP will turn out to be optimal in a sense that we define later in the paper.12 More interestingly than the width case, here we have multiple modes of feature

<span id="page-11-0"></span>

12There are important nuances here that will be spelled out in an upcoming paper. For example, if the space of hyperparameters is not chosen correctly, then it could appear that no limit is optimal in any manner. For example, if one in (widthwise) SP, one only thinks about the 1D space of the global learning rate, then all infinite-width limits are defective — and indeed there is no hyperparameter transfer where the bigger always does better.

<!-- page 13 -->

learning when taking the depth limit and it is important to discern which mode of feature learning is optimal. Thus, again, it is insufficient to derive any one limit, even with feature learning, and be able to infer it yields HP transfer.

In section 10, we provide experiments with  $1/L$  block scaling  $(\alpha, \gamma) = (1, 0)$ , aka ODE scaling, which provably induces feature learning in the infinite-depth limit, but is sub-optimal. Our results show a significant shift in the optimal learning rate with this parametrization.

## 6 Preliminaries for the General Case

For the general case, we recall and extend the notation from the previous sections and also define new ones.

**Notation** Let  $L$  be the depth of the network, i.e., the number of residual blocks, and  $n$  be the width of the network, i.e. the dimension of all hidden representations  $x^0, \dots, x^L$ . Let  $\xi \in \mathbb{R}^{d_{\text{in}}}$  be the input of the network,  $U \in \mathbb{R}^{n \times d_{\text{in}}}$  be the input layer, and  $V \in \mathbb{R}^{n \times e}$  be the output layer, so that  $x^0 = U\xi$  and the model output w.r.t.  $\xi$  is  $f(\xi) \triangleq V^\top x^L$ . Let  $\ell$  be the loss function absorbing the label, and  $\delta x^l$  be the gradient of  $x^l$  w.r.t. the loss. We denote variables at  $t$ -th training step by adding  $t$  as a subscript, e.g., the input at step  $t$  is  $\xi_t$<sup>13</sup>, the hidden representation of  $l$ -th layer at step  $t$  is  $x_t^l$ , and the model output at step  $t$  is  $f_t$ . Let  $T$  be the number of training steps.

<span id="page-12-5"></span>

## 6.1 Unified Scaling for SGD, Adam, and All Entrywise Optimizers

We extend the definition of entrywise update ([24]) for depth scaling, allowing us to study the unified depth scaling for SGD, Adam, and other optimization algorithms that perform only entrywise operations.

<span id="page-12-4"></span>**Definition 6.1.** A gradient-based update of parameter  $w$  with both width and depth scaling is defined by a set of functions  $\mathbf{Q} = \{Q_t : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_{t \geq 0}$ , and  $c, d, \delta, \gamma, \eta$ . The update at time  $t$  of the optimization is

$$w \leftarrow w - \eta n^{-c} L^{-\gamma} Q_t(n^d L^\delta g_0, \dots, n^d L^\delta g_t),$$

where  $g_s, s = 0, \dots, t$ , are the gradients of  $w$  at time  $s$ .

For SGD,  $Q_t(n^d L^\delta g_0, \dots, n^d L^\delta g_t) = n^d L^\delta g_t$ , and the “true” learning rate is  $\eta n^{-c+d} L^{-\gamma+\delta}$ . For

Adam,

$$Q_t(n^d L^\delta g_0, \dots, n^d L^\delta g_t) = \frac{\frac{1-\beta_1}{1-\beta_1^{t+1}} \sum_{s=0}^t \beta_1^{t-s} n^d L^\delta g_s}{\sqrt{\frac{1-\beta_2}{1-\beta_2^{t+1}} \sum_{s=0}^t \beta_2^{t-s} (n^d L^\delta g_s)^2 + \epsilon}},$$

and the “true” learning rate is  $\eta n^{-c} L^{-\gamma}$ .

The purpose of multiplying the gradients  $n^d L^\delta$  before  $Q_t$  is to make sure the inputs to  $Q_t$  are  $\Theta(1)$  w.r.t.  $n$  and  $L$ <sup>14</sup>; otherwise, the update might be trivial when  $n$  and  $L$  become large. For example, if gradients are  $o(1)$  entrywise, then, in Adam, directly feeding gradients to  $Q_t$  will always give an output of 0 because of the constant  $\epsilon > 0$ .

In this paper, we will only consider  $d, \delta$  such that  $n^d L^\delta g$  is  $\Theta(1)$ .<sup>15</sup> As a result, the output of  $Q_t$  is also  $\Theta(1)$  in general. Therefore,  $n^{-c} L^{-\gamma}$  decides the scale of the update and should be our focus. We call  $\eta n^{-c} L^{-\gamma}$  the *effective learning rate*.

## 6.2 µP and Widthwise Scaling

Maximal update parametrization (µP) [21] considers the change of initialization and learning rate of each weight matrix in the network when width scales up.16 It provides a unique initialization and 13Here, the input is used to perform one gradient step at training step t. We will see later that our claims should in principle hold for batched versions of the training algorithm.

<span id="page-12-2"></span><span id="page-12-1"></span><span id="page-12-0"></span>

14It is called faithfulness in Yang and Littwin [24].

<sup>15</sup>Note  $c, d, \delta, \gamma, \eta$  in Definition 6.1 can be different for parameters, so it is possible to make every parameter to satisfy the condition.

<span id="page-12-3"></span>

<sup>16</sup>Reparametrization is also included in the original µP, but it is not necessary for the purpose of this paper.

<!-- page 14 -->

learning rate of each weight matrix as a function of width n that makes the update of each weight matrix maximal (up to a constant factor). The benefit of µP is not only the theoretical guarantee but also the hyperparameter stability when scaling up the width [23].

In this paper, we assume the widthwise scaling follows  $\mu\text{P}$ . That is, the  $c$  in the effective learning rate  $\eta n^{-c} L^{-\gamma}$  and the initialization variance of each weight matrix follows Table 2.

<span id="page-13-1"></span>Table 2: Widthwise scaling of  $\mu$ P, where  $c$  (defined in Definition 6.1) describes the widthwise scaling of the effective learning rate.

|            | Input weights | Output weights | Hidden weights |
|------------|---------------|----------------|----------------|
| Init. Var. |               | n              | n              |
| c          | 0             |                |                |

## 6.3 Our Setup

We consider an L-hidden-layer residual network with biasless perceptron blocks:

$$x^0 = U\xi,$$

$$\forall l \in [L], \quad x^l = L^{-\alpha} \text{MS}(\phi(h^l)) + x^{l-1}, \quad h^l = W^l x^{l-1},$$

where MS refers to Mean Subtraction and is given by  $\text{MS}(x) = x - \langle x, 1 \rangle / n = Gx$  with  $G = I - 11^\top / n$ , for any  $x \in \mathbb{R}^n$ . The initialization and learning rate of  $U, V$  follows  $\mu\text{P}$ . The initialization of  $W^l$  follows  $\mu\text{P}$ , and the learning rate of  $W^l$  is  $\eta n^{-1} L^{-\gamma}$ .

**Mean Subtraction (MS).** In general, without mean subtraction, the mean of  $\phi$  will dominate the depthwise dynamics. For example, when  $\phi$  is relu, each layer will only add nonnegative quantities to  $x^l$  that on average is positive. Its accumulation over depth either causes the network output to blow up if the multiplier  $L^{-\alpha}$  is too large, or lack feature diversity otherwise. As we shall see, mean subtraction removes this failure mode and enable more powerful infinite-depth limits.<sup>17</sup>

**Definition 6.2.** Fix a set of update functions  $\mathbf{Q} = \{Q_t : \mathbb{R}^{t+1} \rightarrow \mathbb{R}\}_{t \geq 0}$ . A *depthwise parametrization* of the MLP residual network above is specified by a set of numbers  $\{\alpha, \gamma, \delta\}$  such that

- (a) We independently initialize each entry of  $W^l$  from  $\mathcal{N}(0, n^{-1})$
- (b) The gradients of  $W^l$  are multiplied by  $nL^\delta$  before being processed by  $Q_t$ : i.e., the update at time  $t$  is
  $$W^l \leftarrow W^l - \eta n^{-1} L^{-\gamma} Q_t^l (nL^\delta g_0, \dots, nL^\delta g_t) \quad (4)$$
  where  $g_s, s = 0, \dots, t$ , are the gradients of  $W^l$  at time  $s$  and  $Q_t$  is applied entrywise.

**Miscellaneous notations.** For a vector  $x$ , let  $[x]_i$  be its  $i$ -th coordinate. For a matrix  $M$ , let  $[M]_i$  be its  $i$ -th row. Let  $I$  be the identity matrix, and  $\mathbf{1}$  be the full one vector. For  $m \in \mathbb{N}^+$ , let  $[m] = \{1, \dots, m\}$ . Let  $\otimes$  be the Kronecker product.

<span id="page-13-0"></span>

## 7 Classification of Depthwise Parametrizations

In this section, we provide a comprehensive description of the impact of depth parametrization on stability and update size. For this purpose, we only have two scalings to keep track of: the branch multiplier and the learning rate scaling because the initialization scale is fixed by the faithfulness property (defined below). Requiring that the features don’t blow up at initialization means that

<span id="page-13-2"></span>

<sup>17</sup>Note that using an *odd* nonlinearity will also achieve similar results because they have no mean under a symmetrically distributed input, which is approximately the case for  $h^1$  throughout training. This is the case for  $\phi = \text{identity}$  that we discussed earlier. But it turns out odd nonlinearities minimize feature diversity, so mean subtraction is a much better solution.

<!-- page 15 -->

the branch multipliers must be at most  $\Theta(1/\sqrt{L})$ . Assuming the updates are faithful (i.e., input to gradient processing functions are  $\Theta(1)$  entrywise), the update size can be at most  $1/L$  for the hidden layers, by an (Jacobian) operator-norm argument, but potentially much less. Naively speaking, there can be a trade-off between update size and initialization: if initialization is large, then the update may need to be small so as not to blow up the other parts of the network; likewise if the initialization is small, then the update size can be larger. But one may be surprised that a careful calculation shows that there is no trade-off: we can maximize both initialization and update size at the same time.

Before delving into the details, let us first define the notions of training routine, stability, faithfulness, and non-triviality. Hereafter, all the asymptotic notations such as  $\mathcal{O}$ ,  $\Omega$  and  $o$  should be understood in the limit “ $n \rightarrow \infty$ , then  $L \rightarrow \infty$ ”. For random variables, such notations should be understood in the sense of weak convergence (convergence in distribution). When we use the notation  $x = \mathcal{O}(1)$  for some vector  $x = (x_1, \dots, x_n) \in \mathbb{R}^n$ , it should understood in the sense that for all  $i \in [n]$ ,  $x_i = \mathcal{O}(1)$ . Lastly, we will use bold characters (e.g.  $\mathbf{h}$  instead of  $h$ ) to denote ‘batched’ versions of the quantities. This is just to emphasize that the following claims should hold for batched quantities as well.

*Remark:* in this section, we state the results as “claims” instead of theorems. In Appendix F.4, we provide “heuristic” proofs that can be made rigorous under non-trivial technical conditions. We also showcase the correctness of the claims by proving them rigorously in our linear setting in Appendix D. We believe this additional layer of complexity is unneeded and does not serve the purpose of this paper.

Definition 7.1 (Training routine). A training routine is the package of $\eta$, $\boldsymbol{Q}$, and the input batches. Definition 7.2 (Stability). We say a parametrization is

1. stable at initialization if

$$\mathbf{h}_0^l, \mathbf{x}_0^l = \mathcal{O}(1), \forall l \in [L], \quad \text{and} \quad \mathbf{f}_0 = \mathcal{O}(1). \quad (5)$$

2. *stable during training* if for any training routine, any time  $t \geq 0$ ,  $l \in [L]$ , we have

$$\Delta \mathbf{h}_t^l, \Delta \mathbf{x}_t^l = \mathcal{O}(1), \forall l \in [L], \quad \text{and} \quad \Delta \mathbf{f}_t = \mathcal{O}(1),$$
where the symbol ‘ $\Delta$ ’ refers to the change after one gradient step.

We say the parametrization is stable if it is stable both at initialization and during training.

**Definition 7.3** (Faithful). We say a parametrization is *faithful at step t* if  $\mathbf{h}_t^l = \Theta(1)$  for all  $l \in [L]$ . We say the parametrization is *faithful* if it is faithful for all  $t$ . We also say it is *faithful at initialization* (resp. faithful during training) if this is true at  $t = 0$  (resp. for  $t \geq 1$ ).

Note faithfulness here refers to “faithfulness to  $\phi$ ”, meaning the input to  $\phi$  is  $\Theta(1)$ . This is different from the definition of faithfulness in Yang and Littwin [24], where faithfulness refers to “faithfulness to  $Q$ ” meaning the input to  $Q$  is  $\Theta(1)$ . “faithfulness to  $Q$ ” is already assumed in this work as mentioned in Section 6.1.

**Definition 7.4** (Nontriviality). We say a parametrization is *trivial* if for every training routine and any time  $t \geq 1$ ,  $\mathbf{f}_t - \mathbf{f}_0 \xrightarrow{\text{a.s.}} 0$  in the limit “ $n \rightarrow \infty$ , then  $L \rightarrow \infty$ ” (i.e., the function does not evolve in the infinite-width-then-depth limit). We say the parametrization is *nontrivial* otherwise.

**Definition 7.5** (Feature Learning). We say a parametrization induces *feature learning* in the limit “ $n \rightarrow \infty$ , then  $L \rightarrow \infty$ ”, if there exist a training routine, and  $t \geq 1$ , and any  $\lambda > 0$ , we have  $\Delta \mathbf{h}_t^{\lfloor\lambda L\rfloor} = \Theta(1)$ .

## 7.1 Main Claims

We are now ready to state the main results. The next claim provides a necessary and sufficient condition under which a parametrization is stable at initialization.

<span id="page-14-0"></span>**Claim 7.1.** *A parametrization is stable at initialization iff  $\alpha \geq 1/2$ .*

<span id="page-14-1"></span>Claim 7.1 is not new and similar results were reported by Hayou et al. [7]. However, Hayou et al. [7] focuses on initialization and lacks a similar stability analysis during training. In the next result, we identify two different behaviours depending on the scaling of the learning rate.

<!-- page 16 -->

Claim 7.2. Consider a parametrization that is stable at initialization. Then the following hold (separately from each other).

- • *It is stable during training as well iff  $\alpha + \gamma \geq 1$*
- • *It is nontrivial iff  $\alpha + \gamma \leq 1$* .

*Therefore, it is both stable and nontrivial iff  $\alpha + \gamma = 1$ .*

From Claim 7.1 and Claim 7.2, having  $\alpha + \gamma = 1$  and  $\alpha \geq 1/2$  is a necessary and sufficient condition for a parametrization to be stable and nontrivial throughout training. In the next result, we therefore restrict our analysis to such parametrizations and study their faithfulness.

<span id="page-15-2"></span>Claim 7.3. Consider a stable and nontrivial parametrization. The following hold (separately from each other).

- • It is faithful at initialization iff  $\alpha \geq 1/2$ . As a result,  $\alpha = 1/2$  is the minimal choice of  $\alpha$  that guarantees faithfulness.
- • It is faithful during training iff  $\alpha \leq 1$ .

Therefore, a stable and nontrivial parametrization is faithful iff  $\alpha \in [1/2, 1]$ .

The first claim follows from well-known calculations of randomly initialized residual networks [7]. For the second claim, the intuition here is just that if  $\alpha + \gamma = 1$  and  $\alpha > 1$  then  $\gamma < 0$ , i.e., the update size blows up with depth. This would then cause the input to the nonlinearities to blow up with size. One might argue that faithfulness at initialization is not important (e.g. features at initialization could converge to zero without any stability or triviality issues) and what matters is faithfulness throughout training. It turns out that faithfulness at initialization plays a crucial role in the optimal use of network capacity. To see this, we first define the notion of feature diversity exponent, which relates to the similarity in the features of adjacent layers.

**Definition 7.6** (Feature Diversity Exponent). We say a parametrization has feature diversity exponent  $\kappa \geq 0$  if  $\kappa$  is the maixmal value such that for all  $\lambda \in [0, 1]$  and sufficiently small  $\epsilon > 0$ , and all time  $t$ ,

$$\frac{1}{\sqrt{n}} \left\| \boldsymbol{x}_t^{\lfloor(\lambda+\epsilon)L\rfloor} - \boldsymbol{x}_t^{\lfloor\lambda L\rfloor} \right\| = \Omega(\epsilon^{1-\kappa}),$$
where  $\Omega(1)$  should be interpreted in the limit “ $n \rightarrow \infty$ , then  $L \rightarrow \infty$ , then  $\epsilon \rightarrow 0$ ”. We say a parametrization is *redundant* if  $\kappa = 0$ .

In other words, the feature diversity exponent  $\kappa$  is a measure of how different the outputs are in layers that are close to each other. With  $\kappa = 0$ , the output of each layer is essentially the same as the output of the previous layer in the sense that the rate of change from one layer to the next is bounded (at least locally), and hence the network is intuitively “wasting” parameters.

<span id="page-15-0"></span>**Claim 7.4.** *Consider a stable and nontrivial parametrization that is furthermore faithful during training (but not necessarily at initialization). Then it is redundant if  $\alpha \in (1/2, 1]$ .*

To understand the intuition behind Claim 7.4, let us see what happens when  $\alpha > 1/2$ . In this case, the randomness of the initialization weights will have no impact on training trajectory as depth increases. To see this, consider some layer index  $\lfloor \lambda L \rfloor$ . The blocks are divided by  $L^\alpha$  which is larger than the magnitude of accumulated randomness (of order  $(\lambda L)^{1/2}$ ). This basically destroys all the randomness from initialization and therefore the randomness in the learned features will consist only of that coming from  $U$  and  $V$  (input and output matrices). When depth goes to infinity, the contribution of the randomness in two adjacent layers becomes less important, we end up with adjacent layers becoming very similar because the gradients to these layers are highly correlated.

In contrast, we have the following result, which defines Depth-µP.

<span id="page-15-1"></span>Claim 7.5 (Depth-µP). $\alpha = \gamma = 1/2$ is the unique parametrization that is stable, nontrivial, faithful, induces feature learning, and achieves maximal feature diversity with $\kappa = 1/2$.

In terms of feature diversity, a phase transition phenomenon occurs when  $\alpha = 1/2$ . More precisely, for Depth- $\mu$ P, we can show that  $n^{-1/2} \left\| \boldsymbol{x}_t^{\lfloor(\lambda+\epsilon)L\rfloor} - \boldsymbol{x}_t^{\lfloor\lambda L\rfloor} \right\| = \mathcal{O}(\epsilon^{1/2})$  while the same quantity is

<!-- page 17 -->

 $\mathcal{O}(\epsilon)$  for all  $\alpha \in (1/2, 1]$ , which suggests that Depth- $\mu$ P yields *rough* path for  $\mathbf{x}_t$ . This allows the features to change significantly from one layer to the next, hence efficiently using the parameters. For readers who are familiar with rough path theory, the  $1/2$  continuity exponent is a result of Brownian increments in the path.<sup>18</sup>

Moreover, with  $\alpha = 1$ , there is a phenomenon of feature collapse in the sense that the features will be contained in the  $\sigma$ -algebra generated by the input and output layers, but contains no randomness from the hidden layers (see Appendix F.2). Intuitively, the case of  $\alpha = 1$  is analogous to width situation, where deep mean field collapses to a single neuron (all neurons become essentially the same). For depth, the features (layers) are still relatively different but the redundancy does not allow significant variety in these features.

## 7.2 Sublety: Layerwise (local) linearization but not global linearization

<span id="page-16-2"></span>**Definition 7.7.** We say a parametrization induces layerwise linearization iff each layer can be linearized without changing the network output when  $L \rightarrow \infty$ , that is,  $\forall l \in [L]$ ,

$$L^{-\alpha} G \left( \phi(W_t^l \mathbf{x}_t^{l-1}) - \phi(W_0^l \mathbf{x}_t^{l-1}) - \phi'(W_0^l \mathbf{x}_t^{l-1}) \odot ((W_t^l - W_0^l) \mathbf{x}_t^{l-1}) \right) = o(L^{-1})$$
<span id="page-16-1"></span>**Claim 7.6.** *A stable and nontrivial parametrization induces layerwise linearization iff  $\alpha \in [1/2, 1)$ .*

However, note that this does not imply the entire network is linearized (w.r.t. all the parameters in the sense of Neural Tangent Kernel). In our setup, where the input and output layers are initialized at a constant scale (w.r.t.  $L$ ), it is actually not possible to have a kernel limit. Even in our linear case in Section 4, one can see the learned model is not linear.

If the initialization of the output layer is  $L$  times larger than our setup (assuming  $L \ll n$  so the widthwise scaling still follows  $\mu$ P), it may induce a parametrization that can linearize the entire network. In that situation, the learning rate has to be  $L$  times smaller than Depth- $\mu$ P to obtain stability during training, so the change of parameters is also  $L$  times smaller, which can lead to the linearization of the entire network. Since we focus on maximal feature learning, the rigorous argument is beyond the scope of this paper.

## 8 Feature Diversity

In this section, we show that the choice of nonlinearity and placement of nonlinearities can affect feature diversity greatly.

## 8.1 Gradient Diversity

*Gradient diversity* is an important factor toward feature diversity. Observe that the gradient  $\delta x^l$  at  $x^l$  is continuous in  $l$  in the limit  $L \rightarrow \infty$ . In a linear model (or the pre-nonlin model, where nonlinearity is put before the weights), this causes  $\delta h^l = L^{-\alpha} \delta x^l$  to be very similar between neighboring blocks. As a result (because the weights  $W^l$  receives an update proportional to  $\delta h^l \otimes x^{l-1}$ ), in the next forward pass, neighboring blocks contribute very similarly to the main branch  $x^l$ . This leads to a waste of model capacity.

## 8.2 Pre-Nonlin Leads to Poor Performance

For example, in Figure 2, for a relu pre-nonlin resnet (i.e. blocks are given by  $W^l \phi(x^{l-1})$  instead of  $\phi(W^l x^{l-1})$ ), we see that although Depth- $\mu P$  indeed transfers hyperparameters (as predicted by our theory), the performance is dramatically worse than the post-nonlin resnet in Figure 10, and depth gives no performance gains beyond 8 layers. Specifically, it is because  $\delta h^l = L^{-\alpha} \delta x^l$  like the linear case, and  $\phi(x^{l-1})$  is also similar between neighboring blocks. As a result, the gradient of the weights  $W^l$ , proportional to  $\delta h^l \otimes \phi(x^{l-1})$ , has little diversity compared to nearby blocks.

<span id="page-16-0"></span>

18The reader might ask whether we can obtain an exponent smaller than 1/2. This is indeed possible, but it will entail using correlated weights. We leave this question for future work.

<!-- page 18 -->

<span id="page-17-0"></span>LogLoss Min LogLoss og2(L) Log2( /1e-3

<span id="page-17-1"></span>Figure 2: Pre-Nonlin Leads to Poor Performance Although Depth-µP for prenonlin resnet indeed transfers hyperparameters (Left), depth gives no performance gains beyond 8 layers and the performance is dramatically worse than the post-nonlin resnet (Right). In right plot, the "Min LogLoss" is minimal log loss over all block multiplier and learning rate. Networks are trained on CIFAR-10 with Adam. See Figure 10 for more details about the setup.

LogLoss Min LogLoss

Log2( /1e-3) og2(L)

Figure 3: Improving performance with absolute value non-linearity, which maximizes feature diversity. (Networks are trained on CIFAR-10 with Adam.). See Figure 10 for more details about the setup.

## 8.3 Maximizing Feature Diversity with Absolute Value Nonlinearity

In a nonlinear model, we have  $\delta h^l = \delta x^l \odot \phi'(h^l)$ . Because  $h^l$  is almost independent from all other  $h^m$ ,  $m \neq l$  in the Depth- $\mu$ P limit,  $\phi'(h^l)$  can serve to decorrelate the  $\delta h^l$ , depending on what  $\phi$  is. For example, if  $\phi$  is relu, then  $\phi'$  is the step function.  $h^l$  is approximately a zero-mean Gaussian in the Depth  $\mu$ P limit, so that  $\phi'(h^l)$  is approximately 0 or 1 with half probability each. This decorrelates  $\delta h^l$  much better than the linear case. But of course, this line of reasoning naturally leads to the conclusion that  $\phi' = \text{sign}$  would be the best decorrelator of  $\delta h^l$  and the maximizer of feature diversity (with  $\phi$  among the class of positively 1-homogeneous functions) — then  $\delta h^l$  and  $\delta h^m$  are completely decorrelated for  $l \neq m$ .

Indeed, as shown in Figure 3, swapping in absolute value for  $\phi$  dramatically improves the training performance of deep (block depth 1) resnets.

In general, in lieu of absolute value, any even nonlinearity would suffice.

## 8.4 Feature Diversity is in Tension with Layerwise Linearization

The reason that  $\phi'(h^l)$  can decorrelate  $\delta h^l$  is very much related to layerwise linearization. Recall that in Depth- $\mu$ P,  $h^l$  can be decomposed to a zero-mean Gaussian part  $\hat{h}^l$  of size  $\Theta(1)$  and a correction term  $\dot{h}^l$  of size  $\Theta(L^{-1/2})$  (corresponding to the decomposition  $\llbracket h^l\rangle = \llbracket h^l \widehat{\rangle} + \llbracket h^l \dot{\rangle}$ ).  $\hat{h}^l$  is independent from  $\hat{h}^m$  for  $m \neq l$  but  $\dot{h}^l$  can be very strongly correlated to all other  $\dot{h}^m$ . Thus,  $\phi'(h^l)$  can decorrelate  $\delta h^l$  precisely because  $\hat{h}^l$  dominates  $\dot{h}^l$ , and this is also precisely the reason we have layerwise linearization.

<!-- page 19 -->

In the  $1/L$  scaling  $(\alpha, \gamma) = (1, 0)$ ,  $\hat{h}^l$  is on the same order as  $\dot{h}^l$  and layerwise linearization does not occur, but also  $\phi'(h^l)$  can no longer effectively decorrelated  $\delta h^l$ .

Once again, we remind the reader that layerwise linearization in this case is not detrimental (in this block depth 1 case) because  $\hat{h}^l$  in fact accumulate contributions from the learned features of all previous blocks and thus strongly depends on the learning trajectory (in contrast to the (widthwise) NTK case where  $\hat{h}^l$  is already determined at initialization).

<!-- page 20 -->

<span id="page-19-2"></span>*[Diagram: two line plots titled "step=10000:11000, relu, no LN" (left) and "step=37000:38000, relu, no LN" (right). Both have x-axis Log$_2$(TotalLayers) from 2 to 10, y-axis Min LogLoss, and two curves, block depth 1 (red) and block depth 2 (blue). Block depth 2 lies above block depth 1 throughout on the left, and the curves nearly coincide for large TotalLayers on the right.]*

<span id="page-19-3"></span>Figure 4: Block Depth 2 < Block Depth 1, Relu. In relu resnet with no LN, block depth 2 does worse than block depth 1 when matching total number of layers (and thus parameter count). However, training longer (38000 steps, Right) helps it catch up (compared to 11000 steps, Left). The y-axis is minimal log loss over all block multiplier and learning rate

*[Diagram: two line plots titled "step=10000:11000, abs, with LN" (left) and "step=37000:38000, abs, with LN" (right). Both have x-axis Log$_2$(TotalLayers) from 2 to 10, y-axis Min LogLoss, and two curves, block depth 1 (red) and block depth 2 (blue). Block depth 2 stays clearly above block depth 1 in both plots.]*

Figure 5: Block Depth 2 < Block Depth 1, Abs. In abs resnet with LN, block depth 2 does significantly worse than block depth 1 when matching total number of layers (and thus parameter count). Training longer (38000 steps, Right) does not close the performance gap (compared to 11000 steps, Left). The y-axis is minimal log loss over all block multiplier and learning rate

<span id="page-19-0"></span>

## 9 Block Depth 2 and Above

Remark on notation: Here and in the next section, all big-O notation is in L only; the scaling in width is assumed to be in µP.

In most of this work, we have considered depth-1 MLP for  $g^l$  in eq. (1), it's straightforward to derive and classify the infinite-width-then-infinite-depth limits for larger depths in each block. In particular, the following  $1/\sqrt{L}$  scaling still makes sense in this more general setting with block depth  $k$  and leads to a well defined limit:

$$x^l = x^{l-1} + \frac{a}{\sqrt{L}} \cdot g^l(x^{l-1}; W^{l1}, \dots, W^{lk}), \quad \Theta(1) \text{ initialization scale,} \quad \Theta(1/\sqrt{L}) \text{ learning rate} \quad (6)$$

This is what we call Depth-µP in the block depth 1 case, but we shall not use this name in the general block depth case because this parametrization is no longer optimal. 19

## **9.1 Block Depth $\geq 2$ is Defective**

<span id="page-19-1"></span>A very clear symptom of this is that the performance of block-depth-2 resnets is worse than that of block-depth-1 networks, when matching parameter count, although they can (but not always) catch up after training for a long time (figs. 4 and 5). Simultaneously, we are seeing nontrivial or even significant hyperparameter shifts as the total number of blocks increases (fig. 6).

19What we exactly mean by optimal will be explained below.

<!-- page 21 -->

<span id="page-20-0"></span>LogLoss LogLoss

( /

Log2( /1e-3)

Figure 6: Block Depth 2 Hyperparameter Shift in relu resnet with no LN (Left) and abs resnet with LN (Right).

## 9.2 Defect of $1/\sqrt{L}$ Scaling in Block Depth 2

The reason that the  $1/\sqrt{L}$  scaling is no longer fine in the block depth  $\geq 2$  case is the *linearization of the multiplicative interaction* between the layers in the block. Indeed, just like the block depth 1 case, the  $1/\sqrt{L}$  scaling forces the weight updates  $\Delta W$  of each weight matrix to be  $\Theta(\sqrt{L})$  smaller than the initialization  $W_0$ . Thus, within the block, the training dynamics when depth  $L$  is large is in the kernel regime, where the contribution to the block output  $g(x; W^\bullet)$  is only a *summation*, instead of *product*, of individual contributions from each layer's weights updates.

When aggregated over all  $L$  blocks, the result is that there is only multiplicative interaction of  $\Delta W$  across blocks but not within layers. In other words, the network output is dominated, for example in the linear case, by the contributions of the form  $M^L \cdots M^1$  where each  $M^l$  can be one of  $I, W_0^{l2}W_0^{l1}, W_0^{l2}\Delta W^{l1},$  or  $\Delta W^{l2}W_0^{l1},$  but NOT  $\Delta W^{l2}\Delta W^{l1}$ . All other contributions (which all involve within-block interactions like  $\Delta W^{l2}\Delta W^{l1}$ ) are subleading. In the general nonlinear case, replacing the block

$$\phi(W^{l2} \phi(W^{l1} x^{l-1}))$$

with the linearized version

$$\phi(h_\wedge^l) + \phi'(h_\wedge^l) \odot [\Delta W^{l2} \phi(h_\vee^l)] + \phi'(h_\wedge^l) \odot [W_0^{l2} (\phi'(h_\vee^l) \odot [\Delta W^{l1} x^{l-1}])].$$

will achieve the same performance as depth  $L \rightarrow \infty$ , where  $h_{\wedge}^l = W_0^{l2} \phi(h_{\vee}^l)$  and  $h_{\vee}^l = W_0^{l1} x^{l-1}$ .

When block depth k = 1 (our main subject of study in this work), all interactions are included but this is no longer true when k > 1.

In fig. 7, the heatmap of loss as a function of block multiplier and learning rate demonstrates this vividly for block depth 2.

**Small depth** The optimal sublevel set of (learning rate, block multiplier) has slope  $\approx -2$  when the number of blocks is  $2^1$ . In other words, around the optimum, double the learning rate while dividing the block multiplier by 4 has similar performance. This is because  $\Delta W^{l1}$  and  $\Delta W^{l2}$  interact *multiplicatively*, so that doubling their sizes leads to quadrupling their contribution to the block output. The simultaneous decrease of block multiplier by 4 then roughly keep their contribution invariant in size.

**Large depth** On the other hand, the optimal sublevel set has slope  $\approx -1$  when the depth is  $2^{10}$ . Doubling the learning rate while halving the block multiplier has similar performance. This reflects the fact that  $\Delta W^{l1}$  and  $\Delta W^{l2}$  now interact *additively*.

Intermediate depths interpolate this phenomenon, as seen in the plot for depth 2 5 .

In the same heatmaps, one can see the optimal (learning rate, block multiplier) (in the  $1/\sqrt{I}$  parametrization) shifts from the middle of the grid to the upper left as depth goes from  $2^5$  to  $2^{10}$ , demonstrating the lack of hyperparameter transfer.

<!-- page 22 -->

<span id="page-21-0"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_21_Figure_766.jpeg)

Figure 7: The "slope" of the optimal sublevel set in the (learning rate, block multiplier) space changes from  $-2$  to  $-1$  as depth goes from  $2^1$  to  $2^{10}$ . Here we use absolute value nonlinearity with layer normalization, block depth 2, and networks are trained for 50 epochs with Adam on CIFAR-10.

Finally, we note that the  $1/\sqrt{L}$  scaling still yields a  $L \rightarrow \infty$  limit where the network still learns features as a whole, even though within each block this is no longer true. Thus, this is another reminder that mere "feature learning" does not imply "hyperparameter transfer"!

### 9.3 Classification of Parametrizations

These heatmaps already demonstrate that no parametrization of (global learning rate<sup>20</sup>, block multiplier) can transfer hyperparameters robustly, because any such parametrization can only *shift* the heatmaps but not *stretch* them, so one cannot "transfer" a sublevel set of one slope into a sublevel set of another slope.

But even if we allow learning rate to vary between layers in a block, no stable, faithful, nontrivial parametrization can avoid the linearization problem described above.

For simplicity, fix a positive-homogeneous nonlinearity and block depth 2.<<sup>21</sup> We consider the space of hyperparameters consisting of the learning rate for each of the layers in a block, as well as the block multiplier (one for each block); WLOG all weights are initialized  $\Theta(1)$ .<sup>22</sup> This yields a space of dimension blockdepth + 1 = 3.

Indeed, for this to happen, the weight update  $\Delta W^{li}$  must be at least of order  $\Omega(1)$  (size of initialization) for some  $i$ . But this would contribute a drift term to the block output  $g^l = g^l(x^{l-1}; W^\bullet)$  that is as large as the noise term. This then implies that either the parametrization is unstable (if the block multiplier  $L^{-\alpha}$  is  $\Omega(1/L)$ ) or lacks feature diversity (if the block multiplier  $L^{-\alpha}$  is  $O(1/L)$ ).

For example, in a linear model,

$$L^\alpha \llbracket g^l\rangle = \llbracket W^{l2}W^{l1}x^{l-1}\rangle = \llbracket W_0^{l2}W^{l1}x^{l-1}\hat{\rangle} + \llbracket W_0^{l2}W^{l1}x^{l-1}\dot{\rangle} + \llbracket \Delta W^{l2}W^{l1}x^{l-1}\rangle.$$

 $\llbracket W_0^{l2}W^{l1}x^{l-1}\hat{\rangle}$  is independent and zero-mean across  $l$  (the noise term), while  $\llbracket W_0^{l2}W^{l1}x^{l-1}\dot{\rangle} + \llbracket \Delta W^{l2}W^{l1}x^{l-1}\rangle$  is correlated across  $l$  (the drift term).  $\llbracket W_0^{l2}W^{l1}x^{l-1}\hat{\rangle}$  is always  $\Theta(1)$  because the  $W_0^{l2}, W_0^{l1}$  are. If  $\Delta W^{l2}$  is  $\Omega(1)$ , then  $\llbracket \Delta W^{l2}W^{l1}x^{l-1}\rangle = \Omega(1)$  as well, making the drift term as large as the noise term. If  $\Delta W^{l1}$  is  $\Omega(1)$ , then  $\llbracket W_0^{l2}\Delta W^{l1}x^{l-1}\dot{\rangle} = \Omega(1)$ , causing  $\llbracket W_0^{l2}W^{l1}x^{l-1}\dot{\rangle} = \llbracket W_0^{l2}W_0^{l1}x^{l-1}\dot{\rangle} + \llbracket W_0^{l2}\Delta W^{l1}x^{l-1}\dot{\rangle}$  to be  $\Omega(1)$ .<sup>23</sup>

The same argument can be straightforwardly adapted to nonlinear MLPs (with mean subtraction) and arbitrary block depth  $\geq 2$ , and as well to general nonlinearities that are not necessarily positive-homogeneous, with hyperparameter space enlarged to include initialization.

<span id="page-21-1"></span>

<sup>20</sup> meaning, the learning tied across all layers in a block

<span id="page-21-2"></span>

<sup>21</sup> but our arguments generalize trivially to arbitrary block depth  $\geq 2$ 

<span id="page-21-4"></span><span id="page-21-3"></span>

<sup>22</sup> This is WLOG because the nonlinearities are homogeneous

<sup>23</sup> One can also observe that if  $\Delta W^{l1} = \Omega(1)$ , then by symmetry the backward pass suffers the same problem. But for general block depth, this argument does not say anything about the middle layers, while the argument presented above implies that  $\Delta W^{li}$  cannot be  $\Omega(1)$  for any  $i$ .

<!-- page 23 -->

## 9.4 So What is the Optimal Parametrization?

All of the above considerations suggest that we are missing crucial hyperparameters in our consideration when increasing the complexity of each block. Our study right now is akin to the naive study of the 1-dimensional hyperparameter space of the global learning rate in SP. Discovering these missing hyperparameters will be an important question for future work.

<!-- page 24 -->

<span id="page-23-2"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_23_Figure_318.jpeg)

Figure 8: Trained linear network converges to its infinite width limit which is computed recursively based on  $\Gamma$  and  $C$ . Depth is fixed at 64, width varies between  $2^7, 2^8, \dots, 2^{13}$ . Networks are trained with SGD for 10 steps. The root mean square statistics ( $y$ -axis) at 1st, 5th and 10th steps are plotted using solid lines where the  $x$ -axis is the width. The root mean square values are computed on the outputs of some of the layers (including the input layer, output layer, and hidden layers at each quarter). The corresponding value for the infinite width is indicated with dashed lines.

<span id="page-23-4"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_23_Figure_320.jpeg)

Figure 9: Under Depth- $\mu$ P, infinite wide linear network training converges when increasing the depth. Infinite wide linear networks of depth  $2^4, 2^5, \dots, 2^9$  are computed recursively based on  $\Gamma$  and  $C$ . The root mean square statistics ( $y$ -axis) at 1st, 5th and 10th steps are plotted across the depth ( $x$ -axis).

<span id="page-23-1"></span>

## 10 Experiments

<span id="page-23-0"></span>

### 10.1 Verifying the Theory in the Linear Case

In Section 4, we showed that a complete description of the training dynamics of linear networks can be formulated in terms of  $\Gamma$  and  $C$ . In this section, we provide empirical results supporting our theoretical findings. We first verify the finite-depth recursive formula for  $\Gamma$  in Lemma 4.3 is the correct limit when the width goes to infinity, then proceed to show that the infinite-depth limit is the correct one.

**Infinite-width limit.** In Figure 8, we train a series of 64-layer linear networks of width  $2^7, 2^8, \dots, 2^{13}$  with 1, 5, 10 steps on MNIST, and plot the root mean square<sup>24</sup> of the layer outputs using solid lines. We also compute the infinite width limit of the corresponding statistics using the recursive formula for  $\Gamma$  and plot them as dashed horizontal lines. For clarity of the figure, we only plot the statistics of the input layer, output layer, and hidden layers of index 16, 32, 48, and 64. It is clear that as the width grows, the solid lines converge to the dashed lines consistently across the training steps. It indicates that our computation of the infinite width limit is correct.

**Infinite-depth limit.** We verify that the infinite *width* limit above converges when the *depth* grows. We consider linear networks of the same architecture but vary the depth from  $2^4$  to  $2^9$ . We again compute the root mean square values of the layer outputs using the recursive formula for  $\Gamma$ , and plot them in Figure 9 with depth being  $x$ -axis. For clarity of the figure, we only plot the statistics of the input layer, output layer, and hidden layers of index  $L/4, L/2, 3L/4$ , and  $L$ . One can observe that

<span id="page-23-3"></span>

<sup>24</sup>The root mean square of a vector  $x = (x_1, \dots, x_n)$  is  $\sqrt{\frac{\sum_{i=1}^n x_i^2}{n}}$ , which is denoted as “12” in Figures 8 and 9.

<!-- page 25 -->

<span id="page-24-0"></span>the statistics of the layer outputs converge quickly when the depth grows from 2 4 to 2 9 , which verifies our convergence result.

(1/2, 1/2), step=0:1000 , lo a)=1. ( , ) = (1/2, 1/2), step=37000:38000 , log2 (a)=1.0

| LogLoss |                              |   | LogLoss     |                                                  |   |              |
|---------|------------------------------|---|-------------|--------------------------------------------------|---|--------------|
|         |                              |   |             | 1                                                | 0 |              |
|         | /1e-3)                       |   |             |                                                  |   | Log2( /1e-3) |
|         | ), step=0:1000 , Log2(a)=1.0 |   |             | ( , ) = (1/2, 0), step=37000:38000 , Log2(a)=1.0 |   |              |
|         |                              |   | 0.0         | L = 2 k , k =                                    |   |              |
|         |                              |   | 0.5         | 7 3                                              |   |              |
| LogLoss |                              |   | LogLoss 2.0 |                                                  |   |              |
|         |                              | 8 |             |                                                  |   |              |
|         | /1e-                         |   |             |                                                  |   | Log2( /1e-3) |
|         | :1000 , log2 (a)=1.0         |   |             | ( , ) = (0, 0), step=37000:38000 , log2 (a)=1.0  |   |              |
| LogLoss |                              |   | LogLoss     |                                                  |   |              |

Log2( /1e-3) Log2( /1e-3)

Figure 10: Train logloss versus learning rate for width  $n = 256$  and varying depths. The network consists of MLP blocks (with block depth 1), trained for 50 epochs on CIFAR10 dataset using Adam. The batch size is fixed to 64. We tune the depth  $2^3$  network to obtain the optimal  $(\log_2(a), \log_2(\eta/1e - 3)) = (1, 0)$ , and scale all deeper networks using  $2^3$  as base depth. The reader can check that the  $L = 2^3$  curves in each columns are the same. We show the logloss versus the learning rate of the hidden layers (input/output layers fixed) for three parametrizations: Depth- $\mu$ P (**Top**), Scaling only the blocks (no LR scaling), i.e.  $\gamma = 0$  (**Middle**), and Standard Parametrization without any scaling ( $\alpha = \gamma = 0$ ) (**Bottom**). Each curve represents the average training loss over a time slice of 1000 steps for depths  $2^k$  for  $k \in \{1, 2, \dots, 10\}$ . Confidence intervals are based on 5 seeds. The results show that Depth- $\mu$ P preserves the optimal learning rate while consistently improving the training loss as depth increases. If we only scale the blocks without scaling the LR ( $\alpha = 1/2, \gamma = 0$ ) when training with Adam, the optimal learning rate shifts significantly with depth. With standard parametrization without any depth scaling (common practice), the results show a significant shift in the optimal learning rate as well. For SP, we cap the log loss at 1, which is why for depth  $2^9, 2^{10}$ , we have a black horizontal line at  $LogLoss = 1$ .

## 10.2 Hyperparameter Transfer

In this section, we provide empirical evidence to show the optimality of Depth-µP scaling and the transferability of some quantities across depth. We train vanilla residual network with block depth 1

<!-- page 26 -->

(1 MLP layer in each residual block) on CIFAR-10 dataset using Adam optimizer, batch size 64, for 50 epochs (input and output layers are fixed). The network is parameterized as follows

$$x^l = x^{l-1} + a \times L^{-\alpha} \text{MS}(\phi(W^l x^{l-1})),$$

and the weights are trained with the rule

$$W^l \leftarrow W^l - \eta \times n^{-1} L^{-\gamma} Q_t^l(nL^\delta g_0, \dots, nL^\delta g_t),$$

where the learning rate  $\eta$  and the block multiplier  $a$  are the *hyperparameters*.<sup>25</sup> The values of  $\alpha, \gamma$  depend on the parametrization of choice. For Depth- $\mu$ P, we have  $\alpha = \gamma = 1/2$ , and for standard parametrization, we have  $\alpha = 0, \gamma = 1$ .<sup>26</sup> In our experiments, we assume base depth 8, meaning that we replace  $L$  by  $L/8$  in the parametrization above.

**Learning rate transfer ( $\eta$ ).** In Figure 10, we show the training loss versus learning rate for depths  $2^k$ , for  $k \in \{3, 4, \dots, 10\}$ . For Depth- $\mu$ P, a convergence pattern can be observed for the optimal learning rate as depth grows. Optimal learning rates for small depths (e.g.  $L = 2^3$ ) exhibit a mild shift which should be expected, as our theory shows convergence in the large depth limit. However, starting from depth  $L = 2^6$ , the optimal learning rate is concentrated around  $10^{-3}$ . For parametrization that only scales the multiplier but not LR ( $\alpha = 1/2, \gamma = 0$ ), we observe the optimal learning rate shifts significantly. For standard parametrization without any depth scaling ( $\alpha = \gamma = 0$ ), the optimal learning rate exhibits a more significant shift as depth grows. Moreover, even if one picks the optimal learning rate for each depth, the performance still degrades when the depth is very large, suggesting that standard parametrization is not suitable for depth scaling. Additional figures with multiple time slices are provided in Appendix G.

**Is feature learning sufficient for HP transfer?** In Section 5, we explained when and why hyperparameter transfer occurs. Precisely, to obtain HP transfer, one needs to classify all feature learning limits and choose the optimal one. We introduced the notion of feature diversity and showed that Depth- $\mu$ P is optimal in the sense that it maximizes feature diversity. To show that optimality is needed for HP transfer, we train a resnet with  $(\alpha, \gamma) = (1, 0)$  which is also a feature learning limit. Figure 11 shows that in this case the learning rate exhibits a significant shift with depth. Interestingly, the constant  $\eta$  in this case seems to increase with depth, suggesting that the network is trying to break from the *ODE* limit, which is sub-optimal. Note that in Figure 10, with Depth- $\mu$ P we obtain better training loss compared to the ODE parametrization in Figure 11.

0. ep=37000:38000 , Log2(a)=-0.5

<span id="page-25-2"></span>LogLoss LogLoss

$$Log_2(\eta / 1e-3)$$

Figure 11: Same setup as fig. 10 for the parametrization (α, γ) = (1, 0) (the ODE limit).

**Do we still have transfer with LayerNorm (LN)?** Our theory considers only Mean Subtraction (MS), and Figure 10 shows the results with MS. To see wether LN affects HP transfer, we train resnets with the same setup as Figure 10 with absolute value non-linearity and LN applied to  $x^{l-1}$  before matrix multiplication with  $W^l$  (preLN). We keep MS after non-linearity although it can be removed since LN is applied in the next layer. Our results, reported in Figure 12 suggest that Depth- $\mu$ P guarantees learning rate transfer with LN as well.

<span id="page-25-1"></span><span id="page-25-0"></span>

<sup>25</sup>Note that  $\eta$  here is the constant, and the effective learning rate is given by  $\eta n^{-1} L^{-\gamma}$ .

26In standard parametrization, there is generally no rule to scale the learning rate with depth, and the optimal learning rate is typically found by grid search. Here, we assume that in standard parametrization, the learning rate is scaled by L −1 to preserve faithfulness.

<!-- page 27 -->

<span id="page-26-0"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_26_Figure_617.jpeg)

Figure 12: Same setup as Figure 10 with Abs non-linearity instead of ReLU and LayerNorm applied to  $x^{l-1}$  before matrix multiplication with  $W^l$ . We show the logloss versus the learning rate of the hidden layers (input/output layers fixed) for two parametrizations: Depth- $\mu$ P (**Left**) and scaling only the blocks without LR scaling (( $\alpha, \gamma$ ) = (1/2, 0)) (**Right**). The results show that Depth- $\mu$ P preserves the optimal learning rate while consistently improving the training loss as depth increases. If we only scale the blocks without scaling the LR ( $\alpha = 1/2, \gamma = 0$ ) when training with Adam, the optimal learning rate shifts significantly with depth.

**Block multiplier transfer (a).** In Figure 13, we investigate the stability of the hyperparameter  $a$  in Depth- $\mu$ P as depth increases. The results suggest that the optimal value of this constant converges as depth grows, which suggest transferability. Additional experiments with multiple time slices are provided in Appendix G.

<span id="page-26-1"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_26_Figure_620.jpeg)

Figure 13: Train logloss versus block multiplier  $a$  for varying depths. Same training setup as in fig. 10. The results suggest that Depth- $\mu$ P stabilizes the hyperparameter  $a$  as depth increases.

<span id="page-26-2"></span>

### 10.3 What Happens in a Transformer?

![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_26_Figure_623.jpeg)

Figure 14: Modern transformers are insensitive to block multiplier  $a$ .

<!-- page 28 -->

<span id="page-27-2"></span>

*[Diagram: two line plots of minimum LogLoss (vertical axis) against $\log_2(L)$ (horizontal axis, 3.0 to 7.0). Left (batch 32768:65536): the loss is non-monotone, about 2.2875 at $\log_2 L = 3$, rising to 2.2925 at 4, falling to 2.2875 at 5, then rising to about 2.3075 at 7. Right (batch 950272:983040): the loss decreases steadily from about 2.12 at 3 to about 1.99 at 7.]*

<span id="page-27-1"></span>

Figure 15: In (Megatron) Transformer trained on Common Crawl, deeper does worse initially (Left) but eventually does better (Right).

*[Diagram: two line plots of LogLoss (vertical axis) against $\log_2(\eta / 10^{-4})$ (left, batch 327680:360448, range about 3 to 10) and $\log_2(\eta \sqrt{L} / 10^{-4})$ (right, batch 950272:983040, range about 4 to 13), with one curve per depth $L = 2^k$, $k = 3.0, 4.0, 5.0, 6.0, 7.0$. Each curve is U-shaped and rises sharply at large learning rate; in the left plot the minima shift to smaller learning rates for deeper networks, and in the right plot the minima roughly align.]*

**Figure 16:** In the middle of (Megatron) transformer training, optimal learning rate is approximately invariant (Left), while at the end of training, it approximately scales like  $1/\sqrt{L}$ . However, the  $1/\sqrt{L}$  scaling transfers the maximum viable learning rate better in either case.

Because transformers have block depth 2, as discussed in section 9, we have plenty of reasons to suspect that no parametrization of (learning rate, block multiplier) will be able to robustly transfer hyperparameters across depth for transformers.

Here we do a large scale experiment using Megatron trained on Common Crawl and catalogue our observations.<sup>27</sup> In summary, in our particular setup (which should be close to most large language model pretraining), we see that the  $1/\sqrt{L}$  scaling seems to transfer hyperparameters at the end of training (Figure 16(Right)). However, we also see that 1) deeper does worse in initial training (Figure 15(Left)), and 2) optimal hyperparameters scale like  $\Theta(1)$  in the middle of training (Figure 16(Left)). Combined with the theoretical insights of Section 9, this leads us to conclude that while the  $1/\sqrt{L}$  scaling can potentially be practically useful in transformer training, it is likely to be brittle to architectural and algorithmic changes, or even simple things like training time.

In fact, we observe that transformers are insensitive to the block multiplier a (Figure 14), so that the only relevant hyperparameter is really just learning rate. Thus, empirically measuring the scaling trend of the optimal learning rate, as done in modern large scale pretraining, can be a practically more robust way to transfer hyperparameters.

Here L is the number of transformer layers, each of which consists of an attention layer and an MLP layer (each of which has depth 2).

## 10.4 Feature Diversity

In this section, we empirically verify our claims about feature diversity exponent (Claims 7.4 and 7.5). We use the same setup as in the last section, i.e., we train deep residual networks of width  $n = 256$  on CIFAR-10 dataset with Adam and batch size 64. In Figure 17, we compare two parametrizations, Depth- $\mu P$  ( $\alpha = \gamma = 1/2$ ) and the ODE parametrization ( $\alpha, \gamma = (1, 0)$ ).

<span id="page-27-0"></span>

27We train the models for 3900 steps, using cosine decay schedule with 500 warmup steps. We use a sequence length of 4096, batch size 256, resulting in approximately 4B tokens per training run.

<!-- page 29 -->

<span id="page-28-0"></span>![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_28_Figure_613.jpeg)

Figure 17: Difference between feature at layer  $\lfloor \lambda L \rfloor$  and feature at layer  $\lfloor (\lambda + \epsilon)L \rfloor$  as a curve of  $\epsilon$  for width  $n = 256$  and varying depths. For a clean presentation, each curve is scaled by a constant so it always passes  $(1/256, 1)$ . The feature diversity exponent  $\kappa$  depends on the growth of the curve when  $L \rightarrow \infty$ . For Depth- $\mu$ P (left), the curve is always close to  $\epsilon^{1/2}$ , meaning  $\kappa = 1/2$ . For ODE parametrization (right), the curve shifts from  $\epsilon^{1/2}$  to  $\epsilon$  when  $L$  grows, indicating its  $\kappa$  goes to 0 in the infinite depth limit.

We measure  $\left\| \boldsymbol{x}_t^{\lfloor(\lambda + \epsilon)L\rfloor} - \boldsymbol{x}_t^{\lfloor\lambda L\rfloor} \right\| \stackrel{\text{def}}{=} d(\epsilon)$  at  $t = 1000$  for the two parametrizations and varying depth. For each parametrization and depth  $L$ , we rescale function  $d$  by multiplying a constant  $c$  such that  $c \cdot d(1/256) = 1$ , and then plot the rescaled function  $c \cdot d$  for a clean presentation. One can observe clearly that Depth- $\mu$ P has feature diversity exponent (almost)  $1/2$  for any  $L$ , while the curves for ODE parametrization move from  $\epsilon^{1/2}$  to  $\epsilon$  when  $L$  grows. This exactly fits our theory that Depth- $\mu$ P maximizes the feature diversity, while other parametrizations (even with feature learning) have smaller feature diversity exponents that should go to 0 in the infinite depth limit.

**Growth along with  $L$  and  $t$ .** In Figure 18, we measure  $d(\epsilon)$  at  $t = 100, 500, 1000$ , and rescale it by *dividing additional*  $\epsilon^{0.5}$  and a constant  $c$  such that  $\frac{d(1/256)}{c \cdot \epsilon^{0.5}} = 1$ , and then plot the rescaled function  $d/(c \cdot \epsilon^{0.5})$  for a clean comparison between  $d$  and  $\epsilon^{0.5}$ . We observe that for both Depth- $\mu$ P and ODE parametrization, the slopes of the curves grow along with  $L$  and  $t$ . The growth along  $t$  can be explained by the cumulative correlation between layers. The growth along  $L$  for ODE parametrization is because the independent components between nearby layers decrease when  $L$  grows. We do not have a clear understanding for the growth along  $L$  for Depth- $\mu$ P and we leave it as a future work.

**Absolute value activation increases feature diversity.** In Figure 19, we plot the same curves as in Figure 18 but comparing ReLU activation and absolute value activation under Depth- $\mu$ P. We observe that the slope of the curves for absolute value activation is smaller than ReLU activation. It matches our theory that absolute value activation increases feature diversity.

## Acknowledgement

We thank Huishuai Zhang, Jeremy Bernstein, Edward Hu, Michael Santacroce, Lucas Liu for their helpful comments and discussion. D. Yu was supported by NSF and ONR. Part of this work was done during D. Yu’s internship at Microsoft.

## Author Contributions

GY developed the core theory and ran experiments in early part of the exploratory stage and most experiments in the final draft. DY worked on and proved key claims for linear resnets (including the limiting equations, convergence, and classification of parametrization), drafted the very first version of the paper, and ran experiments verifying the theoretical claims (including the convergence of

<!-- page 30 -->

<span id="page-29-0"></span>*[Diagram: three line plots of scaled norm divided by $\epsilon^{0.5}$ (vertical axis) against $\epsilon$ (horizontal axis, 0.00 to 0.06), for steps $t = 100$, $t = 500$ and $t = 1000$. Curves are colored by $\log(L)$ from 8 to 13; solid lines are $\alpha = 0.5$ and dashed lines are $\alpha = 1.0$. The $\alpha = 0.5$ curves are almost horizontal near 1.0, while the $\alpha = 1.0$ curves rise steeply (up to about 3.0), more so for larger $L$.]*

Figure 18: Same setup as Figure 17 but at step  $t = 100, 500, 1000$ , and each curve is scaled by dividing a constant and *additional*  $\epsilon^{1/2}$  so it always passes  $(1/256, 1)$ . The curve indicating feature diversity exponent  $\kappa$  exactly  $1/2$  should be a horizontal line at 1. For Depth- $\mu P$  ( $\alpha = 0.5$ ), the curves are almost horizontal. For ODE parametrization ( $\alpha = 1$ ), slopes of the curves are larger with larger  $L$  and larger  $t$ .

<span id="page-29-1"></span>*[Diagram: three line plots of scaled norm divided by $\epsilon^{0.5}$ (vertical axis, between about 1.0 and 1.25) against $\epsilon$ (horizontal axis, 0.00 to 0.06), for steps $t = 100$, $t = 500$ and $t = 1000$. Curves are colored by $\log(L)$ from 8 to 13; solid lines are $\phi = \mathrm{Abs}$ and dashed lines are $\phi = \mathrm{ReLU}$. All curves rise slowly and roughly linearly from 1.0, with the ReLU curves rising faster than the Abs curves.]*

Figure 19: Same setup as Figure 18, but comparing Depth- $\mu$ P with ReLU activation and absolute value activation. Each curve is scaled by dividing a constant and  $\epsilon^{1/2}$  so it always passes (1/256, 1). The curve indicating feature diversity exponent  $\kappa$  exactly 1/2 should be a horizontal line at 1. For both activations, slopes of curves are small, but growing along with  $L$  and  $t$ . The slopes with absolute value activation ( $\phi = \text{Abs}$ ) are slower than the slopes with ReLU activation ( $\phi = \text{ReLU}$ ), indicating feature diversity is higher with absolute value activation.

linear case and feature diversity separation). CZ ran experiments in later part of the exploratory stage. They revealed the viability of Depth-µP in the block depth 1 case, in contrast to the general block depth case. CZ also ran the Megatron experiments in the final version of the paper. SH contributed to brainstorming since the beginning of the project, wrote the warm-up section on linear networks, formalized the notion of feature diversity exponent, and helped transforming experimental results into plots and visualizations.

<!-- page 31 -->

<span id="page-30-20"></span><span id="page-30-19"></span><span id="page-30-18"></span><span id="page-30-17"></span><span id="page-30-16"></span><span id="page-30-15"></span><span id="page-30-14"></span><span id="page-30-13"></span><span id="page-30-12"></span><span id="page-30-11"></span><span id="page-30-10"></span><span id="page-30-9"></span><span id="page-30-8"></span><span id="page-30-7"></span><span id="page-30-6"></span><span id="page-30-5"></span><span id="page-30-4"></span><span id="page-30-3"></span><span id="page-30-2"></span><span id="page-30-1"></span><span id="page-30-0"></span>

## References

[1] Z. Allen-Zhu, Y. Li, and Z. Song. A convergence theory for deep learning via overparameterization, 2019. [2] L. Chizat and F. Bach. On the global convergence of gradient descent for over-parameterized models using optimal transport, 2018. [3] L. Chizat, E. Oyallon, and F. Bach. On lazy training in differentiable programming, 2020. [4] B. Hanin and D. Rolnick. How to start training: The effect of initialization and architecture, 2018. [5] S. Hayou. On the infinite-depth limit of finite-width neural networks. Transactions on Machine Learning Research, 2023. [6] S. Hayou and G. Yang. Width and depth limits commute in residual networks. In A. Krause,  
E. Brunskill, K. Cho, B. Engelhardt, S. Sabato, and J. Scarlett, editors, Proceedings of the 40th International Conference on Machine Learning, volume 202 of Proceedings of Machine Learning Research, pages 12700–12723. PMLR, 23–29 Jul 2023. URL https: //proceedings.mlr.press/v202/hayou23a.html. [7] S. Hayou, E. Clerico, B. He, G. Deligiannidis, A. Doucet, and J. Rousseau. Stable resnet. In A. Banerjee and K. Fukumizu, editors, Proceedings of The 24th International Conference on Artificial Intelligence and Statistics, volume 130 of Proceedings of Machine Learning Research, pages 1324–1332. PMLR, 13–15 Apr 2021. URL https://proceedings.mlr. press/v130/hayou21a.html. [8] K. He, X. Zhang, S. Ren, and J. Sun. Deep residual learning for image recognition. In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 770– 778, 2016. [9] K. He, X. Zhang, S. Ren, and J. Sun. Identity mappings in deep residual networks. In Computer Vision–ECCV 2016: 14th European Conference, Amsterdam, The Netherlands, October 11–14, 2016, Proceedings, Part IV 14, pages 630–645. Springer, 2016. [10] A. Jacot, F. Gabriel, and C. Hongler. Neural tangent kernel: Convergence and generalization in neural networks, 2020. [11] S. Jelassi, B. Hanin, Z. Ji, S. J. Reddi, S. Bhojanapalli, and S. Kumar. Depth dependence of µp learning rates in relu mlps, 2023 [12] L. Liu, X. Liu, J. Gao, W. Chen, and J. Han. Understanding the difficulty of training transformers. arXiv preprint arXiv:2004.08249, 2020. [13] L. Noci, S. Anagnostidis, L. Biggio, A. Orvieto, S. P. Singh, and A. Lucchi. Signal propagation in transformers: Theoretical perspectives and the role of rank collapse, 2022. [14] L. Noci, C. Li, M. B. Li, B. He, T. Hofmann, C. Maddison, and D. M. Roy. The shaped transformer: Attention models in the infinite depth-and-width limit, 2023. [15] OpenAI. Gpt-4 technical report, 2023. [16] M. Shoeybi, M. Patwary, R. Puri, P. LeGresley, J. Casper, and B. Catanzaro. Megatron-lm: Training multi-billion parameter language models using model parallelism. arXiv preprint arXiv:1909.08053, 2019. [17] D. Silver, A. Huang, C. J. Maddison, A. Guez, L. Sifre, G. van den Driessche, J. Schrittwieser,  
I. Antonoglou, V. Panneershelvam, M. Lanctot, S. Dieleman, D. Grewe, J. Nham,  
N. Kalchbrenner, I. Sutskever, T. P. Lillicrap, M. Leach, K. Kavukcuoglu, T. Graepel, and  
D. Hassabis. Mastering the game of go with deep neural networks and tree search. Nature, 529: 484–489, 2016. [18] R. K. Srivastava, K. Greff, and J. Schmidhuber. Highway networks, 2015. [19] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and  
I. Polosukhin. Attention is all you need, 2017. [20] G. Yang. Scaling limits of wide neural networks with weight sharing: Gaussian process behavior, gradient independence, and neural tangent kernel derivation, 2020. [21] G. Yang. Tensor programs ii: Neural tangent kernel for any architecture, 2020.

<!-- page 32 -->

[22] G. Yang. Tensor programs i: Wide feedforward or recurrent neural networks of any architecture are gaussian processes, 2021. [23] G. Yang and E. J. Hu. Tensor programs iv: Feature learning in infinite-width neural networks. In International Conference on Machine Learning, pages 11727–11737. PMLR, 2021. [24] G. Yang and E. Littwin. Tensor programs ivb: Adaptive optimization in the infinite-width limit, 2023. [25] G. Yang, E. J. Hu, I. Babuschkin, S. Sidor, X. Liu, D. Farhi, N. Ryder, J. Pachocki, W. Chen, and J. Gao. Tensor programs v: Tuning large neural networks via zero-shot hyperparameter transfer. arXiv preprint arXiv:2203.03466, 2022. [26] H. Zhang, Y. N. Dauphin, and T. Ma. Fixup initialization: Residual learning without normalization, 2019. [27] H. Zhang, D. Yu, M. Yi, W. Chen, and T.-Y. Liu. Stabilize deep resnet with a sharp scaling factor τ , 2023. [28] D. Zou, Y. Cao, D. Zhou, and Q. Gu. Stochastic gradient descent optimizes over-parameterized deep relu networks, 2018.

<!-- page 33 -->

<span id="page-32-2"></span>

## A Notations

This section provides an introduction to the new TP notations from [24]. We only require the definition of the inner and outer products in this paper.

**Averaging over  $n$**  When  $x \in \mathbb{R}^n$ , we always use greek subscript  $\alpha, \beta, \dots \in [n]$  to index its entries. Then  $\langle x_\alpha \rangle_\alpha$  denotes its average entry. This notation will only be used to average over  $n$ -dimensions, but not over constant dimensions.

### A.1 The Tensor Program Ansatz: Representing Vectors via Random Variables

From the Tensor Programs framework [25], we know that as width becomes large, the entries of the (pre-)activation vectors and their gradients will become roughly iid, both at initialization and training. Hence any such vector’s behavior can be tracked via a random variable that reflects the distribution of its entries. While we call this the “Tensor Program Ansatz”, it is a completely rigorous calculus.

#### A.1.1 Ket Notation

Concretely, if  $x \in \mathbb{R}^n$  is one such vector, then we write  $\llbracket x\rangle \in \mathbb{R}$  (called a *ket*) for such a random variable, such that  $x$ ’s entries look like iid samples from  $\llbracket x\rangle$ . For any two such vectors  $x, y \in \mathbb{R}^n$ ,  $(x_\alpha, y_\alpha) \in \mathbb{R}^2$  for each  $\alpha$  will look like iid samples from the random vector  $(\llbracket x\rangle, \llbracket y\rangle)$ , such that, for example,  $\lim_{n \rightarrow \infty} \frac{x^\top y}{n} = \mathbb{E} \llbracket x\rangle \cdot \llbracket y\rangle$ , which we write succinctly as just  $\langle x\rrbracket y\rangle$ . Here  $\langle x\rrbracket $  is called a *bra*, interpreted as a sort of “transpose” to  $\llbracket x\rangle$ . In our convention,  $\llbracket x\rangle$  is always a random variable independent of  $n$  and  $x$  always has  $\Theta(1)$  typical entry size.<sup>28</sup>

This notation can be generalized to the case where  $\boldsymbol{x} \in \mathbb{R}^{n \times k}$ ,  $\boldsymbol{y} \in \mathbb{R}^{n \times j}$ . In this case, we can think of  $\langle \boldsymbol{x}\rrbracket \boldsymbol{y}\rangle$  as the  $k \times j$  matrix given by  $(\langle x_a \rrbracket y_b \rangle)_{\substack{1 \leq a \leq k \\ 1 \leq b \leq j}}$ .

Because we will often need to multiply a ket with a diagonal matrix, we introduce a shorthand:

<span id="page-32-1"></span>
$$\llbracket \boldsymbol{x}\rangle_{\boldsymbol{\chi}} = \llbracket \boldsymbol{x}\rangle \text{Diag}(\boldsymbol{\chi}), \quad (7)$$

if  $\boldsymbol{x}$  is  $n \times k$  and  $\boldsymbol{\chi}$  is a  $k$ -dimensional vector.

#### A.1.2 Outer Product

Likewise, if both  $\boldsymbol{x}$  and  $\boldsymbol{y}$  have shape  $n \times k$ , the expression

$$\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket  \text{ represents the limit of } \boldsymbol{x} \boldsymbol{y}^\top \in \mathbb{R}^{n \times n}.$$

More formally,  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket $  is defined as an operator that takes a ket  $\llbracket \boldsymbol{z}\rangle \in \mathbb{R}^j$  and return the ket

$$(\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket ) \llbracket \boldsymbol{z}\rangle = \llbracket \boldsymbol{x}\rangle (\langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle) \in \mathbb{R}^j$$

i.e., it returns the random vector  $\llbracket \boldsymbol{x}\rangle \in \mathbb{R}^k$  multiplied by the deterministic matrix  $\langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle \in \mathbb{R}^{k \times j}$  on the right. This corresponds to the limit of  $\boldsymbol{x} \boldsymbol{y}^\top \boldsymbol{z}/n$ . Likewise,  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket $  acts on a bra  $\langle \boldsymbol{w}\rrbracket  \in \mathbb{R}^j$  by

$$\langle \boldsymbol{w}\rrbracket  (\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket ) = (\langle \boldsymbol{w}\rrbracket  \boldsymbol{x}\rangle) \langle \boldsymbol{y}\rrbracket  \in \mathbb{R}^j.$$

which corresponds to the limit of  $\frac{1}{n} \boldsymbol{w}^\top \boldsymbol{x} \boldsymbol{y}^\top$ . This definition of  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket $  makes the expressions

$$\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle, \quad \langle \boldsymbol{w}\rrbracket  \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket , \quad \langle \boldsymbol{w}\rrbracket  \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle$$

unambiguous (since any way of ordering the operations give the same answer).

**Remark A.1 (Potential Confusion).** One should *not* interpret  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket $  as the scalar random variable  $\llbracket \boldsymbol{x}\rangle \cdot \llbracket \boldsymbol{y}\rangle = \sum_{i=1}^k \llbracket x^i\rangle \llbracket y^i\rangle$ , which would act on a ket  $\llbracket \boldsymbol{z}\rangle$  to produce  $(\langle \boldsymbol{x}\rrbracket  \cdot \langle \boldsymbol{y}\rrbracket ) \llbracket \boldsymbol{z}\rangle = \mathbb{E} (\llbracket \boldsymbol{x}\rangle \cdot \llbracket \boldsymbol{y}\rangle) \llbracket \boldsymbol{z}\rangle$ , which is deterministic. On the other hand,  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle$  is always a linear combination of  $\llbracket \boldsymbol{x}\rangle$ , a nondeterministic random variable in general. In particular, any correlation between  $\llbracket \boldsymbol{x}\rangle$  and  $\llbracket \boldsymbol{y}\rangle$  does not directly play a role in their outer product  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket $ : we always have  $\llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket  \boldsymbol{z}\rangle = \llbracket \boldsymbol{x}\rangle \langle \boldsymbol{y}\rrbracket ^\square \llbracket \boldsymbol{z}\rangle^\square$ , where  $(\llbracket \boldsymbol{y}\rangle^\square, \llbracket \boldsymbol{z}\rangle^\square)$  is an iid copy of  $(\llbracket \boldsymbol{y}\rangle, \llbracket \boldsymbol{z}\rangle)$  independent from  $\llbracket \boldsymbol{x}\rangle$ .

<span id="page-32-0"></span>

<sup>28</sup>i.e.,  $\|x\|^2/n = \Theta(1)$  as  $n \rightarrow \infty$ 

<!-- page 34 -->

**Outer Product with Diagonal Inserted** Finally, if  $\chi \in \mathbb{R}^k$  is deterministic, then (consistent with eq. (7)) we define  $\llbracket x\rangle_{\chi}\langle y\rrbracket $  as the operator that acts on kets  $\llbracket z\rangle \in \mathbb{R}^j$  by

$$(\llbracket x\rangle_{\chi}\langle y\rrbracket )\llbracket z\rangle = \llbracket x\rangle_{\chi}\langle y\rrbracket z\rangle = \llbracket x\rangle \text{Diag}(\chi)(\langle y\rrbracket z\rangle) \in \mathbb{R}^j.$$

Morally,  $\llbracket x\rangle_{\chi}\langle y\rrbracket $  is just a shorter way of writing  $\llbracket x\rangle \text{Diag}(\chi)\langle y\rrbracket $  and represents the limit of  $x\text{Diag}(\chi)y^{\top}$ . In particular,  $\llbracket x\rangle_1\langle y\rrbracket  = \llbracket x\rangle\langle y\rrbracket $ .

### A.1.3 Nonlinear Outer Product

If  $xy^{\top} \in \mathbb{R}^{n \times n}$  is the (linear) outer product of two vectors  $x \in \mathbb{R}^n$  and  $y \in \mathbb{R}^n$ , then  $\phi(xy^{\top})$ , the entrywise application of nonlinear  $\phi : \mathbb{R} \rightarrow \mathbb{R}$  to  $xy^{\top}$ , is a kind of *nonlinear outer product*. Passing to the ket notation, in general we define  $\phi(\llbracket x\rangle\langle y\rrbracket )$  as the operator that acts on kets as

$$\phi(\llbracket x\rangle\langle y\rrbracket )\llbracket z\rangle \stackrel{\text{def}}{=} \mathbb{E}_{\square} \phi\left(\sum_{i=1}^k \llbracket x^i\rangle\llbracket y^i\rangle^{\square}\right) \llbracket z\rangle^{\square}$$

where  $(\llbracket y^1\rangle^{\square}, \dots, \llbracket y^k\rangle^{\square}, \llbracket z\rangle^{\square})$  is an iid copy of  $(\llbracket y^1\rangle, \dots, \llbracket y^k\rangle, \llbracket z\rangle)$  independent from  $\llbracket x\rangle$  and the expectation is taken only over the former. This is just like, in the finite  $n$  case,

$$\phi(xy^{\top}) z/n = \phi\left(\sum_{i=1}^k x^i y^{i\top}\right) z/n.$$

Moreover, if  $\llbracket w\rangle \in \mathbb{R}^j, \llbracket z\rangle \in \mathbb{R}^k$ , then

$$\begin{aligned} \langle w\rrbracket \phi(\llbracket x\rangle\langle y\rrbracket )\llbracket z\rangle &= \langle w\rrbracket \phi(\llbracket x\rangle\langle y\rrbracket ^{\square})\llbracket z\rangle^{\square} \in \mathbb{R}^{j \times k} \\ &= \mathbb{E} \phi\left(\sum_{i=1}^k \llbracket x^i\rangle\llbracket y^i\rangle^{\square}\right) (\llbracket w\rangle \otimes \llbracket z\rangle^{\square}) \end{aligned}$$

where  $\otimes$  denotes outer product of vectors and expectation is taken over everything.

More generally, if  $\phi : \mathbb{R}^t \rightarrow \mathbb{R}$ , then  $\phi(\llbracket x_1\rangle\langle y_1\rrbracket , \dots, \llbracket x_t\rangle\langle y_t\rrbracket )$  is an operator taking kets to kets, defined by

$$\phi(\llbracket x_1\rangle\langle y_1\rrbracket , \dots, \llbracket x_t\rangle\langle y_t\rrbracket )\llbracket z\rangle \stackrel{\text{def}}{=} \mathbb{E}_{\square} \phi\left(\sum_{i=1}^k \llbracket x_1^i\rangle\llbracket y_1^i\rangle^{\square}, \dots, \sum_{i=1}^k \llbracket x_t^i\rangle\llbracket y_t^i\rangle^{\square}\right) \llbracket z\rangle^{\square}$$

**Remark A.2 (Potential Confusion).** Note  $\phi(\llbracket x\rangle\langle y\rrbracket )$  is not the image of the operator  $\llbracket x\rangle\langle y\rrbracket $  under  $\phi$  in the continuous function calculus of operators, but rather a “coordinatewise application” of  $\phi$ . For example, if  $\phi(t) = t^2$ , then  $\phi(\llbracket x\rangle\langle y\rrbracket )$  is not  $\llbracket x\rangle\langle y\rrbracket x\rangle\langle y\rrbracket $ , the latter being what typically “squaring an operator” means, but rather  $\llbracket x\rangle^2\langle y\rrbracket ^2 = \llbracket x \odot x\rangle\langle y \odot y\rrbracket $ .

### A.1.4 Comparison with Previous $Z^{\bullet}$ Notation

For readers familiar with the *Tensor Programs* papers, this new “bra-ket” notation (aka Dirac notation) relates to the old  $Z^{\bullet}$  notation by

$$\llbracket x\rangle = Z^x, \quad \langle x\rrbracket y\rangle = \mathbb{E} Z^x Z^y.$$

The new notation’s succinctness of expectation inner product should already be apparent. Furthermore, the old notation is not very compatible with multi-vectors whereas  $\llbracket x\rangle$  makes it clear that  $\rangle$  represents the constant dimension side. Consequently, (nonlinear) outer product is awkward to express in it, especially when its contraction with random variables requires an explicit expectation symbol  $\mathbb{E}$ .

<span id="page-33-0"></span>

## B Infinite-Width Limit with the Bra-ket notation

As before, when the width  $n$  of the program goes to infinity, one can infer how the program behaves via a calculus of random variables. We define them below via the new ket notation instead of the earlier  $Z$  notation.

<!-- page 35 -->

**Ket Construction.** We recursively define the random variable  $\llbracket x\rangle$  (called a *ket*) for each vector  $x$  and deterministic number  $\mathring{\theta}$  for each scalar  $\theta$  in the program. For a vector  $Wx$  in the program, we also define random variables  $\llbracket Wx \widehat{\rangle}$  and  $\llbracket Wx \dot{\rangle}$  (called *hat-ket* and *dot-ket* respectively) such that  $\llbracket Wx \rangle = \llbracket Wx \widehat{\rangle} + \llbracket Wx \dot{\rangle}$ . These are the same as  $\widehat{Z}$  and  $\dot{Z}$  in the old TP notation [25] and they satisfy

Hat All hat-kets are jointly Gaussian with zero-mean and covariance29

<span id="page-34-3"></span><span id="page-34-1"></span>
$$\mathrm{Cov}(\llbracket Wx \widehat{\rangle}, \llbracket Uy \widehat{\rangle}) = \mathbb{I}(W = U) \langle x \rrbracket  y \rangle \quad (8)$$

**Dot** Every dot-ket is a linear combination of previous kets, expressed by the following equation

$$\llbracket Wx \dot{\rangle} \stackrel{\text{def}}{=} \sum_{y \in \boldsymbol{x}} \llbracket y \rangle \, \mathbb{E} \frac{\partial \llbracket x \rangle}{\partial \llbracket W^\top y \widehat{\rangle}} \quad (9)$$
eq. (9) is the same equation as in[25, Zdot] but formulated much more succinctly in the bra-ket notation:

$$[25, \text{Zdot}], \quad \dot{Z}^{Wx} = \sum_{y \in \boldsymbol{x}} Z^y \, \mathbb{E} \frac{\partial Z^x}{\partial \widehat{Z}^{W^\top y}}.$$

There is an alternative notion for  $\llbracket Wx \dot{\rangle}$  in Yang and Littwin [24] that write

$$\llbracket Wx \dot{\rangle} = \llbracket \boldsymbol{x} \rangle \check{\langle} W^\top \boldsymbol{x} \rrbracket  x \rangle.$$

This is more convenient to write as we introduce the operator view.

We can see the ket  $\llbracket Wx \rangle$  as the result of the action of an operator on the ket  $\llbracket x \rangle$ .

**Definition B.1.** Let  $W$  be an initial matrix in a Tensor Program. We define  $\llbracket W \rrbracket, \widehat{\llbracket W \rrbracket}, \dot{\llbracket W \rrbracket}$  to be the linear operators on kets <sup>30</sup> that act by

$$\begin{aligned} \widehat{\llbracket W \rrbracket} \llbracket x \rangle &\stackrel{\text{def}}{=} \llbracket Wx \widehat{\rangle} \\ \dot{\llbracket W \rrbracket} \llbracket x \rangle &\stackrel{\text{def}}{=} \llbracket Wx \dot{\rangle} \\ \llbracket W \rrbracket \llbracket x \rangle &\stackrel{\text{def}}{=} \widehat{\llbracket W \rrbracket} \llbracket x \rangle + \dot{\llbracket W \rrbracket} \llbracket x \rangle. \end{aligned}$$

Any linear operator that is equal to $\llbracket W \rrbracket$ for some initial matrix $W$ is called an initial operator.

We also define the adjoint relations between the operators:

$$\begin{aligned} \widehat{\llbracket W \rrbracket}^{\dagger} &= \dot{\llbracket W^\top \rrbracket}, \\ \dot{\llbracket W \rrbracket}^{\dagger} &= \widehat{\llbracket W^\top \rrbracket}, \\ \llbracket W \rrbracket^{\dagger} &= \llbracket W^\top \rrbracket. \end{aligned}$$

Parameter Update In the SGD case, the parameter update of Wl is simple. With the operator notation and outer product notation, we can write

$$\llbracket W_{t+1}^l \rrbracket = \llbracket W_t^l \rrbracket - \eta \llbracket \widetilde{\delta} h_t^l \rangle_{\chi_t} \langle x_t^{l-1} \rrbracket.$$

In this work,  $\Delta$  denotes change for one step, i.e.,

$$\llbracket \Delta W_{t+1}^l \rrbracket = -\eta \llbracket \widetilde{\delta} h_t^l \rangle_{\chi_t} \langle x_t^{l-1} \rrbracket;$$

<span id="page-34-0"></span>

<sup>29</sup>In eq. (8),  $\mathbb{I}(W = U)$  is the deterministic number that is 1 iff  $W$  and  $U$  are the same matrix (as symbols in the program) and 0 otherwise. This should *not* be interpreted as a random variable that is 1 precisely when  $W$  and  $U$  take the same values.

<span id="page-34-2"></span>

<sup>30</sup> To be rigorous, we need to specify the “Hilbert space” of kets. This is somewhat pedantic and not crucial to the key points of this paper, but the Hilbert space can be constructed as follows: Let  $\sigma(\pi)$  be the  $\sigma$ -algebra generated by the kets of the program  $\pi$ . Let  $\Sigma(\pi) \stackrel{\text{def}}{=} \bigcup_{\pi' \supseteq \pi} \sigma(\pi)$  be the union (more precisely, the direct limit) of  $\sigma(\pi')$  over all programs  $\pi'$  extending  $\pi$ . Then the Hilbert space in question is the  $L^2$  space of random variables over the  $\Sigma$  of our program.

<!-- page 36 -->

 $\bar{\Delta}$  denotes total change, i.e.,

$$\llbracket \bar{\Delta}W_t^l \rrbracket = - \sum_{\tau=0}^{t-1} \eta \llbracket \widetilde{\delta}h_\tau^l\rangle_{\chi_\tau} \langle x_\tau^{l-1} \rrbracket,$$

which we write succinctly  $\llbracket \bar{\Delta}W_t^l \rrbracket = -\eta \llbracket \widetilde{\delta}\boldsymbol{h}_{<t}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}_{<t}^{l-1} \rrbracket$ . (Compared to Yang and Littwin [24],  $\Delta$  and  $\bar{\Delta}$  are changed from  $\delta$  and  $\Delta$  because we want to use  $\delta$  for gradients instead of  $d$ , which is now used for depth differentiation).

Note in the general case,

$$\llbracket \Delta W_{t+1}^l \rrbracket = - \eta \overline{\llbracket \widetilde{\delta}\boldsymbol{h}_{\leq t}^l\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{x}_{\leq t}^{l-1} \rrbracket}$$

where

$$\overline{\llbracket \widetilde{\delta}\boldsymbol{h}_{\leq t}^l\rangle_{\boldsymbol{\chi}_{\leq t}} \langle \boldsymbol{x}_{\leq t}^{l-1} \rrbracket} \stackrel{\text{def}}{=} Q_t^l (\llbracket \widetilde{\delta}h_0^l\rangle_{\chi_0} \langle x_0^{l-1} \rrbracket, \dots, \llbracket \widetilde{\delta}h_t^l\rangle_{\chi_t} \langle x_t^{l-1} \rrbracket).$$

So

<span id="page-35-1"></span>
$$\llbracket \bar{\Delta}W_t^l \rrbracket = - \eta \sum_{\tau=0}^{t-1} \overline{\llbracket \widetilde{\delta}\boldsymbol{h}_{\leq \tau}^l\rangle_{\boldsymbol{\chi}_{\leq \tau}} \langle \boldsymbol{x}_{\leq \tau}^{l-1} \rrbracket}. \quad (10)$$

For the rest of the paper, we write  $\llbracket \bar{\Delta}W_t^l \rrbracket = -\eta \llbracket \widetilde{\delta}\boldsymbol{h}_{<t}^l\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}_{<t}^{l-1} \rrbracket$  for convenience. The generalization to eq. (10) follows Yang and Littwin [24].

<span id="page-35-0"></span>

## C Details of the linear case

### C.1 Proof sketch of Proposition 4.2

Here we provide a proof sketch of Proposition 4.2, the formal prove is implied by the existence of  $\Gamma$  and  $C$  in the infinite depth limit.

*Proof sketch.* The claims can be reasoned by induction on  $t$  and  $l$ . Let us take  $\llbracket x_t^l\rangle$  as an example, since  $\llbracket \widetilde{\delta}x_t^{l-1}\rangle$  is symmetric with  $\llbracket x_t^l\rangle$ . By expanding the definition of  $\llbracket x_t^l\rangle$ , we have

$$\llbracket x_t^l\rangle = \llbracket x_t^{l-1}\rangle + \frac{1}{\sqrt{L}} \llbracket W_0^l x_t^{l-1} \widehat{\rangle} + \frac{1}{\sqrt{L}} \sum_{s=1}^{t-1} \llbracket \widetilde{\delta}x_s^l\rangle \left( \frac{\partial \llbracket x_t^{l-1}\rangle}{\partial \llbracket W_0^{l\top} \widetilde{\delta}x_s^l \widehat{\rangle}} - \frac{1}{\sqrt{L}} \langle x_s^{l-1} \rrbracket x_t^{l-1} \rangle \right).$$

Note by induction,  $\langle x_s^{l-1} \rrbracket x_t^{l-1} \rangle = \mathcal{O}(1)$  and  $\frac{\partial x_t^{l-1}}{\partial \llbracket W_0^{l\top} \widetilde{\delta}x_s^l \widehat{\rangle}} = \mathcal{O}(1/\sqrt{L})$ , so

$$\begin{aligned} \llbracket x_t^l\rangle &= \llbracket x_t^{l-1}\rangle + \frac{1}{\sqrt{L}} \llbracket W_0^l x_t^{l-1} \widehat{\rangle} + \mathcal{O} \left( \frac{1}{L} \right) \sum_{s=1}^{t-1} \llbracket \widetilde{\delta}x_s^l\rangle \\ &= \xi_t \llbracket U\rangle + \sum_{m=1}^l \frac{1}{\sqrt{L}} \llbracket W_0^m x_t^{m-1} \widehat{\rangle} + \mathcal{O} \left( \frac{1}{L} \right) \sum_{m'=1}^l \sum_{s'=1}^{t-1} \llbracket \widetilde{\delta}x_{s'}^{m'}\rangle. \end{aligned}$$

Then by unwinding  $\llbracket \widetilde{\delta}x_{s'}^{m'}\rangle$  and noting that by induction,  $\forall s < t$ ,  $\frac{\partial \llbracket \widetilde{\delta}x_{s'}^{m'}\rangle}{\partial \llbracket W_0^m x_s^{m-1} \widehat{\rangle}} = \mathcal{O} \left( \frac{1}{\sqrt{L}} \right)$ ,  $\frac{\partial \llbracket \widetilde{\delta}x_{s'}^{m'}\rangle}{\partial \llbracket W_0^{m\top} \widetilde{\delta}x_s^m \widehat{\rangle}} = \mathcal{O} \left( \frac{1}{\sqrt{L}} \right)$ ,  $\frac{\partial \llbracket \widetilde{\delta}x_{s'}^{m'}\rangle}{\partial \llbracket U\rangle} = \mathcal{O}(1)$ ,  $\frac{\partial \llbracket \widetilde{\delta}x_{s'}^{m'}\rangle}{\partial \llbracket nV\rangle} = \mathcal{O}(1)$ , we have

$$\frac{\partial \llbracket x_t^l\rangle}{\partial \llbracket W_0^m x_s^{m-1} \widehat{\rangle}} = \mathcal{O} \left( \frac{1}{\sqrt{L}} \right) , \frac{\partial \llbracket x_t^l\rangle}{\partial \llbracket W_0^{m\top} \widetilde{\delta}x_s^m \widehat{\rangle}} = \mathcal{O} \left( \frac{1}{\sqrt{L}} \right) , \frac{\partial \llbracket x_t^l\rangle}{\partial \llbracket U\rangle} = \mathcal{O}(1) , \frac{\partial \llbracket x_t^l\rangle}{\partial \llbracket nV\rangle} = \mathcal{O}(1) .$$

<!-- page 37 -->

Also by unwinding,  $\forall \llbracket y\rangle \in \{\llbracket x_s^m\rangle, \llbracket \tilde{\delta}x_s^m\rangle\},$ 

$$\begin{aligned} \langle y\rrbracket x_t^l\rangle &= \sum_{m'} \sum_{s'} \sum_{t'} \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket W_0^{m'} x_{t'}^{m'-1}\widehat{\rangle}} \cdot \frac{\partial\llbracket y\rangle}{\partial\llbracket W_0^{m'} x_{s'}^{m'-1}\widehat{\rangle}} \cdot \langle x_{t'}^{m'-1} \rrbracket x_{s'}^{m'-1}\rangle \\ &+ \sum_{m'} \sum_{s'} \sum_{t'} \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket W_0^{m' \top} \widetilde{\delta}x_{t'}^{m'}\widehat{\rangle}} \cdot \frac{\partial\llbracket y\rangle}{\partial\llbracket W_0^{m' \top} \widetilde{\delta}x_{s'}^{m'}\widehat{\rangle}} \cdot \langle \widetilde{\delta}x_{t'}^{m'} \rrbracket \widetilde{\delta}x_{s'}^{m'}\rangle \\ &+ \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket U\rangle} \cdot \frac{\partial\llbracket y\rangle}{\partial\llbracket U\rangle} + \frac{\partial\llbracket x_t^l\rangle}{\partial\llbracket nV\rangle} \frac{\partial\llbracket y\rangle}{\partial\llbracket nV\rangle} \\ &= \mathcal{O}(1). \end{aligned} \quad \square$$

## C.2 Formal recursive formula of $\Gamma$ and $C$

By the same way of expanding  $\llbracket x_t^l\rangle$  and  $\langle y\rrbracket x_t^l\rangle$ , we formally derive the recursive formula for  $\Gamma$  and  $C$  below.

<span id="page-36-0"></span>**Lemma C.1** (Finite depth recursive formula for  $\Gamma$  and  $C$ ).  *$\Gamma$  can be computed recursively as follows:*

*For  $t = 0, \dots, T - 1$ ,*

- •  $\forall q \in (0, 1], \Gamma_{t, -1, 0, q}(0, q) = \xi_t$ ,
- • For  $l = 1, \dots, L$ ,  $\forall r \leq t$ ,  $\forall p \in \left(\frac{l-1}{L}, \frac{l}{L}\right], \forall q \in (0, 1], \forall b \in \{0, 1\}$ ,

$$\begin{aligned} C_{t,s,0}(p) &= \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',0,b} \left( \frac{l-1}{L}, q \right) C_{t',s',b}(q) \Gamma_{s,s',0,b} \left( \frac{l-1}{L}, q \right) dq; \\ \Gamma_{t,r,0,b}(p, q) &= \Gamma_{t,r,0,b} \left( \frac{l-1}{L}, q \right) + \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (l=\lceil Lq\rceil)]} \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b} \left( \frac{l}{L}, q \right) \left( \Gamma_{t,s,0,1} \left( \frac{l-1}{L}, \frac{l}{L} \right) - C_{t,s,0} \left( \frac{l}{L} \right) \right). \end{aligned}$$

- •  $\mathring{f}_t = \Gamma_{t, -1, 0, 1}(1, 1)$ ,
- •  $\mathring{\chi}_t = \ell'_t(\mathring{f}_t)$ ,
- •  $\forall q \in (0, 1], \Gamma_{t, -1, 1, 1}(1, q) = \mathring{\chi}_t$ ,
- • For  $l = L, \dots, 1$ ,  $\forall r \leq t$ ,  $\forall p \in \left(\frac{l-2}{L}, \frac{l-1}{L}\right], \forall q \in (0, 1], \forall b \in \{0, 1\}$ ,

$$\begin{aligned} C_{t,s,1} \left( p + \frac{1}{L} \right) &= \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',1,b}(l/L, q) C_{t',s',b}(q) \Gamma_{s,s',1,b}(l/L, q) dq; \\ \Gamma_{t,r,1,b}(p, q) &= \Gamma_{t,r,1,b} \left( \frac{l}{L}, q \right) + \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (l=\lceil Lq\rceil)]} \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,0,b} \left( \frac{l-1}{L}, q \right) \left( \Gamma_{t,s,1,0} \left( \frac{l}{L}, \frac{l}{L} \right) - C_{t,s,1} \left( \frac{l}{L} \right) \right). \end{aligned}$$

<span id="page-36-1"></span>The proof is straightforward from Program 1. The recursive nature of  $\Gamma$  and  $C$  yields the following infinite-depth behavior.

<!-- page 38 -->

**Proposition C.2** (Infinite depth limit of  $\Gamma$  and  $C$ ). *In the limit  $L \rightarrow \infty$ , we have  $\forall p \in [0, 1], q \in (0, 1], b \in \{0, 1\}$ :*

$$\Gamma_{t,-1,0,0}(0, q) = \xi_t;$$

$$\Gamma_{t,r,0,b}(p,q) = \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (p\geq q)]} + \int_0^p \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}(p',q) \cdot (\Gamma_{t,s,0,1}(p',p') - C_{t,s,0}(p')) \mathrm{d}p';$$

$$\begin{aligned}\mathring{f}_t &= \Gamma_{t,-1,0,1}(1, 1); \\ \mathring{\chi}_t &= \ell'_t(\mathring{f}_t); \\ \Gamma_{t,-1,1,1}(1, q) &= \mathring{\chi}_t;\end{aligned}$$

$$\Gamma_{t,r,1,b}(p, q) = \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (p \leq q)]} + \int_p^1 \sum_{s=0}^{t-1} \Gamma_{s,r,0,b}(p', q) \cdot (\Gamma_{t,s,1,0}(p', p') - C_{t,s,1}(p')) dp';$$

$$C_{t,s,a}(p) = \sum_{t'=-1}^{t} \sum_{s'=-1}^{s} \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',a,b}(p, q) C_{t',s',b}(q) \Gamma_{s,s',a,b}(p, q) \mathrm{d}q.$$

### **C.3 Convergence of $\Gamma$ and $C$ when $L = 2^k$**

In this section, we prove  $\Gamma$  and  $C$  will converge when  $L \rightarrow \infty$ . For convenience, we will only consider the case when  $L = 2^k$  for some integer  $k$ . To distinguish  $\Gamma$  and  $C$  corresponding to different  $L$ , we add the depth as the superscript, i.e.,  $\Gamma^L$  and  $C^L$ .

**Theorem C.3.**  $\forall t \leq T, s < t, a \in \{0, 1\}, b \in \{0, 1\}, \forall p \in [0, 1], q \in (0, 1],$ 

- •  $\{\Gamma_{t,s,a,b}^{2^k}(p, q)\}_{k \in \mathbb{N}}$  is a Cauchy sequence,

- •  $\{C_{t,s,a}^{2^k}(p)\}_{k \in \mathbb{N}}$  is a Cauchy sequence.

The proof is by induction on t. We will prove the following claims (A) (B) (C) (D) on t > 0 given they are satisfied for any s < t. For t = 0, (A) (B) (C) (D) are trivial.

**Assumption on  $s < t$**  Assume  $\exists c > 1$  such that  $\forall L > L'$  and  $L = 2^k$  for  $k \in \mathbb{N}, \forall s < t, \forall r < s$ .  
(A)  $\forall p \in \{0, \frac{1}{L}, \dots, 1\}, q \in (0, 1],$ 

$$|\Gamma_{s,r,a,b}^{L/2}(p, q) - \Gamma_{s,r,a,b}^L(p, q)| \leq c/L, \quad |C_{s,r,a}^{L/2}(p, q) - C_{s,r,a}^L(p, q)| \leq c/L.$$

$$(B) \quad |\Gamma_{s,r,a,b}^L(p, q)| \leq c, |C_{s,r,a}^L(p)| \leq c.$$

(C)  $C_{s,r,a}^L(p)$  is  $c$ -Lipschitz w.r.t.  $p$ , and  $\Gamma_{s,r,a,b}^L(p, q)$  is  $c$ -Lipschitz w.r.t.  $p$ .

$$(D) \quad |\Gamma_{s,r,0,1}^L(p-\frac{1}{L}, p+\frac{1}{L}) - \Gamma_{s,r,0,1}^L(p-\frac{1}{L}, p)| \leq c/L, \quad |\Gamma_{s,r,1,0}^L(p, p) - \Gamma_{s,r,1,0}^L(p, p-\frac{1}{L})| \leq c/L.$$

**Remark** (A) indicates that  $\{\Gamma_{s,r,a,b}^{2^k}\}_k$  and  $\{C_{s,r,a}^{2^k}\}_k$  converge. We only care about  $r < s$  because  $C_{s,s,a}^L$  will never be used, and  $\Gamma_{s,s,a,b}^L$  is known: for  $p \in \{0, \frac{1}{L}, \dots, 1\}$ ,

$$\Gamma_{s,s,a,b}^L(p, q) = \mathbb{I}[(a = 0) \wedge (b = 0) \wedge (p \geq q)] + \mathbb{I}[(a = 1) \wedge (b = 1) \wedge (p + 1/L \leq q)].$$

**Proof for  $t$ -th step (the forward pass)** In the following subsections, we will prove inductively on increasing order of all  $L > L'$  and  $L = 2^k$ , and increasing order of  $p \in \{0, 1/L, \dots, 1\}$  that  $\forall s < t$ ,

(D0)  $|\Gamma_{t,s,0,1}^L(p, p + \frac{2}{L}) - \Gamma_{t,s,0,1}^L(p, p + \frac{1}{L})| \leq c_2 \exp(c_1 p)/L$ ;

(C0) For  $s < t$ ,  $|\Gamma_{t,s,0,b}^L(p, q) - \Gamma_{t,s,0,b}^L(p - \frac{1}{L}, q)| \leq t c c_2 \exp(c_1(p - \frac{1}{L}))/L$ ;

$$(B0) \quad |\Gamma_{t,s,0,b}^L(p, q)| \leq c_2 \exp(c_1(p - \frac{1}{2L}));$$

$$(A0) \quad |\Gamma_{t,s,0,b}^{L/2}(p, q) - \Gamma_{t,s,0,b}^L(p, q)| \leq c_3 c_2 \exp(c_1(p - \frac{1}{2L}))/L;$$

<!-- page 39 -->

$$(C1) |C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^L(p)| \leq c_4 c_2 \exp(c_1(p - \frac{1}{L}))/L;$$

$$(B1) |C_{t,s,0}^L(p + \frac{1}{L})| \leq c_2 \exp(c_1 p);$$

$$(A1) |C_{t,s,0}^{L/2}(p + \frac{1}{L}) - C_{t,s,0}^L(p + \frac{1}{L})| \leq c_5 c_2 \exp(c_1 p)/L,$$

where  $c_2 = \max\{\xi_t^2, |\xi_t|\} \exp(c_1/2L')$ ,  $c_3 = 3ct$ ,  $c_4 = 4t(t+1)c^2 + 2tc$ ,  $c_5 = c_4 + 1$ ,  $c_1 = c^3 t(4ct + 2c_4 + 29) + tc(3c_4 + 14) + c(2c_4 + 2c)$ .

**Proof for  $t$ -th step (the backward pass)** Similar bounds also apply to  $\Gamma_{t,s,1,b}$  and  $C_{t,s,1}$  by induction on decreasing order of  $p$ .

**Conclusion** Combining both backward pass and forward pass at time  $t$  shows (A)(B)(C)(D) also hold for  $s = t$  with a larger (but constant)  $c$ . Thus, (A)(B)(C)(D) hold for any constant  $s$  by induction on training steps.

### C.3.1 $\Gamma_{t,s,0,b}^L(p, q)$ in forward pass (Proof for D0, C0, B0, A0)

We first consider

$$\begin{aligned} \Gamma_{t,r,0,b}^L(p, q) &= \Gamma_{t,r,0,b}^L\left(p - \frac{1}{L}, q\right) + \mathbb{I}[(t = r) \wedge (b = 0) \wedge (Lp = \lceil Lq \rceil)] \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^L(p, q) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{1}{L}, p\right) - C_{t,s,0}^L(p) \right). \end{aligned}$$

**(D0) Difference between  $\Gamma_{t,s,0,1}^L(p, p + \frac{2}{L})$  and  $\Gamma_{t,s,0,1}^L(p, p + \frac{1}{L})$**  Assume  $p \geq 1/L$  ( $p = 0$  is trivial), let  $q = p+1/L$ ,  $q' = p+2/L$ , note that  $\Gamma_{s,s,1,b}^L(p, q) = \Gamma_{s,s,1,b}^L(p, q')$  since  $p+1/L \leq q \leq q'$ , so for  $r < t$ ,

$$\begin{aligned} &|\Gamma_{t,r,0,b}^L(p, q) - \Gamma_{t,r,0,b}^L(p, q')| \\ &\leq |\Gamma_{t,r,0,b}^L\left(p - \frac{1}{L}, q\right) - \Gamma_{t,r,0,b}^L\left(p - \frac{1}{L}, q'\right)| \\ &+ \frac{1}{L} \sum_{s=0}^{t-1} |\Gamma_{s,r,1,b}^L(p, q) - \Gamma_{s,r,1,b}^L(p, q')| \left| \Gamma_{t,s,0,1}^L\left(p - \frac{1}{L}, p\right) - C_{t,s,0}^L(p) \right| \\ &\leq c_2 \exp(c_1(p - \frac{1}{L}))/L + \frac{1}{L} \cdot t \cdot c/L \cdot 2c_2 \exp(c_1(p - \frac{1}{L})) \\ &= (1 + 2ct/L)c_2 \exp(c_1(p - \frac{1}{L}))/L \leq c_2 \exp(c_1 p)/L, \end{aligned}$$

as  $c_1 \geq 2ct$ .

**(C0) Lipschitz w.r.t.  $p$**  For  $r < t$ ,

$$\begin{aligned} &|\Gamma_{t,r,0,b}^L(p, q) - \Gamma_{t,r,0,b}^L(p - \frac{1}{L}, q)| \\ &= \left| \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^L(p, q) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{1}{L}, p\right) - C_{t,s,0}^L(p) \right) \right| \\ &\leq \frac{1}{L} \sum_{s=0}^{t-1} c \left( c_2 \exp(c_1(p - \frac{1}{L})) + c_2 \exp(c_1(p - \frac{1}{L})) \right) \\ &= ctc_2 \exp(c_1(p - \frac{1}{L}))/L. \end{aligned}$$

<!-- page 40 -->

**(B0) Bounded** Again assume  $p \geq 1/L$  ( $p = 0$  is trivial because  $c_2 \geq |\xi_t| \exp(c_1/2L)$ ), since  $|\Gamma_{t,r,0,b}^L(p - \frac{1}{L}, q)| \leq c_2 \exp(c_1(p - \frac{1}{L}))$ , we can bound  $|\Gamma_{t,r,0,b}^L(p, q)|$ :

$$\begin{aligned} |\Gamma_{t,r,0,b}^L(p, q)| &\leq c_2 \exp(c_1(p - \frac{1}{L})) + ct c_2 \exp(c_1(p - \frac{1}{L}))/L \\ &= c_2 \exp(c_1(p - \frac{1}{L}))(1 + ct/L) \\ &\leq c_2 \exp(c_1(p - \frac{1}{2L})), \end{aligned}$$

as long as  $c_1 \geq 2ct$ .

**(A0) Difference between  $L$  and  $L/2$  bounded** When  $p = 0$ , it is trivial. When  $p = 1/L$ , it is also trivial by Lipschitz w.r.t.  $p$ , which results

$$|\Gamma_{t,r,0,b}^{L/2}(p, q) - \Gamma_{t,r,0,b}^L(p, q)| \leq 3ctc_2/L \leq c_3c_2 \exp(c_1/2L)/L.$$

When  $p \geq 2/L$ , since

$$\Gamma_{t,r,0,b}^{L/2}(p, q) = \Gamma_{t,r,0,b}^{L/2}\left(p - \frac{2}{L}, q\right) + \frac{2}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^{L/2}(p, q) \left( \Gamma_{t,s,0,1}^{L/2}\left(p - \frac{2}{L}, p\right) - C_{t,s,0}^{L/2}(p) \right),$$

we compare it with  $\Gamma_{t,r,0,b}^L(p, q)$  expanded based on its previous two steps

$$\begin{aligned} \Gamma_{t,r,0,b}^L(p, q) &= \Gamma_{t,r,0,b}^L\left(p - \frac{2}{L}, q\right) + \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^L(p, q) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{1}{L}, p\right) - C_{t,s,0}^L(p) \right) \\ &\quad + \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^L\left(p - \frac{1}{L}, q\right) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p - \frac{1}{L}\right) - C_{t,s,0}^L\left(p - \frac{1}{L}\right) \right). \end{aligned}$$

In order to bridge the two above, namely matching the inputs for  $\Gamma$  and  $C$ , we need a middle term

$$\tilde{\Gamma}_{t,r,0,b}^L(p, q) = \Gamma_{t,r,0,b}^L\left(p - \frac{2}{L}, q\right) + \frac{2}{L} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}^L(p, q) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p\right) - C_{t,s,0}^L(p) \right).$$

Now we can bound  $|\Gamma_{t,r,0,b}^L(p, q) - \tilde{\Gamma}_{t,r,0,b}^L(p, q)|$ , and  $|\tilde{\Gamma}_{t,r,0,b}^L(p, q) - \Gamma_{t,r,0,b}^{L/2}(p, q)|$  separately, which add up to be the bound for  $|\Gamma_{t,r,0,b}^L(p, q) - \Gamma_{t,r,0,b}^{L/2}(p, q)|$ .

$$\begin{aligned} &|\Gamma_{t,r,0,b}^L(p, q) - \tilde{\Gamma}_{t,r,0,b}^L(p, q)| \\ &\leq \frac{1}{L} \sum_{s=0}^{t-1} |\Gamma_{s,r,1,b}^L(p, q)| \left| \Gamma_{t,s,0,1}^L\left(p - \frac{1}{L}, p\right) - \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p\right) \right| \\ &\quad + \frac{1}{L} \sum_{s=0}^{t-1} \left| \Gamma_{s,r,1,b}^L\left(p - \frac{1}{L}, q\right) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p - \frac{1}{L}\right) - C_{t,s,0}^L\left(p - \frac{1}{L}\right) \right) \right. \\ &\quad \left. - \Gamma_{s,r,1,b}^L(p, q) \left( \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p\right) - C_{t,s,0}^L(p) \right) \right| \\ &\leq \frac{1}{L} \cdot ct \cdot ct c_2 \exp(c_1(p - \frac{2}{L}))/L + \frac{1}{L} \cdot 2t \cdot c/L \cdot c_2 \exp(c_1(p - \frac{2}{L})) \\ &\quad + \frac{1}{L} \cdot ct \cdot c_2 \exp(c_1(p - \frac{2}{L}))/L + \frac{1}{L} \cdot ct \cdot c_4 c_2 \exp(c_1(p - \frac{2}{L}))/L \\ &= \frac{c^2 t^2 + 3ct + c_4 ct}{L^2} \cdot c_2 \exp(c_1(p - \frac{2}{L})). \end{aligned}$$

<!-- page 41 -->

and

$$\begin{aligned}
& |\Gamma_{t,r,0,b}^{L/2}(p, q) - \tilde{\Gamma}_{t,r,0,b}^L(p, q)| \\
& \leq |\Gamma_{t,r,0,b}^{L/2}\left(p - \frac{2}{L}, q\right) - \Gamma_{t,r,0,b}^L\left(p - \frac{2}{L}, q\right)| \\
& \quad + \frac{1}{L} \sum_{s=0}^{t-1} c \left| \Gamma_{t,s,0,1}^{L/2}\left(p - \frac{2}{L}, p\right) - \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p\right) - C_{t,s,0}^{L/2}(p) + C_{t,s,0}^L(p) \right| \\
& \quad + \frac{1}{L} \sum_{s=0}^{t-1} \frac{c}{L} \left( \left| \Gamma_{t,s,0,1}^L\left(p - \frac{2}{L}, p\right) \right| + \left| C_{t,s,0}^L(p) \right| \right) \\
& \leq \frac{1}{L} \cdot (c_3 c_2 \exp(c_1(p - \frac{1}{L}))) + ct(c_3 + c_5) c_2 \exp(c_1(p - \frac{1}{L}))/L + 2t \cdot \frac{c}{L} \cdot c_2 \exp(c_1(p - \frac{1}{L}))) \\
& \leq \frac{c_3 + ct(c_3 + c_5 + 2)/L}{L} \cdot c_2 \exp(c_1(p - \frac{1}{L})).
\end{aligned}$$

In sum, as  $c_1 \geq \frac{2(c_3 + c_5 + ct + c_4 + 5)}{3}$ ,

$$\begin{aligned}
|\Gamma_{t,r,0,b}^{L/2}(p, q) - \Gamma_{t,r,0,b}^L(p, q)| & \leq \frac{c_3 + ct(c_3 + c_5 + ct + c_4 + 5)/L}{L} c_2 \exp(c_1(p - \frac{1}{L})) \\
& \leq c_2 \exp(c_1(p - \frac{1}{2L}))/L.
\end{aligned}$$

### **C.3.2 $C_{t,s,0}(p + \frac{1}{L})$ in forward pass (Proof for C1, B1, A1)**

Now consider  $C_{t,s,0}^L$ . By expanding

$$C_{t,s,0}^L(p + \frac{1}{L}) = \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',0,b}^L(p, q) C_{t',s',b}^L(q) \Gamma_{s,s',0,b}^L(p, q) dq,$$

we will have

$$\begin{aligned}
C_{t,s,0}^L(p + \frac{1}{L}) & = \sum_{t'=-1}^{t-1} \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',0,b}^L(p, q) C_{t',s',b}^L(q) \Gamma_{s,s',0,b}^L(p, q) dq \\
& \quad + \sum_{s'=0}^s \int_0^p C_{t,s',0}^L(q) \Gamma_{s,s',0,0}^L(p, q) dq.
\end{aligned}$$

<!-- page 42 -->

**(C1) Lipschitz** Since  $C_{t',s',b}^L$  and  $\Gamma_{s,s',0,b}^L$  are bounded and Lipschitz,

$$|C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^L(p)|$$

$$\begin{aligned} &\leq \sum_{t'=-1}^{t-1} \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 |\Gamma_{t,t',0,b}^L(p, q) - \Gamma_{t,t',0,b}^L(p - \frac{1}{L}, q)| \cdot c^2 \mathrm{d}q \\ &+ \sum_{t'=-1}^{t-1} \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 |\Gamma_{t,t',0,b}^L(p - \frac{1}{L}, q)| \cdot c \cdot \frac{c}{L} \mathrm{d}q \\ &+ \sum_{s'=0}^s \frac{1}{L} \cdot |C_{t,s',0}^L(p) \Gamma_{s,s',0,0}^L(p, p)| \\ &+ \sum_{s'=0}^s \int_0^{p-\frac{1}{L}} |C_{t,s',0}^L(q)| \cdot \frac{c}{L} \mathrm{d}q. \end{aligned}$$

$$\begin{aligned} &\leq 1/L \cdot (2t(s+1) \cdot ctc_2 \exp(c_1(p-1/L)) \cdot c^2 + 2t(s+1)c_2 \exp(c_1(p-1/L)) \cdot c^2 \\ &\quad + s \cdot c_2 \exp(c_1(p-1/L)) \cdot c + s \cdot c_2 \exp(c_1(p-1/L)) \cdot c) \\ &= (4t(s+1)c^2 + 2sc)/L \cdot c_2 \exp(c_1(p-1/L)) \\ &\leq c_4 c_2 \exp(c_1(p-1/L))/L. \end{aligned}$$

**(B1) Bounded** Since  $|C_{t,s,0}^L(p)| \leq c_2 \exp(c_1(p - \frac{1}{L}))$ , we bound  $C_{t,s,0}^L(p + \frac{1}{L})$  as:

$$|C_{t,s,0}^L(p + \frac{1}{L})| \leq c_2 \exp(c_1(p - \frac{1}{L})) \cdot (1 + c_4/L) \leq c_2 \exp(c_1 p),$$

as long as  $c_1 \geq c_4$ .

**(A1) Difference between $L$ and $L/2$ bounded** It is easy to see that for $p = 0$,

$$C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p + \frac{1}{L}) = 0,$$

we will prove that for  $p \in \{2/L, 4/L, \dots, 1\}$ ,

$$|C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p + \frac{1}{L})| \leq c_2 \exp(c_1 p) / L.$$
Then by (C1), for  $p \in \{1/L, 3/L, \dots, 1 - 1/L\}$ ,

$$\begin{aligned} |C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p + \frac{1}{L})| &\leq c_2 \exp(c_1(p - \frac{1}{L}))/L + c_4 c_2 \exp(c_1(p - \frac{1}{L}))/L \\ &\leq (c_4 + 1)c_2 \exp(c_1 p)/L \\ &= c_5 c_2 \exp(c_1 p)/L. \end{aligned}$$

Suppose  $p \in \{2/L, 4/L, \dots, 1\}$ , we compare  $C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^L(p - \frac{1}{L})$  and  $C_{t,s,0}^{L/2}(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p - \frac{1}{L})$ . Intuitively, both of them are  $\mathcal{O}(1/L)$ , and their difference is  $\mathcal{O}(1/L^2)$ . In particular,

<!-- page 43 -->

both of them can be written into four parts:

$$C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^L(p - \frac{1}{L})$$

$$\begin{aligned}
&= \sum_{t'=-1}^{t-1} \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \left( \Gamma_{t,t',0,b}^L(p, q) - \Gamma_{t,t',0,b}^L(p - \frac{2}{L}, q) \right) C_{t',s',b}^L(q) \Gamma_{s,s',0,b}^L(p, q) dq \quad (\mathcal{E}_1^L) \\
&+ \sum_{t'=-1}^{t-1} \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',0,b}^L(p - \frac{2}{L}, q) C_{t',s',b}^L(q) \left( \Gamma_{s,s',0,b}^L(p, q) - \Gamma_{s,s',0,b}^L(p - \frac{2}{L}, q) \right) dq \quad (\mathcal{E}_2^L) \\
&+ \sum_{s'=0}^s \int_{p-\frac{2}{L}}^p C_{t,s',0}^L(q) \Gamma_{s,s',0,0}^L(p, q) dq \quad (\mathcal{E}_3^L) \\
&+ \sum_{s'=0}^s \int_0^{p-\frac{2}{L}} C_{t,s',0}^L(q) (\Gamma_{s,s',0,0}^L(p, q) - \Gamma_{s,s',0,0}^L(p - \frac{2}{L}, q)) dq \quad (\mathcal{E}_4^L)
\end{aligned}$$
and  $C_{t,s,0}^{L/2}(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p - \frac{1}{L}) = \mathcal{E}_1^{L/2} + \mathcal{E}_2^{L/2} + \mathcal{E}_3^{L/2} + \mathcal{E}_4^{L/2}$  where  $\mathcal{E}_i^{L/2}$  is defined in the same way as  $\mathcal{E}_i^L$  but with  $C^{L/2}$  and  $\Gamma^{L/2}$  instead of  $C^L$  and  $\Gamma^L$ . Next we bound  $|\mathcal{E}_i^L - \mathcal{E}_i^{L/2}|$  one by one:

1. The only hard part to bound in  $|\mathcal{E}_i^L - \mathcal{E}_i^{L/2}|$  is

$$|\Gamma_{t,t',0,b}^L(p, q) - \Gamma_{t,t',0,b}^L(p - \frac{2}{L}, q) - (\Gamma_{t,t',0,b}^{L/2}(p, q) - \Gamma_{t,t',0,b}^{L/2}(p - \frac{2}{L}, q))|.$$
By almost the same proof of (A0),

$$\begin{aligned}
&|\Gamma_{t,t',0,b}^L(p, q) - \Gamma_{t,t',0,b}^L(p - \frac{2}{L}, q) - (\Gamma_{t,t',0,b}^{L/2}(p, q) - \Gamma_{t,t',0,b}^{L/2}(p - \frac{2}{L}, q))| \\
&\leq \frac{ct(c_3 + c_5 + ct + c_4 + 5)}{L^2} c_2 \exp(c_1(p - \frac{1}{L})).
\end{aligned}$$
Then we have

$$\begin{aligned}
&|\mathcal{E}_1^L - \mathcal{E}_1^{L/2}|/(2t(s+1)) \\
&\leq \frac{ct(c_3 + c_5 + ct + c_4 + 5)}{L^2} c_2 \exp(c_1(p - \frac{1}{L})) \cdot c \cdot c \\
&\quad + 4ctc_2 \exp(c_1(p - \frac{1}{L}))/L \cdot c/L \cdot c \\
&\quad + 4ctc_2 \exp(c_1(p - \frac{1}{L}))/L \cdot c \cdot c/L \\
&\leq \frac{c^3 t(c_3 + c_5 + ct + c_4 + 13)}{L^2} c_2 \exp(c_1(p - \frac{1}{L}))
\end{aligned}$$

2. Bounding  $|\mathcal{E}_2^L - \mathcal{E}_2^{L/2}|$  is similar to  $|\mathcal{E}_1^L - \mathcal{E}_1^{L/2}|$ , where we first bound

$$|\Gamma_{s,s',0,b}^L(p, q) - \Gamma_{s,s',0,b}^L(p - \frac{2}{L}, q) - (\Gamma_{s,s',0,b}^{L/2}(p, q) - \Gamma_{s,s',0,b}^{L/2}(p - \frac{2}{L}, q))| \leq 9c^2 t/L^2.$$
Then we have

$$\begin{aligned} & |\mathcal{E}_2^L - \mathcal{E}_2^{L/2}|/(2t(s+1)) \\ & \leq c_3 c_2 \exp(c_1(p - \frac{2}{L}))/L \cdot c \cdot 2c/L \\ & \quad + c_2 \exp(c_1(p - \frac{2}{L})) \cdot c/L \cdot 2c/L \\ & \quad + c_2 \exp(c_1(p - \frac{2}{L})) \cdot c \cdot 9c^2 t/L^2 \\ & \leq \frac{c^2(2c_3 + 2 + 9ct)}{L^2} c_2 \exp(c_1(p - \frac{2}{L})). \end{aligned}$$

<!-- page 44 -->

3. For  $|\mathcal{E}_3^L - \mathcal{E}_3^{L/2}|$ , we first simplify

$$\mathcal{E}_3^{L/2} = \frac{2}{L} \sum_{s'=0}^s C_{t,s',0}^{L/2}(p) \Gamma_{s,s',0,0}^{L/2}(p, p),$$

and

$$\mathcal{E}_3^L = \frac{1}{L} \sum_{s'=0}^s C_{t,s',0}^L(p) \Gamma_{s,s',0,0}^L(p, p) + C_{t,s',0}^L(p - \frac{1}{L}) \Gamma_{s,s',0,0}^L(p, p - \frac{1}{L}).$$

Again, we introduce an intermediate term

$$\tilde{\mathcal{E}}_3^L = \frac{2}{L} \sum_{s'=0}^s C_{t,s',0}^L(p) \Gamma_{s,s',0,0}^L(p, p).$$

Then we can bound

$$\begin{aligned} & |\mathcal{E}_3^L - \mathcal{E}_3^{L/2}| \\ & \leq |\mathcal{E}_3^L - \tilde{\mathcal{E}}_3^L| + |\tilde{\mathcal{E}}_3^L - \mathcal{E}_3^{L/2}| \\ & \leq \frac{t}{L} (c_4 c_2 \exp(c_1(p - \frac{2}{L}))) / L \cdot c + c_2 \exp(c_1(p - \frac{2}{L})) \cdot c/L \\ & \quad + \frac{2t}{L} (c_5 c_2 \exp(c_1(p - \frac{1}{L}))) / Lc + c_2 \exp(c_1(p - \frac{1}{L})) \cdot c/L \\ & \leq \frac{tc(c_4 + 1 + 2c_5 + 2)}{L^2} c_2 \exp(c_1(p - \frac{1}{L})). \end{aligned}$$

4. For  $|\mathcal{E}_4^L - \mathcal{E}_4^{L/2}|$ , we use

$$|\Gamma_{s,s',0,b}^L(p, q) - \Gamma_{s,s',0,b}^L(p - \frac{2}{L}, q) - (\Gamma_{s,s',0,b}^{L/2}(p, q) - \Gamma_{s,s',0,b}^{L/2}(p - \frac{2}{L}, q))| \leq 9c^2 t/L^2,$$

which is used in  $|\mathcal{E}_2^L - \mathcal{E}_2^{L/2}|$ . Finally,

$$\begin{aligned} & |\mathcal{E}_4^L - \mathcal{E}_4^{L/2}|/t \\ & \leq c_4 c_2 \exp(c_1(p - \frac{2}{L})) / L \cdot 2c/L \\ & \quad + c_2 \exp(c_1(p - \frac{2}{L})) \cdot 9c^2 t/L^2 \\ & \leq \frac{c(2c_4 + 9ct)}{L^2} c_2 \exp(c_1(p - \frac{2}{L})). \end{aligned}$$

In sum,

$$\begin{aligned} & |C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^L(p - \frac{1}{L}) - C_{t,s,0}^{L/2}(p + \frac{1}{L}) + C_{t,s,0}^{L/2}(p - \frac{1}{L})| \\ & \leq \frac{c^3 t(4ct + 2c_4 + 14) + c^2(2 + 15ct) + tc(3c_4 + 5) + c(2c_4 + 9ct)}{L^2} \cdot c_2 \exp(c_1(p - \frac{1}{L})) \\ & = \frac{c^3 t(4ct + 2c_4 + 29) + tc(3c_4 + 14) + c(2c_4 + 2c)}{L^2} \cdot c_2 \exp(c_1(p - \frac{1}{L})). \end{aligned}$$

Therefore, since  $c_1 = c^3 t(4ct + 2c_4 + 29) + tc(3c_4 + 14) + c(2c_4 + 2c)$ ,

$$\begin{aligned} & |C_{t,s,0}^L(p + \frac{1}{L}) - C_{t,s,0}^{L/2}(p + \frac{1}{L})| \\ & \leq |C_{t,s,0}^L(p - \frac{1}{L}) - C_{t,s,0}^{L/2}(p - \frac{1}{L})| + c_1/L^2 \cdot c_2 \exp(c_1(p - \frac{1}{L})) \\ & \leq (1 + c_1/L) c_2 \exp(c_1(p - \frac{1}{L}))/L \\ & \leq c_2 \exp(c_1 p)/L. \end{aligned}$$

<!-- page 45 -->

<span id="page-44-0"></span>

## D Classification of Depthwise Parametrizations in Linear Case

We discuss the classification results on the linear residual networks with SGD training and give rigorous proofs for the claims in this simplified setting. Recall the linear residual networks:

$$\forall l \in [L], x^l = x^{l-1} + aL^{-\alpha}h^l,$$
where  $h^l = W^l x^l$ , and the effective learning rate of  $W^l$  is  $\eta n^{-1} L^{-\gamma}$ . Without loss of generality, we assume  $\eta = a = 1$ .

## D.1 Initialization

At initialization, we have

$$\llbracket x_0^l\rangle = \llbracket x_0^{l-1}\rangle + L^{-\alpha}\llbracket h_0^l\rangle,$$
where

$$\llbracket h_0^l\rangle = \llbracket W_0^l x_0^{l-1}\rangle = \llbracket W_0^l x_0^{l-1}\hat{\rangle}.$$
Since  $\llbracket x_0^{l-1}\rangle$  is independent from  $\llbracket W_0^l x_0^{l-1}\hat{\rangle}$ , we have

$$\langle x_0^l \rrbracket  x_0^l \rangle = \langle x_0^{l-1} \rrbracket  x_0^{l-1} \rangle + L^{-2\alpha} \langle h_0^l \rrbracket  h_0^l \rangle = \langle x_0^{l-1} \rrbracket  x_0^{l-1} \rangle + L^{-2\alpha} \langle x_0^{l-1} \rrbracket  x_0^{l-1} \rangle = (1 + L^{-2\alpha}) \langle x_0^{l-1} \rrbracket  x_0^{l-1} \rangle.$$
Using this recursion, we can write

$$\langle x_0^l \rrbracket  x_0^l \rangle = (1 + L^{-2\alpha})^l \langle x_0^0 \rrbracket  x_0^0 \rangle.$$
Therefore,  $\langle x_0^L \rrbracket  x_0^L \rangle = \Theta(1)$  iff  $\alpha \geq 1/2$ , otherwise  $(1 + L^{-2\alpha})^L \approx e^{L^{-2\alpha+1}}$  explodes with large  $L$ .

A similar argument stands for  $h_0^l$  and  $f_0$ . Therefore, we have proved Claim 7.1.

Similarly, we can get the stability of the first backward pass, i.e.,  $\tilde{\delta}x_0^l = \Theta(1)$  for  $\alpha \geq 1/2$ . Given  $\alpha \geq 1/2$ , we can also settle the size of  $\tilde{\delta}h_0$  that

$$\tilde{\delta}h_0^l = \Theta(L^{-\alpha}),$$
which implies

$$\Delta W_1^l = L^{-\gamma+\alpha} \cdot \tilde{\delta}h_0^l \otimes x_0^{l-1}.$$

## D.2 After the first step of gradient update

Now we look at the second forward pass, and assume the input is the same, i.e.  $\llbracket x_1^0\rangle = \llbracket x_0^0\rangle$ , we have

$$\llbracket x_1^l\rangle = \llbracket x_1^{l-1}\rangle + L^{-\alpha} (\llbracket W_0^l x_1^{l-1} \widehat{\rangle} + \llbracket W_0^l x_1^{l-1} \dot{\rangle} + \llbracket \Delta W_1^l \rrbracket \llbracket x_1^{l-1}\rangle)$$
where  $\llbracket \Delta W_1^l \rrbracket = -L^{-\gamma} \widetilde{\llbracket \delta h_0^l \rangle} \langle x_0^{l-1} \rrbracket = -L^{-\gamma} \llbracket \widetilde{\delta} x_0^l \rangle \langle x_0^{l-1} \rrbracket$ , and  $\widetilde{\llbracket \delta h_0^l \rangle} \stackrel{\text{def}}{=} L^{\alpha} \llbracket \widetilde{\delta} h_0^l \rangle$  is the normalized version of  $\llbracket \widetilde{\delta} h_0^l \rangle$ , which happens to equal to  $\llbracket \widetilde{\delta} x_0^l \rangle$ . By the definition of  $\llbracket W_0^l x_1^{l-1} \widehat{\rangle}$  and  $\llbracket W_0^l x_1^{l-1} \dot{\rangle}$ , we get a similar formula to the Depth- $\mu$ P case:

<span id="page-44-1"></span>
$$\llbracket x_1^l\rangle = \llbracket x_1^{l-1}\rangle + L^{-\alpha} \llbracket W_0^l x_1^{l-1} \widehat{\rangle} + L^{-\alpha} \llbracket \widetilde{\delta} x_0^l\rangle \left( \frac{\partial \llbracket x_1^{l-1}\rangle}{\partial \llbracket W_0^{l\top} \widetilde{\delta} x_0^l \widehat{\rangle}} - L^{-\gamma} \langle x_0^{l-1} \rrbracket x_1^{l-1} \rangle \right).$$

Now we write  $b^l = L^\gamma \frac{\partial \llbracket x_1^{l-1} \rangle}{\partial \llbracket W_0^{l\top} \widetilde{\delta} x_0^l \widehat{\rangle}}$  and  $c^l = -\langle x_0^{l-1} \rrbracket x_1^{l-1} \rangle$ , then

$$\llbracket x_1^l\rangle = \llbracket x_1^{l-1} \rangle + L^{-\alpha} \llbracket W_0^l x_1^{l-1} \widehat{\rangle} + L^{-\alpha-\gamma} (b^l + c^l) \llbracket \widetilde{\delta} x_0^l\rangle.$$
By expanding  $\llbracket \widetilde{\delta} x_0^{l-1} \rangle = \llbracket \widetilde{\delta} x_0^l\rangle + L^{-\alpha} \llbracket W_0^{l\top} \widetilde{\delta} x_t^l \widehat{\rangle} = \llbracket \widetilde{\delta} x_0^L\rangle + \sum_{m=l}^L L^{-\alpha} \llbracket W_0^{m\top} \widetilde{\delta} x_t^m \widehat{\rangle}$ , we have

$$\begin{aligned} \llbracket x_1^l\rangle &= \llbracket x_1^{l-1} \rangle + L^{-\alpha} \llbracket W_0^l x_1^{l-1} \widehat{\rangle} + L^{-\alpha-\gamma} (b^l + c^l) \left( \llbracket \widetilde{\delta} x_0^L\rangle + \sum_{m=l+1}^L L^{-\alpha} \llbracket W_0^{m\top} \widetilde{\delta} x_0^m \widehat{\rangle} \right) \\ &= \llbracket x_1^0\rangle + \sum_{m=1}^l L^{-\alpha} \llbracket W_0^m x_1^{m-1} \widehat{\rangle} + \sum_{m=1}^l L^{-\alpha-\gamma} (b^m + c^m) \llbracket \widetilde{\delta} x_0^L\rangle \\ &\quad + \sum_{m=2}^L L^{-\alpha-\gamma} \sum_{l'=1}^{\min\{m-1,l\}} (b^{l'} + c^{l'}) L^{-\alpha} \llbracket W_0^{m\top} \widetilde{\delta} x_0^m \widehat{\rangle}. \end{aligned} \quad (11)$$

<!-- page 46 -->

Note the four terms in eq. (11) are independent of each other.

Now it is easy to compute  $c^l$  because only the first two terms in eq. (11) have correlation with  $x_0^l$ .

$$c^l = c^{l-1}(1 + L^{-2\alpha}) = \Theta(1)$$

with  $\alpha \geq 1/2$ . For  $b^l$ , we have the following recursive formula:

$$b^{l+1} = L^{-2\alpha} \sum_{m=1}^l (b^m + c^m) = \Theta(l \cdot L^{-2\alpha}).$$

**Stable during training and nontrivial.** Finally, we can reason about the  $\mathring{f}_1$  (note  $\mathring{f}_0 = 0$ , so  $\Delta \mathring{f}_1 = \mathring{f}_1$ ), which indicates whether the parametrization is stable during the first step<sup>31</sup>, and whether the parametrization is nontrivial for the first step:

$$\mathring{f}_1 = \langle nV\rrbracket x_1^L\rangle = \sum_{m=1}^L L^{-\alpha-\gamma} (b^m + c^m) \chi_0 = \Theta(L^{1-\alpha-\gamma}).$$

Therefore, we have proved Claim 7.2 that the parametrization is stable during training iff  $\alpha + \gamma \geq 1$ , and is nontrivial iff  $\alpha + \gamma \leq 1$ .

Faithfulness. Although there is no activation in the linear case, we still prove Claim 7.3 to enlighten the proof of the general case.

At the initialization,  $h_0^l$  and  $x_0^{l-1}$  have the same size, therefore, faithfulness is equivalent to stability, which means it happens iff  $\alpha \geq 1/2$ .

During training, we can expand  $\llbracket h_1^l\rangle$  in a similar way to eq. (11) as

$$\llbracket h_1^l\rangle = \llbracket W_0^l x_1^{l-1}\widehat{\rangle} + L^{-\gamma}(b^l + c^l)\left(\llbracket \widetilde{\delta} x_0^L\rangle + \sum_{m=l+1}^{L} L^{-\alpha} \llbracket W_0^{m\top} \widetilde{\delta} x_0^m \widehat{\rangle}\right) = \Theta(1 + L^{-\gamma}).$$

Therefore, it is faithful iff  $\gamma \geq 0$ . It is equivalent to  $\alpha \leq 1$  because we have  $\alpha + \gamma = 1$ .

**Feature diversity exponent.** To simplify the analysis, we assume that  $\epsilon L$  is always an integer. We first expand  $x_1^{l+\epsilon L} - x_1^l$ 

$$\begin{aligned}\llbracket x_1^{l+\epsilon L}\rangle - \llbracket x_1^l\rangle = {} & \sum_{m=l+1}^{l+\epsilon L} L^{-\alpha} \llbracket W_0^m x_1^{m-1}\widehat{\rangle} + \sum_{m=l+1}^{l+\epsilon L} L^{-\alpha-\gamma} (b^m + c^m) \llbracket \widetilde{\delta} x_0^L\rangle \\ & + \sum_{m=2}^{L} L^{-\alpha-\gamma} \sum_{l'=\min\{m-1,l\}+1}^{\min\{m-1,l+\epsilon L\}} (b^{l'} + c^{l'}) L^{-\alpha} \llbracket W_0^{m\top} \widetilde{\delta} x_0^m \widehat{\rangle}.\end{aligned}$$

With  $\alpha + \gamma = 1$ , it is clear that the first term is  $\Theta(L^{-\alpha} \sqrt{\epsilon L}) = \Theta(\epsilon^{1/2} L^{-\alpha+1/2})$ , the second term has size  $\Theta(\epsilon)$ , and the third term has size  $\Theta(\sqrt{L} \cdot \epsilon L^{-\alpha}) = \Theta(\epsilon L^{-\alpha+1/2})$ . Therefore, there are only two cases here: if  $\alpha = 1/2$ , the overall size is  $\Theta(\epsilon^{1/2} + \epsilon) = \Theta(\epsilon^{1/2})$ ; if  $\alpha > 1/2$ , the first and the third term vanish as  $L \rightarrow \infty$ , so the overall size is  $\Theta(\epsilon)$ . In sum, we have proved Claims 7.4 and 7.5.

**Layerwise linearization.** Claim 7.6 is trivial in this simplified setting because layerwise linearization is always true for linear nets. To enlighten the proof of the general case, we recap that  $\llbracket \Delta W_1^l \rrbracket \llbracket x_1^{l-1}\rangle = L^{-\gamma} c^l \llbracket \widetilde{\delta} x_0^l\rangle = \Theta(L^{-\gamma})$ , which is much smaller than  $\llbracket W_0^l x_1^{l-1}\rangle = \Theta(1)$  when  $\gamma > 0$ . If there were an activation function, the linearization would bring an error of  $o(L^{-\gamma})$  in  $h_1^l$ , which means an error of  $o(L^{-\gamma-\alpha}) = o(L^{-1})$  to  $x_1^l$ .

<span id="page-45-0"></span><sup>31</sup>We need $\Delta x$ and  $\Delta h$  for stability, but they are similar to  $\Delta \mathring{f}_1$ .

<!-- page 47 -->

### D.3 Beyond one step

The argument above is in general tracking the derivatives and covariance, in other words,  $\Gamma$  and  $C$  in the Depth- $\mu$ P case.

Now we generalize Lemma 4.3, and obtain the following recursion for  $\Gamma$  and  $C$ 

$$\begin{aligned}\Gamma_{t,r,0,b}\left(\frac{l}{L}, q\right) &= \Gamma_{t,r,0,b}\left(\frac{l-1}{L}, q\right) + L^{1/2-\alpha} \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (l=\lceil Lq\rceil)]} \\ &\quad + L^{-\alpha-\gamma} \sum_{s=0}^{t-1} \Gamma_{s,r,1,b}\left(\frac{l}{L}, q\right) \left(L^{\gamma-1/2} \Gamma_{t,s,0,1}\left(\frac{l-1}{L}, \frac{l}{L}\right) - C_{t,s,0}\left(\frac{l}{L}\right)\right).\end{aligned}$$

$$\begin{aligned}\Gamma_{t,r,1,b}\left(\frac{l-1}{L}, q\right) &= \Gamma_{t,r,1,b}\left(\frac{l}{L}, q\right) + L^{1/2-\alpha} \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (l=\lceil Lq\rceil)]} \\ &\quad + L^{-\alpha-\gamma} \sum_{s=0}^{t-1} \Gamma_{s,r,0,b}\left(\frac{l-1}{L}, q\right) \left(L^{\gamma-1/2} \Gamma_{t,s,1,0}\left(\frac{l}{L}, \frac{l}{L}\right) - C_{t,s,1}\left(\frac{l}{L}\right)\right).\end{aligned}$$
$$C_{t,s,a}(p) = \sum_{t'=-1}^t \sum_{s'=-1}^s \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',a,b}(l/L, q) C_{t',s',b}(q) \Gamma_{s,s',a,b}(l/L, q) dq,$$

where  $l = \lceil Lp\rceil - 1$  if  $a = 0$ , and  $l = \lceil Lp\rceil$  if  $a = 1$ .

Then all the claims can be reasoned by tracking the order of  $\Gamma$  and  $C$ .

**Distinguish parametrizations with  $\alpha + \gamma = 1$  and  $\alpha \leq 1$ .** The parametrizations with  $\alpha + \gamma = 1$  and  $\alpha \leq 1$  are all nontrivial, stable, and faithful. However, there is a large gap between  $\alpha = 1/2$  (Depth- $\mu$ P) and  $\alpha > 1/2$  in terms of the difficulty of tracking  $\Gamma$  and  $C$ . For  $\alpha > 1/2$ , we can see that  $C_{t,s,a} = \Theta(1)$ ,  $\Gamma_{t,-1,a,b} = \Theta(1)$  and  $\Gamma_{t,s,a,b} = o(1)$  for  $s \geq 0$ . In this case, we can simplify the recursion by ignoring  $\Gamma_{t,s,a,b}$  with  $s \geq 0$ :

$$\begin{aligned}\Gamma_{t,-1,0,b}\left(\frac{l}{L}\right) &\approx \Gamma_{t,-1,0,b}\left(\frac{l-1}{L}\right) - \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,-1,1,b}\left(\frac{l}{L}\right) C_{t,s,0}\left(\frac{l}{L}\right).\end{aligned}$$
$$\begin{aligned}\Gamma_{t,-1,1,b}\left(\frac{l-1}{L}\right) &\approx \Gamma_{t,-1,1,b}\left(\frac{l}{L}\right) - \frac{1}{L} \sum_{s=0}^{t-1} \Gamma_{s,-1,0,b}\left(\frac{l-1}{L}\right) C_{t,s,1}\left(\frac{l}{L}\right).\end{aligned}$$
$$C_{t,s,a}(p) \approx \sum_{b \in \{0,1\}} \Gamma_{t,-1,a,b}(l/L) \Gamma_{s,-1,a,b}(l/L),$$

where  $l = \lceil Lp\rceil - 1$  if  $a = 0$ , and  $l = \lceil Lp\rceil$  if  $a = 1$ . Note  $\Gamma_{t,-1,a,b}(p, q)$  is simplified to a function that only depends on  $p$  because  $\Gamma_{t,-1,a,b}(p, q)$  is constant when fixing  $p$ .

This simplification means the randomness in any  $W_0^l$  does not have an effect on the dynamics in the infinite depth limit — the complicated functional integrals for  $\alpha = 1/2$  in Proposition 4.4 are simplified to be ODEs when  $\alpha > 1/2$ . This ODE dynamic also directly implies that the feature diversity exponent is 0 for  $\alpha > 1/2$ .

## E Nonlinear Depth- $\mu$ P Limit

When the nonlinearity  $\phi$  is nontrivial, the distribution of the final representations  $x_s^L$  may be highly non-Gaussian because of complex compositions of  $\phi$  and  $\phi'$ , as one would suspect from known examples of large width limits. This is indeed the case for finite depth  $L$ . But in fact, when  $L \rightarrow \infty$ ,  $\{x_s^L\}_{s \geq 0}$  becomes a Gaussian process again!

<span id="page-46-0"></span>The kernel of the limiting GP can be computed in a similar way as in the linear case:

<!-- page 48 -->

**Definition E.1.** Define $\Gamma$ and $C$ recursively by

$$\begin{aligned}\Gamma_{t,r,0,b}(p, q) &= \mathbb{I}_{[(t=r) \wedge (b=0) \wedge (p \geq q)]} \\&+ \int_0^p \sum_{s=0}^{t-1} V_{\phi'}[C]_{t,s,0}(p') \Gamma_{s,r,1,b}(p', q) \cdot (\Gamma_{t,s,0,1}(p', p') - C_{t,s,0}(p')) \mathrm{d}p'; \\\Gamma_{t,r,1,b}(p, q) &= \mathbb{I}_{[(t=r) \wedge (b=1) \wedge (p \leq q)]} \\&+ \int_p^1 \sum_{s=0}^{t-1} \Gamma_{s,r,0,b}(p', q) \cdot (V_{\phi_c| \phi'}[C]_{t,s,0} \Gamma_{t,s,1,0}(p', p') - V_{\phi'}[C]_{t,s,0}(p') C_{t,s,1}(p')) \mathrm{d}p';\end{aligned}$$

$$C_{t,s,a}(p) = \sum_{b \in \{0,1\}} \int_0^1 \Gamma_{t,t',a,b}(p,q) V_{\phi_c}[C]_{t',s',b}(q) \Gamma_{s,s',a,b}(p,q) \mathrm{d}q.$$

Here

$$\begin{aligned} V_{\phi_c}[C]_{t,s,b}(p) &\stackrel{\text{def}}{=} \mathbb{E} \text{MS}(\phi(z)) \text{MS}(\phi(y)) \\ V_{\phi'}[C]_{t,s,b}(p) &\stackrel{\text{def}}{=} \mathbb{E} \phi'(z) \phi'(y) \\ V_{\phi_c|\phi'}[C]_{t,s,b}(p) &\stackrel{\text{def}}{=} \mathbb{E} \text{MS}(\phi'(z)) \phi'(y) \end{aligned}$$

where  $(z, y) \sim \mathcal{N}(0, C^b(p)|_{\{t, s\}})$ .

<span id="page-47-0"></span>Then

**Claim E.1.** *For sufficiently smooth nonlinearity  $\phi$ , in the  $L \rightarrow \infty$  limit, the kets  $\llbracket x_s^L\rangle$ ,  $s = 0, 1, \dots$  converge in distribution as a zero-mean Gaussian process with kernel*

$$\langle x_s^L \rrbracket  x_t^L \rangle = C_{t,s,1}(1).$$
as defined in Definition E.1. Thus, for each fixed neuron index  $\alpha$ , the collection  $\{x_{\alpha s}^L\}_{s \geq 0}$  converges in distribution to a zero-mean Gaussian process with kernel  $C_{t,s,1}(1)$  in the  $n \rightarrow \infty$  then  $L \rightarrow \infty$  limit.

We frame this as a claim because we do not want to get into the details of what “sufficiently smooth nonlinearity” means here, nor do we give a proof. Instead, we give an intuitive justification.

*Heuristic justification of Claim E.1.* First, in Depth- $\mu$ P, we can Taylor expand each block

$$\llbracket \phi(W_t^l x_t^{l-1}) \rangle = \phi(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) + \phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) [\llbracket \bar{\Delta} W_t^l x_t^{l-1} \rangle + \llbracket W_0^l x_t^{l-1} \dot{\rangle}] + \mathcal{O}(L^{-1}).$$

The remainder term thus contributes  $\mathcal{O}(L^{-3/2})$  after accounting for the  $L^{-1/2}$  block multiplier. Summing over depth  $l \in [0, L]$ , by Gronwall's lemma, the remainders of all layers sum up to  $\mathcal{O}(L^{-1/2})$ , so we can ignore them. From here on, we study the linearized blocks  $x \mapsto \text{MS}(\phi(W_0^l x) + \phi'(W_0^l x) \odot \bar{\Delta} W_0^l x)$ .

Now the key observation is that each of  $\llbracket x_t^l\rangle$  or  $\llbracket \delta x_t^l\rangle$  is always equal, up to  $\mathcal{O}(L^{-1/2})$  factor, to a linear combination of  $\{\text{MS}\phi(\llbracket W_0^l x_s^{l-1} \widehat{\rangle}), \llbracket W_0^{l\top} \delta h_s^l \widehat{\rangle}\}_{l,s}$ , where each coefficient in this linear combination is  $\mathcal{O}(L^{-1/2})$  and deterministic. We call such a linear combination a *good linear combination*. One can see this by an induction argument on  $t$ . Indeed, at initialization  $t = 0$ , this claim is trivially true. Supposing this claim is true for  $t$ , then it is trivial to see that it remains true at  $t + 1$  for the backward pass kets  $\llbracket \delta x_t^l\rangle$ . The only nontrivial part is to show the forward pass for  $t + 1$ . By the Taylor expansion above, we just need to show that  $\phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) [\llbracket \bar{\Delta} W_t^l x_t^{l-1} \rangle + \llbracket W_0^l x_t^{l-1} \dot{\rangle}]$  is “well-approximated” by a good linear combination. By induction, both  $\llbracket \bar{\Delta} W_t^l x_t^{l-1} \rangle$  and  $\llbracket W_0^l x_t^{l-1} \dot{\rangle}$  are of products between a good linear combination and a term of form  $\phi'(\llbracket W_0^m x_s^{m-1} \widehat{\rangle})$  for some  $s \leq t$ . Thus  $\phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) [\llbracket \bar{\Delta} W_t^l x_t^{l-1} \rangle + \llbracket W_0^l x_t^{l-1} \dot{\rangle}]$  is of the form  $\phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) \phi'(\llbracket W_0^m x_s^{m-1} \widehat{\rangle})$  times a good linear combination. But  $\phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) \phi'(\llbracket W_0^m x_s^{m-1} \widehat{\rangle})$  only correlates with a single component in this linear combination and is independent with all other components. Therefore, when

<!-- page 49 -->

summing over depth, the noncorrelated components will experience law of large numbers and one can replace  $\phi'(\llbracket W_0^l x_t^{l-1} \widehat{\rangle}) \phi'(\llbracket W_0^m x_s^{m-1} \widehat{\rangle})$  with its expectation; the correlated components is only a sum of  $\mathcal{O}(L)$  elements each of size  $\mathcal{O}(L^{-3/2})$ , so in total they are  $o(1)$ . This completes the induction.

In this reasoning, the coefficients of a good linear combination correspond to  $\Gamma$  in Definition E.1, and filling in the details of the induction yields the recursive formula in Definition E.1.

Finally, because a good linear combination is a large sum of independent terms, the central limit theorem tells us that  $\{\llbracket x_t^l\rangle, \llbracket \delta x_t^l\rangle\}_{l,t}$  converge in distribution to a Gaussian process.  $\square$ 

Claim E.1 is good news for theorists, that we have such a simple form for a fundamental architecture. At the same time, one may worry that this Gaussian form lacks expressivity. But in fact, some common architecture or algorithm choices would make the limit non-Gaussian. For example, the use of adaptive optimizers like Adam or SignSGD. Or the addition of a nonlinearity before the matrix multiply, i.e., “prenonlin”, (in addition to the one afterward, “postnonlin”).

In general, one obtains a stochastic differential equation with McKean-Vlasov elements describing the evolution of  $x_t^l$  over depth and time. However, the stochastic integral involved is *not* the usual Ito or Stratonovich integral because the depthwise evolution requires integrating non-adapted process against Brownian motion. Instead, we need to use *Skorohod* integral and the SDE is only defined in the sense of Malliavin calculus. This is not just a mathematical nitpick; rather, assuming Ito calculus (which amounts to assuming incorrect independence between certain quantities) will lead to the wrong predictions and calculations. Malliavin calculus is intimately connected to Tensor Programs and we shall develop their relationship as well as the theory of the general infinite-depth limit in a future work.

## F Heuristics for the proofs in the general case

The notation in this section is mostly defined in appendix A. The complete notation is defined in [24].

<span id="page-48-0"></span>

### F.1 Depth- $\mu$ P

Let  $\text{MS}(x) = x - \langle x, 1 \rangle / n = Gx$  where  $G = I - 11^\top / n$ , where  $x \in \mathbb{R}^n$ . Recall the definition of the network and the normalized gradients

$$\begin{aligned} x^1 &= U\xi \\ h^l &= W^l x^{l-1} \\ x^l &= x^{l-1} + \frac{1}{\sqrt{L}} G\phi(h^l) \\ f(\xi) &= V^\top x^L \\ \tilde{\delta}x^L &= nV \\ \tilde{\delta}h^l &= \phi'(h^l) \odot (G\tilde{\delta}x^l) \\ \tilde{\delta}x^{l-1} &= \tilde{\delta}x^l + \frac{1}{\sqrt{L}} W^{l\top} \tilde{\delta}h^l \end{aligned}$$

where  $V = \Theta(1/n)$  coordinatewise,  $\tilde{\delta}x^l = \Theta(1)$  coordinatewise and  $W^l = \Theta(\frac{1}{\sqrt{n}})$  coordinate-wise.

We also abuse the notation of  $G$  and use it as an operator on kets:  $G\llbracket x\rangle \stackrel{\text{def}}{=} \llbracket x\rangle - \mathbb{E}\llbracket x\rangle$ .

<!-- page 50 -->

**Forward.** Similar to the linear case, one can show that under technical conditions (mostly on the activation function) that the infinite-depth limit of the TP follows the dynamics

$$\begin{aligned}
d\llbracket x_t^\lambda\rangle &= \sqrt{d\lambda}G\phi\left(\llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda\rangle + \sqrt{d\lambda}\widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle\right) \\
&= \sqrt{d\lambda}G\phi\left(\llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda\rangle\right) + d\lambda G\phi'\left(\llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda\rangle\right) \widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle \\
&= \sqrt{d\lambda}G\phi\left(\widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda\rangle + \dot{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda\rangle\right) + d\lambda G\phi'\left(\llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda\rangle\right) \widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle \\
&= \sqrt{d\lambda}G\phi\left(\widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda\rangle\right) + d\lambda G\phi'\left(\llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda\rangle\right) \left(\widetilde{\dot{\llbracket W_0^\lambda \rrbracket}} \llbracket x_t^\lambda\rangle + \widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle\right)
\end{aligned}$$

where  $\lambda \in [0, 1]$  refers to the fractional layer index ( $\lambda$  represents layer index  $\lfloor \lambda L \rfloor$  as  $L \rightarrow \infty$ ),  $t$  refers to the training step,  $\llbracket W_0^\lambda \rrbracket$  the matrix operator (defined in Appendix B), and the tilde symbol refers to the “normalized” version of the object, i.e., multiply the ket with  $(d\lambda)^c$  for some  $c$  such that the multiplication (normalized ket) is  $\Theta(1)$  w.r.t.  $L$ , and same for the normalized operators. We also simplify  $\widetilde{\delta}$  to  $\delta$  if it is already under wider tilde symbol. The first term represents a Gaussian noise.

In the linear case, we have

$$d\llbracket x_t^\lambda\rangle = \sqrt{d\lambda} \left( \widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda\rangle \right) + d\lambda \left( \widetilde{\dot{\llbracket W_0^\lambda \rrbracket}} \llbracket x_t^\lambda\rangle + \widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle \right)$$

Note

$$\dot{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda\rangle = \sqrt{d\lambda} \sum_{s=0}^{t-1} \widetilde{\llbracket \delta h_s^\lambda\rangle} \langle \nabla_{W_0^{\lambda \top} \widetilde{\delta} h_s^\lambda} \rrbracket x_t^\lambda\rangle = \sqrt{d\lambda} \widetilde{\llbracket \boldsymbol{\delta h}_{<t}^\lambda\rangle} \check{\langle} W_0^{\lambda \top} \widetilde{\boldsymbol{\delta h}}_{<t}^\lambda \rrbracket x_t^\lambda\rangle$$

Using multi-vector notation, we write

$$\begin{aligned}
\widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda\rangle &= -\eta \widetilde{\llbracket \boldsymbol{\delta h}_{<t}^\lambda\rangle}_{\boldsymbol{\chi}} \langle \boldsymbol{x}_{<t}^\lambda \rrbracket x_t^\lambda\rangle = -\eta \sum_{s < t} \widetilde{\llbracket \delta h_s^\lambda\rangle}_{\chi_s} \langle x_s^\lambda \rrbracket x_t^\lambda\rangle \\
\llbracket \bar{\Delta} W_t^\lambda \rrbracket \llbracket x_t^\lambda\rangle &= -\eta \llbracket \widetilde{\delta} \boldsymbol{h}_{<t}^\lambda\rangle_{\boldsymbol{\chi}} \langle \boldsymbol{x}_{<t}^\lambda \rrbracket x_t^\lambda\rangle = -\eta \sum_{s < t} \llbracket \widetilde{\delta} h_s^\lambda\rangle_{\chi_s} \langle x_s^\lambda \rrbracket x_t^\lambda\rangle
\end{aligned}$$

**Backward.** Similar to the forward prop, we obtain the following dynamics for the infinite-depth TP

$$\begin{aligned}
-d\llbracket \widetilde{\delta} x_\tau^\lambda\rangle &= \sqrt{d\lambda} \llbracket W_\tau^{\lambda \top} \rrbracket \llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \\
&= \sqrt{d\lambda} \left( \widehat{\llbracket W_0^{\lambda \top} \rrbracket} + \dot{\llbracket W_0^{\lambda \top} \rrbracket} + \sqrt{d\lambda} \widetilde{\llbracket \bar{\Delta} W_\tau^\lambda \rrbracket}^\dagger \right) \left[ \phi' \left( \llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle} + \sqrt{d\lambda} \widetilde{\llbracket W_0^\lambda x_\tau^\lambda \dot{\rangle}} + \sqrt{d\lambda} \widetilde{\llbracket \bar{\Delta} W_\tau^\lambda \rrbracket} \llbracket x_\tau^\lambda\rangle \right) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] \\
&= \sqrt{d\lambda} \widehat{\llbracket W_0^{\lambda \top} \rrbracket} \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] + \sqrt{d\lambda} \dot{\llbracket W_0^{\lambda \top} \rrbracket} \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] + d\lambda \widetilde{\llbracket \bar{\Delta} W_\tau^\lambda \rrbracket}^\dagger \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] \\
&\quad + d\lambda \dot{\llbracket W_0^{\lambda \top} \rrbracket} \left[ \phi'' \left( \llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle} \right) \left\{ \widetilde{\llbracket W_0^\lambda x_\tau^\lambda \dot{\rangle}} + \widetilde{\llbracket \bar{\Delta} W_\tau^\lambda \rrbracket} \llbracket x_\tau^\lambda\rangle \right\} \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right]
\end{aligned}$$

Here the  $(d\lambda)^{3/2}$  term got dropped. The individual terms can be simplified as follows

$$\begin{aligned}
\widetilde{\llbracket \bar{\Delta} W_\tau^\lambda \rrbracket}^\dagger \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] &= -\eta \llbracket \boldsymbol{x}_{<\tau}^\lambda\rangle_{\boldsymbol{\chi}} \widetilde{\langle \boldsymbol{\delta h}_{<\tau}^\lambda \rrbracket} \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] \approx -\eta \llbracket \boldsymbol{x}_{<\tau}^\lambda\rangle_{\boldsymbol{\chi}} \widetilde{\langle \boldsymbol{\delta h}_{<\tau}^\lambda} \rrbracket \widetilde{\delta h_\tau^\lambda}\rangle \\
\dot{\llbracket W_0^{\lambda \top} \rrbracket} \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] &= \left[ \llbracket \boldsymbol{x}_{<\tau}^\lambda\rangle \check{\langle} W_0^\lambda \boldsymbol{x}_{<\tau}^\lambda \rrbracket + \llbracket \boldsymbol{x}_\tau^\lambda\rangle \check{\langle} W_0^\lambda \boldsymbol{x}_\tau^\lambda \rrbracket \right] \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] \\
&= \llbracket \boldsymbol{x}_{<\tau}^\lambda\rangle \mathbb{E} \left[ \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \frac{\partial \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle}{\partial \llbracket W_0^\lambda \boldsymbol{x}_{<\tau}^\lambda \widehat{\rangle}} \right] + \llbracket \boldsymbol{x}_\tau^\lambda\rangle \mathbb{E} \left[ \phi'' (\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle \right] \\
&= \Theta(\sqrt{d\lambda})
\end{aligned}$$

where the other terms from the product rule drops out because

$$\frac{\partial \phi'(\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle})}{\partial \llbracket W_0^\lambda \boldsymbol{x}_{<\tau}^\lambda \widehat{\rangle}} = \frac{\partial \llbracket G\widetilde{\delta} x_\tau^\lambda\rangle}{\partial \llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}} = 0$$

<!-- page 51 -->

<span id="page-50-1"></span>

## F.2 1/L branches

### F.2.1 Forward:

$$\begin{aligned} d\llbracket x_t^\lambda\rangle &= d\lambda G \mathbb{E} \left[ \phi \left( \llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda \rangle + \llbracket \bar{\Delta} W_t^\lambda \rrbracket \llbracket x_t^\lambda \rangle \right) \mid \llbracket U_0, V_0\rangle \right] \\ &= d\lambda G \mathbb{E} \left[ \phi \left( \widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda \rangle + \llbracket \bar{\Delta} W_t^\lambda \rrbracket \llbracket x_t^\lambda \rangle \right) \mid \llbracket U_0, V_0\rangle \right] \end{aligned}$$

where the equality follows because  $\llbracket x_t^\lambda\rangle$  is contained the  $\sigma$ -algebra of  $\llbracket U_0, V_0\rangle$ , so  $\dot{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda \rangle = 0$ . Since  $\llbracket \bar{\Delta} W_t^\lambda \rrbracket \in \sigma(\llbracket U_0, V_0\rangle) \otimes \sigma(\llbracket U_0, V_0\rangle)$ ,  $\llbracket \bar{\Delta} W_t^\lambda \rrbracket \llbracket x_t^\lambda \rangle \in \sigma(\llbracket U_0, V_0\rangle)$ , and the expectation is really just over  $\widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda \rangle$ .

### F.2.2 Backward

$$\begin{aligned} -d\llbracket \widetilde{\delta} x_\tau^\lambda\rangle &= d\lambda \mathbb{E} \left[ \llbracket W_\tau^{\lambda\top} \rrbracket \llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \mid \llbracket U_0, V_0\rangle \right] \\ &= d\lambda \mathbb{E} \left[ \llbracket \bar{\Delta} W_\tau^{\lambda\top} \rrbracket \llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \mid \llbracket U_0, V_0\rangle \right] \end{aligned}$$

Here the  $\widehat{\llbracket W_0^{\lambda\top} \rrbracket}$  and  $\dot{\llbracket W_0^{\lambda\top} \rrbracket}$  drop out because the former is zero-mean and indepenent from  $\llbracket U_0, V_0\rangle$  and the latter drops out because  $\llbracket x_t^\lambda\rangle$  is contained the  $\sigma$ -algebra of  $\llbracket U_0, V_0\rangle$ .

<span id="page-50-2"></span>

## F.3 1/ $L^\alpha$ branches, $\alpha \in (1/2, 1]$

### F.3.1 Forward

$$\begin{aligned} d\llbracket x_t^\lambda\rangle &= (d\lambda)^\alpha G \mathbb{E} \left[ \phi \left( \llbracket W_0^\lambda \rrbracket \llbracket x_t^\lambda \rangle + (d\lambda)^{1-\alpha} \widetilde{\llbracket \bar{\Delta} W_t^\lambda \rrbracket} \llbracket x_t^\lambda \rangle \right) \mid \llbracket U_0, V_0\rangle \right] \\ &= d\lambda \mathbb{E} \left[ \phi' \left( \widehat{\llbracket W_0^\lambda \rrbracket} \llbracket x_t^\lambda \rangle \right) \right] G \llbracket \bar{\Delta} W_t^\lambda \rrbracket \llbracket x_t^\lambda \rangle \end{aligned}$$

because the same reason as above.

### F.3.2 Backward

$$\begin{aligned} -d\llbracket \widetilde{\delta} x_\tau^\lambda\rangle &= d\lambda \mathbb{E} \left[ \llbracket W_\tau^{\lambda\top} \rrbracket \llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \mid \llbracket U_0, V_0\rangle \right] \\ &= d\lambda \mathbb{E} \left[ \llbracket \bar{\Delta} W_\tau^{\lambda\top} \rrbracket \llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \mid \llbracket U_0, V_0\rangle \right] \\ &= d\lambda \mathbb{E} \left[ \phi' (\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \right] \llbracket \bar{\Delta} W_\tau^{\lambda\top} \rrbracket \llbracket G\widetilde{\delta} x_\tau^\lambda \rangle \end{aligned}$$

Here,

$$\llbracket \phi'(W_\tau^\lambda x_\tau^\lambda) \odot (G\widetilde{\delta} x_\tau^\lambda) \rangle \equiv \mathbb{E} \left[ \phi' (\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \right] G \llbracket \widetilde{\delta} x_\tau^\lambda \rangle + (d\lambda)^{1-\alpha} \mathbb{E} \left[ \phi'' (\llbracket W_0^\lambda x_\tau^\lambda \widehat{\rangle}) \right] G \llbracket \bar{\Delta} W_\tau^{\lambda\top} \rrbracket \llbracket \widetilde{\delta} x_\tau^\lambda \rangle$$

<span id="page-50-0"></span>

## F.4 Justifications of the claims

**Claim 7.2.** Stability during training when  $\alpha + \gamma \geq 1$  is straightforward (some technical conditions on the activation function are required). This is because the weight updates are of order  $L^{-\alpha-\gamma}$  and feature updates involve no more than  $L$  terms of size  $L^{-\alpha-\gamma}$  (plus higher order terms that do not contribute to the update in the large depth limit). When  $\alpha + \gamma > 1$ , the contribution of a sum of at most  $L$  terms of order  $L^{-\alpha-\gamma}$  will decrease to zero, and the network output  $f_t$  will converge to  $f_0$  in this case, yielding a trivial limit. However, when  $\alpha + \gamma = 1$ , the updates remain important in the infinite depth limit, yielding a non-trivial limit.

**Claim 7.3.** Consider a stable and nontrivial parametrization (i.e.  $\alpha + \gamma = 1$ ). Faithfulness at initialization is achieved only when  $\alpha \geq 1/2$ . This was proven in [7] in a more general setup.

<!-- page 52 -->

Faithfulness during training is ensured as long as  $\alpha \leq 1$  because feature updates are always  $\Theta(1)$  in depth. With  $\alpha > 1$ ,  $\gamma < 0$  and the weight updates explode with depth in this case, which yield exploding behaviour for  $\mathbf{h}$ .

**Claim 7.4** When  $\alpha \in (1/2, 1]$ , we obtain smooth limiting dynamics when  $L \rightarrow \infty$  as demonstrated in Appendix F.3. This limiting process is a smooth process (no Brownian jumps) that satisfies the required definition of redundancy.

Claim 7.5. It remains to prove that Depth-µP is non-redundant. This is a result of the limiting dynamics in this case (Appendix F.1) . With Depth-µP, the randomness of the initialization in the hidden layer remains present throughout training, inducing a Brownian-like term that breaks redundancy.

**Claim 7.6.** In Depth- $\mu P$ ,  $W_t^l - W_0^l$  is  $\Theta(1/\sqrt{L})$  which is much smaller than  $W_0^l$ . Therefore  $\phi(W_t^l \mathbf{x}_t^{l-1}) - \phi(W_0^l \mathbf{x}_t^{l-1}) - \phi'(W_0^l \mathbf{x}_t^{l-1}) \odot ((W_t^l - W_0^l) \mathbf{x}_t^{l-1}) = o(1/\sqrt{L})$ , thus satisfies Definition 7.7. Similar to the depth- $\mu P$  case, for  $\alpha \in [1/2, 1)$ , the activation in the forward pass can be linearized which indicates layerwise linearization when  $\alpha + \gamma = 1$ .

<span id="page-51-0"></span>

## G Additional Experiments

G.1 Failure of Standard Parametrization at Large Depths

LogLoss LogLoss

Log2( /1e-3) Log2( /1e-3)

Figure 20: Training with Standard Parametrization fails at large depth due to numerical issues.

## G.2 Experiments with Block Depth 2

Currently, our theory covers resnets with block depth 1, and our experiments confirm the theoretical findings. We conducted similar experiments for clock depth 2 (i.e. the residual block consists of 2 fully connected layers) to see whether the learning rate transfers with Depth-µP. The results are reported in Figure 21. The results show a significant shift in the learning rate which might indicate that as block depth increases, adjustments are needed to stabilize hyperparameters with depth.

## G.3 Other experiments

<!-- page 53 -->

<span id="page-52-0"></span>

|                     | ( , ) = (1/2, 1/2), step=0:1000 , log2(a)=-2.0 |         | ( , ) = (1/2, 1/2), step=37000:38000 , log2(a)=-2.0 |
|---------------------|------------------------------------------------|---------|-----------------------------------------------------|
| 0.650               | = 2 k                                          |         | L = 2 k , k =                                       |
| 0.625               |                                                |         |                                                     |
| 0.600               |                                                | LogLoss |                                                     |
| 0.575 LogLoss 0.550 |                                                |         |                                                     |
| 0.525               |                                                |         |                                                     |
| 0.500               |                                                |         |                                                     |
|                     | Log2( /1e-3)                                   |         |                                                     |

Figure 21: Same setup as Figure 10, with block depth 2 instead.

|                 | p= 0                | step=1000           | step=2000           | step=3000           | step=4000           |
|-----------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| LogLoss         | 000                 |                     |                     |                     |                     |
|                 |                     | ep=6000             | step=7000           | step=8000           | step=9000           |
|                 | =10000              | step=11000          | step=12000          | step=13000          | step=14000          |
| LogLoss LogLoss |                     |                     |                     |                     |                     |
| LogLoss         | =15000              | step=16000          | step=17000          | step=18000          | step=19000          |
|                 | e p=20000           | step=21000          | step=22000          | step=23000          | step=24000          |
| LogLoss         |                     |                     |                     | step=28000          |                     |
|                 | =25000              | step=26000          | step=27000          |                     | step=29000          |
| LogLoss LogLoss |                     | 100                 | 0 0                 | 3000                | step=34000          |
|                 | 0.0 2.5 Log( /1e-3) | 0.0 2.5 Log( /1e-3) | 0.0 2.5 Log( /1e-3) | 0.0 2.5 Log( /1e-3) | 0.0 2.5 Log( /1e-3) |

Figure 22: Same as fig. 10 (Up, Depth-µP) with multiple time slices.

<!-- page 54 -->

|                 | 0 | step=0          |    | step=1000            | step=2000            | step=3000            | step=4000            |
|-----------------|---|-----------------|----|----------------------|----------------------|----------------------|----------------------|
| LogLoss 0.6     |   |                 |    |                      |                      |                      |                      |
|                 |   | 0               |    | =6000                | ep=7000              | tep=8000             | step=9000            |
|                 |   | 0000            |    | step=11000           | step=12000           | step=13000           | step=14000           |
| LogLoss LogLoss |   |                 |    |                      |                      |                      |                      |
| LogLoss         |   | ep=15000        |    | step=16000           | step=17000           | step=18000           | step=19000           |
|                 |   | tep=20000       |    | step=21000           | step=22000           | step=23000           | step=24000           |
| LogLoss         |   |                 |    |                      |                      |                      |                      |
|                 |   | step=25000      |    | step=26000           | step=27000           | step=28000           | step=29000           |
| LogLoss LogLoss |   | 30000           |    | step=31000           | step=32000           | step=33000           | step=34000           |
|                 |   | Log( × L /1e-3) | 10 | 0 10 Log( × L /1e-3) | 0 10 Log( × L /1e-3) | 0 10 Log( × L /1e-3) | 0 10 Log( × L /1e-3) |

**Figure 23:** Same as fig. 10 (**Middle**, Standard Parametrization with  $\gamma = 1$ ) with multiple time slices.

<!-- page 55 -->

![](../../figures/TENSOR_PROGRAMS_VI_FEATURE_LEARNING_IN_INFINITE-DEPTH_NEURAL_NETWORKS/_page_54_Figure_213.jpeg)

Figure 24: Same as fig. 10 (**Bottom**, Standard Parametrization with no scaling,  $\alpha = 0, \gamma = 0$ ) with multiple time slices.

<!-- page 56 -->

|                   | step=0     | step=1000  | step=2000  | step=3000  | step=4000  |
|-------------------|------------|------------|------------|------------|------------|
| LogLoss 0 LogLoss | p=5000     | step=6000  | step=7000  | step=8000  | step=9000  |
|                   | step=10000 | step=11000 | step=12000 | step=13000 | step=14000 |
| LogLoss LogLoss   | step=15000 | step=16000 | step=17000 | step=18000 | step=19000 |
|                   | step=20000 | step=21000 | step=22000 | step=23000 | step=24000 |
| LogLoss LogLoss   | step=25000 | step=26000 | step=27000 | step=28000 | step=29000 |
| LogLoss           | step=30000 | step=31000 | step=32000 | step=33000 | step=34000 |
|                   | 5 0 Log(a) | 5 0 Log(a) | 0 Log(a)   | 5 0 Log(a) | 5 0 Log(a) |

Figure 25: Same as fig. 13 with multiple time slices.

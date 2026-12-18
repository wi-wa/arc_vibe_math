# Tensor programs, neural kernels and scaling limits

**Notation and limits.** Inputs, batches, training steps and computation graphs are fixed as width $n$ tends to infinity unless a depth limit is taken afterward. For a vector pair of length $n$, $\langle x,y\rangle_n=x^\top y/n$. Its limit is $E[Z^xZ^y]$ when the coordinate law applies. A multilayer perceptron (MLP) uses $x^0=\xi$, $h^\ell=W^\ell x^{\ell-1}$, $x^\ell=\phi(h^\ell)$, $f=W^{L+1}x^L$. Unless included explicitly, biases vanish. A stochastic gradient descent (SGD) step subtracts the learning rate times the current example's gradient. Limits of random initial outputs are distributional. Recursions sharing a limiting initial function use a common coupling.

## Gaussian processes

**Definitions.** A Gaussian process (GP) has jointly Gaussian values on every finite input list. A NETSOR program is a finite straight-line computation using independent Gaussian matrices, Gaussian input vectors, linear combinations, matrix–vector multiplication and coordinatewise nonlinearities. Input slices are iid across coordinates with a fixed joint law. An $n\times m$ matrix $W$ has entries $N(0,\sigma_W^2/m)$. Repeated occurrences denote the same matrix. NETSOR+ allows scalar parameters including empirical moments. A controlled function satisfies $|\phi(x)|\le\exp(C\|x\|^{2-\epsilon}+c)$ for some $C,c,\epsilon>0$.

**Definition, coordinate law.** Write $Z^x$ for a limiting coordinate. Use the input law, ordinary linear combinations and $Z^{\phi(x)}=\phi(Z^x)$. Without transposes, matrix products give centered jointly Gaussian variables with
$$
E[Z^{Wx}Z^{Vy}]=1_{W=V}\sigma_W^2 E[Z^xZ^y].
$$
They are jointly independent of the initial vector family. The activation transform is $V_\phi(\mu,K)=E[\phi(G)\phi(G)^\top]$ for $G\sim N(\mu,K)$.

**Gaussian coordinate theorem and readout law.** With controlled nonlinearities and controlled test $\psi$, the Gaussian variables $g^1,\ldots,g^k$ satisfy
$$
n^{-1}\sum_{i=1}^n\psi(g_i^1,\ldots,g_i^k)\longrightarrow E\psi(Z^{g^1},\ldots,Z^{g^k})\quad\text{almost surely}.
$$
For independent $v_i\sim N(0,\sigma_v^2)$, outputs $v^\top x^a/\sqrt n$ converge jointly in law to a GP of kernel $\sigma_v^2 E[Z^{x^a}Z^{x^b}]$.

**Proof outline.** Given previous products $WX=Y$, decompose the next as
$$
Wx=YX^+x+\widetilde W(I-XX^+)x,
$$
where $+$ denotes the Moore–Penrose inverse and $\widetilde W$ is fresh. Conditional Gaussian noise has variance $\sigma_W^2\|(I-XX^+)x\|^2/m$. Induct on instructions, reducing exact linear dependencies before inverting limiting Gram matrices. Gaussian integrability and a conditional strong law pass empirical tests to expectations. The readouts are conditionally Gaussian with converging covariance.

**Empirical parameters.** Assume initial scalars converge almost surely to constants and subsequent scalars are continuous functions of earlier scalars and coordinate averages. A map is parameter-controlled at $a$ if $\phi(\cdot,a)$ is controlled and $|\phi(x,b)-\phi(x,a)|\le H(x)\omega(\|b-a\|)$ near $a$ for controlled $H$ and $\omega(u)\to0$ as $u\downarrow0$. Assume these conditions at each limiting scalar and eventual equality of the ranks of the normalized input Gram matrices for each reused matrix with their limiting ranks. Scalar averages converge to their expectations and the same readout law holds.

**Proof outline.** Replace each empirical parameter by its deterministic limit. The controlled envelope times a modulus tending to zero bounds the replacement cost. Induct jointly on scalars and vectors.

**Kernel identities.** For a dense layer with shared bias variance $\sigma_b^2$, $K_{\rm next}=\sigma_w^2 V_\phi(0,K)+\sigma_b^2\mathbf1\mathbf1^\top$. For convolution, sum the transformed covariance at equally shifted locations with the variance of each filter offset. Recurrent calls use cross-time covariances. A deterministic spatial or token mixing matrix $A$ gives $AKA^\top$. A residual sum $x+y$ has kernel $K_{xx}+K_{xy}+K_{yx}+K_{yy}$. Normalization divides centered covariances by the product of limiting standard deviations wherever nonzero.

**Proof.** Expand products, pairing only equal matrix labels. The resulting recursions apply to finite unrollings, gated cells, convolution, pooling, skip connections, attention with convergent logits and normalization with admissible scalar statistics.

## Neural tangent kernels at initialization

**Definitions.** The neural tangent kernel (NTK) of a scalar output is $\Theta_n(a,b)=\sum_p\partial_pf(a)\partial_pf(b)$ over trainable coordinates. NETSOR$^\top$ permits transposes. A backpropagation-like (BP-like) program distinguishes centered Gaussian readout inputs independent of all other inputs. Forward matrix arguments ignore these inputs. Transposed arguments are odd under their simultaneous negation.

**Gradient independence theorem.** For BP-like programs with polynomially bounded nonlinearities and tests, the empirical coordinate law holds treating each transposed orientation as an independent matrix in the limit calculation. The NTK converges almost surely to a deterministic kernel for representable networks with polynomially bounded activations and derivatives. A sufficient check for ordinary backpropagation is an independent centered readout unused inside the network.

**Proof outline.** Conditioning on $WX=Y,W^\top U=V$ leaves independent Gaussian innovations projected off both spans. The additional limiting coefficients coupling the orientations are expectations of odd functions of the readout and vanish. A strong law for weakly correlated Gaussian coordinates handles the remaining projections. Apply the coordinate law to gradient inner products.

**Shared-parameter formula.** If $W=\sigma w/\sqrt m$ is used at calls $c$, with incoming vectors $x_c$ and adjoints $d_c=\partial f/\partial(Wx_c)$, then
$$
\Theta_w(a,b)=\frac{\sigma^2}{m}\sum_{c,c'}\langle d_c(a),d_{c'}(b)\rangle\langle x_c(a),x_{c'}(b)\rangle.
$$

**Proof.** The gradient is $\sigma\sum_c d_c x_c^\top/\sqrt m$. Expand its Frobenius inner product. Distinct trained matrices contribute additively. In an untied dense network this gives $\Theta_{\ell+1}=K_{\ell+1}+\sigma_w^2 E[\phi'(G_a)\phi'(G_b)]\odot\Theta_\ell$ in matrix notation with entrywise derivative expectations and all corresponding weights and biases trained. Tying retains all cross-call terms.

**Unequal widths.** Moment parameters and distinct width classes are allowed under the parameter regularity, rank stability and positive limiting aspect ratios defined above. A transpose with original input width $m$ and output width $n$ carries variance multiplier $\sigma^2n/m$.

**Proof.** Sum $n$ terms of variance $\sigma^2/m$ in the reversed orientation. The same conditioning induction holds separately in each dimension class. Outside the BP-like hypotheses the reverse-product correction may survive.

## NTK training dynamics

**Kernel training theorem.** For fixed depth and time, take a representable forward program with polynomially bounded activation derivatives, NTK scaling $W=w/\sqrt n$, input $U=u/\sqrt d$ for dimension $d$, output $V=v/\sqrt n$, and independent standard Gaussian entries in $w,u,v$ at initialization. The kernel includes precisely the trained coordinates. Single-example SGD may train the input and readout as well as hidden matrices. The scalar-output special case with a final Gaussian embedding, fixed input, readout and biases, and no simultaneous forward use of a matrix and its transpose uses only the hidden-matrix terms. For differentiable losses with continuous prediction derivative the limiting update is
$$
f_{t+1}(x)=f_t(x)-\eta\Theta_\infty(x,x_t)\mathcal L_t'(f_t(x_t)).
$$
The initial function has the Gaussian readout law. The limiting kernel is the initialization NTK of the trained parameters.

**Proof outline.** Unroll SGD into a transpose program with empirical scalars. Each update is a sum of rank-one terms from past inputs and adjoints. Track the rescaled feature differences jointly with the original forward and backward variables. Propagating one difference through a nonlinearity contributes its first derivative. Propagating through a reused matrix adds the reverse-product correction. Summing all paths gives precisely the shared-gradient inner product. Higher-order output remainders vanish at each fixed step. Induction yields the recurrence.

**Corollary for the kernel recurrence.** For full-batch squared loss $\frac12\|f(X)-y\|^2$, the limiting residual is $(I-\eta\Theta_\infty(X,X))^t(f_0(X)-y)$.

**Proof.** Subtract $y$ and iterate the linear update.

## Neural matrix laws

**General transpose rule.** In equal widths, write $Z^{Wx}=\widehat Z^{Wx}+\dot Z^{Wx}$. The hatted family follows the Gaussian matrix covariance rule with opposite orientations separated. For earlier reverse products $W^\top y_j$,
$$
\dot Z^{Wx}=\sigma_W^2\sum_j Z^{y_j} E[\partial_{\widehat Z^{W^\top y_j}}Z^x].
$$
The derivatives are with respect to the Gaussian coordinates of the represented function. For singular or nonsmooth cases use Gaussian regression. With $C_{ij}=E[Z^{y_i}Z^{y_j}]$ and $b_i=E[\widehat Z^{W^\top y_i}Z^x]$, the coefficient vector is $C^+b$.

**Transpose and rank stability theorems.** For independent Gaussian matrices with variance inversely proportional to input width and iid jointly Gaussian input slices, polynomially bounded maps and tests obey the empirical coordinate law with this corrected coordinate law. A fixed finite set of distinct coordinate slices converges in law to independent copies. A deterministic linear relation among limiting variables holds exactly among program vectors almost surely for all sufficiently large widths. For linearly bounded maps and quadratically bounded tests the empirical result also holds after averaging a subset of initial vectors conditionally on the other inputs and matrices.

**Proof outline.** Given previously observed products $WX=Y$ and $W^\top U=V$ with $U^\top Y=V^\top X$, the conditional Gaussian matrix has representation
$$
YX^++(U^+)^\top V^\top(I-XX^+)+(I-UU^+)\widetilde W(I-XX^+).
$$
The second term supplies the regression correction. Gaussian integration by parts gives the derivative version. Hermite expansion bounds high moments of centered empirical averages when the sum of squared off-diagonal correlations is bounded. Apply Borel–Cantelli. In the zero-innovation case reduce to an exact earlier linear combination. Joint induction stabilizes ranks and pseudoinverses. Uniform integrability gives the conditional version.

**Moment-augmented convergence.** For pseudo-Lipschitz maps and tests,
$$
|\phi(x)-\phi(y)|\le C(1+\|x\|^p+\|y\|^p)\|x-y\|,
$$
the moment-augmented law holds without a separate rank-stability assumption. Apply the same width-ratio correction for rectangular matrices.

**Proof outline.** Couple the program to one with deterministic limiting scalars, controlling normalized differences by moment bounds and operator norms. Apply the unaugmented theorem and propagate error across finitely many instructions.

**Definitions.** A matrix family is centered by subtracting its limiting normalized trace times the identity. Families are asymptotically free if the normalized trace of every product of centered matrix polynomials from successively different families tends to zero. Write $\mu_A$ for the empirical eigenvalue law of a symmetric matrix. The square Marchenko–Pastur law $\mathrm{MP}_1$ has density $\sqrt{(4-x)/x}/(2\pi)$ on $(0,4)$. For free positive operators $A,B$ with laws $\mu,\nu$, $\mu\boxtimes\nu$ is the law of $A^{1/2}BA^{1/2}$.

**Semicircle law, freeness and Jacobian spectrum.** For iid $W_{ij}\sim N(0,1/(2n))$, the empirical spectrum of $W+W^\top$ tends almost surely to density $\sqrt{4-x^2}_+/(2\pi)$. The matrix families $\{W,W^\top\}$ for distinct independent initial matrices and the single family of all bounded coordinatewise program diagonals are asymptotically free. For the unit-variance-normalized square MLP with bounded weak derivative and $J=\partial h^L/\partial h^1$, the squared singular-value law is
$$
\mu_{J^\top J}\ \longrightarrow\ \mathrm{MP}_1^{\boxtimes(L-1)}\boxtimes\mathop{\boxtimes}_{\ell=1}^{L-1}\operatorname{Law}(\phi'(Z^{h^\ell})^2).
$$

**Proof outline.** Test normalized traces with an independent Gaussian vector. Applying the transpose law to successive matrix words gives the noncrossing recurrence, hence zero odd and Catalan even semicircle moments. Alternating centered products from distinct families have zero limiting trace. Factor the Jacobian into independent weight matrices and derivative diagonals and apply multiplicative free convolution to the positive squared factors. Each derivative diagonal occurs twice in $J^\top J$, hence the squared derivative law. For $\phi(x)=cx$, each layer multiplies squared singular values by $c^2$, fixing the convention used here.

## Feature learning at infinite width

**Definition.** For $L$ hidden layers and output $o=L+1$, let $W^\ell=n^{-a_\ell}w^\ell$, $w^\ell_{ij}\sim N(0,n^{-2b_\ell})$, with SGD step $\eta n^{-c}$ on $w$. Write $s=a_o+b_o$ and
$$
r=\min(s,2a_o+c)+c-1+\min_{\ell\le L}(2a_\ell+1_{\ell=1}).
$$
Stability requires order-one hidden signals initially, bounded logits and bounded changes at fixed times. Nontriviality means some training routine changes the limiting output. Feature learning means nonvanishing normalized feature change. Feature-kernel evolution means change of a normalized Gram entry.

**Stability and dynamical dichotomy.** For the bias-free scalar-output MLP with fixed input dimension, differentiable losses with continuous prediction derivatives and activation $\tanh$ or $\phi_\sigma(x)=\frac12\int_{-\infty}^x(1+\operatorname{erf}(u/\sigma))du$ for sufficiently small $\sigma>0$, stability is equivalent to
$$
a_1+b_1=0,\quad a_\ell+b_\ell=1/2\ (2\le\ell\le L),\quad s\ge1/2,\quad r\ge0,\quad 2a_o+c\ge1,\quad s+r\ge1.
$$
A stable parametrization is nontrivial iff at least one of the last two inequalities is tight. For stable nontrivial parametrizations, $r=0$ iff features learn iff the feature kernel evolves. For $r>0$ training follows a fixed positive-semidefinite kernel.

**Proof outline.** Forward variance gives the first three conditions. The effective change of $W^\ell$ is $-\eta n^{-2a_\ell-c}\nabla_{W^\ell}\mathcal L$. Backpropagate the larger of the initial and updated output-weight scales. Summing over incoming hidden coordinates gives the exponent $r$. The logit change splits into a readout update of scale $n^{1-2a_o-c}$ and a correlated feature update of scale $n^{1-s-r}$. The master theorem controls each term for fixed time. Nondegenerate routines witness necessity and prevent cancellation. For $r>0$ the first-order terms survive with fixed features. For $r=0$ a finite update alters a Gram entry.

**Standard and uniform scaling.** Standard parametrization requires SGD rate $O(n^{-1})$ for bounded limiting logit second moment at each fixed step for every training routine and cannot learn limiting features. The uniform family with maximal readout initialization and update has $0\le r\le1/2$,
$$
a_\ell=r-\tfrac12 1_{\ell=1}\ (\ell\le L),\quad a_o=1/2,\quad b_\ell=1/2-r,\quad c=0.
$$
The endpoints are maximal update ($\mu$P) and NTK parametrization.

**Proof.** In standard coordinates $a_\ell=0$, so $c\ge1$ and $r>0$. Equating hidden update exponents and saturating the two output bounds determines the uniform family up to rescaling of trainable variables.

**Maximal-update dynamics.** For a one-hidden-layer scalar-input $\mu$P network with unit rate, limiting neuron variables $U,V$ (effective first weight and width-scaled readout) obey
$$
f_t(x)=E[V_t\phi(U_tx)],\quad \chi_t=\mathcal L_t'(f_t(x_t)),
$$
$$
V_{t+1}=V_t-\chi_t\phi(U_tx_t),\qquad U_{t+1}=U_t-\chi_tV_t\phi'(U_tx_t)x_t.
$$
For linear activation write $U_t=A_tU_0+B_tV_0$, $V_t=C_tU_0+D_tV_0$. With independent standard normal initials the coefficient matrix starts at identity and its rows each subtract $\chi_tx_t$ times the other old row. Then $f_t(x)=(A_tC_t+B_tD_t)x$.

**Proof.** Differentiate the empirical mean and apply the coordinate law at successive steps. For two hidden layers decompose each matrix into its initial operator and its accumulated rank-one updates. Apply the transpose rule to the initial operator at every reuse. Partial backward decoupling removes the corresponding reverse-product terms. The coupled equations retain them.

**Transfer after pretraining.** In a stable fixed-kernel regime, fixed-time pretraining followed by discarding the readout and attaching a freshly initialized extension with stable exponents matching those of the retained layers has the same limiting downstream predictions as skipping pretraining, both when fine-tuning the entire model and when freezing the retained body for a fixed number of steps.

**Proof outline.** The body changes by vanishing normalized amounts. Couple the new weights and apply stability of the downstream program at every fixed step.

## Adaptive optimization

**Definition.** Keep $a_\ell,b_\ell$ and replace SGD by
$$
w^\ell_{t+1}=w^\ell_t-\eta n^{-c_\ell}Q_t^\ell(n^{d_\ell}g_0^\ell,\ldots,n^{d_\ell}g_t^\ell),\quad g_s^\ell=\nabla_{w^\ell}\mathcal L_s.
$$
$Q$ acts entrywise, is memoryless if only the current gradient matters, and stationary in the memoryless case if independent of layer and time. Faithfulness requires order-one optimizer inputs. For example SGD takes $Q_t(g_{0:t})=g_t$, while a bias-corrected Adam map uses $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$ and $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$, initialized at zero before step zero, with $Q_t=(m_t/(1-\beta_1^{t+1}))/(\sqrt{v_t/(1-\beta_2^{t+1})}+\epsilon)$ for $0\le\beta_1,\beta_2<1$, $\epsilon>0$. For any layer the change $(a,b,c,d)\mapsto(a+u,b-u,c-u,d+u)$ preserves all outputs.

**Proof.** Multiply the trainable variable by $n^u$. The effective weight is fixed, the gradient is divided by $n^u$, and the update is multiplied by $n^u$.

**Outer average theorem.** The outer nonlinear instruction applies a function to several indexed coordinate tuples and averages over auxiliary indices. Its limit integrates independent auxiliary coordinate copies, retaining the distinguished coordinate. Normalize initial vector entries to independent standard Gaussians and initial scalars to almost sure limit zero. Scalars converge almost surely for Gaussian matrices of entry variance $1/n$ with pseudo-Lipschitz outer maps. The smooth alternative requires polynomially bounded derivatives of all orders, independent centered entries of variance $1/n$ with absolute moments of order $k$ bounded by $C_kn^{-k/2}$ and uniformly bounded moments of every order for the initial scalars. This alternative also gives convergence in every finite $L^p$. If initial scalar errors are $\widetilde O(n^{-1/2})$, meaning $n^{1/2-\epsilon}$ times each error tends almost surely to zero for every $\epsilon>0$, the same rate holds for output scalar errors.

**Proof outline.** Separate repeated-index tuples from distinct tuples. Ordered Baranyai partitions group the latter into disjoint coordinate sets. Moment estimates, Gaussian conditioning and polynomial approximation propagate convergence through the outer average. Smooth replacement controls the non-Gaussian case. For arbitrary almost surely convergent initial scalars the extension additionally uses uniform local equicontinuity in those scalars.

**Neural tangent operator.** The neural tangent parametrization has $(a,b,c,d)$ equal to $(0,0,1/2,1/2)$ at input, $(1/2,0,1,1)$ internally and $(1/2,0,1/2,1/2)$ at output. The limiting update is a fixed neural tangent operator applied to loss-gradient history. In normalized coordinates with one gradient factorization $G_s=D_s\otimes X_s$ per layer, its contribution on query $x$ is
$$
-\eta E[D(x)X(x)\,Q_t(\chi_0G_0,\ldots,\chi_tG_t)].
$$
Here $D,X$ are the limiting backward and incoming coordinates at initialization on the corresponding examples. Sum all gradient contributions for a shared parameter before applying $Q$. Linear current-gradient $Q$ recovers the NTK.

**Proof outline.** Freeze limiting forward and adjoint features in the tangent regime. Expand the prediction increment as the gradient paired with the update. The outer average evaluates its limit. For memoryful rules keep each time variable. With decoupled decay $w_{t+1}=(1-\lambda)w_t-u_t$, substitute $w_t=(1-\lambda)^tw_0-\sum_{j<t}(1-\lambda)^{t-1-j}u_j$ in both forward and adjoint passes. This retains the time dependence of the initial contribution.

**Adaptive maximal updates.** In $\mu$P the input, hidden and output tuples are $(0,0,0,1)$, $(0,1/2,1,1)$ and $(1,0,0,1)$. Limiting features evolve. In the single-hidden-layer recursion replace each gradient factor by $Q_t$ on its full scaled history. In deep networks a hidden update acts on a new incoming coordinate $X$ by
$$
X\longmapsto-\eta E_{\rm in}[Q_t(G_0,\ldots,G_t)X],
$$
where the normalized gradients retain the output coordinate and average over incoming coordinates. The transpose averages in the opposite direction.

**Proof outline.** Write each current matrix as its initial operator plus the sum of previous updates. Apply the corrected Gaussian rule to the former and the outer nonlinear rule to the latter. Forward evaluation, adjoint evaluation and the update then form a finite recursion. This also gives the general representable architecture rules with tied calls and memory.

**Faithful adaptive scaling.** Assume $\phi,\phi'$ are nonnegative pseudo-Lipschitz maps, $\phi(x)>0$ for $x>0$, and $u^\delta\phi(x/u)\to\max(x,0)^\delta$ uniformly in $x$ as $u\downarrow0$ for some $\delta>0$. Assume pseudo-Lipschitz update maps and sign-preserving first updates. Define $r_\ell=a_\ell+c_\ell-1_{\ell>1}$ and $r=\min_{\ell\le L}r_\ell$. Stable faithful initialization requires $a_1+b_1=0$, $a_\ell+b_\ell=1/2$ for $2\le\ell\le L$, $s=a_o+b_o\ge1/2$ and $d_\ell=a_\ell+s$ for hidden layers, $d_o=a_o$. Continued stability and faithfulness are equivalent to
$$
r_\ell\ge0\ (\ell\le o),\quad s+r\ge1,\quad b_o\le c_o.
$$
Nontriviality requires and suffices that $a_o+c_o=1$ or $s+r=1$. Within the nontrivial class $r=0$ characterizes feature and feature-kernel evolution, $r>0$ the operator regime.

**Proof outline.** The initial gradient exponents determine $d$. An order-one processed gradient changes an effective coordinate by $n^{-a_\ell-c_\ell}$. Summing over a width index gives $r_\ell$. The output-weight constraint preserves the backward scale. Apply the outer master theorem to propagate these estimates. Positivity and sign preservation yield nonzero witnesses on the active faces.

## Hyperparameter transfer

**Definition, direct-weight $\mu$P.** For fan-in $i$ and fan-out $o$ with fixed width-independent multipliers, the scaling rules are

| Parameter | Initial variance | SGD rate | Adam rate |
|---|---:|---:|---:|
| Input and biases | $1/i$ | $o$ | $1$ |
| Hidden | $1/i$ | $1$ | $1/i$ |
| Output | $1/i^2$ | $1/i$ | $1/i$ |

Bias fan-in is one. A Transformer uses attention logits $q^\top k/d$ at head dimension $d$. Equivalent parameter-multiplier forms move width factors between the variable, the forward pass and the optimizer. For $W=\lambda w$ the effective SGD step has factor $\lambda^2$ and an exactly scale-invariant adaptive update has factor $\lambda$ for $\lambda>0$.

**Proof of scaling.** Independent initialization sums $i$ variances. A readout of size $1/i$ per coordinate can sum coherently after learning. Hidden and output updates sum over $i$ terms, while inputs have fixed fan-in. SGD carries the backward width factor and a normalized adaptive step cancels it. The chain rule gives the multiplier identities. Correlated learned query and key components can contribute order $d$ before attention normalization.

**Definition, $\mu$Transfer.** Fix base shapes and which dimensions grow. Tune width-independent initialization, update and forward multipliers on a smaller proxy, retaining them while recomputing the prescribed width factors for the target. Shared embedding/readout weights require the compatible forward multiplier. Coordinate checks compare activation and update scales at fixed steps across widths.

**Empirical transfer claim.** With $\mu$P, tuned learning-rate and initialization multipliers can remain near-optimal as width increases in MLPs and Transformers. Transfer across depth, batch size, training duration and sequence length was also observed in Transformer experiments. The width scaling argument gives no general optimum-preservation theorem for those changes or for dropout and weight decay.

## Feature learning at infinite depth

**Definitions.** Take width $n\to\infty$ first, then residual depth $L\to\infty$, at fixed training time. With $\mathrm{MS}(z)=z-\mathbf1\mathbf1^\top z/n$,
$$
x^0=U\xi,\quad h^\ell=W^\ell x^{\ell-1},\quad x^\ell=x^{\ell-1}+L^{-\alpha}\mathrm{MS}(\phi(h^\ell)),\quad f=V^\top x^L.
$$
Use widthwise $\mu$P and $W_{ij}^\ell\sim N(0,1/n)$. The hidden update is $-\eta n^{-1}L^{-\gamma}Q_t(nL^\delta g_0,\ldots,nL^\delta g_t)$ with optimizer inputs normalized to order one. Depth faithfulness means $h^\ell=\Theta(1)$. Feature diversity exponent $\kappa$ is the largest value for which normalized changes between depth fractions $\lambda$ and $\lambda+\epsilon$ are $\Omega(\epsilon^{1-\kappa})$ in the order $n\to\infty$, $L\to\infty$, $\epsilon\downarrow0$, with layer fractions $\lambda,\lambda+\epsilon$ and norm divided by $\sqrt n$. Redundancy means $\kappa=0$.

**Linear residual limit.** For scalar inputs, take $\phi(x)=x$ without centering, $\alpha=\gamma=1/2$, frozen $U,V$ with independent standard normal coordinates for $U,nV$, and unit SGD step on each hidden $W^\ell$. At fixed time horizon, after width and then depth tend to infinity, the final-layer coordinates form a centered Gaussian process over training times.

**Covariance recursion.** Let $X_t^\ell$ denote a forward coordinate and $D_t^\ell$ the coordinate of $n\nabla_{x^\ell}\mathcal L_t$. Write $A^\ell$ for the initial Gaussian matrix action computed with the transpose rule and $U_*,V_*$ for the initial coordinates of $U,nV$. For each $t$, start with $X_t^0=\xi_t U_*$ and apply
$$
X_t^\ell=X_t^{\ell-1}+L^{-1/2}A^\ell X_t^{\ell-1}-L^{-1}\sum_{s<t}D_s^\ell E[X_s^{\ell-1}X_t^{\ell-1}].
$$
Set $f_t=E[V_*X_t^L]$, $D_t^L=\mathcal L_t'(f_t)V_*$. In reverse order use
$$
D_t^{\ell-1}=D_t^\ell+L^{-1/2}(A^\ell)^\top D_t^\ell-L^{-1}\sum_{s<t}X_s^{\ell-1} E[D_s^\ell D_t^\ell].
$$
The limiting covariance at times $t,s$ is $\lim_{L\to\infty}E[X_t^LX_s^L]$. At dyadic depths the covariances and coefficients of earlier Gaussian innovations at fixed depth fractions are Cauchy.

**Proof outline.** At fixed depth express the forward and backward linear features as combinations of Gaussian innovations and past updates. Orthogonality between the independent innovation groups reduces their second moments to covariance and response recursions. Compare adjacent dyadic meshes, controlling accumulated increments by induction over training time. The Cauchy limits determine the finite-dimensional Gaussian laws. At initialization the scalar variance recursion for a unit linear branch is $q_\ell=(1+1/L)q_{\ell-1}$, hence $q_{\lfloor pL\rfloor}\to e^pq_0$.

**Depth classification, proved for linear networks and heuristic in general.** With faithful optimizer scaling, initialization stability requires and suffices $\alpha\ge1/2$. Training stability requires $\alpha+\gamma\ge1$ and nontrivial stable residual training has $\alpha+\gamma=1$. Training faithfulness then requires $\alpha\le1$. For $1/2<\alpha\le1$ the limit is redundant. Depth-$\mu$P, $\alpha=\gamma=1/2$, uniquely attains maximal diversity $\kappa=1/2$ subject to stability, faithfulness, nontriviality and feature learning in this family. Layerwise linearization holds for $1/2\le\alpha<1$.

**Proof outline for the linear case.** Independent residual increments accumulate variance at order $L^{1-2\alpha}$. Coherent updates accumulate at order $L^{1-\alpha-\gamma}$. At equality a single weight change scales as $L^{\alpha-1}$, vanishing exactly below one. At $\alpha=1/2$ a fraction $\epsilon$ of the layers retains fluctuations of order $\sqrt\epsilon$. Above it only the smooth order-$\epsilon$ drift remains. Linearization of individual layers still permits a nonlinear dependence on the full parameter trajectory.

**Claims on nonlinear blocks.** Mean subtraction removes the coherent mean term of order $L^{1-\alpha}$. Placing the activation before the random weight can give adjacent blocks similar gradients. For multi-layer branches the square-root branch and update scalings have a proposed limit but force within-block linearization for stable, faithful, nontrivial training with homogeneous two-layer branches. The single-layer optimality claim does not extend to arbitrary block depth.

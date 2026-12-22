# STATEMENT

**Theorem 51.** Fix any number $d\ge1$ of hidden layers, any nonnegative number $n$ of updates, and any dyadic $0<p<1$, all independent of width. Use the depth-$d$ network of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]] with separate iid Gaussian matrices and readout. Use [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|the sign experiment]] with reveal probability $p$. Draw a single mask and its signs before training, then take $n$ conditionally independent examples. Test the resulting weights on the reference, matched and independent laws. At step $j$ take a fresh $T^j$ from the same hidden environment, and update **all** parameters simultaneously at unit rate on
$$
 \tfrac12(S_w(T^j)-1)^2,\qquad
 h_0=x,\quad h_l=(A_l h_{l-1}/\sqrt N)_+,\quad S_w(x)=a^\top h_d/\sqrt N .
$$
Use $\max(t,0)$ in that order, the derivative zero on a tie, [[GRADIENT_ARCHITECTURE]] arithmetic and the final [[LOOP_PROGRAM]] clamp, with no output clamp in the loss. The architecture is regular both in the ordinary experiment and under the joint moment and noise conditions of the three tests.

For every fixed order $k\ge0$, a common weights-only record of $O_{d,n,k,p}(N^2\log(N+1))$ bits attains
$$
 a_e=\widetilde O(V_e N^{-k-1})
$$
on each test, with $V_e$ converging to a strictly positive constant. The cost $c+s+d_{\rm dec}$ including printing is $\widetilde O(N^2)$ at $k=0$ and, for $k\ge1$, either of
$$
 \widetilde O(N^{\,2+\lceil k/2\rceil}),\qquad
 \widetilde O_\delta(N^{\,9/4+\lfloor(k-1)/2\rfloor+\delta})
 \quad(\delta>0).
$$
At depth one $k=1$ also costs $\widetilde O(N^2)$. One constant in the order condition works for all three tests. Withholding the disclosure leaves positive limiting lower bounds on both nonreference risks, even with unbounded computation, the training tapes and initialization.

**Decoder budget.** The same displayed bounds hold for $d_{\rm dec}$ alone. Compilation takes $\widetilde O(N^2)$, with the public calculations and contractions after disclosure. Thus the theorem gives total-budget transfer at every order and a short decoder at $k=0$ and also at $k=1$ for depth one. The case $n=0$ is an initialization control.

# PROOF

The estimator applies the initialization calculation directly to the trained weights. The proof must transport a high-probability error bound through the updates. The training examples are independent only after conditioning on the hidden description, and the residuals depend on the entire trajectory. We first freeze the scalar residuals. Part A compares one averaged update to initialization. Part B controls the actual residuals and the training gates. Part C gives the estimator, the work bounds and the cost of withholding the environment.

Equation and subsection numbers are local to each part.

For ordinary training on independent examples, the same work and accuracy conclusions hold on the reference test. Set the latent and disclosed descriptions to the all-free symbol throughout. The proof uses this description explicitly, including in the initialization calculation. The strict disclosure and storage conclusions concern $0<p<1$.

## A. An averaged update

All matrices here are unscaled. Dimension $d\ge1$ counts hidden layers and is fixed. Write $P$ for independent standard normals on $w=(A_1,\ldots,A_d,a)$, with $A_l$ square of side $N$ and $a$ a column of length $N$. Use the product Euclidean norm (Frobenius on matrices), denoted by $\|\cdot\|$, and $\|\cdot\|_{\rm op}$ for a matrix operator norm. Set $L=1+\ln N$.

### 1. Notation and statement

For a real input $x$, use
$$
 q_1=x/\sqrt N,\qquad z_l=A_l q_l,\qquad q_{l+1}=(z_l)_+/\sqrt N,\qquad
 S_w(x)=a^\top q_{d+1}.
$$
Let $D_l=\operatorname{diag}(\mathbf1_{z_l>0})$ and put
$$
 b_d=D_d a/\sqrt N,\qquad b_l=D_l A_{l+1}^\top b_{l+1}/\sqrt N .
$$
Thus $b_l$ is the derivative with respect to $z_l$ and
$$
 g_x(w)=\nabla S_w(x)=((b_l q_l^\top)_{1\le l\le d},q_{d+1}).
$$
The frozen step is $F_{r,x}(w)=w-rg_x(w)$ for a deterministic $r$. Freezing the scalar leaves all its input-dependent gates and backpropagation intact.

Use the restriction $\mathcal E(w,x)$
* $\|x\|,\|a\|,\|A_l\|_{\rm op}\le 20\sqrt N$ for all layers,
* no $z_l$ has a zero entry and each has at most $N^{7/8}$ entries in $[-N^{-1/4},N^{-1/4}]$.

For a fixed sign description $y$ (including the all-free description), let $Q_y$ have independent normal or prescribed signed half-normal coordinates. Define the sub-Markov kernel
$$
 K_{r,y}f(w)=\int \mathbf1_{\mathcal E(w,x)} f(F_{r,x}(w))\,dQ_y(x).
$$

**Averaged comparison.** For every fixed $H<\infty$ and all sufficiently large $N$, uniformly in $y$ and $|r|\le H\sqrt L$,
$$
 P K_{r,y}\ll P,\qquad
 \int\left(\frac{d(P K_{r,y})}{dP}\right)^2dP
 \ \le\ C\exp(Cr^2)+e^{-cN}. \tag{1}
$$
Constants in the proof may depend on $d$. The size threshold can depend on $H$. In particular the displayed second moment is polynomial at this residual scale. At $d=1$ the single-row comparison of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]], §1, also suffices. At higher depth rows of an updated layer need not be conditionally independent across the entire network.

The proof first bounds the number of branches crudely. Its main step replaces a pair of preimages of the same output by one network that reproduces both forward passes. This avoids a separate first-order boundary loss at each gate.

### 2. Bounds on one branch

On any fixed larger operator-norm box of the same scale, with $\|x\|\le20\sqrt N$, all $\|q_l\|,\|b_l\|,\|g_x\|$ are bounded by constants and $|S_w(x)|\le C\sqrt N$. These estimates hold for the polynomial obtained by fixing any zero-one diagonal gate matrices throughout, even where they are not the actual gates. In fixed gates a differential of norm one in $w$ changes each $q_l,b_l$ by at most $C/\sqrt N$ in differential norm. This follows by the product rule in the recursions, since each weight occurs there divided by $\sqrt N$. Consequently
$$
 \|Dg_x\|_{\rm op}\le C/\sqrt N,\qquad
 \operatorname{rank}Dg_x\le C N,\qquad
 \operatorname{tr}Dg_x=0. \tag{2}
$$
The differential factors through the list of differentials of $q_l,b_l$. With the gates fixed the score is linear in each weight block separately, giving zero diagonal blocks of its Hessian. Without fixing gates the true $q_l$ are $C/\sqrt N$-Lipschitz on the box by nonexpansiveness, the $z_l$ and the score are $C$-Lipschitz.

The fixed-branch formula for $F_{r,x}$ is injective on the convex box, since $|r| C/\sqrt N<1/2$. Its Jacobian determinant and reciprocal are bounded by $\exp(Cr^2)$. Indeed for a linear operator $B$ of rank at most $C N$ and norm at most $1/2$,
$$
 \big|\log|\det(I-B)|+\operatorname{tr}B\big|
 \le C' N\|B\|_{\rm op}^2, \tag{3}
$$
by summing the logarithm series over its nonzero eigenvalues. Apply (2). All these statements extend to a slightly larger open box, so usual change of variables can be used on measurable restricted pieces.

Let $\phi$ denote the full initialization density. At a preimage $w$ of $v=F_{r,x}(w)$,
$$
 \log\frac{\phi(w)}{\phi(v)}
 =-r(d+1)S_w(x)+\tfrac12 r^2\|g_x(w)\|^2, \tag{4}
$$
since $\langle w,g_x(w)\rangle=(d+1)S_w(x)$ by multilinearity. For fixed $x$ the restricted pushforward has density $L_x(v)$ relative to $P$, a sum over preimages of this ratio divided by the absolute Jacobian. Values on null sets are immaterial.

Each contributing $w$ is within $C|r|$ of $v$. Its gates in each layer differ from the signs computed at $v$ in at most $N^{7/8}+Cr^2 N^{1/2}$ positions. Outside the small strip at $w$, each change costs at least $N^{-1/2}$ in squared preactivation displacement, and that displacement summed over a layer is $O(r^2)$. Hence there are $\exp(o(N))$ choices for the joint gate pattern, by summing binomial coefficients at fixed depth. By injectivity each gives at most one preimage. Together with (4) this gives
$$
 0\le L_x(v)\le \exp(o(N)) \tag{5}
$$
uniformly, including when the restriction is empty. This bound is used only against exponentially unlikely pairs.

### 3. Which pairs need comparison

By Tonelli the left side of (1) is $\mathbb E_{x_1,x_2}\int L_{x_1}(v)L_{x_2}(v)\,dP(v)$ with independent inputs **conditional on the same $y$**. In this integral the benchmark $v$ is independent of the pair. Write $q_{il}(v)$ for its forward directions on $x_i$. Except on a set of joint probability $\le C e^{-cN}$, all two-column Gram matrices
$$
 [q_{1l}(v),q_{2l}(v)]^\top [q_{1l}(v),q_{2l}(v)]\qquad (1\le l\le d+1)
$$
have eigenvalues in a fixed compact subinterval of $(0,\infty)$. At input the population diagonal is one, and the off-diagonal is $(2/\pi)\#\{j:J_j=1\}/N\le2/\pi$. Squares and products have a uniform exponential moment near zero by $2|xy|\le x^2+y^2$, and sites are independent. Centered log moment generating functions are bounded by $Ct^2$ for small $t$ by Taylor expansion, giving exponential fixed-deviation bounds. At each next layer the row pairs conditional on the past are independent Gaussian pairs with the preceding Gram as covariance. The map
$$
 \mathcal K(G)=\mathbb E_{Z\sim\mathcal N(0,G)}[Z_+ Z_+^\top]
$$
is continuous and positive definite on positive definite matrices, by the open orthants with just one positive coordinate. Compactness and the same exponential estimates give the assertion inductively. The exceptional contribution to (1) is $\le e^{-c'N}$ by (5).

At every remaining contributing pair let $w_i$ be a preimage for $x_i$ with common output $v$. In what follows $q_{il}, b_{il}, D_{il}$ are computed at $w_i,x_i$. Since $\|w_i-v\|\le C|r|$, the normalized directions differ from the benchmark by at most $C|r|/\sqrt N$. Thus the matrices
$$
 Q_l=[q_{1l},q_{2l}],\qquad [u_{1l},u_{2l}]=Q_l(Q_l^\top Q_l)^{-1}
$$
have bounded norms and $u_{il}^\top q_{jl}=\mathbf1_{i=j}$. Only $1\le l\le d$ is needed here.

### 4. A common network for both preimages

Define a new weight tuple $C$ with readout $a_C=a_v$ and matrices
$$
 C_l=v_l+r U_l,\qquad
 U_l=\sum_{i=1}^2 b_{il}\|q_{il}\|^2 u_{il}^\top . \tag{6}
$$
Here $v_l$ denotes the layer matrix of $v$. Constants in inequalities will also be denoted by $C_*$ or by implicit bounds. We have $C_l q_{il}=v_l q_{il}+r b_{il}\|q_{il}\|^2=(w_i)_l q_{il}$. Induction from the inputs shows that $C$ reproduces every preactivation and gate of each of the two respective preimages. In particular its actual forward directions are the $q_{il}$. Both $C$ and $w_i$ differ from $v$ by $O(|r|)$ in product Euclidean norm.

The map from a contributing triple $(v,w_1,w_2)$ to $C$ is injective, including across choices of preimages. Given $C$ and the two inputs, run both forward passes, set
$$
 a_v=a_C,\qquad a_{w_i}=a_C+r q_{i,d+1},
$$
then work downwards from $d$ to $1$. Compute $b_{il}$ from the known gates, readout and already recovered **higher layers of $w_i$**. Use (6) to recover $v_l=C_l-rU_l$, then recover $(w_i)_l=v_l+r b_{il}q_{il}^\top$. This is a differentiable inverse on fixed strict branches with well-conditioned Grams. In particular it does not guess gates at the common output $v$.

#### Jacobian of the inverse

Write $U=(U_1,\ldots,U_d,0)$ as a function of $C$ by this inverse. On all contributing points,
$$
 \|DU\|_{\rm op}\lesssim N^{-1/2},\qquad
 \operatorname{rank} DU\lesssim N,\qquad
 |\operatorname{tr}DU|\lesssim |r| . \tag{7}
$$
Here are the details, since a rank bound and the first estimate alone would lose order $\sqrt N$ in the trace. For a perturbation of norm one, all forward $q$ and dual $u$ have differentials $O(N^{-1/2})$ by (2) and the derivative of inversion on the fixed Gram strip. The reconstructed readout has differential equal to the original perturbation there plus $O(|r|/\sqrt N)$. Descending through the layers, the $b$ differential is $O(N^{-1/2})$ by its recursion with fixed gates and bounded normalized weights. Thus the $U_l$ differential is $O(N^{-1/2})$, and the reconstructed matrix differential is the perturbation of $C_l$ plus $O(|r|/\sqrt N)$. This closes the induction. The differential factors through $O_d(1)$ vectors of length $N$.

Now perturb only $C_l$. The $q_{il},u_{il}$ at this layer are unchanged. The reconstructed readouts and all reconstructed matrices at levels $j>l$ have differential $O(|r|/\sqrt N)$ by the preceding estimates, since their own direct perturbations vanish. Differentiating the backward recursion from these levels with gates fixed gives $\|\dot b_{il}\|=O(|r|/N)$. Therefore the $(l,l)$ block of $DU$ has norm $O(|r|/N)$ and rank $O(N)$. The readout block vanishes. Summing bounds on their traces gives (7). Equations (3) and (7) imply
$$
 |\det D_C v|=|\det(I-rDU)|\le \exp(C_* r^2). \tag{8}
$$
This determinant is nonzero. The change of variables can be made on each pair of strict branches, where the original single-preimage maps are smooth local inverses. The images in $C$ of the contributing pieces are disjoint by reconstruction. There is no multiplicity factor after this change of variables.

#### Gaussian density integral

For a pair of summands in the overlap the density relative to Lebesgue measure on $v$ is
$$
 \phi(v)\prod_{i=1}^2
 \frac{\phi(w_i)}{\phi(v)|\det D F_{r,x_i}(w_i)|}.
$$
Use (4), (8) and $\phi(v)/\phi(C)=\exp(r\langle C,U\rangle-r^2\|U\|^2/2)$. Since the forward passes agree, $S_{w_i}(x_i)=a_C^\top q_{i,d+1}+r\|q_{i,d+1}\|^2$. Let $b^0_{il}$ be the ordinary backward vectors at $C,x_i$. With identical gates and $O(|r|)$ displacement of weights, their difference from $b_{il}$ is $O(|r|/\sqrt N)$ by the backward recursion. In $\langle C,U\rangle$ replacing $b_{il}$ by $b^0_{il}$ therefore costs $O(|r|)$ because $\|C_l u_{il}\|=O(\sqrt N)$. The transformed integrand is bounded above by
$$
 \phi(C)\exp\{C_*r^2+r\,\mathcal L(C)\},\qquad
 \mathcal L(C)=\sum_{i,l}\|q_{il}\|^2 (b^0_{il})^\top C_l u_{il}
 -(d+1)\sum_i a_C^\top q_{i,d+1}. \tag{9}
$$
For fixed hidden matrices and inputs this is a linear form $\mathcal L$ in $a_C$, with coefficient norm $O_d(1)$ on the larger hidden operator box and Gram strip containing the images. Indeed $a_C\mapsto b^0_{il}$ has norm $O(1/\sqrt N)$. The strip and hidden box can be specified without the readout. Extend the integral to this box and **all** readouts after using (9). The Gaussian moment generating function gives at most $\exp(C_*'r^2)$, uniformly in the two inputs. Integrate over the pair and add the exceptional contribution of §3. This proves (1).

### 5. Composition and its limits

For any deterministic residual list $|r_j|\le H\sqrt L$ and fixed step count $n$, take the same hidden $y$ for all kernels. Let $A_N$ bound the square root of (1), increased to at least one. For $0\le f\le1$,
$$
 P K_{r_1,y}\cdots K_{r_n,y} f
 \le A_N^{\,1+1/2+\cdots+2^{1-n}} (P f)^{2^{-n}}
 \le A_N^2 (P f)^{2^{-n}} . \tag{10}
$$
Apply Cauchy–Schwarz to the first averaged kernel and use $h^2\le h$ for the remaining sub-Markov expectation $h$, then iterate. Auxiliary coins and the actual disclosure may be fixed first and averaged last by concavity. Conditional on $Y_0=y$ the examples are independent on **all three tests**. At reference and independent one must keep this latent conditioning until the end. At matched one sets the decoder description equal to $y$. The benchmark $P$ in each use is independent of all descriptions.

At two steps (10) is $A_N^{3/2}(P f)^{1/4}$. It does not require the weights after the first step to be Gaussian. Nor does it square a likelihood at a single fixed training example. At $d=1$ the latter operation can already cost a first-order strip probability per row as shown in [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]]. This lemma concerns frozen scalars and restricted real trajectories. The residual mesh, probability of retaining the trajectory and gate stability are proved in part B. No density statement on the printed lattice or algorithm for evaluating these integrals is assumed. All comparisons here are for analysis and incur zero circuit cost.

## B. The training trajectory

Use $P,w,q_l,z_l,D_l,b_l,g,S$ from part A. Write $w^0$ for initialization, $T^1,\ldots,T^n$ for the training list and
$$
 R_j=S_{w^{j-1}}(T^j)-1,\qquad
 w^j=w^{j-1}-R_j g_{T^j}(w^{j-1}). \tag{1}
$$
All blocks in (1) use the same pre-update weights. The inputs have the conditional law in the statement. We use $n,d$ fixed, and permit $n=0$. A negligible probability is $O_B(N^{-B})$ for each fixed $B$. The constants need not be uniform in the fixed program.

### 1. Forward and backward quantities at initialization

Take a fixed finite list of real inputs $x_i$ independent of initialization, with iid sites, standard normal marginals, and positive definite population Gram $\Gamma=(\mathbb E x_{i1}x_{j1})_{ij}$. This covers the examples and all distinct replicas used below. The signs at a site can be dependent. Independent magnitudes conditional on all signs give $\Gamma\succeq(1-2/\pi)I$. Repeated copies of precisely the same input are represented by one index.

Set $G_1=\Gamma$, and for $1\le l\le d$ define
$$
 G_{l+1}=\mathbb E[Z_+ Z_+^\top],\qquad
 P_l=\mathbb E[\mathbf1_{Z>0}\mathbf1_{Z>0}^\top],
 \qquad Z\sim\mathcal N(0,G_l).
$$
The matrices are functions of the whole list, with each entry determined by the one- or two-input marginal. Define
$$
 B_d=P_d,\qquad B_l=P_l\odot B_{l+1}\quad(l<d),\qquad
 \Theta=G_{d+1}+\sum_{l=1}^d G_l\odot B_l . \tag{2}
$$
All $G_l$ are positive definite by the one-positive orthants. The $P_l$ are positive definite by the same argument, and so are the $B_l$. For example the Schur product of positive definite matrices is a principal submatrix of their tensor product.

At initialization, superscript $0$, the following hold outside negligible probability.
* The initial operator norms and the readout length are at most $10\sqrt N$, and input lengths are at most $2\sqrt N$. The Gram of the columns $q^0_{il}$ differs from $G_l$ by $O(N^{-1/4})$ entrywise, and the empirical overlaps $N^{-1}\operatorname{tr}(D^0_{il}D^0_{jl})$ differ from $(P_l)_{ij}$ by the same order.
* Each $z^0_{il}$ has at most $N^{7/8}/4$ entries of magnitude $\le 3N^{-1/4}$. The backward vectors satisfy $\max_{i,l}\|b^0_{il}\|_\infty\le C L/\sqrt N$, and their Grams differ from $B_l$ by $O(N^{-1/4})$.
* In particular $\langle g_{x_i}(w^0),g_{x_j}(w^0)\rangle=\Theta_{ij}+O(N^{-1/4})$.

For the first assertion use the Gaussian net bound of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]] and conditional row independence. Input products have a uniform exponential moment near zero by the normal marginals. On a compact covariance strip each expectation above is Lipschitz in covariance, by differentiating the Gaussian density against a function of at most quadratic growth. Centered empirical deviations at scale $N^{-1/4}$ have negligible tails by the centered log moment bound of part A, §3. The small-strip count follows from the bounded row density and binomial concentration. At fixed hidden matrices and inputs $b^0_{il}$ is linear in $a$ with operator norm $O(1/\sqrt N)$ on the norm event. Gaussian tails give the coordinate bound.

For the backward Gram start at layer $d$, where one averages the independent $a_j^2$ with fixed masks given the hidden matrices. At level $l<d$, condition on inputs, weights through $l$, the forward responses of $A_{l+1}$ to the whole list, all later weights and $a$. The vectors $b^0_{i,l+1}$ are fixed. For $Q$ the projector onto the span of the forward directions at $l+1$, one may write
$$
 A_{l+1}= A_{l+1}Q+H(I-Q)
$$
where $H$ is a fresh standard Gaussian matrix. This is ordinary row conditioning, since the directions depend only on the earlier layers. In the backward multiplication one may replace $A_{l+1}^\top b^0_{i,l+1}/\sqrt N$ by $H^\top b^0_{i,l+1}/\sqrt N$ with vector error $O(L/\sqrt N)$ outside negligible probability. For the removed known term, condition just on the hidden weights and the inputs. The map from $a$ to $(A_{l+1}Q)^\top b^0_{i,l+1}/\sqrt N$ has bounded rank and operator norm $O(1/\sqrt N)$ on the norm event, hence the claim by Gaussian tails. For the added $QH^\top b^0_{i,l+1}/\sqrt N$ condition as in the displayed representation, using $\|b^0_{i,l+1}\|\le C$ on its typical event. These probability bounds are unconditional after integration. They do not condition the fresh $H$ on a norm event involving its own entries. The replacement vectors have independent Gaussian rows across sites with covariance the next backward Gram divided by $N$. After applying the fixed $D^0_{il}$ the conditional expectations of their inner products are the next Gram entries times the corresponding empirical mask overlaps. Concentration at scale $N^{-1/4}$ follows again from Gaussian product tails, uniformly for bounded next norms. Descending induction proves the second assertion. Rank-one gradient inner products give the third. This proof does not treat forward gates as independent of the weights which generated them.

### 2. Uniform bounds near initialization

If $\|w-w^0\|\le C_0 L$ for fixed $C_0$, all forward directions change by $O(L/\sqrt N)$, all preactivations by $O(L)$ in Euclidean norm, and all scores by at most $C\|w-w^0\|$, by part A, §2. For any such $w$ there are at most
$$
 N^{7/8}/4+O(L^2 N^{1/2})\le N^{7/8}/2
$$
small entries of $z_{il}(w)$ at threshold $2N^{-1/4}$, and the same bound applies to the number of changed gates. To control the backward differences, the **ungated** initial backward signal at each layer also has maximum entry $O(L/\sqrt N)$ outside negligible probability. As in §1 it is a linear image of $a$ of operator norm $O(1/\sqrt N)$, with the last mask at that level omitted. Subtract the two backward recursions. The changed gate term on this initial signal has norm $O(L N^{-1/16})$. The changed matrix or readout term has norm $O(L/\sqrt N)$ and the propagated higher difference has a bounded multiplier. Thus uniformly on the ball,
$$
 \max_{i,l}\|b_{il}(w)-b^0_{il}\|+
 \max_i\|g_{x_i}(w)-g_{x_i}(w^0)\|\ \le\ C L N^{-1/16}=O(N^{-1/20}). \tag{3}
$$
Ties can be assigned the required derivative zero. These estimates require no lower bound on a smallest gate margin.

The initial scores conditional on hidden matrices and inputs are jointly centered Gaussian with covariance the last forward Gram. In the norm boxes they have uniformly bounded variance. For every fixed $D$, all the actual residuals obey $|R_j|\le H_D\sqrt L$ with failure $O_D(N^{-D})$. Indeed the initial scores satisfy that bound with suitable constant. The norms of the gradients are bounded and the score is Lipschitz with fixed constant on the larger boxes. From (1),
$$
 \|w^j-w^0\|\le (1+C)\|w^{j-1}-w^0\|+C(1+|S_{w^0}(T^j)|).
$$
Induct for fixed $n$, staying in the boxes for large $N$. Taking the initial score bound to be $L$ instead, all paths and segments in (1) stay in a ball as above outside negligible probability. Frozen lists of size at most $H\sqrt L$ also stay in that ball for large $N$ by the gradient norm bound.

### 3. Very small margins along the actual run

For all $u>0$ the following real bound holds with a negligible term independent of $u$,
$$
 \Pr\{\min_{j,l,i}|z_l(w^{j-1},T^j)_i|\le u\}
 \le C N u+\operatorname{negl}(N). \tag{4}
$$
In particular the singular points of backpropagation can be excluded at the accuracy needed for any fixed polynomial mesh. A bound on the **fraction** of changed gates alone would not suffice for this claim.

Condition first on all training inputs and the initial readout. Expose matrix products chronologically in the real run, using the known rank-one corrections from previous updates to query the initial matrices. In a forward pass at layer $l$ query $A_l^0 q_{jl}$, with $q_{jl}$ the direction at the current pre-update weights. In a backward pass expose $(A_l^0)^\top b_{jl}$ wherever needed. One may also expose the unused transpose response at the first layer. At every point the query direction is determined by preceding observations. Induction by conditioning a Gaussian block on a forward or transpose response leaves the unobserved block of $A_l^0$ in the form
$$
 (I-P_B)H(I-P_Q),
$$
where $P_B$ projects onto previous backward query vectors at that layer, $P_Q$ onto previous forward directions, and $H$ is standard Gaussian conditionally on the transcript. This is the projection calculation of [[GAUSSIAN_TRANSCRIPTS]], §2. For example a forward observation exposes only the component along the remaining input direction in the right block. Adaptive choice based on the preceding transcript adds no further conditioning. The rank-one update terms are already known at the next step.

Just before a new forward query, each variance is therefore
$$
 (1-(P_B)_{ii})\|(I-P_Q)q_{jl}\|^2 .
$$
The second factor is bounded below by a constant outside negligible probability by §1, §2 and the positive smallest eigenvalue of the limiting forward Gram. Indeed the Gram of the previous and current directions at their respective times is close to that of the initial list. The squared distance to the previous span is bounded below by its smallest eigenvalue. The previous backward columns also have a Gram with smallest eigenvalue bounded below, by (2)–(3), and maximum entry $o(1)$. The projection formula shows $\max_i(P_B)_{ii}=o(1)$ since the number of columns is fixed. Empty spans cause no restriction. These conditions on the current variance are measurable **before** that query. Their failure probabilities were bounded using the typical full initialization, but we do not condition the Gaussian innovation on that full event. On the measurable good-variance event the conditional density of each coordinate is bounded uniformly in its mean. A union bound over $ndN$ coordinates proves (4).

### 4. Transport of initialization tails

Let $E(w,Y_e,\xi)$ be a real discrepancy, with independent auxiliary randomness $\xi$. Suppose at initialization, independent of the disclosure, for each $B$ there is a good set of probability at least $1-C_B N^{-B}$ on which
$$
 |E|\le C_B L^{C_B}N^{-\gamma}.
$$
Suppose on it a perturbation of $w$ of norm $\le N^{-h}$ changes $E$ by at most $N^h$ times that norm at fixed disclosure and coins, with fixed $h$ independent of $B$. One may include in the good set further regularity checks having this failure guarantee, provided the checks needed on the final weights hold with slack in this neighbourhood. Then the same tail conclusion holds at $w^n$ for each test separately, with new constants. All $n$ updates are on different fresh examples from one hidden environment.

To prove it fix a desired failure exponent $D$. Use §2 with failure $O(N^{-D-2})$ and (4) with $u=N^{-D-4}$. Cover the residual interval $[-H\sqrt L,H\sqrt L]$ by a deterministic mesh of step $\le N^{-M}$, enlarging $H$ for endpoints. Choose $M$ large compared to $D,h,\gamma$ and the fixed program. Along the actual sample take the nearest point to each realized $R_j$. The frozen trajectory for that list using the same initialization and examples remains within $O_n(N^{-M})$ of the actual one. In fact if previous updates agree to that accuracy the next forward preactivations differ by $O_n(N^{-M})$ by §2. Their signs agree by (4) on our event. For equal gates the two gradients differ by at most $C/\sqrt N$ times the weight difference by (2) of part A, applying the **fixed-branch** polynomial on the whole segment. The norm of the gradient is bounded, giving the induction with a multiplier $\le 1+CH\sqrt{L/N}$. All restrictions $\mathcal E$ hold along the selected trajectory by §2 and the strict margins. This reasoning needs no union bound on gate margins at every mesh point.

For each deterministic mesh list the probability of ending in the initialization bad set **and surviving all restrictions** is at most
$$
 A_N^2 (C_BN^{-B})^{2^{-n}}
$$
by part A, (10), with the latent $Y_0$ held throughout. Average over $Y_0,Y_e,\xi$ by concavity, using that their marginal $(Y_e,\xi)$ is exactly the initialization benchmark. There are at most $O_H(N^{n(M+1)})$ lists, and $A_N$ is polynomial with exponent fixed by $H$. Choose $B$ last to beat this cost and $D+2$. Every surviving list then has a good endpoint outside the required failure probability. Transfer the discrepancy from the selected endpoint by the assumed continuity. For bounded discrepancies taking $D>2\gamma$ gives squared error $\widetilde O(N^{-2\gamma})$. This is a comparison for a fixed algorithm. Neither the list nor the examples, gates, residuals or environment are given to the compiler.

### 5. Grid and regularity

Couple the quantile tape and real variables as in [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]], §6, with common leading signs even at printed zero. For fixed signs take a uniform position on the specified half and its cell midpoint of mesh $2^{-4b}$. Outside endpoint tails of probability $O(2^{-b})$ per coordinate the inverse normal derivative is $O(2^b)$ on the cell. Rounding gives entry errors $O(2^{-b})$ on polynomial boxes. A union bound covers all $O_{d,n}(N^2)$ draws. Sums of polynomial length and fixed compositions of products and maxima amplify by only a polynomial. For the reverse pass choose one exponent $C$ dominating the arithmetic and input error up to every preactivation **assuming all earlier training gates agree**. This exists by induction using the fixed program with masks bounded by one. Equation (4) at $2N^C2^{-b}$ proves agreement by induction outside negligible probability. Hence the printed model, inference scores and clamped outputs differ by at most $N^{O(1)}2^{-b}$ there, including the change of the upper endpoint. No derivative comparison at inference is required.

At fixed coupled history and disclosure the fresh coupling uses the correct conditional fresh law on both sides. Conditional Jensen gives negligible squared difference of printed and real conditional means. The two-copy noise formula transfers the noise. When clipping or applying the bounded printed decoder, negligible failures also cost negligibly. No lattice likelihood is used.

For clarity, fixed moments are bounded in the ordinary independent and the reused experiments. Initial normalized operator norms and input lengths have bounded moments of every fixed order by Gaussian tails. Initial preactivation entries on any of the finite input list have bounded moments by forward conditioning, and so do initial scores by conditioning on the hidden weights. To see that fixed-depth perturbations have bounded moments without cutting at $L$, on the norm event and the event that each initial score is at most $L$ in absolute value use the recursion of §2. It bounds all displacement norms and residuals by $C(1+\max_i|S_{w^0}(x_i)|)$ there. Preactivation changes have Euclidean norm bounded by a fixed multiple of the displacement. Every $b_l$ has bounded norm there, as do the ungated backward vectors. Reverse gradients multiply these by the bounded normalized forward vectors and the residual. The input adjoint uses $A_1^\top b_1/\sqrt N$. The same estimates cover all gradient entries, including the readout and loss arithmetic. On the negligible complement every real quantity has at most polynomial growth in $N$ in each fixed moment by the fixed number of sums, products and bounded gates. Cauchy–Schwarz disposes of the complement. On the grid all draws are deterministically $O(\sqrt b)$ and all intermediate quantities polynomial, so the coupling preserves the required second moments. Here the reverse operations use the normalized row and matrix products of [[GRADIENT_ARCHITECTURE]] as in Theorem 46.

### 6. Score limit with an error rate

For the finite list including the training examples and tests, let $Z_i^N=S_{w^0}(x_i)$. Initialize $s_i^0=Z_i^N$ and set, indexing the training examples first,
$$
 s_i^j=s_i^{j-1}-\Theta_{ij}(s_j^{j-1}-1),\qquad 1\le j\le n. \tag{5}
$$
With $\zeta=1/32$, outside negligible probability,
$$
 \max_{i,j}|S_{w^j}(x_i)-s_i^j|\le C N^{-\zeta}. \tag{6}
$$
Indeed along any one update segment use the derivative of the score almost everywhere. The score on the segment is continuous piecewise polynomial with finitely many intervals. A preactivation identically zero on an interval contributes zero derivative there, as prescribed. Integrating gives the change as $-R_j$ times the segment average of the inner product of the current test gradient with the gradient on $T^j$ at the segment start. Equations (2)–(3) give $\Theta_{ij}+O(N^{-1/20})$ uniformly. Use $|R_j|\le CL$ with negligible failure and fixed-step induction in (5). This proves (6).

Given the initial hidden matrices and inputs, $Z^N$ is centered Gaussian with covariance converging to $G_{d+1}$. Thus the joint limiting scores follow (5) starting at $Z\sim\mathcal N(0,G_{d+1})$. Each final test score is its own $Z_i$ plus a fixed affine combination of training coordinates alone. The limiting joint law of all distinct test scores is nondegenerate. Also at finite width the corresponding affine approximant has conditional variance bounded below by a constant outside negligible probability, since the coefficient at its own coordinate is one. Consequently for a test input $X$ distinct from the training draws and any $u>0$,
$$
 \Pr\{\operatorname{dist}(S_{w^n}(X),\{0,2\})\le u\}
 \le C(u+N^{-\zeta})+\operatorname{negl}(N). \tag{7}
$$
No claim of a uniform density for the exact trained score at arbitrarily small scales is needed. In particular (5) is used for limits and an auxiliary concentration bound, not as an estimator at high accuracy. All trajectory constructions here are proof devices, with no training replay or numerical integration charged to an estimator.

## C. Transfer to the trained weights

### 1. The decoder at initialization and its tails

All references in this section to real outputs use $f(s)=\min(2,s_+)$. Let $L=1+\ln N$. For a fixed test, at the independent initialization benchmark $P$ take its correct description marginal, independent of the model. Thus matched and independent use the same initialization analysis. At reference there is just an empty symbol. Given the description, keep the Gaussian magnitudes fresh at every site. At a fixed sign use the signed absolute value of a fresh normal. At an unset sign use a fresh ordinary normal. When using two private replicas, only the public data are shared, including the sign symbols. All private normals are resampled. In particular one subtracts the mean at the actual public symbol in forming a private model direction.

Use the real, pre-final-projection decoder of [[ALL_ORDERS_AFTER_PARTIAL_DISCLOSURE|Theorem 45]], §§1–5, or equivalently [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]], §§3–6, with those atoms. We detail the tail and stability properties needed to transport it, since an initialization mean-square bound by itself would be insufficient.

For this network there is a single forward call to each distinct matrix. Its public input is the conditional private expectation of the current reference field, normalized by its population norm if nonzero. Its private part is the difference from that expectation and is normalized separately. A zero part is removed by a population identity. The public response is evaluated from the supplied matrix and earlier public answers. At the first call the unnormalized public input is the vector of disclosed means $\sqrt{2/\pi}\,J_i\tau_i$, zero at reference. At later calls it is obtained from the earlier public and independent private response fields by the conditional Gaussian integrals of Theorem 45. There is no earlier opposite call. All retained public input norms divided by $\sqrt N$ tend to one after normalization, with failure smaller than any fixed inverse polynomial outside a fixed strip, by that theorem. The public data $C$ consist of the symbols, these responses and the readout. This public construction is common to all expansion orders.

For a supplied scaled matrix $B_l=A_l/\sqrt N$, let $\Pi_l$ project onto the retained public input span, or zero for the empty span. Compute
$$
 \widehat G_l=\sqrt N\, B_l(I-\Pi_l)+\xi_l\Pi_l
$$
with fresh independent standard Gaussian filler matrices $\xi_l$. Conditional on $C$ at initialization these are mutually independent standard Gaussian matrices. They represent the model by $B_l=B_l\Pi_l+N^{-1/2}\widehat G_l(I-\Pi_l)$. This is (16) of Theorem 22 with no left queries. Its correctness follows by sequential Gaussian conditioning, since each public direction is determined before querying that independent matrix. The true conditional mean is a function $f_C(G)$ of these residuals given $C$. Its final row scale is one and its shift zero. This identity concerns the initialization law only.

At order $j$ write $P_{j,C}(G)$ for the estimator including degree zero, before projecting its answer to $[0,2]$. On good public data it is a polynomial of bounded degree in $G$ and
$$
 \|P_{j,C}-f_C\|_{L^2(G)}\le C_j L^{C_j}N^{-(j+1)/2}. \tag{1}
$$
Here we invoke Theorem 22, equations (5)–(13), in the version proved in Theorem 45, §4. In detail the two-run kernel with the symbols shared gives the Hermite tail by its divided difference. The one-run marked expansion gives the finitely many low-degree coefficients. The zero-extra-power sum cancels before truncation. The retained Wick terms with $e$ edges, $v$ labels and $a$ extra powers satisfy $e-v+a\le j$. This is (1) for the unclamped sum, with the actual output clamp kept inside the integrals. The graph list, series coefficients and degree bound can be held fixed for each $j$ while making the good-set failure $O_B(N^{-B})$ for any desired $B$. Indeed in [[MARKED_SITE_SUMS]], (1), increasing the justification order leaves earlier coefficients unchanged. In [[GAUSSIAN_TRANSCRIPTS]], (10), the retained coefficients use fixed population pivots, empirical moments and finite Gaussian integrals. The concentration windows and smoothing accuracy in that proof are absent from the retained formulas. One can choose the divided-difference degree from the fixed expansion through $2j+1$.

For any desired $B$ choose an auxiliary $j>k+B+3$. On the intersection of the good sets for $k,j$, take the same $C,G$ and use (1) and Markov for $P_{j,C}-f_C$ at threshold $N^{-(k+1)/2}$. The remaining difference $P_{j,C}-P_{k,C}$ is a fixed-degree Gaussian polynomial of second norm $\widetilde O(N^{-(k+1)/2})$. For degree $D$, its $2s$-norm is at most $C_D s^{D/2}$ times its second norm, by the Wick pairing proof in [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]], (11). Take $s=\lceil (B+2)L\rceil$ and apply Markov at twice this norm. Including the public failures gives
$$
 \Pr\{|P_{k,C}(\widehat G)-f_C(\widehat G)|>
 C_B L^{C_B}N^{-(k+1)/2}\}\le C_B N^{-B}. \tag{2}
$$
This also holds after projecting the estimate. The auxiliary order is never evaluated by the circuit.

For local stability include in the good conditions polynomial boxes on weights and fillers, and the interval $[3/4,5/4]$ for the squared normalized empirical norms of retained public inputs. Reject numerically only outside $[1/2,2]$ with a bounded fallback. At fixed atoms the public recursion has polynomial growth and difference bounds on the boxes. The local fields are finite sums, products, maxima and private expectations with fixed moments. Population divisions use fixed positive constants. Empirical projections use only the stated bounded inverses. The finite series and marked weights retain polynomial difference bounds by their formulas in [[GAUSSIAN_TRANSCRIPTS]], §4, including integration of polynomial factors times a Lipschitz clamp of affine forms against fixed Gaussians. Each fixed graph has polynomially many summands of fixed product length, so the same bounds apply to the sum and the filled residuals. The true conditional mean has polynomial difference bounds by the forward recursion and the moments of $\|X\|/\sqrt N$ at every description. Thus on a ball of inverse-polynomial radius all required inversions stay safe and the discrepancy has a polynomial Lipschitz bound. The exponents depend on the implemented order $k$, not on $j,B$. The argument applies to the indicators of safe computation through slack, without requiring the exact good set to be tested.

At depth one and orders zero and one one may instead use the quadratic formula (12) of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Theorem 46]]. Its §§2–3 give (2) with threshold $\widetilde O(N^{-1})$ uniformly in the fixed sign assignment, and polynomial stability on the same boxes. It computes a diagonal correction and a transposed matrix-vector product for the final variance, without forming a dense covariance. This is the cheaper branch used for $d=1,k=1$.

### 2. From initialization to the trained ports

Apply part B, §4, to (2), with $\gamma=(k+1)/2$. Its hypotheses were verified above. The kernel bound at every fixed depth is part A, (1). Conditional independence of training examples given the latent $Y_0$ gives its composition (10). The gates and the true residuals are handled by part B, §§2–4. Thus the same real decoder on the trained weights has absolute squared error $\widetilde O(N^{-k-1})$ on each test, using boundedness and an arbitrarily large fixed failure exponent. There is no assertion that trained residuals conditional on public data are Gaussian. The null test applies this proof to $Y_e=\emptyset$ with the same training law.

Use the sign-preserving grid coupling in part B, §5. Inference and target means retain the stated error up to a negligible term. We give the remaining access and cost details because an initialization completion sampler would generally be invalid on trained words.

A formal test of a bit of the final trained operand suffices to show a live path through the inference templates. For a chosen entry of any matrix pick a single chain of sites through all layers containing that edge. Use an input one at the chain start and zero elsewhere. Use one on the other edges of the chain including the readout, zero off the chain. For a readout entry use the chain ending at its index. Changing the tested positive magnitude bit from zero to $t$ yields an output gap $\min(2,tN^{-(d+1)/2})$ in reals. For a sign bit compare $1$ with $-1$. All required magnitude bits from $2^{-b/2}$ (rounded to a digit in this range) through the first power above $N^2$ have a gap larger than $N^{O(1)}2^{-b}$ for large $N$. Hence they have paths on the grid. These tests are on formal operand bits and do not require a training history realizing the assignments. Zero and one occur in the fresh generator. Backward pruning cannot delete a path. Replaying the fixed templates identifies the surviving positions in $\widetilde O(N^2)$ printing time, without using any training values. This also proves $t_I=\Omega(N^2)$, with $t_I=\widetilde O(N^2)$ by the dense schoolbook templates.

On the good training event every matrix operator norm and readout length is $O(\sqrt N)$ by part B, §2, hence all entries are below $N^2$. For a sufficiently large fixed integer $D_k$ retain just the sign and wired magnitude digits down to $2^{-D_k\lceil\log_2(N+1)\rceil}$ and up through the power above $N^2$. Take the canonical sign at reconstructed zero. The truncation changes the tuple norm by $O_d(N^{1-D_k})$. The compiler wiring and $s=O_{d,k}(N^2\log(N+1))$ bits are independent of the test and description. Its numerical error in the real decoder is $O(N^{-k-3})$ by the stability above. All other model bits can be ignored. In particular the proof never completes partially observed trained words according to an initialization posterior.

### 3. Printing, work and budgets

Print every test branch before disclosure, then select the branch and read its $O(N)$ symbol bits in the decoder. Compute the public data then, with fresh independent grid Gaussian fillers coupled as in §2. Use [[LOCAL_COMPUTATION]], §1, for all fixed-dimensional nested Gaussian integrals on each of the finitely many atoms. The only hardwired choices are the finite zero-pivot list, rational positive lower bounds for positive pivots and fixed parameters of the approximation. Use sufficiently large multiples of $\lceil\log_2(N+1)\rceil$ accuracy bits with polynomially many logarithmic guard bits, fixed overflow and inversion checks and a bounded fallback. By the polynomial difference bounds the total numerical error on success is $O(N^{-k-3})$. Clamp and round to the output grid. Every omitted event can be charged with bounded squared error and chosen to cost $O(N^{-k-3})$ or less.

By [[CONTRACTING_WICK_GRAPHS]] and Theorems 22 and 45, no residual contraction is needed at order zero. At positive order each ordinary component has cycle rank $\le k$. Eliminating leaves and degree-two vertices, and fixing at most $\lfloor(k-1)/2\rfloor$ nested labels where needed, costs the claimed powers with ordinary multiplication or Theorem 22(c). The dyadic tables use exact sums and bounded multiplication depth for each fixed graph. For the faster bound take a fixed rational slack strictly between zero and $\min(\delta,k-\lfloor(k-1)/2\rfloor-1/4)$. The local computations have polylogarithmic worst-case size. Label loops, dyadic products, projections, uniform unrolling, output identities and backward cleanup have the same cost bounds including printing as in Theorem 22, §6. The scalar branch at depth one uses only $\widetilde O(N^2)$ work. Compilation alone takes $\widetilde O(N^2)$, and $q$ separate decodings cost $c+s+q d_{\rm dec}$.

Use a sufficiently large fixed dyadic-logarithm factor times the claimed work exponent divided by $N^2$ as a switch for $m$. It fits $O(mt_I)$ above the switch and is bounded by $K L^K N^k$ for sufficiently large $K$. Ignore extra budget. Use integer comparisons with fixed rational powers cleared, capping at $m$. Below the switch or at exceptional small widths send a constant bit and output zero. A uniform increase of $K$ handles all finite exceptions by the strict positivity below. For comparison $m$ independent conditional draws on the same ports cost $\widetilde O(mt_I)$ including averaging and have pre-rounding error $V_e/m$. Each uses its own private lower quantile bits and the disclosed signs only. Keeping $W$ itself in this sampling comparison costs at most $t_I$ bits. In the theorem the shorter record is sufficient.

### 4. Noise and the exact value lost with training side information

Write $r=2p/\pi$. Use two fresh replicas with the same tested weights. In the limiting input Gram keep the training block with diagonal one and off-diagonal $r$ for **every** test. Each test input has correlation $t$ with every training input, and the two test inputs have correlation $q$. Define $C(t,q)$ as the expectation of the product of the two clamped limiting test scores in (5) of part B, starting at covariance $G_{d+1}$ from this Gram. At $q=1$ use one repeated input. When $n=0$ ignore $t$. The pairs $(t,q)$ for reference, matched and independent are respectively
$$
 (0,0),\qquad(r,r),\qquad(0,r).
$$
These follow by the iid site law, since a shared fixed sign contributes $2/\pi$ conditional on its being fixed. Conditional on the disclosed law and model the two fresh replicas are independent. The score limit and grid coupling give
$$
 \lim V_e=C(t,1)-C(t,q)>0 . \tag{3}
$$
Indeed half the expected squared difference is strictly positive since the two limiting affine scores have nondegenerate Gaussian law by §6 of part B. The same proof with training off-diagonal zero gives ordinary independent-training regularity. The required moments are proved in §5 there. At any finite width all weights one, all training inputs zero and empty masks have positive probability. The update vanishes, and the fresh all-zero and all-one tapes give different clamped outputs. The quantile grid and positive normalized all-one products have this property also for $b=1$ as in Theorems 10 and 46. Dense templates give the admissible size and printing bounds. This proves all regularity and relative-error claims.

Let $H_e=\mathbb E\operatorname{Var}(\mu_e(W,Y_e)\mid W)$, the optimal risk given full weights and the test type but no disclosure. At reference $H_e=0$. Independence gives
$$
 \lim H_{\rm ind}=C(0,r)-C(0,0)>0 .
$$
Granting the initialization and training tapes does not affect this identity. For $n\ge1$ put
$$
 q_n=\frac{p}{p+(1-p)2^{1-n}} .
$$
Then
$$
 \liminf H_{\rm mat}\ \ge\ C(r,r)-C(r,r q_n)>0 . \tag{4}
$$
The right side is the **limit of the optimal risk with the entire training tapes and initialization given as well**, including pre-rounding quantile signs but excluding the latent mask. To see this, condition on those variables. The posterior factorizes by site. Sign disagreement forces $J_i=0$. On agreement $J_i$ is Bernoulli of mean $q_n$ and a fixed sign equals the common sign. Magnitudes and lower bits do not change this posterior. This is the calculation in [[EXTRA_EXAMPLES_AND_STORAGE]], §1, applied here to the examples actually used in (1).

Squaring the true mean averages a pair from one posterior draw of the environment. Squaring its posterior average instead uses two independently redrawn environments conditional on the same tapes. Each training-test correlation is still $r$, and the mutual fresh correlation becomes
$$
 (2/\pi)\Pr(\text{agreement})q_n^2=r q_n .
$$
The score limit is valid under both laws. In particular $q_2=2p/(1+p)$ for two steps. Conditioning reduces risk, proving (4). For $n=0$ the matched and independent identities agree.

For strictness, all input Grams at the distinct-replica endpoints are positive definite by the independent magnitudes conditional on signs. The intervening segments are positive definite by convexity. Vary $q$ at fixed $t$. All entries of $G_l$ other than the fresh cross-covariance are fixed. Each next fresh cross-covariance is strictly increasing in the previous one, since the Gaussian density derivative in covariance is its mixed spatial derivative and integration by parts gives $\Pr(Z_1>0,Z_2>0)>0$ for the ReLU pair. The training and test-training coefficients in (5) stay fixed. Hence the final affine scores have fixed means and variances and strictly increasing covariance. The same integration by parts for the clamp gives the strictly positive probability that both scores lie in $(0,2)$. Boundary terms vanish by the Gaussian tails and the Lipschitz functions can be smoothed first. This proves strictness in both withholding comparisons.

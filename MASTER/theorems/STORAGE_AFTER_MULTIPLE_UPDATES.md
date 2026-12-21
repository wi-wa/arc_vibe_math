# STATEMENT

**Theorem 52.** In [[FIXED_DEPTH_TRANSFER|Theorem 51]] at any fixed depth and step count, for sufficiently large widths every $s$-bit record on the matched test satisfies
$$
 \sqrt{a_{\rm mat}}+2^{-b/4}\ge c\,2^{-Cs/N^2}. \tag{1}
$$
Even grant the encoder all the initial and trained weights, and grant both parties all the training examples with signs and independent shared coins. The hidden description is disclosed only after encoding. No computation bound is needed. Conversely, with only the trained ports for encoding, one common record achieves root mean squared error at most $\epsilon$ separately on the three tests with length
$$
 O\left(N^2\min\{b,\log_2(1/\epsilon)\}\right)
 \quad(0\le\epsilon\le\epsilon_0)
 \tag{2}
$$
for a fixed sufficiently small $\epsilon_0$, with $\log(1/0)=+\infty$. This is optimal up to constant factors by (1). The general upper bound here is for unrestricted computation and precision of the returned answer, as in [[QUADRATIC_STORAGE_AFTER_TRAINING]]. At any fixed order the efficient construction of [[FIXED_DEPTH_TRANSFER|Theorem 51]] already achieves the optimal $\Theta(N^2\log(N+1))$ length, including printing and the original output grid.

# PROOF

The decoder needs to predict a function of the disclosed signs. We vary the first matrix in directions that leave the entire training history of activations unchanged. Part A finds quadratically many independent directions in the resulting derivative and controls its remainder. Part B converts this into a bound for arbitrary encoders and constructs a code at each precision. Equation numbers in part A are local. Part B continues the numbering of the statement.

## A. Variation orthogonal to the training inputs

Use the real network in [[FIXED_DEPTH_TRANSFER|Theorem 51]], with notation (1) of Theorem 51, part B and $g,b_l,q_l$ of Theorem 51, part A. Write $\mathfrak e$ for a bound of the form $C\exp(-cN^\alpha)$ with some $\alpha>0$, allowed to change at each occurrence. Fixed powers of such bounds and multiplication by a polynomial are absorbed into $\mathfrak e$.

### 1. Stronger small-interval estimates

For the training examples followed by a matched fresh input $X$ we will use
$$
 \Pr\{|z_{l,i}(w^n,X)|\le u\}\le C u+\mathfrak e,\qquad
 \Pr\{\operatorname{dist}(S_{w^n}(X),\{0,2\})\le u\}\le C u+\mathfrak e \tag{1}
$$
for every $u>0$. Write $c_l$ for the ungated backward signal, so $b_l=D_l c_l$ and $c_d=a/\sqrt N$. We also need
$$
 \mathbb E |c_{l,i}(w^n,X)|^4\le C/N^2. \tag{2}
$$

Here are quantitative details for the exceptional probabilities. In §§1–3 of Theorem 51, part B replace the cutoff $L$ on initial scores, backward entry bounds in units $1/\sqrt N$, and fixed-rank Gaussian errors in those units by $N^{1/100}$ times a sufficiently large constant. The Gaussian tails then cost $\mathfrak e$. Input and forward Gram deviations at threshold $N^{-1/4}$, the small-strip counts, and the backward Gram averages use exponential estimates with the same or smaller failure. The fixed-rank errors $O(N^{-1/2+1/100})$ are still $o(N^{-1/4})$. The trajectory ball now has radius $C N^{1/100}$. The number of additional gate changes is bounded by $C N^{1/2+2/100}$ outside the initial strips, and the backward norm error is $O(N^{-1/16+1/100})=o(1)$. Thus all needed Gram gaps, bounded operator boxes and small leverage diagonals hold with failure $\mathfrak e$, also when the list includes $X$. Append the forward pass of $X$ to the chronological queries in §3 there. The same conditional innovation variance bound proves the first part of (1), and gives the training margin estimate with error $\mathfrak e$ as well. In particular the squared grid coupling error for the clamped mean is at most $N^C2^{-b}+\mathfrak e$.

For the second part, condition on all initial hidden matrices and all inputs. As training runs, reveal an initial readout entry only the first time its final hidden gate is positive on a training pass. A never-revealed entry has never changed and neither it nor its value is used to compute other quantities. This follows directly from the readout update and $b_d=D_d a/\sqrt N$. By induction unrevealed coordinates are fresh independent standard normals given the transcript. The final hidden vector on $X$ is known without them. Except with probability $\mathfrak e$, a positive fraction of final-layer neurons have training preactivations negative at every step and fresh final preactivation at least one. At initialization this follows by conditional row independence and a uniformly positive probability of training coordinates below $-2$ and test coordinate above $2$ on the compact positive definite Gram strip. Passing to the actual weights moves each preactivation vector in norm by $O(N^{1/100})$, losing $O(N^{2/100})$ such indices per pass. The resulting count of unrevealed neurons with fresh preactivation at least one is transcript-measurable. On this event the conditional score has an independent Gaussian component of variance bounded below. This gives the second bound of (1), including at thresholds much smaller than the error of an asymptotic score approximation.

To prove (2), expose forward and backward matrix products in chronological order, including a backward sweep at the fresh input for this calculation. Consider a transpose query on $A^0$ of one hidden layer with current backward argument $b_*$. Write $U_*$ for the list of all forward directions of that matrix so far and $V_*$ for all its earlier backward directions, and let $P_U,P_V$ be their span projections. Conditional on the known products the unscaled matrix has the representation
$$
 A^0=P_V A^0+(I-P_V)A^0 P_U+(I-P_V)H(I-P_U)
$$
with fresh standard Gaussian $H$. The argument $b_*$ is known. In $(A^0)^\top b_*/\sqrt N$ the first term is a combination of earlier transpose answers $(A^0)^\top V_*/\sqrt N$. The second is a combination of the columns of $U_*$. The coefficients have bounded norms on the Gram and operator event just proved. Indeed they are respectively
$$
 (V_*^\top V_*)^{-1} V_*^\top b_*,
 \qquad (U_*^\top U_*)^{-1}(A^0 U_*)^\top(I-P_V)b_*/\sqrt N .
$$
Empty terms are omitted. Each coordinate of the last term has conditional fourth moment $\le 3\|b_*\|^4/N^2$. This estimate can be integrated on $\{\|b_*\|\le C\}$, a pre-query event, dropping any further restrictions. The fourth moments of individual entries of $U_*$ are $O(N^{-2})$ by the forward moment estimates of Theorem 51, part B, §5. The complement of the bounds on norms or conditioning costs $\mathfrak e$ by Cauchy–Schwarz and polynomial moments of the actual products. Thus induction over the fixed query list gives fourth moments $O(N^{-2})$ for the normalized transpose answers. The trained corrections $(A-A^0)^\top b_*/\sqrt N$ have the same entry bound by Hölder and the bounded fixed moments of displacement norms and backward norms. For $c_d$ use the readout entry moment directly. This proves (2). The conditioning formula does not assume independence of a resulting gate and its backward signal.

### 2. Directions and a quadratic test

Split the first matrix into column halves $[U\ V]$ indexed by $L,R$. Write $T$ for all training inputs including signs, $Q$ for projection in the right half onto the orthogonal complement of $\operatorname{span}\{T_R^j:1\le j\le n\}$. A change $V\mapsto V+DQ$ leaves every training response and update increment exactly the same. Induct on the steps. The first preactivation on the current example is unchanged, all higher parameters and hidden outputs agree, and the first gradient uses no further first-matrix product. In particular the trained first matrix differs just by $[0\ DQ]$ and all other trained weights agree.

Let $h(V)(Y)=\mathbb E_{X\mid Y} f(S_{w^n}(X))$ for $f(s)=\min(2,s_+)$. Use the Hilbert space $\mathcal H_T=L^2(Y\mid T)$ in the matched experiment. Write $\|\cdot\|_2$ for the norm also averaging over initialization, inputs and any perturbation randomness. The derivative in the indicated directions, extended by zero in the parallel subspace, is
$$
 \mathcal J[D](Y)=\mathbb E_{X\mid Y}
 \left[\mathbf1_{\{0<S<2\}} b_1(w^n,X)^\top DQ X_R/\sqrt N\right],
 \qquad S=S_{w^n}(X). \tag{3}
$$
At fixed other data the network is continuous piecewise affine in the varying matrix. On a flat threshold piece the derivative is zero. The formula follows almost everywhere from the chain rule on the pieces and Fubini, or in the weak derivative sense using the integrable Lipschitz bound. Specifically with
$$
 M_*=\frac{\|a^n\|}{\sqrt N}\prod_{l=2}^d\frac{\|A_l^n\|_{\rm op}}{\sqrt N},
$$
the pre-clamp gradient norm is at most $M_*\|X\|/\sqrt N$. Conditional Jensen gives $\|\mathcal J\|_{\rm HS}\le M_*$ since $\mathbb E[\|X\|^2\mid Y]=N$. All fixed moments of $M_*$ are bounded.

Use the posterior in Theorem 51, part C, §4. For $n\ge1$, let $E_i$ indicate agreement of the training signs and $\tau_i$ be the first training sign. Set
$$
 Z_i=E_i\tau_i(J_i-q_n)/\sqrt{q_n(1-q_n)},\qquad
 \kappa=\sqrt{2/\pi}\sqrt{p(1-p)2^{1-n}} .
$$
For $n=0$ use $Z_i=J_i\tau_i/\sqrt p$ with the revealed value at that site, and $\kappa=\sqrt{2p/\pi}$. Given $T$ these coordinates are independent, centered, bounded by fixed constants and have variances at most one. Thus $P_Z=Z_L Z_R^\top$ has pairwise orthogonal entries of squared norm at most one. Their correlation with the fresh coordinates satisfies $\mathbb E Z_i X_i=\kappa$. For $n\ge1$ only $J_i=1$ contributes, giving $\sqrt{2/\pi}\,p\sqrt{(1-q_n)/q_n}$. Also $\mathbb E Z_i T_i^j=0$ by posterior centering. The law of large numbers and the right-half training Gram gap yield
$$
 \alpha_N=Z_L^\top X_L/N\longrightarrow\kappa/2,\qquad
 \beta_N=Z_R^\top QX_R/N\longrightarrow\kappa/2. \tag{4}
$$
For the second relation the projection correction is a product of $Z_R^\top T_R/N\to0$, a bounded inverse Gram and tight training-test overlaps.

Let $v=(A_2^0)^\top\cdots(A_d^0)^\top a^0/N^{(d-1)/2}$, equal to $a^0$ at depth one. Consider the witness
$$
 \mathcal L[D]=N^{-3/2}\langle U^\top\operatorname{diag}(v)D Q,P_Z\rangle_F .
$$
Its Hilbert–Schmidt norm has bounded fixed moments, since its square is at most $N^{-3}\sum_i v_i^2\|U_{i,\cdot}\|^2\operatorname{rank} Q$ and the normalized lengths and entries have bounded fixed moments. The $v_i$ bounds follow by successive Gaussian conditioning in the linear backward recursion. We claim that
$$
 \liminf_N\mathbb E\langle\mathcal J,\mathcal L\rangle_{\rm HS}>0 . \tag{5}
$$
Put $g=UZ_L/\sqrt N$. Pairing coefficient matrices gives the expectation of
$$
 \mathbf1_{\{0<S<2\}}\beta_N\,\frac1N\sum_i
 v_i g_i\sqrt N\, b_{1,i}(w^n,X). \tag{6}
$$
In the sum replace the trained backward vector by the initialized one. The change tends to zero in probability by (3) of Theorem 51, part B and tightness of $\|v\odot g\|/\sqrt N$. The latter has bounded fixed moments by the coordinate bounds and bounded conditional variances of $g_i$ given $Z$. Hence the product without the indicator is uniformly integrable by Cauchy–Schwarz in the sum and Hölder in probability.

To compute the limit use the initialized gates for $X$. Start $M_1=\operatorname{diag}(g)D^0_1$ and iterate
$$
 M_l=(A_l^0/\sqrt N) M_{l-1}(A_l^0/\sqrt N)^\top D_l^0,\qquad 2\le l\le d .
$$
The revised sum divided by $N$ in (6) is exactly $(a^0)^\top M_d a^0/N$. At the first layer the normalized trace converges in probability to $\kappa/(2\sqrt{2\pi})$. Indeed given $X,Z$ the iid row pair $(g_i,z^0_{1,i})$ has covariance $\alpha_N$ and second marginal variance $\|X\|^2/N$. Regression gives the row expectation $\alpha_N/\sqrt{2\pi\|X\|^2/N}$, and the conditional variances are bounded. At later layers, condition on the past. The quadratic form of a row in $M_{l-1}$ is even and the half-space gate through the origin cuts its expectation exactly in half when the preceding direction is nonzero. Thus the conditional normalized trace mean is half the preceding normalized trace. The conditional variance is $O(\|M_{l-1}\|_{\rm op}^2/N)$ by Gaussian fourth moments. The operator norms are $O(L)$ with probability tending to one by the initial matrix bounds and $\|g\|_\infty=O(L)$. Zero preceding directions have vanishing probability. The last readout quadratic form concentrates about the normalized trace by the same variance bound. Consequently the factor multiplying the indicator in (6) tends in $L^1$ to
$$
 \frac{2^{1-d}\kappa^2}{4\sqrt{2\pi}}>0.
$$
The indicator has positive limiting expectation by Theorem 51, part B, §6. This proves (5) without factoring the indicator from correlated quantities.

Truncate $v_i$ to $v_i\mathbf1_{|v_i|\le H}$ for a sufficiently large fixed $H$. By the squared Hilbert–Schmidt bound above and independence from $U$, the cost in the witness second norm is $O(1/H)$ by fourth moments. Also set the witness to zero unless $\|U\|_{\rm op}\le 10\sqrt N$ and $M_*\le C_0$ for a fixed large $C_0$. These restrictions have vanishing cost by the norm bounds. The modified pairing still has expectation bounded below by a constant. The modified witness has operator norm $\le 10H/N$ by conditional orthogonality and hence Hilbert–Schmidt norm $\le10H$. On its support $\|\mathcal J\|_{\rm HS}\le C_0$. There is therefore constant positive probability that $\sum_j\sigma_j(\mathcal J)\ge cN$ and $\sum_j\sigma_j^2\le C_0^2$, by bounding the pairing through the singular value decomposition. At most $N^2$ singular values occur. Those below $c/(2N)$ contribute at most $cN/2$ to their sum, so Cauchy–Schwarz yields
$$
 \Pr\{\text{at least }c_1N^2\text{ singular values of }\mathcal J
                    \text{ are }\ge c_2/N\}\ge c_3>0. \tag{7}
$$

### 3. A uniform variation estimate

Given $T$, let $V_0,H$ be independent standard Gaussian right blocks independent of all other data except where used to define the network. For $0<\tau\le1/2$, set $\rho=\sqrt{1-\tau^2}$ and
$$
 V_\tau=V_0(I-Q)+\rho V_0Q+\tau H Q .
$$
This is standard Gaussian conditional on the inputs, with the same joint law as the original block. All training increments agree. We prove at the base $V_0$ that
$$
 \|h(V_\tau)-h(V_0)-\tau\mathcal J[H]\|_2
 \ \le\ C\tau^{1+1/8}+\mathfrak e . \tag{8}
$$

First we give the Gaussian inequality used here. For standard independent normal vectors $Z,H$, $Z'=\rho Z+\tau H$ and a Lipschitz $F$ of polynomial growth, put $a_j=\|F_j\|_2^2$ for the Hermite pieces. The generating function and Gaussian integration by parts give
$$
 \mathbb E\|\nabla F\|^2=\sum_j j a_j,\quad
 \mathbb E\langle\nabla F(Z'),\nabla F(Z)\rangle=\sum_{j\ge1} j\rho^{j-1}a_j,\quad
 \mathbb E(F(Z')-F(Z))^2=2\sum_j(1-\rho^j)a_j .
$$
For instance the coefficient of a weak derivative at multi-index $\alpha$ is $\sqrt{\alpha_i+1}$ times the coefficient of $F$ at $\alpha+e_i$, by Gaussian integration by parts. This proves the first two formulas by Parseval, including for the piecewise affine functions here. Integrating in $H$ shows $\mathbb E[F(Z')\nabla F(Z)\cdot H]=\tau\mathbb E\langle\nabla F(Z'),\nabla F(Z)\rangle$. Since $1-\rho^j\le j(1-\rho)$ and $2(1-\rho)-\tau^2=(1-\rho)^2$, expansion gives
$$
 \mathbb E|F(Z')-F(Z)-\tau\nabla F(Z)\cdot H|^2
 \le \tau^2\mathbb E\|\nabla F(Z')-\nabla F(Z)\|^2
       +(1-\rho)^2\mathbb E\|\nabla F(Z)\|^2. \tag{9}
$$

Apply the identities on the independent Gaussian coordinates of $V_0 Q$ given $T,X$, the parallel block and the remaining initialization. The pre-clamp score has averaged squared gradient bounded by a constant from the estimate after (3). Hence $\mathbb E|S_\tau-S_0|^2\le C\tau^2$. For the clipped output the gradient is the integrand of (3). We bound its squared change.

On the standard norm boxes for $V_0,H$ and the trained matrices, $\|V_\tau-V_0\|_{\rm op}\le C\tau\sqrt N$. The changed fresh preactivations have Euclidean differences $\le C\tau\sqrt N$ at every layer, by forward Lipschitz propagation, since higher weights coincide. The boxes, including $\|X\|\le 2\sqrt N$, fail with probability $\mathfrak e$. A changed gate either had magnitude at most $\sqrt\tau$ at the base or suffered a change at least $\sqrt\tau$. Thus (1) and the squared displacement bound give an expected fraction of changed gates at most $C\sqrt\tau+\mathfrak e$. By (2) the expected sum of the squared ungated base signals on changed sites is at most
$$
 \left(\sum_i\mathbb E|c_{l,i}|^4\right)^{1/2}
 \left(\sum_i\Pr\{\text{gate }i\text{ changed}\}\right)^{1/2}
 \le C\tau^{1/4}+\mathfrak e .
$$
Subtracting the backward recursions propagates these errors with bounded factors on the boxes. The upper matrices and readout are the same in both passes. The squared change in $b_1$ has expectation at most $C\tau^{1/4}+\mathfrak e$. The clamp indicator changes with probability at most $C\sqrt\tau+\mathfrak e$ by (1) at $\sqrt\tau$ and the squared score bound. On the boxes the gradient norm is bounded. The complements cost $\mathfrak e$ by the moment bounds. This proves an averaged squared gradient change $\le C\tau^{1/4}+\mathfrak e$ for the clipped output. Apply (9) and then conditional Jensen over the fresh input to obtain (8). This step controls variation uniformly down to the fine grid scale without amplifying a sum of absolute hinge errors by $\sqrt N$.

## B. Message size

### 1. Lower bound

Use part A, (7)–(8), with its notation. Grant the actual real training inputs $T$, the base initialization including $V_0$, and independent private and shared coins to both parties. Use $V_\tau$ as the actual initial right block, with $H$ its independent Gaussian innovation. This is a grant of the **base** to the decoder. The decoder has no access to $H$ or $V_\tau$. The actual initialization and trained weights can be given to the encoder. Conditional on the free information $H$ is still standard Gaussian and the mask law given it remains $Y\mid T$. The printed quantile tapes can be recovered from the continuous representatives by their cell indices almost surely. Thus the decoder has at most $2^s$ candidate functions of $Y$ in $\mathcal H_T$, with arbitrary selection by the encoder. Its matched risk is their averaged squared distance to the printed conditional mean for that selection.

On the positive-probability event of (7), project $h(V_0)+\tau\mathcal J[H]$ onto $m=\lfloor c_1N^2\rfloor$ corresponding left singular directions. The coordinates are independent translated normals of standard deviation at least $c_2\tau/N$. Each candidate ball of radius $u$ has probability at most
$$
 (CN/\tau)^m(Cu/\sqrt m)^m\le(C'u/\tau)^m
$$
by the density bound and ball volume, the latter obtained by integrating $\exp(-m\|x\|^2/(2u^2))$. Take $u=\tau 2^{-s/m}/(2C')$. The union has probability at most $2^{-m}$. Averaging over the singular-value event yields root mean squared error at least $c_4\tau 2^{-s/m}$ for the affine target. Equation (8) and the strong grid coupling in §1 of part A give
$$
 \sqrt{a_{\rm mat}}\ge c_4\tau 2^{-s/m}-C\tau^{1+1/8}-\mathfrak e-2^{-b/3},
$$
where $\mathfrak e\le C\exp(-cN^\alpha)$. Choose $\tau=c_5 2^{-8s/m}$ for sufficiently small fixed $c_5>0$. Absorb the last two errors into $2^{-b/4}$ to prove (1). Taking logarithms gives the lower counterpart of (2) after decreasing $\epsilon_0$. This is a bound on arbitrary records, independent of what the compiler computes.

### 2. A coarse precision estimate

We prove an absolute error estimate for quantization that avoids paying $\log N$ per weight for a constant tolerance. The power of the mesh size need not be optimal. Let $\Delta$ satisfy
$$
 N^{-1/100}\le \Delta\le 1/4.
$$
Let $E$ have independent centered entries bounded by $\Delta$, independent of all other variables, in the shapes of the weights. In the real experiment,
$$
 \mathbb E\big|f(S_{w^n+E}(X))-f(S_{w^n}(X))\big|^2\le C\Delta \tag{3}
$$
on every test.

First, at initialization the score difference has $q$th norm $O_q(\Delta)$ for each fixed finite $q\ge2$. A centered independent bounded matrix divided by $\Delta\sqrt N$ has operator norm bounded in every fixed moment, with an exponential tail beyond a fixed large constant. For a fixed bilinear form the exponential moment is bounded by $\exp(Ct^2/N)$ by multiplying the scalar bounds from convexity for centered variables in an interval. Apply the two-net argument of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1]] and integrate the tail. Consequently the last normalized hidden vector changes by $O_q(\Delta)$ in the $q$th norm of its Euclidean norm by the forward recursion, telescoping one change per layer and using Hölder. Both normalized vector lengths have bounded fixed moments. The original readout is independent Gaussian conditional on these vectors, so its pairing with the difference has the asserted norm. The independent centered readout errors paired with the changed vector obey the same estimate by the scalar exponential moment bound. This proves the initialization claim, also after the clamp, jointly over $X$ and any test description independent of initialization.

We now transfer a tail at scale $\sqrt\Delta$. Put $H_\Delta=H\sqrt{1+\log(1/\Delta)}$ with fixed large $H$. Except with probability $O(\Delta^2)+\mathfrak e$ the actual residuals all have magnitude at most $H_\Delta$, by the initial Gaussian scores and the deterministic recursion in Theorem 51, part B, §2. Keep the high-probability initialization bounds of §§1–2 there and the operator bounds on $E$ and $\|X\|$. The omitted probability is $O(\Delta^2)$ throughout this range. Mesh the residual interval with spacing $\le\Delta$ and $O(\Delta^{-2})$ points. At the nearest mesh list the frozen and actual endpoints differ in product norm by at most $C\Delta$. Indeed both paths stay within $C L$ of initialization, and (3) of Theorem 51, part B puts every gradient within $O(N^{-1/20})$ of its initial version there. Telescoping (1) of that part costs $O_n(\Delta+H_\Delta N^{-1/20})=O(\Delta)$, **without** requiring identical gates. All frozen paths meet the strip counts and norm restrictions of Theorem 51, part A. A strict tie on these typical paths can be ignored almost surely. More explicitly, for each fixed list and fixed nonzero inputs, the law at a surviving prefix is absolutely continuous by the branch Jacobians in §2 there. At the next pass exact zeros on nonzero incoming directions form a Lebesgue null set by row conditioning. A vanished direction would violate the forward Gram bounds near initialization. There are finitely many lists. The score discrepancy at the nearest endpoint changes by at most $C\Delta$ since both perturbed and unperturbed scores are Lipschitz with constant $O(1)$ on these boxes.

For any fixed mesh list, condition on the latent environment and then on the test input and $E$. The training examples still have the product conditional law. Apply Theorem 51, part A, (10), to the event that the clipped difference exceeds $\sqrt\Delta$ and integrate by concavity. Here $A_N^2\le C\exp(C H_\Delta^2)\le C'\Delta^{-C''}$ by (1) there. Markov and the initialization estimate bound the resulting probability for a surviving list by
$$
 C'\Delta^{-C''}\left(C_q\Delta^{q/2}\right)^{2^{-n}} .
$$
Choose the fixed $q$ large enough that the union over $O(\Delta^{-2n})$ lists costs $O(\Delta^2)$. The actual clipped difference is then at most $\sqrt\Delta+C\Delta$ outside probability $O(\Delta^2)$. Boundedness proves (3). This argument uses a mesh chosen at the target scale. A bare polynomial loss in $N$ on this entire range would not suffice.

### 3. A finite code using only the ports

Write $D=dN^2+N$ and $\delta_0=2^{-b}$. From the accessible band of Theorem 51, part C, §2, recover a grid tuple $z$ of length $D$ using the sign and digits down to exponent $-\lfloor b/2\rfloor$ and through the first power above $N^2$. On the typical coupling event $z$ differs from the real tuple by $O(2^{-b/2})$ per entry, up to fixed constants and negligible arithmetic errors, and $\|z\|\le C_0\sqrt D$ for a sufficiently large fixed $C_0$ by the operator boxes. Send a fallback flag outside this norm bound. Its probability is negligible. Take $\Delta$ dyadic in the coarse range, a power of two, and $M=\Delta/\delta_0$.

First analyze a table of independent uniform shifts $D_i'$ on $\{0,\delta_0,\ldots,(M-1)\delta_0\}$. Form
$$
 k_i=\left\lfloor(z_i+D_i')/\Delta\right\rfloor,\qquad
 \widehat z_i=\Delta k_i-D_i'+(M-1)\delta_0/2 .
$$
Before fallback, given all original data including the real coupling, the errors $\widehat z_i-z_i$ are independent, centered and bounded by $\Delta/2$, with a distribution independent of those data. Indeed the residues of $z_i+D_i'$ are independent uniform grid residues. Hence (3) applies on the joint experiment before fallback. Use the same errors in passing between $z$ and the real tuple. The ordinary polynomial perturbation estimate on the coupling boxes, including fresh draws, gives only negligible further error. Average the rational clipped network on $\widehat z$ over the disclosed finite fresh law, using exact enumeration. For example the exact real score at dyadic inputs can be evaluated by factoring the common $N^{-(d+1)/2}$ through the positively homogeneous hidden layers and using algebraic arithmetic. Alternatively use sufficiently accurate dyadic versions of all scale factors and clamp to the printed range, with rounding error $O(\Delta)$ in the final answer. Conditional Jensen, the fallback estimate and (3) give mean squared error $O(\Delta)$ for each test averaged over tables. This comparison concerns the actual printed target.

There is a deterministic table achieving this bound on the **sum** of the three risks. For a uniform unrestricted-computation code both parties can find the lexicographically first minimizer of this sum by enumeration of all finite tables and original tapes using the dyadic decoder just specified. The target on the finite experiment is dyadic and can be enumerated exactly. This computation uses only $N$, the public experiment, and the prescribed dyadic accuracy scale. There is no stored table shared outside the record, no dependence of the choice on the realized weights or disclosure, and no shared random seed. Equivalently the code algorithm recomputes the table from its public parameters at each end. This selection has potentially enormous cost and is not used for the efficient theorem.

On the nonfallback branch $\|k\|\le (C_0/\Delta+2)\sqrt D$. Encode each signed integer in a self-delimiting binary code of length $O(1+\log_2(1+|k_i|))$. Jensen and Cauchy–Schwarz give total length $O(D(1+\log(1/\Delta)))$. Pad the record to that fixed capacity. Choosing $\Delta$ a power of two comparable to a sufficiently small fixed multiple of $\epsilon^2$ proves (2) whenever that choice is in the coarse range. The desired scale can be fixed publicly. If encoded in the record instead its exponent costs only $O(\log(b+2))$ bits.

For smaller $\epsilon$ we have $\log(1/\epsilon)\gtrsim\log N$ for large $N$. When $\epsilon\ge2^{-b/8}$, keep the same band but truncate to absolute entry precision $\epsilon N^{-C_1}$ with $C_1$ sufficiently large. This costs $O(D(\log N+\log(1/\epsilon)))$ bits. The operator and margin bounds with failure $\mathfrak e$ from part A, §1, and the grid coupling with failure $N^{O(1)}2^{-b}+\mathfrak e$ make the exceptional squared risk $o(\epsilon^2)$. On success the fixed-depth polynomial error propagation makes the output error at most $\epsilon/2$ with suitable precision. Conditional averaging gives the result. When $\epsilon<2^{-b/8}$ send all visible ports (at most $D(2b+2)$ bits) and enumerate the printed fresh law exactly. This includes zero tolerance. The three branches prove (2).

The examples here determine all $n$ updates. [[EXTRA_EXAMPLES_AND_STORAGE|Theorem 50]] also considers examples supplied solely as side information.
